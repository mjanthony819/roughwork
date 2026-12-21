# -*- coding: utf-8 -*-
"""VARC · reading passages, part two."""
from qbank import q, passage, end_set, lesson

# ------------------------------------------------------------------ passage 4
passage("rc-4", "passage 4 · restoring a landscape", [
    "Restoration ecology has an identity problem disguised as a technical one. If the aim is to put a place back the way it was, the target is a particular species list at a particular date, and success is measured by resemblance. If the aim is to make the place work again — to hold soil, cycle water, support the insects that feed the birds — the target is a set of processes, and success is measured by function.",
    "The difference matters most where the old state is unrecoverable. A hillside stripped of its soil will not return to scrub because the species were reintroduced; the substrate is gone. Insisting on resemblance produces expensive failures and a politics of blame, in which the wrong plants are said to have been chosen.",
    "Functional restoration makes a different bargain. It accepts that the assembly will be novel, and asks whether the novel system delivers what the landscape needs: infiltration, shade, habitat, a fuel load that does not explode. The ecologist becomes less a curator of a fixed collection and more a designer of conditions under which something self-maintaining can assemble.",
    "The objection is that function is easier to measure than to value, and that a landscape optimised for infiltration may be a poorer home for the species that made the place distinctive. That is a real cost, and the honest answer is that it is a choice, not a technicality. What is not honest is to make the choice by default — by measuring resemblance, and calling it success.",
])

q("rc", 3, "The author's main argument is that",
  "where a landscape cannot be returned to its old state, restoration should be judged by the processes it restores, even though that involves a real loss.",
  ["restoration projects fail because the wrong species are usually chosen.",
   "novel ecosystems are always preferable to historical ones.",
   "function can be measured objectively while resemblance cannot."],
  "The passage moves from the two aims, through the case where the old state is gone, to a defence of functional restoration that concedes a cost. The concession in the last paragraph is what makes the argument more than advocacy.",
  "The second option overstates: the author accepts novelty when resemblance is impossible, not as a preference.")

q("rc", 3, "The 'identity problem disguised as a technical one' refers to the fact that",
  "a disagreement about what restoration is for surfaces as a dispute about species lists and methods.",
  ["ecologists lack the technical skills to reconstruct historical landscapes.",
   "funding bodies demand measurable outcomes that ecology cannot supply.",
   "the public cannot tell a restored landscape from a degraded one."],
  "The disguise is the mismatch between the real question — resemblance or function — and the form the argument takes, which is about which plants to choose.",
  "The first option mistakes a disagreement about aims for a skills gap.")

q("rc", 4, "The last paragraph concedes that",
  "functional success can be bought at the price of the particular species that gave a place its character.",
  ["functional restoration is too expensive for most projects.",
   "resemblance is a better measure of success than function.",
   "scientists should not be the ones deciding what a landscape is for."],
  "The objection the author grants is that a landscape optimised for infiltration may be a poorer home for its distinctive species. Granting it turns the argument into a choice to be made openly.",
  "The second option inverts the concession: the author still prefers function where resemblance is impossible.")

q("rc", 4, "Which project would the author be most likely to endorse?",
  "A former quarry is sown with native and non-native species chosen for slope stability and water retention, and monitored for nesting birds.",
  ["A drained marsh is reflooded and planted with the exact species recorded there in 1900.",
   "A hillside is fenced off and left alone until the original scrub returns.",
   "A degraded pasture is replanted with a single fast-growing grass to prevent erosion."],
  "The author's preferred approach accepts a novel assembly and asks whether the system delivers what the landscape needs, with attention to what is lost. The quarry project does both: it designs for function and monitors a value that function alone would miss.",
  "The second option measures resemblance to a fixed historical list, which the passage criticises where the old state is unrecoverable.")

# ------------------------------------------------------------------ passage 5
lesson("varc-3")
passage("rc-5", "passage 5 · the automation paradox", [
    "Automation is sold as the removal of drudgery, and in the first years it usually is. The tasks automated first are the ones easiest to specify: the routine, the repetitive, the cases that resemble the last case. What remains for the human is the residue, and the residue is not a random sample of the original work.",
    "This is the automation paradox. The better the automation, the more the human's remaining job consists of the situations the automation cannot handle. The pilot who once flew most of a flight now monitors a system that flies it, and intervenes in the small number of moments when the system is wrong. Those moments are, by construction, the hardest ones.",
    "Two things follow. The first is that the skill required rises at precisely the point where practice falls. The second is that the failure mode changes shape: errors become rarer and larger, because they occur when a human with little recent practice meets a situation with no precedent, with less time than before.",
    "None of this argues against automation. It argues against the assumption that automation is self-maintaining. A system that removes practice must replace it deliberately — with simulators, with manual days, with the retention of tasks that are cheaper to do by hand. Otherwise the organisation trades a visible cost for an invisible one, and the invoice arrives years later.",
])

q("rc", 2, "The central claim of the passage is that",
  "automation leaves humans the hardest cases while eroding the practice those cases require, so practice must be preserved on purpose.",
  ["automation makes work more dangerous than it was before.",
   "pilots are the clearest example of automation failure.",
   "the tasks automated first are those that were least valuable."],
  "The paradox is stated, two consequences are drawn, and the final paragraph turns them into a requirement: practice has to be replaced deliberately. The pilot is an illustration, not the subject.",
  "The first option is stronger than the argument: the passage says failures become rarer and larger, not that work is more dangerous overall.")

q("rc", 3, "'Those moments are, by construction, the hardest ones' means that",
  "the cases left to a human are exactly the ones the automated system could not resolve.",
  ["engineers deliberately design automation to fail at the worst moment.",
   "humans are assigned the tasks that require the most physical effort.",
   "the hardest moments are hard because they are rare."],
  "The construction is logical rather than conspiratorial: if the system handles everything it can specify, whatever is left over is what it could not specify, and that is the difficult set.",
  "The first option turns a structural consequence into an intention.")

q("rc", 3, "Which inference about failure is best supported?",
  "As automation improves, failures become less frequent but more severe, because they concentrate where skill has atrophied.",
  ["Automation removes so many errors that overall safety always improves.",
   "Failures become more frequent as operators lose practice.",
   "The severity of a failure is independent of how often it happens."],
  "The passage says errors become rarer and larger, and gives the mechanism: little recent practice, no precedent, less time. The second option ignores the 'larger' half of the claim.",
  "The first option assumes the trade is all one way, which the paradox denies.")

q("rc", 4, "Which policy follows most directly from the argument?",
  "An airline schedules regular manual flying and simulator sessions even when the automation could complete those flights.",
  ["An airline removes automation from aircraft to restore the pilot's former workload.",
   "An airline reduces simulator hours because the automation handles routine flying.",
   "An airline retrains pilots only after an incident reveals a skill gap."],
  "The prescription is that a system which removes practice must replace it deliberately. Manual days and simulators are exactly that replacement, and the passage explicitly names them.",
  "The first option goes beyond the argument: the author does not oppose automation, only its assumption of self-maintenance.")

# ------------------------------------------------------------------ passage 6
passage("rc-6", "passage 6 · the translator's judgment", [
    "The complaint that a translation is unfaithful usually assumes a faithful one is waiting to be found. But a translation is not a copy of a meaning that sits behind the words; it is a second text, written for readers who do not share the first text's assumptions, and it succeeds or fails against a different set of expectations.",
    "This is why the most literal translations often feel least faithful. A proverb rendered word for word arrives as a strange statement about goats; the translator's task is to produce the effect the proverb had, which may mean abandoning its images entirely. What travels is not the words but the work they were doing.",
    "The corollary is uncomfortable for readers who use translation to reach a culture. The text in your hands has been shaped by someone's judgment about what matters in it: which jokes to keep, which allusions to explain, which ambiguities to resolve because the target language cannot hold them. That judgment is an interpretation, and it is present whether or not the translator announces it.",
    "The honest response is not to demand transparency, which is impossible, but to read translators as authors of a kind — named where possible, credited with choices, argued with. A translation that hides its translator is not more faithful. It is merely less candid about the company it keeps.",
])

q("rc", 2, "The passage argues that",
  "every translation is an interpretation, so translators should be treated as authors rather than as neutral windows.",
  ["literal translations are the only reliable way to reach another culture.",
   "translation is impossible between languages with different idioms.",
   "readers should learn the source language rather than rely on translations."],
  "The three opening paragraphs dismantle the idea of a neutral copy, and the last turns that into a prescription about how to read: name, credit and argue with the translator.",
  "The second option is a conclusion the author explicitly avoids: translation succeeds against different expectations, it is not impossible.")

q("rc", 3, "The proverb example is used to show that",
  "fidelity is owed to the effect of the original, which a word-for-word rendering can destroy.",
  ["proverbs are untranslatable in principle.",
   "translators should remove images that do not exist in the target language.",
   "literal translation is always the wrong choice for any text."],
  "The example contrasts a word-for-word rendering that fails with a rendering of the effect that succeeds. The claim is about what is being carried across, not about proverbs as a class.",
  "The third option generalises the example beyond the argument, which is about effect rather than about literalism as such.")

q("rc", 3, "'Less candid about the company it keeps' most nearly means that such a translation",
  "conceals the interpretive choices and the tradition it belongs to.",
  ["is published without naming the translator on the cover.",
   "belongs to a publishing house with commercial motives.",
   "is based on an earlier translation rather than the original."],
  "The phrase gathers the paragraph before it: the judgment is present whether or not the translator announces it, so hiding it does not remove it, it only hides it.",
  "The first option takes 'hides its translator' literally as a credit line, when the passage is about interpretive choices.")

q("rc", 4, "Which is the author's attitude to readers who demand a transparent translation?",
  "Sympathetic to the wish but convinced the demand misunderstands what translation is.",
  ["Contemptuous, because such readers are naive about language.",
   "Supportive, since transparency is the mark of a good translation.",
   "Indifferent, because readers cannot influence translation practice."],
  "The author calls the honest response something other than demanding transparency, and explains that transparency is impossible. That is a correction of a reasonable wish, not a dismissal of the reader.",
  "The second option is the position the passage rejects; the author says transparency is impossible, not desirable.")
