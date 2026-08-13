---
layout: homepage
---
<style>
.custom-alert {
    padding: 1rem;
    margin-bottom: 2rem;
    border: 1px solid transparent;
    border-radius: 0.375rem;
    background-color: #e8f4ff;
    border-color: #c7e2ff;
    color: #2b5f8a; 
    text-align: center;
}

.custom-alert strong {
    font-weight: 600;
}

.affiliation-logos {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 1.5rem;
    margin: 1rem 0 2rem;
}

.affiliation-logos a {
    display: inline-flex;
    align-items: center;
}

.affiliation-logos img {
    max-height: 48px;
    width: auto;
    max-width: 100%;
}

@media (max-width: 600px) {
    .affiliation-logos {
        gap: 1rem;
    }

    .affiliation-logos img {
        max-height: 36px;
    }
}
</style>

<!-- <div class="custom-alert">
    <strong> I'm at Argonne National Lab this summer working on multimodal AI with the systems🎉 In Chicago and wanna chat research? I'll buy you a coffee!</strong>
</div> -->

## About Me 

I'm a third-year Ph.D. candidate in Electrical & Computer Engineering at the [University of Michigan][U-Mich], advised by [Prof. Pei Zhang][PEI-Lab]. My research lies at the intersection of embedded systems, sensor networks, and machine learning, with a focus on intelligent multimodal sensing systems deployed in real-world environments. I build systems that combine heterogeneous data streams (RGB, thermal, acoustic, air quality) to detect meaningful events and changes in the environments they monitor. My work spans the full sensing pipeline, from hardware prototyping and field deployment to multimodal data analysis and applied machine learning, while operating under real-world power, communication, and compute constraints. 

I'm a [DOE Computational Science Graduate Fellow][DOE-CSGF], a [NSF Center for Pandemic Insights][NSF-CPI] Graduate Researcher, a Visiting Ph.D. Researcher at [Argonne National Laboratory][ARGONNE], and Editor-in-Chief of [ACM XRDS Magazine][ACM-XRDS].

<div class="affiliation-logos">
    <a href="https://www.krellinst.org/csgf/" target="_blank" rel="noopener"><img src="/images/logos/doe-csgf.png" alt="DOE Computational Science Graduate Fellowship"></a>
    <a href="https://www.pandemicinsights.org/" target="_blank" rel="noopener"><img src="/images/logos/NSF+CPI_logo_stacked.webp" alt="NSF Center for Pandemic Insights"></a>
    <!-- <a href="https://ece.engin.umich.edu" target="_blank" rel="noopener"><img src="/images/logos/um-ece-logo.png" alt="University of Michigan ECE"></a> -->
    <a href="https://www.anl.gov/" target="_blank" rel="noopener"><img src="/images/logos/argonne.png" alt="Argonne National Laboratory"></a>
    <a href="https://xrds.acm.org" target="_blank" rel="noopener"><img src="/images/logos/xrds.jpg" alt="ACM XRDS Magazine"></a>
</div>


---

## Research Interests

- **Embedded & Mobile Computing:** wearable & field-deployed systems, low-power edge
- **Sensor Networks:** environmental monitoring, remote wildlife sensing, human health
- **Applied Machine Learning:** cross-modal fusion, edge AI, change detection

---
{% include_relative _includes/publications.md %}

---

{% include_relative _includes/news.md %}


<!-- 
## Affiliations
- [U.S. Department of Energy][DOE-CSGF] - Computational Science Graduate Fellow
- [ACM XRDS Magazine][ACM-XRDS] - Editor-in-Chief
- [NSF Center for Pandemic Insights][NSF-CPI] - Graduate Researcher
- [PiHi Samurai][PiHi] - Robotics Mentor
- [Elevate Kids][Elevate] - Board Member -->


[U-Mich]: https://ece.engin.umich.edu
[Pei-Zhang]: https://sites.google.com/view/peizhang/
[PEI-Lab]: https://peilab.eecs.umich.edu/
[DOE-CSGF]: https://www.krellinst.org/csgf/
[NSF-CPI]: https://www.pandemicinsights.org/
[ACM-XRDS]: https://xrds.acm.org
[Elevate]: https://elevatekidsplay.org
[PiHi]: https://pihisamurai.org/ 
[ARGONNE]: https://www.anl.gov/
