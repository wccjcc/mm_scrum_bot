SCRUM_LINK = "https://www.notion.so/Daily-Scrum-312322d9cf0c8080b27fff826c2021f6?source=copy_link"
JIRA_LINK = "https://ssafy.atlassian.net/jira/software/c/projects/S14P21C102/boards/12671"
def scrum_morning() -> str:
    return (
        "☀️ **아침 스크럼 리마인드 (08:50)**\n"
        "한 일 / 할 일 / 공유사항을 적어주세요! 굿뫄닝 \n"
        "입실체크도 잊지마세요~ \n"
        f"👉 [스크럼 링크]({SCRUM_LINK})"
    )

def scrum_night() -> str:
    return (
        "🌙 **내일 아침 스크럼 준비 리마인드 (21:30)**\n"
        "내일 한 일 / 할 일 / 공유사항을 적어주세요! JIRA도 확인 필수~ 굿나잉 \n"
        f"👉 [JIRA 링크]({JIRA_LINK})\n"
        f"👉 [스크럼 링크]({SCRUM_LINK})"
    )