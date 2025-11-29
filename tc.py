import random
import time
sentences=[
    "python is a backend language",
    "passion dreams and desires are never owned they are possesed",
    "world was never meant to be  you survive and leave eventually"
]
while True:
    players=input("enter the number of players")
    if players.isdigit():
        players=int(players)
        if 2<=players<=4:
            break
        else:
            print("you need atleast 2 players")
    else:
        print("enter a valid number")
players_time=[]    
total_problems=len(sentences)
selected_sentences=random.sample(sentences,total_problems)
for p in range(players):
    selected_sentences=random.sample(sentences,total_problems)
    print(f"player{p+1} turn is about to start ")
    print("buckle up for the typing test")
    time.sleep(2)
    wrong=0
    start_time=time.time()
    for i,sentence in enumerate(selected_sentences,start=1):
        print(f"sentece{i}:{sentence}")
        while True:
            user=input("type the above sentence").strip()
            if user.lower()==sentence.lower():
                 break
            else:
                 print("wrong . try again")
                 wrong+=1
        end_time=time.time()
        total_time=round(end_time-start_time,2)
    print(f"\nplayer {p+1} finished in {total_time} seconds with {wrong} wrong attempts")
    players_time.append((total_time))
print("\n"+"="*50)
print("                results")
print("="*50+"\n")
for t in players_time:
     print(f"player{p+1}:time={t}:wrong={wrong}")
min_timing=min(players_time)
winning_idx=players_time.index(min_timing)
print(f"player number {winning_idx+1} has won")
     



