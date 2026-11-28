#!/usr/bin/env python3
"""
Plain English pass over the 21 original concepts.
Applies the same standard Baber set: simple, direct, experience oriented,
no trailing clause whose subject the reader has to guess.
Adds a reader facing title to every concept.
"""
import json, os, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(ROOT, "content_index.json")
CONTENT = os.path.join(ROOT, "content")

R = {
"CYB-001": {
 "reader_title": "Why the account nobody checks is the one that gets you",
 "hook": "Most break-ins do not start with a genius hacker. They start with an account that could do far more than it ever needed to.",
 "what": "Least privilege means giving every person and every system exactly the access they need to do their job, and nothing more. You grant it for a reason, and you take it back when the reason ends.",
 "why": "When someone steals a login, the damage stops wherever that login stops. A marketing account that can only open marketing files is an annoyance. The same account with full admin rights is a very bad week.",
 "mistake": "Giving someone broad access for an urgent job and never taking it back. Temporary access with no end date is permanent access with good intentions.",
 "takeaway": "Access should be something you justify, not something people inherit.",
},
"CYB-002": {
 "reader_title": "How to build security that survives its own mistakes",
 "hook": "No single lock holds forever. Build as though each one will fail, because one of them will.",
 "what": "Defence in depth means stacking several independent protections, so that one failing does not let an attacker through. Some stop attacks, some spot them, some contain them, some help you recover.",
 "why": "One protection is tempting because it is cheap and looks complete. A firewall. A password. Antivirus. Each is a single hinge. With layers, an attacker has to beat several different things, often needing different skills and more time. Time is what lets you notice.",
 "mistake": "Buying several products that all guard the same step and calling it depth. Depth is measured across the attacker's path, not across your invoice.",
 "takeaway": "Assume every protection fails. Make sure no single failure is fatal.",
},
"CYB-003": {
 "reader_title": "Why smart people click on phishing emails",
 "hook": "The attachment is not the attack. The story that makes you open it is the attack.",
 "what": "Phishing is a con delivered by message. The working part is the story: something believable that makes you feel urgent, or scared, or that you are being asked by someone with authority. That feeling is what stops you checking.",
 "why": "Filters catch a lot, but a well written message reaches a real person every day. Training that focuses on spelling mistakes teaches people to spot bad phishing. Training that focuses on the story teaches them to spot good phishing.",
 "mistake": "Punishing staff who click. It does not stop people clicking. It stops people telling you, which is far worse.",
 "takeaway": "Teach people to notice the feeling the message creates, not just the spelling.",
},
"CYB-004": {
 "reader_title": "Not all two-factor logins protect you equally",
 "hook": "Turning on multi-factor is the best hour most people never get round to. But which second factor you pick decides how much protection you actually bought.",
 "what": "Multi-factor authentication means proving who you are in two different ways: something you know, something you have, or something you are.",
 "why": "Passwords leak constantly. A second factor makes stolen passwords much less useful. But the factors are not equal. Codes sent by text can be intercepted or redirected if someone takes over your phone number. Approval prompts can be beaten by sending so many that you eventually tap yes just to stop them. Passkeys and physical security keys are tied to the real website, so a fake site cannot use them.",
 "mistake": "Thinking multi-factor is on or off. Saying you have it can mean strong protection or very little, depending entirely on which factor you chose.",
 "takeaway": "Any second factor beats none. A phishing resistant one beats the rest.",
},
"CYB-005": {
 "reader_title": "The dangerous week starts when the fix comes out",
 "hook": "The risky period is not before a fix exists. It is the gap between the fix being published and you installing it.",
 "what": "Patching means installing the fixes software makers release for known weaknesses. The risky gap is the time between a fix becoming public and you applying it, when attackers know about the weakness and you still have it.",
 "why": "When a company publishes a patch, it also publishes a description of what was broken. Attackers read release notes. Automatic scanning for newly announced weaknesses often starts within hours. Most successful break-ins use a weakness that already had a fix available.",
 "mistake": "Putting patches off because the maintenance window is awkward. Attackers do not wait for your maintenance window.",
 "takeaway": "The clock starts when the fix is published, and you are racing it.",
},
"CYB-006": {
 "reader_title": "Three words that tell you what secure actually means",
 "hook": "Three words decide what secure means for any system you look after.",
 "what": "Confidentiality, integrity and availability are the three things security protects. Confidentiality means only the right people can read it. Integrity means nobody has changed it without permission. Availability means it works when you need it.",
 "why": "This helps because it forces you to choose. For a hospital monitor, availability matters most. For a payroll file, confidentiality. For a financial ledger or an electoral roll, integrity. Protecting one often costs you another, since heavy encryption and tight access can make things harder to reach. Knowing which matters most tells you which trade-off to accept.",
 "mistake": "Treating all three as equally important for every system. You end up with protection that is both heavy and badly aimed.",
 "takeaway": "Security is not one goal. It is three, and the order changes with the system.",
},
"CYB-007": {
 "reader_title": "A backup you have never restored is just a storage bill",
 "hook": "A backup you have never restored is not a backup. It is a hope with a monthly fee.",
 "what": "Backups protect you from losing data to a broken drive, a mistake, or an attack. Two numbers matter: how much recent work you can afford to lose, and how long you can afford to be down.",
 "why": "Modern ransomware hunts for connected backups and encrypts those first. A backup you can reach with the same login as your live system shares its fate. That is why one copy needs to sit somewhere that cannot be reached or deleted from the main system, and why you have to practise the restore. Plenty of organisations discover at the worst possible moment that their backups were incomplete, corrupted, or would take three weeks.",
 "mistake": "Watching that the backup job says success, while never checking the data it produced is usable.",
 "takeaway": "You do not have backups. You have restores, and only the ones you have tested.",
},
"AI-001": {
 "reader_title": "Why AI cannot count the letters in a word",
 "hook": "A language model does not see words. It sees tokens, and that one fact explains a lot of its odd behaviour.",
 "what": "A token is a piece of text, often a whole common word, sometimes part of one, sometimes a few characters. Before the model does anything, your text is chopped into tokens and each becomes a number. The model then guesses the next token, over and over.",
 "why": "This explains why models struggle to count letters, why some languages cost more to process than English, why unusual names come out mangled, and why price and memory limits are counted in tokens rather than words. It also explains why a short looking prompt can be expensive, since code and tables break into far more tokens than plain writing.",
 "mistake": "Assuming the model reads words and letters the way you do. It works on patterns between chunks of text.",
 "takeaway": "Tokens are the unit of cost, the unit of memory, and the reason behind several famous failures.",
},
"AI-002": {
 "reader_title": "Why AI makes things up and sounds certain doing it",
 "hook": "A language model is not looking up a fact and occasionally getting it wrong. It is writing text that sounds right, and facts are just one kind of sounding right.",
 "what": "A hallucination is when a model produces confident, fluent text that is not based on anything and is not true. It happens because the model's whole job is to produce likely next words, not verified ones.",
 "why": "Understanding this changes how you handle it. You cannot instruct it away completely, because it is not a fault sitting on top of an otherwise truthful system. You reduce it by changing the task: give the model the source material, limit what it can say, ask it to point at the text you supplied, and check the result yourself. Sounding confident proves nothing. The most certain sounding paragraph carries no more guarantee than the least.",
 "mistake": "Reading confidence as accuracy. In generated text, the two have nothing to do with each other.",
 "takeaway": "Give the model real sources, or accept that you are reading fluent guesswork.",
},
"AI-003": {
 "reader_title": "The cheapest way to make AI useful on your own documents",
 "hook": "The cheapest way to make a model useful on your own information is not to retrain it. It is to hand it the right page first.",
 "what": "Retrieval augmented generation, usually shortened to RAG, finds the relevant passages in your own documents and puts them in front of the model before it answers. The model then writes from what you gave it rather than from memory.",
 "why": "This fixes three problems at once. The model does not know your private information, its training stopped at some point in the past, and it cannot normally cite anything. Retrieval gives it current, private, citable material. It also makes the whole thing checkable, because you can look at what was retrieved and judge whether the answer follows from it.",
 "mistake": "Blaming the model for a wrong answer when the search step handed it the wrong pages. Check the retrieval first.",
 "takeaway": "If the right passage never reached the model, no amount of clever prompting will save the answer.",
},
"AI-004": {
 "reader_title": "Three ways to change what AI does, and when to use each",
 "hook": "There are three ways to change what a model does, and they differ in cost by about a thousand times. Most teams reach for the expensive one first.",
 "what": "Pre-training builds the model's general ability from enormous amounts of text. Fine-tuning adjusts an existing model using a smaller, focused set of examples. Prompting changes only what you type, leaving the model untouched.",
 "why": "They solve different problems. Prompting and retrieval change what the model knows right now and how it responds. Fine-tuning changes style, format and how reliably it does one particular job. Neither prompting nor fine-tuning is a good way to put facts into a model. Teams often try to fine-tune knowledge in when retrieval would have been faster, cheaper and checkable.",
 "mistake": "Fine-tuning to teach facts. Facts change. The model's weights do not, unless you train it again.",
 "takeaway": "Match the tool to the gap: prompting for behaviour, retrieval for knowledge, fine-tuning for form.",
},
"AI-005": {
 "reader_title": "AI learns from the past, including the parts we regret",
 "hook": "A model trained on the past will repeat the past, including the bits you would rather not repeat.",
 "what": "Algorithmic bias means a system produces consistently unfair results for some groups of people. It gets in through the training data, through how the question was framed, through what the system was told to predict, and through how it ends up being used.",
 "why": "Bias is rarely deliberate and almost never visible in the code. A hiring model trained on who was hired before learns who was hired before. A credit model using postcodes can carry decades of disadvantage without ever looking at race. Because it works through statistics, the harm spreads quietly and consistently, which is what makes it more dangerous than one person's prejudice.",
 "mistake": "Deleting race or gender from the data and declaring the system fair. Other fields stand in for them.",
 "takeaway": "Fairness is about the results people get, measured group by group, not about what you intended.",
},
"AI-006": {
 "reader_title": "When AI stops answering and starts doing things",
 "hook": "A chatbot answers. An agent does. That one difference changes the whole risk conversation.",
 "what": "An AI agent joins a model to tools, memory and a loop, so it can plan, use other systems, look at what happened, and keep going until the job is done or it hits a limit.",
 "why": "Ability and exposure rise together. The moment a model can send an email, write to a database or spend money, a wrong answer becomes a wrong action, and mistakes pile up across the steps. Agents also inherit a nasty problem: text they read can contain instructions, and they may follow them. The skill that matters here is limiting what the agent can do, not expanding it.",
 "mistake": "Giving an agent wide permissions while prototyping and carrying those same permissions into production.",
 "takeaway": "The hard part of agents is not getting them to act. It is deciding what they may not do.",
},
"AI-007": {
 "reader_title": "Why AI ignores the middle of your long prompt",
 "hook": "A bigger context window means the model can read more. It does not mean it reads all of it with equal care.",
 "what": "The context window is the most text a model can consider at once, counting your instructions, anything you pasted in, and the answer it writes.",
 "why": "Researchers keep finding the same thing: models pay most attention to what is at the start and the end of a long block, and least to what sits in the middle. In practice, burying your most important instruction halfway through a very long prompt is a common reason it gets ignored. Long prompts also cost more and run slower, so filling the window just because you can is rarely the best move.",
 "mistake": "Assuming that because something fits in the window, it was read as carefully as everything else.",
 "takeaway": "Where you put it matters. Room to read is not the same as attention.",
},
"STR-001": {
 "reader_title": "If your strategy upsets nobody, it is not a strategy",
 "hook": "A plan that upsets nobody, leaves nothing out and keeps every department happy is not a strategy. It is a budget with adjectives.",
 "what": "Strategy is a set of choices about where you will compete and how you will win. It is defined as much by what you deliberately refuse to do as by what you aim for. The test is whether it rules anything out.",
 "why": "Organisations drift into adding things, because adding an idea makes allies and cutting one makes enemies. You end up with a long list of commitments and nothing concentrated enough to work. Real strategy accepts being worse at some things so you can be clearly better at the thing that matters.",
 "mistake": "Mistaking ambition for strategy. Becoming the market leader is a goal. There is no choice in it.",
 "takeaway": "If it rules nothing out, it is not a strategy.",
},
"STR-002": {
 "reader_title": "Why some industries grow fast and still make no money",
 "hook": "The question is not whether your industry is attractive. It is who keeps the money when it is.",
 "what": "Five Forces looks at an industry through five pressures: how much power your buyers have, how much your suppliers have, how easily new competitors can enter, whether something else could replace what you sell, and how hard existing rivals fight.",
 "why": "What this really tells you is where the profit collects along a chain. An industry can grow fast while nearly all the margin flows to one powerful supplier, or to customers who can switch for free. Airlines show it exactly: huge revenue, weak position against aircraft makers, fuel suppliers, airports and price comparing passengers. Growing and making money are two different questions.",
 "mistake": "Drawing a five box diagram that describes the industry and changes no decision. The output should be an action, not a picture.",
 "takeaway": "Structure decides who keeps the money. Find the pressure that caps your margin.",
},
"STR-003": {
 "reader_title": "Nobody buys your product, they hire it for a job",
 "hook": "People do not buy a product. They hire it to get something done.",
 "what": "Jobs to Be Done looks at demand through what the customer is trying to achieve in their situation, including how they want to feel and how they want to be seen, rather than through who they are.",
 "why": "Knowing someone's age and income tells you who they are. It rarely tells you why they bought today instead of last year. The job tells you what triggered it. It also shows you who you are really competing with: the real rival to a language app might be a podcast, a class, or doing nothing at all. Most products lose to doing nothing, and doing nothing never appears on a competitor chart.",
 "mistake": "Writing the job as a feature in disguise. Wants a faster dashboard is a feature request. Needs to justify last quarter's spend before Thursday is a job.",
 "takeaway": "Understand what people are trying to get done, and your list of competitors changes shape.",
},
"STR-004": {
 "reader_title": "The money is gone either way, so stop counting it",
 "hook": "The money is already spent. The only question left is what the next pound buys you.",
 "what": "A sunk cost is money or time already spent that you cannot get back. The sunk cost trap is carrying on with something because of what you have already put in, rather than because of what you still stand to gain.",
 "why": "This hits hardest exactly where it costs most: big projects, long careers, public promises. It gets worse when stopping would look like admitting a mistake. So organisations keep funding things whose remaining value no longer covers their remaining cost, while genuinely promising work goes unfunded. The discipline is to judge every decision from today forward.",
 "mistake": "Calling an escalating commitment perseverance. Sticking with a reachable goal is a virtue. Sticking with an unreachable one is just expensive.",
 "takeaway": "Decide forward. The past is information, not an obligation.",
},
"STR-005": {
 "reader_title": "Why a big market is not the same as an opportunity",
 "hook": "A big market is not an opportunity. It is a number that makes a slide feel better.",
 "what": "Total addressable market is everything, if you somehow won the lot. Serviceable addressable market is the part your product and your location can actually reach. Serviceable obtainable market is what you could realistically win, given competitors, capacity and how you sell.",
 "why": "These numbers exist to narrow things down, and they usually get quoted to impress instead. Saying the market is worth billions and we only need one per cent explains nothing about how you get that one per cent. Building up from the number of customers you can actually reach, times a realistic conversion rate, times your price, is harder work and far more useful, because it shows the assumptions you can go and test.",
 "mistake": "The one per cent argument. No serious investor accepts it, and no honest operator believes it.",
 "takeaway": "A market size is only as good as the assumptions you can defend inside it.",
},
"STR-006": {
 "reader_title": "If a rival could copy it next quarter, it is not an advantage",
 "hook": "If a well funded competitor could copy it next quarter, it is a feature, not an advantage.",
 "what": "A real competitive advantage is something that earns you better returns and that rivals cannot easily copy, replace or buy. The durable sources are things like network effects, high switching costs, scale, protected intellectual property, regulatory position and genuine brand preference.",
 "why": "Most claimed advantages do not last. Better service, better design, better technology and a talented team are real strengths, but they can be copied, bought, or hired away. The question is not what you are good at. It is what actually stops someone else doing the same thing. An advantage that only exists while you keep pushing disappears the moment your attention moves.",
 "mistake": "Listing your strengths and calling them advantages. A strength becomes an advantage only when copying it is expensive.",
 "takeaway": "Do not ask what you do well. Ask what stops others doing it too.",
},
"STR-007": {
 "reader_title": "Everyone sees the first effect, almost nobody sees the second",
 "hook": "Everyone can see what happens next. The advantage is in seeing what happens after that.",
 "what": "Second order thinking means following the consequences of the consequences. Not just what your decision does straight away, but how other people react, and what things look like once those reactions settle.",
 "why": "First order thinking is quick and everybody does it, so it rarely gives you an edge. The predictable disasters almost always happen at the second step: a discount that teaches customers to wait for discounts, a target that becomes the point and stops measuring anything useful, a cost cut that removes the capability you needed for the recovery. Competitors respond, incentives shift, and the system rearranges itself around whatever you did.",
 "mistake": "Stopping once you find the effect you were hoping for, because that is the one you were looking for.",
 "takeaway": "Keep asking what happens next until the answers stop surprising you.",
},
}


def main():
    recs = json.load(open(IDX))
    n = 0
    for r in recs:
        if r["id"] in R:
            rw = R[r["id"]]
            r["reader_title"] = rw["reader_title"]
            r["hook"] = rw["hook"]
            r["what"] = rw["what"]
            r["why"] = rw["why"]
            r["mistake"] = rw["mistake"]
            r["takeaway"] = rw["takeaway"]
            r["version"] = "1.1"
            r["language_standard"] = "v1.1 no-long-dash, plain English"
            r["revision_note"] = ("Rewritten 28 Nov 2026 to the plain English standard "
                                  "set by Baber (D-030). Meaning unchanged. "
                                  "Previous wording superseded, not deleted.")
            sub = {k: r[k] for k in ("title", "what", "why", "takeaway")}
            r["content_hash"] = hashlib.sha256(
                json.dumps(sub, sort_keys=True).encode()).hexdigest()[:16]
            n += 1
            with open(os.path.join(CONTENT, f'{r["id"]}.json'), "w") as f:
                json.dump(r, f, indent=2, ensure_ascii=False)

    json.dump(recs, open(IDX, "w"), indent=2, ensure_ascii=False)

    s = json.dumps(recs, ensure_ascii=False)
    print(f"rewritten: {n} of 21 original concepts")
    print("long dashes:", s.count(chr(8212)) + s.count(chr(8211)))
    missing = [r["id"] for r in recs
               if r.get("format") in ("v1", "rich") and not r.get("reader_title")]
    print("concepts still lacking a reader title:", missing or "none")


if __name__ == "__main__":
    main()
