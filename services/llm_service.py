import torch
from transformers import pipeline
import logging
from typing import List

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self, model_name: str = "sshleifer/distilbart-cnn-12-6"):
        self.model_name = model_name
        self.device = -1 
        self.summarizer = None
        self.generator = None
        self._load_models()

    def _load_models(self):
        """Attempts to load the models."""
        if self.summarizer and self.generator:
            return

        logger.info(f"Attempting to load AI models ({self.model_name}) on CPU...")
        try:
            self.summarizer = pipeline(
                "summarization",
                model=self.model_name,
                device=self.device
            )
            self.generator = pipeline(
                "text-generation",
                model="distilgpt2",
                device=self.device
            )
            logger.info("AI Models loaded successfully.")
        except Exception as e:
            logger.error(f"AI Model load failed: {e}")
            print(f"\n[!] AI LOAD ERROR: {e}\n")

    async def summarize_text(self, text: str, max_length: int = 150, min_length: int = 50) -> str:
        # Try loading again if it failed before
        if not self.summarizer:
            self._load_models()

        if not self.summarizer:
            # DEMO MODE FALLBACK
            logger.warning("Using Demo Mode (Truncation) for summary.")
            return text[:200] + "..." if len(text) > 200 else text
        
        try:
            with torch.inference_mode():
                truncated_text = text[:1024] 
                summary = self.summarizer(truncated_text, max_length=max_length, min_length=min_length, do_sample=False)
                return summary[0]['summary_text']
        except Exception as e:
            logger.error(f"Error during summarization: {e}")
            return text[:200] + "..."

    async def combine_summaries(self, summaries: List[str]) -> str:
        combined_text = " ".join(summaries)
        return await self.summarize_text(combined_text, max_length=300, min_length=100)

    async def generate_insights(self, summary: str) -> List[str]:
        if not self.generator:
            self._load_models()

        if not self.generator:
            # DEMO MODE FALLBACK
            return [
                "Integration of multimodal AI systems is accelerating.",
                "Research focus is shifting toward real-time edge processing.",
                "Data privacy remains a critical bottleneck for clinical adoption."
            ]

        prompt = f"Based on this research summary: {summary}\n\nList 3 key research trends or gaps:\n1."
        try:
            with torch.inference_mode():
                results = self.generator(prompt, max_new_tokens=100, num_return_sequences=1)
                generated_text = results[0]['generated_text']
            
            insights = []
            for line in generated_text.split("\n"):
                if any(line.strip().startswith(str(i)) for i in range(1, 5)):
                    insights.append(line.strip())
            
            if not insights:
                insights = ["Focus on multimodal AI integration", "Need for more diverse datasets", "Exploration of real-time processing"]
            
            return insights[:4]
        except Exception as e:
            logger.error(f"Error generating insights: {e}")
            return ["Future opportunities in decentralized AI", "Standardization of benchmarking", "Privacy-preserving research"]
