---
blogpost: true
date: 2026-12-30
language: English
tags: CC-BY-SA-4.0, Docs-as-Code, Spec-Driven Development, Traceability, Regulatory,
excerpt: 2
---

# «Article» Spec-Driven Coding Meets the Auditor

**The agent wrote it. You sign it.**

```{figure} _figures/audit_bingo.svg
:alt: Comic scene in a bingo hall. An auditor draws the ball REQ-815 and asks who has the test. One engineer clutches a four-leaf clover and hopes for a lucky commit. A robot has stamped its whole card and shouts "Bingo! ...probably". A calm engineer has risk, requirement and test linked on her card and answers "TC-4711. Next question?"
:width: 100%
:align: center

The icons of HermesBaby and sphinx-tracey are © Alexander Mann-Wahrenberg and not covered by CC BY-SA.
```

The build was green. The test was gone. All it took was one harmless sentence in the specification.

> This test verifies REQ-001 under normal conditions.

It belongs to a fictional infusion pump, and REQ-001 is the alarm. A reviewer would approve the sentence. The link works, and the pipeline passes. But the traceability tool does not know this phrase, so in its matrix the alarm has no test. Would you notice before the auditor does?

- License: CC BY-SA-4.0
- Copyright: Alex Mann-Wahrenberg (basejumpa) 2026
- First published as "Docs-as-Code Meets the Auditor"

## From bingo word to lifeline

For years, "requirements" and "traceability" were words that engineers crossed off on a bingo card. Now coding agents write code faster than we can read it. How much of it we still have to read is [an open debate](https://www.oreilly.com/radar/principal-drift-in-practice/). For the alarm of a pump, the answer is easy: all of it. But for any amount of code, our name is on the release.

What we can always read, discuss and sign is the specification. This is the idea of **spec-driven development**: write the specification first, then let the agent build from it. The term has [no settled definition](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) yet. I mean the variant in which the specification stays alive after the code exists. It is not waterfall, because it may change with every pull request. And if you are an auditor: the abbreviation SDD does not stand for the software design description here.

In [Specification-Centered Engineering](../2026-03-Spec-Centered-Engineering/index.md) I argued that the written specification is the source of truth. Agents make the argument stronger. The specification is where a team still knows what the system should do, and why. Losing this knowledge even has a name now: [cognitive debt](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/).

But a specification does not make software safe by itself. In a [small pilot study](https://www.infoq.com/articles/when-spec-driven-development-pays-off/), five reviewers checked code with and without one. With it, they did not find more defects, and they needed almost twice the time. But they could tie 81 % of their findings to something that was specified. Without it, they could tie none. That is the difference between "this looks odd" and "this violates REQ-001".

## The example

The line of our pump can be blocked, and then an alarm has to sound. This is the complete specification, and here the bingo word is a lifeline in the literal sense:

```{literalinclude} _listings/sphinx-tracey/index.md
:language: markdown
:caption: sphinx-tracey/index.md
```

It is ordinary Markdown with two additions. An ID behind a heading or paragraph makes it an item. A short sentence such as "Verifies REQ-001." names the relation. One build turns this into a page for readers, a matrix for auditors and a data file for the pipeline.

The tool behind it is [sphinx-tracey](https://hermesbaby.github.io/sphinx-tracey/). I am its author, so read my comparisons with that in mind. It is **not released yet**: the functions are implemented, but the final acceptance is still open. Do not base an audit on it today.

## Four questions

Regulated engineering has worked from specifications for decades, and it has learned to ask uncomfortable questions. Here are four that an auditor may ask you:

![Four audit questions. Git fully answers who changed a sentence and when. It leaves gaps in identity, meaning of the approval, and trust in the tool.](_figures/four_questions.drawio.svg)

The first answer is excellent, and it comes for free, even if the name in the commit is the name of an agent. The other three leave a gap each: **identity**, **meaning** and **trust**.

## Gap 1: which test covers this risk?

Git versions files and lines. An auditor thinks in risks, requirements and tests, and in the links between them:

![Git sees three changed files. The auditor sees a test that verifies a requirement that mitigates a risk.](_figures/files_and_items.drawio.svg)

So every item needs an **identity** that survives when text moves to another file, and the links need a **type**. "Mentions" is not "verifies".

An agent needs the same. "Implement REQ-001" is a task that you can check later. "Do the part about the alarm" is not.

### A second world beside the document

The Sphinx community has had good answers to this for years. I tried two of them, [Sphinx-Needs](https://sphinx-needs.readthedocs.io) and [mlx.traceability](https://github.com/melexis/sphinx-traceability-extension). Both work. But they put a second structure beside the one that the text already has. You define an item with a dedicated directive, and a link with an option of that directive or with one more directive.

![With directives, the document has chapters, sections, paragraphs and tables, and the items and links exist beside it. With sphinx-tracey, the paragraphs and sections themselves are the items.](_figures/second_world.drawio.svg)

So the author works in two worlds. One is the document, made for the reader. The other one consists of items and links, made for the tool. While writing, you decide again and again: does this sentence belong to the document or to the item?

The first world is much older than any tool. People have ordered their thoughts in chapters, sections and paragraphs for centuries. It is almost in our DNA, and nobody needs a training for it. I did not want a second world. I wanted to make the first one traceable. A section should *be* a requirement, not *hold* one.

The reader notices the difference, too. Here is the same content twice, first with Sphinx-Needs, then with sphinx-tracey:

![Left, three framed cards with metadata from Sphinx-Needs. Right, a page with headings and paragraphs from sphinx-tracey.](_figures/cards_and_text.drawio.svg)

The cards have a real advantage: they show the links in both directions, right at the item. But they interrupt. I read a card, stop, and start again with the next one. In a long specification the headings no longer carry the thought. They only sort the objects. If the specification is the part that everybody reads, it has to be worth reading.

### From the start or later

Because the structure is already there, you can make it traceable whenever it suits you. If you know your requirements, set the IDs while you write. If your thoughts are still moving, write first, and add the IDs and relations when the text has settled.

![Three steps: write the text, add IDs behind the headings, add a sentence that connects the test with the requirement. The existing text does not change.](_figures/from_the_start_or_later.drawio.svg)

No paragraph has to move into a box. The example needs three IDs and two short sentences, and the rest stays as it was. This also helps with documents that already exist.

### A difference in philosophy

This is not a ranking. Sphinx-Needs manages information objects, with typed fields and schemas. For me, a requirement is a piece of text first. Its status does not have to be a field that somebody maintains. It can come from where it happens: the pull request, the test run, the release.

And no tool writes the good text for you. The requirements of sphinx-tracey itself are a long list, too.

```{admonition} For the audit
- **Expected:** [IEC 62304 wants to see the path](https://www.mddionline.com/business/simplifying-iec-62304-compliance-for-developers) from a hazardous situation to the risk control measure and to its verification.
- **Evidence:** the matrix, built from the reviewed document at a known commit.
- **Still open:** whether the links are true, and whether the tests were executed and passed.
```

## Gap 2: who approved this, and what did they confirm?

An agent can write the change and open the pull request. But it cannot answer for it. So two moments need a person: the approval of the specification before the agent starts, and the approval of the result.

A merged pull request looks like such an approval. It records a lot, but not everything:

![A pull request records who, when and the exact commit. By default, it does not record the meaning, the authority of the person and the date from which the document applies.](_figures/approval_gap.drawio.svg)

A merge is not a signature. sphinx-tracey does not replace one, and it does not try to. But the workflow can answer the question, if you distinguish two groups of approvers:

![Engineers approve directly in the pull request. The approval of a stakeholder without a Git account becomes an item in the document, which enters the main branch through a pull request. A missing approval stops the build, a later change of the requirement does not.](_figures/approval_paths.drawio.svg)

- **Engineers** work with Git anyway. The rule is simple: everything on the main branch was reviewed and approved in a pull request. A written procedure says what this approval means, who may give it, and that an agent may not. The settings of the Git server enforce it.
- **Stakeholders**, for example a customer or a clinical expert, usually have no Git account. Their approval becomes an item in the document: "APR-001 approves STR-001", with the date, the commit and a reference to the evidence, such as signed minutes.

Both paths meet in the pull request. There, an engineer checks that the evidence of the stakeholder exists. And if a stakeholder requirement has no approval, Tracey can stop the build.

Two limits remain. The approval item is a claim, not a signature. And the link points to the requirement, not to a certain version of it. If the text changes after the approval, no tool warns you in this setup. The configuration and the limits are described in [Ideas and impulses](https://hermesbaby.github.io/sphinx-tracey/15-ideas-and-impulses.html).

```{admonition} For the audit
- **Expected:** where the American rules for electronic records apply, [21 CFR 11.50](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11/subpart-B/section-11.50) requires a signed record to show the name, the time **and the meaning** of the signature, for example review or approval.
- **Evidence:** the written procedure, the pull request, and the evidence behind each approval item.
- **Still open:** where a regulation requires a signature, it belongs in the quality management system. What is sufficient depends on your product, your market and your auditor. Decide it before the audit, not in it.
```

## Gap 3: how do you know that your tool is right?

Back to the sentence from the beginning. As soon as a decision relies on a tool, the useful question is not "does it work?" but "**how does it fail, and would I notice?**" Here are two deliberate mistakes:

![A typo in the ID stops the build. An unknown sentence passes the build and is only found by the coverage check.](_figures/loud_and_silent.drawio.svg)

Both mistakes lose the verification. The left one is harmless, because the build stops. The right one is dangerous. The sentence reads well, the link works, and a reviewer sees nothing wrong. Any fluent author can write it, human or agent.

The tool could guess what the sentence means. It does not, on purpose. It only recognizes defined phrases, without any AI, so the same text always gives the same result. The price is that you need a second check:

```text
sphinx-tracey check index.tracey.json \
  --source REQ --target TC --relationship verifies \
  --direction backward --min-coverage 100
```

The lesson applies to every tool of this kind: **a green build proves that the tool found no error. It does not prove that the tool saw everything.** The coverage check has a limit, too: it does not report a requirement that nobody has written down.

### See it fail first

Test-driven development has a good rule for this: watch the test fail before you make it pass. You would not trust a test that you have never seen fail. So why trust a traceability check that has never been red? Put the coverage check into the pipeline, and give it a mistake that it has to find.

The same doubt helps with agents. If one agent writes the code and the test, both can contain the same misunderstanding. A green test then shows that they agree with each other, not with the requirement. That is why the link from the test back to the requirement matters, and why a person should read both ends of it.

```{admonition} For the audit
- **Expected:** ISO 13485 asks in section 4.1.6 for a [risk-based validation](https://www.vde.com/topics-en/health/consulting/validation-of-qms-software) of software used in the quality management system, before its first use. A traceability tool that feeds your release decision is a candidate.
- **Evidence:** a documented validation for your use. The deliberate mistake can be one step of it, but it does not replace it.
- **Still open:** everything that the tool cannot see, such as a requirement that is missing or wrong.
```

## What stays with whom

![Git answers what changed. The traceability tool answers what belongs together. The quality management system answers who approved it. People answer whether it is true and enough.](_figures/who_does_what.drawio.svg)

The last row is the most important one. "TC-001 verifies REQ-001" is a statement by the author. It does not say that the test was executed, that it passed, or that it is a good test. No agent takes this row over.

Spec-driven says what should be built. Test-driven checks that the result does what the test expects. The auditor asks for the link between the two, and for a person who stands behind it. None of this replaces the quality management system. It gives it something better to work with: documents that people want to read, with a history that nobody has to maintain by hand, and links that a machine can check.

The agent wrote it. You sign it. So make sure that you sign something you can read.

## Try it yourself

Both versions of the example are [next to this article](https://github.com/basejumpa/basejumpa.github.io/tree/main/docs/blog/2026-12-Docs-As-Code-Meets-The-Auditor/_listings). Put the sentence from the beginning into the one for sphinx-tracey, and watch the test disappear. If you try it, I am glad about [every issue](https://github.com/hermesbaby/sphinx-tracey/issues).

The results come from sphinx-tracey at commit `16366cf` with Sphinx 8.2.3, and Sphinx-Needs 9.4.0 with Sphinx 9.2.0. The example and the two mistakes gave the same results at commit `19723d4`. This article describes engineering practice. It is not regulatory or legal advice.
