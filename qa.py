import pygame
import random 
import time

QAeasy = {u'雪崩後的黃金救援時間為多久?':\
          [u'15分鐘', u'69分鐘', u'87分鐘'],\
          u'何者是雪崩逃生的重要裝備?':\
          [u'鏟雪工具', u'手機', u'防寒衣物'],\
          u'何者是雪崩的主要類型之一?':\
          [u'地層雪崩', u'土石雪崩', u'洪流雪崩'],\
          u'何者是雪崩前可能的預兆?':\
          [u'地面震動', u'眼皮狂跳', u'流星飛過'],\
          u'雪崩發生時，以下哪種行為最不建議？':\
          [u'站在雪崩底部觀察', u'迅速離開危險區域', u'使用避難器材'],\
          u'何者是預防雪崩的建議之一?':\
          [u'避免在冬天從事雪上活動', u'避免宿醉狀態', u'遠離潛在危險地區'],\
          u'在進行雪上活動時，為什麼要避免單獨行動?':\
          [u'有人共同應對意外', u'有人能聊天', u'小便有人能把風'],\
          u'在雪地中如何判斷積雪層是否不穩定?':\
          [u'使用雪崩危險度評估工具', u'觀察雲的變化', u'聽風的聲音'],\
          u'針對雪崩進行預防的訓練應包括什麼?':\
          [u'掌握基本的急救知識', u'發聲練習', u'硬舉'],\
          u'雪崩發生時，哪種動作可能增加生存機會?':\
          [u'盡量保持在雪面上', u'錄影上傳社群媒體', u'禱告'],\
          u'以下哪個季節是雪崩的風險最高？':\
          [u'冬天', u'夏天', u'秋天']}

QAmidd = {u'雪崩是指什麼現象?':\
          [u'雪層失去穩定性，形成大規模的雪塊滑落', u'雪花飄落', u'冰雹的堆積'],\
          u'雪崩預警等級通常是由誰發布?':\
          [u'政府機構', u'遊客中心', u'警察局'],\
          u'何種因素最容易引發雪崩？':\
          [u'暴風雪', u'高海拔', u'溫暖的天氣'],\
          u'什麼是雪崩遇難者的最大威脅之一?':\
          [u'缺氧', u'缺水', u'飢餓'],\
          u'以下哪項措施有助於預防雪崩？':\
          [u'避免人群聚集在雪崩易發區域', u'激發雪層', u'加大坡度'],\
          u'何種氣象條件可能增加雪崩發生的風險？':\
          [u'乾燥的寒冷天氣', u'溫暖潮濕的天氣', u'氣溫持續穩定的天氣'],\
          u'雪崩發生時，哪種警報系統可以提醒人們撤離危險區域？':\
          [u'警報器', u'閃光燈', u'煙火'],\
          u'何種地形特徵可能增加雪崩發生的風險?':\
          [u'陡峭的山坡', u'樹木稠密的區域', u'平坦的開闊區域'],\
          u'何種訓練對於雪崩地區的遊客是有益的?':\
          [u'急救培訓', u'滑雪技巧', u'水上運動'],\
          u'何者是觸發雪崩的可能因素?，下列非其主因':\
          [u'聲音', u'靜電', u'氣溫穩定的天氣'],\
          u'冰的密度是水的多少倍':\
          [u'0.91位', u'1倍', u'1.1倍'],\
          u'以下哪個地方不會發生雪崩':\
          [u'澳洲', u'加拿大', u'奧地利']}

QAhard = {u'雪崩黃金救援時間為15分鐘，下列非其主因?':\
          [u'二次崩塌', u'低溫影響', u'雪層硬化'],\
          u'雪崩發生時，最危險的區域通常位於何處?':\
          [u'雪崩源頭', u'雪崩底部', u'雪崩側面'],\
          u'下列哪一項非觸發雪崩的原因？':\
          [u'冰雹', u'大聲喧嘩', u'全球暖化'],\
          u'雪崩的速度最高可能達到多少公里/小時?':\
          [u'超過300', u'200-300', u'100-200'],\
          u'何種天氣現象可能使雪層變得更加穩定?':\
          [u'寒冷的氣溫', u'降雨', u'強風'],\
          u'什麼裝備是預防雪崩時被掩埋的重要用品?':\
          [u'氣囊背包', u'滑雪板', u'滑雪板'],\
          u'什麼裝備是雪崩後搜救隊必備的?':\
          [u'探針', u'水', u'恆溫器'],\
          u'什麼原因是主要導致雪崩時被埋的人缺氧?':\
          [u'雪層堆積', u'低溫', u'高海拔'],\
          u'什麼因素可能決定了雪崩的規模?':\
          [u'雪層厚度', u'雪崩速度', u'雪層顆粒的大小'],\
          u'何謂雪崩防護堤?':\
          [u'一種可以攔截雪崩的障礙物', u'一種減緩雪崩速度的裝置', u'一種預測雪崩的儀器']}

QAall = {**QAeasy, **QAmidd, **QAhard}

levels = ['easy', 'midd', 'hard']

class QA:
    def __init__(self, difficulty):  #, no_of_box=5
        self.difficulty = difficulty
        if difficulty == 1:
            # [easy, midd, diff]
            self.allocation = [4,1,0]
        elif difficulty == 2:
            self.allocation = [1,3,1]
        elif difficulty == 3:
            self.allocation = [0,3,2]
        
        self.shuffleQuestion()
        
    def shuffleQuestion(self):
        # initialize a list of question for a game
        
        # Shuffle questions
        easyQ = list(QAeasy.keys()).copy()
        middQ = list(QAmidd.keys()).copy()
        hardQ = list(QAhard.keys()).copy()
        for i in range(3):
            random.shuffle(easyQ)
            random.shuffle(middQ)
            random.shuffle(hardQ)
        self.questionList = easyQ[:self.allocation[0]] + middQ[:self.allocation[1]] +\
        hardQ[:self.allocation[2]]
        for i in range(3):
            random.shuffle(self.questionList)
        #print(self.questionList)
        
        # Record the difficulty of each questions
        self.questionDiff = []
        for q in self.questionList:
            if q in QAeasy.keys():
                self.questionDiff.append('easy')
            elif q in QAmidd.keys():
                self.questionDiff.append('midd')
            elif q in QAhard.keys():
                self.questionDiff.append('hard')
                
        # Shuffle answer for each question
        self.choices = []
        self.ansList = []
        for q in self.questionList:
            self.ansList.append(QAall[q][0])
            choices = QAall[q].copy()
            random.shuffle(choices)
            self.choices.append(choices)
        
        #return self.questionList, self.ansList
        
    def checkAns(self, index, ans, model_ans):
        now = time.time()
        if ans==model_ans:
            return now, True
            #self.reward_supply()
        elif ans!=model_ans and ans!=None:
            return now, False
        else:
            return now, None
