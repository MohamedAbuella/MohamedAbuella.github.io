"""
Add a `tags:` line to the front matter of each post in _posts/.
Run from the root of your local clone of MohamedAbuella.github.io:
    python add_tags.py
Edit the TAGS dictionary below to change any assignment before running.
Posts that already have a `tags:` line are skipped.
"""
from pathlib import Path

TAGS = {
    "2019-06-17-website-launched.md": ["News"],
    "2019-06-23-Reflections.html": ["Reflection"],
    "2019-07-29-Sharing.html": ["Reflection"],
    "2019-07-30-NL_ForMicro.html": ["Research", "Grid & AI"],
    "2019-08-09-wind_solar_energy_modeling.html": ["Research", "Renewables"],
    "2019-08-19-Education_Curricula_&Advances_Renewables.html": ["Reflection"],
    "2019-12-11-Reflections_on_taming sun_book.html": ["Reflection", "Renewables"],
    "2021-06-30-MSc_PhD_Research_in_Energy_Analytics.html": ["Wrap-Up", "Renewables"],
    "2021-07-19-planning_and_analysis_solar_energy_in_Libya.html": ["Research", "Renewables"],
    "2021-09-01-planning_and_analysis_wind_energy_in_Libya.html": ["Research", "Renewables"],
    "2021-12-15-five=bus-test-power-system-from-Glover-&-Sarma-Textbook.html": ["Tutorial", "Grid & AI"],
    "2023-12-06-Data_Analytics_for_Improving_Energy_Efficiency_in_Short_Sea_Shipping.html": ["Research", "Maritime"],
    "2023-12-06-Data_Analytics_for_Path_Planning_in_Short_Sea_Shipping.html": ["Research", "Maritime"],
    "2023-12-23-Using_ChatGPT_as_Utility_for_Analysis_Mendeley_Documents.html": ["Tutorial", "Research Tools"],
    "2024-03-24-iHelm_Project_for_Improving_Energy_Efficiency_in_Short_Sea_Shipping.html": ["Wrap-Up", "Maritime"],
    "2024-06-01-Future_of_Hydrogen_Supply_Chains_Lessons_from_Solar_Energy_Integration.html": ["Reflection", "Hydrogen"],
    "2024-10-05-Hydrogen_Blending_for_Sustainable_Energy.html": ["Research", "Hydrogen"],
    "2025-04-04-Interactive_game_theory_tool_for_allocation_profits_in_a_simple_energy_system.html": ["Interactive Tool", "Markets & Policy"],
    "2025-04-06-Interactive_Tool_for_Long_Term_Planning_of_Energy_Assets.html": ["Interactive Tool", "Energy System Modeling"],
    "2025-05-06-Decarbonizing_Residential_Heating_in_the_North_of_Tyne.html": ["Research", "Energy System Modeling"],
    "2025-06-09-Interactive_Levelized_Cost_of_Thermal_Energy_(LCOT)_Calculator.html": ["Interactive Tool", "Energy System Modeling"],
    "2025-10-27- Game_Theory_for_HI_ACT_GB.html": ["Research", "Markets & Policy", "Hydrogen"],
    "2025-12-17-Interactive_Navigator_Policy_CO2_CfD_Sensitivity.html": ["Interactive Tool", "Markets & Policy"],
    "2026-03-22-Tools_for_Energy_Systems_Modeling_and_Analysis.html": ["Tutorial", "Energy System Modeling"],
    "2026-05-07-HI_ACT_Project_Hydrogen_Integration_for_Accelerated_Energy_Transition_in_GB.html": ["Wrap-Up", "Hydrogen", "Markets & Policy"],
    "2026-10-28-pypsa-libya-decarbonization.html": ["Research", "Energy System Modeling", "Hydrogen"],
    "2026-11-03-industrial-capacity-expansion-modeling.html": ["Tutorial", "Energy System Modeling"],
    "2026-11-13-Mendeley-analytics-dashboard.html": ["Interactive Tool", "Research Tools"],
    "2026-11-14-OpenAlex-review-dashboard.html": ["Interactive Tool", "Research Tools"],
    "2026-12-03-ireland-3node-stochastic-spineopt.html": ["Tutorial", "Energy System Modeling"],
    "2026-12-10-opf-gnn-shap-market-merit-adaptive-control-300bus.html": ["Research", "Grid & AI", "XAI-GNN-OPF"],
}

posts = Path("_posts")
for name, tags in TAGS.items():
    path = posts / name
    if not path.exists():
        print(f"NOT FOUND: {name}")
        continue
    raw = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    if not lines or lines[0].strip() != "---":
        print(f"NO FRONT MATTER: {name}")
        continue
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        print(f"UNCLOSED FRONT MATTER: {name}")
        continue
    if any(l.lstrip().startswith(("tags:", "tag:")) for l in lines[1:end]):
        print(f"SKIPPED (already tagged): {name}")
        continue
    tag_line = "tags: [" + ", ".join(f'"{t}"' for t in tags) + "]"
    lines.insert(end, tag_line)
    path.write_bytes(nl.join(lines).encode("utf-8"))
    print(f"tagged: {name}  ->  {tag_line}")
