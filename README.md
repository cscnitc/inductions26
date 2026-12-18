# Cyber Security Club Inductions '26

{% assign overview = site.pages | where: "path", "track1/README.md" | first %}
{{ overview.content | markdownify }}
