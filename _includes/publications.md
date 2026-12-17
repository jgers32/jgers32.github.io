<h2 id="publications" style="margin: 25px 0px 15px !important;">Selected Publications</h2>

<p>Please refer to my <a href="https://scholar.google.com/citations?user=prJY8nAAAAAJ&hl=en&oi=ao/">Google Scholar</a> for a comprehensive list.<br></p>
 
<div class="publications">
<ol class="bibliography">

{% for link in site.data.publications.main %}

<li>
<div class="pub-row" style="margin-top: -1em;">
  <div class="col-sm-3 abbr" style="position: relative;padding-right: 10px;padding-left: 5px;">
    {% if link.image %} 
    <img src="{{ link.thumbnail | default: link.image }}" class="teaser img-fluid z-depth-1" alt="{{ link.title }}">
    {% endif %}
  </div>
  <div class="col-sm-9" style="position: relative;padding-right: 10px;padding-left: 20px; font-size: 16px !important;">
      <div class="title"><a href="{{ link.pdf }}">{{ link.title }}</a></div>
      <div class="author">{{ link.authors }}</div>
      <div class="periodical">{% if link.conference_short %}<span class="venue-short">[{{ link.conference_short }}]</span> {% endif %}<em>{{ link.conference }}</em>
      </div>
    <div class="links">
      {% if link.pdf %} 
      <a href="{{ link.pdf }}" class="btn btn-sm z-depth-0" role="button" target="_blank" style="font-size:12px;">PDF</a>
      {% endif %}
      {% if link.poster %} 
      <a href="{{ link.poster }}" class="btn btn-sm z-depth-0" role="button" target="_blank" style="font-size:12px;">Poster</a>
      {% endif %}
      {% if link.code %} 
      <a href="{{ link.code }}" class="btn btn-sm z-depth-0" role="button" target="_blank" style="font-size:12px;">Code</a>
      {% endif %}
      {% if link.page %} 
      <a href="{{ link.page }}" class="btn btn-sm z-depth-0" role="button" target="_blank" style="font-size:12px;">Project Page</a>
      {% endif %}
      {% if link.bibtex %} 
      <a href="{{ link.bibtex }}" class="btn btn-sm z-depth-0" role="button" target="_blank" style="font-size:12px;">BibTex</a>
      {% endif %}
      {% if link.status %} 
      <em class="pub-status">{{ link.status }}</em>
      {% endif %}
      {% if link.award %} 
      <strong class="pub-award">🏆 {{ link.award }}</strong>
      {% endif %}
      {% if link.others %} 
      {{ link.others }}
      {% endif %}
    </div>
  </div>
</div>
</li>

<br>

{% endfor %}

</ol>
</div>
<!-- 5/9/2025: removing this section so website only has selected peer-reviewed publications... RIP! -->
<!-- <h4 style="margin: -15px 0px -15px;"><i>Other Articles</i></h4> 

</ol>
</div>-->
