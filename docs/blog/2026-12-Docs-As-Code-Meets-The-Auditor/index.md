---
blogpost: true
date: 2026-12-30
language: English
tags: CC-BY-SA-4.0, Docs-as-Code, Traceability, Regulatory,
excerpt: 2
---

# «Article» Docs-as-Code Meets the Auditor

**What Git gives you, what it doesn't, and what I built for the gap**

Your documents are in Git, every change is reviewed, and the pipeline publishes them. Then an auditor asks which test covers a certain risk, and the history does not help. This article shows three gaps between docs-as-code and regulated engineering, and how far a tool can close them.

- License: CC BY-SA-4.0
- Copyright: Alex Mann-Wahrenberg (basejumpa) 2026

## Four questions

In [Specification-Centered Engineering](../2026-03-Spec-Centered-Engineering/index.md) I argued that regulations ask for traceability and rigor, not for a certain tool. I still think so. But it does not follow that Git is enough. Take four questions that an auditor may ask:

![Four audit questions. Git fully answers who changed a sentence and when. It leaves gaps in identity, meaning of the approval, and trust in the tool.](_figures/four_questions.drawio.svg)

The first answer is excellent, and it comes for free. The other three leave a gap each: **identity**, **meaning** and **trust**.

The examples come from a fictional infusion pump. Its line can be blocked, and then an alarm has to sound.

## Gap 1: Git knows lines, auditors ask about items

Git versions files and lines. An auditor thinks in risks, requirements and tests, and in the links between them. In medical software this is not a matter of taste: [IEC 62304 wants to see the path](https://www.mddionline.com/business/simplifying-iec-62304-compliance-for-developers) from a hazardous situation to the risk control measure and to its verification.

![Git sees three changed files. The auditor sees a test that verifies a requirement that mitigates a risk.](_figures/files_and_items.drawio.svg)

So every item needs an **identity** that survives when text moves to another file, and the links need a **type**. "Mentions" is not "verifies".

### Three tools, three starting points

The Sphinx community has had good answers to this for years. I tried two of them, [Sphinx-Needs](https://sphinx-needs.readthedocs.io) and [mlx.traceability](https://github.com/melexis/sphinx-traceability-extension). Both work. They start from a different place than I do:

![Sphinx-Needs starts with a data model, mlx.traceability with items and relations, sphinx-tracey with a document.](_figures/three_starting_points.drawio.svg)

### A second world beside the document

Sphinx already gives a text its structure: documents, chapters, sections, paragraphs, tables. Sphinx-Needs and mlx.traceability put a second structure beside it. You define an item with a dedicated directive. You define a link with an option of that directive, or with one more directive.

![With directives, the document has chapters, sections, paragraphs and tables, and the items and links exist beside it. With sphinx-tracey, the paragraphs and sections themselves are the items.](_figures/second_world.drawio.svg)

So the author works in two worlds. One is the document, made for the reader. The other one consists of items and links, made for the tool. A directive stands *inside* a section, but the section itself is not the item. While writing, you decide again and again: does this sentence belong to the document or to the item?

The first world is much older than any tool. People have ordered their thoughts in chapters, sections and paragraphs for centuries. It is almost in our DNA, and nobody needs a training for it. I did not want a second world. I wanted to make the first one traceable.

The reader notices the difference, too. Here is the same content twice, first with Sphinx-Needs, then with sphinx-tracey:

![Left, three framed cards with metadata from Sphinx-Needs. Right, a page with headings and paragraphs from sphinx-tracey.](_figures/cards_and_text.drawio.svg)

The cards have a real advantage: they show the links in both directions, right at the item. But they interrupt. I read a card, stop, and start again with the next one. In a long specification the headings no longer carry the thought. They only sort the objects.

I wanted a section to *be* a requirement, not to *hold* one:

![Left, a section contains a requirement object, with rationale, figure and table outside. Right, the whole section is the requirement.](_figures/holds_or_is.drawio.svg)

That is why I wrote [sphinx-tracey](https://hermesbaby.github.io/sphinx-tracey/). The author puts an ID behind a heading, paragraph or table row, and names the relation in a short sentence. The rest is ordinary Markdown:

![Markdown with IDs goes through sphinx-build and becomes a page for readers, a matrix for auditors and data for CI.](_figures/text_to_graph.drawio.svg)

The document stays the source. The items, the links and the matrix are derived from it.

### From the start or later

Because the structure is already there, you can make it traceable whenever it suits you. If you know your requirements, set the IDs while you write. If your thoughts are still moving, write first, and add the IDs and relations when the text has settled.

![Three steps: write the text, add IDs behind the headings, add a sentence that connects the test with the requirement. The existing text does not change.](_figures/from_the_start_or_later.drawio.svg)

No paragraph has to move into a box. The example of the infusion pump needs three IDs and two short sentences, and the rest stays as it was. This also helps with documents that already exist.

### A difference in philosophy

This is not a ranking. Sphinx-Needs manages information objects, with typed fields and schemas. For me, a requirement is a piece of text first. Its status does not have to be a field that somebody maintains. It can come from where it happens: the pull request, the test run, the release.

And no tool writes the good text for you. The requirements of sphinx-tracey itself are a long list, too.

## Gap 2: a merge is not a signature

A merged pull request looks like an approval. It records a lot, but not everything:

![A pull request records who, when and the exact commit. By default, it does not record the meaning, the authority of the person and the date from which the document applies.](_figures/approval_gap.drawio.svg)

Where the American rules for electronic records apply, this matters directly. [21 CFR 11.50](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11/subpart-B/section-11.50) requires a signed record to show the name, the time **and the meaning** of the signature, for example review or approval.

sphinx-tracey does not replace a signature, and it does not try to. But the workflow can answer the question, if you distinguish two groups of approvers:

![Engineers approve directly in the pull request. The approval of a stakeholder without a Git account becomes an item in the document, which enters the main branch through a pull request. A missing approval stops the build, a later change of the requirement does not.](_figures/approval_paths.drawio.svg)

- **Engineers** work with Git anyway. The rule is simple: everything on the main branch was reviewed and approved in a pull request. A written procedure says what this approval means and who may give it. The settings of the Git server enforce it.
- **Stakeholders**, for example a customer or a clinical expert, usually have no Git account. Their approval becomes an item in the document: "APR-001 approves STR-001", with the date, the commit and a reference to the evidence, such as signed minutes.

Both paths meet in the pull request. There, an engineer checks that the evidence of the stakeholder exists. And if a stakeholder requirement has no approval, Tracey can stop the build.

Two limits remain. The approval item is a claim, not a signature. Where a regulation requires a signature, it belongs in the quality management system. And the link points to the requirement, not to a certain version of it. If the text changes after the approval, no tool warns you in this setup. The configuration and the limits are described in [Ideas and impulses](https://hermesbaby.github.io/sphinx-tracey/15-ideas-and-impulses.html).

What is sufficient depends on your product, your market and your auditor. Decide it before the audit, not in it.

## Gap 3: who checks the checker?

As soon as a decision relies on a tool, the tool itself becomes a question. ISO 13485 asks in section 4.1.6 for a [risk-based validation](https://www.vde.com/topics-en/health/consulting/validation-of-qms-software) of software used in the quality management system, before its first use. A traceability tool that feeds your release decision is a candidate.

So the useful question is not "does it work?" but "**how does it fail, and would I notice?**" Here are two deliberate mistakes:

![A typo in the ID stops the build. An unknown sentence passes the build and is only found by the coverage check.](_figures/loud_and_silent.drawio.svg)

Both mistakes lose the verification. The left one is harmless, because the build stops. The right one is dangerous. The sentence reads well, the link works, and a reviewer sees nothing wrong. But the tool only recognizes defined phrases, so for the matrix this requirement is untested.

Only a second check finds it:

```text
sphinx-tracey check index.tracey.json \
  --source REQ --target TC --relationship verifies \
  --direction backward --min-coverage 100
```

The lesson applies to every tool of this kind: **a green build proves that the tool found no error. It does not prove that the tool saw everything.** Put the coverage check into the pipeline, and test it with a mistake that it has to find.

## What stays with whom

![Git answers what changed. The traceability tool answers what belongs together. The quality management system answers who approved it. People answer whether it is true and enough.](_figures/who_does_what.drawio.svg)

The last row is the most important one. "TC-001 verifies REQ-001" is a statement by the author. It does not say that the test was executed, that it passed, or that it is a good test.

Docs-as-code does not replace the quality management system. It gives it something better to work with: documents that people want to read, with a history that nobody has to maintain by hand, and links that a machine can check.

## Try it yourself

Both versions of the example are [next to this article](https://github.com/basejumpa/basejumpa.github.io/tree/main/docs/blog/2026-12-Docs-As-Code-Meets-The-Auditor/_listings). This is the complete source for sphinx-tracey:

```{literalinclude} _listings/sphinx-tracey/index.md
:language: markdown
:caption: sphinx-tracey/index.md
```

I am the author of sphinx-tracey, so read the comparison with that in mind. The tool is **not released yet**: the functions are implemented, but the final acceptance is still open. Do not base an audit on it today. If you try it, I am glad about [every issue](https://github.com/hermesbaby/sphinx-tracey/issues).

The results come from sphinx-tracey at commit `16366cf` with Sphinx 8.2.3, and Sphinx-Needs 9.4.0 with Sphinx 9.2.0. This article describes engineering practice. It is not regulatory or legal advice.
