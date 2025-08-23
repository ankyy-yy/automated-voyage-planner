import openai
import json
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import os
from config import Config

class AIAgent:
    """AI agent for voyage planning and analysis using OpenAI API"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.client = None
        self.model = Config.OPENAI_MODEL
        self.max_tokens = Config.MAX_TOKENS
        self.temperature = Config.TEMPERATURE
        
        # Initialize OpenAI client
        self._initialize_client()
        
        # System prompts for different tasks
        self.system_prompts = {
            'voyage_analysis': self._get_voyage_analysis_prompt(),
            'weather_interpretation': self._get_weather_interpretation_prompt(),
            'risk_assessment': self._get_risk_assessment_prompt(),
            'optimization_recommendations': self._get_optimization_prompt(),
            'general_chat': self._get_general_chat_prompt()
        }
    
    def _initialize_client(self):
        """Initialize OpenAI client"""
        try:
            api_key = Config.OPENAI_API_KEY
            if not api_key:
                self.logger.warning("OpenAI API key not found. AI features will be limited.")
                return
            
            self.client = openai.OpenAI(api_key=api_key)
            self.logger.info("OpenAI client initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize OpenAI client: {str(e)}")
    
    def analyze_voyage(self, voyage_data: Dict) -> Dict:
        """
        Analyze voyage plan and provide AI insights
        
        Args:
            voyage_data: Complete voyage plan data
            
        Returns:
            Dict: AI analysis and recommendations
        """
        try:
            if not self.client:
                return self._fallback_analysis(voyage_data)
            
            # Prepare prompt for voyage analysis
            prompt = self._prepare_voyage_analysis_prompt(voyage_data)
            
            # Get AI response
            response = self._get_ai_response(prompt, 'voyage_analysis')
            
            # Parse and structure the response
            analysis = self._parse_voyage_analysis(response)
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error analyzing voyage: {str(e)}")
            return self._fallback_analysis(voyage_data)
    
    def interpret_weather_data(self, weather_data: Dict) -> Dict:
        """
        Interpret weather data and provide insights
        
        Args:
            weather_data: Weather forecast and conditions data
            
        Returns:
            Dict: Weather interpretation and recommendations
        """
        try:
            if not self.client:
                return self._fallback_weather_interpretation(weather_data)
            
            prompt = self._prepare_weather_prompt(weather_data)
            response = self._get_ai_response(prompt, 'weather_interpretation')
            
            return self._parse_weather_interpretation(response)
            
        except Exception as e:
            self.logger.error(f"Error interpreting weather data: {str(e)}")
            return self._fallback_weather_interpretation(weather_data)
    
    def assess_risks(self, route_data: Dict, weather_data: Dict) -> Dict:
        """
        Assess risks for a given route and weather conditions
        
        Args:
            route_data: Route information
            weather_data: Weather conditions
            
        Returns:
            Dict: Risk assessment and mitigation strategies
        """
        try:
            if not self.client:
                return self._fallback_risk_assessment(route_data, weather_data)
            
            prompt = self._prepare_risk_assessment_prompt(route_data, weather_data)
            response = self._get_ai_response(prompt, 'risk_assessment')
            
            return self._parse_risk_assessment(response)
            
        except Exception as e:
            self.logger.error(f"Error assessing risks: {str(e)}")
            return self._fallback_risk_assessment(route_data, weather_data)
    
    def provide_optimization_recommendations(self, current_plan: Dict, 
                                          constraints: Dict) -> Dict:
        """
        Provide optimization recommendations for voyage planning
        
        Args:
            current_plan: Current voyage plan
            constraints: Optimization constraints
            
        Returns:
            Dict: Optimization recommendations
        """
        try:
            if not self.client:
                return self._fallback_optimization_recommendations(current_plan, constraints)
            
            prompt = self._prepare_optimization_prompt(current_plan, constraints)
            response = self._get_ai_response(prompt, 'optimization_recommendations')
            
            return self._parse_optimization_recommendations(response)
            
        except Exception as e:
            self.logger.error(f"Error providing optimization recommendations: {str(e)}")
            return self._fallback_optimization_recommendations(current_plan, constraints)
    
    def chat(self, message: str, context: Optional[Dict] = None) -> str:
        """
        Chat with AI agent about voyage planning
        
        Args:
            message: User message
            context: Optional context about current voyage
            
        Returns:
            str: AI response
        """
        try:
            if not self.client:
                return self._fallback_chat_response(message)
            
            prompt = self._prepare_chat_prompt(message, context)
            response = self._get_ai_response(prompt, 'general_chat')
            
            return response
            
        except Exception as e:
            self.logger.error(f"Error in chat: {str(e)}")
            return self._fallback_chat_response(message)
    
    def _get_ai_response(self, prompt: str, task_type: str) -> str:
        """Get response from OpenAI API"""
        try:
            system_prompt = self.system_prompts.get(task_type, self.system_prompts['general_chat'])
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            self.logger.error(f"Error getting AI response: {str(e)}")
            raise
    
    def _prepare_voyage_analysis_prompt(self, voyage_data: Dict) -> str:
        """Prepare prompt for voyage analysis"""
        return f"""
        Please analyze the following voyage plan and provide insights:

        Voyage Data:
        {json.dumps(voyage_data, indent=2, default=str)}

        Please provide:
        1. Overall assessment of the voyage plan
        2. Key strengths and potential issues
        3. Specific recommendations for improvement
        4. Risk factors to consider
        5. Cost optimization opportunities
        6. Safety considerations

        Format your response as a structured analysis with clear sections.
        """
    
    def _prepare_weather_prompt(self, weather_data: Dict) -> str:
        """Prepare prompt for weather interpretation"""
        return f"""
        Please interpret the following weather data for maritime operations:

        Weather Data:
        {json.dumps(weather_data, indent=2, default=str)}

        Please provide:
        1. Overall weather assessment for maritime operations
        2. Specific risks and hazards
        3. Recommended operational adjustments
        4. Timing considerations
        5. Alternative route suggestions if needed

        Focus on practical implications for vessel operations.
        """
    
    def _prepare_risk_assessment_prompt(self, route_data: Dict, weather_data: Dict) -> str:
        """Prepare prompt for risk assessment"""
        return f"""
        Please assess the risks for the following route and weather conditions:

        Route Data:
        {json.dumps(route_data, indent=2, default=str)}

        Weather Data:
        {json.dumps(weather_data, indent=2, default=str)}

        Please provide:
        1. Risk assessment matrix
        2. High-risk areas and time periods
        3. Mitigation strategies
        4. Contingency planning recommendations
        5. Safety protocols to implement

        Focus on actionable risk management strategies.
        """
    
    def _prepare_optimization_prompt(self, current_plan: Dict, constraints: Dict) -> str:
        """Prepare prompt for optimization recommendations"""
        return f"""
        Please provide optimization recommendations for the following voyage plan:

        Current Plan:
        {json.dumps(current_plan, indent=2, default=str)}

        Constraints:
        {json.dumps(constraints, indent=2, default=str)}

        Please provide:
        1. Cost optimization opportunities
        2. Time efficiency improvements
        3. Fuel consumption optimization
        4. Safety enhancements
        5. Environmental considerations
        6. Specific actionable recommendations

        Prioritize recommendations by impact and feasibility.
        """
    
    def _prepare_chat_prompt(self, message: str, context: Optional[Dict] = None) -> str:
        """Prepare prompt for general chat"""
        context_str = ""
        if context:
            context_str = f"\n\nContext: {json.dumps(context, indent=2, default=str)}"
        
        return f"""
        User Question: {message}
        {context_str}

        Please provide a helpful and informative response about maritime voyage planning.
        """
    
    def _parse_voyage_analysis(self, response: str) -> Dict:
        """Parse AI response for voyage analysis"""
        try:
            # Try to extract structured data from response
            return {
                'analysis': response,
                'summary': self._extract_summary(response),
                'recommendations': self._extract_recommendations(response),
                'risks': self._extract_risks(response),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            self.logger.error(f"Error parsing voyage analysis: {str(e)}")
            return {
                'analysis': response,
                'timestamp': datetime.now().isoformat()
            }
    
    def _parse_weather_interpretation(self, response: str) -> Dict:
        """Parse AI response for weather interpretation"""
        return {
            'interpretation': response,
            'timestamp': datetime.now().isoformat()
        }
    
    def _parse_risk_assessment(self, response: str) -> Dict:
        """Parse AI response for risk assessment"""
        return {
            'assessment': response,
            'timestamp': datetime.now().isoformat()
        }
    
    def _parse_optimization_recommendations(self, response: str) -> Dict:
        """Parse AI response for optimization recommendations"""
        return {
            'recommendations': response,
            'timestamp': datetime.now().isoformat()
        }
    
    def _extract_summary(self, text: str) -> str:
        """Extract summary from AI response"""
        # Simple extraction - in practice, this would be more sophisticated
        lines = text.split('\n')
        for line in lines:
            if 'summary' in line.lower() or 'overall' in line.lower():
                return line
        return lines[0] if lines else ""
    
    def _extract_recommendations(self, text: str) -> List[str]:
        """Extract recommendations from AI response"""
        recommendations = []
        lines = text.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['recommend', 'suggest', 'should', 'consider']):
                recommendations.append(line.strip())
        return recommendations
    
    def _extract_risks(self, text: str) -> List[str]:
        """Extract risks from AI response"""
        risks = []
        lines = text.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['risk', 'hazard', 'danger', 'threat']):
                risks.append(line.strip())
        return risks
    
    # Fallback methods when AI is not available
    def _fallback_analysis(self, voyage_data: Dict) -> Dict:
        """Fallback analysis when AI is not available"""
        return {
            'analysis': 'AI analysis not available. Please review the voyage plan manually.',
            'summary': 'Manual review required',
            'recommendations': ['Review weather conditions', 'Check fuel consumption', 'Verify safety protocols'],
            'risks': ['Standard maritime risks apply'],
            'timestamp': datetime.now().isoformat()
        }
    
    def _fallback_weather_interpretation(self, weather_data: Dict) -> Dict:
        """Fallback weather interpretation"""
        return {
            'interpretation': 'Weather data available for manual review.',
            'timestamp': datetime.now().isoformat()
        }
    
    def _fallback_risk_assessment(self, route_data: Dict, weather_data: Dict) -> Dict:
        """Fallback risk assessment"""
        return {
            'assessment': 'Standard risk assessment protocols should be followed.',
            'timestamp': datetime.now().isoformat()
        }
    
    def _fallback_optimization_recommendations(self, current_plan: Dict, constraints: Dict) -> Dict:
        """Fallback optimization recommendations"""
        return {
            'recommendations': 'Consider standard optimization practices for maritime operations.',
            'timestamp': datetime.now().isoformat()
        }
    
    def _fallback_chat_response(self, message: str) -> str:
        """Fallback chat response"""
        return "I'm currently unable to provide AI-powered responses. Please consult maritime experts for voyage planning assistance."
    
    # System prompts
    def _get_voyage_analysis_prompt(self) -> str:
        return """You are an expert maritime voyage planning AI assistant. 
        Analyze voyage plans considering safety, efficiency, cost, and environmental factors. 
        Provide practical, actionable insights for maritime operations."""
    
    def _get_weather_interpretation_prompt(self) -> str:
        return """You are an expert maritime weather analyst. 
        Interpret weather data for maritime operations, focusing on safety and operational implications. 
        Provide clear, practical recommendations for vessel operations."""
    
    def _get_risk_assessment_prompt(self) -> str:
        return """You are an expert maritime risk assessor. 
        Evaluate risks for maritime routes considering weather, operational, and environmental factors. 
        Provide comprehensive risk management strategies."""
    
    def _get_optimization_prompt(self) -> str:
        return """You are an expert maritime operations optimizer. 
        Provide optimization recommendations for voyage planning considering multiple objectives. 
        Focus on practical, implementable solutions."""
    
    def _get_general_chat_prompt(self) -> str:
        return """You are a helpful maritime voyage planning assistant. 
        Provide accurate, practical advice about maritime operations, safety, and voyage planning. 
        Always prioritize safety and regulatory compliance.""" 