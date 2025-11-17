from collections import Counter
from datetime import datetime

class RepoAnalyzer:

    def __init__(self, repos,username):
        self.repos = repos
        self.username = username
    

    def get_language_stats(self):

        language_count = Counter()

        for repo in self.repos:
            language = repo.get('language')
            if language:
                language_count[language] += 1
            return language_count
    def get_total_stars(self):

        total = 0
        for repo in self.repos:
            total += repo['stargazers_count']
        return total
    def get_total_forks(self):

        total = 0
        for repo in self.repos:
            total += repo['forks_count']
        return total
    def get_most_starred_repos(self, limit=5):

        sorted_repos = sorted(self.repos, key=lambda repo: repo['stargazers_count'], reverse=True)
        return sorted_repos[:limit]
    def get_repo_sizes(self):

        total_kb = 0
        for repo in self.repos:
            total_kb += repo['size']
        return total_kb / 1024
    def get_recent_activity(self):
        sorted_repos = sorted(self.repos, key=lambda repo: repo['updated_at'], reverse=True)

        return sorted_repos[:5]
    def generate_terminal_report(self):
        """Generate a nice formatted report for terminal"""
        print("=" * 60)
        print(f"GitHub Analysis for: {self.username}")
        print("=" * 60)
        print(f"\nTotal Repositories: {len(self.repos)}")
        print(f"Total Stars: {self.get_total_stars()}")
        print(f"Total Forks: {self.get_total_forks()}")
        print(f"Total Size: {self.get_repo_sizes():.2f} MB")
        
        # Language breakdown
        print("\n" + "-" * 60)
        print("Languages Used:")
        print("-" * 60)
        language_stats = self.get_language_stats()
        for language, count in language_stats.most_common():
            print(f"  {language}: {count} repos")
        
        # Top starred repos
        print("\n" + "-" * 60)
        print("Top 5 Most Starred Repositories:")
        print("-" * 60)
        for i, repo in enumerate(self.get_most_starred_repos(), 1):
            print(f"  {i}. {repo['name']} - ⭐ {repo['stargazers_count']} stars")
        
        # Recent activity
        print("\n" + "-" * 60)
        print("Recently Updated:")
        print("-" * 60)
        for repo in self.get_recent_activity():
            updated = repo['updated_at'][:10]  # Get just the date part
            print(f"  {repo['name']} - Last updated: {updated}")
        
        print("\n" + "=" * 60)
    
    def generate_file_report(self, filename="report.txt"):
        """Save detailed report to a file"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"GitHub Repository Analysis\n")
            f.write(f"Username: {self.username}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Total Repositories: {len(self.repos)}\n")
            f.write(f"Total Stars: {self.get_total_stars()}\n")
            f.write(f"Total Forks: {self.get_total_forks()}\n")
            f.write(f"Total Size: {self.get_repo_sizes():.2f} MB\n\n")
            
            # All repos with details
            f.write("All Repositories:\n")
            f.write("-" * 60 + "\n")
            for repo in self.repos:
                f.write(f"\nName: {repo['name']}\n")
                f.write(f"  Description: {repo['description'] or 'No description'}\n")
                f.write(f"  Language: {repo['language'] or 'Not specified'}\n")
                f.write(f"  Stars: {repo['stargazers_count']}\n")
                f.write(f"  Forks: {repo['forks_count']}\n")
                f.write(f"  URL: {repo['html_url']}\n")
        
        print(f"\nDetailed report saved to: {filename}")
