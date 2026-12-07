from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT=Path('/home/ubuntu/forest_carousel/2026-12-08')
FONT='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'

def make(slug, cards, accent):
    d=OUT/slug; d.mkdir(parents=True,exist_ok=True)
    for i,(headline,sub,scene) in enumerate(cards,1):
        im=Image.new('RGB',(1080,1080),(248,246,239)); dr=ImageDraw.Draw(im)
        dr.rectangle((0,0,1080,240),fill=accent)
        dr.ellipse((820,55,1030,265),fill=(255,255,255))
        f1=ImageFont.truetype(FONT,64); f2=ImageFont.truetype(FONT,38); f3=ImageFont.truetype(FONT,28)
        def wrap(text,font,maxw):
            lines=[]
            for part in text.split('\n'):
                cur=''
                for ch in part:
                    if dr.textlength(cur+ch,font=font)>maxw and cur:
                        lines.append(cur); cur=ch
                    else: cur+=ch
                if cur: lines.append(cur)
            return lines
        y=330
        for line in wrap(headline,f1,880):
            dr.text((100,y),line,font=f1,fill=(35,45,40)); y+=85
        y+=35
        for line in wrap(sub,f2,860):
            dr.text((100,y),line,font=f2,fill=(70,75,68)); y+=58
        dr.rounded_rectangle((100,760,980,920),radius=28,fill=(255,255,255),outline=accent,width=4)
        for j,line in enumerate(wrap(scene,f3,800)):
            dr.text((140,800+j*40),line,font=f3,fill=(50,55,50))
        dr.text((100,1000),f'{i:02d}  생각하는 숲',font=f3,fill=(100,105,95))
        im.save(d/f'{i:02d}.png',format='PNG')

make('224507337141',[
 ('숲놀이 뒤, 집에 오면\n무엇부터 할까?','아이와 돌아온 뒤 확인할 세 가지','밝은색 긴 옷 · 옷 세탁 · 샤워와 몸 확인'),
 ('나가기 전 옷차림','밝은색 긴 옷과 기피제','출발 전 아이 옷과 기피제를 챙겨요'),
 ('집에 도착하면','입었던 옷은 세탁하기','옷을 바로 세탁하고, 몸에 물린 흔적을 살펴요'),
 ('샤워하며 몸 살피기','귀가 후 몸을 확인해요','진드기 물린 흔적이 있는지 천천히 봐요'),
 ('증상이 생겼다면','야외활동 후 2주 안에 증상?','보호자가 판단하지 말고 의료기관을 찾아요'),
],(91,145,108))
make('224506718664',[
 ('나무껍질을 만지지 않고\n어떻게 비교할까?','초등 숲수업, 무늬 스케치','선·갈라짐·방향을 눈으로 보고 기록해요'),
 ('눈으로 본 모양을 그려요','기록지와 필기구만 준비','손대지 않고 보이는 선과 갈라짐을 표시해요'),
 ('두 기록을 나란히','같은 점과 다른 점 찾기','선의 방향과 갈라짐의 배치를 비교해요'),
 ('본 것과 짐작한 것','둘을 나눠 말해요','보이는 모양과 그 이유는 구분해서 이야기해요'),
 ('오늘 바로 해볼 일','안전한 자리에서 한 나무 스케치','내가 본 것 1가지와 더 알고 싶은 것 1가지를 적어요'),
],(109,139,171))
print('generated')
