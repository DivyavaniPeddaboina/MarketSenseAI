import os
from agent import get_llm, get_search_tool

llm = get_llm()
search_tool = get_search_tool()

def run_project(company):
    print(f"--- Step 1: Researcher Agent is working on {company} ---")
    
    # AGENT 1: Researcher Logic
    search_query = f"Latest technology innovations and projects at {company} 2025 2026"
    raw_research = search_tool.run(search_query)
    
    print("--- Step 2: Analyst Agent is processing research ---")
    
    # AGENT 2: Analyst Logic (Passing info from Agent 1 to Agent 2)
    prompt = f"""
    You are a Career Strategy Expert. 
    Based on this research about {company}: 
    {raw_research}
    
    Provide 3 impressive talking points for a candidate's interview at this company.
    """
    
    analysis = llm.invoke(prompt)
    return analysis.content

if __name__ == "__main__":
    target_company = "NVIDIA" # You can change this
    final_output = run_project(target_company)
    
    print("\n" + "="*30)
    print("FINAL INTERVIEW STRATEGY")
    print("="*30)
    print(final_output)