from dotenv import load_dotenv
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langchain_community.document_loaders import WebBaseLoader

load_dotenv()

def get_search_tool():
    search = TavilySearch(max_results = 5)
    return search

def get_scraper_tool():
    from langchain.tools import tool

    @tool
    def scrape_webpage(url: str) -> str:
        """Fetches and returns the full text content of webpage URL."""

        try:
            loader = WebBaseLoader(url)
            docs = loader.load()
            return docs[0].page_content[:3000]
        except Exception as e:
            return f"Error scraping page: {str(e)}"
    return scrape_webpage

def get_report_writer_tool(llm):

    @tool
    def write_research_report(research_data: str) -> str:
        """Takes raw research data and writes a structured report with 
        Title, Summary, Key Findings, Detailed Analysis and Sources."""

        prompt = f"""
        Based on the following research data, write a professional report with:
        
        # Title
        ## Summary (3-4 lines)
        ## Key Findings (bullet points)
        ## Detailed Analysis (2-3 paragraphs)
        ## Sources
        ## Date: {__import__('datetime').date.today()}
        
        Research Data:
        {research_data}
        """
        response = llm.invoke(prompt)
        return response.content
    return write_research_report


if __name__ == "__main__":
    from langchain_groq import ChatGroq
    import os
    
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        groq_api_key=os.environ["GROQ_API_KEY"],
        temperature=0
    )
    
    # Test search
    search = get_search_tool()
    results = search.invoke("Bitcoin price 2026")
    print("Search working:", len(results), "results")
    
    # Test scraper
    scraper = get_scraper_tool()
    page = scraper.invoke("https://python.org")
    print("Scraper working:", len(page), "characters")
    
    # Test report writer
    writer = get_report_writer_tool(llm)
    report = writer.invoke("Bitcoin is expected to reach $150,000 in 2026")
    print("Report writer working:")
    print(report)