# From stolen session to payment fraud

Eyebrow: Briefing / Deep dive
Lede: Why MFA does not stop AiTM, and what I saw when I tried the attack chain myself
Badges: Identity and access · MITRE ATT&CK · ASD Essential Eight
Date: Snapshot as of 15 Dec 2026

## The short version

- An adversary-in-the-middle (AiTM) phishing page sits between the user and the real Microsoft sign-in page. The user passes MFA for real, and the attacker keeps the session cookie that comes back. MFA worked; the session was stolen after it.
- In July 2022 Microsoft described a campaign that used this to reach finance mailboxes. The attackers tried more than 10,000 organisations from September 2021, and in some cases started payment fraud 5 minutes after stealing the session.
- I built a Microsoft 365 E5 trial tenant to run a similar account compromise and BEC chain against a lab finance user, then investigate it. I stopped the lab on 15 Dec 2026 at step 1: Microsoft's defaults blocked me before any lure reached the victim.
- The test traffic I ran before the attack still shows what the post-compromise phase looks like in the logs: a standard user can give a mail client full mailbox access with no admin step, one session ID ties sign-in, consent, reads, rules and sends together, and some of the evidence an analyst expects is not there.

## Why MFA does not stop AiTM

A normal phishing page copies the look of a sign-in page and collects a password. MFA beats that: the password alone does not get the attacker in.

An AiTM page is a proxy. Per Microsoft's write-up:

- The attacker runs a server between the victim and the real sign-in page and keeps 2 TLS sessions open, one to each side.
- The victim sees the real page, with the organisation's own branding, relayed through the proxy. Only the URL is different.
- The victim types the password and completes MFA against the real service. The service issues a session cookie, and the proxy keeps a copy.
- The attacker loads that cookie into their own browser and is signed in. They never need the password or the MFA prompt again for that session.

Microsoft is clear that this is "not a vulnerability in MFA". MFA proves who started the session; it says nothing about who holds the session afterwards. The method does not matter either: a phone approval, a code or a text message all end in the same cookie.

What does stop it, from the controls Microsoft lists in the write-up and its Entra documentation:

- **Phishing-resistant MFA** (passkeys and FIDO2 security keys, Windows Hello for Business, certificate-based authentication). A passkey is bound to the site it was registered with, so it will not sign in to a proxy on another domain. Microsoft's Essential Eight guidance makes the same point the other way round: a code the user types or a push they approve is not bound to the session, so a man-in-the-middle can relay it.
- **Conditional Access** that requires a compliant device or a trusted location, checked each time the stolen cookie is used.
- **Continuous access evaluation**, which can revoke access in real time when the risk changes instead of waiting for the token to expire.

## The case: Microsoft, July 2022

Microsoft published "From cookie theft to BEC" on 12 July 2022. The chain:

1. **Lure.** An email with an HTML attachment telling the recipient they had a voice message. The HTML showed a fake download progress bar, then redirected the user.
2. **Redirector.** A site that checked an encoded copy of the user's email address in the URL before passing them on, which helped it hide from scanners.
3. **AiTM page.** An Evilginx2 page that proxied the organisation's real Microsoft sign-in page. The user signed in and passed MFA; the attacker kept the cookie.
4. **Mailbox access.** The attacker used the cookie in Outlook on the web. For days they came back every few hours, read finance mail and attachments, searched for payment threads and deleted the original phishing email.
5. **Hiding.** An inbox rule moved mail from the targeted supplier's domain to the Archive folder and marked it as read. The rule was later widened to more domains.
6. **Fraud.** The attacker replied inside existing invoice threads, then deleted the replies from Sent Items and Deleted Items, and deleted the targets' answers from Archive after reading them.

**ATT&CK.** T1566.001 Spearphishing Attachment (the HTML lure), T1557 Adversary-in-the-Middle (the proxy), T1539 Steal Web Session Cookie and T1550.004 Web Session Cookie (taking and replaying the cookie), T1564.008 Email Hiding Rules (the Archive rule).

The detections Microsoft listed sit on both sides of the cookie: sign-in signals in Entra ID Protection ("Anomalous Token", "Unfamiliar sign-in properties for session cookies", "Anonymous IP address") and mailbox signals in Defender for Cloud Apps ("Suspicious inbox manipulation rule", "Impossible travel activity").

## What I tried

The lab was a Microsoft 365 E5 trial tenant on Microsoft's defaults: security defaults on, no Conditional Access, a standard finance user with no admin role. I planned 5 steps: a phishing mail, an unusual sign-in with MFA approved by a user talked into it on a fake IT call, an OAuth consent grant to the eM Client mail app for persistence, inbox rules to forward and hide mail, and payment fraud and internal phishing from the finance mailbox.

My lab differs from the 2022 case in 2 ways that matter:

- **No AiTM proxy.** My link page was a harmless static page with no sign-in form. I chose not to build a credential-harvesting proxy. Step 2 got past MFA by social engineering instead of cookie theft. Both routes end in the same place: the attacker holds a valid session.
- **Persistence through an app, not a cookie.** The 2022 attackers kept coming back with the stolen cookie. My plan added a user consent grant to a real mail client, which gives the attacker a refresh token of their own.

The run started on 15 Dec 2026 and stopped at step 1. Nothing was bypassed.

## Which defaults stopped which step

All of these are default behaviour. I changed no setting to get past them.

| When | What I was doing | What stopped or changed it | Result |
| --- | --- | --- | --- |
| 30 Nov 2026 | Test mail from a new Outlook.com mailbox to a colleague | Default inbound spam filter in the tenant | Landed in Junk |
| 10 Dec 2026 | Normal supplier invoice (a one-page PDF) to the finance user, sent to build a baseline | Default anti-phishing filter in the tenant | Quarantined as High Confidence Phish before the user saw it; I released it as admin |
| 14 Dec 2026 | Hosting the link page | GitHub sign-up check | Refused an account for the new attacker mailbox |
| 15 Dec 2026 | Benign supplier invoice mail before the attack (noise) | Default inbound filter in the tenant | Landed in the finance user's Junk folder |
| 15 Dec 2026 | Step 1: send the lure from the attacker mailbox | Outlook.com abuse protection on a new account sending over a VPN | Account temporarily blocked; the mail never left Drafts |

What this taught me about the attack: the hard part for an outside attacker was not MFA. It was getting a mail into the inbox from a sender with no history. A brand-new free mailbox was blocked at the sending side, and invoice wording from a new external sender was treated as phishing on the receiving side. That fits the 2022 campaign's choice of HTML attachments, redirectors and mass sending across many organisations: it is built to survive this filtering at scale.

## What the logs show after a session is stolen

Before the attack I ran test traffic on a colleague account to check the hunting queries against real data: an inbox rule, a consent grant to eM Client, reads and sends from it. These are the findings that change how I would investigate the 2022 chain.

**MFA on is not the same as MFA asked.** Under security defaults, the standard users were never asked for MFA when signing in to Outlook on the web from their usual place. Every sign-in was logged as single-factor. The admin account was asked every time. Security defaults ask standard users only when Microsoft judges it necessary, so "MFA is enabled" did not mean the victim's sign-ins were protected by it.

**A standard user can hand an app the whole mailbox.** With the default consent setting, the colleague account added eM Client and consented with no admin approval. The grant held 16 delegated Microsoft Graph permissions, including Mail.ReadWrite, Mail.Send, MailboxSettings.ReadWrite (enough to make inbox rules) and offline_access (a refresh token). The token refreshed about every 80 to 90 minutes while the client ran. This is the persistence I planned for step 3, and the default allowed all of it.

**One session ID ties the chain together.** The SessionId in the Entra sign-in events matched the session ID in the Exchange mailbox audit records. One session covered the user's sign-in, the consent, the app's token refreshes and the app's reads and sends. In Outlook on the web, one SessionId also tied mail reads, creating the rule, sending a mail and deleting the rule 3 hours later. For a stolen cookie this is the thread to pull: find the session, then everything done in it.

**Mail sent through the app does not carry the attacker's IP.** Mail sent from eM Client goes through Microsoft Graph, so the email logs show a Microsoft address as the sender IP. Mail sent from Outlook on the web shows the user's real IP. Fraud mail sent through a consented app has to be linked through the app ID and session, not the IP.

**Mail hidden by a rule still looks delivered.** The email events table kept showing the original delivery folder after an inbox rule moved the mail elsewhere. The mailbox audit records (MailItemsAccessed) showed the real folder. In the 2022 case, the supplier's replies sitting in Archive would not be found from the email table alone.

**Some evidence is late, and some is missing.**

- Mailbox audit did not capture anything for the first hours of a new mailbox, and some records took about 15 hours to reach advanced hunting.
- With the default built-in protection, links were not rewritten, and the click table stayed empty for the whole tenant, so a click on a lure leaves no click record.
- One rule deletion arrived with no matching rule creation, because the rule was made before audit started. Saving the current inbox rules before removing them is the only way to keep their full content.

**Few alerts fired on the activity itself.** On the test day the only alert was "Email reported by user as not junk", and a built-in Microsoft tuning rule closed it automatically. Nothing fired for the consent, the inbox rule or the Graph send. That traffic came from the user's usual place and device, so it was not anomalous; it shows that these actions alone do not raise an alert on defaults.

**Removing the app cut it off at once.** Deleting the eM Client enterprise app stopped the client straight away with an "Authorization required" error. I did not get to test whether the grant survives a password reset, which was the main question for step 3.

## What would break the chain

My view, drawn from the 2022 case and what the lab showed:

| Step in the chain | Control | Why |
| --- | --- | --- |
| Session stolen through a proxy | Phishing-resistant MFA (Essential Eight, multi-factor authentication) | The sign-in is bound to the real site, so a proxy cannot finish it |
| Cookie replayed from another machine | Conditional Access requiring a compliant device or trusted location; continuous access evaluation | The replay fails the device or location check, or the session is cut when risk changes |
| Persistence through a consented app | User consent limited to verified publishers and low-risk permissions, with an admin consent workflow | A standard user can no longer give a third-party app Mail.ReadWrite and Mail.Send |
| Hiding and fraud in the mailbox | Hunting by session ID; MailItemsAccessed for the real folder; saved inbox rules before remediation | The email tables alone miss hidden mail and fraud sent through the app |

## What I haven't covered yet

- **The attack itself.** My run stopped at step 1, so I have no real sign-in from the attacker side, no MFA prompt result, no consent from the victim, no fraud mail and no Defender automated investigation to review.
- **An AiTM proxy.** I chose not to build one. The cookie theft part of this briefing comes from Microsoft's write-up, not from my lab.
- **Password reset vs the app grant.** Not tested.
- **Admin accounts.** The victim was a standard user by design; admin compromise was out of scope.

## Sources

- Microsoft Threat Intelligence, "From cookie theft to BEC: Attackers use AiTM phishing sites as entry point to further financial fraud", 12 Jul 2022. https://www.microsoft.com/en-us/security/blog/2022/07/12/from-cookie-theft-to-bec-attackers-use-aitm-phishing-sites-as-entry-point-to-further-financial-fraud/
- MITRE ATT&CK: T1566.001, T1557, T1539, T1550.004, T1564.008. https://attack.mitre.org/
- Microsoft Learn, "Authentication methods in Microsoft Entra ID – passkeys (FIDO2)". https://learn.microsoft.com/entra/identity/authentication/concept-authentication-passkeys-fido2
- Microsoft Learn, "Essential Eight multifactor authentication", phishing resistance. https://learn.microsoft.com/compliance/anz/e8-mfa
- My lab: project-M365-BEC-IR-Lab, phase 1 test traffic (30 Nov – 7 Dec 2026), baseline (10–13 Dec 2026) and run log (15 Dec 2026). https://github.com/hanqin-lyu/project-M365-BEC-IR-Lab
