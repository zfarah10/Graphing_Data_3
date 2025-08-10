"""
Lab16_javascript_repos.py
Author: Zakarie Farah
Purpose: This program fetches the most-starred JavaScript repositories from GitHub and displays them in a bar chart.
Date: 08/08/2025
"""

import requests
import plotly.express as px

# GitHub API URL for Python repositories, sorted by stars
url = "https://api.github.com/search/repositories?q=language:python&sort=stars"
headers = {"Accept": "application/vnd.github.v3+json"}
response = requests.get(url, headers=headers)
print(f"Status Code: {response.status_code}")

# Convert the API response to a Python dictionary
data = response.json()

repo_names = []
repo_stars = []
repo_links = []

# Loop through each repo in the response and get its data
for repo in data.get('items', []):
    repo_names.append(repo.get('name', 'N/A'))
    repo_stars.append(repo.get('stargazers_count', 0))
    repo_links.append(repo.get('html_url', ''))

# Plot the results if we have data
if repo_names:
    chart_data = {
        "Repository": repo_names,
        "Stars": repo_stars,
        "Link": repo_links
    }
    fig = px.bar(
        chart_data,
        x="Repository",
        y="Stars",
        title="Most-Starred Python Repositories on GitHub",
        hover_name="Repository",
        hover_data={"Stars": True, "Link": True}
    )
    fig.update_layout(xaxis_tickangle=-40)
    fig.show()
else:
    print("No repository data found.")
