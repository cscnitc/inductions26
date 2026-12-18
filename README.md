# Cyber Security Club Inductions '26

## Challenges & Tracks

{% for p in site.pages %}
  {% if p.path != "README.md" and p.path != "index.md" and p.path contains ".md" %}
- [{{ p.title | default: p.name | remove: ".md" }}]({{ p.url | relative_url }})
  {% endif %}
{% endfor %}
