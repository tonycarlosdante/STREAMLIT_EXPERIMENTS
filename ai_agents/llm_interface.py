"""
LLM Interface for AI Agents
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Any, Union
import json
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.llm_config import (
    get_available_providers, 
    get_available_models, 
    get_provider_config,
    estimate_cost,
    DEFAULT_SETTINGS
)

class LLMInterface:
    """Interface for interacting with different LLM providers"""
    
    def __init__(self, provider: str = "openai", model: str = None, **kwargs):
        self.provider = provider
        self.config = get_provider_config(provider)
        self.model = model or self.config.get("default_model")
        self.settings = {**DEFAULT_SETTINGS, **kwargs}
        self.client = None
        
        # Initialize the appropriate client
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize the LLM client based on provider"""
        
        try:
            if self.provider == "openai":
                import openai
                api_key = os.getenv(self.config["api_key_env"])
                if api_key:
                    self.client = openai.OpenAI(api_key=api_key)
                else:
                    st.error(f"API key not found for {self.provider}")
            
            elif self.provider == "anthropic":
                import anthropic
                api_key = os.getenv(self.config["api_key_env"])
                if api_key:
                    self.client = anthropic.Anthropic(api_key=api_key)
                else:
                    st.error(f"API key not found for {self.provider}")
            
            elif self.provider == "google":
                import google.generativeai as genai
                api_key = os.getenv(self.config["api_key_env"])
                if api_key:
                    genai.configure(api_key=api_key)
                    self.client = genai.GenerativeModel(self.model)
                else:
                    st.error(f"API key not found for {self.provider}")
            
            elif self.provider == "ollama":
                # For Ollama, we'll use requests to interact with the local API
                import requests
                self.client = requests.Session()
            
        except ImportError as e:
            st.error(f"Required library not installed for {self.provider}: {str(e)}")
        except Exception as e:
            st.error(f"Error initializing {self.provider} client: {str(e)}")
    
    def generate_response(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate a response from the LLM"""
        
        if not self.client:
            return {
                "response": "LLM client not initialized. Please check your configuration.",
                "error": True,
                "tokens_used": 0,
                "cost": 0.0
            }
        
        try:
            if self.provider == "openai":
                return self._openai_generate(prompt, system_prompt, **kwargs)
            elif self.provider == "anthropic":
                return self._anthropic_generate(prompt, system_prompt, **kwargs)
            elif self.provider == "google":
                return self._google_generate(prompt, system_prompt, **kwargs)
            elif self.provider == "ollama":
                return self._ollama_generate(prompt, system_prompt, **kwargs)
            else:
                return {
                    "response": f"Provider {self.provider} not implemented",
                    "error": True,
                    "tokens_used": 0,
                    "cost": 0.0
                }
        
        except Exception as e:
            return {
                "response": f"Error generating response: {str(e)}",
                "error": True,
                "tokens_used": 0,
                "cost": 0.0
            }
    
    def _openai_generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Generate response using OpenAI"""
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=self.settings.get("temperature", 0.1),
            max_tokens=self.settings.get("max_tokens", 2000),
            **kwargs
        )
        
        # Calculate cost
        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens
        cost = estimate_cost(self.model, input_tokens, output_tokens)
        
        return {
            "response": response.choices[0].message.content,
            "error": False,
            "tokens_used": response.usage.total_tokens,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": cost
        }
    
    def _anthropic_generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Generate response using Anthropic Claude"""
        
        # Combine system prompt with user prompt for Claude
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\nHuman: {prompt}\n\nAssistant:"
        else:
            full_prompt = f"Human: {prompt}\n\nAssistant:"
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=self.settings.get("max_tokens", 2000),
            temperature=self.settings.get("temperature", 0.1),
            messages=[{"role": "user", "content": full_prompt}],
            **kwargs
        )
        
        # Calculate cost (approximate)
        input_tokens = response.usage.input_tokens
        output_tokens = response.usage.output_tokens
        cost = estimate_cost(self.model, input_tokens, output_tokens)
        
        return {
            "response": response.content[0].text,
            "error": False,
            "tokens_used": input_tokens + output_tokens,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": cost
        }
    
    def _google_generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Generate response using Google Gemini"""
        
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        
        response = self.client.generate_content(
            full_prompt,
            generation_config={
                "temperature": self.settings.get("temperature", 0.1),
                "max_output_tokens": self.settings.get("max_tokens", 2000),
            }
        )
        
        # Google doesn't provide detailed token usage, so we estimate
        estimated_tokens = len(full_prompt.split()) + len(response.text.split())
        cost = estimate_cost(self.model, estimated_tokens // 2, estimated_tokens // 2)
        
        return {
            "response": response.text,
            "error": False,
            "tokens_used": estimated_tokens,
            "input_tokens": estimated_tokens // 2,
            "output_tokens": estimated_tokens // 2,
            "cost": cost
        }
    
    def _ollama_generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Generate response using Ollama (local)"""
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system_prompt,
            "stream": False,
            "options": {
                "temperature": self.settings.get("temperature", 0.1),
                "num_predict": self.settings.get("max_tokens", 2000)
            }
        }
        
        response = self.client.post(
            f"{self.config['base_url']}/api/generate",
            json=payload,
            timeout=self.settings.get("timeout", 30)
        )
        
        if response.status_code == 200:
            result = response.json()
            return {
                "response": result.get("response", ""),
                "error": False,
                "tokens_used": 0,  # Ollama doesn't provide token counts
                "input_tokens": 0,
                "output_tokens": 0,
                "cost": 0.0  # Local models are free
            }
        else:
            return {
                "response": f"Ollama error: {response.status_code}",
                "error": True,
                "tokens_used": 0,
                "cost": 0.0
            }
    
    def analyze_data(self, data: pd.DataFrame, analysis_type: str = "general") -> Dict[str, Any]:
        """Analyze data using AI"""
        
        # Create data summary for the prompt
        data_summary = self._create_data_summary(data)
        
        # Create analysis prompt based on type
        if analysis_type == "general":
            prompt = f"""
            Please analyze the following dataset and provide insights:

            {data_summary}

            Please provide:
            1. Key observations about the data
            2. Notable patterns or trends
            3. Potential data quality issues
            4. Recommendations for further analysis
            5. Business insights (if applicable)

            Format your response in clear sections with bullet points where appropriate.
            """
        
        elif analysis_type == "statistical":
            prompt = f"""
            Please perform a statistical analysis of the following dataset:

            {data_summary}

            Please provide:
            1. Statistical summary and interpretation
            2. Distribution analysis
            3. Correlation insights
            4. Outlier detection
            5. Statistical significance of findings

            Use statistical terminology and provide specific numerical insights.
            """
        
        elif analysis_type == "business":
            prompt = f"""
            Please analyze this dataset from a business perspective:

            {data_summary}

            Please provide:
            1. Business KPI analysis
            2. Performance trends
            3. Opportunities for improvement
            4. Risk factors
            5. Actionable recommendations

            Focus on practical business insights and recommendations.
            """
        
        else:
            prompt = f"Please analyze this dataset: {data_summary}"
        
        system_prompt = """You are an expert data analyst with extensive experience in statistical analysis, 
        business intelligence, and data science. Provide clear, actionable insights based on the data provided."""
        
        return self.generate_response(prompt, system_prompt)
    
    def interpret_chart(self, chart_data: Dict[str, Any]) -> Dict[str, Any]:
        """Interpret a chart using AI"""
        
        prompt = f"""
        Please interpret the following chart data and provide insights:

        Chart Type: {chart_data.get('type', 'Unknown')}
        Title: {chart_data.get('title', 'Untitled')}
        Data Summary: {chart_data.get('summary', 'No summary available')}

        Please provide:
        1. What the chart shows
        2. Key trends and patterns
        3. Notable data points or anomalies
        4. Business implications
        5. Recommendations based on the visualization

        Focus on actionable insights that can be derived from this visualization.
        """
        
        system_prompt = """You are an expert in data visualization and chart interpretation. 
        Provide clear, insightful analysis of charts and their business implications."""
        
        return self.generate_response(prompt, system_prompt)
    
    def generate_insights(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Generate business insights based on context"""
        
        prompt = f"""
        Based on the following business context, please generate actionable insights:

        Business Type: {context.get('business_type', 'Unknown')}
        Focus Area: {context.get('focus_area', 'General')}
        Time Period: {context.get('time_period', 'Unknown')}
        Data Context: {context.get('data_context', 'No context provided')}
        Additional Context: {context.get('additional_context', 'None')}

        Please provide:
        1. Strategic insights
        2. Tactical recommendations
        3. Risk assessment
        4. Opportunity identification
        5. Next steps and action items

        Prioritize insights by impact and feasibility.
        """
        
        system_prompt = """You are a senior business consultant with expertise in data-driven decision making. 
        Provide strategic insights and actionable recommendations based on the business context and data provided."""
        
        return self.generate_response(prompt, system_prompt)
    
    def write_report(self, report_config: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a comprehensive report"""
        
        prompt = f"""
        Please write a comprehensive analytical report based on the following configuration:

        Report Type: {report_config.get('type', 'General Report')}
        Audience: {report_config.get('audience', 'General')}
        Length: {report_config.get('length', 'Standard')}
        Data Summary: {report_config.get('data_summary', 'No data provided')}
        Key Findings: {report_config.get('findings', 'No findings provided')}
        Custom Instructions: {report_config.get('instructions', 'None')}

        Please structure the report with:
        1. Executive Summary
        2. Data Overview
        3. Key Findings
        4. Analysis and Insights
        5. Recommendations
        6. Conclusion

        Tailor the language and depth to the specified audience and length requirements.
        """
        
        system_prompt = """You are an expert report writer with experience in business analysis and data reporting. 
        Create well-structured, professional reports that communicate insights clearly to the intended audience."""
        
        return self.generate_response(prompt, system_prompt)
    
    def _create_data_summary(self, data: pd.DataFrame) -> str:
        """Create a concise summary of the dataset for AI analysis"""
        
        summary_parts = []
        
        # Basic info
        summary_parts.append(f"Dataset Shape: {data.shape[0]} rows, {data.shape[1]} columns")
        
        # Column info
        summary_parts.append("Columns:")
        for col in data.columns:
            dtype = str(data[col].dtype)
            null_count = data[col].isnull().sum()
            unique_count = data[col].nunique()
            
            if pd.api.types.is_numeric_dtype(data[col]):
                mean_val = data[col].mean()
                summary_parts.append(f"  - {col} ({dtype}): {unique_count} unique, {null_count} nulls, mean={mean_val:.2f}")
            else:
                summary_parts.append(f"  - {col} ({dtype}): {unique_count} unique, {null_count} nulls")
        
        # Sample data
        summary_parts.append("\nSample Data (first 3 rows):")
        summary_parts.append(data.head(3).to_string())
        
        # Basic statistics for numeric columns
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            summary_parts.append("\nNumeric Column Statistics:")
            summary_parts.append(data[numeric_cols].describe().to_string())
        
        return "\n".join(summary_parts)

# Convenience functions for easy access
def get_llm_interface(provider: str = None, model: str = None, **kwargs) -> LLMInterface:
    """Get an LLM interface instance"""
    
    if provider is None:
        available_providers = get_available_providers()
        if available_providers:
            provider = available_providers[0]
        else:
            provider = "openai"  # Default fallback
    
    return LLMInterface(provider=provider, model=model, **kwargs)

def quick_analysis(data: pd.DataFrame, analysis_type: str = "general") -> str:
    """Quick data analysis using the default LLM"""
    
    llm = get_llm_interface()
    result = llm.analyze_data(data, analysis_type)
    
    if result.get("error"):
        return f"Error: {result['response']}"
    
    # Update cost tracking in session state
    if 'ai_cost' in st.session_state:
        st.session_state.ai_cost += result.get('cost', 0.0)
    
    return result['response']

def quick_chart_interpretation(chart_data: Dict[str, Any]) -> str:
    """Quick chart interpretation using the default LLM"""
    
    llm = get_llm_interface()
    result = llm.interpret_chart(chart_data)
    
    if result.get("error"):
        return f"Error: {result['response']}"
    
    # Update cost tracking in session state
    if 'ai_cost' in st.session_state:
        st.session_state.ai_cost += result.get('cost', 0.0)
    
    return result['response']
