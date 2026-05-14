import requests
import json
from datetime import datetime

class GitHubStatsAnalyzer:
    def __init__(self, username):
        self.username = username
        self.stats = self.get_stats()

    def get_stats(self):
        url = f'https://api.github.com/users/{self.username}'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def get_repos(self):
        url = f'https://api.github.com/users/{self.username}/repos'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def get_commit_history(self, repo_name):
        url = f'https://api.github.com/repos/{self.username}/{repo_name}/commits'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def analyze(self):
        if self.stats:
            print(f'Username: {self.stats["login"]}')
            print(f'Name: {self.stats["name"]}')
            print(f'Followers: {self.stats["followers"]}')
            print(f'Following: {self.stats["following"]}')
            print(f'Public Repos: {self.stats["public_repos"]}')
            print(f'Public Gists: {self.stats["public_gists"]}')
            repos = self.get_repos()
            if repos:
                for repo in repos:
                    print(f'Repo: {repo["name"]}')
                    commit_history = self.get_commit_history(repo["name"])
                    if commit_history:
                        for commit in commit_history:
                            print(f'Commit: {commit["sha"]}')
                            print(f'Date: {commit["commit"]["author"]["date"]}')
                            print(f'Message: {commit["commit"]["message"]}')
                            print('------------------------')
                        print('========================')
                return None

    def get_repo_stats(self, repo_name):
        url = f'https://api.github.com/repos/{self.username}/{repo_name}'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def get_issues(self, repo_name):
        url = f'https://api.github.com/repos/{self.username}/{repo_name}/issues'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def get_pulls(self, repo_name):
        url = f'https://api.github.com/repos/{self.username}/{repo_name}/pulls'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None

def main():
    username = input('Enter GitHub username: ')
    analyzer = GitHubStatsAnalyzer(username)
    analyzer.analyze()

if __name__ == '__main__':
    main()