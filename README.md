# GitHub Activity CLI

A simple command-line interface to fetch and display recent GitHub user activity.

This is a roadmap.sh project https://roadmap.sh/projects/github-user-activity

## Features

- Fetch recent activity for any GitHub user
- Display activity in a clean, readable format
- Handle various GitHub event types (pushes, issues, stars, forks, etc.)
- Graceful error handling for invalid usernames and API failures
- No external dependencies - uses only Python standard library

## Usage

```bash
python main.py <username>
```

### Examples

```bash
# Fetch activity for a specific user
python main.py FekSake

# Example output:
# Fetching activity for GitHub user: FekSake
# Recent activity for GitHub user 'FekSake':
# 
# - Created branch 'main' in FekSake/CLI-Github-Activity
# - Pushed commits to FekSake/CLI-Task-Tracker
# - Made FekSake/CLI-Task-Tracker public
# - Pushed commits to FekSake/FekSake
```

## Supported Event Types

The CLI formats the following GitHub activity types:

- **Push Events**: Shows number of commits pushed to repositories
- **Issues**: Opening, closing, and other issue actions
- **Stars**: When users star repositories
- **Forks**: Repository forks
- **Pull Requests**: Opening, closing, and merging pull requests
- **Releases**: Creating and publishing releases
- **Repository Creation**: New repository creation
- **Branch/Tag Management**: Creating and deleting branches or tags

## Error Handling

The application handles various error scenarios:

- Invalid or non-existent usernames
- Network connectivity issues
- GitHub API rate limiting
- Invalid API responses

## Requirements

- Python 3.6 or higher
- Internet connection to access GitHub API

## Implementation Notes

- Uses GitHub API v3 (`https://api.github.com/users/<username>/events`)
- No external libraries required - built with Python standard library only
- Displays up to 10 most recent activities
- Includes proper User-Agent header as required by GitHub API
- Follows GitHub API best practices for error handling