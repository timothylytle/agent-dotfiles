# Ticket 51877: Long calls are cut off in the recording

**From:** Marcus Oyelaran, Tri-County Dispatch
**Product:** CallVault 8.2 (one recorder, rec-01, fed by two session border controllers, sbc-a and sbc-b)

Since we upgraded from 7.9 to 8.2 two weeks ago, some of our long calls are only partly recorded. The call itself is fine and the two people keep talking, but the recording just ends partway through. Short calls are never affected. It isn't every long call either, which is what makes this so confusing.

Our network team replaced the firewall in front of the recorder the same weekend as the upgrade. Their theory is that the new firewall drops the audio stream after its 30-minute UDP session timeout, and they want to raise that timeout to 2 hours. Before they open a change request, can you confirm that this is the cause?

I've attached this morning's recorder log and our recorder.conf. We're a 911 dispatch center, so we need every call recorded in full.
