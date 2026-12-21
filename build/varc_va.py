# -*- coding: utf-8 -*-
"""VARC · verbal ability items: summaries, odd sentence, jumbles, completion."""
from qbank import q, end_set, lesson

end_set()
L = "va"

# ---------------------------------------------------------------- summaries
lesson("varc-4")
q(L, 2,
  "<p>Most organisations treat a decision as finished when it is announced. The announcement is in fact the beginning of the work: the decision has to be translated into schedules, budgets and habits, and each translation is an opportunity for the original intent to be quietly rewritten. A decision that survives that process is not the same decision; it is an agreement about what the decision meant.</p><p>Which sentence best summarises the paragraph?</p>",
  "A decision's meaning is settled not when it is announced but in the ordinary work of carrying it out, which quietly rewrites it.",
  ["Announcements matter less than the meetings that precede them.",
   "Organisations should avoid translating decisions into schedules and budgets.",
   "A decision that survives implementation is unchanged in substance."],
  "The paragraph's claim is that implementation is where meaning is made, and that the result is a reinterpretation rather than a copy. The third option states the opposite, and the second draws a recommendation the paragraph does not make.",
  "Watch for options that turn a description into advice; the paragraph is not telling organisations what to do.")

q(L, 2,
  "<p>The demand for evidence in public policy sounds neutral, but evidence never arrives unbidden: someone chose what to measure, over what period and against which comparison. That choice is rarely visible in the report, which presents a finding as though the question had been obvious. A culture that asks what the evidence says without asking who framed the question will keep getting answers to questions it did not know it was asking.</p><p>Which sentence best summarises the paragraph?</p>",
  "Because the framing of a question disappears into the finding, evidence-based policy also needs an account of who framed it.",
  ["Public policy should rely on evidence rather than on political judgment.",
   "Evidence is unreliable because measurements are usually chosen carelessly.",
   "Reports should disclose their methodology in a technical appendix."],
  "The paragraph is not against evidence; it is against treating a finding as though the question behind it were neutral. The recommendation is to interrogate the framing, not to distrust the measurement.",
  "The first option argues a different debate altogether, and the third is a procedural fix the paragraph does not propose.")

q(L, 2,
  "<p>Cities are often described as engines of efficiency, and in one sense they are: a dense city moves more people per kilometre of road than a suburb does. But the efficiency is a by-product of congestion, not an alternative to it. Density makes driving unpleasant enough that enough people take the bus for the bus to be worth running.</p><p>Which sentence best summarises the paragraph?</p>",
  "Dense cities are efficient because congestion pushes enough people onto shared transport to make it viable.",
  ["Dense cities would be more efficient if congestion were reduced.",
   "Suburbs are more efficient than cities once road length is counted.",
   "Public transport should be subsidised in every city."],
  "The paragraph's move is to explain the efficiency as a consequence of congestion rather than as a triumph over it. The first option reverses that relationship, which is the whole point of the 'by-product, not an alternative' sentence.",
  "Any option that treats congestion as the enemy of efficiency has missed the argument.")

q(L, 3,
  "<p>There is a genre of advice that tells writers to kill their darlings, meaning to delete the passages they love most. The advice is sound but badly aimed. What usually needs cutting is not what the writer loves but what the writer is proud of: the sentence that took an hour, the structure that shows off. Love produces the material; pride produces the ornament that survives revision because it cost something.</p><p>Which sentence best summarises the paragraph?</p>",
  "The obstacle to cutting is pride in effort rather than affection for the material.",
  ["Writers should delete their favourite passages before submitting.",
   "Pride is a more reliable guide to quality than affection is.",
   "Editing is difficult because writers cannot judge their own work."],
  "The paragraph keeps the advice but redirects it: the thing that resists deletion is the effort it represents. The second option makes pride useful, which the paragraph does not; the first restates the advice the author is correcting.",
  "The paragraph does not dispute that writers can judge their work, only what they are protecting when they refuse to cut.")

# ---------------------------------------------------------------- odd sentence
q(L, 2,
  "<p>Four of the five sentences below form a coherent paragraph; one does not belong.</p><ol style=\"list-style:upper-alpha\"><li>Sleep is not a pause in learning but part of it.</li><li>During deep sleep the brain replays sequences recorded during the day, consolidating them into longer-term storage.</li><li>Dreams, whatever else they are, are the visible edge of that replay.</li><li>Adults need between seven and nine hours, though individual variation is wide.</li><li>Cutting sleep short after study measurably reduces what is retained.</li></ol><p>Which sentence does not belong?</p>",
  "D", ["A", "B", "E"],
  "A, B, C and E all concern the role of sleep in consolidating what was learned. D is a recommendation about duration; it is true but it changes the subject from mechanism to quantity.",
  "A sentence can be relevant to sleep and still be irrelevant to the paragraph's argument.")

q(L, 2,
  "<p>Four of the five sentences below form a coherent paragraph; one does not belong.</p><ol style=\"list-style:upper-alpha\"><li>Every map is an argument about what matters.</li><li>The choice of projection distorts some distances in order to preserve others.</li><li>The choice of labels decides which places are named and which vanish.</li><li>Colour and hierarchy decide what the eye finds first.</li><li>Paper maps are increasingly rare in cars, replaced by screens.</li></ol><p>Which sentence does not belong?</p>",
  "E", ["B", "C", "D"],
  "The paragraph is about how a map's design encodes a set of priorities: projection, labels, visual hierarchy. E is about the medium's decline, which is a different claim about distribution rather than representation.",
  "Each of the other sentences names a design decision; E names a format change.")

q(L, 2,
  "<p>Four of the five sentences below form a coherent paragraph; one does not belong.</p><ol style=\"list-style:upper-alpha\"><li>When a service is free, the cost is paid in something other than money.</li><li>The currency is usually attention, or data, or the friction of being persuaded.</li><li>Users rarely experience these costs as costs, which is why they are effective.</li><li>Subscription models have grown because they align revenue with use.</li><li>A price that is not on the invoice is still a price.</li></ol><p>Which sentence does not belong?</p>",
  "D", ["A", "C", "E"],
  "The paragraph is about hidden costs and why they go unnoticed; A, B, C and E all serve that argument. D is about the commercial logic of subscriptions, a neighbouring topic but a different point.",
  "D is about how a business earns, not about what a user pays.")

q(L, 3,
  "<p>Four of the five sentences below form a coherent paragraph; one does not belong.</p><ol style=\"list-style:upper-alpha\"><li>A result that no one can reproduce is not yet a finding.</li><li>Replication failures are often reported as scandal, though most reflect ordinary variation.</li><li>Journals have historically rewarded novelty over confirmation.</li><li>Peer review checks plausibility, not correctness.</li><li>Laboratories are expensive to build and maintain.</li></ol><p>Which sentence does not belong?</p>",
  "E", ["B", "C", "D"],
  "A to D build an argument about why replication is scarce and how its absence is misread. E is a fact about cost, which has no bearing on the epistemic point.",
  "Expense is a practical constraint, not a claim about what counts as a finding.")

# ---------------------------------------------------------------- para jumble
lesson("varc-5")
q(L, 3,
  "<p>Five sentences are given. Choose the order that forms a coherent paragraph.</p><ol style=\"list-style:upper-alpha\"><li>The first railways were built to move coal, not people.</li><li>Passenger traffic was an afterthought, and an unwelcome one.</li><li>Within two decades the afterthought had become the business.</li><li>Carriages were attached to freight trains almost as an experiment.</li><li>By 1870 no company could survive on freight alone.</li></ol>",
  "A B D C E", ["A B D E C", "A D B C E", "B A D C E"],
  "A sets the origin, B states the status of passenger traffic, D gives the concrete step, C reports the reversal and E closes with the outcome. Putting E before C breaks the chronology, since C explains how the reversal happened.",
  "Chronology is the spine here: origin, experiment, reversal, outcome.")

q(L, 3,
  "<p>Five sentences are given. Choose the order that forms a coherent paragraph.</p><ol style=\"list-style:upper-alpha\"><li>An index is a compression of many decisions into one number.</li><li>The decisions are about what to include and how to weight it.</li><li>Once published, the number is quoted without its decisions.</li><li>This is convenient, and it is also how a judgment becomes a fact.</li><li>The remedy is not to abandon indices but to read their footnotes.</li></ol>",
  "A B C D E", ["A C B D E", "A B D C E", "B A C E D"],
  "A gives the definition, B unpacks it, C describes what happens after publication, D draws the consequence and E prescribes. Moving D before C removes the thing D is commenting on.",
  "D begins with 'This is convenient', which must follow the situation it describes.")

q(L, 3,
  "<p>Five sentences are given. Choose the order that forms a coherent paragraph.</p><ol style=\"list-style:upper-alpha\"><li>Some problems are hard because the answer is unknown.</li><li>Others are hard because the answer is known and unwelcome.</li><li>Climate policy belongs mostly to the second kind.</li><li>The evidence has been adequate for decades.</li><li>What has been missing is not information but permission to act on it.</li></ol>",
  "A B C D E", ["B A C D E", "A B D C E", "A C B D E"],
  "A and B set up the distinction as a pair, C applies it, D supports the application and E states the conclusion. The pair A-B must stay in that order, since B refers back to 'others'.",
  "'Others' cannot open the paragraph; it needs the first kind to exist already.")

q(L, 3,
  "<p>Five sentences are given. Choose the order that forms a coherent paragraph.</p><ol style=\"list-style:upper-alpha\"><li>Removing a process requires someone to spend political capital on an absence.</li><li>A habit is cheap to keep and expensive to change.</li><li>So the process survives, and the cost stays invisible.</li><li>That asymmetry explains why organisations keep processes nobody defends.</li><li>The process was once a solution to a problem that has since moved.</li></ol>",
  "B E D A C", ["B D E A C", "E B D A C", "B E A D C"],
  "B states the asymmetry, E gives the case that exhibits it, D draws the explanation, A explains why the fix is hard and C states the result. Putting D before E leaves the explanation without its example.",
  "D begins with 'That asymmetry', so the asymmetry must already have been stated.")

# ---------------------------------------------------------------- completion
q(L, 3,
  "<p>Choose the sentence that best completes the paragraph.</p><p>The most useful thing a mentor can do is not to answer the question but to make it sharper. An answer closes a line of thinking; a better question opens one. This is why the best mentors seem, at first, unhelpful —</p>",
  "they hand the question back with the loose part exposed.",
  ["they have less experience than the people they advise.",
   "they refuse to read drafts before a deadline.",
   "they prefer written questions to spoken ones."],
  "The blank must explain the appearance of unhelpfulness in terms of the paragraph's claim about sharpening questions. Returning the question with its weak joint exposed does exactly that; the other options explain unhelpfulness by bad manners or inexperience.",
  "The sentence has to follow from 'an answer closes a line of thinking', not from anything about availability.")

q(L, 3,
  "<p>Choose the sentence that best completes the paragraph.</p><p>Inflation is often described as a rise in prices, which is like describing a fever as a rise in temperature. The description is accurate and it explains nothing. Prices rise because</p>",
  "the money people are holding is chasing fewer goods than they expected to buy.",
  ["shopkeepers decide to charge more for the same products.",
   "governments publish a price index every month.",
   "wages always rise faster than productivity."],
  "The paragraph's complaint is that a description has been mistaken for an explanation, so the blank has to supply the mechanism. Money chasing fewer goods is that mechanism; shopkeepers choosing prices restates the symptom.",
  "An explanation cannot be a restatement of the thing being explained.")

q(L, 3,
  "<p>Choose the sentence that best completes the paragraph.</p><p>Museums are often criticised for displaying objects removed from the places that gave them meaning. The criticism is right, and it is also why the objects survive. A mask in a case has lost its use but gained a curator, a climate-controlled room and a record of its provenance.</p>",
  "The question is not whether the removal was a theft but what the object is owed now that it is here.",
  ["Museums should therefore return everything they hold.",
   "Provenance records are usually incomplete.",
   "Visitors rarely read the labels in a gallery."],
  "The paragraph holds two things at once: the removal was wrong and it preserved the object. The sentence that completes it has to move the argument to what follows from both, which is the question of present obligation.",
  "A demand for blanket return picks one side and drops the paragraph's concession.")

q(L, 3,
  "<p>Choose the sentence that best completes the paragraph.</p><p>Every measurement is a negotiation between precision and honesty. Report a number to four decimal places and you imply a confidence you may not have; round it to one and you hide a difference that matters.</p>",
  "The choice of precision is a claim about what the reader is entitled to conclude.",
  ["Instruments are more accurate than they were a century ago.",
   "Statistics should always be reported to two decimal places.",
   "Readers prefer simple numbers to complex ones."],
  "The paragraph sets up a tension with no technical resolution, so the closing sentence has to name what is actually at stake in choosing a number of places. That is a claim about the reader's warranted inference.",
  "A fixed rule about decimal places would resolve the tension the paragraph has just described as real.")
