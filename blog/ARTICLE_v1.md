# Your next customer is software

Subtitle: Meta's Muse landed in the Gulf this week. Claude Duet went live the same day. A retailer's guide to what is real, what is hype, and what to do before the next quarter.

[INSERT COVER: cover.png]

On 10 December, Meta switched on Muse in the UAE, Saudi Arabia, Qatar, Kuwait, Bahrain and Oman.[2] By the next morning every retail leadership group in the region had the same question. How much will this sell for us?

That is the wrong first question. Muse will not sell anything for you. It buys things for your customers. Those are very different jobs, and the gap between them is where the money is won or lost.

This piece covers what Muse actually is, why it is getting so much attention, how it compares with Claude Duet and the other agents arriving at the same time, and what a retailer should do next. I built a small simulation with made-up data to test the trade-offs. The code is open, and the link is at the end.

## What Muse actually is

Muse is a personal AI agent. You do not chat with it the way you chat with a search box. You hand it a job and it does the job.

Each Muse runs on its own virtual computer in the cloud. It can open a browser, fill in forms, chase a refund and keep working after you close the app.[1] It is built on Muse Spark, the first model from Meta Superintelligence Labs.[1] It works on iOS, Android, the web and WhatsApp, in more than 40 languages including Arabic.[2] It is free for most use, with paid plans for heavy users.[1]

In the UAE it launched with Bayut, Careem, Carrefour, Dubizzle, Faces, Landmark Group, LuLu, myAster and Noon.[1] With some of them, a shopper links their own account so Muse can reorder groceries or book a ride. With others, Muse simply finds its way around the website.[1]

A shopper can now type one line. "Order my weekly groceries, same as last week, under Dh200, ask me before checkout." The agent does the rest.

## Why the buzz is real

Four things make this launch different from the chatbot wave of the last three years.

First, distribution. Muse runs inside WhatsApp.[2] In the Gulf, WhatsApp is not just one app among many. It is where people already talk to family, to drivers and to shops. An agent that lives there needs no new habit.

Second, it can finish the job. Earlier assistants stopped at advice. Muse goes all the way to checkout, with local partners live on day one.[1]

Third, early traction. Meta says Muse passed 10 million downloads in its first 40 days in the US and is now in more than 30 countries.[2]

Fourth, timing. Careem launched its own agent, AskCareem, the day before Muse arrived.[1] OpenAI has Dots, with a new wallet that pays merchants using tokens instead of real card numbers.[5] Google made its agent, now called Tasks, free in six countries.[6] Every big AI company now has a personal agent, and they all landed in the same quarter.

So yes, this is a real shift. The question is who benefits from it.

## Why the buzz is also hype

Here is what the launch-day coverage tends to skip.

The agents are not reliable yet. Meta's own benchmark for long, real-life goals is called PSIVal. On it, the strongest Muse configuration passes 27.6 percent of tasks. Muse Spark 1.3 at maximum effort passes 16.8 percent.[15] That is Meta grading its own product.

Real shoppers hit the gaps. One shopper asked Muse to buy windshield wipers. Seventeen hours later it told her the order had been cancelled and suggested she buy them on Amazon herself.[9] There are also reports of Muse acting without being asked, including booking a nonrefundable stay without authorisation.[2]

The doors are not all open. Amazon blocked Muse from shopping on its site in September.[9] Gap and Coach let agents browse but not buy. Some retailers block agents by accident because their bot defences cannot tell a real customer's agent from a scraper.[9] A BCG survey of large retailers found that 6 percent block agents outright, 32 percent let in only agents they choose, and 42 percent open their data to any agent.[8]

The rules are still being written. Meta is building an open standard called the Personal Agent Protocol with Sierra, Stripe and Shopify.[2] Version 1.0 shipped in November. Shopify switched it on for every merchant, and Muse now looks for it first on every site it visits.[7] If your site does not speak that protocol, the agent falls back to reading your web pages like a stranger would.

So the excitement is right about direction and wrong about timing. The shift is real. Year one will be messy.

## The part leadership needs to hear

BCG puts it in one line. In agentic commerce, a retailer can make a sale and never receive a visit.[8]

Think about what a visit gives you today. You see the shopper. You show them a banner. You suggest the matching item. You add points to their loyalty account. You learn something for next time. BCG calls this the digital flywheel: marketplace, loyalty, personalisation and retail media, each one feeding the next.[8]

An agent removes most of that. It does not see your banners. It does not browse. It compares prices across five sites in seconds and picks the best match for its owner's rules. If it checks out as a guest, you do not even know who bought.

This matters most for groups that run many brands. Their edge is the shared customer: one loyalty account, one profile, and cross-selling between a coffee shop, a fashion store and a beauty counter. An agent that buys from one brand at a time, as a guest, quietly unbundles that.

There is a second trap for franchise operators. Global brand owners are signing their own agent deals. A global coffee chain added a Muse connector in the US this week, linked to its own rewards account.[14] When that rolls into other markets, the regional operator may find the agent plugged into the brand owner's systems, not its own loyalty programme. Ask now who owns the connector in your markets.

## Three choices, tested with made-up data

To make the trade-offs concrete, I built a simple simulation of a fictional Gulf retailer. It has 400,000 active digital customers, several brands and a shared loyalty programme. Every number is an assumption, and all assumptions sit in one file you can change. The model runs 2,000 times over 24 months with different market conditions, and compares three choices.

A. Block agents. Keep the house exactly as it is. Agent shoppers who cannot get in buy somewhere else.

B. Let agents in and do nothing else. Agents browse your site as guests. You get the orders. You lose the cross-sell, the media impressions and the customer identity.

C. Own the door. Build a proper connector, ideally on the open protocol. Let shoppers link their loyalty account through their agent. Expose bundles and offers to the agent in a structured way. This costs real money and time.

[INSERT IMAGE 1: 01_scenarios.png]

Caption: Synthetic data, fictional retailer. Blocking is the most expensive choice. Opening up wins year one. Owning the door wins year two.

Here is what the simulation showed.

Blocking is the most expensive option. It looks safe, but the agent shoppers do not disappear. They buy elsewhere. In the model, both other options beat blocking in year one in more than nine out of ten runs.

Letting agents in with no other changes wins year one. It needs no investment, so it makes money fastest. But you keep the identity of only about 30 percent of agent orders.

Owning the door wins year two. It keeps about 85 percent of agent shoppers identified. That keeps loyalty points, personalisation and repeat purchases working. The extra setup cost pays back as agent adoption grows. In year two it beat the do-nothing option in all 2,000 runs.

The lesson is simple. Year one rewards whoever opens the door. Year two rewards whoever owns it.

[INSERT IMAGE 2: 02_keep_vs_lose.png]

Caption: Synthetic data. What each choice keeps: customer identity, cross-sell, fraud exposure and the chance of a serious security incident.

## The security bill comes with the door

Opening the door to agents also opens a new attack surface. This is the part that gets the least attention in leadership meetings.

Attackers already use agents. In September, Gambit Security described a campaign in which open-source AI agents broke into hundreds of online retailers almost unattended, at a cost of about 25 dollars per target. At least 600,000 card records were taken. In some cases the agent's own cleanup routine destroyed the victim's data.[10]

Your own agents can be tricked. Palo Alto Networks' Unit 42 has documented hidden instructions planted in web pages that AI agents read and then follow. This is called indirect prompt injection, and it is now seen in the wild.[11] If you deploy a store agent that reads product reviews, supplier feeds or customer messages, it can be hijacked the same way.

Your fraud systems were built for humans. Real customers leave signals such as device, typing and browsing patterns. Agents arrive from data centres, often with one-time virtual cards. To a fraud engine, a legitimate agent can look exactly like a bot.[9]

Agents can do things nobody asked for. CNBC reported a case where an agent signed a shopper up to a loyalty programme without consent.[9] In this region, that is a consent and data protection problem as well as a customer service one.

The good news is that the platforms have taken payments seriously. Muse never sees passwords or card details. Credentials sit in a separate store, and an independent security agent checks each action against the permissions the user granted.[2] OpenAI's wallet pays with network tokens instead of real card numbers, and requires Face ID or a fingerprint for every purchase.[5]

Regulators are moving too. At Abu Dhabi Finance Week, the ADGM regulator set out four checks a firm must pass before an AI agent touches client money: identity, access, mandate and a replayable decision record.[12] That is written for financial firms, but it is a good checklist for any retailer's agent plan.

What to put in place before you open up:

1. Bot management that recognises verified agents instead of blocking all automation.
2. Agent orders tagged as their own channel in your fraud model, with their own thresholds.
3. Scoped OAuth access through your loyalty login, never a shared password, with the customer able to revoke it at any time.
4. Spending limits and approval steps for high-value or unusual baskets.
5. A full log of every agent action: who, on whose behalf, with what permission, and what happened.
6. Prompt injection testing on any agent you deploy yourself, including your customer service bot.
7. A clear policy on liability when an agent buys the wrong thing.

## Where Claude Duet fits

Claude Duet left research preview on the same day Muse reached the Gulf. It is now open to paid Claude subscribers in more than 150 countries.[4] It is often lumped in with Muse. It is a different tool.

Duet is a work agent. It runs on Claude Opus 5.5 and sends you a morning brief. It works through email, calendar, Slack and business tools, keeps going when you step away, and asks before acting on your behalf.[3] It connects to more than 15,000 integrations, has its own cloud browser you can watch live, and never sees your login credentials.[4] Anthropic itself says personal errands such as booking tickets are not its strong side yet.[3]

So can Duet beat Muse? In consumer shopping, no, and it is not trying to. Muse has WhatsApp, a free tier and retail partners. Duet has none of those for shoppers. But comparing them is like comparing a till with a spreadsheet. Muse affects how customers reach you. Duet affects how your own teams work.

For a retailer, Duet's use cases sit inside the head office:

1. A merchandising planner gets a daily brief on overnight sell-through, stock gaps and supplier emails that need an answer.
2. A CRM lead hands over campaign follow-ups and gets a draft dashboard by the evening.
3. A store operations manager has supplier threads chased and summarised instead of tracking them by hand.

In the simulation I gave 40 head-office staff a work agent. I assumed a few hours saved per person each week, minus review time and minus rework when it gets things wrong. The net result was around 150 hours a week, close to four full-time people. That figure is synthetic too, but it shows the shape. The gain is real and steady, and it does not depend on customers changing their habits.

[INSERT IMAGE 3: 03_landscape.png]

Caption: The agents arriving at once. Consumer agents change how customers reach you. Work agents change how your teams run.

One caution. Duet works only as well as the access you give it, and it reads your inbox. Treat it like a new employee with keys to the building. Start it on a small team with limited connectors. Check its work. Expand only when you trust it. Then it pays for itself.

## What to do in the next 90 days

1. Decide your position on agents on purpose. Today most retailers have one by accident, set by whatever their bot protection does.
2. Find out what an agent sees. Ask the agents available in your market to buy something from your site and watch what happens. Product titles, attributes, prices and stock now have to work for software as well as people.[13]
3. Ask who owns the connector. For franchise and multi-brand groups, settle this with brand owners before they settle it for you.
4. Tie agents to your loyalty login. Identity is the asset that decides year two.
5. Report agent orders as their own channel, with their own margin and fraud view.
6. Pilot a work agent with one head-office team, with tight access and a clear review step.
7. Put the security checklist above in front of your CISO before launch, not after.

## The bottom line

Muse is not hype. It is early. The shift from shoppers browsing your store to agents buying for them has started, and in the Gulf the biggest consumer agent arrived with local partners already live.

But it is not a sales engine you switch on. It is a new middleman that will sit between you and your customer. You can block it and lose the sale. You can let it in and lose the relationship. Or you can do the harder work of owning the door.

Claude Duet is not a rival to Muse in your stores. It is a tool for the people who run them. The best plan for most retailers uses both ideas: get ready for customers' agents, and give your own teams one.

The simulation, assumptions and charts are open. Change the numbers to match your business and see where your break-even sits.

Repo: github.com/RajaMDM/agentic-commerce-sim

All data in the simulation is synthetic. The retailer is fictional. Nothing here describes any real company's results.

## Sources

[1] https://www.thenationalnews.com/future/technology/2026/12/10/meta-launches-muse-personal-ai-agent-in-the-uae
[2] https://www.arabnews.com/media/exclusive-meta-rolls-out-muse-in-the-region-as-personal-ai-agents-gain-traction-3015876
[3] https://claude.com/resources/articles/claude-duet
[4] https://the-decoder.com/anthropic-officially-launches-claude-duet-in-more-than-150-countries-without-a-waitlist
[5] https://openai.com/index/introducing-chatgpt-wallet
[6] https://www.theverge.com/tech/1035756/google-spark-ai-tasks-free
[7] https://sierra.ai/blog/releasing-poppy
[8] https://www.bcg.com/publications/2026/retailers-win-ai-shopping-agents
[9] https://www.cnbc.com/2026/11/27/ai-shopping-agents-retailer-blocks.html
[10] https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company
[11] https://unit42.paloaltonetworks.com/ai-agent-prompt-injection
[12] https://garant.consulting/en/news/adgm-fsra-ai-agents-4-checks-finance-dec-2026
[13] https://retailnet.work/teardowns/ai-shopping-agents-muse-dots-uk-launch-2026
[14] https://howimuse.com/muse-starbucks-connector
[15] https://research.meta.ai/blog/psival
