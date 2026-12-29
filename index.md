---
layout: default
title: Frasch Lab
hero: true
hero_title: The health of mothers, fathers, and infants sets the stage for a lifetime of well-being.
hero_subtitle: The Frasch Lab studies the brain’s responses to asphyxia, inflammation/infection, and stress during the perinatal period.
---

<section class="home-research">
<h2>What we study</h2>
<div class="home-themes">
{% assign research = site.data.navigation.main | where: "url", "/research/" | first %}
{% for group in research.groups %}
<div>
<h3>{{ group.title }}</h3>
<p>{{ group.desc }}</p>
<ul>
{% for link in group.items %}<li><a href="{{ link.url | relative_url }}">{{ link.title }}</a></li>
{% endfor %}</ul>
</div>
{% endfor %}
</div>
</section>

<div class="home-about">
<section markdown="1">

## Our Mission

Neglecting the perinatal window has profound, multi-generational impacts on families and economies. We believe that investing in [early-life health](/research/early-life-roi/) brings the [highest ROI in healthcare](/research/impact/), which is why the Frasch Lab is dedicated to pioneering solutions through prevention and early detection.

</section>
<section markdown="1">

## About the Lab

We apply machine learning and AI frameworks to convert medical data into physiological phenotypes with individualized predictive potential.

Our work emphasizes non-invasive monitoring technologies (ECG, EEG) to identify at-risk babies, and preclinical research examining how prenatal harmful events shape [brain development](/research/brain-health/)&mdash;particularly regarding glial biology, microglia, and astrocytes relevant to neuroinflammatory and neurodegenerative diseases.

</section>
</div>

<section class="home-pi">
<div>
<h2>Dr. Martin G. Frasch, MD, PhD</h2>
<p>Principal Investigator</p>
</div>
<ul>
<li><a href="{{ '/about/' | relative_url }}">Bio and team</a></li>
<li><a href="https://scholar.google.ca/citations?user=3lacmuYAAAAJ&hl=en">Publications on Google Scholar</a></li>
<li><a href="https://github.com/martinfrasch">Code on GitHub</a></li>
<li><a href="{{ '/about/ask/' | relative_url }}">Contact</a></li>
</ul>
</section>
