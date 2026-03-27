#!/usr/bin/env python3
"""
Claude Code Chat History Manager
Handles automatic logging, search, and RAG retrieval of chat interactions.
"""

import json
import sqlite3
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
import re

# Database location
HISTORY_DB = Path.home() / ".claude" / "chat-history.db"
HISTORY_DB.parent.mkdir(parents=True, exist_ok=True)

class ChatHistoryDB:
    def __init__(self, db_path: Path = HISTORY_DB):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize database schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                user_input TEXT NOT NULL,
                claude_output TEXT,
                model TEXT,
                context_file TEXT,
                context_project TEXT,
                context_line_number INTEGER,
                conversation_id TEXT,
                tool_calls TEXT,
                search_vector TEXT,
                metadata TEXT
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_timestamp
            ON chat_history(timestamp)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_context_file
            ON chat_history(context_file)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_conversation
            ON chat_history(conversation_id)
        """)

        conn.commit()
        conn.close()

    def log_interaction(
        self,
        user_input: str,
        claude_output: Optional[str] = None,
        model: str = "claude-haiku-4-5",
        context_file: Optional[str] = None,
        context_project: Optional[str] = None,
        context_line_number: Optional[int] = None,
        conversation_id: Optional[str] = None,
        tool_calls: Optional[List[str]] = None,
        metadata: Optional[Dict] = None
    ):
        """Log a chat interaction"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create search vector for RAG
        search_vector = f"{user_input} {claude_output or ''} {context_file or ''}".lower()

        cursor.execute("""
            INSERT INTO chat_history
            (user_input, claude_output, model, context_file, context_project,
             context_line_number, conversation_id, tool_calls, search_vector, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_input,
            claude_output,
            model,
            context_file,
            context_project,
            context_line_number,
            conversation_id,
            json.dumps(tool_calls) if tool_calls else None,
            search_vector,
            json.dumps(metadata) if metadata else None
        ))

        conn.commit()
        conn.close()

    def search(
        self,
        query: str,
        limit: int = 10,
        context_file: Optional[str] = None,
        context_project: Optional[str] = None,
        days_back: Optional[int] = None
    ) -> List[Dict]:
        """Search chat history with optional filters"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        sql = "SELECT * FROM chat_history WHERE 1=1"
        params = []

        # Full-text search on search_vector
        if query:
            sql += " AND search_vector LIKE ?"
            params.append(f"%{query.lower()}%")

        if context_file:
            sql += " AND context_file LIKE ?"
            params.append(f"%{context_file}%")

        if context_project:
            sql += " AND context_project = ?"
            params.append(context_project)

        if days_back:
            sql += " AND timestamp >= datetime('now', ? || ' days')"
            params.append(-days_back)

        sql += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)

        cursor.execute(sql, params)
        results = [dict(row) for row in cursor.fetchall()]
        conn.close()

        return results

    def rag_retrieve(
        self,
        query: str,
        context: Optional[str] = None,
        limit: int = 5
    ) -> Dict:
        """RAG retrieval: find relevant context from history"""
        # Search for relevant interactions
        results = self.search(query, limit=limit)

        context_items = []
        for result in results:
            item = {
                'timestamp': result['timestamp'],
                'input': result['user_input'],
                'output': result['claude_output'],
                'file': result['context_file'],
                'relevance': self._calculate_relevance(query, result)
            }
            context_items.append(item)

        return {
            'query': query,
            'context_file': context,
            'retrieved_items': context_items,
            'total_retrieved': len(context_items),
            'rag_context': self._format_rag_context(context_items)
        }

    def _calculate_relevance(self, query: str, result: Dict) -> float:
        """Calculate relevance score for RAG ranking"""
        query_terms = set(query.lower().split())
        search_text = result['search_vector'].lower()

        matched_terms = sum(1 for term in query_terms if term in search_text)
        relevance = matched_terms / len(query_terms) if query_terms else 0

        return relevance

    def _format_rag_context(self, items: List[Dict]) -> str:
        """Format retrieved items for RAG context"""
        if not items:
            return "No relevant history found."

        context = "# Retrieved Context from Chat History\n\n"
        for i, item in enumerate(items, 1):
            context += f"## Result {i} ({item['relevance']:.1%} relevance)\n"
            context += f"**When:** {item['timestamp']}\n"
            if item['file']:
                context += f"**File:** {item['file']}\n"
            context += f"**Question:** {item['input']}\n"
            context += f"**Answer:** {item['output']}\n\n"

        return context

    def get_stats(self) -> Dict:
        """Get database statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM chat_history")
        total_interactions = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(DISTINCT context_file) FROM chat_history WHERE context_file IS NOT NULL")
        unique_files = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(DISTINCT context_project) FROM chat_history WHERE context_project IS NOT NULL")
        unique_projects = cursor.fetchone()[0]

        cursor.execute("SELECT MIN(timestamp), MAX(timestamp) FROM chat_history")
        first_interaction, last_interaction = cursor.fetchone()

        conn.close()

        return {
            'total_interactions': total_interactions,
            'unique_files': unique_files,
            'unique_projects': unique_projects,
            'first_interaction': first_interaction,
            'last_interaction': last_interaction
        }


# CLI Commands
def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1]
    db = ChatHistoryDB()

    if command == "log":
        # Called by hooks
        user_input = sys.argv[2] if len(sys.argv) > 2 else ""
        claude_output = sys.argv[3] if len(sys.argv) > 3 else ""
        context_file = sys.argv[4] if len(sys.argv) > 4 else None
        context_project = sys.argv[5] if len(sys.argv) > 5 else None

        db.log_interaction(
            user_input=user_input,
            claude_output=claude_output,
            context_file=context_file,
            context_project=context_project
        )
        print(f"✓ Logged interaction")

    elif command == "search":
        query = sys.argv[2] if len(sys.argv) > 2 else ""
        context_file = None
        context_project = None
        days = None
        limit = 10

        # Parse optional arguments
        i = 3
        while i < len(sys.argv):
            if sys.argv[i] == "--file":
                context_file = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--project":
                context_project = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--days":
                days = int(sys.argv[i + 1])
                i += 2
            elif sys.argv[i] == "--limit":
                limit = int(sys.argv[i + 1])
                i += 2
            else:
                i += 1

        results = db.search(query, limit=limit, context_file=context_file,
                           context_project=context_project, days_back=days)

        if not results:
            print("No results found.")
            return

        print(f"\nFound {len(results)} results:\n")
        for i, result in enumerate(results, 1):
            print(f"#{i} - {result['timestamp']}")
            print(f"  File: {result['context_file'] or 'N/A'}")
            print(f"  Q: {result['user_input'][:80]}...")
            if result['claude_output']:
                print(f"  A: {result['claude_output'][:80]}...")
            print()

    elif command == "rag":
        query = sys.argv[2] if len(sys.argv) > 2 else ""
        context_file = None
        limit = 5

        # Parse optional arguments
        i = 3
        while i < len(sys.argv):
            if sys.argv[i] == "--file":
                context_file = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--limit":
                limit = int(sys.argv[i + 1])
                i += 2
            else:
                i += 1

        rag_result = db.rag_retrieve(query, context=context_file, limit=limit)
        print(rag_result['rag_context'])

    elif command == "shortcuts":
        print_shortcuts()

    elif command == "stats":
        stats = db.get_stats()
        print("\n📊 Chat History Statistics:")
        print(f"  Total interactions: {stats['total_interactions']}")
        print(f"  Unique files: {stats['unique_files']}")
        print(f"  Unique projects: {stats['unique_projects']}")
        print(f"  First interaction: {stats['first_interaction']}")
        print(f"  Last interaction: {stats['last_interaction']}")
        print()

    elif command == "clear":
        confirm = input("Are you sure you want to clear all history? (yes/no): ")
        if confirm.lower() == "yes":
            conn = sqlite3.connect(HISTORY_DB)
            conn.execute("DELETE FROM chat_history")
            conn.commit()
            conn.close()
            print("✓ History cleared")

    else:
        print_help()


def print_help():
    print("""
Claude Code Chat History Manager

COMMANDS:
  log <input> <output> [file] [project]    Log a chat interaction
  search <query> [options]                  Search chat history
    Options:
      --file <pattern>     Filter by file
      --project <name>     Filter by project
      --days <n>          Look back n days
      --limit <n>         Return max n results (default: 10)

  rag <query> [options]                    RAG retrieval from history
    Options:
      --file <pattern>     Specific context file
      --limit <n>         Return max n results (default: 5)

  shortcuts                                Show RAG shortcuts
  stats                                    Show database statistics
  clear                                    Clear all history

EXAMPLES:
  python3 chat-history-manager.py search "authentication" --days 7
  python3 chat-history-manager.py rag "how did we fix auth?" --limit 5
  python3 chat-history-manager.py search "bug" --project email_summary
    """)


def print_shortcuts():
    print("""
📌 RAG Shortcuts (add to your shell alias)

# Search last 7 days for auth-related topics
alias ch-auth='python3 ~/.claude/chat-history-manager.py rag "authentication" --limit 5'

# Search by file
alias ch-file='python3 ~/.claude/chat-history-manager.py search'

# Get context about a specific project
alias ch-project='python3 ~/.claude/chat-history-manager.py search --project'

# Quick stats
alias ch-stats='python3 ~/.claude/chat-history-manager.py stats'

# Search with limit
alias ch-search='python3 ~/.claude/chat-history-manager.py search'

Add these to ~/.zshrc or ~/.bashrc, then use:
  ch-auth
  ch-file bug --limit 5
  ch-project email_summary
  ch-stats
    """)


if __name__ == "__main__":
    main()
