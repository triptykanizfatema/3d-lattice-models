"""Build an offline, interactive HTML figure from both lattice generators."""

from pathlib import Path

import plotly.graph_objects as go
from lieb import lieb3d_lattice
from pyrochlore import kagome3d_lattice


def model_traces(positions, edges, color):
    """Return bond segments and site markers, in that drawing order."""
    axes = [[], [], []]
    for i, j in edges:
        for axis, coordinates in enumerate(axes):
            coordinates.extend([positions[i, axis], positions[j, axis], None])

    bonds = go.Scatter3d(
        x=axes[0], y=axes[1], z=axes[2], mode="lines",
        line=dict(color="#698089", width=4), hoverinfo="skip",
    )
    sites = go.Scatter3d(
        x=positions[:, 0], y=positions[:, 1], z=positions[:, 2], mode="markers",
        marker=dict(color=color, size=5),
        hovertemplate="Site %{pointNumber}<br>x %{x:.2f} · y %{y:.2f} · z %{z:.2f}<extra></extra>",
    )
    return bonds, sites


def build_viewer():
    models = [
        ("Pyrochlore", kagome3d_lattice(), "#b25330", "Corner-sharing tetrahedra"),
        ("3D Lieb", lieb3d_lattice(), "#217781", "Edge-centered cubic lattice"),
    ]
    fig = go.Figure()
    buttons = []
    for number, (name, (positions, edges), color, structure) in enumerate(models):
        for trace in model_traces(positions, edges, color):
            trace.visible = number == 0
            fig.add_trace(trace)
        title = f"{structure}<br><sup>{len(positions)} sites · {len(edges)} bonds</sup>"
        if number == 0:
            fig.update_layout(title_text=title)
        visibility = [k // 2 == number for k in range(len(models) * 2)]
        buttons.append(dict(label=name, method="update",
                            args=[dict(visible=visibility), {"title.text": title}]))

    fig.update_layout(
        template="plotly_white", showlegend=False, margin=dict(l=6, r=6, t=114, b=2),
        title=dict(x=0.02, y=0.98, xanchor="left", yanchor="top", font=dict(size=19)),
        font=dict(family="Arial, sans-serif", color="#18343e"),
        scene=dict(aspectmode="data", xaxis_title="X (model units)",
                   yaxis_title="Y (model units)", zaxis_title="Z (model units)",
                   dragmode="orbit"),
        updatemenus=[dict(type="buttons", direction="right", x=0.02, xanchor="left",
                          y=1.02, yanchor="bottom", buttons=buttons, showactive=True)],
    )
    chart = fig.to_html(full_html=False, include_plotlyjs=True, default_height="min(72vh, 670px)",
                        config=dict(responsive=True, scrollZoom=True, displaylogo=False))
    page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>3D lattice models</title>
<style>
*{box-sizing:border-box} body{margin:0;background:#f4f6f5;color:#19343d;font:16px/1.55 Arial,sans-serif}
main{max-width:1000px;margin:0 auto;padding:clamp(16px,4vw,48px)}
h1{font-size:clamp(30px,5vw,52px);line-height:1.1;letter-spacing:-.04em;margin:0 0 10px}
p{margin:0 0 20px} section{background:white;border:1px solid #d5dfdf;border-radius:12px;overflow:hidden}
</style></head><body><main><h1>3D lattice models</h1>
<p>Select a lattice, drag to rotate, and scroll or pinch to zoom. Hover over a site to see its coordinates.</p>
<section aria-label="Interactive lattice figure">""" + chart + "</section></main></body></html>"
    output = Path(__file__).with_name("index.html")
    output.write_text(page, encoding="utf-8")
    print(f"Saved {output}")


if __name__ == "__main__":
    build_viewer()
