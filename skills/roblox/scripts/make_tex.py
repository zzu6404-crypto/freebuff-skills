_C='mm';_B='RGBA';_A='RGB';import os,sys,random;from PIL import Image,ImageDraw,ImageFont,ImageFilter;out=sys.argv[1]if len(sys.argv)>1 else'tex';os.makedirs(out,exist_ok=True)
def _find_font():
	B=[os.environ.get('BLOCKY_FONT')]+['C:/Windows/Fonts/ariblk.ttf','C:/Windows/Fonts/arialbd.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf','/Library/Fonts/Arial Black.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf','/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf']
	for A in B:
		if A and os.path.exists(A):return A
FONT=_find_font()
def font(s):
	if FONT:
		try:return ImageFont.truetype(FONT,s)
		except Exception:0
	try:return ImageFont.load_default(size=s)
	except TypeError:return ImageFont.load_default()
def faces():
	I='tired';A=1024
	for C in('neutral','angry',I,'happy','shock','yell'):
		B=Image.new(_B,(A,A),(0,0,0,0))
		if C==I:
			J=ImageDraw.Draw(B);D,K=A*.5,(A*.415,A*.585);E,F=A*.09,A*.062
			for G in K:J.ellipse([G-E*1.1,D+F*.15,G+E*1.1,D+F*1.85],fill=(105,36,50,225))
			H=Image.new(_B,(A,A),(0,0,0,0));ImageDraw.Draw(H).ellipse([A*.425,A*.63,A*.575,A*.76],fill=(40,24,24,70));B.alpha_composite(H.filter(ImageFilter.GaussianBlur(12)))
		B.save(f"{out}/face_{C}_m.png")
def jersey():A=B=1024;D=Image.new(_A,(A,B),(26,32,52));C=ImageDraw.Draw(D);C.rectangle([0,0,A,60],fill=(70,230,255));C.rectangle([0,B*.92,A,B*.92+26],fill=(70,230,255));C.text((A/2,B*.22),'NIGHT OWLS',font=font(120),fill=(240,245,255),anchor=_C,stroke_width=6,stroke_fill=(70,230,255));C.text((A/2,B*.6),'09',font=font(380),fill=(240,245,255),anchor=_C,stroke_width=14,stroke_fill=(70,230,255));D.save(f"{out}/jersey.png")
def clock():A=Image.new(_A,(512,256),(12,6,8));B=ImageDraw.Draw(A);B.text((256,128),'3:47',font=font(170),fill=(255,60,40),anchor=_C);A=Image.alpha_composite(A.convert(_B),A.filter(ImageFilter.GaussianBlur(10)).convert(_B).point(lambda v:v//2)).convert(_A);A.save(f"{out}/clock.png")
def city():
	C=random.Random(4);E,B=2048,1024;I=Image.new(_A,(E,B),(20,18,52));F=ImageDraw.Draw(I)
	for D in range(B):G=D/B;F.line([0,D,E,D],fill=(int(30+60*G),int(20+10*G),int(70+40*G)))
	for M in range(120):A,D=C.randrange(E),C.randrange(int(B*.4));F.ellipse([A,D,A+3,D+3],fill=(255,255,255))
	A=0
	while A<E:
		H,J=C.randrange(90,220),C.randrange(250,800);F.rectangle([A,B-J,A+H,B],fill=(18,16,40))
		for K in range(B-J+20,B-10,34):
			for L in range(A+12,A+H-16,28):
				if C.random()<.45:F.rectangle([L,K,L+14,K+18],fill=C.choice([(255,220,120),(255,120,200),(120,230,255),(255,200,90)]))
		A+=H+C.randrange(4,20)
	I.save(f"{out}/city.png")
def poster():B=Image.new(_A,(600,900),(255,70,150));A=ImageDraw.Draw(B);A.ellipse([150,200,450,500],fill=(255,170,40),outline=(20,10,20),width=12);A.line([150,350,450,350],fill=(20,10,20),width=10);A.line([300,200,300,500],fill=(20,10,20),width=10);A.text((300,700),'HOOP\nDREAMS',font=font(90),fill=(255,255,255),anchor=_C,align='center');B.save(f"{out}/poster.png")
def patch():
	C=Image.new(_A,(360,200),(244,244,240));A=ImageDraw.Draw(C);A.rounded_rectangle([6,6,354,194],22,outline=(30,40,70),width=8)
	for B in(130,230):A.ellipse([B-42,58,B+42,142],fill=(30,40,70));A.ellipse([B-16,84,B+16,116],fill=(255,200,60))
	A.polygon([(166,120),(194,120),(180,150)],fill=(255,160,40));C.save(f"{out}/patch.png")
if __name__=='__main__':faces();jersey();clock();city();poster();patch();print('ok',out)