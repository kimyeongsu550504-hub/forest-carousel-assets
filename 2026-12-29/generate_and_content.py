from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, os

ROOT=Path('/home/ubuntu/forest_carousel/2026-12-29')
FONT=Path('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc')
if not FONT.exists():
    raise SystemExit('Korean font missing')

articles={
'224534382260': {
 'title':'4~5세와 숲에서 소리의 방향 찾기, 가까이 가지 않고 어떻게 들어볼까?',
 'link':'https://m.blog.naver.com/think-forest/224534382260',
 'threads':[
  '4~5세와 숲에서 소리를 관찰할 때는 정답을 맞히기보다 잠깐 멈춰 방향과 크기 변화를 들어봐. 소리를 따라가거나 생물·시설 가까이 갈 필요 없이, 지금 선 자리에서 시작하면 돼.',
  '“소리를 잘 들으려면 가까이 가야 하나요?” 아니야. 보호자 곁의 안전한 자리에서 어느 쪽으로 들렸는지, 커졌는지 작아졌는지를 말해보면 충분해.',
  '오늘 숲에서 잠깐 멈춰 아이와 귀 기울여봐. 들린 방향을 손가락으로 가리키고, 소리가 커졌는지 작아졌는지만 이야기해도 좋아. https://m.blog.naver.com/think-forest/224534382260'
 ],
 'cards':[
  ('숲에서 소리의 방향을\n어떻게 찾아볼까?','4~5세와 가까이 가지 않고 들어보기','안전한 자리에서 귀 기울이는 보호자와 아이','사운드 웨이브와 겨울 숲의 부드러운 초록'),
  ('먼저 멈춰서\n귀 기울여봐','걷던 흐름을 잠시 멈추기','보호자 곁에 서서 함께 듣는 아이','나무 사이에 잔잔한 파동을 표현'),
  ('어느 쪽에서\n들렸을까?','손가락이나 몸으로 방향을 가리켜요','소리가 난 방향을 가리키는 아이','왼쪽과 오른쪽 방향감을 주는 선'),
  ('소리가 커졌나?\n작아졌나?','변화를 말로 표현해요','정답 대신 크기 변화를 비교하는 장면','크기가 다른 두 개의 파동'),
  ('오늘은 선 자리에서\n한 번 들어보자','따라가지 않아도 관찰은 시작돼요','안전한 자리에서 귀 기울이는 모습','길을 벗어나지 않는 숲길과 작은 체크 표시'),
 ],
 'caption':'숲에서 아이와 잠시 멈추면 “저 소리는 어디서 나지?” 하는 궁금증이 생겨요.\n\n4~5세와 하는 소리 관찰은 소리의 이름을 맞히는 시간이 아니에요. 지금 있는 자리에서 어느 쪽으로 들렸는지, 소리가 커졌는지 작아졌는지를 느끼고 말해보는 놀이예요.\n\n소리를 따라가거나 생물·시설 가까이 다가가지 않아도 괜찮아요. 보호자 곁의 안전한 자리에서 먼저 들어봐요.\n\n원문\nhttps://m.blog.naver.com/think-forest/224534382260',
 'color':(57,104,83)
},
'224533695890': {
 'title':'초등 숲생태 관찰 수업, 같은 구역을 기호로 기록하면 무엇이 보일까?',
 'link':'https://m.blog.naver.com/think-forest/224533695890',
 'threads':[
  '숲에서 본 것을 오래 이야기하려면 기억만 붙잡기보다 같은 작은 구역을 같은 기호로 기록해봐. 다음에 다시 봤을 때 달라진 점뿐 아니라 그대로인 점도 비교할 수 있어.',
  '“기록을 글로 길게 써야 하나요?” 아니야. 아이들과 기호 범례를 하나 정하고, 안전한 작은 구역에서 보인 것을 표시하면 돼. 그림이나 기호도 관찰 기록이야.',
  '오늘 아이들과 한자리에 설 수 있는 작은 구역을 정해봐. 기호 하나를 함께 만들고, 보인 것을 표시한 뒤 다음 방문에 같은 자리에서 다시 비교해보자. https://m.blog.naver.com/think-forest/224533695890'
 ],
 'cards':[
  ('같은 구역을 기록하면\n무엇이 보일까?','초등 숲생태 관찰 수업','작은 구역을 함께 살피는 아이들','숲 바닥과 간단한 기호 메모'),
  ('관찰 구역은\n작게 정해요','한자리에서 눈으로 볼 수 있는 범위','안전한 장소 안에 작은 경계를 정하는 모습','네모난 관찰 구역과 나뭇잎'),
  ('기호 범례를\n함께 만들어요','아이들이 알아볼 표시 하나 정하기','아이들이 기호를 의논하는 장면','간단한 원·선·점 기호'),
  ('다음에 다시 보고\n비교해요','달라진 점과 그대로인 점','첫 기록과 다음 기록을 나란히 보는 모습','두 장의 기록지와 비교 화살표'),
  ('오늘은 작은 구역 하나를\n기록해보자','기억보다 눈앞의 장면부터','한 가지 기호로 기록을 시작하는 아이','연필과 기록지, 안전한 숲길'),
 ],
 'caption':'숲에서 무엇을 봤는지 수업 뒤에도 이어서 이야기하려면, 기억만으로는 놓치는 장면이 생겨요.\n\n아이들과 한자리에 서서 볼 수 있는 작은 구역을 정하고, 기호 범례를 함께 만들어보세요. 첫 기록과 다음 기록을 나란히 놓으면 달라진 점뿐 아니라 그대로인 점도 비교할 수 있어요.\n\n기록은 길게 쓰지 않아도 돼요. 아이들이 알아볼 수 있는 기호 하나부터 시작해요.\n\n원문\nhttps://m.blog.naver.com/think-forest/224533695890',
 'color':(65,99,145)
},
'224533215411': {
 'title':'숲교육포털 ‘탄소중립 실천을 위한 자연물 만들기’, 무료·계절 표기만으로 유아 신청을 정할 수 있을까?',
 'link':'https://m.blog.naver.com/think-forest/224533215411',
 'threads':[
  '숲교육포털의 ‘무료·영유아·봄·여름·가을’ 표기는 프로그램을 찾아보는 출발점이야. 하지만 이 정보만으로 우리 아이가 참여할 회차나 지금 신청 가능한지는 알 수 없어.',
  '“무료라고 적혀 있으면 바로 신청할 수 있나요?” 아니야. 참가비와 대상 범주를 보여주는 정보일 뿐이야. 회차 날짜, 모집 여부, 장소와 세부 조건은 상세 안내에서 다시 확인해봐.',
  '오늘 프로그램 하나를 골랐다면 이름만 보지 말고 회차 날짜, 모집 여부, 장소, 세부 연령을 차례로 확인해봐. 표기는 출발점, 결정은 상세 안내를 보고 해. https://m.blog.naver.com/think-forest/224533215411'
 ],
 'cards':[
  ('무료·계절 표기만 보고\n신청해도 될까?','숲교육포털 정보를 읽는 순서','프로그램 목록을 살펴보는 보호자','숲과 체크리스트를 연상시키는 차분한 배경'),
  ('영유아 표기','대상 범주를 먼저 확인해요','아이 연령 정보를 확인하는 보호자','작은 돋보기와 연령 카드'),
  ('무료 표기','참가비 정보부터 읽어요','참가비 항목을 확인하는 손과 메모','비용 항목과 별도 준비물 봉투'),
  ('계절 표기','운영 범위와 날짜는 달라요','봄·여름·가을 범위와 별도 일정표','계절 색 띠와 달력'),
  ('신청 전 상세 안내를\n다시 확인해봐','회차·모집·장소·연령을 살펴요','상세 안내를 차례로 확인하는 장면','체크리스트와 숲길 안내판'),
 ],
 'caption':'숲교육 프로그램을 찾을 때는 ‘무료’, ‘영유아’, ‘봄·여름·가을’ 같은 표시가 먼저 보여요.\n\n이 정보는 관심 프로그램을 좁혀보는 데 도움이 되지만, 특정 회차의 날짜나 지금 신청 가능한지는 알려주지 않아요. 참가비와 대상 범주를 본 뒤 회차 안내를 따로 확인해야 해요.\n\n신청 전에는 날짜, 모집 여부, 장소, 세부 연령을 차례로 살펴봐요.\n\n원문\nhttps://m.blog.naver.com/think-forest/224533215411',
 'color':(156,111,54)
}
}

def font(size): return ImageFont.truetype(str(FONT),size)
def wrap(draw,text,f,maxw):
    lines=[]
    for para in text.split('\n'):
        cur=''
        for ch in para:
            if cur and draw.textlength(cur+ch,font=f)>maxw:
                lines.append(cur); cur=ch
            else: cur+=ch
        lines.append(cur)
    return lines

def centered(draw,text,y,f,fill,maxw=900,spacing=12):
    lines=wrap(draw,text,f,maxw)
    boxes=[draw.textbbox((0,0),x,font=f) for x in lines]
    heights=[b[3]-b[1] for b in boxes]
    total=sum(heights)+spacing*(len(lines)-1)
    yy=y-total/2
    for line,h,b in zip(lines,heights,boxes):
        w=b[2]-b[0]
        draw.text(((1080-w)/2,yy),line,font=f,fill=fill)
        yy += h+spacing

def render(slug,a):
    out=ROOT/slug; out.mkdir(parents=True,exist_ok=True)
    bg=(247,245,237); accent=a['color']; dark=(33,43,38)
    for i,(headline,sub,scene,art) in enumerate(a['cards'],1):
        im=Image.new('RGB',(1080,1080),bg); d=ImageDraw.Draw(im)
        # text-free decorative illustration area
        d.rectangle((0,0,1080,170),fill=accent)
        d.ellipse((770,20,1110,360),fill=tuple(min(255,x+70) for x in accent))
        d.ellipse((70,690,380,1000),outline=tuple(min(255,x+35) for x in accent),width=6)
        d.arc((650,650,980,980),190,345,fill=tuple(min(255,x+35) for x in accent),width=7)
        for x,y,r in [(140,220,10),(220,290,7),(920,470,9),(820,560,6),(470,250,5)]:
            d.ellipse((x-r,y-r,x+r,y+r),fill=tuple(min(255,x+35) for x in accent))
        d.text((72,62),f'{i:02d}  생각하는 숲',font=font(28),fill='white')
        centered(d,headline,400,font(66),dark,900,14)
        centered(d,sub,650,font(38),accent,900,10)
        d.rounded_rectangle((80,790,1000,930),radius=28,fill='white',outline=accent,width=4)
        centered(d,scene,860,font(29),(65,70,65),800,6)
        d.text((72,1000),'아이의 속도로, 눈앞의 자연부터',font=font(25),fill=accent)
        im.save(out/f'{i:02d}.png',format='PNG',optimize=True)

for slug,a in articles.items(): render(slug,a)
(ROOT/'content.json').write_text(json.dumps(articles,ensure_ascii=False,indent=2))
print(json.dumps({'articles':len(articles),'images':sum(len(a['cards']) for a in articles.values()),'root':str(ROOT)},ensure_ascii=False))
