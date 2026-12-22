# DIY AI 안경 (프로토타입)

라즈베리파이와 카메라를 이용해 만든 AI 안경 프로토타입입니다. 문제의 이미지를 촬영하면 LLM이 제시한 정답을 음성으로 들을 수 있는 제품입니다.

Hardware: Raspberry Pi 5, Raspberry Pi Camera Module 2, switch button, 1k ohm resistor  
Software: Python, OpenCV, OpenAI API, PyAudio

## 작동방식

1. 브레드보드에 연결된 버튼을 눌러 사진을 찍습니다.
![img_readme_1](images/img_readme_1.jpg)

2. 사진이 OpenAI API로 전송됩니다.
![img_readme_2](images/img_readme_2.png)

3. '답은 [숫자]번입니다' 형식으로 답을 받습니다.
![img_readme_3](images/img_readme_3.png)

4. OpenAI gpt-4o-mini 모델의 TTS 기능으로 답변 텍스트를 음성으로 변환합니다.

5. 연결된 블루투스 안경으로 음성이 출력됩니다.  
"답은 3번입니다."

## 배경

2026년 '리트냥이' 사건과 그것이 수능에 미친 영향을 보고 나도 한 번 만들어 봐야겠다는 생각이 들었습니다. 처음에는 라즈베리파이 제로 2 WH 모델로 제작하여 안경에 어느정도 부착은 할 수 있게 만들려 했지만, 제로 모델을 구하기 어려워서 일단 집에 있는 파이 5로 구현해 보았습니다.

## 문제점

- 라즈베리파이 카메라 2의 초점 이슈 (해결됨): 이 카메라에는 자동으로 초점을 조정해주는 기능이 없습니다. 그래서 처음에는 카메라의 스펙이 충분한데도 문제가 잘 스캔되지 않아 당황했습니다. 이는 카메라 모듈에 달린 노브를 돌려 초점거리(depth of focus)를 줄여서 수정했습니다.
- 코드 자체의 문제: if문을 한 번 돌고 나면 Segmentation Fault가 뜨면서 프로그램이 종료됩니다. 해결 예정
