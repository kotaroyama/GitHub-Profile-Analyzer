import os

import requests
from dotenv import load_dotenv

load_dotenv()

def get_most_used_language(repos):
    languages = {}
    for repo in repos:
        url = repo['languages_url']
        r = requests.get(url, headers={
            'Accept': 'application/vnd.github.json',
            'Authorization': f'Bearer {os.environ["GITHUB_TOKEN"]}'
        })
        data = r.json() # Dictionary of all languages and counts used in the repo
        for lang in data:
            if lang in languages:
                languages[lang] += data[lang]
            else:
                languages[lang] = data[lang]
    # If the user has 0 repos or languages data is empty
    if not languages:
        return 'N/A'
    most_used = max(languages, key=languages.get) # Get the key with the largest value in the dictionary
    return most_used

def get_total_stars(repos):
    total_stars = 0
    for repo in repos:
        total_stars += repo['stargazers_count']
    return total_stars

def get_github_info(username):
    '''
    Given a GitHub username, returns the number of repos, most used langauge
    and total stars
    
    :param username: a GitHub username
    '''
    url = f'https://api.github.com/users/{username}/repos?per_page=100'
    r = requests.get(url, headers={
        'Accept': 'application/vnd.github.json',
        'Authorization': f'Bearer {os.environ["GITHUB_TOKEN"]}'
    })

    # If the GitHub username doesnt exist
    if r.status_code == 404:
        print('It appears that the user doesn\'t exist')
        return

    data = r.json() # List of all the repositories for the given GitHub user

    # Construct return data
    num_of_repos = len(data)
    most_used_lang = get_most_used_language(data)
    total_stars = get_total_stars(data)
    results ={
        'num_of_repos': num_of_repos,
        'most_used_lang': most_used_lang,
        'total_stars': total_stars,
    }
    return results

def print_results(results):
    print(f"Number of repos: {results['num_of_repos']}")
    print(f"Most used language: {results['most_used_lang']}")
    print(f"Total stars: {results['total_stars']}")

def main():
    gh_username = input('Enter a GitHub username: ')
    results = get_github_info(gh_username)
    if results:
        print_results(results)

if __name__ == '__main__':
    main()