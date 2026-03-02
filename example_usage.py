"""
Example usage of the AI Service Recommendation Agent
Demonstrates how to use the agent programmatically (without API)
"""
from agent import RecommendationAgent
from database import Database
import json


def example_1_basic_search():
    """Example 1: Basic service search"""
    print("\n" + "="*60)
    print("Example 1: Basic Service Search")
    print("="*60)
    
    # Initialize agent
    agent = RecommendationAgent()
    
    # Search for web development services
    query = "web development"
    results = agent.get_recommendations(query, top_n=3)
    
    print(f"\nQuery: {results['query']}")
    print(f"Found {results['total_matches']} matches\n")
    
    for i, company in enumerate(results['recommended_companies'], 1):
        print(f"{i}. {company['company_name']}")
        print(f"   Rating: {company['rating']} | Experience: {company['experience_years']} years")
        print(f"   Reason: {company['reason']}\n")
    
    agent.close()


def example_2_multiple_queries():
    """Example 2: Test multiple query variations"""
    print("\n" + "="*60)
    print("Example 2: Multiple Query Variations")
    print("="*60)
    
    agent = RecommendationAgent()
    
    queries = [
        "build website",
        "AI development",
        "mobile app",
        "e-commerce solutions"
    ]
    
    for query in queries:
        results = agent.get_recommendations(query, top_n=2)
        print(f"\n📌 Query: '{query}'")
        print(f"   Normalized to: '{results['normalized_query']}'")
        
        if results['recommended_companies']:
            top_company = results['recommended_companies'][0]
            print(f"   Top Match: {top_company['company_name']} (Score: {top_company['composite_score']})")
    
    agent.close()


def example_3_add_new_company():
    """Example 3: Add a new company and search"""
    print("\n" + "="*60)
    print("Example 3: Add New Company")
    print("="*60)
    
    # Add new company to database
    db = Database()
    
    new_company = {
        "company_name": "DevOps Masters",
        "services_provided": ["DevOps", "CI/CD", "Cloud Infrastructure"],
        "rating": 4.7,
        "experience_years": 8,
        "description": "Expert DevOps consultancy specializing in automation and cloud infrastructure",
        "best_for": "DevOps transformation",
        "location": "Remote"
    }
    
    print(f"\nAdding company: {new_company['company_name']}")
    db.insert_company(new_company)
    db.close()
    
    # Rebuild index to include new company
    print("Rebuilding search index...")
    agent = RecommendationAgent()
    agent.rebuild_index()
    
    # Search for the new company
    results = agent.get_recommendations("DevOps services", top_n=3)
    
    print(f"\nSearch results for 'DevOps services':")
    for company in results['recommended_companies']:
        print(f"  - {company['company_name']} (Score: {company['composite_score']})")
    
    agent.close()


def example_4_detailed_analysis():
    """Example 4: Detailed analysis of recommendations"""
    print("\n" + "="*60)
    print("Example 4: Detailed Recommendation Analysis")
    print("="*60)
    
    agent = RecommendationAgent()
    
    query = "AI and machine learning"
    results = agent.get_recommendations(query, top_n=5)
    
    print(f"\nQuery: {query}")
    print(f"Total matches: {results['total_matches']}\n")
    
    print("Detailed Analysis:")
    print("-" * 60)
    
    for i, company in enumerate(results['recommended_companies'], 1):
        print(f"\n{i}. {company['company_name']}")
        print(f"   Services: {', '.join(company['services_provided'])}")
        print(f"   Rating: {company['rating']}/5.0")
        print(f"   Experience: {company['experience_years']} years")
        print(f"   Best For: {company['best_for']}")
        print(f"   Location: {company['location']}")
        print(f"   Similarity Score: {company['similarity_score']}")
        print(f"   Composite Score: {company['composite_score']}")
        print(f"   Recommendation: {company['reason']}")
    
    agent.close()


def example_5_compare_rankings():
    """Example 5: Compare different ranking configurations"""
    print("\n" + "="*60)
    print("Example 5: Compare Ranking Configurations")
    print("="*60)
    
    from ranking import RankingEngine
    from embeddings import EmbeddingEngine
    
    # Get search results
    agent = RecommendationAgent()
    query = "web development"
    normalized_query = agent.understand_query(query)
    search_results = agent.search_companies(normalized_query, top_k=10)
    
    # Test different ranking configurations
    configs = [
        ("Balanced", 0.5, 0.3, 0.2),
        ("Quality Focused", 0.3, 0.5, 0.2),
        ("Experience Focused", 0.3, 0.2, 0.5),
        ("Match Focused", 0.7, 0.2, 0.1)
    ]
    
    print(f"\nQuery: {query}")
    print("\nTop company with different ranking strategies:\n")
    
    for name, sim_w, rat_w, exp_w in configs:
        ranker = RankingEngine(sim_w, rat_w, exp_w)
        ranked = ranker.rank_companies(search_results, top_n=1)
        
        if ranked:
            top = ranked[0]
            print(f"{name:20} → {top['company_name']:25} (Score: {top['composite_score']:.3f})")
    
    agent.close()


def example_6_export_results():
    """Example 6: Export results to JSON"""
    print("\n" + "="*60)
    print("Example 6: Export Results to JSON")
    print("="*60)
    
    agent = RecommendationAgent()
    
    query = "mobile application development"
    results = agent.get_recommendations(query, top_n=5)
    
    # Export to JSON file
    filename = "recommendations_export.json"
    with open(filename, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Results exported to {filename}")
    print(f"  Query: {results['query']}")
    print(f"  Companies: {len(results['recommended_companies'])}")
    
    agent.close()


def run_all_examples():
    """Run all examples"""
    print("\n" + "🚀 AI Service Recommendation Agent - Usage Examples ".center(60, "="))
    
    try:
        example_1_basic_search()
        example_2_multiple_queries()
        example_3_add_new_company()
        example_4_detailed_analysis()
        example_5_compare_rankings()
        example_6_export_results()
        
        print("\n" + "="*60)
        print("✅ All examples completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("Make sure MongoDB is running and database is seeded.")


if __name__ == "__main__":
    print("\n⚠️  Prerequisites:")
    print("   1. MongoDB is running")
    print("   2. Database is seeded (run: python seed_data.py)")
    print()
    
    input("Press Enter to run examples...")
    run_all_examples()
