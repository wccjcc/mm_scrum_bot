import holidays
from datetime import datetime
from zoneinfo import ZoneInfo

# 한국 공휴일 정보 로드
kr_holidays = holidays.KR()
KST = ZoneInfo("Asia/Seoul")

# 업무일인지 확인하는 함수 
def is_working_day(now: datetime | None = None) -> bool:
    now = now or datetime.now(tz=KST)
    if now.weekday() >= 5:  # 5=토, 6=일
        return False
    if now.date() in kr_holidays:
        return False
    return True