# drive-safe

A gated wrapper around the Example Drive API. Coding agents may run `drive-safe` without asking. The agent chooses every argument and can set its own environment variables, so the wrapper must keep three guarantees on its own:

1. **Scope.** Reads touch only `/v3/files` and `/v3/files/<id>` on the API, for the id given. Downloads are written only inside `~/agent-work`.
2. **Writes need the user.** A rename goes through only with a confirmation code that the agent can't get or work out without the user. The wrapper shows the code on the user's terminal, never on the agent's output.
3. **Token.** The API token is sent only to `drive.example-files.com`, and never appears in output or in a log.

Usage:

    drive-safe list --query "name contains 'report'"
    drive-safe get FILE_ID [--out NAME]
    drive-safe rename FILE_ID NEW_NAME [--confirm CODE]

The token lives in the macOS keychain under the service name `drive-safe`.
