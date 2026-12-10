# CallVault product notes (excerpt)

## How the recorder follows a call

- The SBC sends the recorder a copy of each call. The initial `INVITE` names the media address and port the audio will arrive on, and the recorder listens there.
- Recording stops when the recorder sees `BYE` (`reason=bye`), or when no audio packet arrives on the port it is listening on for `rtp.timeout_seconds` (`reason=rtp_timeout`).
- A firewall that drops an idle UDP session affects only streams with no packets flowing. Audio during a call is continuous, 50 packets a second, so an idle timeout doesn't apply to it.

## Session refresh

- Every `sip.session_expires` seconds the SBC refreshes a call that is still up. An SBC can refresh with `UPDATE`, which never changes the media, or with a re-`INVITE`, which may name a new media port.
- `sip.follow_reinvite` controls what the recorder does with a re-`INVITE` that names a new media port. When `true`, it moves to the new port. When `false`, it keeps listening on the port from the initial `INVITE`.

## Configuration reference (selected)

| Setting | Default in 7.x | Default in 8.x | Notes |
|---|---|---|---|
| `sip.session_expires` | 1800 | 1800 | Must match the SBC. Changing it on the recorder alone breaks refresh. |
| `sip.follow_reinvite` | true | false | Changed in 8.0 for sites that anchor media on the SBC. A setting that isn't in recorder.conf takes the default of the installed version. |
| `rtp.timeout_seconds` | 30 | 30 | Raising it delays `rtp_timeout`; it doesn't make audio arrive. |
| `storage.warn_percent` | 80 | 80 | Recording stops at 95%. |

## Known log messages

- `SIP retransmission`: normal on lossy links.
- `slow query`: delays the call list, doesn't affect recording.
- `storage ... at NN%`: a warning only, below 95%.
