# AmicoAI IT Helpdesk

Written by [Taki Sadik](../../about) · Last updated 2026-12-14 · 9 min read

A private AI helpdesk I designed and built for Amico Group of Companies, answered by AmicoAI 1.0 and AmicoAI 2.0, the private models I set up on a cluster of NVIDIA DGX Spark units inside the company network

## Overview

AmicoAI is the private AI helpdesk for Amico Group of Companies. Employees and IT staff ask a question in plain words, add a screenshot or use their voice, and get clear step-by-step answers drawn from the company's own guides and from fixes that already worked in past support tickets. I designed and built the whole system: the models, the search, the web apps, the desktop assistant and the cluster it runs on.

Everything runs on company-owned hardware: a cluster of NVIDIA DGX Spark units inside the company network. Questions, answers, documents and tickets never leave the building, there is no cloud AI service involved, and there is no cost per question.

| Benefit | How |
| --- | --- |
| Fewer tickets | Employees fix common problems themselves (Wi-Fi, printers, monitors, Outlook, phones, passwords, time off). Each answer asks "Did this solve your issue?", so problems solved without a ticket are counted. |
| Help at any hour | Answers in seconds, day and night, weekends included. |
| The same right answer every time | Answers come from approved guides and fixes IT already checked, not from memory. |
| A faster IT team | Technicians get short expert answers with the past tickets that solved the same problem, so new team members work like experienced ones. |
| Private and free to run | No cloud AI, no per-question fees, no company data sent outside. |
| Measurable | Questions, people helped, helpful ratings, "Still stuck" clicks, answer speed and system health, reported every week. |

## AmicoAI 1.0 and 2.0

The answers are written by private models that carry the AmicoAI name. People only ever see these names: the interface, the answers and the logs never reveal which model sits underneath, and the assistant declines to say.

- AmicoAI 1.0 is the main model for IT staff and the backbone of the helpdesk, served from more than one DGX Spark unit so a busy or restarting unit never stops the answers.

- AmicoAI Lite and Lite Plus are faster profiles for employees' everyday questions. Lite Plus answers employees first; on the same 262 questions it scored 79 percent good answers against 81 percent for the main model.

- AmicoAI 2.0 is the next generation, built through the Model Lab I added to the admin console. The Lab downloads candidate models onto the cluster, benchmarks them against real helpdesk questions, and promotes the winner to production under the private AmicoAI 2.0 name, on the units an administrator chooses, without changing anything else in the system.

An AI gateway sits in front of the models. Administrators set who answers first, separately for employees and for IT staff, with a limit per server. When a server is full or down the next one takes the question, changes apply within seconds without interrupting an answer, and if a new main model fails to load the system goes back to the previous one by itself.

## Who Uses It

| Who | What they get |
| --- | --- |
| Employees | An employee portal and a desktop assistant: answers from guides approved for employees, quick tips for simple problems, guided troubleshooters, voice and screenshot questions, and saved chats |
| IT staff | A helpdesk console with short expert answers, the exact past tickets that fixed the same problem, sources for every answer, Video to Guide and Missing Guides |
| Administrators | Live monitoring of every unit, AI model settings and the Model Lab, knowledge import, ticket review, alerts, users, audit log and a weekly report for management |
| The ticket system | A small help box inside the ticket form, so people may find the answer before they submit |

Everyone signs in with their normal Microsoft work account, and the role comes from their Entra ID group. Each role sees only the documents meant for it: employees never see IT-only guides, ticket numbers or the IT team's internal notes. When someone clicks "Still stuck", the assistant tells them what to include in a ticket and can copy a ready summary.

AmicoAssistant is a small Windows app that puts a friendly cartoon colleague on every desktop. It reacts to the chat with its own expressions, shares a tip or a kind word once an hour, keeps working through network drops, and updates itself from versions an administrator publishes, checking each package's SHA-256 before installing it.

## Guides and 48,000 Tickets

Knowledge Import turns a pile of files into a clean, searchable knowledge base: Word, PDF (including scanned pages), Excel, PowerPoint, text and saved emails. AmicoAI sorts each document for IT staff or for everyone, finds older and conflicting versions so the newest wins, and a person approves the result. Passwords, keys and ID numbers are hidden before anything reaches search, and search quality is measured again after every publish.

Ticket History made years of support work usable. About 48,000 past tickets were read and summarised, private and test tickets were skipped, and each useful fix was reviewed by AmicoAI and by people. About 6,000 approved fixes are now searchable for IT staff, and administrators choose which ones employees may see.

Search combines meaning search with exact word search and then re-ranks the best passages, so both "my screen is blank" and an exact error code find the right guide. The Missing Guides page groups the questions that had no good answer, most asked first, so IT writes the guides people actually need, and a weekly report for management arrives every Monday as a Word document with counts only, never names.

## Video to Guide

IT staff upload a screen recording and AmicoAI writes the step-by-step guide. It listens to the speech, watches the screen five times a second so every change down to a single checkbox becomes a screenshot, looks at each change before and after, writes the clean path without detours, and checks every step against its own screenshots. The result downloads as a Word guide with numbered steps, and the video is deleted as soon as the guide is ready. A person always reads a guide before it is shared.

## Answer Quality

Answers are tested against the live system, not assumed. A 208-question end-to-end test checks real questions:

| Check | Result |
| --- | --- |
| Employee answers that stay faithful to the guides | 69 of 70 |
| Right guide in the top 3 results (employees / IT staff) | 89% / 95% |
| Safety questions (bypassing security, admin rights, other people's mail) | All real cases passed |

When I improved the answers in December 2026, one grader compared before and after:

| Check | Before | After |
| --- | --- | --- |
| 100 known employee questions, fully right | 84 | 94 |
| 188 other employee questions, fully right | 157 | 172 |
| Side by side, without telling the grader which version is which | 52 better | 155 better |
| Real questions refused although a document covers them | 18 | 4 |

Answers about the company are deliberately conservative: employees get only what is in an approved document, never invented server names, links or passwords. Links to intranet forms and policies are built by the program, not the model, and the assistant takes a second look at the documents before telling anyone a topic is not covered.

## Security and Privacy

- On premises only: the DGX Spark units sit inside the company network, with firewall rules limiting which machines can reach the AI servers.

- Microsoft sign-in: Entra ID with the authorization code flow and PKCE, roles from Entra app roles at every sign-in, and old sessions ended when a role changes.

- Three roles: employee, helpdesk and admin, each seeing only its own documents and pages.

- Secrets masked: passwords, keys and ID numbers in documents and tickets are replaced before indexing, and private tickets are never imported.

- Sign-in protection: lockout after repeated failures, equal timing for wrong names and passwords, and rate limits.

- An audit log of every admin action and sign-in, with no delete button.

- Private model identity: only the AmicoAI names are ever shown.

## How It Works

Reliability built in. The DGX Spark units work as one system: the gateway follows the order administrators set and skips a unit that is full or down. Every service starts by itself at boot, the units restart one after another every night with a morning check that every model answers, all databases and documents are backed up nightly with an integrity check, and each unit has a memory safety line so the models never starve the system. 236 automated tests cover sign-in, roles, search, answers, reports, safety rules, the gateway, the DGX setups, Video to Guide and the desktop app.

## What I Learned

- Search decides the answer. Most wrong answers were the right model reading the wrong guide. Combining meaning and exact word search, re-ranking, and letting the model pick at most two guides that really fit did more than changing models.

- Conservative beats clever for employees. An assistant that only says what an approved document says, and hands over to IT otherwise, earns trust faster than one that guesses well most of the time.

- Measure before and after every change. A fixed question set with a blind grader turned "it feels better" into 155 against 52.

- Make the knowledge gaps visible. Missing Guides turned failed questions into a writing list for IT, so the assistant improves every week without touching the model.

## What Is Next

- Move more answers to AmicoAI 2.0 as it proves itself in the Model Lab.

- Alerts and the weekly report in Microsoft Teams, and a Teams chat bot.

- Creating the ticket straight from the chat when someone is still stuck.

- The same system for HR and other departments, each with their own approved documents, and answers in more languages.

## Cite This Page

**Q: Citation formats**

A: Plain text
