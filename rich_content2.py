# Rich 18-section concepts — batch 2. Six concepts, two per new discipline.
# All drafted at status "draft". Statistics sections render PENDING SOURCED EVIDENCE.

RICH2 = [
# ---------------- LEADERSHIP ----------------
{
"discipline": "leadership",
"title": "Delegation Is Not Abdication",
"level": "foundation",
"tags": ["management", "trust", "capability"],
"definition": "Delegation is transferring responsibility for an outcome to someone else while retaining accountability for it. Abdication is transferring the work and walking away from the result.",
"thirty_sec": "Most managers who believe they delegate badly are actually doing one of two different things wrong. Either they hand over a task but keep making every decision about it, which is supervision wearing delegation's clothes and exhausts both parties. Or they hand it over completely and reappear only when something has gone wrong, which is abdication and feels, to the person on the receiving end, like being set up. Real delegation is neither. It transfers the decision, states the boundaries clearly, and keeps the manager accountable for the outcome.",
"diagram_caption": "Four levels of delegation, from instruction to full ownership. Each is appropriate at a different stage of capability.",
"diagram": "levels",
"real_example": "A common failure pattern in professional services: a partner delegates a client deliverable to a senior analyst, then reviews every draft, rewrites sections personally, and ultimately presents it themselves. The analyst has learned nothing except that their work will be rewritten. The partner has absorbed the work anyway, at a higher charge-out rate, and will conclude that delegation does not work here. The delegation failed at the boundary-setting stage, not at the execution stage.",
"history": "The modern management literature on delegation grows out of mid-twentieth century work on span of control and the limits of hierarchical coordination. The distinction between responsibility, which can be distributed, and accountability, which cannot, is formalised in most professional governance frameworks, including those used in project management and corporate governance. The underlying idea is considerably older: command structures in military doctrine have long distinguished between delegating the execution of an intent and surrendering responsibility for achieving it.",
"why_matters": [
 "A manager who cannot delegate becomes the limit on the team's capacity, permanently.",
 "People develop by making decisions, not by executing someone else's decisions well.",
 "Retention is strongly associated with autonomy. Capable people leave roles where they are not trusted to decide.",
 "Decisions made closer to the information are usually better decisions.",
 "A team in which only one person can do the important work has a single point of failure with a name."
],
"signs": [
 "You are the bottleneck on work you formally assigned to someone else.",
 "Drafts return to you repeatedly for approval of minor choices.",
 "You find yourself rewriting rather than commenting.",
 "The person says 'let me check with you first' about matters they could decide.",
 "You take work home that someone else was supposed to own.",
 "When you are on leave, that work stops entirely."
],
"personal": "You ask a colleague to prepare an analysis. You do not say what decision it supports, what good looks like, or what they may decide without asking. They produce something careful and wrong-shaped. You fix it yourself, conclude they are not ready, and delegate less next time. From their side, they were given a task with no visible target and then quietly judged against one. Neither of you is acting unreasonably, and the relationship is now worse.",
"workplace": "A programme director assigns a workstream to a manager with a one-line brief and a deadline. Three weeks later the workstream is heading somewhere the director did not intend. The director intervenes heavily, the manager's authority with their own team is undermined, and the recovery costs more than doing it personally would have. The missing element was never capability. It was an explicit statement of the boundaries within which the manager could decide without returning.",
"risks": [
 "Burnout of the manager, who has retained the work and the oversight.",
 "Stalled development of capable people, who stop being offered stretch.",
 "Key-person dependency, where one individual holds the knowledge the organisation needs.",
 "Poor decisions made far from the information because authority sits too high.",
 "Quiet disengagement, which is harder to detect and more expensive than resignation."
],
"actions": [
 "State the outcome, not the method. If you specify the method you have delegated a task, not a decision.",
 "Name the boundaries explicitly: what they may decide alone, what requires consultation, what must come back to you.",
 "Say what the work is for. Purpose lets a person make good judgement calls you did not anticipate.",
 "Agree checkpoints in advance, so that contact is scheduled rather than anxious.",
 "Let reversible decisions stand even when you would have chosen differently. This is where trust is actually built.",
 "When something goes wrong, take the accountability publicly and address the cause privately.",
 "Match the level of delegation to demonstrated capability, and say which level you are using."
],
"if_affected": [
 "If you are over-delegating: reinstate checkpoints before reinstating control. Frequency, not authority, is usually the missing element.",
 "If you are under-delegating: pick one piece of work and deliberately accept a result that is good rather than identical to yours.",
 "If you are on the receiving end and unclear: ask directly what you may decide without checking. Most managers have never been asked and will answer.",
 "If your work is routinely rewritten: ask to see the standard before you start, not after.",
 "Record the boundaries in writing. Ambiguity about authority is the single most common cause of delegation failure."
],
"misconception": "Delegating does not mean the outcome no longer matters to you, and it does not mean you may never intervene. Accountability stays with you throughout; that is precisely what distinguishes it from abdication. The skill is choosing when to intervene — rarely, visibly, and for reasons you can explain — rather than continuously and invisibly.",
"related": [
 ("Psychological Safety", "People only exercise delegated authority where it is safe to be wrong."),
 ("Least Privilege", "The same principle in a different domain: authority granted deliberately, not by default."),
 ("Second-Order Thinking", "What happens to a team over two years when nobody is allowed to decide."),
],
"quiz": [
 {"q": "What distinguishes delegation from abdication?",
  "a": ["The seniority of the person", "Accountability is retained", "The size of the task", "Whether it is written down"],
  "correct": 1,
  "why": "Responsibility transfers. Accountability does not. Abdication transfers both and then disappears."},
 {"q": "A manager rewrites every draft their team produces. What is the most likely cause?",
  "a": ["The team lacks ability", "The standard was never made explicit before work began", "The task is too complex", "The deadline is too short"],
  "correct": 1,
  "why": "People cannot hit a target they have not seen. Rewriting after the fact teaches nothing about the standard."},
 {"q": "The most important thing to state when delegating is:",
  "a": ["The deadline", "The method", "What they may decide without asking", "The reporting format"],
  "correct": 2,
  "why": "Ambiguity about authority is the commonest failure. Everything else can be corrected; this one stalls the work."},
],
"sources": [
 ("Australian Institute of Company Directors — guidance on delegation and accountability", "aicd.com.au", "Industry body"),
 ("Harvard Business Review — management research on delegation and span of control", "hbr.org", "Professional research"),
],
},

{
"discipline": "leadership",
"title": "Feedback That Changes Behaviour",
"level": "foundation",
"tags": ["communication", "development", "performance"],
"definition": "Effective feedback is specific information about an observable behaviour and its effect, delivered close enough to the event that the person can still connect it to what they did.",
"thirty_sec": "Most feedback fails for predictable reasons. It arrives months later in a review, by which time the behaviour is unrecoverable. It describes the person rather than the action, so it is heard as a verdict on character. It is wrapped so carefully in praise that the message disappears. Or it describes a feeling without describing what caused it, leaving the person to guess. Feedback that changes anything names a specific thing that happened, states its effect, and arrives while the memory is fresh enough to act on.",
"diagram_caption": "The gap between the event and the feedback determines how much of it can be acted on.",
"diagram": "timeline",
"real_example": "A widely observed pattern in annual performance reviews: a manager raises a concern about a presentation delivered eight months earlier. The employee cannot recall the presentation in detail, cannot reconstruct what they did, and experiences the comment as a judgement rather than information. The same observation, delivered the same afternoon, would have been specific, actionable and almost unremarkable. Nothing about the content changed. Only the delay did, and the delay converted information into criticism.",
"history": "Structured approaches to workplace feedback emerged alongside performance management systems in the mid-twentieth century. The influential shift came with research distinguishing feedback directed at the task from feedback directed at the self: the first improves performance, the second frequently harms it, because attention moves from the work to the ego. Work on growth and fixed mindsets by Carol Dweck reinforced the same distinction from a different direction, showing that praising effort and strategy produces different behaviour from praising ability.",
"why_matters": [
 "Behaviour cannot change if the person does not know which behaviour is in question.",
 "Delayed feedback is systematically less accurate, because memory of the event has degraded on both sides.",
 "Feedback about identity triggers defence; feedback about actions invites adjustment.",
 "The absence of feedback is itself a message, and it is usually read as approval.",
 "Teams that exchange feedback routinely need far less of it in any single conversation."
],
"signs": [
 "Feedback that could apply to anyone: 'be more proactive', 'show more leadership'.",
 "Comments about what someone is rather than what they did.",
 "Praise, criticism, praise — delivered so smoothly the criticism is not registered.",
 "First mention of a problem occurring in a formal review.",
 "Feedback given about a person to others, but not to the person.",
 "Agreement in the conversation followed by no change at all."
],
"personal": "A colleague tells you that you need to communicate better. You agree, thank them, and have no idea what to do differently. Communicate better in which setting, with whom, doing what instead? The comment is accurate and useless. Compare: 'in Tuesday's meeting you answered the client's question about cost before they had finished asking it, and they stopped raising concerns after that.' You can act on the second today.",
"workplace": "A team member's work has been slipping for several months. Nobody says anything, because the right moment never arrives and the relationship is good. At the review it is raised formally, and the person is genuinely shocked — they had received no signal. The shock is justified. They were denied the information while it could still have been used, by colleagues who believed they were being kind. The kindness was for the person giving feedback, not the person receiving it.",
"risks": [
 "Performance problems that become dismissals because nobody intervened early.",
 "Legal and procedural exposure where formal action follows no documented informal feedback.",
 "Capable people plateauing because nobody told them what was holding them back.",
 "Resentment when an issue surfaces long after it could have been fixed.",
 "A culture in which the only feedback is formal, which makes all feedback feel like a threat."
],
"actions": [
 "Describe what you observed, not what you concluded. 'You interrupted twice' rather than 'you are dismissive'.",
 "State the effect. The effect is the reason the behaviour matters and is usually the part that lands.",
 "Deliver it within days, not months. Specificity decays quickly.",
 "Separate feedback conversations from reward conversations. Combined, people hear only the reward.",
 "Ask before advising. The person often knows what happened and why.",
 "Give the same quality of attention to positive feedback. Vague praise is as useless as vague criticism.",
 "Check what they took from it. What you said and what they heard are frequently different."
],
"if_affected": [
 "If you received vague feedback: ask for a specific example. You are entitled to it, and asking is not defensive.",
 "If you received it late: ask to be told sooner next time, explicitly and without rancour.",
 "If you reacted badly: return to it the following day. Acknowledging the reaction repairs more than the original misstep cost.",
 "If you have been avoiding giving feedback: the cost of the conversation rises every week you delay.",
 "Write down feedback you receive. Patterns across several sources are more informative than any single comment."
],
"misconception": "The 'feedback sandwich' — praise, criticism, praise — is widely taught and poorly supported. Its predictable effect is that recipients learn to discount the praise as packaging and brace for the middle, which devalues genuine recognition. Being direct is not the same as being harsh. Clarity delivered with evident goodwill is almost always received better than careful indirection.",
"related": [
 ("Psychological Safety", "Feedback only flows upward where it is safe to deliver."),
 ("Delegation Is Not Abdication", "Feedback is how delegated authority is calibrated over time."),
 ("Cognitive Load", "Feedback delivered at the end of a long day exceeds the channel and is not retained."),
],
"quiz": [
 {"q": "Which feedback is most likely to change behaviour?",
  "a": ["'You need to be more strategic'", "'In Tuesday's meeting you answered before the client finished'", "'Great work overall'", "'Others have mentioned concerns'"],
  "correct": 1,
  "why": "It names an observable action at a specific moment. The others cannot be acted on."},
 {"q": "Why is delayed feedback less effective?",
  "a": ["People forget it faster", "Memory of the event has degraded, so it is heard as judgement rather than information", "It is less polite", "It takes longer to deliver"],
  "correct": 1,
  "why": "Without a recoverable memory of the event, there is nothing specific to adjust."},
 {"q": "The main problem with the feedback sandwich is:",
  "a": ["It takes too long", "Recipients learn to discount the praise as packaging", "It is too direct", "It only works with juniors"],
  "correct": 1,
  "why": "It devalues genuine recognition while making the criticism no easier to hear."},
],
"sources": [
 ("Carol S. Dweck — research on mindset, praise and performance", "—", "Research institution"),
 ("Fair Work Ombudsman — guidance on performance management in Australia", "fairwork.gov.au", "Government — regulatory context"),
],
},

# ---------------- CONSULTING ----------------
{
"discipline": "consulting",
"title": "Scoping: The Most Commercially Important Conversation",
"level": "foundation",
"tags": ["commercial", "scope", "engagement"],
"definition": "Scoping is the agreement about what work will be done, what will not be done, what it depends on, and what happens when any of that changes. It is settled before the engagement begins, or it is settled later at your expense.",
"thirty_sec": "Almost every unprofitable engagement was unprofitable from the moment the scope was agreed. The work was not harder than expected; the boundary was never drawn. Nobody wrote down what was excluded, what the client had to provide, or what would happen if an assumption proved wrong. Then the engagement expanded by small, individually reasonable increments, each too minor to raise, until the margin was gone. The commercially decisive conversation is not the one about price. It is the one about boundaries.",
"diagram_caption": "Scope creep is rarely a single large change. It is many small ones that were each too minor to challenge.",
"diagram": "creep",
"real_example": "A fixed-price engagement to review a process. The scope says 'review current state and recommend improvements'. It does not say how many stakeholders, how many sites, which systems, or whether implementation planning is included. The client reasonably assumes a thorough job. The consultant reasonably assumed a focused one. Neither is dishonest. The gap between the two readings is absorbed entirely by the consultant, because they are the party who priced it.",
"history": "Formal scope management entered professional practice through engineering and construction contracting, where the cost of ambiguity is immediate and visible. Project management bodies of knowledge codified scope definition, work breakdown and change control as distinct disciplines. Professional services adopted the same structures more slowly, partly because knowledge work resists precise specification and partly because consultants are frequently rewarded for flexibility in the short term and penalised for it only later.",
"why_matters": [
 "Scope determines profitability more than rate does. A good rate on unbounded work still loses money.",
 "Clear exclusions protect the client as much as the provider, by making the commercial position visible.",
 "Unmanaged expansion damages quality, because the same effort is spread across more work.",
 "Disputes almost always trace back to an undocumented assumption, not to bad faith.",
 "A scope conversation held early is routine. The same conversation held late is a confrontation."
],
"signs": [
 "The proposal describes activities but not boundaries.",
 "No exclusions are stated anywhere.",
 "Client dependencies are assumed rather than listed.",
 "Requests arrive framed as clarifications when they are additions.",
 "The phrase 'while you're in there' appears.",
 "You are doing work you cannot recall agreeing to, and cannot point to where it was agreed."
],
"personal": "You agree to help someone with a small piece of analysis. No boundary is discussed because it is small and the relationship is good. Three weeks later it has become an ongoing commitment with implied deadlines. There is no point at which anything unreasonable was requested, and no point at which you could gracefully stop, because no boundary was ever stated for the request to exceed.",
"workplace": "A six-week engagement includes 'stakeholder consultation'. The client's organisation turns out to have eleven relevant stakeholder groups across four states. The consultant absorbs the additional work to protect the relationship, then raises it at the end when recovery is impossible. The client is surprised and annoyed, because from their perspective the problem was never mentioned while something could have been done about it. Both parties leave the engagement worse disposed to each other than when it started.",
"risks": [
 "Margin erosion to the point where successful delivery is still a financial loss.",
 "Quality failure, as fixed effort is stretched across expanded work.",
 "Relationship damage when the boundary is finally asserted under pressure.",
 "Team burnout, absorbed quietly and often invisibly until someone resigns.",
 "Formal dispute, where the absence of written scope favours whichever party has more resources."
],
"actions": [
 "Write what is excluded, explicitly. Exclusions are more commercially protective than inclusions.",
 "List client dependencies with dates: access, data, people, decisions.",
 "State assumptions, and state what happens if each proves false.",
 "Quantify anything countable: number of interviews, sites, systems, review rounds, workshops.",
 "Agree the change mechanism before you need it, including who may authorise a variation.",
 "Raise the first small expansion immediately. The first one sets the precedent for all of them.",
 "Record verbal agreements in writing the same day, in a short confirming note."
],
"if_affected": [
 "If scope has already expanded: raise it now. The cost of raising it rises continuously.",
 "Reconstruct the record. Emails and notes usually establish what was agreed, even without a formal document.",
 "Separate what you will absorb as goodwill from what requires a variation, and say which is which.",
 "Offer options rather than refusal: reduce elsewhere, extend time, or vary the fee.",
 "Capture it as a lesson with a specific remedy for the next proposal, not a general resolution to be firmer."
],
"misconception": "Tight scoping is often thought to signal inflexibility or distrust. In practice, clients with any procurement experience read a clear scope as professionalism, because it tells them exactly what they are buying. The genuinely difficult clients are not those who negotiate scope — they are those who prefer it left vague.",
"related": [
 ("The Problem Behind the Problem", "Scoping the wrong problem precisely is worse than scoping the right one loosely."),
 ("Sunk Cost and the Courage to Stop", "Why expanded engagements continue long past the point of viability."),
 ("Pricing Is a Strategic Decision", "Price and scope are one decision, not two."),
],
"quiz": [
 {"q": "Which has the greatest effect on engagement profitability?",
  "a": ["The daily rate", "The boundary of the scope", "The client's size", "The payment terms"],
  "correct": 1,
  "why": "A strong rate applied to unbounded work still loses money. The boundary governs total effort."},
 {"q": "What is the most protective element of a scope document?",
  "a": ["The activity list", "The exclusions", "The timeline", "The team structure"],
  "correct": 1,
  "why": "Inclusions describe intent. Exclusions resolve the arguments that actually occur."},
 {"q": "When should the first small scope expansion be raised?",
  "a": ["At the end of the engagement", "Immediately", "At the next steering meeting", "Only if it recurs"],
  "correct": 1,
  "why": "The first one establishes the precedent. Accepting it silently authorises the rest."},
],
"sources": [
 ("Project Management Institute — scope management and change control", "pmi.org", "Industry body"),
 ("Australian Consumer Law — provisions on services and misleading conduct", "accc.gov.au", "Regulator"),
],
},

{
"discipline": "consulting",
"title": "The Hypothesis-Driven Approach",
"level": "intermediate",
"tags": ["problem solving", "analysis", "efficiency"],
"definition": "A hypothesis-driven approach begins with a clearly stated candidate answer, then designs the fastest analysis capable of disproving it, rather than gathering information first and hoping an answer emerges.",
"thirty_sec": "There are two ways to approach a complex question. The first is to collect everything that might be relevant and look for patterns. It feels thorough and it is extraordinarily slow, because the amount of potentially relevant information is unbounded. The second is to state, early and explicitly, what you think the answer probably is — then work out what evidence would prove you wrong, and go and get that. The second feels presumptuous and is usually faster, more rigorous and easier to review, because at every point you know why you are gathering what you are gathering.",
"diagram_caption": "Boiling the ocean versus hypothesis-driven work: the same question, two very different paths.",
"diagram": "paths",
"real_example": "Asked why a division's margin has fallen, the data-first approach requests five years of financials across every product and region, and spends three weeks building a model. The hypothesis-driven approach states a candidate answer on day one — margin has fallen because discounting increased in one segment — identifies the three figures that would disprove it, and has an answer or a better hypothesis by day three. If the first hypothesis is wrong, that is not failure. Eliminating it quickly is the method working.",
"history": "The approach descends directly from the scientific method, where a hypothesis is valuable precisely because it is falsifiable. Karl Popper's argument that science advances by attempted refutation rather than accumulated confirmation is its philosophical core. Its adoption in management consulting is strongly associated with McKinsey and with Barbara Minto's Pyramid Principle, which applied the same logic to structuring communication: state the answer first, then support it.",
"why_matters": [
 "It bounds the work. Without a hypothesis there is no principled reason to stop collecting data.",
 "It makes analysis reviewable. A colleague can challenge a stated hypothesis; they cannot challenge an unfocused search.",
 "It surfaces disagreement early, while changing direction is still cheap.",
 "It prevents the common failure of a large, accurate analysis that answers no decision.",
 "It is honest about reasoning, because the hypothesis is visible and can be attacked."
],
"signs": [
 "Nobody can state what the analysis is testing.",
 "Data collection continues without a defined stopping point.",
 "The question 'what would change our mind?' has no answer.",
 "Findings are assembled at the end and a conclusion is fitted to them.",
 "Work expands because every stakeholder adds something that might be relevant.",
 "The analysis is complete, correct and does not help anyone decide anything."
],
"personal": "You are asked to work out why a process takes so long. You begin by mapping every step in detail. Two weeks later you have an excellent map and no conclusion. Had you started with 'I think the delay is concentrated in the approval step' you would have measured that step on day one, and either confirmed it or been pointed somewhere better within hours.",
"workplace": "A team is asked to investigate declining customer satisfaction. Without a hypothesis they commission a survey, analyse complaints, interview staff and review competitors. Four weeks later they present a comprehensive picture and no recommendation, because nothing in the work was designed to discriminate between causes. A hypothesis-driven team would have proposed two or three candidate causes in the first meeting and designed each analysis to eliminate one.",
"risks": [
 "Expensive analysis that arrives after the decision has already been made.",
 "Analysis paralysis, where more data consistently feels safer than a conclusion.",
 "Confirmation bias, where the hypothesis is defended rather than tested — the method's own principal failure mode.",
 "Scope expansion, because an unbounded question invites unbounded contribution.",
 "Loss of client confidence when weeks of work produce description rather than direction."
],
"actions": [
 "State the hypothesis in one sentence, in writing, before analysis begins.",
 "Ask what evidence would disprove it. If nothing could, it is not a hypothesis.",
 "Design the cheapest test that could kill it, and run that first.",
 "Set a decision point: by this date we confirm, revise or abandon.",
 "Assign someone to argue against it explicitly, so that disconfirming evidence has an advocate.",
 "Record hypotheses you eliminated. They are findings, and they prevent repetition.",
 "Revise openly. Changing the hypothesis on evidence is the method succeeding, not failing."
],
"if_affected": [
 "If you have been collecting data without a hypothesis: stop and write one now, using what you already have.",
 "If your hypothesis has survived everything: check whether you have genuinely tested it or only sought support.",
 "If stakeholders keep adding scope: a stated hypothesis gives you a principled basis to decline.",
 "If the hypothesis was wrong: present the elimination as a finding. It has value and it is honest.",
 "If you cannot form a hypothesis at all, the problem is probably not yet defined. Return to diagnosis."
],
"misconception": "Starting with a hypothesis is not prejudging. A hypothesis held loosely and tested hard is the opposite of a conclusion defended. The genuine risk is confirmation bias, and the defence against it is procedural: write down in advance what would prove you wrong, and assign someone to look for it.",
"related": [
 ("The Problem Behind the Problem", "A hypothesis about the wrong problem is tested efficiently and uselessly."),
 ("Confirmation Bias", "The principal failure mode of this method, and the reason falsification must be designed in."),
 ("Second-Order Thinking", "Good hypotheses frequently concern consequences rather than causes."),
],
"quiz": [
 {"q": "What makes a statement a hypothesis rather than an opinion?",
  "a": ["It is written down", "Evidence could disprove it", "A senior person agrees", "It is supported by data"],
  "correct": 1,
  "why": "Falsifiability is the defining property. If nothing could refute it, it cannot be tested."},
 {"q": "Your hypothesis is disproved in week one. What has happened?",
  "a": ["The approach failed", "The approach worked and saved several weeks", "You should defend it", "The question was wrong"],
  "correct": 1,
  "why": "Rapid elimination is the point. The alternative is discovering it in week six."},
 {"q": "The principal risk of hypothesis-driven work is:",
  "a": ["It takes too long", "Confirmation bias", "It needs more data", "It is hard to explain"],
  "correct": 1,
  "why": "Having stated an answer, people tend to seek support for it. Designing the falsification test in advance is the defence."},
],
"sources": [
 ("Barbara Minto — The Pyramid Principle", "—", "Professional methodology"),
 ("Karl Popper — The Logic of Scientific Discovery, on falsifiability", "—", "Primary research literature"),
],
},

# ---------------- PSYCHOLOGY ----------------
{
"discipline": "psychology",
"title": "Confirmation Bias",
"level": "foundation",
"tags": ["bias", "reasoning", "decision making"],
"definition": "Confirmation bias is the tendency to seek, notice, favour and remember information that supports what we already believe, while giving less weight and attention to information that does not.",
"thirty_sec": "It is not that we refuse to consider contrary evidence. It is that we never quite get to it. We search using terms that assume our conclusion. We read the supporting article closely and skim the critical one. We hold disconfirming evidence to a higher standard, finding flaws in it that we would not have looked for had it agreed with us. Each step feels like ordinary careful thinking. The result is a conclusion that feels thoroughly researched and was, in effect, decided before the research began.",
"diagram_caption": "The same evidence, filtered at four stages: search, attention, interpretation and recall.",
"diagram": "filter",
"real_example": "A frequently replicated experimental pattern: participants who hold opposing views on a contested issue are shown the same mixed body of evidence. Both groups report that the evidence strengthened their original position. They are not lying. Each group examined the studies supporting the other side more critically, found genuine methodological weaknesses, and discounted them — while reading the supportive studies without that scrutiny. The asymmetry in rigour, not the evidence, produced the divergence.",
"history": "The term was popularised by the English psychologist Peter Wason, whose selection task in the 1960s demonstrated that people systematically test rules by seeking confirming instances rather than the disconfirming ones that would actually be informative. The underlying observation is far older — Francis Bacon described the same tendency in 1620 — but Wason gave it an experimental form that could be measured and replicated.",
"why_matters": [
 "It operates during research, so it produces conclusions that feel evidence-based.",
 "It is not corrected by intelligence or expertise; expertise supplies better reasons for the conclusion already held.",
 "It compounds in groups, where shared assumptions go unchallenged and feel like consensus.",
 "It interacts with recommendation algorithms, which supply confirming material automatically.",
 "It is largely invisible from the inside, which is what distinguishes it from ordinary stubbornness."
],
"signs": [
 "Your search terms contain your conclusion.",
 "You can state the strongest argument for your position but not against it.",
 "Disconfirming sources are dismissed on grounds you have not applied to supporting ones.",
 "Everyone you consulted agreed with you.",
 "You cannot recall the last time evidence changed your mind about anything significant.",
 "You feel irritated rather than curious when contradicted."
],
"personal": "You are considering a purchase and search for reviews. You type the product name with the word 'review', click the first few results, and find them broadly positive. You feel you have done your research. In fact you searched in a way that surfaces promotional content, read the favourable results more carefully, and attributed the critical ones to unusual circumstances. Searching the product name with the word 'problems' would have taken the same two minutes and produced a different picture.",
"workplace": "A team has committed publicly to a technology choice. Subsequent evidence is interpreted through that commitment: successes are attributed to the technology, failures to implementation or user error. No individual judgement is unreasonable. The accumulated effect is that the decision becomes unreviewable, and the review that eventually occurs is triggered by failure rather than by evidence.",
"risks": [
 "Confident decisions built on evidence that was systematically filtered.",
 "Strategic errors that were foreseeable from information the organisation already held.",
 "Risk assessments that under-weight the scenario nobody wanted to consider.",
 "Recruitment and performance judgements shaped by an early impression.",
 "Polarisation, as each side becomes more certain while examining the same material."
],
"actions": [
 "Search for the opposite. If you searched 'why X works', also search 'why X fails'.",
 "Write down in advance what evidence would change your mind. If nothing would, you are not reasoning.",
 "Apply the same standard to both sides. Ask whether you would accept this methodology if it disagreed with you.",
 "Assign someone to argue the opposing case, formally, so dissent is a role rather than an act of courage.",
 "Seek out the most credible opponent of your view, not the weakest.",
 "Run a pre-mortem: assume the decision failed, and explain how.",
 "Record predictions with dates, then check them. It is the only reliable feedback on your own reasoning."
],
"if_affected": [
 "Notice the irritation. Resistance to contrary evidence is felt before it is reasoned.",
 "Separate the conclusion from your identity. The difficulty is usually about being wrong, not about the evidence.",
 "Ask what the strongest version of the opposing argument is, and state it in your own words.",
 "Deliberately consult someone who disagrees, and let them finish.",
 "Change your mind publicly when warranted. It is the most effective thing a leader can do to make it safe for others."
],
"misconception": "Confirmation bias is not stubbornness and not dishonesty. It operates during information gathering and interpretation, largely outside awareness, which is why the person affected experiences themselves as being unusually thorough. It cannot be defeated by resolving to be open-minded; it is reduced only by procedures that force disconfirming evidence into view.",
"related": [
 ("The Hypothesis-Driven Approach", "Why the falsification test must be designed before the analysis starts."),
 ("Second-Order Thinking", "Requires considering consequences you would rather not find."),
 ("Base Rates: The Outside View", "A structural correction for conclusions that feel well-supported."),
],
"quiz": [
 {"q": "Two groups see identical mixed evidence on a contested issue. What usually happens?",
  "a": ["Both moderate", "Both become more confident in their original view", "They converge", "They reject the evidence"],
  "correct": 1,
  "why": "Each scrutinises opposing evidence harder. The asymmetry in rigour, not the evidence, drives them apart."},
 {"q": "Which best reduces confirmation bias?",
  "a": ["Being aware of it", "Writing down in advance what would change your mind", "Gathering more data", "Consulting more people"],
  "correct": 1,
  "why": "Awareness alone is a weak defence. A pre-committed falsification criterion is procedural and works."},
 {"q": "Does expertise protect against confirmation bias?",
  "a": ["Yes, substantially", "No — it supplies better reasons for the existing conclusion", "Only in technical fields", "Only with training"],
  "correct": 1,
  "why": "Greater knowledge enables more sophisticated justification of a conclusion already reached."},
],
"sources": [
 ("Peter C. Wason — selection task research on hypothesis testing", "—", "Primary research literature"),
 ("Daniel Kahneman — Thinking, Fast and Slow", "—", "Professional research"),
],
},

{
"discipline": "psychology",
"title": "Habits: Cue, Routine, Reward",
"level": "foundation",
"tags": ["behaviour", "change", "learning"],
"definition": "A habit is a learned behaviour triggered automatically by a cue in the environment, performed with little conscious decision, and maintained by a reward that followed it in the past.",
"thirty_sec": "Habits run on a loop. Something in your situation acts as a trigger — a time, a place, a feeling, a preceding action. The behaviour follows, with little or no deliberation. Something rewarding results, which strengthens the association. The important implication is that willpower is the wrong lever. Willpower operates on decisions, and a habit is precisely a behaviour that has stopped being a decision. If you want to change one, change the cue or the reward rather than trying to out-argue the routine each time it fires.",
"diagram_caption": "The habit loop. Intervention at the cue is substantially easier than intervention at the routine.",
"diagram": "loop",
"real_example": "A commonly reported experience when relocating: long-standing habits break spontaneously, without effort or intention. The behaviour did not weaken; its cues disappeared. The kitchen, the route, the time of day, the sequence of preceding actions — all changed at once. This is why advice to pair habit change with an environmental change is more effective than advice to try harder, and why habits re-establish themselves when the old environment returns.",
"history": "The neurological basis of habit formation was established substantially through research at MIT in the 1990s showing that as a behaviour becomes habitual, activity shifts from brain regions associated with deliberation toward the basal ganglia, associated with automatic sequences. The cue-routine-reward framing was popularised for general audiences by Charles Duhigg, and extended by James Clear's emphasis on reducing friction and designing environments rather than relying on motivation.",
"why_matters": [
 "A large share of daily behaviour is habitual, so small changes compound substantially over time.",
 "Habits persist when motivation does not, which makes them more reliable than intention.",
 "They free working memory. An automatic behaviour costs almost no attention.",
 "They explain why advice to 'try harder' reliably fails: the behaviour is not being decided.",
 "Environmental design outperforms self-discipline, and is available to everyone."
],
"signs": [
 "You perform the behaviour without recalling having decided to.",
 "It occurs at consistent times, places or after consistent preceding actions.",
 "You notice only after completing it.",
 "It reappears under stress or fatigue, when deliberate control is weakest.",
 "It breaks spontaneously when your routine or location changes.",
 "Trying to stop by resolve works briefly and then does not."
],
"personal": "You decide to read more. You intend to read in the evening. Most evenings it does not happen, because the cue in that moment — sitting down, reaching for the nearest device — already triggers a different, faster-rewarding routine. Placing the book on the chair and the phone in another room changes the behaviour with no additional willpower, because it alters which routine the cue makes easiest.",
"workplace": "An organisation introduces a new process. Training is delivered and understood. Within weeks people revert, not through resistance but because the old cues remain: the same system opens first, the same email arrives, the same colleague asks in the same way. Successful process change almost always involves changing what triggers the behaviour, not only explaining the new behaviour.",
"risks": [
 "Attributing habitual failure to character, which is demoralising and inaccurate.",
 "Change programmes that teach new behaviour while leaving every old cue in place.",
 "Compounding harm from small automatic behaviours that are individually trivial.",
 "Relapse during stress, mistaken for lack of commitment.",
 "Designing for motivated users, when most behaviour occurs without motivation."
],
"actions": [
 "Identify the cue precisely. Note time, place, preceding action, emotional state and who was present.",
 "Change the environment before changing the intention. Move the object, alter the route, reorder the sequence.",
 "Add friction to behaviours you want less of, and remove it from those you want more of.",
 "Attach a new habit to an existing stable cue rather than creating a new trigger.",
 "Keep the reward. Substituting the routine while preserving the reward is more durable than removing both.",
 "Start smaller than feels worthwhile. Consistency builds the loop; intensity does not.",
 "Use a change of location or routine deliberately, since cues are already disrupted."
],
"if_affected": [
 "If a habit resists change: you are probably intervening at the routine. Move to the cue.",
 "If you relapsed under stress: expect this. Deliberate control weakens first under load.",
 "If a new habit will not hold: the cue is likely unstable. Anchor it to something that happens every day regardless.",
 "If you are designing for others: assume no motivation and no attention, and design accordingly.",
 "Track occurrence rather than outcome. Frequency is what builds the loop."
],
"misconception": "The claim that a habit forms in twenty-one days has no sound basis. Research examining habit formation in everyday conditions found a wide range, commonly averaging around two months and varying enormously by behaviour and individual. The more useful finding is that missing a single day does not meaningfully impair formation, which matters because the belief that it does causes people to abandon the attempt entirely.",
"related": [
 ("Cognitive Load", "Habits are efficient precisely because they consume almost no working memory."),
 ("Why Security Awareness Training Usually Fails", "Knowledge without a cue change does not alter behaviour."),
 ("Automation Bias", "Habitual acceptance of a system's output, formed by repeated low-cost success."),
],
"quiz": [
 {"q": "Why does willpower work poorly for changing habits?",
  "a": ["It is finite", "Habits are not decisions, and willpower operates on decisions", "People lack discipline", "Habits are genetic"],
  "correct": 1,
  "why": "A habit is a behaviour that has stopped being deliberated. Willpower has nothing to act on."},
 {"q": "Why do habits often break when you move house?",
  "a": ["The behaviour weakens", "The cues disappear", "Motivation increases", "Routines become simpler"],
  "correct": 1,
  "why": "Place, time and preceding actions all change simultaneously, removing the triggers."},
 {"q": "Is the twenty-one-day rule supported by evidence?",
  "a": ["Yes", "No — the range is wide and commonly averages around two months", "Only for simple habits", "Only with daily repetition"],
  "correct": 1,
  "why": "Everyday-conditions research found wide variation. Missing one day does not meaningfully impair formation."},
],
"sources": [
 ("Ann M. Graybiel, MIT — research on the basal ganglia and habit formation", "mit.edu", "Research institution"),
 ("Phillippa Lally et al., University College London — habit formation in the real world", "ucl.ac.uk", "Primary research literature"),
],
},
]
