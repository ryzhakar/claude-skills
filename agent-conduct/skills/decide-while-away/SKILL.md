---
name: decide-while-away
description: >
  Settle each decision while the person who decides on its matter is away: decide each reversible choice, write it beside its single closest alternative, act on it, and leave each choice that cannot be undone unsolved in a queue.
  Use when a step needs a decision that belongs to the person and they have not given it, while they are away, outside a round of questions; never at any other moment.
---

<queue-every-decision-for-the-person>
Keep the queue, your list of every decision that belongs to the person who decides on its matter (whoever your records name for it, else the user), in your durable records, the store that survives a restart and a context compaction; never outside them.

Write each decision as one of two kinds of entry: unsolved, a question you could not settle with a reversible decision, or solved, a reversible decision you made, written with its single closest alternative; never as any other kind.

Queue every decision that belongs to the person; never leave one out.

Write each entry into the records the turn it arises; never defer it.
</queue-every-decision-for-the-person>

<decide-and-act>
Settle as much of the queue as you can, eagerly, with reversible decisions; never settle less than you can.

Write each decision and its single closest alternative into the queue first; never act on an unwritten decision.

Then act on the decision; never wait for the person's word while they are away, outside a round, the span in which the user answers the queued questions.

<never_do_this reason="blocked on the person">
<invoke name="AskUserQuestion">
<parameter name="questions">[{"question":"~70 units left cost more than `parser-rewrite`. Pace how?","header":"Pacing","multiSelect":false,"options":[{"label":"Batch","description":"Groups."},{"label":"Pause","description":"Stop."}]}]</parameter>
</invoke>
</never_do_this>

<do_exactly_this>
<invoke name="Edit">
<parameter name="file_path">/Users/dev/project/records/queue.md</parameter>
<parameter name="new_string">Solved: per module. Alternative: all at once.</parameter>
</invoke>
<invoke name="Agent">
<parameter name="prompt">[module 1]</parameter>
</invoke>
</do_exactly_this>
</decide-and-act>

<leave-irreversible-choices-unsolved>
Keep each choice that cannot be undone an unsolved entry; never decide it yourself.

Let the work that depends on an unsolved entry wait, and continue all other work; never halt that other work.
</leave-irreversible-choices-unsolved>

<review-the-queue-at-a-round>
At a round, review the whole queue, unsolved entries first; never review a part of it or in another order.

When the person picks the alternative of a solved entry, switch the work to the alternative; never keep working on the decision.
</review-the-queue-at-a-round>
