import arxiv
import logging
from typing import List, Dict
import asyncio

logger = logging.getLogger(__name__)

class ArXivService:
    def __init__(self, max_results_per_topic: int = 2):
        self.max_results = max_results_per_topic

    async def search_papers(self, topics: List[str]) -> List[Dict]:
        """
        Searches ArXiv for papers based on a list of research subtopics.
        Uses a custom client with small page sizes to avoid rate limits.
        """
        all_papers = []
        
        # Create a client with a polite page size
        client = arxiv.Client(
            page_size=10,
            delay_seconds=3,
            num_retries=3
        )

        for topic in topics:
            try:
                logger.info(f"Searching ArXiv for topic: {topic}")
                search = arxiv.Search(
                    query=topic,
                    max_results=self.max_results,
                    sort_by=arxiv.SortCriterion.Relevance
                )
                
                # Fetch results using the polite client
                results = []
                # client.results is a generator, we wrap it in a thread
                def fetch_results():
                    return list(client.results(search))
                
                fetched_data = await asyncio.to_thread(fetch_results)
                
                for result in fetched_data:
                    results.append({
                        "title": result.title,
                        "summary": result.summary.replace("\n", " ")
                    })
                
                all_papers.extend(results)
                
                # Additional safety delay between different topics
                await asyncio.sleep(2)
                
            except Exception as e:
                logger.error(f"ArXiv search error for topic '{topic}': {e}")
                continue
            
        # Deduplicate by title
        unique_papers = {p['title']: p for p in all_papers}.values()
        return list(unique_papers)
