import shutil
import subprocess
from pathlib import Path
from typing import List, Optional, Sequence, Union

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:  # pragma: no cover
    raise ImportError(
        "Pillow is required for visualization. Install it with: pip install 'galgo[viz]'"
    ) from exc


_DEFAULT_FONT_CANDIDATES = (
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf",
    "/usr/share/fonts/liberation/LiberationMono-Bold.ttf",
    "/usr/share/fonts/Adwaita/AdwaitaMono-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "C:/Windows/Fonts/consolab.ttf",
)


def _normalize_words(best_genes: Sequence[Union[str, Sequence[str]]]) -> List[str]:
    words: List[str] = []
    for gene in best_genes:
        if isinstance(gene, str):
            words.append(gene)
        else:
            words.append("".join(str(ch) for ch in gene))
    return words


def _load_font(
    size: int, font_path: Optional[str] = None
) -> Union[ImageFont.FreeTypeFont, ImageFont.ImageFont]:
    candidates = ([font_path] if font_path else []) + list(_DEFAULT_FONT_CANDIDATES)
    for path in candidates:
        if path and Path(path).is_file():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def _fit_font(
    draw: ImageDraw.ImageDraw,
    text: str,
    max_width: int,
    base_size: int,
    min_size: int = 20,
    font_path: Optional[str] = None,
) -> Union[ImageFont.FreeTypeFont, ImageFont.ImageFont]:
    size = base_size
    while size >= min_size:
        font = _load_font(size, font_path=font_path)
        bbox = draw.textbbox((0, 0), text or " ", font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font
        size -= 4
    return _load_font(min_size, font_path=font_path)


def _render_frame(
    word: str,
    generation: int,
    total_generations: int,
    *,
    target: Optional[str],
    is_final: bool,
    width: int,
    height: int,
    bg_color: str,
    text_color: str,
    solved_color: str,
    muted_color: str,
    font_path: Optional[str],
) -> Image.Image:
    img = Image.new("RGB", (width, height), color=bg_color)
    draw = ImageDraw.Draw(img)

    meta_font = _load_font(max(18, height // 24), font_path=font_path)
    base_word_size = max(36, height // 5)
    word_font = _fit_font(
        draw,
        word,
        max_width=int(width * 0.86),
        base_size=base_word_size,
        font_path=font_path,
    )

    is_solved = is_final and target is not None and word == target
    active_color = solved_color if is_solved else text_color

    # Centered word
    draw.text(
        (width / 2, height / 2),
        word,
        fill=active_color,
        font=word_font,
        anchor="mm",
    )

    # Subtle target header (top-center)
    if target is not None:
        draw.text(
            (width / 2, height * 0.14),
            f"target: {target}",
            fill=muted_color,
            font=meta_font,
            anchor="mm",
        )

    # Subtle generation footer (bottom-center)
    gen_label = f"gen {generation:03d} / {total_generations:03d}"
    if is_solved:
        gen_label = f"{gen_label}  •  reached"
    elif is_final:
        gen_label = f"{gen_label}  •  final"

    draw.text(
        (width / 2, height * 0.86),
        gen_label,
        fill=solved_color if is_solved else muted_color,
        font=meta_font,
        anchor="mm",
    )

    return img


def render_word_evolution_video(
    best_genes: Sequence[Union[str, Sequence[str]]],
    output_path: Union[str, Path],
    *,
    target: Optional[str] = None,
    fps: int = 12,
    hold_seconds: float = 2.0,
    width: int = 960,
    height: int = 540,
    bg_color: str = "#0f1117",
    text_color: str = "#f3f4f6",
    solved_color: str = "#4ade80",
    muted_color: str = "#6b7280",
    font_path: Optional[str] = None,
) -> Path:
    """Render a minimalist video of best words scrolling across generations.

    Supports ``.mp4`` (requires ``ffmpeg`` on PATH) and ``.gif`` output formats.

    Args:
        best_genes (Sequence[Union[str, Sequence[str]]]): Best individual per
            generation (each either a string or a sequence of characters).
        output_path (Union[str, Path]): Destination file path (``.mp4`` or ``.gif``).
        target (Optional[str]): Optional target word displayed as a subtle header
            and highlighted if matched on the final generation.
        fps (int): Playback speed in frames per second. Must be >= 1.
        hold_seconds (float): Seconds to pause on the final word. Must be >= 0.
        width (int): Frame width in pixels. Must be >= 64.
        height (int): Frame height in pixels. Must be >= 64.
        bg_color (str): Background color (hex or Pillow color name).
        text_color (str): Primary word text color.
        solved_color (str): Highlight color when the final word matches ``target``.
        muted_color (str): Secondary color for generation/target metadata.
        font_path (Optional[str]): Optional path to a ``.ttf``/``.otf`` font file.

    Returns:
        Path: The path to the generated video file.

    Raises:
        ValueError: If inputs are invalid or the output extension is unsupported.
        RuntimeError: If ``.mp4`` is requested and ``ffmpeg`` is not available or fails.
    """
    words = _normalize_words(best_genes)
    if not words:
        raise ValueError("best_genes cannot be empty.")
    if fps < 1:
        raise ValueError("fps must be at least 1.")
    if hold_seconds < 0:
        raise ValueError("hold_seconds must be non-negative.")
    if width < 64 or height < 64:
        raise ValueError("width and height must be at least 64.")

    out = Path(output_path)
    suffix = out.suffix.lower()
    if suffix not in (".mp4", ".gif"):
        raise ValueError(
            f"Unsupported output format '{suffix}'. Expected '.mp4' or '.gif'."
        )

    out.parent.mkdir(parents=True, exist_ok=True)
    total = len(words)
    hold_frames = max(1, int(round(hold_seconds * fps)))

    frames = [
        _render_frame(
            word,
            generation=idx + 1,
            total_generations=total,
            target=target,
            is_final=(idx == total - 1),
            width=width,
            height=height,
            bg_color=bg_color,
            text_color=text_color,
            solved_color=solved_color,
            muted_color=muted_color,
            font_path=font_path,
        )
        for idx, word in enumerate(words)
    ]

    if suffix == ".gif":
        durations = [int(round(1000 / fps))] * (len(frames) - 1) + [
            max(int(round(1000 / fps)), int(round(hold_seconds * 1000)))
        ]
        frames[0].save(
            out,
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
        )
        return out

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError(
            "ffmpeg is required to export .mp4 videos. Install ffmpeg or use a .gif output path."
        )

    cmd = [
        ffmpeg,
        "-y",
        "-f",
        "rawvideo",
        "-vcodec",
        "rawvideo",
        "-s",
        f"{width}x{height}",
        "-pix_fmt",
        "rgb24",
        "-r",
        str(fps),
        "-i",
        "-",
        "-an",
        "-vcodec",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(out),
    ]

    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    assert proc.stdin is not None
    try:
        for frame in frames[:-1]:
            proc.stdin.write(frame.tobytes())
        final_bytes = frames[-1].tobytes()
        for _ in range(hold_frames):
            proc.stdin.write(final_bytes)
        proc.stdin.close()
    except BrokenPipeError:
        pass

    stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    retcode = proc.wait()
    if retcode != 0:
        raise RuntimeError(f"ffmpeg failed with exit code {retcode}: {stderr.strip()}")

    return out
