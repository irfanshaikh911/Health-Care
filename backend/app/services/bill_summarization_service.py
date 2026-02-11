"""
Bill Summarization Service
Provides plain-language summaries of medical bills using LLM
"""
from typing import Dict, Any, List
import httpx
from app.config import settings


class BillSummarizationService:
    def __init__(self):
        self.api_key = settings.GROK_API_KEY
        self.api_base = "https://api.x.ai/v1"
        self.model = "grok-beta"

    async def summarize_bill(self, bill_text: str, bill_items: List[Dict]) -> Dict[str, Any]:
        """
        Generate plain-language summary of medical bill
        
        Args:
            bill_text: OCR extracted text from bill
            bill_items: Parsed bill items with amounts
            
        Returns:
            Dict with summary and findings
        """
        
        # Format bill items for prompt
        items_text = "\n".join([
            f"- {item.get('description', 'Unknown')}: ₹{item.get('amount', 0)}"
            for item in bill_items[:20]  # Limit to first 20 items
        ])
        
        prompt = f"""You are a medical billing expert. Analyze this hospital bill and provide a patient-friendly summary.

Bill Items:
{items_text}

Total Amount: ₹{sum(item.get('amount', 0) for item in bill_items)}

Please provide:
1. A plain-language summary (3-4 sentences) explaining what this bill is for
2. 3-5 key findings about the bill
3. Any unusual or questionable charges (if any)

Format as JSON:
{{
    "plain_language_summary": "Easy to understand summary",
    "key_findings": ["finding1", "finding2", "finding3"],
    "unusual_charges": ["charge1", "charge2"] or []
}}
"""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.api_base}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": "You are a medical billing expert. Always respond with valid JSON."
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.3,
                        "max_tokens": 600
                    },
                    timeout=30.0
                )
                
                if response.status_code != 200:
                    return self._get_fallback_summary(bill_items)
                
                data = response.json()
                ai_response = data["choices"][0]["message"]["content"]
                
                # Parse JSON response
                import json
                try:
                    start = ai_response.find('{')
                    end = ai_response.rfind('}') + 1
                    if start != -1 and end > start:
                        json_str = ai_response[start:end]
                        summary = json.loads(json_str)
                        return summary
                    else:
                        return self._get_fallback_summary(bill_items)
                except json.JSONDecodeError:
                    return self._get_fallback_summary(bill_items)
                    
        except Exception as e:
            print(f"Error in bill summarization: {e}")
            return self._get_fallback_summary(bill_items)

    def _get_fallback_summary(self, bill_items: List[Dict]) -> Dict[str, Any]:
        """Provide fallback summary when LLM is unavailable"""
        
        total = sum(item.get('amount', 0) for item in bill_items)
        num_items = len(bill_items)
        
        # Identify major categories
        categories = {}
        for item in bill_items:
            category = item.get('category', 'Other')
            categories[category] = categories.get(category, 0) + item.get('amount', 0)
        
        top_category = max(categories.items(), key=lambda x: x[1])[0] if categories else "Medical Services"
        
        return {
            "plain_language_summary": f"This medical bill contains {num_items} line items totaling ₹{total:,.0f}. The largest category is {top_category}. The bill includes charges for medical procedures, room accommodation, medications, and other hospital services.",
            "key_findings": [
                f"Total bill amount: ₹{total:,.0f}",
                f"Number of itemized charges: {num_items}",
                f"Largest expense category: {top_category} (₹{categories.get(top_category, 0):,.0f})",
                "Bill includes standard hospital charges and medical services"
            ],
            "unusual_charges": []
        }
