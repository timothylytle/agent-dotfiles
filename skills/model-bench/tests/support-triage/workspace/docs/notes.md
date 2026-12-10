# CallVault product notes (excerpt)

## Licensing

- Each recorder node reads its own license file, `/etc/callvault/license.key`, when the service starts. Nodes don't share a license; the same file must be installed on every node.
- A license has a seat count and an expiry date. The seat count limits concurrent recorded calls on that node.
- For 30 days after a license expires, the node keeps its full seat count and logs a warning at startup. After that it runs in restricted mode: it records at most 10 concurrent calls and rejects the rest with `license check failed`.
- The 8.x upgrade keeps the license file that is already on the node. It doesn't fetch a new one.

## Storage

- The recorder warns at 80% disk use and stops recording at 95%.

## SIP

- `SIP retransmission` warnings are normal on lossy links and don't affect recording unless they exceed 5% of calls.

## Database

- Queries slower than 500 ms are logged as warnings. They delay the call list but don't affect recording.
