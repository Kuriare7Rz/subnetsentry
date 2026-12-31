import sys; sys.path.insert(0,'.')
from sentry import score, report
def test_healthy():
    s={"lifecycle":"active","integration_readiness":100,"official_surface_count":3,"docs_url":"x","source_repo":"x","website_url":"x","contact_present":True,"gap_count":0,"github_last_push_at":"2026-12-30T00:00:00Z"}
    import datetime; sc,fl=score(s,datetime.datetime(2026,12,31,tzinfo=datetime.timezone.utc)); assert sc>=95 and not fl
def test_dead():
    sc,fl=score({"lifecycle":"parked","gap_count":9}); assert sc<20 and fl
def test_sort():
    rows=report([{"netuid":1,"lifecycle":"active"},{"netuid":2,"lifecycle":"parked"}]); assert rows[0]["netuid"]==2
