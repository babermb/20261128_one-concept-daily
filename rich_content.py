# Rich 18-section concepts — launch set for the three new disciplines.
# Format: "rich" (18 sections). Existing 21 remain format "v1" (5 sections) per Option B.
# All statistics sections render as PENDING SOURCED EVIDENCE. No figure is invented.

RICH = [
{
"discipline": "leadership",
"title": "Psychological Safety",
"level": "foundation",
"tags": ["teams", "culture", "performance"],
"definition": "Psychological safety is a shared belief within a team that it is safe to speak up — to ask a question, admit a mistake, raise a concern or offer a half-formed idea — without being humiliated, blamed or punished for it.",
"thirty_sec": "Think about the last meeting where you noticed something was wrong and said nothing. Perhaps you were not certain. Perhaps the person who would have to be contradicted was senior. Perhaps the last person who raised something was made to look foolish. Whatever the reason, the information in your head never reached the decision. Multiply that by every person in the room, every week, and you have an organisation that is systematically less intelligent than the people in it. Psychological safety is simply the condition in which that information gets spoken aloud.",
"diagram_caption": "Psychological safety and accountability are independent axes, not a trade-off.",
"diagram": "quadrant",
"real_example": "Research in hospital settings produced a counter-intuitive finding that became foundational: the better-performing nursing units appeared to report MORE errors, not fewer. On closer examination they were not making more mistakes. They were reporting the ones they made, because it was safe to do so, which meant those mistakes could be examined and prevented. The weaker units were making errors silently. Measured by the reports alone, the safest teams looked like the worst.",
"history": "The concept was developed in organisational behaviour research during the 1960s and given its modern form and name by Amy Edmondson of Harvard Business School in the 1990s, through studies of hospital teams. It reached a much wider audience when Google's internal research into team effectiveness, known as Project Aristotle, concluded that psychological safety was the strongest differentiator between its high- and low-performing teams — ahead of individual talent, seniority or team composition.",
"why_matters": [
 "Information reaches decisions. The person closest to a problem is usually junior to the person deciding about it.",
 "Errors surface early, when they are cheap to fix, rather than late, when they are not.",
 "It is a precondition for learning. A team that cannot discuss failure cannot learn from it.",
 "Innovation requires proposing ideas that might be wrong. Nobody does that in an unsafe room.",
 "It is strongly associated with retention. People leave managers, and most often they leave managers in front of whom they could not speak."
],
"signs": [
 "Meetings where only the most senior person speaks substantively.",
 "Agreement in the room, disagreement in the corridor afterwards.",
 "Bad news that travels upward slowly, or arrives already softened.",
 "Questions prefaced with elaborate apology: 'this is probably a stupid question, but'.",
 "Mistakes that are discovered rather than reported.",
 "A team that has not changed its mind about anything in six months."
],
"personal": "You join a new team. In your first week you notice that a process seems to duplicate work done elsewhere. You say nothing, because you are new and assume there is a reason. Six months later you discover there was no reason; everyone had assumed the same thing. Your silence was rational — you had no evidence it was safe to speak — and it was also costly. This is the ordinary, undramatic way psychological safety is lost: not through cruelty, but through the absence of any signal that speaking is welcome.",
"workplace": "A project is running late. The team knows it. Each weekly report says amber. The steering committee is told recovery is possible. Nobody states plainly that the date cannot be met, because the last person who delivered unwelcome news was asked, pointedly, whether they were committed to the project. The date is missed anyway, three months later, with far more sunk cost and no time left to respond. Nothing in this sequence required a villain.",
"risks": [
 "Catastrophic failures that were foreseen by someone who did not speak.",
 "Slow erosion of quality as small problems go unreported.",
 "Loss of exactly the people you most want to keep — those with options and judgement.",
 "Decisions made on filtered information, which look rational and are not.",
 "A false sense of alignment, where silence is read as agreement."
],
"actions": [
 "Respond to the first piece of bad news well. The team is watching how you react, and will calibrate accordingly.",
 "Ask questions you do not know the answer to, in public. It signals that not knowing is permitted.",
 "Speak last in meetings you chair. Your opinion, stated first, ends the discussion.",
 "Name your own mistakes specifically, not as a rhetorical flourish.",
 "Distinguish blameworthy acts from honest error, explicitly and in advance, so people know which they are facing.",
 "Thank the person who raised the problem, in front of others, before dealing with the problem.",
 "Notice who has not spoken, and invite them directly rather than generally."
],
"if_affected": [
 "If you lead the team: assume the silence is about you until you have evidence otherwise. This is uncomfortable and usually correct.",
 "Ask a trusted person what they would tell you if there were no consequences. Then do nothing with it except listen.",
 "Start small. Safety is rebuilt through repeated low-stakes evidence, not through a declaration at an offsite.",
 "If you are in the team rather than leading it: find one ally. Speaking up is substantially easier in pairs.",
 "Record your concerns in writing where appropriate. It protects you and creates a record.",
 "Recognise when a culture will not change. Sometimes the correct response is to leave."
],
"misconception": "Psychological safety is not niceness, comfort, or the absence of disagreement. It is not lowering standards. Edmondson's own framing is that safety and accountability are separate axes: high safety with low accountability produces a pleasant, complacent team; high accountability with low safety produces anxiety; both together produce learning. The goal is candour under high standards, not an easier time.",
"related": [
 ("Second-Order Thinking", "Why the consequences of a culture of silence appear long after the silence."),
 ("The Pre-Mortem", "A structured way to make dissent safe by assigning it as a task."),
 ("Goodhart's Law", "What happens when you measure reported errors and punish the number."),
],
"quiz": [
 {"q": "A team reports more errors than a comparable team. What is the most likely explanation?",
  "a": ["It is less competent", "It is better supervised", "It is safer to report there", "It has more junior staff"],
  "correct": 2,
  "why": "This is the original hospital finding. Higher reporting frequently indicates safety, not incompetence."},
 {"q": "What is the fastest way for a leader to destroy psychological safety?",
  "a": ["Setting high standards", "Responding badly to the first piece of bad news", "Disagreeing in a meeting", "Giving critical feedback"],
  "correct": 1,
  "why": "The team calibrates on how you react when it costs you something. One poor reaction outweighs many statements of intent."},
 {"q": "Psychological safety requires lowering accountability.",
  "a": ["True", "False"],
  "correct": 1,
  "why": "They are independent. The productive combination is high safety and high accountability."},
],
"sources": [
 ("Amy C. Edmondson, Harvard Business School — research on team learning and psychological safety", "hbs.edu", "Research institution — primary author of the concept"),
 ("Google re:Work — Project Aristotle findings on team effectiveness", "rework.withgoogle.com", "Credible company research"),
 ("Safe Work Australia — psychosocial hazards in the workplace", "safeworkaustralia.gov.au", "Government — regulatory context in Australia"),
],
},

{
"discipline": "consulting",
"title": "The Problem Behind the Problem",
"level": "foundation",
"tags": ["problem solving", "diagnosis", "client work"],
"definition": "The problem behind the problem is the underlying condition that produces the symptom a client asks you to fix. Solving the stated problem without finding it produces work that is delivered, paid for, and useless.",
"thirty_sec": "A client tells you what they want. Almost always, what they want is a solution they have already chosen to a problem they have already diagnosed. Both the diagnosis and the solution may be wrong, and they are frequently wrong in ways the client cannot see, because they are inside the system producing the problem. Your value is not in executing the request faster or more cheaply than they could. It is in establishing whether the request addresses the thing that is actually wrong — before anybody spends money finding out that it does not.",
"diagram_caption": "The stated request sits above the real problem. Diagnosis moves downward before any solution moves back up.",
"diagram": "iceberg",
"real_example": "A classic illustration, widely used in service design teaching: tenants in an office building complain that the lifts are too slow. The stated problem is lift speed. The obvious solutions — faster motors, more lifts — are expensive and disruptive. The underlying problem turns out not to be duration but the experience of waiting. Installing mirrors in the lobbies reduces complaints substantially, because people occupied by their own reflection stop perceiving the wait as long. The lifts are exactly as slow as before. Whether every retelling of this story is accurate matters less than the discipline it teaches: the stated problem named a solution, and the real problem was somewhere else.",
"history": "The distinction between presenting problem and root cause runs through medicine, engineering and psychotherapy long before it entered management consulting. Its formalisation in business owes much to the quality movement of mid-twentieth century Japan, where Taiichi Ohno's 'five whys' gave Toyota a repeatable method for moving from symptom to cause. Management consulting added hypothesis-driven structuring — most visibly in the issue tree and MECE conventions associated with McKinsey — which gave the same instinct a documentable shape that could be taught and reviewed.",
"why_matters": [
 "Work that solves the wrong problem is a total loss, regardless of how well it is executed.",
 "Clients judge outcomes, not deliverables. A perfect report on the wrong question damages the relationship.",
 "The real problem is often cheaper to fix than the stated one, which turns diagnosis into commercial value.",
 "Repeat engagements come from being right, not from being compliant.",
 "Accepting a flawed diagnosis transfers the client's risk onto you, usually without additional fee."
],
"signs": [
 "The client states the solution before describing the problem.",
 "The same problem has been 'solved' before, more than once.",
 "Different stakeholders describe the problem in incompatible ways.",
 "The stated problem would not actually produce the symptoms being reported.",
 "Strong resistance to any discussion of causes, paired with urgency about the fix.",
 "The metric that defines success was chosen after the solution was chosen."
],
"personal": "You are asked to build a reporting dashboard because 'nobody can see the numbers'. You build an excellent dashboard. Six months later nobody uses it. The real problem was never visibility — the numbers were already available in three places. The problem was that no one trusted the underlying data, and a dashboard renders untrusted data more attractively without making it more trustworthy. The brief was answerable; the question was wrong.",
"workplace": "A leadership team asks for a restructure because 'the teams are not collaborating'. Restructures are visible, decisive and satisfying. Several rounds of diagnosis reveal that the teams collaborate well whenever they are measured on a shared outcome, and poorly whenever they are measured individually. The problem is the incentive design, not the reporting lines. The restructure would have moved the boxes and preserved the cause — and because restructures are disruptive, it would also have destroyed the relationships that were working.",
"risks": [
 "Delivering a solution that is implemented, measured and found to change nothing.",
 "Being blamed for a failure that originated in a diagnosis you accepted without testing.",
 "Expensive, disruptive change that leaves the underlying cause intact and harder to reach.",
 "Loss of credibility that is difficult to recover, because the client remembers the outcome.",
 "Scope that expands repeatedly as the real problem keeps reasserting itself."
],
"actions": [
 "Ask what the client expects to be different, specifically, once the work is done.",
 "Ask why that matters, and keep asking until the answers stop changing.",
 "Ask what has already been tried, and what happened. Previous failures locate the real cause.",
 "Interview people at different levels separately. Divergence between accounts is diagnostic, not noise.",
 "Test the stated cause against the evidence: would this cause actually produce these symptoms?",
 "Write the problem statement yourself and have the client confirm it before any solution is designed.",
 "Name the real problem even when the client does not want to hear it. This is the part you are paid for."
],
"if_affected": [
 "If you have already started on the wrong problem: say so early. The cost of raising it rises every week.",
 "Reframe rather than abandon. Much diagnostic work remains valuable once redirected.",
 "Separate what you can evidence from what you suspect, and present them differently.",
 "If the client insists on the stated problem, record your position in writing and proceed knowingly.",
 "Build a checkpoint into the engagement where the problem statement is formally revisited."
],
"misconception": "Finding the problem behind the problem is not a licence to override the client. They frequently know things you do not, including constraints they cannot discuss. The discipline is to hold the stated problem as a hypothesis rather than a fact — testing it quickly and explicitly, then proceeding with either a confirmed diagnosis or a better one.",
"related": [
 ("Five Whys and Root-Cause Analysis", "The most portable technique for moving from symptom to cause."),
 ("Jobs to Be Done", "Understanding the progress a client is trying to make, not the feature they requested."),
 ("Sunk Cost and the Courage to Stop", "Why wrongly-framed engagements continue long after they should end."),
],
"quiz": [
 {"q": "A client opens by describing the solution they want. What does this most reliably indicate?",
  "a": ["They have diagnosed it well", "They have already chosen, and the diagnosis is untested", "They are difficult to work with", "The engagement will be simple"],
  "correct": 1,
  "why": "A stated solution is a conclusion. The reasoning behind it has not yet been examined."},
 {"q": "Which is the strongest signal that the stated problem is not the real one?",
  "a": ["The client is in a hurry", "It has been solved before, more than once", "The budget is small", "Several teams are involved"],
  "correct": 1,
  "why": "Recurrence means previous solutions addressed symptoms. The cause survived them."},
 {"q": "You discover mid-engagement that the problem was misdiagnosed. What is the best action?",
  "a": ["Finish the agreed work, then mention it", "Raise it immediately", "Quietly adjust the approach", "Wait for the client to notice"],
  "correct": 1,
  "why": "The cost of raising it only increases. Early disclosure protects both the client and you."},
],
"sources": [
 ("Taiichi Ohno — Toyota Production System and the five whys method", "—", "Primary practitioner source"),
 ("Barbara Minto — The Pyramid Principle, on structured problem definition", "—", "Professional methodology"),
 ("Edgar Schein — Humble Inquiry and process consultation", "—", "Research institution"),
],
},

{
"discipline": "psychology",
"title": "Cognitive Load",
"level": "foundation",
"tags": ["learning", "attention", "design"],
"definition": "Cognitive load is the amount of mental effort being used in working memory at any moment. Working memory is small and easily exceeded, and once it is exceeded, understanding stops.",
"thirty_sec": "You can hold only a few things in mind at once — a handful, not dozens. Everything you are trying to understand, every instruction you are following, every distraction you are suppressing, draws on the same narrow channel. When the total exceeds the channel, you do not partially understand: comprehension collapses, and the usual sensation is not confusion but frustration or fatigue. This is why a badly-written instruction is harder than a difficult idea, why interruptions are so expensive, and why the most useful thing a teacher, designer or writer can do is remove whatever is not essential.",
"diagram_caption": "Three kinds of load share one limited channel. Only one of them is doing useful work.",
"diagram": "bars",
"real_example": "Compare two sets of assembly instructions for the same furniture. The first describes each step in text and refers to a diagram on another page. The second places a picture of each step beside the words describing it. The task, the parts and the difficulty are identical. The second is consistently easier, because the first forces you to hold the text in working memory while you search for the matching diagram — a cost known as the split-attention effect that has nothing to do with the furniture.",
"history": "Cognitive load theory was developed by the Australian educational psychologist John Sweller at the University of New South Wales from the late 1980s, building on earlier work on the limits of short-term memory — most famously George Miller's 1956 paper proposing that people can hold roughly seven items, plus or minus two, with later work suggesting the practical figure is smaller. Sweller's contribution was to connect those limits to instructional design, producing testable predictions about why some teaching materials work and others, covering identical content, do not.",
"why_matters": [
 "It separates difficulty that is inherent to the material from difficulty you have accidentally added.",
 "It explains why expertise changes what good instruction looks like — guidance that helps a novice can impede an expert.",
 "It makes interruption cost visible: re-establishing context after a break reloads working memory from the start.",
 "It applies far beyond teaching — to interfaces, forms, documents, dashboards and error messages.",
 "It reframes 'this person is not paying attention' as 'this material exceeds the channel'."
],
"signs": [
 "Re-reading the same sentence several times without retaining it.",
 "Understanding each step but losing the overall thread.",
 "Fatigue that arrives faster than the difficulty of the task would explain.",
 "Needing to hold a number, name or instruction in mind while hunting for something else.",
 "Abandoning a form or process partway through.",
 "Capable people making errors on a task that is not conceptually hard."
],
"personal": "You are following a recipe that lists all the ingredients at the top and the method below. Halfway through the method it refers to 'the reserved liquid', which was mentioned in step two. You scroll back, lose your place, and the pan catches. The recipe is not difficult. Its structure requires you to carry information forward through several unrelated steps, and working memory discards it while you are occupied.",
"workplace": "A new analyst is given a procedure document, three systems to cross-reference, a spreadsheet template and a deadline. They perform poorly and are judged to lack attention to detail. In fact they are holding the procedure, the system states and the template structure in working memory simultaneously, while suppressing the anxiety of being new. Reducing the task to one system at a time, with the procedure visible beside the work rather than in another document, usually resolves the performance problem without any change in the person.",
"risks": [
 "Misreading overload as low ability, with consequences for the person's career.",
 "Training that is delivered, assessed and forgotten, because it exceeded capacity during delivery.",
 "Safety-critical errors in environments that are information-dense under time pressure.",
 "Abandonment of forms, applications and processes at the point of highest load.",
 "Decisions made on the simplest available information rather than the most relevant."
],
"actions": [
 "Put related information in the same place at the same time. Do not make people hold one thing while finding another.",
 "Remove anything decorative that competes for attention with anything load-bearing.",
 "Break a long sequence into steps with a visible position indicator.",
 "Give novices worked examples before problems; give experts problems directly.",
 "Write the instruction beside the thing it refers to, not in a separate document.",
 "Protect blocks of uninterrupted time for work that requires held context.",
 "Test your material on someone who does not already know it, and watch where they stop."
],
"if_affected": [
 "Externalise. Write down what you are holding in mind so that working memory does not have to.",
 "Reduce to one task. Switching costs are paid in the same limited channel.",
 "Take the break. Load does not clear through persistence.",
 "If you are designing the material: assume overload is a design fault before assuming it is an audience fault.",
 "Ask the person who struggled to show you where they stopped. It locates the fault precisely."
],
"misconception": "Not all cognitive load is bad. Load that is doing the work of learning — germane load — is the point of the exercise. Intrinsic load belongs to the material itself and cannot be removed without removing the content. What should be eliminated is extraneous load: effort imposed by presentation, structure and distraction rather than by the idea. 'Make it easier' does not mean 'make it shallower'.",
"related": [
 ("Why Security Awareness Training Usually Fails", "Training delivered at the end of a working day, in volume, exceeds the channel."),
 ("Automation Bias", "Under load, people accept the machine's answer rather than evaluate it."),
 ("Second-Order Thinking", "Requires holding several consequences in mind at once, which is why it is rare under pressure."),
],
"quiz": [
 {"q": "A learner understands each step but cannot follow the overall argument. What does this most suggest?",
  "a": ["Low ability", "Working memory is at capacity", "Poor motivation", "The content is too easy"],
  "correct": 1,
  "why": "Holding the thread while processing each step is an additional load. The steps are fine; the channel is full."},
 {"q": "Which type of load should be designed out?",
  "a": ["Intrinsic", "Germane", "Extraneous", "All of them"],
  "correct": 2,
  "why": "Extraneous load comes from presentation, not content. Intrinsic is the material; germane is the learning itself."},
 {"q": "Why do worked examples help novices but can hinder experts?",
  "a": ["Experts read faster", "Experts already hold the schema, so the example adds load without adding information", "Novices prefer examples", "Experts dislike instruction"],
  "correct": 1,
  "why": "Known as the expertise reversal effect: the same guidance that supports a novice becomes redundant processing for an expert."},
],
"sources": [
 ("John Sweller, UNSW Sydney — cognitive load theory", "unsw.edu.au", "Research institution — primary author of the theory"),
 ("George A. Miller (1956), 'The Magical Number Seven, Plus or Minus Two'", "—", "Primary research literature"),
 ("Centre for Education Statistics and Evaluation, NSW Department of Education — cognitive load theory in practice", "education.nsw.gov.au", "Government — applied guidance"),
],
},
]
