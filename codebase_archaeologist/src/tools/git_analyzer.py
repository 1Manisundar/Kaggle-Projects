from typing import List, Dict, Any
import git
from collections import Counter
import os

class GitAnalyzer:
    def __init__(self, repo_path: str):
        try:
            self.repo = git.Repo(repo_path, search_parent_directories=True)
        except git.InvalidGitRepositoryError:
            self.repo = None

    def get_hotspots(self, limit: int = 10) -> List[Dict[str, Any]]:
        if not self.repo:
            return []

        # Analyze last 50 commits for changed files
        changes = []
        for commit in self.repo.iter_commits(max_count=50):
            changes.extend(commit.stats.files.keys())

        counter = Counter(changes)
        hotspots = counter.most_common(limit)
        
        return [{"file": file, "changes": count} for file, count in hotspots]

    def get_recent_activity(self, limit: int = 5) -> List[Dict[str, Any]]:
        if not self.repo:
            return []

        activity = []
        for commit in self.repo.iter_commits(max_count=limit):
            activity.append({
                "hash": commit.hexsha[:7],
                "message": commit.message.strip(),
                "author": commit.author.name,
                "date": commit.committed_datetime.isoformat()
            })
        return activity
