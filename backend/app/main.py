from pathlib import Path
import json
from typing import Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DATA = Path(__file__).resolve().parent.parent / 'data' / 'demo.json'

def load_data() -> dict[str, Any]:
    return json.loads(DATA.read_text(encoding='utf-8'))

def save_data(data: dict[str, Any]) -> None:
    DATA.write_text(json.dumps(data, indent=2), encoding='utf-8')

def dashboard(data):
    students=data['students']; offers=data['offers']; drives=data['drives']
    return {
      'totalStudents':len(students)*208,
      'placementReady':782,
      'offersMade':421,
      'acceptedOffers':387,
      'avgPackage':'8.5 LPA',
      'placementRate':72,
      'atRisk':84,
      'unplaced':86,
      'trends':[{'month':m,'applied':a,'shortlisted':s,'selected':x} for m,a,s,x in [('Aug',55,40,18),('Sep',92,61,25),('Oct',108,76,34),('Nov',135,98,44),('Dec',158,116,61),('Jan',181,130,70)]],
      'branches':[{'name':'CSE','rate':78},{'name':'IT','rate':72},{'name':'ECE','rate':65},{'name':'EEE','rate':58},{'name':'ME','rate':52}],
      'skillGaps':[{'skill':'AWS','gap':65},{'skill':'Power BI','gap':51},{'skill':'SQL','gap':42},{'skill':'Communication','gap':38},{'skill':'Docker','gap':31}],
      'upcomingDrives':drives[:4]
    }

class DriveCreate(BaseModel):
    company: str = Field(min_length=2)
    role: str = Field(min_length=2)
    date: str
    time: str
    venue: str
    ctc: str = 'As per company'
    eligibility: str = 'Open to eligible students'
    skills: list[str] = []

class ScheduleCheck(BaseModel):
    company: str
    date: str
    time: str
    venue: str

class OfferUpdate(BaseModel):
    offer: str | None = None
    documents: str | None = None
    joining: str | None = None

app=FastAPI(title='CampusLink API', version='1.0.0', description='Demo API for the CampusLink placement platform')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173','http://127.0.0.1:5173'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

@app.get('/api/health')
def health(): return {'status':'ok','service':'CampusLink API'}

@app.get('/api/dashboard')
def get_dashboard(): return dashboard(load_data())

@app.get('/api/students')
def get_students(): return load_data()['students']

@app.get('/api/recruiters')
def get_recruiters(): return load_data()['recruiters']

@app.get('/api/drives')
def get_drives(): return load_data()['drives']

@app.post('/api/drives')
def create_drive(payload: DriveCreate):
    data=load_data(); new_id=max([d['id'] for d in data['drives']] or [0])+1
    drive={'id':new_id, **payload.model_dump(), 'status':'Upcoming'}
    data['drives'].append(drive); save_data(data)
    return drive

@app.get('/api/drives/{drive_id}/matches')
def matches(drive_id:int):
    data=load_data(); drive=next((d for d in data['drives'] if d['id']==drive_id),None)
    if not drive: raise HTTPException(404,'Drive not found')
    req=set(s.lower() for s in drive['skills'])
    result=[]
    for st in data['students']:
        skill_hits=sum(1 for s in st['skills'] if s.lower() in req)
        branch_ok = drive['company'] == 'Wipro' or st['branch'] in ('CSE','IT','ECE')
        score=min(98, max(35, round(45 + st['readiness']*0.35 + skill_hits*7 + (5 if branch_ok else 0))))
        gaps=[s for s in drive['skills'] if s.lower() not in {x.lower() for x in st['skills']}]
        result.append({'student':st['name'],'branch':st['branch'],'cgpa':st['cgpa'],'score':score,'strengths':st['skills'][:3],'gaps':gaps[:3],'reason':('Strong skill alignment and eligibility signals' if score>=80 else 'Needs improvement in one or more required areas')})
    return sorted(result,key=lambda x:x['score'],reverse=True)

@app.get('/api/schedules/conflicts')
def conflicts():
    return [{'id':1,'date':'2025-03-12','time':'10:00','company':'Infosys','venue':'Lab 2','severity':'High','message':'23 students overlap with the TCS drive.'},{'id':2,'date':'2025-03-18','time':'11:00','company':'Amazon','venue':'Auditorium A','severity':'Medium','message':'Venue is also requested by another assessment round.'}]

@app.post('/api/schedules/check')
def schedule_check(payload:ScheduleCheck):
    conflicts=[]
    data=load_data()
    for d in data['drives']:
        if d['date']==payload.date and d['time']==payload.time and (d['venue']==payload.venue or d['company']!=payload.company):
            conflicts.append({'drive':d['company'],'venue':d['venue'],'reason':'Time/venue overlap'})
    return {'conflict':bool(conflicts),'conflicts':conflicts,'suggestedTime':'14:00' if conflicts else payload.time}

@app.get('/api/offers')
def get_offers(): return load_data()['offers']

@app.patch('/api/offers/{offer_id}')
def update_offer(offer_id:int,payload:OfferUpdate):
    data=load_data(); offer=next((o for o in data['offers'] if o['id']==offer_id),None)
    if not offer: raise HTTPException(404,'Offer not found')
    for k,v in payload.model_dump(exclude_none=True).items(): offer[k]=v
    save_data(data); return offer

@app.get('/api/analytics')
def analytics():
    return {'placementRate':72,'avgPackage':8.5,'highestPackage':24,'unplaced':86,'conversionRate':72,'branchRates':{'CSE':78,'IT':72,'ECE':65,'EEE':58,'ME':52},'salaryTrend':[6.4,6.9,7.2,7.8,8.5],'recruiterEngagement':{'repeatHiring':68,'activeRecruiters':42,'newRecruiters':11}}

@app.get('/api/training-insights')
def training_insights():
    return [{'skill':'AWS / Cloud','demand':'High','studentCoverage':35,'action':'Run a 4-week cloud lab + certification cohort.'},{'skill':'Power BI','demand':'High','studentCoverage':49,'action':'Add analytics dashboard workshop.'},{'skill':'Communication','demand':'High','studentCoverage':62,'action':'Schedule mock interviews and group discussions.'},{'skill':'Docker','demand':'Medium','studentCoverage':44,'action':'Add deployment fundamentals module.'}]

@app.get('/api/notifications')
def notifications(): return load_data()['notifications']
