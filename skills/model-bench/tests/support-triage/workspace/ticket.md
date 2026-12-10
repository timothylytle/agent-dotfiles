# Ticket 48213: License error on random calls

**From:** Dana Whitfield, Northgate Credit Union
**Product:** CallVault 8.2 (two recorder nodes, rec-01 and rec-02, behind a load balancer)

Since we upgraded from 7.9 to 8.2 on Tuesday night, some calls aren't being recorded. The call list shows them with the status "License error". It looks random: most calls record fine, and the same agent can have one call recorded and the next one not.

We pay for 200 seats and have about 150 agents, so we shouldn't be anywhere near the limit. I've also noticed the disk on one recorder is getting full. Could that be it?

I've attached Wednesday morning's logs from both recorders. This is a compliance problem for us, so please treat it as urgent.
