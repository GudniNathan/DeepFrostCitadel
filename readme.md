# ❄️ Deep Frost Citadel — Etho Decked Out 2 Chronological Player

🌐 **Live Web Player:** [**deepfrost.gng.is**](https://deepfrost.gng.is)

**Deep Frost Citadel** is a standalone web player designed to provide the ultimate chronological viewing experience for Etho's (*EthosLab*) championship run through TangoTek's *Decked Out 2* on Hermitcraft Season 9.

Because standard YouTube playlists cannot enforce custom start and end timestamps—and because Etho's 1–3 hour phase videos often span multiple real-world days while rival milestones and stream-only moments happened in between—this player uses the official **YouTube IFrame Player API** to stitch everything into one continuous, spoiler-safe timeline.

## ✨ Features

* **True Chronological Order (Zero Lost Etho Footage):** Multi-day Etho episodes are split cleanly at exact between-run timestamps so every second of his 10-episode series plays without omission while slotting rival breakthroughs and stream moments onto the exact dates they occurred.

* **Omitted & Uncut Stream Moments:** Restores Etho's missing Opening Day run (`Run #24 / Ref 1.3`, absent from his main channel), the uncut 54-minute Phase 5 marathon, pre/post-run lobby comedy with Tango and the Hermits, and the Guest Event mentoring sessions with SolidarityGaming (Jimmy).

* **Zero Redundant Run Replays:** By default, the **Chronological Cut** avoids replaying the same dungeon run twice from different angles, cutting to Tango's stream strictly for pre/post-run lobby discussions (with an optional **`+ Dual-POV Replays`** filter if you want Dungeon Master spectator angles).

* **Editable `playlist.json` Data File:** All video IDs, metadata, and human-readable `"M:SS"` / `"H:MM:SS"` timestamps live in `playlist.json`, completely separate from `index.html`.

* **Live In-Browser Timestamp Editor:** Pause at any moment, press `E` (or click **✏️ Edit Timestamps**), use **Use Player Time** to capture exact cut points, and click **⚙️ Playlist ▾ → Export playlist.json** to download an updated JSON file.

* **Automatic Progress Saving:** Remembers your active clip, playback second, filter mode, and watched checkmarks locally in your browser (`localStorage`).

## 🚀 Quick Start

You can watch immediately on the live hosted site at [**deepfrost.gng.is**](https://deepfrost.gng.is), or run your own local copy below.

### Running Locally

To avoid YouTube embed restrictions (`Error 150 / 153`) and browser `fetch()` CORS limits on local `file://` URLs, serve the folder over `localhost` using the included Python script (**Python 3**, no third-party packages required):

1. Place `index.html`, `playlist.json`, and `serve.py` in the same folder.

2. Run the server script:

   ```bash
   python serve.py
   ```

3. Your default browser will automatically open `http://localhost:8000/`.

*(Note: `serve.py` sends `Cache-Control: no-store` headers so any edits you save to `playlist.json` take effect immediately on reload.)*

## 📁 Project Structure

* `index.html` — The standalone web application (HTML, dark-mode CSS, and YouTube IFrame API playback/transition logic).

* `playlist.json` — Chronological segment definitions, descriptions, categories, and start/end timestamps.

* `serve.py` — Lightweight local HTTP server on port `8000` with cache-disabled headers for easy `playlist.json` editing.

## ⌨️ Customizing `playlist.json` & Shortcuts

Each entry in `playlist.json` follows this format:

```json
{
  "id": "p1-run1",
  "date": "2023-09-09",
  "phase": "P1",
  "cat": "rival",
  "core": true,
  "creator": "GoodTimesWithScar",
  "videoId": "uVXKy9XS8Rg",
  "start": "9:34",
  "end": "16:39",
  "title": "Run #1 (Scar 1.1): Outside the Citadel & First Run of DO2 (Scar Ep. 47)",
  "desc": "Establishes the exterior of the Deep Frost Citadel before Scar drops in for Run #1."
}
```

* **`start` / `end`:** Accepts `"M:SS"` or `"H:MM:SS"` strings. Set `"end": null` to play through the end of the video.

* **`cat`:** `"etho"` (Etho main episodes), `"vod"` (stream discussions / cut run), `"event"` (rules, guests, post-game multiplayer), or `"rival"` (competitor milestones).

* **`core`:** `true` includes the clip in the default **Chronological Cut**; `false` reserves it for **`+ Dual-POV Replays`**.

### Keyboard Shortcuts

* `[` — Previous segment

* `]` — Next segment

* `E` — Open timestamp editor for the current segment

* `Esc` — Close open modals or menus

## 📊 Community Credits & Acknowledgments

* **Hermitcraft & Creators:** All video content belongs to **EthosLab**, **TangoTek**, and the Hermitcraft creators & guests featured in the playlist. Every embedded view plays directly through YouTube's official player.

* **Tracked Out Community Archive:** Run chronology, metadata, Fun Runs, and VOD cross-references draw heavily from the Hermitcraft community's monumental [**Tracked Out — Decked Out 2 Master Spreadsheet**](https://docs.google.com/spreadsheets/d/1hycNi55OZfTon1S__Dd-E2a99uT6Y9OT0fFnl_gIbr0/edit) (*Runs*, *Fun Runs*, and *Viewers' Guide* sheets), maintained by dedicated volunteer trackers who logged 1,850+ tournament runs and 200+ fun runs.

* **VOD Timestampers:** Special thanks to the community comment-section timestampers on **TangoTek2**, **Solidarity VODS**, and the Hermits' secondary channels.

## 🤖 AI Disclosure

This project (`index.html`, `playlist.json`, `serve.py`, and this documentation) was collaboratively designed, coded, and curated with **Google's Gemini AI**. Gemini was used to:

1. Cross-reference community spreadsheet exports (*Tracked Out*) and VOD timestamp logs to assemble and verify the chronological segment order and non-overlapping cut points.

2. Generate the HTML/CSS/JavaScript web player, YouTube IFrame API transition logic, `playlist.json` schema, and Python local server script, guided by human direction, testing, and manual timestamp refinement.