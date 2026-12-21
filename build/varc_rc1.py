# -*- coding: utf-8 -*-
"""VARC · reading passages, part one."""
from qbank import q, passage, end_set, lesson

# ------------------------------------------------------------------ passage 1
lesson("varc-1")
passage("rc-1", "passage 1 · on attention", [
    "Every argument about the digital economy eventually arrives at the same sentence: attention is the scarce resource. It is a good sentence, and like most good sentences it is doing less work than it appears to.",
    "Scarcity, in economics, is a relationship between wants and means, and it implies substitutability: one unit of a scarce good can be traded against another. Time spent is measurable in exactly that way, which is why attention is so often reduced to minutes and clicks. But two hours of a reader's attention on a novel and two hours on a feed of short videos are not interchangeable, even for the same reader on the same day. What is scarce is not time but the capacity to hold a difficult thing in mind long enough to be changed by it.",
    "This matters for how we describe the problem. If attention were merely time, the remedy would be arithmetic: ration the minutes, cap the scroll. If attention is a capacity, the remedy is closer to training, and the enemy is not duration but interruption. A single notification does not consume much time; it consumes the state of mind that made the time worth having.",
    "The older word for this capacity was study, and the older literature on study was not about minutes at all. It was about conditions: a quiet room, a book that resists, a teacher who will not move on. We have spent twenty years optimising the room and forgotten the resistance.",
])

q("rc", 2, "Which of the following best states the central argument of the passage?",
  "Attention is better understood as a capacity than as time, so the fix is to protect conditions for sustained thought rather than to ration minutes.",
  ["Digital platforms have shortened the average attention span, and screen-time limits are the only adequate response.",
   "Attention is not scarce at all; what is scarce is content demanding enough to be worth attending to.",
   "Economic ideas of scarcity cannot be applied to attention because attention cannot be measured in units."],
  "The passage sets up the common claim, shows why time-based scarcity misdescribes the good, and closes by pointing at conditions rather than minutes. The last paragraph's 'forgotten the resistance' is the thesis restated.",
  "The second option inverts the argument: the author says attention is scarce, just not in the way the cliché assumes.")

q("rc", 3, "The author's example of a single notification is meant to show that",
  "the cost of an interruption is the mental state it destroys, not the time it takes.",
  ["notifications are a minor problem compared with the hours lost to scrolling.",
   "platforms deliberately design notifications to capture attention.",
   "interruptions matter only when they arrive during work that requires concentration."],
  "The sentence is explicit: a notification 'does not consume much time; it consumes the state of mind that made the time worth having'. That is an argument about the kind of cost, not its size.",
  "The third option narrows the claim to certain kinds of work, which the passage does not do; the point is about the state, not the task.")

q("rc", 3, "Which assumption underlies the author's contrast between a novel and a short-video feed?",
  "Some material is worth attending to because it changes the reader, and that value cannot be traded off against time spent elsewhere.",
  ["Readers prefer novels to short videos when both are freely available.",
   "Short videos are harmful while novels are harmless.",
   "Attention spent on any single activity has a fixed market price."],
  "The argument needs the claim that the two hours are not substitutable because one kind of attention does something the other does not. Without that, the substitution logic would hold and the passage would collapse.",
  "The passage makes no claim about preference or harm; it is about what the attention produces.")

q("rc", 4, "Which of the following would the author most likely regard as the strongest evidence for the argument?",
  "Students given a hard text in an uninterrupted block retain the reasoning a week later, while students given the same text in short bursts do not.",
  ["Average daily screen time has risen every year for a decade.",
   "Readers report feeling more distracted than they did five years ago.",
   "Reading speeds on mobile devices are lower than on paper."],
  "The argument is that capacity, not duration, is what matters. A result showing that interruption, rather than total time, determines whether understanding persists tests exactly that claim.",
  "The other three measure time, feeling or speed; none of them tests whether capacity was built.")

# ------------------------------------------------------------------ passage 2
passage("rc-2", "passage 2 · the politics of standards", [
    "We treat weights and measures as technical trivia, but the metre was a political object before it was a scientific one. In the 1790s the French assembly commissioned a unit 'for all people, for all time' precisely because the old units were local, and locality was the point: whoever controlled the measure controlled the market.",
    "Standardisation did not merely make trade easier; it made a particular kind of trade possible. When a bushel means the same thing in two towns, a merchant can buy without inspecting, and a price can be quoted before the goods arrive. The abstraction we call a market rests on the dull fact that a number means the same thing in two places.",
    "The same logic runs through the modern economy, where the standards are less visible and more consequential. A payment protocol, a file format, a railway gauge: each is a decision about what shall be comparable, taken once and then forgotten. The forgetting is the point. Nobody renegotiates the width of a railway every morning.",
    "Which is why the politics of standards is often invisible until it fails. The people who set the definition of a kilogram, or of a credit score, or of a full-time job, are making a decision about whose experience will count as normal. That decision is rarely debated as a decision, because by the time it matters it has become the background against which arguments are made.",
])

q("rc", 2, "The passage is chiefly concerned with",
  "arguing that technical standards are political decisions that become invisible once they are settled.",
  ["explaining the history of the metric system and its influence on French trade.",
   "showing that markets cannot function without government intervention.",
   "comparing older local measures with modern digital protocols."],
  "The metric system is the opening example, not the subject. The passage moves from it to payment protocols and credit scores and ends on the invisibility of settled standards.",
  "The first option stops at the example; the passage's claim is general.")

q("rc", 3, "The statement that a merchant can 'buy without inspecting' is used to make the point that",
  "standard measures allow trust to be replaced by a shared reference, which is what impersonal exchange requires.",
  ["merchants are naturally suspicious of goods they have not seen.",
   "inspection was unnecessary before standardisation because goods were more uniform.",
   "long-distance trade is more efficient than local trade."],
  "The merchant's ability to buy unseen follows from the number meaning the same thing in two places. That is a claim about how trust is delegated to a measure.",
  "The third option imports a comparison the passage never makes.")

q("rc", 3, "'The forgetting is the point' most nearly means that",
  "a standard is valuable precisely because it stops being contested and becomes background.",
  ["people forget who set the standards, which is a problem for accountability.",
   "technical decisions are too dull for most people to remember.",
   "standards must be periodically revised or they lose their force."],
  "The following sentence explains it: nobody renegotiates the railway gauge every morning. The value lies in the settledness, not in the memory of the settling.",
  "The first option reads the sentence as a criticism; the paragraph treats the forgetting as a feature.")

q("rc", 4, "Which of the following best illustrates the author's argument about invisibility?",
  "A definition of full-time work that excludes gig workers quietly determines who appears in employment statistics.",
  ["A government announces a new definition of unemployment and is criticised by the opposition.",
   "Two countries agree to adopt a common railway gauge to speed up freight.",
   "A standards body publishes a revised specification for battery connectors."],
  "The argument's final move is that a settled definition decides whose experience counts as normal, and is not debated because it is already the background. The gig-work example shows exactly that: the definition shapes the statistics before any argument about them begins.",
  "The first option is the opposite case: the definition is visible and contested, which is what the author says rarely happens.")

# ------------------------------------------------------------------ passage 3
lesson("varc-2")
passage("rc-3", "passage 3 · the inside view", [
    "Ask a team how long a project will take and you will get an answer built from the inside: the steps they can see, the parts they have done before, a reasonable allowance for trouble. Ask anyone who has watched a hundred such projects and you get a different number, usually a larger one. The gap is not a failure of intelligence; it is a failure of perspective.",
    "Kahneman and Tversky called the first habit the inside view: forecasting from the specific case rather than from the class of similar cases. The cure they proposed, reference class forecasting, is almost insultingly simple. Find a set of comparable completed projects, look at how long they actually took, and use that distribution as your estimate. Do not adjust for your team's competence, because every team adjusts for its own competence.",
    "The method is unpopular for reasons that have nothing to do with statistics. The inside view is a story about this project, with its particular obstacles and its particular heroes. The reference class is a statement about projects in general, which is to say about other people's failures. Managers do not build careers on other people's failures, and organisations rarely reward the person who points out that the distribution has a long tail.",
    "The alternative, though, is not optimism but arithmetic. If nine of ten comparable projects overran, the honest forecast for the tenth is that it will overrun too, unless something structural makes it different. Saying so is not pessimism. It is the only form of respect the future is owed.",
])

q("rc", 2, "The author's main point is that",
  "reference class forecasting is resisted because it replaces a flattering story with an uncomfortable distribution, not because it is statistically weak.",
  ["project teams are usually less competent than they believe themselves to be.",
   "managers should be rewarded for accurate forecasts rather than for optimism.",
   "the inside view is more accurate for small projects than for large ones."],
  "The passage spends its middle paragraph on why the method is unpopular despite being simple, and its last on why it is nonetheless the honest choice. Competence and incentives appear, but as explanations of the resistance.",
  "The second option is a policy suggestion the author gestures at, not the thesis.")

q("rc", 3, "The instruction not to adjust for your team's competence rests on the claim that",
  "the adjustment is made by every team, so it cancels out as information and survives only as bias.",
  ["competence has no effect on how long projects take.",
   "teams are usually poor judges of their own competence.",
   "reference classes already include some highly competent teams."],
  "The stated reason is that every team adjusts for its own competence. If everyone makes the same favourable adjustment, the adjustment carries no distinguishing information and merely shifts the estimate.",
  "The first option overstates it: competence does matter, but the adjustment cannot separate your team from the class.")

q("rc", 3, "The phrase 'the only form of respect the future is owed' suggests that honest forecasting is",
  "an obligation owed to people who will have to live with the consequences, rather than a matter of temperament.",
  ["a pessimistic attitude that experienced managers acquire over time.",
   "a technique that improves with statistical training.",
   "a courtesy owed to senior management before budgets are set."],
  "The phrase closes an argument about what an estimate should be, and 'owed' frames it as a duty rather than a disposition. The future is the party who inherits the decision.",
  "The first option reads the sentence as a personality trait, which is exactly what 'not pessimism' denies.")

q("rc", 4, "Which situation best illustrates the inside view as the passage describes it?",
  "A founder forecasts a six-month launch by listing the remaining tasks and adding two weeks for testing.",
  ["A venture fund prices a new investment off the outcomes of forty similar companies.",
   "A project manager compares this quarter's delays with last quarter's.",
   "An engineer refuses to give a date until the specification is complete."],
  "The inside view forecasts from the specific case: the visible steps plus a plausible allowance. Listing tasks and allowing two weeks for testing is precisely that construction.",
  "The first option is reference class forecasting; it looks at the distribution of comparable cases.")

end_set()
