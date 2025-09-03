import streamlit as st
import streamlit_shadcn_ui as ui

ui.card(title="card title", content="card content", description="card description", key="card ui")

ui.hover_card(label="Hover TF me", content="Hover Card Content", content_type="text", key="hover card ui")

ui.metric_card(title="Metric Card Title", content="text", description="Metric Card Description", key="metric card ui")
