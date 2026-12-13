import type { Metadata } from "next";
import { PolicyPage } from "../site-chrome";

export const metadata: Metadata = { title: "Release Notes" };

export default function ReleasesPage() {
  return (
    <PolicyPage
      eyebrow="Changelog"
      title="Release Notes"
      subtitle="Public Develoop release history"
    >
      <p className="release-tag">Plugin split</p>
      <h2>Develoop 0.1.5</h2>
      <p>
        All five development workflows keep their existing names. To continue
        using <code>writing-strategy</code> after upgrading, install the{" "}
        <a href="https://github.com/comfuture/agent-skills/tree/main/plugins/writing">
          Writing plugin
        </a>{" "}
        separately. In Claude Code, use <code>/writing:writing-strategy</code>.
      </p>
      <hr />
      <p className="release-tag">Workspace cleanup</p>
      <h2>Develoop 0.1.4</h2>
      <p>
        Use <code>workspace-cleanup</code> to audit temporary worktrees, files,
        processes and build output. The plan identifies which tasks still use
        each resource and what needs to be preserved before removal.
      </p>
      <ul>
        <li>Check hidden worktree dependencies and recover local-only commits.</li>
        <li>Identify active processes and shared Cargo output before cleanup.</li>
        <li>Recheck each planned scratch file before removing it on retry.</li>
      </ul>
      <hr />
      <p className="release-tag">Behavior-preserving state cleanup</p>
      <h2>Develoop 0.1.3</h2>
      <p>
        Adds a cleanup step for implicit state machines across a repository or
        pull request, with regression evidence and clear implementation scope.
      </p>
      <ul>
        <li>
          Adds <code>cleanup-slops</code> to remove redundant state while
          preserving essential transitions, async ownership, and public contracts.
        </li>
        <li>
          Includes decision examples and validation for repository-wide and
          PR-scoped cleanup.
        </li>
        <li>
          Preserves category, capabilities, support links, starter prompts, and
          release notes in the OpenAI submission package.
        </li>
        <li>
          Clarifies that review evidence must be recorded before marking a draft
          ready, without repeating an existing ready transition.
        </li>
      </ul>
      <hr />
      <p className="release-tag">Head-aware bounded re-review</p>
      <h2>Develoop 0.1.2</h2>
      <p>
        This patch ties ready-triggered review passes to unchanged code and
        allows additional focused re-review only for concrete regression risk.
      </p>
      <ul>
        <li>
          Records the ready-transition time and full head OID before an implicit
          automated review starts.
        </li>
        <li>
          Accepts an unanchored ready-triggered thumbs-up only when its timing,
          unchanged head, complete pagination, and thread state prove that it
          applies to the current code.
        </li>
        <li>
          Avoids redundant review requests made solely to add a missing{" "}
          <code>Review head:</code> marker.
        </li>
        <li>
          Permits another focused re-review only when the preceding in-scope
          fix creates or exposes a concrete regression risk.
        </li>
        <li>
          Stops duplicate, reassurance-only, and scope-expanding review loops.
        </li>
      </ul>
      <hr />
      <p className="release-tag">Quota-safe automated review</p>
      <h2>Develoop 0.1.1</h2>
      <p>
        This patch makes automated review inspection observable, adaptive, and
        complete even when GitHub GraphQL quota or pagination is constrained.
      </p>
      <ul>
        <li>
          Reports per-query GraphQL cost, remaining quota, usage, and reset
          guidance while preserving a configurable reserve.
        </li>
        <li>
          Follows every review-classification cursor, including nested thread
          comments and complete check-context verification.
        </li>
        <li>
          Replaces fixed full-snapshot polling with adaptive backoff, periodic
          authoritative refreshes, and single-observer coordination.
        </li>
        <li>
          Fails closed on missing quota evidence, repeated cursors, partial
          data, unsafe observer locks, and execution-budget exhaustion.
        </li>
      </ul>
      <hr />
      <p className="release-tag">Initial multi-agent release</p>
      <h2>Develoop 0.1.0</h2>
      <p>
        The first Develoop release packages a continuous GitHub delivery loop
        for Codex, Claude Code, Antigravity, and standalone Agent Skills hosts.
      </p>
      <ul>
        <li>
          Renames <code>issue-creator</code> to the consistent{" "}
          <code>gh-create-issue</code> identifier.
        </li>
        <li>
          Packages issue creation, issue implementation, and bounded automated
          review resolution behind host-native adapters.
        </li>
        <li>
          Adds explicit capability mapping for GitHub integrations, CLI
          fallbacks, browser verification, delegation, and approvals.
        </li>
        <li>
          Keeps the separately licensed <code>writing-strategy</code> skill in
          the bundle without using it as Develoop&apos;s product focus.
        </li>
        <li>
          Adds public support, privacy, terms, and release information.
        </li>
      </ul>
      <p>
        Existing standalone users of <code>issue-creator</code> should update
        installation references and invocations to <code>gh-create-issue</code>.
      </p>
      <p>
        Release questions may be sent to{" "}
        <a href="mailto:comfuture@gmail.com">comfuture@gmail.com</a>.
      </p>
    </PolicyPage>
  );
}
