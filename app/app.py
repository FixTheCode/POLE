import json
import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, List

from flask import Flask, jsonify, render_template_string, request

ROOT = Path(__file__).resolve().parent
DB_FILE = ROOT / "schema" / "pole.sqlite"

app = Flask(__name__)


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def get_search_results(query: str) -> List[Dict[str, Any]]:
    if not query:
        return []

    q = f"%{query}%"
    conn = get_db()
    try:
        results = []
        for table, columns in [
            ("people", ["full_name", "preferred_name", "email", "title", "description"]),
            ("objects", ["object_name", "object_type", "description"]),
            ("locations", ["location_name", "location_type", "description", "city"]),
            ("events", ["event_name", "event_type", "description"]),
        ]:
            where_clauses = " OR ".join(f"{col} LIKE ?" for col in columns)
            sql = f"SELECT id, '{table}' AS entity_type FROM {table} WHERE {where_clauses}"
            rows = conn.execute(sql, [q] * len(columns)).fetchall()
            for row in rows:
                item = dict(row)
                item["label"] = get_label(table, item["id"])
                item["details"] = get_details(table, item["id"])
                results.append(item)
        return results
    finally:
        conn.close()


def get_label(entity_type: str, item_id: int) -> str:
    conn = get_db()
    try:
        table = entity_type
        if entity_type == "person":
            table = "people"
        elif entity_type == "object":
            table = "objects"
        elif entity_type == "location":
            table = "locations"
        elif entity_type == "event":
            table = "events"
        elif entity_type == "people":
            table = "people"
        elif entity_type == "objects":
            table = "objects"
        elif entity_type == "locations":
            table = "locations"
        elif entity_type == "events":
            table = "events"

        if table == "people":
            row = conn.execute("SELECT full_name FROM people WHERE id = ?", (item_id,)).fetchone()
            return row["full_name"] if row else "Person"
        if table == "objects":
            row = conn.execute("SELECT object_name FROM objects WHERE id = ?", (item_id,)).fetchone()
            return row["object_name"] if row else "Object"
        if table == "locations":
            row = conn.execute("SELECT location_name FROM locations WHERE id = ?", (item_id,)).fetchone()
            return row["location_name"] if row else "Location"
        if table == "events":
            row = conn.execute("SELECT event_name FROM events WHERE id = ?", (item_id,)).fetchone()
            return row["event_name"] if row else "Event"
        return table
    finally:
        conn.close()


def get_details(table: str, item_id: int) -> Dict[str, Any]:
    conn = get_db()
    try:
        if table == "people":
            row = conn.execute(
                "SELECT id, full_name, email, title, description FROM people WHERE id = ?",
                (item_id,),
            ).fetchone()
            return dict(row) if row else {}
        if table == "objects":
            row = conn.execute(
                "SELECT id, object_name, object_type, description FROM objects WHERE id = ?",
                (item_id,),
            ).fetchone()
            return dict(row) if row else {}
        if table == "locations":
            row = conn.execute(
                "SELECT id, location_name, location_type, city, description FROM locations WHERE id = ?",
                (item_id,),
            ).fetchone()
            return dict(row) if row else {}
        if table == "events":
            row = conn.execute(
                "SELECT id, event_name, event_type, description, event_start_at, event_end_at FROM events WHERE id = ?",
                (item_id,),
            ).fetchone()
            return dict(row) if row else {}
        return {}
    finally:
        conn.close()


def get_display_details(entity_type: str, item_id: int) -> Dict[str, Any]:
    normalized_type = entity_type
    if normalized_type == "person":
        normalized_type = "people"
    elif normalized_type == "object":
        normalized_type = "objects"
    elif normalized_type == "location":
        normalized_type = "locations"
    elif normalized_type == "event":
        normalized_type = "events"

    details = get_details(normalized_type, item_id)
    preferred_keys = {
        "people": ["full_name", "email", "title", "description"],
        "objects": ["object_name", "object_type", "description"],
        "locations": ["location_name", "location_type", "city", "description"],
        "events": ["event_name", "event_type", "description", "event_start_at", "event_end_at"],
    }
    display_details = {}
    for key in preferred_keys.get(normalized_type, []):
        value = details.get(key)
        if value is not None and value != "":
            display_details[key] = value

    if normalized_type == "events" and "event_type" not in display_details:
        display_details["event_type"] = details.get("event_type")

    return display_details


def get_relationships(item_type: str, item_id: int) -> List[Dict[str, Any]]:
    conn = get_db()
    try:
        normalized_type = item_type
        if normalized_type == "person":
            normalized_type = "people"
        elif normalized_type == "object":
            normalized_type = "objects"
        elif normalized_type == "location":
            normalized_type = "locations"
        elif normalized_type == "event":
            normalized_type = "events"

        if normalized_type == "people":
            relationships = []
            for row in conn.execute(
                "SELECT 'event' AS target_type, e.id AS target_id, ep.role AS relation FROM event_people ep JOIN events e ON e.id = ep.event_id WHERE ep.person_id = ?",
                (item_id,),
            ):
                relationships.append(dict(row))
            for row in conn.execute(
                "SELECT 'object' AS target_type, o.id AS target_id, po.role AS relation FROM person_objects po JOIN objects o ON o.id = po.object_id WHERE po.person_id = ?",
                (item_id,),
            ):
                relationships.append(dict(row))
            return relationships
        if normalized_type == "events":
            rows = conn.execute(
                "SELECT 'location' AS target_type, l.id AS target_id, 'located at' AS relation FROM locations l JOIN event_locations el ON el.location_id = l.id WHERE el.event_id = ?",
                (item_id,),
            ).fetchall()
            return [dict(row) for row in rows]
        if normalized_type == "locations":
            rows = conn.execute(
                "SELECT 'event' AS target_type, e.id AS target_id, 'hosts' AS relation FROM events e JOIN event_locations el ON el.event_id = e.id WHERE el.location_id = ?",
                (item_id,),
            ).fetchall()
            return [dict(row) for row in rows]
        if normalized_type == "objects":
            rows = conn.execute(
                "SELECT 'person' AS target_type, p.id AS target_id, po.role AS relation FROM person_objects po JOIN people p ON p.id = po.person_id WHERE po.object_id = ?",
                (item_id,),
            ).fetchall()
            return [dict(row) for row in rows]
        return []
    finally:
        conn.close()


@app.route("/")
def index() -> str:
    return render_template_string("""
    <!doctype html>
    <html>
    <head>
      <meta charset="utf-8">
      <title>POLE Search</title>
      <style>
        body { font-family: Arial, sans-serif; margin: 24px; }
        .controls { display: flex; gap: 12px; align-items: center; margin-bottom: 16px; }
        input { padding: 8px; width: 320px; }
        button { padding: 8px 12px; }
        .results { display: grid; gap: 8px; margin-bottom: 24px; }
        .result { border: 1px solid #ccc; border-radius: 8px; padding: 10px; cursor: pointer; }
        .result:hover { background: #f6f6f6; }
        .graph { border: 1px solid #ddd; border-radius: 10px; padding: 16px; min-height: 320px; background: #fafafa; }
        .node { display: inline-block; margin: 6px; padding: 8px 12px; border-radius: 999px; color: white; cursor: pointer; user-select: none; }
        .details { border: 1px solid #ddd; border-radius: 10px; padding: 16px; background: white; margin-top: 16px; }
        .details h3 { margin-top: 0; }
        .node.person { background: #2563eb; }
        .node.event { background: #db2777; }
        .node.location { background: #16a34a; }
        .node.object { background: #ea580c; }
        .edge { font-size: 12px; color: #555; margin: 0 8px; }
      </style>
    </head>
    <body>
      <h1>POLE Search</h1>
      <div class="controls">
        <input id="query" placeholder="Search people, objects, locations, events" />
        <button onclick="search()">Search</button>
      </div>
      <div class="results" id="results"></div>
      <div class="graph" id="graph"></div>
      <div class="details" id="details"><em>Select a result or graph node to view its details.</em></div>
      <script>
        function escapeHtml(value) {
          return String(value)
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/\"/g, '&quot;')
            .replace(/'/g, '&#39;');
        }

        async function search() {
          const query = document.getElementById('query').value.trim();
          const results = document.getElementById('results');
          const graph = document.getElementById('graph');
          results.innerHTML = 'Searching...';
          graph.innerHTML = '';
          if (!query) {
            results.innerHTML = '';
            return;
          }
          const response = await fetch('/search?q=' + encodeURIComponent(query));
          const data = await response.json();
          results.innerHTML = '';
          if (!data.length) {
            results.innerHTML = '<div>No results</div>';
            return;
          }
          data.forEach(item => {
            const div = document.createElement('div');
            div.className = 'result';
            div.innerHTML = `<strong>${item.label}</strong> <span>(${item.entity_type})</span>`;
            div.onclick = () => {
              renderGraph(item.entity_type, item.id);
              showDetails(item.entity_type, item.id);
            };
            results.appendChild(div);
          });
        }

        async function showDetails(entityType, entityId) {
          const details = document.getElementById('details');
          details.innerHTML = 'Loading details...';
          const response = await fetch('/details?entity_type=' + encodeURIComponent(entityType) + '&entity_id=' + entityId);
          const data = await response.json();
          if (!data || !Object.keys(data.details || {}).length) {
            details.innerHTML = '<h3>Details</h3><em>No non-technical details available.</em>';
            return;
          }
          const detailItems = [];
          if (data.entity_type) {
            detailItems.push(`<div><strong>Type</strong>: ${escapeHtml(data.entity_type === 'people' ? 'Person' : data.entity_type === 'objects' ? 'Object' : data.entity_type === 'locations' ? 'Location' : data.entity_type === 'events' ? 'Event' : data.entity_type)}</div>`);
          }
          Object.entries(data.details).forEach(([key, value]) => {
            const label = key.replace(/_/g, ' ');
            detailItems.push(`<div><strong>${escapeHtml(label.charAt(0).toUpperCase() + label.slice(1))}</strong>: ${escapeHtml(value)}</div>`);
          });
          details.innerHTML = `<h3>${escapeHtml(data.label || 'Details')}</h3>${detailItems.join('')}`;
        }

        async function renderGraph(entityType, entityId) {
          const graph = document.getElementById('graph');
          graph.innerHTML = 'Loading graph...';
          const response = await fetch('/graph?entity_type=' + encodeURIComponent(entityType) + '&entity_id=' + entityId);
          const data = await response.json();
          graph.innerHTML = '';
          const nodes = [];
          const edges = [];
          const rootLabel = data.root.label;
          showDetails(data.root.entity_type, data.root.id);
          const rootNode = document.createElement('span');
          rootNode.className = 'node ' + data.root.entity_type;
          rootNode.textContent = rootLabel;
          rootNode.onclick = () => toggleNode(data.root.entity_type, data.root.id, rootNode);
          graph.appendChild(rootNode);
          nodes.push(data.root);
          data.relationships.forEach(rel => {
            const nodeEl = document.createElement('span');
            nodeEl.className = 'node ' + rel.target_type;
            nodeEl.textContent = rel.target_label;
            nodeEl.onclick = () => toggleNode(rel.target_type, rel.target_id, nodeEl);
            graph.appendChild(nodeEl);
            edges.push(rel);
          });
          if (edges.length) {
            const edgeLabel = document.createElement('div');
            edgeLabel.innerHTML = '<em>Related items</em>';
            graph.appendChild(edgeLabel);
          }
        }

        async function toggleNode(entityType, entityId, element) {
          const graph = document.getElementById('graph');
          showDetails(entityType, entityId);
          const response = await fetch('/graph?entity_type=' + encodeURIComponent(entityType) + '&entity_id=' + entityId);
          const data = await response.json();
          const newGraph = document.createElement('div');
          newGraph.innerHTML = '';
          const rootNode = document.createElement('span');
          rootNode.className = 'node ' + data.root.entity_type;
          rootNode.textContent = data.root.label;
          rootNode.onclick = () => toggleNode(data.root.entity_type, data.root.id, rootNode);
          newGraph.appendChild(rootNode);
          data.relationships.forEach(rel => {
            const nodeEl = document.createElement('span');
            nodeEl.className = 'node ' + rel.target_type;
            nodeEl.textContent = rel.target_label;
            nodeEl.onclick = () => toggleNode(rel.target_type, rel.target_id, nodeEl);
            newGraph.appendChild(nodeEl);
          });
          graph.innerHTML = '';
          graph.appendChild(newGraph);
        }
      </script>
    </body>
    </html>
    """)


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    return jsonify(get_search_results(query))


@app.route("/details")
def details():
    entity_type = request.args.get("entity_type", "").strip()
    entity_id = request.args.get("entity_id", "").strip()
    if not entity_type or not entity_id:
        return jsonify({})

    item_id = int(entity_id)
    return jsonify(
        {
            "entity_type": entity_type,
            "id": item_id,
            "label": get_label(entity_type, item_id),
            "details": get_display_details(entity_type, item_id),
        }
    )


@app.route("/graph")
def graph():
    entity_type = request.args.get("entity_type", "")
    entity_id = request.args.get("entity_id", "")
    if not entity_type or not entity_id:
        return jsonify({"root": {}, "relationships": []})

    item_id = int(entity_id)
    conn = get_db()
    try:
        root_label = get_label(entity_type, item_id)
        relationships = []
        for rel in get_relationships(entity_type, item_id):
            target_type = rel["target_type"]
            if target_type == "person":
                target_type = "people"
            elif target_type == "object":
                target_type = "objects"
            elif target_type == "location":
                target_type = "locations"
            elif target_type == "event":
                target_type = "events"
            relationships.append(
                {
                    "target_type": rel["target_type"],
                    "target_id": rel["target_id"],
                    "target_label": get_label(target_type, rel["target_id"]),
                    "relation": rel["relation"],
                }
            )
        return jsonify({"root": {"entity_type": entity_type, "id": item_id, "label": root_label}, "relationships": relationships})
    finally:
        conn.close()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
