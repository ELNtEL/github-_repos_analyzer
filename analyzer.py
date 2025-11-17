from api_client import GitHubAPIClient
from report import RepoAnalyzer

def main():
    # Get username from user
    username = input("Enter GitHub username: ")
    
    print(f"\nFetching repositories for {username}...")
    
    try:
        # Fetch data
        client = GitHubAPIClient(username)
        repos = client.get_user_repos()
        
        print(f"✓ Found {len(repos)} repositories\n")
        
        # Analyze and display
        analyzer = RepoAnalyzer(repos, username)
        analyzer.generate_terminal_report()
        
        # Ask if user wants to save report
        save = input("\nSave detailed report to file? (y/n): ")
        if save.lower() == 'y':
            analyzer.generate_file_report()
    
    except Exception as e:
        print(f"\n✗ Error: {e}")

if __name__ == "__main__":
    main()