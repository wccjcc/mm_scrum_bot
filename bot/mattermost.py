import os
import requests

class MattermostBot:
    def __init__(self):
        # WebHook URL 설정 
        url = os.environ.get("MATTERMOST_WEBHOOK_URL")
        if not url:
            raise RuntimeError("MATTERMOST_WEBHOOK_URL is not set")
        self.webhook_url = url

    # MM에 메세지 보내는 함수 (mention_channel : @channel 붙일지 여부)
    def send(self, text: str, *, mention_channel: bool = True, timeout_sec: int = 8) -> None:
        payload = {"text": f"@channel {text}" if mention_channel else text}
        r = requests.post(self.webhook_url, json=payload, timeout=timeout_sec)
        r.raise_for_status()