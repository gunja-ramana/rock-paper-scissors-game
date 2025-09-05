import randomp

def play():
    user=input("what's your choice rock 'r',paper 'p',scissors 's':")
    computer=random.choice(['r','p','r'])
    if computer==user:
        return "It's tie"
    if is_winner(user,computer):
        return "you won!"
    return "you lost!"




def is_winner(player,opponent):
    #r>s,s>p,p>r
    if(player =='r' and opponent=='s') or (player=='s' and opponent=='p')or (player=='p' and opponent=='r'):
        return True
print(play())
