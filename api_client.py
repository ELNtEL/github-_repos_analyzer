import requests
import time
 


class GitHubAPIClient:

    def __init__(self, username):
        self.username = username
        self.base_url = "https://api.github.com"
        self.session = requests.Session()

        self.session.headers.update({
            'User-Agent':'GitHub-Repo-Analyzer',
            'Accept': 'application/vnd.github.v3+json'
        })



    def get_user_repos(self):

        url = f"{self.base_url}/users/{self.username}/repos"
        repos = []
        page = 1


        while True:
            try:
                response = self.session.get(url, params={'page': page, 'per_page': 100})

                if response.status_code == 404:
                    raise Exception(f"User '{self.username}' not found")
                elif response.status_code == 403:
                    raise Exception("API rate limit exceeded. Wait an hour or use authentication")
                elif response.status_code != 200:
                    raise Exception(f"API error : {response.status_code}")
                page_repos= response.json()

                if not page_repos:
                    break
                repos.extend(page_repos)
                page += 1

                time.sleep(0.5)
            except requests.exceptions.RequestException as e:
                raise Exception(f"Network error : {e}")
        return repos




    def get_repo_languages(self, repo_name):

        url = f"{self.base_url}/repos/{self.username}/{repo_name}/languages"
        try:
            response = self.session.get(url)
            if response.status_code == 200:
                return response.json()
            return {}
        except requests.exceptions.RequestException:
            return {}    
