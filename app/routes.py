from fastapi import APIRouter,Query,HTTPException
from urllib.parse import urlparse
from app._github import issues_count,filter_by_label
from app.schemas import UrlValidator
from pydantic import ValidationError
router = APIRouter()

@router.get('/issues/stats')
def showIssues(url_:UrlValidator=Query(...)):
    url = url_.url
    #Owner And repo extarctor froma url 
    path = urlparse(url).path
    parts = path.strip('/').split('/')

    #using the _github.py func to get teh count for issues by putting in extracted owner and repo name  
    tot_issue,linked_issue = issues_count(parts[0],parts[1].removesuffix(".git"))

    #percent of unclaimed issues calculation
    percent = (tot_issue -linked_issue)/tot_issue if tot_issue else 0
    per = f"{(percent)*100:.2f} %"
    return {"Total Issues":tot_issue,"Issues with a linked PR":linked_issue,"Percent Of unclaimed issues": per } 


@router.get('/issue/label')
def show_stat_with_label(repo_url:str=Query(...),label:str=Query(default="good first issue"),limit:int=Query(default=20,ge=1,le=100)):
    
    """
    FastAPI change its behaviour :

    Class alone → it opens it.
    Class with others → it doesn't.

    so now for the Query i cannot put class or it gives error as with multiple params fastapi doesnt open a Class
    """

    try:
        url = UrlValidator(url=repo_url).url
    except ValidationError:
        raise HTTPException(status_code=422,detail="Invalid Url")
    path = urlparse(url).path
    parts = path.strip('/').split('/') 
    response = filter_by_label(parts[0],parts[1].removesuffix(".git"),label,limit)
    if  not response:
        return {"message":"No Data Found",
                "in_limit":limit,
                "for_label":label           
                            } 
    return response
