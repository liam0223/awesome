import json
A,B,C,D,E='A_G2geSnTiO7Y.mp4','B_GTCs6nCJRv8.mp4','C_leMdAK9e-w8.mp4','D_p_kMpKR6Qrc.mp4','E_qilf4-BrP1c.mp4'
def c(s,a,b,see,cy,zoom=1.0,cx=0.5,**k):
    o={"src":s,"a":a,"b":b,"see":see,"cx":cx,"cy":cy,"zoom":zoom}; o.update(k); return o
Ac=lambda a,b,see:c(A,a,b,see,0.5,1.0)
Bc=lambda a,b,see,z=1.0,**k:c(B,a,b,see,0.4,z,**k)
Cc=lambda a,b,see:c(C,a,b,see,1.0,1.0)
Dc=lambda a,b,see:c(D,a,b,see,0.15,1.0)
Ec=lambda a,b,see:c(E,a,b,see,0.2,1.0)
M={"T":[c("_thumb.mp4",0,2,"썸네일 정지 컷 — A 0.5초(하늘색 줄무늬 검정 번역펜을 손에 비스듬히 크게 듦, 긴 화면 보임)",0.5,1.0,dur=0.7),
        Cc(0.0,0.8,"번역펜 화면에 기능 아이콘이 뜬 모습")],
"L1":[Bc(0.0,0.58,"영어 교과서 앞에서 아이가 머리를 감싸 쥠")],
"L1b":[Bc(0.6,1.47,"아이가 책 앞에서 머리를 감싸고 고개를 숙임")],
"L2":[Bc(1.5,2.95,"아이가 머리를 긁다가 턱 괴고 공책에 씀")],
"L3":[Ec(25.0,27.25,"모자 쓴 아이가 책상에서 책을 내려다보며 한 줄씩 읽음")],
"L4":[Bc(3.0,4.05,"영어 교과서 위에 번역펜이 놓여 있음",dur=1.1),Cc(1.0,1.5,"번역펜 화면 기능 버튼을 손가락으로 누름")],
"L5":[Ac(18.0,19.3,"번역펜을 손에 들고 크게 비스듬히 보여 줌")],
"L6":[Dc(0.3,2.05,"문제지 글줄 위로 펜을 대고 불빛이 켜진 채 그음")],
"L7":[Cc(5.6,7.0,"펜 화면에 번역 글이 뜸")],
"L8":[Ac(53.0,54.65,"펜 화면에 글이 떠 있는 모습을 손에 들고 보여 줌")],
"L9":[Ac(34.0,35.5,"카드 위 단어에 펜 끝을 세워 콕 댐")],
"L10":[Dc(2.15,4.35,"문제지 위에서 펜을 들고 화면에 결과를 띄움")],
"L11":[Ac(50.0,51.2,"카드 위 글줄에 펜을 대고 불빛이 켜짐")],
"L12":[Ec(10.0,11.3,"아이 손이 책 위에서 흰 펜을 쥠")],
"L13":[Ec(7.0,8.15,"아이가 책 글줄에 펜을 대고 불빛을 켜 긋기")],
"L13b":[Ec(8.2,9.8,"아이가 다음 줄로 펜을 옮겨 계속 읽음")],
"L14":[Cc(3.0,3.9,"원서 책 위에 펜을 댐")],
"L15":[Dc(9.0,9.95,"문제지에 연필로 답을 씀, 옆에 번역펜 화면")],
"L16":[Ac(44.0,45.2,"카드 글줄 위로 펜을 대고 씀")],
"L16b":[Ac(41.5,43.4,"펜을 세워 카드 글을 한 번에 쓱 그음")]}
R={"src_urls":{"A":"https://www.youtube.com/shorts/G2geSnTiO7Y","B":"https://www.youtube.com/shorts/GTCs6nCJRv8","C":"https://www.youtube.com/shorts/leMdAK9e-w8","D":"https://www.youtube.com/shorts/p_kMpKR6Qrc","E":"https://www.youtube.com/shorts/qilf4-BrP1c"},
"_note":"세로 1080×1920 유튜브 쇼츠 5편 · B 아래 자막 띠 → cy0.4 zoom1(아래 띠 밖) · B 4.1초부터 검은 화면이라 4.05초까지만 · C 위 글자 → 아래쪽만(cy1 zoom1) · D 아래 자막 → cy0.15 zoom1 · E 오른쪽 아래 틱톡 표시 → cy0.2 zoom1 · A 21~24초 워터마크·WORLD 상자 구간 안 씀",
"lines":M}
json.dump(R,open('재료.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
