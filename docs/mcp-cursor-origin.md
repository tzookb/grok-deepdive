# `cursor-origin` (mcp)

**34 tools**

| Tool | Summary |
|---|---|
| [`checks_read`](#checks_read) | Read checks for one target in an Origin-hosted repository: a pull request, commit, suite, or run. |
| [`commit_read`](#commit_read) | Read one commit in an Origin-hosted repository. |
| [`compare_commits`](#compare_commits) | Compare two refs of an Origin-hosted repository relative to their merge base. |
| [`create_label`](#create_label) | Create a repository label so update_pull_request_labels can apply it. |
| [`create_pull_request`](#create_pull_request) | Create a pull request from an already-pushed branch. |
| [`create_pull_request_comment`](#create_pull_request_comment) | Create a general discussion comment on a pull request. |
| [`create_pull_request_inline_comment`](#create_pull_request_inline_comment) | Create a file-level, single-line, or line-range inline comment, optionally against a specific pull request version. |
| [`create_pull_request_review`](#create_pull_request_review) | Submit a comment, approval, or request-changes review on a pull request. |
| [`create_repository`](#create_repository) | Create an empty Origin-hosted repository. |
| [`dismiss_pull_request_review`](#dismiss_pull_request_review) | Dismiss a submitted approve or request-changes review. |
| [`get_file_contents`](#get_file_contents) | Read one path at a ref in an Origin-hosted repository. |
| [`get_git_tree`](#get_git_tree) | List a git tree in an Origin-hosted repository at a tree SHA, commit SHA, branch, tag, or HEAD. |
| [`get_pull_request_attachment`](#get_pull_request_attachment) | Fetch one image, recording, or file attached to an Origin-hosted pull request. |
| [`get_pull_request_requirements`](#get_pull_request_requirements) | Read what an open Origin-hosted pull request needs before it can merge, as Origin evaluates it at headSha. |
| [`get_repository`](#get_repository) | Get one Origin repository by owner and name, including default branch, mirror state, visibility, and merge settings. |
| [`grep_contents`](#grep_contents) | Search file contents across one Origin-hosted repository at a ref, which defaults to the default branch. |
| [`list_branches`](#list_branches) | List branch names and tip commit SHAs for an Origin-hosted repository. |
| [`list_commits`](#list_commits) | List commits from a branch or starting ref in an Origin-hosted repository, optionally filtered by lists of exact git author or committer emails, by inclusive s… |
| [`list_group_members`](#list_group_members) | List the direct user members of one Origin review or ownership group visible to the caller for a repository. |
| [`list_namespaces`](#list_namespaces) | List the Origin namespaces (owner slugs) the caller can list repositories in, ordered by slug. |
| [`list_pull_requests`](#list_pull_requests) | List pull requests in an Origin-hosted repository, filtered by state, head, author, authorPerformedVia, base, stackId, mergeCommitShas, or inclusive mergedSinc… |
| [`list_repositories`](#list_repositories) | List Origin repositories belonging to an owner slug. |
| [`pull_request_read`](#pull_request_read) | Read one Origin-hosted pull request through a single view: summary, files, commits, reviews, comments, or threads. |
| [`remove_pull_request_reviewers`](#remove_pull_request_reviewers) | Remove requested reviewers from a pull request. |
| [`reply_pull_request_review_thread`](#reply_pull_request_review_thread) | Reply to an existing review thread by pull request number and thread ID. |
| [`request_pull_request_reviewers`](#request_pull_request_reviewers) | Request reviewers on a pull request. |
| [`sync_mirror`](#sync_mirror) | Sync a mirrored repository from upstream, waiting for a ref or optional SHA. |
| [`update_pull_request`](#update_pull_request) | Update a pull request's title, description, and lifecycle through the public fields. |
| [`update_pull_request_base`](#update_pull_request_base) | Retarget a pull request's base branch, stack it on another pull request, or move it off its stack. |
| [`update_pull_request_comment`](#update_pull_request_comment) | Correct an existing pull request comment body. |
| [`update_pull_request_labels`](#update_pull_request_labels) | Replace every label on a pull request with the provided names. |
| [`update_pull_request_review`](#update_pull_request_review) | Correct the body of an existing pull request review. |
| [`update_pull_request_review_thread`](#update_pull_request_review_thread) | Resolve or reopen a review thread by thread ID. |
| [`upload_pull_request_attachment`](#upload_pull_request_attachment) | Upload one image or video for an Origin-hosted repository's pull requests and return url, a cursor.com user-attachments URL that only readers of the repository… |

## checks_read

Read checks for one target in an Origin-hosted repository: a pull request, commit, suite, or run. A top-level ref, sha, or pull number is accepted in place of target. Rollup covers materialized check runs on the current page only and is omitted when nextPageToken is present. A run with isRerequestable can be run again with rerun_checks. Does not fetch external provider logs.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `target` | object | ✅ |  |
| `target.type` | string | ✅ | pull_request, commit, suite, or run |
| `target.number` | number |  | Pull request number, for a pull_request target |
| `target.sha` | string |  | Commit SHA, for a commit target |
| `target.checkSuiteId` | string |  | Check suite id, for a suite target |
| `target.checkRunId` | string |  | Check run id, for a run target |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## commit_read

Read one commit in an Origin-hosted repository. Choose a single view: metadata, files, or a bounded patch. view defaults to metadata. A patch with no line range stops at 256 KiB and sets truncated. A line range returns at most 500 lines and also stops at 256 KiB. A line the cap cuts ends with …, and truncated is set. Lines before startLine are counted and dropped, so the result stays within that window. The scan takes longer when startLine is further into the patch.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `sha` | string | ✅ |  |
| `view` | string |  | metadata (default), files, or a bounded patch _(default=metadata)_ |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |
| `startLine` | number |  |  |
| `endLine` | number |  |  |

## compare_commits

Compare two refs of an Origin-hosted repository relative to their merge base. Choose a single view: summary or files. view defaults to summary. Files pages the paths that differ between head and the merge base, including per-file patches. Continuation calls must resend base and head with pageToken; an omitted view still pages files.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `base` | string | ✅ | Ref the comparison starts from |
| `head` | string | ✅ | Ref compared against the base |
| `view` | string |  | summary (default) or files _(default=summary)_ |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## create_label

Create a repository label so update_pull_request_labels can apply it. label is the name: 1-50 characters, trimmed, and unique in the repository by exact, case-sensitive spelling, so Bug and bug are different labels; reuse an existing label that differs only in case instead of creating another. color is six hex digits with an optional leading #, such as d73a4a; it defaults to ededed. description is optional, at most 255 characters. A name that already exists returns a conflict; apply that label instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `label` | string | ✅ | Label name to create, 1-50 characters |
| `color` | string |  | Six hex digits, optional leading #; defaults to ededed |
| `description` | string |  | Label description, at most 255 characters |

## create_pull_request

Create a pull request from an already-pushed branch. To stack it, pass parentPullNumber: the base becomes that pull request's head branch (any other base is rejected), and head must have been built on that branch, meaning the two share a commit beyond the parent's own base. A head built off trunk or from unrelated history is rejected with the rebase to run. A head that has since fallen behind the parent is accepted and the response carries needsRestack, because the pull request cannot land until it is restacked; this tool never restacks. stackParent is the stored parent's number, read back after the create.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `title` | string | ✅ |  |
| `head` | string | ✅ | Already-pushed source branch |
| `base` | string |  | Target branch the pull request merges into. Required without parentPullNumber; with it, omit this or name the parent's head branch. |
| `body` | string |  |  |
| `draft` | boolean |  |  |
| `parentPullNumber` | number |  | Pull request to stack on, by number. Its head branch becomes the base, and head must have been built on that branch. |

## create_pull_request_comment

Create a general discussion comment on a pull request.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `body` | string | ✅ |  |

## create_pull_request_inline_comment

Create a file-level, single-line, or line-range inline comment, optionally against a specific pull request version.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `body` | string | ✅ |  |
| `anchor` | object | ✅ |  |
| `anchor.kind` | string | ✅ | file, line, or range |
| `anchor.path` | string | ✅ | Diff path. Deleted path for deletions; head path otherwise |
| `anchor.side` | string |  | left or right. Required for line and range; omit for file |
| `anchor.startLine` | number |  | 1-based first line. Required for line and range |
| `anchor.endLine` | number |  | Inclusive last line. Required for range; omit otherwise |
| `versionNumber` | number |  | Pull request version. Omit or 0 for latest |

## create_pull_request_review

Submit a comment, approval, or request-changes review on a pull request. Inline review comments are unsupported. COMMENT always works in this session; APPROVE and REQUEST_CHANGES are accepted only when the session acts as a verified bot identity, and are refused otherwise. An accepted APPROVE appears from that bot and counts toward the pull request's review requirements. Origin decides whether this bot may approve a pull request authored by the person you act for, and refuses the APPROVE when it may not; then review it with COMMENT instead and quote the error Origin returned.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `event` | string | ✅ | COMMENT, APPROVE, or REQUEST_CHANGES |
| `body` | string |  |  |
| `versionNumber` | number |  | Pull request version. Omit or 0 for latest |

## create_repository

Create an empty Origin-hosted repository. Pick an owner from list_namespaces where viewerCanCreateRepositories is true; omit owner to use the caller's personal namespace, which Origin claims on first use (needs an eligible plan, a Privacy Mode that allows code storage, and no team membership; team members pass their team slug), or, for a team bot's own account, its team's namespace. Both steps are one approval: confirm with the user before calling. defaultBranch defaults to main, and visibility defaults to internal; pass private when the user asks to limit the repository to explicitly granted people and groups; a team bot's own account can create only internal repositories. Repository names are unique per owner, so retrying after a success fails with a conflict; read the repository with get_repository instead. Returns the created repository, including cloneUrl.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string |  | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `defaultBranch` | string |  | Default branch name. Omit for main. |
| `visibility` | string (enum) |  | internal (visible to members of the owner) or private (only explicitly granted people and groups). Omit for internal. Values: `internal`, `private`. |

## dismiss_pull_request_review

Dismiss a submitted approve or request-changes review. Accepted only when the session acts as a verified bot identity, and then only for a review that bot wrote; refused otherwise. A bot cannot clear its request for changes on a pull request written by the person it acts for.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `reviewId` | string | ✅ |  |
| `message` | string | ✅ | Reason recorded with the dismissal |

## get_file_contents

Read one path at a ref in an Origin-hosted repository. Files larger than the byte cap are truncated. A directory returns type dir and its immediate children as entries (name, path, type, sha, and size for files) instead of content; entries past the cap are dropped and truncated is set.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `path` | string | ✅ |  |
| `ref` | string |  |  |
| `startLine` | number |  |  |
| `endLine` | number |  |  |

## get_git_tree

List a git tree in an Origin-hosted repository at a tree SHA, commit SHA, branch, tag, or HEAD. sha defaults to HEAD. Immediate children by default, or the full walk with recursive true. Each entry is path, mode, type (blob, tree, or commit), sha, and size for blobs. Entries past the cap are dropped and truncated is set; list subtrees non-recursively to see more. get_file_contents reads one blob.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `sha` | string |  | Tree SHA, commit SHA, branch, tag, or HEAD. Omit for HEAD. _(default=HEAD)_ |
| `recursive` | boolean |  | True walks the whole tree; omit for immediate children only |

## get_pull_request_attachment

Fetch one image, recording, or file attached to an Origin-hosted pull request. url is a media URL exactly as pull_request_read returns it in the description, a review, or a comment: a cursor.com user-attachments URL, a legacy upload-bucket URL, a cloud agent artifact share link (cursor.com/artifacts/c/art-…), a cloud agent's artifact page (cursor.com/agents/<agent id>/artifacts?path=…, the way an agent links its screen recordings), or a cloud agent's media URL (cursor.com/api/origin-cereal/graphite/background-agents/<owner>/<repo>/cursor/<agent id>/artifact-content?absolutePath=…, the way an agent embeds its screenshots, naming a file under its artifacts directory or in an agent store it mounts), which must name this pull request's repository. Only those shapes are accepted, and the URL must appear in that pull request's text; no other URL is ever fetched. A share link is served while its share stands; an agent's artifact page or media URL is served only to a user who may view that agent, for an agent that worked in this repository. An image of at most 3 MiB is returned as an image content block beside the JSON summary (delivery inline, with contentType and byteLength). A larger image, a recording, or another file is answered with delivery url: fetchUrl serves the bytes without further credentials, until expiresAt when the URL is signed, and reason says why (video, too_large, or not_an_image); hand a recording's fetchUrl to whatever watches video for you. kind is image, video, or file.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `url` | string | ✅ | Attachment URL exactly as pull_request_read returns it in the description, a review, or a comment of this pull request |

## get_pull_request_requirements

Read what an open Origin-hosted pull request needs before it can merge, as Origin evaluates it at headSha. Each requirement has a stable id, a status (satisfied, unsatisfied, pending or unknown) and a reason; owner rules also say whether a human approval is required. A satisfied requirement says what satisfied it in satisfiedBy.kind: person_approval (a person approved with their own credentials), bot_approval (a bot or an app did), delegated_approval (a user approved through an app's or a bot's credentials), automation_approval (an automation the policy delegates its review to), approval (approved, and the evaluation does not say by which kind of approver), risk_rating (its risk rating passed it without a review), author_owned, nothing_required, exemption, checks, gate_report, and, on agentic_owners and code_review_gate, owner_rules (requirementIds names the owner rules that decided it and kinds lists what satisfied them) or not_itemized (Origin lists no owner rules that say how). satisfiedBy.approvals names each approval the rule credits by actor (user, bot or app, with its user_, sa_ or app_ id), with performedVia for a user who approved through an app or a bot, and the version it was given on: versionNumber, versionHeadSha, and atHead, which is whether that version's head is headSha. It is absent when a person other than an owner or a delegated automation cleared the rule, since the evaluation does not name them. A bot's approval can satisfy an Agentic Owners policy: one the policy lists as a bot owner satisfies it even when it requires human review, and a delegated automation only when it does not. approvalSummary reads this pull request's own review records, not those of pull requests below it, so it holds whether or not any owner rule is listed: personApprovalCounted is whether Origin counts an approval a person gave with their own credentials, personApprovalAtHead is whether one was given on headSha, and approvals lists every counted approval with the requirements that credit it. An approval stays counted across pushes until it is dismissed or replaced, so one given on an earlier version is counted and reads atHead false. A caller that cannot read the pull request's reviews still gets every satisfiedBy.kind, personApprovalCounted and personApprovalAtHead, and no approver: approvalSummary.identitiesWithheld is then reviews_read_required, and approvals is left out there and on every satisfiedBy, which says nothing about whether an approval counts. requirements covers everything a merge enforces, read from the evaluation merge_pull_request runs: when every requirement is satisfied, a merge of this head is not refused for a rule, a blocker or a bypass it would have to ask for; the merge queue's own state is not part of it. A status_checks requirement is one required status checks rule, with every check it requires in checks: its name, its status at headSha (passing, pending, failing, action_required, missing when no run reported at this head, or never_passes for the Code Review Gate, which is not a status check) and the run's detailsUrl when it has one and you can read the repository's checks. When a check reads never_passes, do not rerun it or try to fix it: tell the person that the rule has to stop requiring that check. A blocker requirement is any other mergeability blocker, such as a draft, a merge conflict, a requested change, an unresolved review thread, a branch behind its base, a stack that needs a restack or a merge freeze, with its kind in blockerKind. A ruleset_bypass requirement is a rule that fails and that only your ruleset bypass lifts; it stays unsatisfied, since a merge has to ask for the bypass. Requirements of open pull requests below this one carry their own pullNumber. actors pages the users and bots who can clear each open requirement, and excludedFrom says why someone cannot, such as being the author. Policies name users by @handle and group rosters by user_ id, so one person can appear once each way. completeness is complete, partial or pending, and incomplete says what is missing. personalGates lists the author's personal gates with each one's mode and status at head; they never count toward requirements. splitPlan is Origin's suggested split into one pull request per approver group, bottom of the stack first, when there is one; each of its file, note and member lists stops at 50 entries, and moreFiles, moreFreeFiles, moreNotes and moreMembers count the rest. Owners named by email are withheld. Pass expectedHeadSha to be refused if the head has moved. Call it once per pull request in a stack.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ | Pull request number |
| `expectedHeadSha` | string |  | Refuse with a conflict unless Origin evaluated this head commit |
| `pageSize` | number |  | Actors per page |
| `pageToken` | string |  |  |

## get_repository

Get one Origin repository by owner and name, including default branch, mirror state, visibility, and merge settings.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |

## grep_contents

Search file contents across one Origin-hosted repository at a ref, which defaults to the default branch. The query is a regular expression matched case-sensitively; set literal for exact text, or caseInsensitive to ignore case (regex mode prefixes (?i) for GrepContents). wholeWord applies only with literal; for regex use \b. Returns matching lines plus any requested context lines, capped at 1000 matching occurrences, and sets limitHit when that cap is reached. Each returned line contains its full text, so the occurrence cap does not bound response bytes. There is no pagination. Narrow query, filterPath, includes, or excludes to reach other matches.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `query` | string | ✅ | Regular expression matched case-sensitively by default. Set literal for exact text, or caseInsensitive to ignore case (regex mode prefixes (?i)). wholeWord applies only with literal; for regex use \b. |
| `ref` | string |  | Branch, tag, or commit to search |
| `literal` | boolean |  | Match query as exact text |
| `caseInsensitive` | boolean |  | Ignore case when matching; regex mode prefixes the query with (?i) for GrepContents, and that prefix counts toward the query UTF-8 cap |
| `wholeWord` | boolean |  | Match whole words only; only applied when literal is true. For regex, use \b instead. |
| `contextBefore` | number |  | Context lines before each match, at most 10 |
| `contextAfter` | number |  | Context lines after each match, at most 10 |
| `filterPath` | string |  | File or directory to search, relative to the repo root |
| `includes` | string[] |  | Globs naming the only paths to search |
| `excludes` | string[] |  | Globs naming paths to leave out; an exclude beats an include |
| `maxResults` | number |  | Matching occurrences to return, at most 1000. Zero uses the default of 1000 |

## list_branches

List branch names and tip commit SHAs for an Origin-hosted repository. Optional prefix filters each page after pagination.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |
| `prefix` | string |  | Case-sensitive branch name prefix. Applied per page after pagination; keep following nextPageToken even when a page has no matches. |

## list_commits

List commits from a branch or starting ref in an Origin-hosted repository, optionally filtered by lists of exact git author or committer emails, by inclusive since and until bounds on committer time, and by a repository path as `git log --full-history -- <path>` does, without following renames, so a merge is listed when the path differs from any of its parents. A commit matches a list when its email equals any listed email, and must match every list, bound, and path that is given. A directory path matches when any descendant changes. A filtered page can be short while nextPageToken is present, and is empty with nextPageToken only after 100,000 commits were searched without a match. Keep paging to reach older matches. Each item is sha, full message, author, committer, parents, and tree. Omits patches. Continuation calls reuse the filters stored in pageToken.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `ref` | string |  | Branch or starting commit |
| `authorEmails` | string[] |  | Only commits whose git author email equals any listed email, case-insensitive. Not names or partial matches. At most 100 distinct emails. |
| `committerEmails` | string[] |  | Only commits whose git committer email equals any listed email, case-insensitive. At most 100 distinct emails. Combined with authorEmails, a commit must match both lists. |
| `since` | string |  | Only commits whose git committer time is at or after this RFC 3339 timestamp, such as 2026-08-01T00:00:00Z. The bound is inclusive and uses committer time, which a rebase or cherry-pick rewrites, not author time. |
| `until` | string |  | Only commits whose git committer time is at or before this RFC 3339 timestamp, such as 2026-08-31T23:59:59Z. The bound is inclusive. Combined with since and the email filters, a commit must match every filter that is set. |
| `path` | string |  | Only commits that change this repository path, without following renames. A merge is listed when the path differs from any of its parents, as `git log --full-history -- <path>` does. A directory matches when any descendant changes. Surrounding whitespace and empty and . segments are ignored, so leading, trailing, and repeated slashes do not matter; a .. segment is rejected. Combined with email and time filters, a commit must match every filter that is set. |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## list_group_members

List the direct user members of one Origin review or ownership group visible to the caller for a repository. Pass the group's grp_… id or qualified @organization/group login. Members page by stable public user_… login, with the display name the portal can show or the login as fallback.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `group` | string | ✅ | Visible review group as a grp_… id or qualified @organization/group login |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## list_namespaces

List the Origin namespaces (owner slugs) the caller can list repositories in, ordered by slug. Each slug is a valid owner for list_repositories; viewerCanCreateRepositories reports whether creating a repository there would be allowed. An empty list means the caller has no Origin repositories to read; repositories on GitHub or other hosts are not reachable through these tools.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## list_pull_requests

List pull requests in an Origin-hosted repository, filtered by state, head, author, authorPerformedVia, base, stackId, mergeCommitShas, or inclusive mergedSince/mergedUntil bounds on mergedAt, and sorted by creation or update time in either direction. Items are compact summaries (author, timestamps, merged/closedAt/mergedAt, stack membership when the pull request is stacked, and webUrl, a cursor.com link to the pull request page); they omit body and diff stats—use pull_request_read for those. author is an opaque user_…, app_…, or sa_… id; authorDisplayName and authorHandle name that actor when Origin resolves them, so say the name rather than the id. With stackId, the items are that stack's members in the requested sort order, not stack order; rebuild the tree from each member's stack.parent, and pass state all because the default open state leaves merged members out. mergeCommitShas matches pull requests whose merge commit equals any listed SHA; pass state merged or all because a merge commit is recorded only after landing. mergedSince and mergedUntil filter on mergedAt; unmerged pull requests never match, so pass state merged or all. Continuation calls must resend those filters with pageToken.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `state` | string |  | open (default), closed, merged, or all |
| `head` | string |  | Head branch |
| `author` | string |  | Actor id (user_…, app_…, or sa_…) |
| `authorPerformedVia` | string |  | App or service account id (app_… or sa_…) the author acted through, as returned in a pull request's authorPerformedVia |
| `base` | string |  | Base branch, short name or refs/heads/… |
| `stackId` | string |  | Stack id (stk_…) from stack.id on a pull request. Lists only that stack's members, in the requested sort order rather than stack order; rebuild the tree from each member's stack.parent. Pass state all to include merged members. |
| `mergeCommitShas` | string[] |  | Full merge-commit SHAs as returned in mergeCommitSha. A pull request matches when its merge commit equals any listed SHA. At most 100 distinct SHAs. Pass state merged or all; the default open state has no merge commit. |
| `mergedSince` | string |  | Only pull requests whose mergedAt is at or after this RFC 3339 timestamp, such as 2026-08-01T00:00:00Z. The bound is inclusive. Unmerged pull requests never match. Pass state merged or all; the default open state has no mergedAt. Combined with mergedUntil, a pull request must match every bound that is set. |
| `mergedUntil` | string |  | Only pull requests whose mergedAt is at or before this RFC 3339 timestamp, such as 2026-08-31T23:59:59Z. The bound is inclusive. Unmerged pull requests never match. |
| `direction` | string |  | desc (default) or asc |
| `sortBy` | string |  | created (default) or updated |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |

## list_repositories

List Origin repositories belonging to an owner slug.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |
| `filter` | string |  | Case-insensitive repository name substring |

## pull_request_read

Read one Origin-hosted pull request through a single view: summary, files, commits, reviews, comments, or threads. view defaults to summary. Summary includes labels, requested reviewers, webUrl, a cursor.com link to the pull request page, and stack membership (stack id and parent pull request) when the pull request is stacked. The summary, reviews, and comments views carry authorDisplayName and authorHandle beside the opaque author id when Origin resolves them, so say the name rather than the id; a requested reviewer carries displayName and handle when Origin resolves them, and a group's are its name and organization/slug from the repository's reviewer roster, so a group missing from the roster is a bare grp_… id. A pull request, review, or comment a user authored through an app or service account keeps the user as author and adds that app_… or sa_… id and name as authorPerformedVia and authorPerformedViaDisplayName when Origin has them. The files view shows the latest version, or the one versionNumber names; an earlier version is shown as it was recorded, against the base it had then. It carries versionNumber and headSha, the version its files and patch are the diff of. Continuation calls must resend versionNumber with pageToken. The threads view pages comments grouped by thread: every thread on the pull request, or only those in threadIds. pageSize counts comments, so a thread can continue on the next page; join its parts by id. Comments and threads carry url, a cursor.com link to that thread or comment on the pull request page, and reactions (at most 100 per comment, omitted when empty) with each reaction's emoji, standard content name when it has one, and reactor identity when Origin resolves it. Images and recordings pasted into the description, a review, or a comment appear as cursor.com user-attachments URLs, and a cloud agent's screenshots and recordings as cursor.com artifact links; fetch one with get_pull_request_attachment.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `view` | string |  | summary (default), files, commits, reviews, comments, or threads _(default=summary)_ |
| `pageSize` | number |  |  |
| `pageToken` | string |  |  |
| `startLine` | number |  |  |
| `endLine` | number |  |  |
| `threadIds` | string[] |  | Thread ids to limit the threads view to; omit for every thread |
| `versionNumber` | number |  | Pull request version for the files view. Omit or 0 for latest |

## remove_pull_request_reviewers

Remove requested reviewers from a pull request. users take a public user_… id or email and groups a grp_… id, qualified slug, or slug. reviewers take { kind, id } entries, the shape request_pull_request_reviewers returns: kind user, group, or service_account, with a user_…, grp_…, or sa_… id. Removing a reviewer that is not requested, including a bot that does not exist, does nothing.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `users` | string[] |  | User identifiers: public user_… id or email |
| `groups` | string[] |  | Group identifiers: public grp_… id, qualified slug, or slug |
| `reviewers` | object[] |  | Reviewers by kind and public id, the shape request_pull_request_reviewers and pull_request_read return |
| `reviewers[].kind` | string (enum) | ✅ |  Values: `user`, `group`, `service_account`. |
| `reviewers[].id` | string | ✅ | Public id: user_…, grp_…, or sa_… |

## reply_pull_request_review_thread

Reply to an existing review thread by pull request number and thread ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ | Number of the pull request the thread is on |
| `threadId` | string | ✅ | Thread to reply to, from threadId on pull_request_read comments |
| `body` | string | ✅ |  |

## request_pull_request_reviewers

Request reviewers on a pull request. users take a public user_… id or email and groups a grp_… id, qualified slug, or slug. reviewers take { kind, id } entries, the shape this tool returns: kind user, group, or service_account, with a user_…, grp_…, or sa_… id; a service_account must be a bot whose owner is on the repository's team, and a personal bot may not review a pull request its owner authored. Returns the reviewers this call requested, each with displayName and handle when Origin resolves them; a group's are its name and organization/slug from the repository's reviewer roster.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `users` | string[] |  | User identifiers: public user_… id or email |
| `groups` | string[] |  | Group identifiers: public grp_… id, qualified slug, or slug |
| `reviewers` | object[] |  | Reviewers by kind and public id, the shape this tool and pull_request_read return; a service_account is the sa_… id of a bot whose owner is on the repository's team |
| `reviewers[].kind` | string (enum) | ✅ |  Values: `user`, `group`, `service_account`. |
| `reviewers[].id` | string | ✅ | Public id: user_…, grp_…, or sa_… |

## sync_mirror

Sync a mirrored repository from upstream, waiting for a ref or optional SHA. Returns completed or pending.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `ref` | string | ✅ | Full ref to fetch, such as refs/heads/main |
| `sha` | string |  | Full commit id to wait for; omit to wait on the ref tip |

## update_pull_request

Update a pull request's title, description, and lifecycle through the public fields. Omit title or body to leave that field unchanged; pass an empty body to clear the description. Lifecycle is state (open or closed) plus draft, sent independently: state closed closes and ignores draft; state open reopens, and without draft true marks ready and publishes an existing draft; draft true reopens as a draft, alone or together with state open; draft false marks ready and reopens a closed pull request. Send one lifecycle field, both, or neither, so a metadata-only update is valid. Metadata and lifecycle together send one public UpdatePullRequest. Origin applies present fields in its documented order; a failure can leave some fields applied, so re-read after an error. merged is not writable, and ready is draft false or state open rather than a state value.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `title` | string |  | New title. Omit to leave unchanged. |
| `body` | string |  | New description. Omit to leave unchanged. Pass "" to clear. |
| `state` | string (enum) |  | open or closed. Omit to leave unchanged. Values: `open`, `closed`. |
| `draft` | boolean |  | Draft flag. Omit to leave unchanged. |

## update_pull_request_base

Retarget a pull request's base branch, stack it on another pull request, or move it off its stack. With parentPullNumber, the base becomes that pull request's head branch and the stack parent is set in the same update. With base, the pull request is retargeted to that branch: the head branch of an open pull request makes that pull request the parent, and the default branch or a branch with no open pull request moves it off its stack. Stacking is allowed only when this pull request's branch was built on the parent, meaning the two share a commit beyond the parent's own base; a branch built off trunk or from unrelated history is rejected with the rebase to run. A branch that has fallen behind the parent is accepted and the response carries needsRestack, because the pull request cannot land until it is restacked. This tool stacks and unstacks but never restacks: no commit is rebased or replayed. Returns the stored base and head refs, plus stackParent when stacked.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `base` | string |  | Branch to retarget onto. The default branch or a branch with no open pull request unstacks; the head branch of an open pull request stacks on it. Send this or parentPullNumber. |
| `parentPullNumber` | number |  | Pull request to stack on, by number. Its head branch becomes the base. Send this or base. |

## update_pull_request_comment

Correct an existing pull request comment body.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `commentId` | string | ✅ | Stable comment id from pull_request_read with view comments |
| `body` | string | ✅ |  |

## update_pull_request_labels

Replace every label on a pull request with the provided names. Each name must be an existing repository label, spelled exactly, including case; this tool never creates labels. For a label that does not exist yet, call create_label first, then call this tool. Omitted labels are removed. An empty list removes all labels.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `labels` | string[] | ✅ | Complete replacement label names. Omitted names are removed. An empty list removes all labels. |

## update_pull_request_review

Correct the body of an existing pull request review.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `number` | number | ✅ |  |
| `reviewId` | string | ✅ |  |
| `body` | string | ✅ |  |

## update_pull_request_review_thread

Resolve or reopen a review thread by thread ID.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `threadId` | string | ✅ | Thread to resolve or reopen, from threadId on pull_request_read comments |
| `resolved` | boolean | ✅ | True resolves the thread; false reopens it |

## upload_pull_request_attachment

Upload one image or video for an Origin-hosted repository's pull requests and return url, a cursor.com user-attachments URL that only readers of the repository can open. Write it into a description, review, or comment: an image as ![alt](url), a video as the bare url on its own line. content is the file's bytes in standard base64. fileName's extension sets the kind, an image (.gif, .jpeg, .jpg, .png, .webp) up to 10 MB or a video (.mov, .mp4, .webm) up to 100 MB, and Origin checks the file's bytes against that kind. The whole MCP request is limited to 1 MiB, so a file sent through this tool can be at most about 750 KiB before encoding. Needs write access to the repository's pull requests.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Origin namespace (owner) slug, taken from list_namespaces or an earlier Origin result. A GitHub owner or org name is not an Origin namespace unless list_namespaces returns it. |
| `name` | string | ✅ | Origin repository name within that namespace |
| `fileName` | string | ✅ | File name with its extension, such as screenshot.png |
| `content` | string | ✅ | The file's bytes in standard base64 |
