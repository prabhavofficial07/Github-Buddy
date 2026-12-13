import httpx
from fastapi import HTTPException
def issues_count(owner,repo):
    #constructing the url wherte we will fetch the data
    url = f"https://api.github.com/search/issues?q=repo:{owner}/{repo}+is:issue+is:open"

    #take 2 counts from json response total and with linked pr
    try:
        res_total = httpx.get(url)
        res_linked = httpx.get(url + "+linked:pr")
        # Checking The response if its bad then going to exeptions
        res_total.raise_for_status()
        res_linked.raise_for_status()

        total = res_total.json()["total_count"]
        linked = res_linked.json()["total_count"]
    except httpx.TimeoutException :
        raise HTTPException(status_code=504, detail="GitHub took too long")
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail="Couldnt Connect ")
    except httpx.HTTPStatusError as e :
        if e.response.status_code == 422:
            raise HTTPException(status_code=404,detail="Repo Doesnt Exist Or Is Private")
        elif e.response.status_code == 429 or e.response.status_code == 403  :
            raise HTTPException(status_code=429,detail="Rate Limit Hit Please try again In a Minute")
        else :
            raise HTTPException(status_code=500,detail="Something Went Wrong")
    return total,linked

def filter_by_label(owner,repo,label,limit):
    URL = f'https://api.github.com/search/issues?q=repo:{owner}/{repo}+is:issue+is:open+label:"{label}"&per_page={limit}'
    try:
        res_total = httpx.get(URL)
        # Checking The response if its bad then going to exeptions
        res_total.raise_for_status()
        # filling up the needed ones
        items = []
        for issue in res_total.json()["items"]:
            items.append({
                "number": issue["number"],
                "title": issue["title"],
                "url": issue["html_url"],
            })
    except httpx.TimeoutException :
        raise HTTPException(status_code=504, detail="GitHub took too long")
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail="Couldnt Connect ")
    except httpx.HTTPStatusError as e :
        if e.response.status_code == 422:
            raise HTTPException(status_code=404,detail="Repo Doesnt Exist Or Is Private")
        elif e.response.status_code == 429 or e.response.status_code == 403  :
            raise HTTPException(status_code=429,detail="Rate Limit Hit Please try again In a Minute")
        else :
            raise HTTPException(status_code=500,detail="Something Went Wrong")
    return items
