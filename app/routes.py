from fastapi import APIRouter
from urllib.parse import urlparse
from app._github import issues_count

router = APIRouter()

@router.get('/issues/stats')
def showIssues(url:str):

    #Owner And repo extarctor froma url 
    path = urlparse(url).path
    parts = path.strip('/').split('/')

    #using the _github.py func to get teh count for issues by putting in extracted owner and repo name  
    tot_issue,linked_issue = issues_count(parts[0],parts[1])

    #percent of unclaimed issues calculation
    percent = (tot_issue -linked_issue)/tot_issue
    per = f"{(percent)*100} %"
    return {"Total Issues":tot_issue,"Issues with a linked PR":linked_issue,"Percent Of unclaimed issues": per } 

    