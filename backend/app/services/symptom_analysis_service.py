"""
Symptom Analysis Service
Analyzes patient symptoms using LLM to determine treatment necessity and urgency
"""
from typing import Dict, Any
import httpx
from app.config import settings


class SymptomAnalysisService:
    def __init__(self):
        self.api_key = settings.GROK_API_KEY
        self.api_base = "https://api.x.ai/v1"
        self.model = "grok-beta"

    async def analyze_symptoms(
        self,
        treatment: str,
        symptoms: str,
        duration: str,
        previous_treatment: str
    ) -> Dict[str, Any]:
        """
        Analyze patient symptoms and provide medical insights
        
        Args:
            treatment: Requested treatment type
            symptoms: Patient's symptom description
            duration: How long symptoms have persisted
            previous_treatment: Previous treatment history
            
        Returns:
            Dict with analysis results
        """
        
        # Construct prompt for LLM
        prompt = f"""You are a medical analysis assistant. Analyze the following patient information and provide a structured response.

Patient Information:
- Requested Treatment: {treatment}
- Symptoms: {symptoms}
- Duration: {duration}
- Previous Treatment: {previous_treatment}

Please provide:
1. A brief summary of the patient's condition (2-3 sentences)
2. Whether surgery appears necessary (Yes/No)
3. Estimated treatment duration in days
4. Urgency level (Low/Medium/High/Emergency)
5. Key recommendations

Format your response as JSON with these exact keys:
{{
    "summary": "Brief condition summary",
    "surgery_required": true/false,
    "estimated_days": number,
    "urgency": "Low/Medium/High/Emergency",
    "recommendations": ["recommendation1", "recommendation2"]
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
                                "content": "You are a medical analysis assistant. Always respond with valid JSON."
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.3,  # Lower temperature for more consistent medical analysis
                        "max_tokens": 500
                    },
                    timeout=30.0
                )
                
                if response.status_code != 200:
                    # Fallback response
                    return self._get_fallback_analysis(treatment, duration)
                
                data = response.json()
                ai_response = data["choices"][0]["message"]["content"]
                
                # Try to parse JSON response
                import json
                try:
                    # Extract JSON from response (in case there's extra text)
                    start = ai_response.find('{')
                    end = ai_response.rfind('}') + 1
                    if start != -1 and end > start:
                        json_str = ai_response[start:end]
                        analysis = json.loads(json_str)
                        return analysis
                    else:
                        return self._get_fallback_analysis(treatment, duration)
                except json.JSONDecodeError:
                    return self._get_fallback_analysis(treatment, duration)
                    
        except Exception as e:
            print(f"Error in symptom analysis: {e}")
            return self._get_fallback_analysis(treatment, duration)

    def _get_fallback_analysis(self, treatment: str, duration: str) -> Dict[str, Any]:
        """Provide fallback analysis when LLM is unavailable"""
        
        # Estimate days based on treatment type
        treatment_days = {
            "Knee Replacement": 7,
            "Hip Replacement": 7,
            "Cataract Surgery": 1,
            "Cardiac Bypass": 10,
            "Appendectomy": 3,
            "Hernia Repair": 2,
            "Gallbladder Removal": 3,
            "Angioplasty": 2
        }
        
        estimated_days = treatment_days.get(treatment, 5)
        
        # Determine urgency based on duration
        urgency = "Medium"
        if "less than 1 week" in duration.lower():
            urgency = "High"
        elif "more than 6 months" in duration.lower():
            urgency = "Low"
        
        return {
            "summary": f"Patient requires {treatment} based on reported symptoms. Medical evaluation recommended to confirm diagnosis and treatment plan.",
            "surgery_required": True if "surgery" in treatment.lower() or "replacement" in treatment.lower() else False,
            "estimated_days": estimated_days,
            "urgency": urgency,
            "recommendations": [
                "Consult with a specialist for detailed evaluation",
                "Get necessary diagnostic tests completed",
                "Discuss treatment options and risks with your doctor"
            ]
        }
