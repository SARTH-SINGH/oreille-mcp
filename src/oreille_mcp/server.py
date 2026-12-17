"""MCP server and command line for oreille.

  oreille-mcp                              -> MCP server over stdio
  oreille-mcp listen <source> [start] [duration] [--language xx] [--track xx]
  oreille-mcp compare <source1> <source2> ... [--start N] [--duration N]
  python -m oreille_mcp ...                -> same (use this if your OS blocks
                                              unsigned .exe launchers)
"""

from __future__ import annotations

import argparse
import sys

from . import __version__, audio


def build_server():
    from mcp.server.mcpserver import Image, MCPServer

    mcp = MCPServer(
        "oreille",
        version=__version__,
        instructions=("Local audio analysis. Use `listen` on short excerpts (<= 120 s) to get a timed "
                      "transcript, voice measures, sound tags and a spectrogram. Voice measures are "
                      "clues, never proof that a voice is synthetic."),
    )

    @mcp.tool()
    def listen(source: str, start: float = 0, duration: float = 60, transcript: bool = True,
               sounds: bool = True, whisper_model: str = "base", track: str = "original",
               language: str = ""):
        """Listen to an audio excerpt: timed transcript, voice measures (pitch,
        pauses, breaths), background sounds and a spectrogram image.
        source: URL (YouTube or any site yt-dlp supports) or local audio/video file.
        start / duration: seconds. Keep duration <= 120 for speed (CPU only).
        whisper_model: tiny, base or small (more accurate, slower).
        track: "original" or a language code ("fr", "es"...) for dubbed audio tracks.
        language: force the spoken language ("en", "fr"...) if detection is wrong."""
        text, png = audio.listen_report(source, start, duration, transcript, sounds,
                                        whisper_model, track, language or None)
        return [text, Image(path=str(png))]

    @mcp.tool()
    def transcribe(source: str, start: float = 0, duration: float | None = None,
                   whisper_model: str = "base", track: str = "original", language: str = "") -> str:
        """Timed transcript only (a whole video can take several minutes on CPU)."""
        wav, title = audio.prepare_wav(source, start, duration, track)
        text, st = audio.transcribe(wav, start, whisper_model, language or None)
        summary = {k: v for k, v in st.items() if not k.startswith("_")}
        return f"# {title}\n{summary}\n\n{text}"

    @mcp.tool()
    def compare_voices(sources: list[str], start: float = 60, duration: float = 60,
                       track: str = "original", language: str = "") -> str:
        """Compare voice measures of several sources on the same excerpt,
        to see whether it is the same voice with the same settings."""
        return audio.compare_report(sources, start, duration, track, language=language or None)

    @mcp.tool()
    def spectrogram(source: str, start: float = 0, duration: float = 30, track: str = "original"):
        """Image of the sound: loudness, mel spectrogram and voice pitch curve."""
        wav, title = audio.prepare_wav(source, start, duration, track)
        return Image(path=str(audio.spectrogram(wav, start, title)))

    return mcp


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] == "serve":
        build_server().run()
        return

    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="oreille-mcp", description="Give language models ears.")
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("listen", help="analyse one excerpt")
    a.add_argument("source")
    a.add_argument("start", nargs="?", type=float, default=0)
    a.add_argument("duration", nargs="?", type=float, default=60)
    a.add_argument("--language")
    a.add_argument("--track", default="original")
    a.add_argument("--model", default="base")
    a.add_argument("--no-sounds", action="store_true")
    c = sub.add_parser("compare", help="compare voices across sources")
    c.add_argument("sources", nargs="+")
    c.add_argument("--start", type=float, default=60)
    c.add_argument("--duration", type=float, default=60)
    c.add_argument("--language")
    c.add_argument("--track", default="original")
    args = p.parse_args(argv)

    if args.cmd == "listen":
        text, _ = audio.listen_report(args.source, args.start, args.duration, True, not args.no_sounds,
                                      args.model, args.track, args.language)
        print(text)
    else:
        print(audio.compare_report(args.sources, args.start, args.duration, args.track,
                                   language=args.language))


if __name__ == "__main__":
    main()
