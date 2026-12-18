# Cyber Security Club Inductions '26

## Track 1 — Domains & Challenges

- [Track 1 Overview](/track1/)

{% assign track1_pages = site.pages | where_exp: "p", "p.path contains 'track1/'" | sort: "path" %}
{% for p in track1_pages %}
  {% if p.path != "track1/README.md" and p.name contains ".md" %}
    {% assign parts = p.path | split: "/" %}
    {% assign domain = parts[1] %}
    {% if p.name == "README.md" %}
- **[{{ domain | upcase }}]({{ p.url | relative_url }})**
    {% else %}
  - [{{ p.title | default: p.name | remove: ".md" }}]({{ p.url | relative_url }})
    {% endif %}
  {% endif %}
{% endfor %}
