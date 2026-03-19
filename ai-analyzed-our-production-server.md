# AI Analyzed Our Production Server in Seconds. Here's What It Found.

## A complete health report from 254,000 requests, 22 containers, and 13 days of log data. Delivered in under two seconds.

---

We run a production server with 22 Docker containers. Reverse proxy with automatic SSL. SSO authentication. Multiple public-facing websites. A complete observability stack built on Grafana, Prometheus, Loki, and Alloy.

The server generates massive amounts of data every second. Metrics, logs, traffic flows, error codes, container statistics. All collected in real time.

Normally, an engineer sits in front of Grafana dashboards and reviews everything manually. Clicking through panels. Filtering logs in Loki. Correlating patterns across data sources. Trying to build a complete picture.

We tried something different.

We exported all the data and fed it to an AI model with a simple instruction:

> "Analyze the server's health, identify problems, and prioritize actions."

The result came back in under two seconds.

---

## The Stack

Our monitoring stack is standard for modern Docker environments.

**Grafana Alloy** collects metrics, logs, and traces from all 22 containers. **Prometheus** stores time-series data with 30-day retention. **Loki** stores log data with 30-day retention. **Grafana** visualizes everything in dashboards.

It's a proven stack. Thousands of companies run it. It gives you visibility.

But visibility is not the same thing as understanding.

---

## What the AI Delivered

### Capacity Analysis

The AI immediately identified that the server is massively over-provisioned.

**1.4%** average CPU utilization over 13 days. 16 threads available.

**5.9%** memory usage. 3.7 GB out of 64 GB.

**22.5%** disk usage. 105 GB out of 435 GB.

**0.18** load average on 16 cores.

It concluded that the server can handle **10 times the current traffic volume** without upgrades. It also noted a slight upward trend in memory usage (6.8% to 8.3% over 13 days) and assessed it as normal cache fill. Nothing to act on.

Something a manual review would have confirmed. But not quantified as quickly.

---

### Traffic Analysis: 254,000 Requests

This is where it gets interesting.

The AI broke down all traffic by site, by status code, and by pattern. It found that **29% of all traffic was 404 errors.** 72,473 Not Found responses in 13 days.

That sounds catastrophic.

But the AI didn't stop at the number. It dug deeper.

---

### Deep Dive: 72,473 Not Found Errors

Instead of just flagging "high 404 rate" as a problem, the AI categorized every single response into five groups.

**~45,000 (62%) were automated vulnerability scanners.** IP addresses systematically probing webhook endpoints, configuration files, and admin paths. They search for docker-compose.yml, credentials.json, .env files, and hundreds of other known targets. Normal internet noise. The server responds correctly with 404. Not actionable.

**~15,000 (21%) were WordPress ghost traffic.** Bots still expecting WordPress endpoints on sites that migrated to a modern JavaScript framework. They look for /wp-json/, /feed, /wp-sitemap.xml. Low priority.

**~8,000 (11%) were authentication probing.** Bots testing the SSO gateway. Not actionable.

**~3,000 (4%) were missing redirects from the old site.** Legacy URL structures that real users and Google still visit. **Actionable. Affects SEO.**

**~1,500 (2%) were SEO discovery requests.** AI crawlers looking for llms.txt, ads.txt, and similar files. Low priority.

This kind of categorization would take an engineer hours to perform manually. You'd need to cross-filter Loki logs with IP databases, identify user agents, group URL patterns, and assess each category separately.

The AI did it in a fraction of a second.

---

### Security Analysis

The AI identified and classified active threats against the server.

**Webhook upload probing** happened every hour. Automated scanners POSTing to hundreds of /webhook/* paths.

**Configuration file searches** happened daily. Bots looking for sensitive files like credentials.json, secrets.json, auth.json.

**WordPress vulnerability scanning** happened daily. Known cloud IP addresses crawling WP directories.

**Credential stuffing** happened periodically. Repeated login attempts against the authentication gateway.

In every case, the AI confirmed that the server responds correctly. No files are leaked. All probes receive 404 or 500 on files that shouldn't be accessible via HTTP. The SSO gateway rejects all unauthorized attempts.

It summarized the security posture as **positive**: all admin services behind SSO, HTTPS enforced with auto-redirect, security headers active, rate limiting implemented, no sensitive information exposed.

---

### Error Analysis: 539 Internal Server Errors

The AI didn't settle for "539 server errors." It investigated every single one and traced it to a specific cause.

**47 errors on the main site.** The AI broke them into three groups: 30 from a brief nginx migration (one minute, March 16), 3 from a container rebuild (4 minutes, March 16), and 14 from scanner noise. All resolved. Zero errors since the restart.

The most impressive part: the AI correlated a specific user's error messages with the container restart and verified that the same user successfully logged in again 4 minutes later. That kind of timeline analysis normally requires three Grafana tabs and a Loki query open simultaneously.

**298 errors on the wiki service.** The AI determined that all errors predated the current log retention window and that there were zero errors in the last 7 days. Historical. Likely from container restarts during maintenance. Healthy.

**51 errors on a WordPress site.** Scanner traffic triggering 500 on internal PHP files. Not actionable. The site functions correctly.

**12 errors on another WordPress site.** Same pattern. Healthy.

---

### Prioritized Recommendations

Finally, the AI delivered five concrete actions, sorted by business impact.

**P1 — Add redirects for legacy URLs.** The AI listed exactly which old paths should point to which new ones. Google is still indexing the old URLs. This directly affects search rankings.

**P2 — Suppress HTTPS warnings in API logs.** The server runs TLS termination via the reverse proxy. The API logs a warning about HTTPS not being enabled locally. Technically correct setup, but noisy logs. Cosmetic.

**P3 — Consider IP blocklist for known scanners.** A specific IP range generates thousands of junk requests daily. Can be blocked via reverse proxy middleware. Low priority since the server has massive headroom.

**P4 — Add llms.txt.** AI crawlers are requesting this file. It controls how AI models interact with your content.

**No action required:** Server resources, container health, SSL certificates, WordPress sites, wiki, API, backups.

---

## Why This Matters

This is not about AI replacing system administrators. The opposite. It's about what happens to analytical capacity.

**A manual review of this data takes 2 to 4 hours.** You open Grafana, check CPU graphs, switch to Loki, filter logs by site, count error codes, look up suspicious IP addresses, correlate timestamps with deploy events, write up a summary. It's careful, competent work.

But it's slow. And it doesn't scale.

**The AI delivered the same analysis, with the same depth, in under 2 seconds.**

What makes it particularly powerful:

**Correlation.** The AI connected a user's error messages to a specific container restart and verified that the issue resolved itself. That kind of timeline analysis requires manually cross-referencing multiple data sources and matching timestamps.

**Categorization.** 72,473 Not Found errors became five clear categories with percentages and action recommendations. No manual sampling. No guesswork. Complete picture.

**Context.** The AI understood that an HTTPS warning in the API logs is cosmetic, not a security issue. It knew the reverse proxy handles TLS upstream. That kind of contextual understanding requires experience.

**Prioritization.** Instead of a flat list of "problems," we got weighted recommendations. SEO impact first. Cosmetic logs after. "Do nothing" last. That's exactly how an experienced sysadmin would present it to their manager.

---

## What This Means in Practice

Think of it this way.

An observability stack like Grafana + Loki + Alloy gives you **data**. Dashboards show graphs. Alerts trigger at thresholds. It's reactive. You look when something blinks red.

AI gives you **analysis**. It processes all the data, finds patterns, categorizes problems, assesses severity, and delivers prioritized actions. It does this proactively. It does this in seconds. And it does this at a depth that would have required hours of manual work.

It's not a replacement for monitoring. It's the next layer on top.

**Collect.** Alloy gathers everything.

**Store.** Prometheus and Loki retain everything.

**Analyze.** AI processes everything.

**Act.** You get a prioritized action list.

---

## Technical Implementation

The implementation is simpler than it sounds.

Alloy already collects all metrics and logs. Prometheus and Loki expose APIs for retrieving data. You export relevant time series, log queries, and container metadata into a structured format. Then you feed it to an AI model with a clear prompt that defines what you want out.

Three steps: export, structure, analyze.

No training. No fine-tuning. No custom model. Standard tools throughout the entire chain.

The hard part isn't the technology. It's formulating the right question and structuring the data so the AI can do its job effectively.

---

## Conclusion

We run a production server with 22 containers handling 254,000 requests over 13 days. Full Grafana, Loki, and Alloy stack with 30-day retention.

We asked an AI to analyze everything.

It delivered a complete health report with capacity analysis, traffic distribution, categorized 404 errors, security assessment, root cause analysis of every 500 error, and five prioritized recommendations.

In under 2 seconds.

A manual review would have taken half a working day. Same depth. Same conclusions. But hundreds of times slower.

This isn't the future of infrastructure analysis. This is now.

---

*All server names, domains, and IP addresses in this article have been anonymized. The underlying data is from a real production environment.*
