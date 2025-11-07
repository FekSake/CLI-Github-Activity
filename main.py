import sys
import json
import urllib.request
import urllib.error

def fetchGithubActivity(username):
    url = f"https://api.github.com/users/{username}/events"
    
    try:
        # Create request with User-Agent header (GitHub API requires this)
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'GitHub-Activity-CLI/1.0')
        
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                data = json.loads(response.read().decode('utf-8'))
                return data
            else:
                print(f"Error: HTTP {response.status}")
                return None
                
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Error: User '{username}' not found")
        elif e.code == 403:
            print("Error: API rate limit exceeded. Please try again later.")
        else:
            print(f"Error: HTTP {e.code} - {e.reason}")
        return None
    except urllib.error.URLError as e:
        print(f"Error: Network connection failed - {e.reason}")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid response from GitHub API")
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def formatActivityEvent(event):
    event_type = event.get('type', '')
    repo_name = event.get('repo', {}).get('name', 'Unknown')
    
    if event_type == 'PushEvent':
        commits = event.get('payload', {}).get('commits', [])
        commit_count = len(commits)
        if commit_count > 0:
            return f"- Pushed {commit_count} commit{'s' if commit_count != 1 else ''} to {repo_name}"
        else:
            # Sometimes push events have size instead of commits array
            size = event.get('payload', {}).get('size', 0)
            if size > 0:
                return f"- Pushed {size} commit{'s' if size != 1 else ''} to {repo_name}"
            else:
                return f"- Pushed commits to {repo_name}"
    
    elif event_type == 'IssuesEvent':
        action = event.get('payload', {}).get('action', 'unknown')
        if action == 'opened':
            return f"- Opened a new issue in {repo_name}"
        elif action == 'closed':
            return f"- Closed an issue in {repo_name}"
        else:
            return f"- {action.capitalize()} an issue in {repo_name}"
    
    elif event_type == 'WatchEvent':
        return f"- Starred {repo_name}"
    
    elif event_type == 'ForkEvent':
        return f"- Forked {repo_name}"
    
    elif event_type == 'CreateEvent':
        ref_type = event.get('payload', {}).get('ref_type', 'repository')
        if ref_type == 'repository':
            return f"- Created repository {repo_name}"
        elif ref_type == 'branch':
            branch = event.get('payload', {}).get('ref', 'unknown')
            return f"- Created branch '{branch}' in {repo_name}"
        elif ref_type == 'tag':
            tag = event.get('payload', {}).get('ref', 'unknown')
            return f"- Created tag '{tag}' in {repo_name}"
        else:
            return f"- Created {ref_type} in {repo_name}"
    
    elif event_type == 'DeleteEvent':
        ref_type = event.get('payload', {}).get('ref_type', 'unknown')
        ref = event.get('payload', {}).get('ref', 'unknown')
        return f"- Deleted {ref_type} '{ref}' in {repo_name}"
    
    elif event_type == 'PullRequestEvent':
        action = event.get('payload', {}).get('action', 'unknown')
        if action == 'opened':
            return f"- Opened a pull request in {repo_name}"
        elif action == 'closed':
            merged = event.get('payload', {}).get('pull_request', {}).get('merged', False)
            if merged:
                return f"- Merged a pull request in {repo_name}"
            else:
                return f"- Closed a pull request in {repo_name}"
        else:
            return f"- {action.capitalize()} a pull request in {repo_name}"
    
    elif event_type == 'ReleaseEvent':
        action = event.get('payload', {}).get('action', 'unknown')
        release_name = event.get('payload', {}).get('release', {}).get('tag_name', 'unknown')
        return f"- {action.capitalize()} release {release_name} in {repo_name}"
    
    elif event_type == 'PublicEvent':
        return f"- Made {repo_name} public"
    
    elif event_type == 'IssueCommentEvent':
        return f"- Commented on an issue in {repo_name}"
    
    elif event_type == 'PullRequestReviewEvent':
        action = event.get('payload', {}).get('action', 'unknown')
        return f"- {action.capitalize()} a pull request review in {repo_name}"
    
    elif event_type == 'PullRequestReviewCommentEvent':
        return f"- Commented on a pull request in {repo_name}"
    
    else:
        # Generic fallback for other event types
        return f"- {event_type.replace('Event', '')} in {repo_name}"


def displayActivity(events, username):
    if not events:
        print(f"No recent activity found for user '{username}'")
        return
    
    print(f"Recent activity for GitHub user '{username}':")
    print()
    
    # Display up to 10 most recent events
    for event in events[:10]:
        formatted_event = formatActivityEvent(event)
        print(formatted_event)


def main():
    """Main function to handle CLI arguments and orchestrate the application."""
    if len(sys.argv) != 2:
        print("Usage: python main.py <username>")
        print("       github-activity <username>")
        sys.exit(1)
    
    username = sys.argv[1].strip()
    
    if not username:
        print("Error: Username cannot be empty")
        sys.exit(1)
    
    print(f"Fetching activity for GitHub user: {username}")
    
    events = fetchGithubActivity(username)
    
    if events is not None:
        displayActivity(events, username)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()