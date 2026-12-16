# `cursor-github` (mcp)

**75 tools**

| Tool | Summary |
|---|---|
| [`add_comment_to_pending_review`](#add_comment_to_pending_review) | Add an inline comment to the caller's pending (unsubmitted) review on a pull request, via GraphQL addPullRequestReviewThread. |
| [`add_discussion_comment`](#add_discussion_comment) | Comment on a discussion (GraphQL `addDiscussionComment`): a new top-level comment, or a reply when `reply_to_id` names a top-level comment (Discussions nest on… |
| [`add_issue_comment`](#add_issue_comment) | POST /repos/{owner}/{repo}/issues/{issue_number}/comments: comment on an issue or on a pull request's conversation (pass the PR number). |
| [`add_sub_issue`](#add_sub_issue) | POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues: make an existing issue a sub-issue of `issue_number`. |
| [`compare_commits`](#compare_commits) | GET /repos/{owner}/{repo}/compare/{base}...{head}: how `head` differs from `base` (`status`, `ahead_by`, `behind_by`), one page of the commits between them, an… |
| [`create_branch`](#create_branch) | POST /repos/{owner}/{repo}/git/refs: create a branch at `sha`, at the head of `from_branch`, or at the head of the default branch. |
| [`create_issue`](#create_issue) | POST /repos/{owner}/{repo}/issues: open an issue. |
| [`create_label`](#create_label) | POST /repos/{owner}/{repo}/labels: create a label. |
| [`create_pull_request`](#create_pull_request) | POST /repos/{owner}/{repo}/pulls: open a pull request from an existing branch. |
| [`create_pull_request_review`](#create_pull_request_review) | POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews: approve, request changes, or comment, optionally with inline comments on specific files and lines (each… |
| [`delete_discussion_comment`](#delete_discussion_comment) | Delete a discussion comment (GraphQL `deleteDiscussionComment`). |
| [`delete_label`](#delete_label) | DELETE /repos/{owner}/{repo}/labels/{name}: delete a label from the repository, removing it from every issue and pull request that carries it. |
| [`delete_pending_pull_request_review`](#delete_pending_pull_request_review) | DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}: discard the caller's pending review and every comment queued on it. |
| [`get_branch`](#get_branch) | GET /repos/{owner}/{repo}/branches/{branch}: one branch with its head commit and protection summary. |
| [`get_commit`](#get_commit) | GET /repos/{owner}/{repo}/commits/{ref}: one commit with its stats and the files it touched (each with a `patch`), by SHA, branch, or tag. |
| [`get_commit_combined_status`](#get_commit_combined_status) | GET /repos/{owner}/{repo}/commits/{ref}/status: the combined commit status (legacy status API) for a ref, e.g. |
| [`get_discussion`](#get_discussion) | One discussion by number (GraphQL `repository.discussion`): title, body, category, labels, the accepted answer if any, and counts. |
| [`get_discussion_comments`](#get_discussion_comments) | One page of a discussion's top-level comments (GraphQL `discussion.comments`), each with `isAnswer`; `include_replies` nests up to 100 replies under each (Disc… |
| [`get_file_contents`](#get_file_contents) | GET /repos/{owner}/{repo}/contents/{path} with the raw media type: the file's bytes as text (not the base64 JSON envelope). |
| [`get_git_tree`](#get_git_tree) | GET /repos/{owner}/{repo}/git/trees/{tree_sha}: a tree object. |
| [`get_issue`](#get_issue) | GET /repos/{owner}/{repo}/issues/{issue_number}: the issue object. |
| [`get_issue_comment`](#get_issue_comment) | GET /repos/{owner}/{repo}/issues/comments/{comment_id}: one issue or pull request conversation comment by id (a comment's `id`). |
| [`get_job`](#get_job) | GET /repos/{owner}/{repo}/actions/jobs/{job_id}: one job of a workflow run with its steps (status, conclusion, timings) and runner details. |
| [`get_job_logs`](#get_job_logs) | Plain-text GitHub Actions logs. |
| [`get_label`](#get_label) | GET /repos/{owner}/{repo}/labels/{name}: one label. |
| [`get_latest_release`](#get_latest_release) | GET /repos/{owner}/{repo}/releases/latest: the most recent non-prerelease, non-draft release. |
| [`get_me`](#get_me) | GET /user for every GitHub account connected to this Cursor account, as a JSON array of GitHub user objects. |
| [`get_pull_request`](#get_pull_request) | GET /repos/{owner}/{repo}/pulls/{pull_number}: the pull request object (body, head/base, mergeability, change counts). |
| [`get_pull_request_diff`](#get_pull_request_diff) | GET /repos/{owner}/{repo}/pulls/{pull_number} with the diff media type: the pull request's unified diff as text. |
| [`get_release_by_tag`](#get_release_by_tag) | GET /repos/{owner}/{repo}/releases/tags/{tag}: the release published for a tag. |
| [`get_repository`](#get_repository) | GET /repos/{owner}/{repo}: the repository object. |
| [`get_tag`](#get_tag) | One tag by name: GET /repos/{owner}/{repo}/git/ref/tags/{tag}, and when it is an annotated tag, GET /git/tags/{sha} for the tag object (tagger, message, and th… |
| [`get_workflow`](#get_workflow) | GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}: one workflow object (id, name, path, state, badge URL). |
| [`get_workflow_run`](#get_workflow_run) | GET /repos/{owner}/{repo}/actions/runs/{run_id}: the workflow run object. |
| [`list_branches`](#list_branches) | GET /repos/{owner}/{repo}/branches: one page of branches. |
| [`list_check_runs_for_ref`](#list_check_runs_for_ref) | GET /repos/{owner}/{repo}/commits/{ref}/check-runs: one page of check runs (GitHub Actions and other Checks API apps) for a ref. |
| [`list_commits`](#list_commits) | GET /repos/{owner}/{repo}/commits: one page of commits, optionally from a branch or SHA, touching a path, or by author or date range. |
| [`list_discussion_categories`](#list_discussion_categories) | A repository's discussion categories (GraphQL `repository.discussionCategories`), each with its `id` for list_discussions and whether it is answerable (Q&A). |
| [`list_discussions`](#list_discussions) | One page of a repository's discussions (GraphQL `repository.discussions`), optionally within one category (`category_id` from list_discussion_categories) and o… |
| [`list_issue_comments`](#list_issue_comments) | GET /repos/{owner}/{repo}/issues/{issue_number}/comments: one page of an issue's comments. |
| [`list_issues`](#list_issues) | GET /repos/{owner}/{repo}/issues: one page of issues. |
| [`list_labels`](#list_labels) | GET /repos/{owner}/{repo}/labels: one page of the repository's labels. |
| [`list_my_repositories`](#list_my_repositories) | GET /user/repos for every GitHub account connected to this Cursor account: one page of the repositories each account can access, as a JSON array holding one ar… |
| [`list_pull_request_comments`](#list_pull_request_comments) | GET /repos/{owner}/{repo}/issues/{pull_number}/comments: one page of the pull request's conversation comments (not review comments). |
| [`list_pull_request_commits`](#list_pull_request_commits) | GET /repos/{owner}/{repo}/pulls/{pull_number}/commits: one page of the pull request's commits, oldest first (GitHub returns at most 250). |
| [`list_pull_request_files`](#list_pull_request_files) | GET /repos/{owner}/{repo}/pulls/{pull_number}/files: one page of the files a pull request changes, each with its patch. |
| [`list_pull_request_review_comments`](#list_pull_request_review_comments) | GET /repos/{owner}/{repo}/pulls/{pull_number}/comments: one page of inline review comments (each with path, line, and diff hunk). |
| [`list_pull_request_reviews`](#list_pull_request_reviews) | GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews: one page of reviews (state APPROVED, CHANGES_REQUESTED, COMMENTED, ...). |
| [`list_pull_requests`](#list_pull_requests) | GET /repos/{owner}/{repo}/pulls: one page of pull requests. |
| [`list_releases`](#list_releases) | GET /repos/{owner}/{repo}/releases: one page of releases (drafts and prereleases included), newest first, each with its assets. |
| [`list_repository_collaborators`](#list_repository_collaborators) | GET /repos/{owner}/{repo}/collaborators: one page of the users with access to the repository, each with its `permissions` and `role_name`. |
| [`list_sub_issues`](#list_sub_issues) | GET /repos/{owner}/{repo}/issues/{issue_number}/sub_issues: one page of an issue's sub-issues, in priority order. |
| [`list_tags`](#list_tags) | GET /repos/{owner}/{repo}/tags: one page of tags, newest first, each with the commit it points at. |
| [`list_workflow_run_jobs`](#list_workflow_run_jobs) | GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs: one page of the run's jobs with their steps (status, conclusion, timings). |
| [`list_workflow_runs`](#list_workflow_runs) | GET /repos/{owner}/{repo}/actions/runs, or /actions/workflows/{workflow_id}/runs when `workflow_id` is given: one page of workflow runs, newest first, with Git… |
| [`list_workflows`](#list_workflows) | GET /repos/{owner}/{repo}/actions/workflows: one page of the repository's workflows (id, name, path, state). |
| [`mark_discussion_comment_as_answer`](#mark_discussion_comment_as_answer) | Mark (`answer: true`) or unmark a comment as the accepted answer of a Q&A discussion (GraphQL `markDiscussionCommentAsAnswer` / `unmarkDiscussionCommentAsAnswe… |
| [`merge_pull_request`](#merge_pull_request) | PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge. |
| [`remove_sub_issue`](#remove_sub_issue) | DELETE /repos/{owner}/{repo}/issues/{issue_number}/sub_issue: detach a sub-issue from its parent (the issue itself is kept). |
| [`reply_to_pull_request_review_comment`](#reply_to_pull_request_review_comment) | POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies: reply in an existing review-comment thread. |
| [`reprioritize_sub_issue`](#reprioritize_sub_issue) | PATCH /repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority: move a sub-issue within its parent's list, placing it after `after_id` or before `before… |
| [`search_code`](#search_code) | GET /search/code, GitHub code-search syntax (e.g. |
| [`search_commits`](#search_commits) | GET /search/commits with GitHub commit-search syntax (e.g. |
| [`search_issues`](#search_issues) | GET /search/issues restricted to issues (`is:issue` is added to the query), e.g. |
| [`search_orgs`](#search_orgs) | GET /search/users restricted to organizations (`type:org` is added), e.g. |
| [`search_pull_requests`](#search_pull_requests) | GET /search/issues restricted to pull requests (`is:pr` is added to the query), e.g. |
| [`search_repositories`](#search_repositories) | GET /search/repositories with GitHub repository-search syntax (e.g. |
| [`search_users`](#search_users) | GET /search/users restricted to user accounts (`type:user` is added), e.g. |
| [`set_pull_request_draft`](#set_pull_request_draft) | Mark a pull request ready for review (`draft: false`) or convert it back to a draft (`draft: true`). |
| [`submit_pending_pull_request_review`](#submit_pending_pull_request_review) | POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events: submit the caller's pending review as APPROVE, REQUEST_CHANGES, or COMMENT, publishi… |
| [`update_discussion_comment`](#update_discussion_comment) | Edit a discussion comment's body (GraphQL `updateDiscussionComment`). |
| [`update_issue`](#update_issue) | PATCH /repos/{owner}/{repo}/issues/{issue_number}: edit title, body, labels, assignees, or state (with `state_reason`). |
| [`update_label`](#update_label) | PATCH /repos/{owner}/{repo}/labels/{name}: rename (`new_name`), recolor, or redescribe a label; issues carrying it follow. |
| [`update_pull_request`](#update_pull_request) | PATCH /repos/{owner}/{repo}/pulls/{pull_number}: change title, body, base branch, or state (open/closed). |
| [`update_pull_request_branch`](#update_pull_request_branch) | PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch: bring the head branch up to date with its base (GitHub's "Update branch"). |

## add_comment_to_pending_review

Add an inline comment to the caller's pending (unsubmitted) review on a pull request, via GraphQL addPullRequestReviewThread. Start the review with create_pull_request_review and no `event`, add comments one at a time here, then submit_pending_pull_request_review. The reply is the new review thread with its first comment.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `review_id` | integer |  | The pending review's id (from create_pull_request_review). Looked up when omitted: the caller's one PENDING review on the pull request. _(minimum=1)_ |
| `path` | string | ✅ | File path relative to the repository root. |
| `body` | string | ✅ |  _(minLength=1)_ |
| `subject_type` | string (enum) |  | LINE (default; needs `line`) or FILE for a whole-file comment. Values: `LINE`, `FILE`. |
| `line` | integer |  | Line in the diff the comment applies to (the last line of a range). _(minimum=1)_ |
| `side` | string (enum) |  |  Values: `LEFT`, `RIGHT`. |
| `start_line` | integer |  |  _(minimum=1)_ |
| `start_side` | string (enum) |  |  Values: `LEFT`, `RIGHT`. |

## add_discussion_comment

Comment on a discussion (GraphQL `addDiscussionComment`): a new top-level comment, or a reply when `reply_to_id` names a top-level comment (Discussions nest one level; replying to a reply is refused).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `discussion_number` | integer | ✅ |  _(minimum=1)_ |
| `body` | string | ✅ |  _(minLength=1)_ |
| `reply_to_id` | string |  | Node id of the top-level comment to reply to. _(minLength=1)_ |

## add_issue_comment

POST /repos/{owner}/{repo}/issues/{issue_number}/comments: comment on an issue or on a pull request's conversation (pass the PR number).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `body` | string | ✅ |  _(minLength=1)_ |

## add_sub_issue

POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues: make an existing issue a sub-issue of `issue_number`. An issue has one parent: pass `replace_parent: true` to move it from another.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `sub_issue_id` | integer | ✅ | The sub-issue's `id` (the numeric id on the issue object, not its number). _(minimum=1)_ |
| `replace_parent` | boolean |  |  |

## compare_commits

GET /repos/{owner}/{repo}/compare/{base}...{head}: how `head` differs from `base` (`status`, `ahead_by`, `behind_by`), one page of the commits between them, and the files changed with their patches. Pass `base` and `head` as separate arguments, not GitHub REST's single `basehead` path parameter. Both are branches, tags, or SHAs; `head` may be `owner:branch` for a fork.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `base` | string | ✅ | Base branch, tag, or commit SHA. |
| `head` | string | ✅ | Head branch, tag, or commit SHA. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## create_branch

POST /repos/{owner}/{repo}/git/refs: create a branch at `sha`, at the head of `from_branch`, or at the head of the default branch. GitHub answers 422 when the branch already exists.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `branch` | string | ✅ | Name for the new branch. _(minLength=1)_ |
| `from_branch` | string |  | Branch to start from (default branch when omitted). _(minLength=1)_ |
| `sha` | string |  | Exact commit to start from; overrides from_branch. |

## create_issue

POST /repos/{owner}/{repo}/issues: open an issue.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `title` | string | ✅ |  _(minLength=1)_ |
| `body` | string |  |  |
| `labels` | string[] |  |  _(maxItems=20)_ |
| `assignees` | string[] |  |  _(maxItems=10)_ |
| `milestone` | integer |  |  _(minimum=1)_ |

## create_label

POST /repos/{owner}/{repo}/labels: create a label. GitHub answers 422 `already_exists` when the name is taken.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `name` | string | ✅ | Label name (case-insensitive). _(minLength=1)_ |
| `color` | string |  | Random when omitted. _(pattern=^[0-9a-fA-F]{6}$)_ |
| `description` | string |  |  _(maxLength=100)_ |

## create_pull_request

POST /repos/{owner}/{repo}/pulls: open a pull request from an existing branch. `head` is the branch with the changes (`user:branch` for a fork), `base` the target branch.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `title` | string | ✅ |  _(minLength=1)_ |
| `head` | string | ✅ |  _(minLength=1)_ |
| `base` | string | ✅ |  _(minLength=1)_ |
| `body` | string |  | Markdown description. |
| `draft` | boolean |  |  |
| `maintainer_can_modify` | boolean |  |  |

## create_pull_request_review

POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews: approve, request changes, or comment, optionally with inline comments on specific files and lines (each needs `path` and `line`, or a legacy `position`). Omit `event` to leave the review PENDING (unsubmitted): then add comments with add_comment_to_pending_review and publish it with submit_pending_pull_request_review.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `event` | string (enum) |  | Submit as this; omitted = create a pending review. Values: `APPROVE`, `REQUEST_CHANGES`, `COMMENT`. |
| `body` | string |  | Review summary; required for REQUEST_CHANGES and COMMENT. |
| `commit_id` | string |  | Head SHA the review applies to; defaults to the current head. |
| `comments` | object[] |  |  _(maxItems=50)_ |
| `comments[].path` | string | ✅ | File path relative to the repository root. |
| `comments[].body` | string | ✅ |  _(minLength=1)_ |
| `comments[].line` | integer |  | Line in the diff the comment applies to (the last line of a range). _(minimum=1)_ |
| `comments[].side` | string (enum) |  |  Values: `LEFT`, `RIGHT`. |
| `comments[].start_line` | integer |  |  _(minimum=1)_ |
| `comments[].start_side` | string (enum) |  |  Values: `LEFT`, `RIGHT`. |
| `comments[].position` | integer |  | Legacy diff position; prefer line/side. _(minimum=1)_ |

## delete_discussion_comment

Delete a discussion comment (GraphQL `deleteDiscussionComment`). Irreversible; confirm with the user when not explicitly asked.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `comment_id` | string | ✅ | The comment's node id (`id`, e.g. DC_kwDO...), from get_discussion_comments. _(minLength=1)_ |

## delete_label

DELETE /repos/{owner}/{repo}/labels/{name}: delete a label from the repository, removing it from every issue and pull request that carries it. Irreversible; confirm with the user when not explicitly asked. Always call `list_labels` first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `name` | string | ✅ | Label name (case-insensitive). _(minLength=1)_ |

## delete_pending_pull_request_review

DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}: discard the caller's pending review and every comment queued on it. Only a PENDING review can be deleted; submitted reviews stay.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `review_id` | integer |  | The pending review's id (from create_pull_request_review). Looked up when omitted: the caller's one PENDING review on the pull request. _(minimum=1)_ |

## get_branch

GET /repos/{owner}/{repo}/branches/{branch}: one branch with its head commit and protection summary.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `branch` | string | ✅ | Branch name (may contain `/`). |

## get_commit

GET /repos/{owner}/{repo}/commits/{ref}: one commit with its stats and the files it touched (each with a `patch`), by SHA, branch, or tag.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `ref` | string | ✅ | Commit SHA, branch name, or tag name. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## get_commit_combined_status

GET /repos/{owner}/{repo}/commits/{ref}/status: the combined commit status (legacy status API) for a ref, e.g. a pull request's head SHA.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `ref` | string | ✅ | Commit SHA, branch name, or tag name. |

## get_discussion

One discussion by number (GraphQL `repository.discussion`): title, body, category, labels, the accepted answer if any, and counts.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `discussion_number` | integer | ✅ |  _(minimum=1)_ |

## get_discussion_comments

One page of a discussion's top-level comments (GraphQL `discussion.comments`), each with `isAnswer`; `include_replies` nests up to 100 replies under each (Discussions nest one level).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `discussion_number` | integer | ✅ |  _(minimum=1)_ |
| `include_replies` | boolean |  |  |
| `first` | integer |  | Page size (default 30, max 100). _(minimum=1, maximum=100)_ |
| `after` | string |  | `pageInfo.endCursor` from the previous page. |

## get_file_contents

GET /repos/{owner}/{repo}/contents/{path} with the raw media type: the file's bytes as text (not the base64 JSON envelope). For a directory GitHub answers with the JSON listing instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `path` | string | ✅ | Path within the repository. |
| `ref` | string |  | Branch, tag, or commit SHA (default branch when omitted). |

## get_git_tree

GET /repos/{owner}/{repo}/git/trees/{tree_sha}: a tree object. `tree_sha` may be a branch or tag name, or a commit or tree SHA; pass `recursive: true` to list the whole subtree in one call (GitHub truncates very large trees and says so with `truncated: true`).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `tree_sha` | string | ✅ | Tree SHA, commit SHA, branch, or tag. |
| `recursive` | boolean |  |  |

## get_issue

GET /repos/{owner}/{repo}/issues/{issue_number}: the issue object.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |

## get_issue_comment

GET /repos/{owner}/{repo}/issues/comments/{comment_id}: one issue or pull request conversation comment by id (a comment's `id`).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `comment_id` | integer | ✅ | Comment id. _(minimum=1)_ |

## get_job

GET /repos/{owner}/{repo}/actions/jobs/{job_id}: one job of a workflow run with its steps (status, conclusion, timings) and runner details.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `job_id` | integer | ✅ | Job id from list_workflow_run_jobs. _(minimum=1)_ |

## get_job_logs

Plain-text GitHub Actions logs. Provide `job_id` (preferred) for GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs, or `run_id` to get the logs of that workflow run's failed jobs (conclusion failure or timed_out, latest attempt, at most 3), each under a header naming the job; a run with no failed jobs answers its job list instead. Whole logs past ~50 MiB cannot be fetched; pass `tail_bytes` to get only the end of each log, where a failure usually is (with `run_id` it defaults to the last 64 KiB per job). Expired logs answer 410.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `job_id` | integer |  | Job id from list_workflow_run_jobs. Give this or run_id, not both. _(minimum=1)_ |
| `run_id` | integer |  | Workflow run id; returns the logs of the run's failed jobs. _(minimum=1)_ |
| `tail_bytes` | integer |  | Return only the last N bytes of each log. _(minimum=1)_ |

## get_label

GET /repos/{owner}/{repo}/labels/{name}: one label. Always call `list_labels` first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `name` | string | ✅ | Label name (case-insensitive). _(minLength=1)_ |

## get_latest_release

GET /repos/{owner}/{repo}/releases/latest: the most recent non-prerelease, non-draft release. Always call `list_releases` first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |

## get_me

GET /user for every GitHub account connected to this Cursor account, as a JSON array of GitHub user objects. Repository tools act as whichever of these can see the repository.

_No arguments._

## get_pull_request

GET /repos/{owner}/{repo}/pulls/{pull_number}: the pull request object (body, head/base, mergeability, change counts).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |

## get_pull_request_diff

GET /repos/{owner}/{repo}/pulls/{pull_number} with the diff media type: the pull request's unified diff as text. GitHub answers 406 when the diff is too large to render; list the files instead.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |

## get_release_by_tag

GET /repos/{owner}/{repo}/releases/tags/{tag}: the release published for a tag. Always call `list_releases` first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `tag` | string | ✅ | Tag name, e.g. v1.2.0. |

## get_repository

GET /repos/{owner}/{repo}: the repository object.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |

## get_tag

One tag by name: GET /repos/{owner}/{repo}/git/ref/tags/{tag}, and when it is an annotated tag, GET /git/tags/{sha} for the tag object (tagger, message, and the commit it points at). The reply is `{ref, tag}`; `tag` is null for a lightweight tag, whose `ref.object` is the commit itself.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `tag` | string | ✅ | Tag name, e.g. v1.2.0. |

## get_workflow

GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}: one workflow object (id, name, path, state, badge URL).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `workflow_id` | integer \| string | ✅ | Numeric workflow id or the workflow file name, e.g. ci.yml. |

## get_workflow_run

GET /repos/{owner}/{repo}/actions/runs/{run_id}: the workflow run object.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `run_id` | integer | ✅ | Workflow run id. _(minimum=1)_ |

## list_branches

GET /repos/{owner}/{repo}/branches: one page of branches.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `protected` | boolean |  | Only protected (true) or only unprotected (false) branches. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_check_runs_for_ref

GET /repos/{owner}/{repo}/commits/{ref}/check-runs: one page of check runs (GitHub Actions and other Checks API apps) for a ref.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `ref` | string | ✅ | Commit SHA, branch name, or tag name. |
| `check_name` | string |  |  |
| `status` | string (enum) |  |  Values: `queued`, `in_progress`, `completed`. |
| `filter` | string (enum) |  |  Values: `latest`, `all`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_commits

GET /repos/{owner}/{repo}/commits: one page of commits, optionally from a branch or SHA, touching a path, or by author or date range.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `sha` | string |  | Branch name or commit SHA to start from (default branch when omitted). |
| `path` | string |  | Only commits touching this path. |
| `author` | string |  | GitHub login or email address. |
| `since` | string |  | ISO 8601 timestamp. |
| `until` | string |  | ISO 8601 timestamp. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_discussion_categories

A repository's discussion categories (GraphQL `repository.discussionCategories`), each with its `id` for list_discussions and whether it is answerable (Q&A).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |

## list_discussions

One page of a repository's discussions (GraphQL `repository.discussions`), optionally within one category (`category_id` from list_discussion_categories) and ordered by creation or last update.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `category_id` | string |  |  |
| `order_by` | string (enum) |  |  Values: `CREATED_AT`, `UPDATED_AT`. |
| `direction` | string (enum) |  | Default DESC. Values: `ASC`, `DESC`. |
| `first` | integer |  | Page size (default 30, max 100). _(minimum=1, maximum=100)_ |
| `after` | string |  | `pageInfo.endCursor` from the previous page. |

## list_issue_comments

GET /repos/{owner}/{repo}/issues/{issue_number}/comments: one page of an issue's comments.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `since` | string |  | ISO 8601 timestamp. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_issues

GET /repos/{owner}/{repo}/issues: one page of issues. GitHub includes pull requests here (they carry a `pull_request` key).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `state` | string (enum) |  | Default open. Values: `open`, `closed`, `all`. |
| `labels` | string |  | Comma-separated label names. |
| `assignee` | string |  | Login, `none`, or `*` for any assignee. |
| `creator` | string |  |  |
| `mentioned` | string |  |  |
| `sort` | string (enum) |  |  Values: `created`, `updated`, `comments`. |
| `direction` | string (enum) |  |  Values: `asc`, `desc`. |
| `since` | string |  | ISO 8601 timestamp. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_labels

GET /repos/{owner}/{repo}/labels: one page of the repository's labels. Pass `issue_number` for GET .../issues/{issue_number}/labels, the labels on one issue or pull request.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer |  |  _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_my_repositories

GET /user/repos for every GitHub account connected to this Cursor account: one page of the repositories each account can access, as a JSON array holding one array of repository objects per account (in get_me order). Each array holds up to `per_page` repositories (default 30, max 100); a full one may mean that account has more, so request the next `page` before concluding a repository is not there. `sort: pushed` lists recently pushed ones first. Use it to find a repository's owner/name before calling a repository tool.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `affiliation` | string |  | Comma-separated owner, collaborator, organization_member (GitHub's default is all three). |
| `visibility` | string (enum) |  |  Values: `all`, `public`, `private`. |
| `sort` | string (enum) |  |  Values: `created`, `updated`, `pushed`, `full_name`. |
| `direction` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_request_comments

GET /repos/{owner}/{repo}/issues/{pull_number}/comments: one page of the pull request's conversation comments (not review comments).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_request_commits

GET /repos/{owner}/{repo}/pulls/{pull_number}/commits: one page of the pull request's commits, oldest first (GitHub returns at most 250).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_request_files

GET /repos/{owner}/{repo}/pulls/{pull_number}/files: one page of the files a pull request changes, each with its patch.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_request_review_comments

GET /repos/{owner}/{repo}/pulls/{pull_number}/comments: one page of inline review comments (each with path, line, and diff hunk).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `sort` | string (enum) |  |  Values: `created`, `updated`. |
| `direction` | string (enum) |  |  Values: `asc`, `desc`. |
| `since` | string |  | ISO 8601 timestamp. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_request_reviews

GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews: one page of reviews (state APPROVED, CHANGES_REQUESTED, COMMENTED, ...).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_pull_requests

GET /repos/{owner}/{repo}/pulls: one page of pull requests.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `state` | string (enum) |  | Default open. Values: `open`, `closed`, `all`. |
| `head` | string |  | Filter by head as `user:ref-name` or `org:ref-name`. |
| `base` | string |  | Filter by base branch name. |
| `sort` | string (enum) |  |  Values: `created`, `updated`, `popularity`, `long-running`. |
| `direction` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_releases

GET /repos/{owner}/{repo}/releases: one page of releases (drafts and prereleases included), newest first, each with its assets.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_repository_collaborators

GET /repos/{owner}/{repo}/collaborators: one page of the users with access to the repository, each with its `permissions` and `role_name`. Organization members with access through teams count unless `affiliation` narrows it.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `affiliation` | string (enum) |  | Default all. Values: `outside`, `direct`, `all`. |
| `permission` | string (enum) |  | Only collaborators with at least this permission. Values: `pull`, `triage`, `push`, `maintain`, `admin`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_sub_issues

GET /repos/{owner}/{repo}/issues/{issue_number}/sub_issues: one page of an issue's sub-issues, in priority order.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_tags

GET /repos/{owner}/{repo}/tags: one page of tags, newest first, each with the commit it points at.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_workflow_run_jobs

GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs: one page of the run's jobs with their steps (status, conclusion, timings).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `run_id` | integer | ✅ | Workflow run id. _(minimum=1)_ |
| `filter` | string (enum) |  |  Values: `latest`, `all`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_workflow_runs

GET /repos/{owner}/{repo}/actions/runs, or /actions/workflows/{workflow_id}/runs when `workflow_id` is given: one page of workflow runs, newest first, with GitHub's run filters.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `workflow_id` | integer \| string |  | Workflow id or file name (ci.yml); all workflows when omitted. |
| `actor` | string |  | Login of the user who triggered the run. |
| `branch` | string |  |  |
| `event` | string |  | Trigger event, e.g. push, pull_request. |
| `status` | string (enum) |  |  Values: `completed`, `action_required`, `cancelled`, `failure`, `neutral`, `skipped`, `stale`, `success`, `timed_out`, `in_progress`, `queued`, `requested`, `waiting`, `pending`. |
| `created` | string |  | Date range in GitHub search syntax, e.g. >=2026-01-01. |
| `head_sha` | string |  |  |
| `exclude_pull_requests` | boolean |  |  |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## list_workflows

GET /repos/{owner}/{repo}/actions/workflows: one page of the repository's workflows (id, name, path, state).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## mark_discussion_comment_as_answer

Mark (`answer: true`) or unmark a comment as the accepted answer of a Q&A discussion (GraphQL `markDiscussionCommentAsAnswer` / `unmarkDiscussionCommentAsAnswer`).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `comment_id` | string | ✅ | The comment's node id (`id`, e.g. DC_kwDO...), from get_discussion_comments. _(minLength=1)_ |
| `answer` | boolean | ✅ | true marks, false unmarks. |

## merge_pull_request

PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge. Irreversible: check the pull request's mergeable state and its checks first, and confirm with the user when the merge was not explicitly requested. GitHub answers 405 when the PR is not mergeable and 409 when the head SHA does not match.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `merge_method` | string (enum) |  |  Values: `merge`, `squash`, `rebase`. |
| `commit_title` | string |  |  |
| `commit_message` | string |  |  |
| `sha` | string |  | Head SHA the merge must apply to; refused if the head moved. |

## remove_sub_issue

DELETE /repos/{owner}/{repo}/issues/{issue_number}/sub_issue: detach a sub-issue from its parent (the issue itself is kept).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `sub_issue_id` | integer | ✅ | The sub-issue's `id` (the numeric id on the issue object, not its number). _(minimum=1)_ |

## reply_to_pull_request_review_comment

POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies: reply in an existing review-comment thread.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `comment_id` | integer | ✅ | Id from list_pull_request_review_comments. _(minimum=1)_ |
| `body` | string | ✅ |  _(minLength=1)_ |

## reprioritize_sub_issue

PATCH /repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority: move a sub-issue within its parent's list, placing it after `after_id` or before `before_id` (pass exactly one).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `sub_issue_id` | integer | ✅ | The sub-issue's `id` (the numeric id on the issue object, not its number). _(minimum=1)_ |
| `after_id` | integer |  |  _(minimum=1)_ |
| `before_id` | integer |  |  _(minimum=1)_ |

## search_code

GET /search/code, GitHub code-search syntax (e.g. "repo:owner/name path:src language:ts <terms>"). Without `repo:owner/name` in `q` it searches all public code on GitHub plus the private repositories the connected accounts can see; put `repo:owner/name` in `q` to search one repository. GitHub indexes only the default branch. Results merge across accounts.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub code-search query. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_commits

GET /search/commits with GitHub commit-search syntax (e.g. "repo:owner/name fix login author:octocat"). Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub search query syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string |  | Sort field; best match when omitted. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_issues

GET /search/issues restricted to issues (`is:issue` is added to the query), e.g. "repo:owner/name is:open label:bug". Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub search query syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string |  | Sort field; best match when omitted. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_orgs

GET /search/users restricted to organizations (`type:org` is added), e.g. "acme", "location:california created:>=2025-01-01". Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub user-search syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string (enum) |  |  Values: `followers`, `repositories`, `joined`. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_pull_requests

GET /search/issues restricted to pull requests (`is:pr` is added to the query), e.g. "repo:owner/name is:open review-requested:@me". Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub search query syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string |  | Sort field; best match when omitted. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_repositories

GET /search/repositories with GitHub repository-search syntax (e.g. "user:octocat language:ts", "org:acme topic:cli"). Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub search query syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string |  | Sort field; best match when omitted. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## search_users

GET /search/users restricted to user accounts (`type:user` is added), e.g. "octocat", "fullname:Jane location:berlin", "followers:>100". Runs as every connected account and merges the envelopes (items verbatim, deduplicated).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `q` | string | ✅ | GitHub user-search syntax. A query can mix two kinds of terms: - Qualifiers such as `repo:owner/name`, `is:open`, `label:bug`, `author:octocat`, separated by spaces. Every qualifier must match: `author:octocat repo:owner/name` means items by `octocat` in `owner/name`. Exclude with `-`, e.g. `-label:wontfix`. AND / OR / NOT never apply to qualifiers; for `repo:a/b OR repo:c/d`, run one search per repo. - Plain text terms, which may be joined with AND / OR / NOT (at most five per query), e.g. `repo:owner/name crash OR panic`. |
| `sort` | string (enum) |  |  Values: `followers`, `repositories`, `joined`. |
| `order` | string (enum) |  |  Values: `asc`, `desc`. |
| `per_page` | integer |  | Results per page (GitHub's default is 30, max 100). _(minimum=1, maximum=100)_ |
| `page` | integer |  | 1-based page number. _(minimum=1)_ |

## set_pull_request_draft

Mark a pull request ready for review (`draft: false`) or convert it back to a draft (`draft: true`). GitHub exposes this only through GraphQL (markPullRequestReadyForReview / convertPullRequestToDraft), so the reply is that mutation's `pullRequest` object, not the REST one. A pull request already in the requested state is returned as is.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `draft` | boolean | ✅ | true = convert to draft; false = ready. |

## submit_pending_pull_request_review

POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events: submit the caller's pending review as APPROVE, REQUEST_CHANGES, or COMMENT, publishing every comment added to it. `body` is the review summary (required by GitHub for REQUEST_CHANGES and COMMENT when the pending review has no body).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `review_id` | integer |  | The pending review's id (from create_pull_request_review). Looked up when omitted: the caller's one PENDING review on the pull request. _(minimum=1)_ |
| `event` | string (enum) | ✅ |  Values: `APPROVE`, `REQUEST_CHANGES`, `COMMENT`. |
| `body` | string |  |  |

## update_discussion_comment

Edit a discussion comment's body (GraphQL `updateDiscussionComment`).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `comment_id` | string | ✅ | The comment's node id (`id`, e.g. DC_kwDO...), from get_discussion_comments. _(minLength=1)_ |
| `body` | string | ✅ |  _(minLength=1)_ |

## update_issue

PATCH /repos/{owner}/{repo}/issues/{issue_number}: edit title, body, labels, assignees, or state (with `state_reason`). `labels` and `assignees` replace the existing sets.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `issue_number` | integer | ✅ | Issue number. _(minimum=1)_ |
| `title` | string |  |  |
| `body` | string |  |  |
| `state` | string (enum) |  |  Values: `open`, `closed`. |
| `state_reason` | string (enum) |  |  Values: `completed`, `not_planned`, `reopened`. |
| `labels` | string[] |  |  _(maxItems=20)_ |
| `assignees` | string[] |  |  _(maxItems=10)_ |
| `milestone` | integer \| null |  |  |

## update_label

PATCH /repos/{owner}/{repo}/labels/{name}: rename (`new_name`), recolor, or redescribe a label; issues carrying it follow. Always call `list_labels` first.

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `name` | string | ✅ | Label name (case-insensitive). _(minLength=1)_ |
| `new_name` | string |  |  _(minLength=1)_ |
| `color` | string |  | Six-digit hex color without the leading #, e.g. f29513. _(pattern=^[0-9a-fA-F]{6}$)_ |
| `description` | string |  |  _(maxLength=100)_ |

## update_pull_request

PATCH /repos/{owner}/{repo}/pulls/{pull_number}: change title, body, base branch, or state (open/closed).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `title` | string |  |  |
| `body` | string |  |  |
| `base` | string |  |  |
| `state` | string (enum) |  |  Values: `open`, `closed`. |
| `maintainer_can_modify` | boolean |  |  |

## update_pull_request_branch

PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch: bring the head branch up to date with its base (GitHub's "Update branch"). Asynchronous on GitHub's side (202).

| Arg | Type | Req | Description |
|---|---|:-:|---|
| `owner` | string | ✅ | Repository owner (user or org login). |
| `repo` | string | ✅ | Repository name. |
| `pull_number` | integer | ✅ | Pull request number. _(minimum=1)_ |
| `expected_head_sha` | string |  | Refuse if the head has moved past this SHA. |
