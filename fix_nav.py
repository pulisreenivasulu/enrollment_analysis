# Fix the sidebar navigation to remove Input Custom Data and 2026 Forecasts
with open('app_dashboard.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and replace lines 148-156 (indices 147-155)
# Keep everything before line 148
output_lines = lines[:147]

# Add the corrected navigation
output_lines.append("\n")
output_lines.append("# Sidebar navigation\n")
output_lines.append('st.sidebar.markdown("# 🎯 Main Navigation")\n')
output_lines.append('page = st.sidebar.radio("Select Page:", [\n')
output_lines.append('    "🏠 Home",\n')
output_lines.append('    "📊 Data Exploration & EDA",\n')
output_lines.append('    "🤖 Model Selection & Comparison",\n')
output_lines.append('    "🔮 Make Predictions"\n')
output_lines.append('])\n')
output_lines.append("\n")

# Add everything after line 156 (index 156 onwards)
output_lines.extend(lines[156:])

# Write back
with open('app_dashboard.py', 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print("Navigation fixed!")
