import base64
import time
import json
import gpiozero
from pathlib import Path

import cv2
from PIL import Image
from picamera2 import Picamera2, Preview
from openai import OpenAI

from pydub import AudioSegment
from pydub.playback import play

with open('env.json') as f:
    obj = json.load(f)
    api_key = obj['api-key']

CHUNK = 1024

button = gpiozero.Button(18)
client = OpenAI(api_key=api_key)

picam2 = Picamera2()
picam2.start_preview(Preview.NULL)
capture_config = picam2.create_still_configuration(buffer_count=2)
picam2.configure(capture_config)
picam2.start()

# Main code
while True:
    if button.is_active:
        # capture image
        frame = picam2.capture_array()
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        img_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        img_pil.save('./capture.jpg')

        picam2.stop()
        cv2.destroyAllWindows()

        with open("./capture.jpg", "rb") as image_file:
            image_data = base64.b64encode(image_file.read()).decode("ascii")

        response = client.responses.create(
            model="gpt-6-luna",
            service_tier="default",
            input=[
                {
                    "role": "developer",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "만약 이미지에서 문제가 식별 불가능하면 '다시 촬영해주세요'라고 출력. 문제가 식별 가능하면 정답의 번호만 아라비아 숫자로 출력",
                        }
                    ],
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": "이 이미지를 보고 답해 주세요."},
                        {
                            "type": "input_image",
                            "image_url": f"data:image/jpeg;base64,{image_data}",
                        },
                    ],
                },
            ],
        )

        answer_text = (response.output_text or "").strip()
        print(f"정답: {answer_text}")

        spoken_text = (
            f"정답은 {answer_text}번입니다."
            if answer_text.isdigit()
            else answer_text
        )

        speech_path = Path("answer.mp3")
        with client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=spoken_text,
            instructions="한국어로 읽어주세요.",
        ) as audio_resp:
            audio_resp.stream_to_file(speech_path)

        audio = AudioSegment.from_file("answer.mp3", format="mp3")
        print("오디오 출력")
        play(audio)

    time.sleep(0.1)
