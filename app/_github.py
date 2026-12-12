import httpx

def issues_count(owner,repo):
    #constructing the url wherte we will fetch the data
    url = f"https://api.github.com/search/issues?q=repo:{owner}/{repo}+is:issue+is:open"

    #take 2 counts from json response total and with linked pr
    total = httpx.get(url).json()["total_count"]
    linked = httpx.get(url + "+linked:pr").json()["total_count"]
    
    return total,linked
