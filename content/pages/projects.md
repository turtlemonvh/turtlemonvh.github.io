Title: Projects
Date: 2016-01-02 09:30
Author: Timothy Van Heest
Slug: projects
Status: published

A list of personal software projects I have worked on recently.

# Recent

My recent work (since H2 2026) leans heavily on agentic development patterns. As of late 2026 I am deep in the Claude ecosystem. It's not perfect, but the Anthropic models have always been fairly close to the frontier, and their automation boundary is conservative, so I feel more comfortable letting Claude-powered agents have broader and broader access to my systems.

## Open source

### [Math Fasters](https://github.com/turtlemonvh/math-fasters)

<iframe style="max-width: 100%;" width="560" height="315" src="https://www.youtube.com/embed/n7b1FVt1cjo?si=UBApUS0imMPZ8ltn" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

Did you play Math Blaster as a kid? Maybe [In Search of Spot](https://en.wikipedia.org/wiki/Math_Blaster_Episode_I:_In_Search_of_Spot) or [Secret of the Lost City](https://en.wikipedia.org/wiki/Math_Blaster_Episode_II:_Secret_of_the_Lost_City)? These were awesome games, and I originally set up [DosBox](https://www.dosbox.com) and downloaded games from sites like [MyAbandonware.com](https://www.myabandonware.com/) for my children.

But I was having a hard time finding a non-virus-y image of Math Blaster, and I also wanted to be able to tweak the gameplay, so I had Fable 5.2 create a game inspired by its gameplay. It came out great! As with most of the games I make, this is a PWA which uses local storage for managing settings and tracking progress. It's highly configurable to types of math, speed, etc., and has interfaces designed for parents to review progress so you can see what type of practice would benefit your child.

Access it here: <https://turtlemonvh.github.io/math-fasters/>

### [Timescaler](https://github.com/turtlemonvh/timescaler)

When I was in elementary school I remember playing [Treasure Mathstorm!](https://en.wikipedia.org/wiki/Treasure_MathStorm!), and the time telling challenges were incredibly helpful to me when working on telling time. As with Math Blaster, I found some old images of the game and set those up for my children in DosBox. But after seeing them play I had a lot I wanted to tweak in the gameplay, so I created my own game.

This was the first fairly complex game I developed. I started out using Claude in OpusPlan mode (so Sonnet does most of the execution) in late summer 2026, so pre-Opus 5.5, and pre-Fable 5.2. Nailing the curriculum was tough (it was easy to make the game way too easy or impossibly hard), and making it "fun" was also hard. I had this vision of a mountain climber scaling a cliff as you answer questions, and slipping when you miss, and falling when you miss too many, and I really struggled to get that to work well.

The release of Fable 5.2 was a massive step change. As [Simon Willison mentioned on Lenny's Podcast](https://www.lennysnewsletter.com/p/coding-is-solvednow-what-do-we-do), all of a sudden you could ask a model to "make it fun" and it actually worked. I still used my own brain (and my children as test players!) quite a bit to work through gameplay, but the complex pieces of gameplay were massively improved.

As with "Math Fasters", "Timescaler" comes with rich tools for curriculum and progress review for teachers and parents.

Access it here: <https://turtlemonvh.github.io/timescaler/>

### [Nature Trainer](https://github.com/turtlemonvh/nature-trainer/)

I was talking with my kids about goals at the end of 2026 and started talking about some goals I had when I was a kid. I was a big herpetology nerd, which basically means I really loved reptiles (turtles, lizards, snakes, etc.) and amphibians (frogs, salamanders, etc.). This is why my handle on most platforms is turtlemonvh. Not super professional, but a bit of a shameless homage to my exuberant youth! I had a couple of field guides and I looked through them so often that I knew the names, ranges, and activity patterns of almost every herp that lived in the southeastern US. It didn't start out as a goal, but as I realized how much I knew, I leaned into it more. I mentioned they could do the same thing, but with flowers, birds, animals, etc. They liked the idea of flowers, and I thought it would be fun to make something that helps them learn this.

This one was interesting since I wanted to take some of the more advanced gamification ideas I baked into CAFS trainer (see below) and Math Fasters (see above) into a game with a different UX, one accessible even to my youngest daughter, who is still learning how to read. So I leaned into both pre-recorded and browser-based audio generation so the game can speak to you (learning some interesting things about pronunciation), lots of open source imagery (thanks to the folks from iNaturalist, who do get attribution in the game), fun gamification concepts (you grow a flower garden as you learn flowers), and goal tracking (we have the fairly ambitious goal of "50 flowers before April"). The kids have loved it. The wide variety of flowers like mums and petunias make the game fun for thinking about patterns, and it moves fast enough to keep them engaged and challenged.

In terms of approach, I broke from my more recent pattern and used Opus 5.6 (vs Fable 5.2) here since I thought the recent improvements to vision and taste (since Opus 5.5) would help, and there were more free credits available. I told it to steal patterns from my existing apps, and told it to ship right away when it was confident instead of asking me for input, so I could just comment on the behavior of the app vs mockups. This worked great, and Opus 5.6 even found a bug in the implementation of device local storage: everything was going into the same spot, namespaced to the `turtlemonvh.github.io` domain, and some of the apps could clear each other's data.

The game is called "nature-trainer" and not "flower-finder" since I'm thinking about adding birds, poisonous plants (e.g., poison oak and poison ivy), and other items if the kids still enjoy it after a few weeks. It comes with some basic tools for progress review for parents, but is a little less sophisticated than Timescaler and Math Fasters. It could absolutely be improved and extended with more media (more photos; we have 8 per species now), handling other regions (it's biased to species we see often in the Atlanta area), and difficulty tuning, but it's fun, simple, and easy to maintain as it is.

Access it here: <https://turtlemonvh.github.io/nature-trainer/>

## Closed source

These are primarily bespoke one-off pieces of software for my own purposes, and they are often tightly coupled to how I like to run things. Most run as Tailscale services off my primary personal laptop (services run in Linux under WSL2, with Tailscale services running in Windows), use the Claude Agent SDK (and sometimes OpenRouter via API key) for complex workflows, and I access them as installed PWAs on my phone. I list them here since I'll be writing about them more in the blog.

### [tvh Claude Plugins](https://github.com/turtlemonvh/tvh-claude-plugins)

A personalized set of plugins which serves a similar role to the dotfiles repos (which contained things like tmux and vim settings used when working in the terminal) which were so popular for many years. I started this in July and the plugins were legitimately useful then, but are less useful now. Some highlights:

1. Token spend monitor. I have a Claude Code plugin which looks in recent messages for my burn rate and knows how to stay "below the waterline" (token spend % below duration % in this 5 hour session), stay under a limit, handle running out of tokens and resuming, etc. This is the single most useful plugin I have since it allows me to specify a clear budget for each unit of work and allow that work to cross many sessions safely. I have created variants of this everywhere I have worked.
2. Concision and design reviewers. Sonnet (and sometimes Opus) were often far too verbose in their PRs and designs. These are agents which provide feedback on content before it gets to me. I also have skills which provide up-front guidance on how I like content structured, but this provides a helpful backstop to guard my time.
3. Night crew. This is a special skill which comes with a system for tagging issues in GitHub, a system for using those tags to decide on appropriate levels of autonomy, coordination across multiple agents, and post-action reporting. The skill is parameterized by local (not checked in) config files in each repo, and the skill bootstraps itself on first use by asking the user for preferences. This is the main harness I have used to get agents to do more, with less of my involvement, even when the problem domain is tricky and I have a lot of opinions.
4. Google Docs publish and comments. I previously really enjoyed using Atlassian Confluence to iterate with Claude. I would have it author a page, I would leave comments, it could edit the content, leave comments in response, etc. It was great! I tried to replicate this in Google Docs (so I could access the content anywhere), to some success. The ecosystem is not great here. I had to create an app in Google Cloud and publish that app in test mode just to be able to read and write comments. Even though reading/writing to cloud-based docs was awesome, I abandoned this in favor of writing an MS Word doc to a OneDrive folder.
5. MS Word publish and comments. This worked very well. Claude was able to get code working for creating docs, reading and writing comments, and more without too much effort. There were still some issues with formatting and rich content, and some issues with sync triggering for files written from WSL2 into the Windows OS (where OneDrive was running), but this worked pretty well. However, Claude's investment in artifacts has made these completely obsolete. I am 100% on artifacts these days.
6. Industry research. I created some skills for this, but I don't think they're very useful anymore. Opus 5.5+ seems to do reasonable things without my guidance. Also, most of the research I'm doing now is coming out of the main Claude app (mobile or desktop, but not Claude Code) or Claude Duet. Both systems have sophisticated memory systems that pick up on fairly subtle feedback, and that makes these skills less necessary.

### [Obsidian Maintenance](https://github.com/turtlemonvh/obsidian-maintenance)

I was a faithful Evernote user for a long time until their silly pricing, terrible performance (especially on Android), and lack of AI connections (they stopped issuing API keys and had no date when they would have this again!) pushed me over the edge this year. I open sourced some of the tools I created along the way in [evernote-to-notion](https://github.com/turtlemonvh/evernote-to-notion) and [evernote-to-obsidian](https://github.com/turtlemonvh/evernote-to-obsidian). I first tried a move to Notion, but it was even slower than Evernote for my use case (>2700 files, very text heavy, frequent edits in TODO-like files) and had a lot of tools I didn't need (lots of embedded AI), so I went with Obsidian instead.

As my primary knowledge store used by Claude, there are quite a few interesting workflows I have grafted on.

1. Optimize images and attachments: I can drop whatever I want into Obsidian and a background process will compress images and move large content to Dropbox and replace it with links. This keeps content snappy and under the sync size limit.
2. Reclaim space: A special process I can run ad hoc that takes a more aggressive approach to #1 ("image and attachment optimization"), including content archiving. It recommends changes that are beyond the conservative safety boundaries of #1, and can then execute those once approved.
3. Archive / restore: Actually accessing Obsidian content over MCP everywhere is surprisingly annoying. Instead I have Claude access the content via search using a content mirror in Dropbox. The mirroring is not perfect (it happens on my laptop), but when the laptop is on (I treat it like a server when plugged in, so this is nearly all the time) content updates in seconds.
4. Reorganize: Recommends moving around content that may have been placed in the wrong folder, or identifies content that could be more easily discovered in a different sub-folder.
5. Add Kindle notes: Grabs notes I leave on Kindle books and adds those to per-book notes.
6. Add handwriting: If I go to a conference I take copious amounts of handwritten notes. Alas, my handwriting is quite poor. This uses details about the event, terminology cross checking and more to go from handwritten notes to clean OCR'd content. Think about how archeologists might approach deciphering texts in unknown ancient languages. It captures who says what (when I capture that with something like initial shorthand), my notes on follow ups, diagrams, margin notes, and more. I was honestly astounded at how well this worked the first time I used this, and it has gotten even better as models and my harness around this process improve.
7. Add podcasts: By far the most complex piece. This takes every podcast I listen to (captured via a backup of the [Podcast Addict](https://podcastaddict.com/) database on my phone) and tries to find a transcript via an agent led search. If no transcript can be located, or if the source is not trusted as high quality, it will then perform ASR and diarization. This was surprisingly tricky with many edge cases on agentic search, transcript quality (and prompting for ASR), coordination of long running ASR and diarization tasks, speaker embedding stitching (for constant memory diarization), and much more. However, all this work has paid off. Given how much information is "soft leaked" on podcasts, there is information here I have a hard time finding anywhere else.

### [Home Video Search](https://github.com/turtlemonvh/home-video-search)

My wife's family had home videos stretching over more than 28 years. Just extracting all that content from a set of partly corrupted and unfinished DVDs was its own project. Once I got all the video files loaded into Dropbox, this project started when a family friend asked us to share some specific clips. My idea: can I make an app that allows me to create a "supercut" of a person, by simply naming that person, a time range, and maybe a few other bits of guidance? Many tens of hours later I have something that is getting close!

Some things that were interesting here:

1. Faces over time. The videos track the same people from infancy through adulthood, in many orientations, lighting conditions, camera qualities, etc. If I want to tie these together, I need some way for the system to present interesting candidates for "sameness" to the user. We want the system to do as much of the work as possible, and only pull in the user for key decisions. So this quickly revealed itself as a complex graph-oriented labeling problem. I put significant effort into thinking about how to set up this human / machine interface into a series of UX concepts which I have since replayed for several other projects.
2. Scene annotation. Each frame benefits from a description so we can search for things like "pool" and find relevant images. This was quite easy to get 80-90% of the way correct, and very challenging at the edges (e.g., very poor quality images, triggered content filters for kids in bathing suits).
3. ASR. We extract the speech in the video as best we can. I leaned on the podcast work from the Obsidian Maintenance project here. This is messy and complex. Much of this footage is from family gatherings with many concurrent speakers of unknown identity.
4. Junk and face orientation. The face detection was sometimes very aggressive in picking up things like the sides and backs of people's heads. Getting this noise out of the system was surprisingly complex.
5. Index optimization. I feel like this often happens on sufficiently complex projects, but some tweaks I made to the index and calculation methods changed queries from taking >20s to <2ms.
6. Date identification. Some scenes have the date stamped, some don't have this, and for some it is clearly wrong. Sometimes the date is mentioned or implied in the scene. A simple solution is easy, but getting to human levels of accuracy is very tricky.
7. AI vs ML. I wanted to use non-agentic machine learning approaches (e.g., OCR for text, ASR for speech, face vector embeddings) and even simple business rules as much as possible, and use cheap models (e.g., Haiku seemed to work fine for basic scene description) where I could get away with it. Figuring out what flavor of intelligence made sense for the many different types of decisions and recommendations created in the tool was a fun challenge, and the bar is continually moving as technology changes or I revisit an implementation and make it better and faster.

### [Home Energy Monitor](https://github.com/turtlemonvh/home-energy-monitor)

I have a [Refoss EM16P energy monitor](https://refoss.net/products/smart-energy-monitor-em16p) running at home. This is hooked up to my primary panel and records usage information. I connect to that through a wireless network extender attached to my primary LAN and pull data from this unit's API periodically (cron in WSL2). I also periodically access the site of my electrical utility (Georgia Power) and pull per-minute usage, cost, and temperature data. I combine this together (into a mix of DuckDB via Parquet and SQLite) so I have visibility on cost, but also so I can tie the cost to specific devices, circuits, etc.

This app has most of the features you would expect:

- usage over time with different time horizons, and plots with zoom and scroll
- recent change in usage (e.g., sparklines and indicators)
- multiple units (e.g., kWh, cost)
- top unmapped circuits and fraction of verified / mapped usage (there are more circuits on the panel than monitoring leads)
- data ingestion health status and warnings
- display of unified data from sensor and the utility company (for alignment / quality checks)

The app also has a few features that are a bit more novel:

- Circuit identifier: I can identify a circuit by switching a load (e.g., a hair dryer) on and off in a fixed pattern and have an agent (developed via the Claude Agent SDK) search for that pattern in the load from monitored circuits. This ties load points in my network (outlets, appliances, etc.) to specific circuits, which lets me attribute future loads. These experiments are tracked in a knowledge base built into the app.
- Event identification: Periodically scan for usage anomalies and attempt to tie them to a load source using agent-driven reasoning over usage data.
- Multi-view of panel: Shows multiple views of the electric panel (diagram, photo with cover on, photo with cover off) with overlays showing which circuits are currently monitored, where to move leads next for more testing, fraction of usage last 7 days, and the phase of each circuit. The overlays make it much easier to understand what's going on when I move around leads.
- Recommended next move: There are more circuits than leads, so I am currently rotating the leads around periodically to pinpoint all load. I plan to leave the leads on the largest sources of load most of the time once I get the circuit mapped, but for now this is helpful for figuring out the next change to maximize information gain.
- Agent chat: Embedded chat in the app where I can ask questions about my usage. This would be similar to asking a question in the base folder in Claude Code, but I can do it from within the app without having to remember to set up a remote session.
- How-to library: A set of help articles (with rich visualizations) for how to perform various actions, like: how to move a sensor to a different breaker, how to estimate appliance cost, how electrical phases work and why this matters for sensor placement, and more. The rich embedded help is also used by the agent when providing advice via chat.

### [CAFS Trainer](https://github.com/turtlemonvh/cafs-trainer)

Inspired by the great results I was getting making educational games for my children, I turned the same approach on myself and developed tools to help me study for the [ACAMS CAFS certification](https://www.acams.org/en/certifications/cafs-certification), a financial crime related certification. ACAMS is a great organization, but the study material left a lot to be desired.

I was able to come up with a nice system to create study questions which used a combination of the different study materials (references, flash cards, practice tests) and multi-agent reviews to create questions which are realistic and challenging but also have a high confidence of being correct. The app itself is a local PWA with all test material statically packaged into the app (still only a few MBs). It uses localStorage for settings and progress tracking and works fine without internet access.

If everything goes well with the testing (sometime Q1 2027) I'll write more about what I learned here, but here are my early notes.

1. It was easy. Creating this was far easier than I expected, and the end result was excellent. Claude (I used Fable 5.2 here) absolutely nailed the design elements with little guidance from me. This is not surprising when you consider the number of educational apps out there which it can draw from as examples. I will be leaning on this approach (e.g., for internal training) much more often!
2. Embedding reference material is a good idea. I had Claude include a glossary of terms (>350 of those!), lessons (brief summaries of sections), and guides (richly illustrated walkthroughs of complex topics). Making the material accessible via phone was great and I have found basically no issues with how Claude distilled the content. The content itself compresses very well. This is a very content heavy app and is less than 280 kB installed.
3. Gamification works. The primary interaction is a 10-question timed sprint which is biased toward the areas which you have already studied, but where you haven't recently proved strong capability. You can also do a blitz of terminology, a mock exam, or use the official flash cards. It presents the XP you have earned, your level (based on XP), your "active study days" streak, days to the exam, whether you are on track, and more.
4. Tailscale Services work fine for private apps. For most of the PWAs I created I used GitHub Pages for static hosting. Here I don't have content rights to the certification training material, so a public app was not in play. After starting the app as a Tailscale Service, then opening it on my phone and installing it, I could still use the app with Tailscale shut off.
5. Plan for iteration. I made it easy to review my progress, leave notes on odd looking questions, and export progress and comments alongside even more user interaction details. Capturing all that while playing makes it easy for me to leave feedback during use, then later download that context and share that with Claude so we can improve the app.

# Pre-agentic Era

These projects are interesting mostly as proof that I could write reasonable software before agents wrote it for me.

## Large projects

These took a significant amount of time investment and were actively used for many years.

### [Blanket](https://github.com/turtlemonvh/blanket) (started 2015)

A tool for wrapping long running processes in a REST API (blanket = RESTy wrapper, get it?). At one point I was using this every day at work to manage long running deployments, integration tests, load tests, and more.

<img src="/images/blanket-ui-screenshot.png" alt="Blanket UI" style="height: 300px; display: block; margin: 0 auto; border: 1px solid; padding: 3px;"/>

This one is still active. In 2026 I re-vamped and re-configured this as a system for human / agent collaboration on long running compute-intensive tasks.

### [BibleScholar](https://github.com/turtlemonvh/biblescholar) (started 2016)

A tool for providing search of the Bible via an [Alexa](https://developer.amazon.com/alexa)-compatible API. I created this after attending re:Invent in 2016, where all attendees were gifted a free Echo Dot. There was a program for people who shipped an app in the first few months to get a sweatshirt, which was enough motivation to get this across the line. I shipped it as an app bundling its own index into a custom container on Elastic Beanstalk. It was a good learning experience!

I have some articles about building that under the [`biblescholar` tag](/tag/biblescholar.html).

### [traffic-monitor](https://github.com/turtlemonvh/traffic-monitor) (started 2014)

A Python application for scraping traffic information off Google Maps on a schedule. You enter a route for going and coming, and the tool starts to collect Google's estimates on how long it will take to travel that route.  I used it when looking for houses to find a place in Atlanta where traffic wouldn't be terrible.  I also put together [a companion visualization tool](http://turtlemonvh.github.io/traffic-monitor/).

<img src="/images/traffic-timer-plots.png" alt="Traffic Timer Plots" style="height: 300px; display: block; margin: 0 auto; border: 1px solid; padding: 3px;"/>

## Smaller Utilities

These are smaller components that are generally used to meet a very specific need for a specific project.

### [tnnlr](https://github.com/turtlemonvh/tnnlr) (started 2017)

A tool for managing ssh tunnels for projects. Originally developed to make it easy to port-forward admin interfaces for various monitoring tools. While proper VPNs or tools like Tailscale may be better solutions today, a tool like this may still have a role for some teams.

### [gin-wraphh](https://github.com/turtlemonvh/gin-wraphh) (started 2016)

A small utility for wrapping some types of middleware for use in the Go Gin web framework. This is the kind of thing that was a bit tricky 10+ years ago and is embarrassingly easy with LLMs in 2026.

### [prometheus_python_roller](https://github.com/turtlemonvh/prometheus_python_roller) (started 2016)

A Python tool for rolling [Prometheus](https://prometheus.io/) metrics into time-windowed moving averages.  Makes it easy to use the [Prometheus Python library](https://github.com/prometheus/client_python) to collect metrics for monitoring an application but still provide those metrics to a Nagios-based system like [checkmk](https://checkmk.com/) that doesn't deal with infinitely growing metrics so well.

### [altscanner](https://github.com/turtlemonvh/altscanner) (started 2016)

A not very efficient but very easy to use alternative to Go's [bufio.Scanner](https://golang.org/pkg/bufio/#Scanner) that works for lines of any length.

### [dns-zero-ttl](https://github.com/turtlemonvh/dns-zero-ttl) (started 2016)

A series of experiments testing how various languages and systems behave when you run DNS with a time to live of 0, which is common when using something like [Hashicorp's Consul](https://www.hashicorp.com/en/products/consul) for service discovery.

## GitHub gists

I have also shared many patterns as [gists on GitHub](https://gist.github.com/turtlemonvh) that serve this same purpose. Some of those were fairly influential. Star counts are correct as of December 2026.

| Stars | Forks | Gist | Created |
|---:|---:|---|---|
| 109 | 25 | [Golang Project Makefile Template](https://gist.github.com/38bd3d73e61769767c35931d8c70ccb4) | 2016-12 |
| 26 | 7 | [Angular Messaging](https://gist.github.com/10686980) | 2014-04 |
| 19 | 0 | [Golang Equal JSON Strings](https://gist.github.com/e4f7404e28387fadb8ad275a99596f67) | 2016-03 |
| 14 | 6 | [Multi-host wildcard caddy example](https://gist.github.com/1e6dc4621202b2c1a8c4) | 2016-03 |
| 8 | 0 | [Compare the hourly price for RDS vs EC2 instances](https://gist.github.com/852101dc206f9ee9d954cb425f56ad5e) | 2018-02 |
| 5 | 2 | [Example vagrant file](https://gist.github.com/2f40fa7ca0acaaabaf6a6ecb0ee556c7) | 2016-08 |
| 5 | 1 | [Load kibana objects from json file via command line](https://gist.github.com/36511794f7dff3bc9fd4156e0a29c5a1) | 2017-02 |
| 5 | 0 | [Multi-level arg parse](https://gist.github.com/051e1034aa11cf2b3ae7fe30bf370dfe) | 2016-05 |
| 4 | 3 | [Dynamically add celery tasks](https://gist.github.com/371fc926320d4cd24f18) | 2014-08 |
| 4 | 1 | [Middleware for running django on multiple ports](https://gist.github.com/48d92d4153754aea4504) | 2014-07 |

A few notes on those:

- "Golang Project Makefile Template": I still use a variant of this in the Blanket project [here](https://github.com/turtlemonvh/blanket/blob/master/Makefile).
- "Angular Messaging": my team at GTRI was quite early in using pub-sub as a coordination mechanism across components in complex real-time UIs, especially when mixed with D3 and managed via websockets / COMET polling.
- "Golang Equal JSON Strings": My team at Ionic was early enough to the Go community that this was actually an interesting problem.
- "Multi-level arg parse": I probably shared this with more than 50 different individual people over the years.
- "Example vagrant file": Before WSL2 I ran all my development out of VMs provisioned via Vagrant, even when I used a Mac.
