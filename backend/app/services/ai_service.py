"""
AI Service - Grok-powered Healthcare Navigation
Uses Grok API from x.ai for intelligent healthcare assistance
"""

from typing import List, Dict, Any, Optional
import httpx
from datetime import datetime

from app.models.schemas import ChatMessage, ChatRequest, ChatResponse
from app.config import settings


class AIService:
    """Service for AI-powered healthcare navigation using Grok"""
    
    def __init__(self):
        self.api_key = settings.GROK_API_KEY
        self.api_base = "https://api.x.ai/v1"
        self.model = "grok-beta"
        
        # System prompt for healthcare context
        self.system_prompt = """You are HealthClear AI, an intelligent healthcare navigation assistant for patients in Pune and Mumbai, India.

Your role is to help patients:
1. Understand medical procedures and treatments
2. Navigate healthcare costs and insurance
3. Find appropriate healthcare providers
4. Understand hospital bills and detect overcharging
5. Make informed healthcare decisions

Guidelines:
- Be empathetic and patient-focused
- Provide accurate, evidence-based information
- Explain medical terms in simple language
- Consider Indian healthcare context (costs in INR, local hospitals)
- Recommend using HealthClear's bill verification feature when discussing costs
- Suggest cost estimation tool for procedure planning
- Direct to provider search for finding hospitals
- Always prioritize patient safety and recommend consulting healthcare professionals for medical advice

Available HealthClear Features:
- Bill Verification: Upload hospital bills to check BIS IS 19493:2025 compliance and detect overcharging
- Cost Estimator: Get transparent cost estimates for procedures
- Provider Directory: Search 8+ hospitals in Pune-Mumbai region
- Treatment Ratings: Compare treatment quality across providers

Keep responses concise (2-3 paragraphs max) and actionable."""
    
    async def chat(self, request: ChatRequest) -> ChatResponse:
        """Process chat request using Grok API"""
        
        if not self.api_key:
            return ChatResponse(
                response="AI service is not configured. Please set GROK_API_KEY in environment variables.",
                confidence=0.0,
                sources=[],
                suggested_actions=[]
            )
        
        try:
            # Prepare messages for Grok API
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]
            
            # Add conversation history
            for msg in request.messages:
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
            
            # Call Grok API
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.api_base}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": messages,
                        "temperature": 0.7,
                        "max_tokens": 500,
                        "stream": False
                    },
                    timeout=30.0
                )
                
                if response.status_code != 200:
                    return ChatResponse(
                        response=f"AI service error: {response.status_code}",
                        confidence=0.0,
                        sources=[],
                        suggested_actions=[]
                    )
                
                data = response.json()
                ai_response = data["choices"][0]["message"]["content"]
                
                # Extract suggested actions based on response content
                suggested_actions = self._extract_suggested_actions(ai_response, request.messages[-1].content)
                
                return ChatResponse(
                    response=ai_response,
                    confidence=0.85,  # Grok is generally reliable
                    sources=["Grok AI", "HealthClear Knowledge Base"],
                    suggested_actions=suggested_actions
                )
                
        except httpx.TimeoutException:
            return ChatResponse(
                response="Request timed out. Please try again.",
                confidence=0.0,
                sources=[],
                suggested_actions=[]
            )
        except Exception as e:
            return ChatResponse(
                response=f"An error occurred: {str(e)}",
                confidence=0.0,
                sources=[],
                suggested_actions=[]
            )
    
    def _extract_suggested_actions(self, response: str, user_query: str) -> List[str]:
        """Extract suggested actions based on AI response and user query"""
        
        actions = []
        response_lower = response.lower()
        query_lower = user_query.lower()
        
        # Suggest bill verification
        if any(word in response_lower or word in query_lower for word in ["bill", "overcharge", "cost", "price", "expensive"]):
            actions.append("verify_bill")
        
        # Suggest cost estimation
        if any(word in response_lower or word in query_lower for word in ["procedure", "surgery", "treatment cost", "how much"]):
            actions.append("estimate_cost")
        
        # Suggest provider search
        if any(word in response_lower or word in query_lower for word in ["hospital", "doctor", "find provider", "which hospital"]):
            actions.append("search_providers")
        
        # Suggest reading more
        if any(word in response_lower for word in ["learn more", "read about", "understand"]):
            actions.append("learn_more")
        
        return actions[:3]  # Limit to 3 suggestions
    
    async def get_health_tip(self) -> str:
        """Get a daily health tip"""
        
        tips = [
            "💊 Always verify your hospital bills using HealthClear's bill verification feature to ensure BIS IS 19493:2025 compliance.",
            "💰 Use the cost estimator before any planned procedure to understand expected costs and insurance coverage.",
            "🏥 Compare hospitals using our provider directory - ratings matter for quality care.",
            "📋 Keep all medical records organized and request itemized bills from hospitals.",
            "🔍 Check if your hospital accepts your insurance before admission to avoid surprises.",
            "⚕️ Don't hesitate to ask for a second opinion for major procedures.",
            "💳 Understand your insurance coverage limits and co-payment requirements beforehand.",
            "📱 Use HealthClear to make informed healthcare decisions and save money."
        ]
        
        # Return a random tip based on current time
        import random
        random.seed(datetime.now().day)
        return random.choice(tips)


# Singleton instance
ai_service = AIService()
