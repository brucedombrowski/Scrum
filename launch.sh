#!/bin/bash
set -euo pipefail

# Scrum Framework for Claude Agents — Launch Script
# Usage: ./launch.sh <target-repo-path> [--role <role>] [--no-labels] [--no-launch]
#
# Copies the Scrum framework into a target project and optionally launches Claude Code.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET=""
ROLE=""
CREATE_LABELS=true
LAUNCH_CLAUDE=true

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --role)
      ROLE="$2"
      shift 2
      ;;
    --no-labels)
      CREATE_LABELS=false
      shift
      ;;
    --no-launch)
      LAUNCH_CLAUDE=false
      shift
      ;;
    --help|-h)
      echo "Scrum Framework for Claude Agents — Launch Script"
      echo ""
      echo "Usage: ./launch.sh <target-repo-path> [options]"
      echo ""
      echo "Options:"
      echo "  --role <role>    Set agent role (scrum-master, developer, qa, docs)"
      echo "  --no-labels      Skip creating GitHub labels"
      echo "  --no-launch      Install framework without launching Claude Code"
      echo "  --help, -h       Show this help message"
      echo ""
      echo "Examples:"
      echo "  ./launch.sh ~/my-project"
      echo "  ./launch.sh ~/my-project --role developer"
      echo "  ./launch.sh ~/my-project --no-launch"
      exit 0
      ;;
    *)
      TARGET="$1"
      shift
      ;;
  esac
done

# Validate target
if [[ -z "$TARGET" ]]; then
  echo "Error: No target repository path provided."
  echo "Usage: ./launch.sh <target-repo-path> [--role <role>] [--no-labels] [--no-launch]"
  exit 1
fi

TARGET="$(cd "$TARGET" 2>/dev/null && pwd)" || {
  echo "Error: Target directory '$TARGET' does not exist."
  exit 1
}

# Verify target is a git repo
if [[ ! -d "$TARGET/.git" ]]; then
  echo "Error: '$TARGET' is not a git repository."
  echo "Initialize it with: cd '$TARGET' && git init"
  exit 1
fi

echo "=== Scrum Framework for Claude Agents ==="
echo "Target: $TARGET"
echo ""

# Step 1: Copy slash commands
echo "[1/5] Copying slash commands..."
mkdir -p "$TARGET/.claude/commands"
cp -r "$SCRIPT_DIR/.claude/commands/"* "$TARGET/.claude/commands/"
echo "  Copied $(ls "$SCRIPT_DIR/.claude/commands/" | wc -l | tr -d ' ') slash commands"

# Step 2: Merge settings
echo "[2/5] Setting up Claude permissions..."
if [[ -f "$TARGET/.claude/settings.json" ]]; then
  echo "  Existing settings.json found — please merge manually:"
  echo "  Source: $SCRIPT_DIR/.claude/settings.json"
  echo "  Target: $TARGET/.claude/settings.json"
else
  cp "$SCRIPT_DIR/.claude/settings.json" "$TARGET/.claude/settings.json"
  echo "  Created .claude/settings.json"
fi

# Step 3: Copy GitHub templates
echo "[3/5] Copying GitHub templates..."
mkdir -p "$TARGET/.github/ISSUE_TEMPLATE"
cp -r "$SCRIPT_DIR/.github/ISSUE_TEMPLATE/"* "$TARGET/.github/ISSUE_TEMPLATE/"
cp "$SCRIPT_DIR/.github/PULL_REQUEST_TEMPLATE.md" "$TARGET/.github/"
cp "$SCRIPT_DIR/.github/labeler.yml" "$TARGET/.github/"
cp "$SCRIPT_DIR/.github/release.yml" "$TARGET/.github/"
echo "  Copied issue templates, PR template, labeler, and release config"

# Step 4: Create labels
if [[ "$CREATE_LABELS" == true ]]; then
  echo "[4/5] Creating GitHub labels..."
  if command -v gh &>/dev/null && gh auth status &>/dev/null 2>&1; then
    cd "$TARGET"
    LABEL_COUNT=0
    while IFS= read -r line; do
      name=$(echo "$line" | jq -r '.name')
      color=$(echo "$line" | jq -r '.color')
      desc=$(echo "$line" | jq -r '.description')
      if gh label create "$name" --color "$color" --description "$desc" --force 2>/dev/null; then
        LABEL_COUNT=$((LABEL_COUNT + 1))
      fi
    done < <(jq -c '.[]' "$SCRIPT_DIR/templates/labels.json")
    echo "  Created/updated $LABEL_COUNT labels"
    cd "$SCRIPT_DIR"
  else
    echo "  Skipped — gh CLI not authenticated. Run labels manually:"
    echo "  cd $TARGET && cat $SCRIPT_DIR/templates/labels.json | jq -c '.[]' | while read line; do"
    echo "    gh label create \"\$(echo \$line | jq -r .name)\" --color \"\$(echo \$line | jq -r .color)\" --description \"\$(echo \$line | jq -r .description)\" --force"
    echo "  done"
  fi
else
  echo "[4/5] Skipping label creation (--no-labels)"
fi

# Step 5: Copy CLAUDE.md template (if no CLAUDE.md exists)
echo "[5/5] Setting up CLAUDE.md..."
if [[ -f "$TARGET/CLAUDE.md" ]]; then
  echo "  Existing CLAUDE.md found — not overwriting"
  echo "  Merge the Scrum framework instructions from:"
  echo "  $SCRIPT_DIR/templates/CLAUDE.md.template"
else
  cp "$SCRIPT_DIR/templates/CLAUDE.md.template" "$TARGET/CLAUDE.md"
  echo "  Created CLAUDE.md from template"
fi

echo ""
echo "=== Installation Complete ==="
echo ""
echo "Available slash commands:"
for cmd in "$TARGET/.claude/commands/"*.md; do
  basename "$cmd" .md | sed 's/^/  \//'
done
echo ""

# Launch Claude Code
if [[ "$LAUNCH_CLAUDE" == true ]]; then
  echo "Launching Claude Code..."
  cd "$TARGET"
  if [[ -n "$ROLE" ]]; then
    echo "Starting with role: $ROLE"
    echo "Run /assign-role $ROLE after Claude starts."
  fi
  echo ""
  exec claude
else
  echo "Framework installed. To start:"
  echo "  cd $TARGET"
  echo "  claude"
  if [[ -n "$ROLE" ]]; then
    echo "  /assign-role $ROLE"
  fi
  echo "  /sprintplanning"
fi
