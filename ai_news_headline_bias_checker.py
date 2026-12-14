"""AI News Headline Bias Checker - loaded words, clickbait, caps/punctuation signals."""
import re
LOADED={"shocking","stupid","corrupt","disaster","miracle","destroy","slams","exposed","secret","lies","inhuman","pathetic","brilliant","perfect","worst","best ever"}
CLICKBAIT=[r"you won.t believe",r"what happens next",r"\d+ reasons",r"this one trick",r"doctors hate",r"gone wrong"]
ABSOLUTES={"always","never","everyone","nobody","all","none","every"}

def check(headline):
    words=re.findall(r"[a-z']+",headline.lower()); score=0; flags=[]
    hits=[w for w in words if w in LOADED]
    if hits: score+=18*len(hits); flags.append(f"loaded words: {', '.join(hits)}")
    for pat in CLICKBAIT:
        if re.search(pat,headline.lower()): score+=25; flags.append("clickbait pattern")
    caps=[w for w in headline.split() if len(w)>2 and w.isupper()]
    if caps: score+=10*len(caps); flags.append(f"ALL-CAPS: {', '.join(caps)}")
    if headline.count("!")>=1: score+=8*headline.count("!"); flags.append("exclamation marks")
    absol=[w for w in words if w in ABSOLUTES]
    if absol: score+=7*len(absol); flags.append(f"absolutes: {', '.join(absol)}")
    score=min(100,score)
    verdict="HIGH bias/clickbait" if score>=50 else "MODERATE" if score>=25 else "LOW - fairly neutral"
    return score,verdict,flags

def main():
    headlines=["SHOCKING secret exposed: corrupt leaders destroy everything!",
               "City council approves new library budget for 2027",
               "You won't believe what happens next in this cricket match!!",
               "Study finds regular exercise linked to better sleep in teens"]
    print("=== AI News Headline Bias Checker ===")
    for h in headlines:
        s,v,f=check(h)
        print(f"\n[{s:3d}/100] {v}\n  {h}")
        print(f"  Flags: {'; '.join(f) if f else 'none'}")

if __name__=="__main__": main()
