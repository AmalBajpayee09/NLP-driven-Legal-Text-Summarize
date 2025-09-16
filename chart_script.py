import plotly.graph_objects as go
import plotly.io as pio

# Create figure
fig = go.Figure()

# Define positions for the flowchart boxes with consistent spacing
steps = [
    {"text": "Input Legal Doc", "desc": "Legal documents", "x": 0.5, "y": 0.875},
    {"text": "Text Preproc", "desc": "Token/stop/lemma", "x": 0.5, "y": 0.750},
    {"text": "Sent Extract", "desc": "Extract sentences", "x": 0.5, "y": 0.625},
    {"text": "Feature Calc", "desc": "TF-IDF/pos/keys", "x": 0.5, "y": 0.500},
    {"text": "Sent Score", "desc": "Score & rank", "x": 0.5, "y": 0.375},
    {"text": "Top N Select", "desc": "Select top N", "x": 0.5, "y": 0.250},
    {"text": "Summary Gen", "desc": "Generate summary", "x": 0.5, "y": 0.125},
    {"text": "CSV Output", "desc": "Export to CSV", "x": 0.5, "y": 0.000}
]

# Colors from the brand palette
colors = ["#1FB8CD", "#DB4545", "#2E8B57", "#5D878F", "#D2BA4C", "#B4413C", "#964325", "#944454"]

# Add boxes for each step with improved styling
box_width = 0.28
box_height = 0.09

for i, step in enumerate(steps):
    # Add shadow box (slightly offset)
    fig.add_shape(
        type="rect",
        x0=step["x"] - box_width/2 + 0.005,
        y0=step["y"] - box_height/2 - 0.005,
        x1=step["x"] + box_width/2 + 0.005,
        y1=step["y"] + box_height/2 - 0.005,
        line=dict(color="rgba(0,0,0,0)"),
        fillcolor="rgba(0,0,0,0.2)",
        layer="below"
    )
    
    # Add main box with border
    fig.add_shape(
        type="rect",
        x0=step["x"] - box_width/2,
        y0=step["y"] - box_height/2,
        x1=step["x"] + box_width/2,
        y1=step["y"] + box_height/2,
        line=dict(color="white", width=3),
        fillcolor=colors[i % len(colors)],
        opacity=0.9
    )
    
    # Add main text (larger font)
    fig.add_annotation(
        x=step["x"],
        y=step["y"] + 0.015,
        text=f"<b>{step['text']}</b>",
        showarrow=False,
        font=dict(color="white", size=14),
        xanchor="center",
        yanchor="middle"
    )
    
    # Add description text (larger font)
    fig.add_annotation(
        x=step["x"],
        y=step["y"] - 0.015,
        text=step["desc"],
        showarrow=False,
        font=dict(color="white", size=11),
        xanchor="center",
        yanchor="middle"
    )

# Add proper arrows between boxes
for i in range(len(steps) - 1):
    # Calculate arrow positions
    start_y = steps[i]["y"] - box_height/2
    end_y = steps[i+1]["y"] + box_height/2
    
    # Add arrow line
    fig.add_shape(
        type="line",
        x0=steps[i]["x"],
        y0=start_y,
        x1=steps[i+1]["x"],
        y1=end_y,
        line=dict(color="#333333", width=4)
    )
    
    # Add arrowhead
    fig.add_annotation(
        x=steps[i+1]["x"],
        y=end_y,
        ax=steps[i]["x"],
        ay=start_y,
        arrowhead=2,
        arrowsize=2,
        arrowwidth=4,
        arrowcolor="#333333",
        showarrow=True,
        text=""
    )

# Update layout with better margins
fig.update_layout(
    title="Legal Text Summarizer NLP Pipeline",
    showlegend=False,
    xaxis=dict(visible=False, range=[0, 1]),
    yaxis=dict(visible=False, range=[-0.08, 0.95]),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)"
)

# Save as both PNG and SVG
fig.write_image("chart.png")
fig.write_image("chart.svg", format="svg")

fig.show()