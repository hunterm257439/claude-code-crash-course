# HookHub MVP Specification

## Overview

HookHub is a community-driven discovery platform for open-source Claude Code hooks. It provides a curated, browsable catalog where developers can find, evaluate, and link to hook implementations hosted on GitHub.

### What Are Claude Code Hooks?

Claude Code hooks are shell commands that execute automatically at specific lifecycle points during a Claude Code session. They enable developers to customize and extend Claude Code's behavior — from validating tool usage and filtering file access to sending notifications and orchestrating sub-agents.

For full documentation, see the [Claude Code Hooks Guide](https://code.claude.com/docs/en/hooks-guide).

## Goals (MVP)

- Display open-source hooks from GitHub repositories in a browsable grid
- Allow visual scanning by category, language, and hook type
- Provide direct links to source repositories
- Highlight featured/popular hooks in a dedicated section
- Deliver a polished, responsive single-page experience

### Out of Scope

- User authentication or accounts
- Hook submission forms
- API backend (data is static JSON)
- Comments, ratings, or reviews
- Server-side search or filtering
- Hook installation or execution

## Data Model

Based on `src/types/hook.ts`:

```typescript
interface Hook {
  id: string;
  name: string;
  category: HookCategory;
  description: string;
  githubUrl: string;
  author: string;
  language: string;
  hookTypes: HookType[];
  stars?: number;
  lastUpdated?: Date;
  featured?: boolean;
}
```

### Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `string` | yes | Unique identifier (kebab-case) |
| `name` | `string` | yes | Human-readable display name |
| `category` | `HookCategory` | yes | One of 8 categories (see below) |
| `description` | `string` | yes | What the hook does (1-2 sentences) |
| `githubUrl` | `string` | yes | Link to the source repository |
| `author` | `string` | yes | GitHub username or organization |
| `language` | `string` | yes | Primary language (Python, JavaScript, TypeScript, Go, PHP, etc.) |
| `hookTypes` | `HookType[]` | yes | Which lifecycle events the hook uses |
| `stars` | `number` | no | GitHub star count |
| `lastUpdated` | `Date` | no | Last commit date |
| `featured` | `boolean` | no | If `true`, displayed in the Featured section |

### Hook Categories (8)

| Enum Key | Display Label |
|----------|---------------|
| `MONITORING` | Monitoring & Observability |
| `SECURITY` | Security & Validation |
| `WORKFLOW` | Workflow Automation |
| `TESTING` | Testing & Quality |
| `INTEGRATION` | External Integration |
| `UTILITY` | Utilities & Helpers |
| `LEARNING` | Learning & Examples |
| `TEAM` | Team Collaboration |

### Hook Lifecycle Events (8 implemented)

| Enum Key | Event Name | Description |
|----------|------------|-------------|
| `PRE_TOOL_USE` | PreToolUse | Before a tool is invoked |
| `POST_TOOL_USE` | PostToolUse | After a tool completes |
| `USER_PROMPT_SUBMIT` | UserPromptSubmit | When the user submits a prompt |
| `NOTIFICATION` | Notification | When Claude sends a notification |
| `STOP` | Stop | When Claude stops generating |
| `SUBAGENT_START` | SubagentStart | When a sub-agent is spawned |
| `SUBAGENT_STOP` | SubagentStop | When a sub-agent finishes |
| `SUBAGENT_STREAM` | SubagentStream | Streaming output from a sub-agent |

## Page Layout

HookHub is a single-page application with five vertical sections rendered top-to-bottom:

### 1. Hero Section

Full-width landing area that communicates the product's value proposition.

- **Badge**: Pill-shaped label with pulsing indicator (e.g., "Community-Powered Automation")
- **Headline**: Multi-line heading with gradient-styled emphasis keyword
- **Description**: 1-2 sentence summary
- **CTA Buttons**: Primary (solid, arrow icon) and secondary (outlined, plus icon)
- **Stats Row**: 3 key metrics (hooks count, downloads, contributors)
- **Visual Element**: Animated illustration (desktop only, hidden on mobile/tablet)

See `specs/hero.spec.md` for full hero component specification.

### 2. Sticky Header

Fixed-position navigation bar that persists during scroll.

- **Logo**: Animated hook icon + "HookHub" text
- **Search Input**: Full-text search field with icon, rounded corners, focus ring
- **GitHub Link**: Icon link to GitHub

**Behavior**: Uses `backdrop-blur-sm` for semi-transparent background. Sticks to top with `sticky top-0 z-50`.

### 3. Featured Hooks Grid

Curated selection of highlighted hooks (`featured: true`).

- **Section Header**: Vertical accent bar + "Featured" label
- **Grid**: 1-column (mobile) / 2-column (tablet) / 3-column (desktop)
- **Cards**: Each rendered as a `HookCard` component
- **Animations**: Cards animate in with `fade-in-up` and staggered delays
- **Condition**: Section is hidden if no featured hooks exist

### 4. All Hooks Grid

Complete listing of non-featured hooks.

- **Section Header**: Vertical accent bar (muted) + "All Hooks" label
- **Grid**: Same responsive column layout as Featured
- **Cards**: Each rendered as a `HookCard` component
- **Animations**: Staggered `fade-in-up` with incremental delays (100ms apart)

### 5. Footer

Anthropic-branded footer with social links and navigation.

## HookCard Component

Each hook is displayed as a card (`src/components/HookCard.tsx`) containing:

1. **Header Row**
   - Hook name (semibold, left-aligned)
   - Featured badge (if applicable): star icon + "FEATURED" label in primary color

2. **Description**
   - Muted text, `line-clamp-2` truncation
   - Relaxed line-height for readability

3. **Metadata Row**
   - **Category badge**: Color-coded pill (each category has a unique background/text color pair)
   - **Language indicator**: Colored dot (language-specific color) + language name

4. **Hook Type Tags**
   - Small monospace badges listing each lifecycle event the hook uses
   - Subtle background, muted text

5. **Footer Row** (separated by top border)
   - Author name
   - Star count with star icon (if available)
   - GitHub link button with arrow icon

### Category Color Mapping

| Category | Background | Text |
|----------|-----------|------|
| Monitoring | `blue-500/10` | `blue-600` / `blue-400` (dark) |
| Security | `red-500/10` | `red-600` / `red-400` (dark) |
| Workflow | `emerald-500/10` | `emerald-600` / `emerald-400` (dark) |
| Testing | `amber-500/10` | `amber-600` / `amber-400` (dark) |
| Integration | `violet-500/10` | `violet-600` / `violet-400` (dark) |
| Utility | `slate-500/10` | `slate-600` / `slate-400` (dark) |
| Learning | `indigo-500/10` | `indigo-600` / `indigo-400` (dark) |
| Team | `pink-500/10` | `pink-600` / `pink-400` (dark) |

### Language Color Mapping

| Language | Color |
|----------|-------|
| Python | `#3776ab` |
| JavaScript | `#f7df1e` |
| TypeScript | `#3178c6` |
| PHP | `#777bb4` |
| Go | `#00add8` |

### Card Interactions

- **Hover**: Border shifts to `#d97757/40`, shadow appears, card translates up 1 unit
- **GitHub link hover**: Text color transitions to `#d97757`, arrow icon shifts right

## Styling & Theming

### Color Palette

| Token | Value | Usage |
|-------|-------|-------|
| Primary accent | `#d97757` | CTAs, featured badges, hover states, star icons |
| Primary dark | `#c4684a` | Hover/gradient endpoints |
| Primary light | `#e8956e` | Gradient midpoints |
| `--foreground` | CSS variable | Primary text color |
| `--background` | CSS variable | Page and card backgrounds |
| `--slate-light` | CSS variable | Muted/secondary text |
| `--border` | CSS variable | Borders and dividers |

### Dark Mode

Automatic via `prefers-color-scheme: dark`. All colors use CSS custom properties that adapt to the active color scheme.

### Typography

- **Poppins** (`--font-poppins`): Sans-serif, used for headings and UI text
- **Lora** (`--font-lora`): Serif, available for accent text
- Loaded via `next/font/google` in `layout.tsx`

### Animations

All animations are CSS-based (defined in `globals.css`):

- `animate-fade-in` / `animate-fade-in-up` — Entry animations
- `animate-slide-in-left` — Section header entrance
- `animate-float` — Logo icon subtle movement
- Stagger classes (`.stagger-1` through `.stagger-6`) — Sequential animation delays

### Responsive Breakpoints

| Breakpoint | Grid Columns | Notes |
|------------|-------------|-------|
| Mobile (`<768px`) | 1 column | Hero visual hidden |
| Tablet (`768px–1023px`) | 2 columns | Hero visual hidden |
| Desktop (`≥1024px`) | 3 columns | Full layout |

## Data Source

Hook data is loaded from a static JSON file at `src/data/hooks.json`. No API calls are made.

```
src/data/hooks.json → imported directly into page.tsx → rendered as HookCard[]
```

- Hooks are curated and added manually to the JSON file
- Featured hooks are filtered by `hook.featured === true`
- Non-featured hooks are displayed in the "All Hooks" section

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Framework | Next.js (App Router) | 15 |
| UI Library | React | 19 |
| Language | TypeScript | 5 |
| Styling | Tailwind CSS | 4 |
| Fonts | `next/font/google` | — |
| Package Manager | npm | — |

## File Structure

```
hookhub/src/
├── app/
│   ├── layout.tsx          # Root layout, font setup, metadata
│   ├── page.tsx            # Home page (all sections)
│   └── globals.css         # Design tokens, animations, dark mode
├── components/
│   ├── HookCard.tsx        # Hook display card
│   ├── Footer.tsx          # Anthropic-branded footer
│   └── heros/             # Hero component variations
│       ├── Hero.tsx
│       ├── HeroTerminal.tsx
│       ├── HeroCentered.tsx
│       ├── HeroMinimal.tsx
│       ├── HeroGradientMesh.tsx
│       ├── HeroParticles.tsx
│       └── HeroWaveform.tsx
├── types/
│   └── hook.ts             # Hook, HookCategory, HookType types
└── data/
    └── hooks.json          # Static hook data
```
