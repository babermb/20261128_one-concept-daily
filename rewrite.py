#!/usr/bin/env python3
"""
P005 language standard pass.

1. Removes every em dash and en dash from all content. Replaces with ordinary
   punctuation that people actually type.
2. Applies simpler, more direct definitions and explanations.
3. Adds reader-facing titles alongside the concept names.
4. Cuts length. Target is roughly 550 to 650 words, down from 800 to 920.
"""
import json, os, re, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(ROOT, "content_index.json")
CONTENT = os.path.join(ROOT, "content")

EM = chr(8212)
EN = chr(8211)


def strip_dashes(s):
    """Replace long dashes with punctuation a person would actually type."""
    if not isinstance(s, str):
        return s
    # ", word — word." patterns become commas or full stops
    s = s.replace(f" {EM} ", ", ")
    s = s.replace(f" {EN} ", ", ")
    s = s.replace(f"{EM} ", ", ")
    s = s.replace(f" {EM}", ",")
    s = s.replace(EM, ", ")
    s = s.replace(EN, "-")
    # tidy artefacts
    s = s.replace(", ,", ",").replace(",,", ",")
    s = s.replace(" ,", ",").replace(",.", ".")
    s = re.sub(r",\s*\.", ".", s)
    s = re.sub(r"\s{2,}", " ", s)
    s = re.sub(r",\s*$", ".", s)
    return s.strip()


def walk(o):
    if isinstance(o, str):
        return strip_dashes(o)
    if isinstance(o, list):
        return [walk(x) for x in o]
    if isinstance(o, tuple):
        return tuple(walk(x) for x in o)
    if isinstance(o, dict):
        return {k: walk(v) for k, v in o.items()}
    return o


# ---------------------------------------------------------------- rewrites
# Reader-facing titles and plain-language openings.
REWRITE = {
"LDR-001": {
 "reader_title": "How to build a team where people actually speak up",
 "definition": "Psychological safety means people on your team feel safe to speak up. They can ask a question, admit a mistake or disagree without being embarrassed or punished for it.",
 "thirty_sec": "Think about the last meeting where you spotted a problem and said nothing. Maybe you were not sure. Maybe the person you would have to contradict was your boss. Maybe you saw what happened to the last person who spoke up. Whatever the reason, what you knew never reached the decision. Now imagine everyone in that room doing the same thing, every week. The team ends up making worse decisions than its people are capable of. Psychological safety is simply what it takes for people to say the thing out loud.",
},
"LDR-002": {
 "reader_title": "How to hand over work without losing control of it",
 "definition": "Delegation means giving someone else responsibility for getting something done, while you stay answerable for the result. Abdication means handing over the work and walking away from what happens next.",
 "thirty_sec": "Most managers who think they are bad at delegating are making one of two mistakes. Either they hand over the task but keep making every decision about it, which wears out both people and is really just supervision. Or they hand it over completely and only reappear when something goes wrong, which feels to the other person like being set up to fail. Good delegation sits between the two. You give away the decision, you say clearly where the limits are, and you stay answerable for how it turns out.",
},
"LDR-003": {
 "reader_title": "How to give feedback that actually changes what people do",
 "definition": "Useful feedback tells someone exactly what they did, what effect it had, and arrives soon enough that they can still remember doing it.",
 "thirty_sec": "Most feedback fails for reasons you can predict. It arrives months later in a review, when the person can no longer remember the moment. It describes who they are instead of what they did, so it lands as a judgement on their character. It gets wrapped so gently in praise that the message disappears. Or it describes how you felt without saying what caused the feeling, leaving the other person to guess. Feedback that changes anything names one specific thing that happened, says what it led to, and arrives while the memory is still fresh.",
},
"CON-001": {
 "reader_title": "How to find the real problem before you solve the wrong one",
 "definition": "The problem behind the problem is the real cause sitting underneath whatever the client has asked you to fix. If you miss it, you can deliver the work, get paid for it, and change nothing.",
 "thirty_sec": "A client tells you what they want. Almost always, what they want is a solution they have already picked, for a problem they have already diagnosed. Both can be wrong, and they are often wrong in ways the client cannot see, because they are standing inside the thing causing the problem. Your value is not doing their chosen task faster or cheaper than they could. It is working out whether that task actually fixes what is broken, before anyone spends money finding out it does not.",
},
"CON-002": {
 "reader_title": "Why the scope conversation decides whether you make money",
 "definition": "Scoping is agreeing what work you will do, what you will not do, what you need from the client, and what happens when any of that changes. You either settle it before you start, or you settle it later and pay for it yourself.",
 "thirty_sec": "Almost every job that loses money was losing money from the day the scope was agreed. The work was not harder than expected. The boundary was never drawn. Nobody wrote down what was left out, what the client had to provide, or what would happen if an assumption turned out to be wrong. Then the job grew by small steps, each one too minor to argue about, until the profit was gone. The conversation that decides whether you make money is not the one about price. It is the one about limits.",
},
"CON-003": {
 "reader_title": "How to get to the answer in days instead of weeks",
 "definition": "Working from a hypothesis means you start by saying what you think the answer probably is, then design the quickest test that could prove you wrong. The alternative is gathering information first and hoping an answer turns up.",
 "thirty_sec": "There are two ways to tackle a hard question. You can collect everything that might matter and look for patterns. That feels thorough, and it is painfully slow, because there is no end to what might matter. Or you can say early and openly what you think the answer is, work out what evidence would prove you wrong, and go and get that. The second feels presumptuous. It is usually faster, more rigorous and easier for someone else to check, because at every point you know why you are looking at what you are looking at.",
},
"PSY-001": {
 "reader_title": "Why clever people switch off when you give them too much at once",
 "definition": "Cognitive load is how much your brain is holding at one moment. You can only hold a few things at a time, and once you go past that, you stop taking anything in.",
 "thirty_sec": "You can keep only a handful of things in mind at once. Not dozens. A handful. Everything you are trying to understand, every instruction you are following, every distraction you are pushing aside, all draws on that same small space. Once the total goes past what fits, you do not half understand. Understanding stops. What you usually feel is not confusion but frustration or tiredness. This is why a badly written instruction is harder than a genuinely difficult idea, why interruptions cost so much, and why the best thing any teacher, designer or writer can do is take out whatever is not needed.",
},
"PSY-002": {
 "reader_title": "Why your research keeps agreeing with you",
 "definition": "Confirmation bias is the habit of looking for, noticing and remembering whatever backs up what you already think, while paying far less attention to anything that argues against it.",
 "thirty_sec": "It is not that we refuse to look at evidence that disagrees with us. It is that we never quite get there. We search using words that assume our answer. We read the article that agrees with us closely and skim the one that does not. We hold the opposing study to a higher standard, finding real flaws we would never have gone looking for if it had agreed with us. Every step feels like ordinary careful thinking. What comes out is a conclusion that feels well researched but was mostly decided before the research started.",
},
"PSY-003": {
 "reader_title": "Why willpower fails and changing your kitchen works",
 "definition": "A habit is something you do automatically when a familiar trigger shows up. You barely decide to do it, and it sticks because something rewarding followed it last time.",
 "thirty_sec": "Habits run on a loop. Something in your surroundings sets it off, maybe a time of day, a place, a feeling, or whatever you just finished doing. The behaviour follows with little or no thinking. Something rewarding happens, and the link gets stronger. Here is why that matters. Willpower is the wrong tool, because willpower works on decisions, and a habit is exactly the thing that has stopped being a decision. If you want to change one, change what sets it off or what you get from it, rather than arguing with yourself every time it fires.",
},
}

# Shorten: drop the weakest item from the longer lists.
TRIM_FIELDS = ["why_matters", "signs", "risks", "actions", "if_affected"]
TRIM_TO = {"why_matters": 4, "signs": 5, "risks": 4, "actions": 5, "if_affected": 4}


def main():
    recs = json.load(open(IDX))
    changed = 0
    dashes_before = 0

    for r in recs:
        blob = json.dumps(r)
        dashes_before += blob.count(EM) + blob.count(EN)

        # 1. strip dashes everywhere
        for k, v in list(r.items()):
            r[k] = walk(v)

        # 2. apply plain-language rewrites
        if r["id"] in REWRITE:
            rw = REWRITE[r["id"]]
            r["reader_title"] = rw["reader_title"]
            r["definition"] = rw["definition"]
            r["thirty_sec"] = rw["thirty_sec"]
            changed += 1

        # 3. trim list length on rich concepts
        if r.get("format") == "rich":
            for f in TRIM_FIELDS:
                if f in r and isinstance(r[f], list):
                    r[f] = r[f][:TRIM_TO[f]]
            txt = " ".join([r["definition"], r["thirty_sec"], r["real_example"],
                            r["history"], r["personal"], r["workplace"],
                            r["misconception"]]
                           + r["why_matters"] + r["signs"] + r["risks"]
                           + r["actions"] + r["if_affected"])
            r["word_count"] = len(txt.split())
            r["read_mins"] = max(3, round(r["word_count"] / 200))

        r["language_standard"] = "v1.1 no-long-dash, plain English"

    json.dump(recs, open(IDX, "w"), indent=2)
    for r in recs:
        with open(os.path.join(CONTENT, f'{r["id"]}.json'), "w") as f:
            json.dump(r, f, indent=2)

    after = json.dumps(recs)
    print(f"records processed : {len(recs)}")
    print(f"long dashes before: {dashes_before}")
    print(f"long dashes after : {after.count(EM) + after.count(EN)}")
    print(f"plain-language rewrites applied: {changed}")
    rich = [r for r in recs if r.get("format") == "rich"]
    print("\nrich concept lengths after trim:")
    for r in rich:
        print(f"  {r['id']}  {r['word_count']:4d} words  {r['read_mins']} min")
    print(f"  average: {round(sum(r['word_count'] for r in rich)/len(rich))} words")


if __name__ == "__main__":
    main()
