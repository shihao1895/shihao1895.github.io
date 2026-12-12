---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<style>
a {
  text-decoration: none !important;
}
a:hover {
  text-decoration: underline;
}
</style>

<style>
.edu {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}
.edu img {
  width: 110px;
  margin-right: 16px;
}
.edu div {
  font-size: 15px;
  line-height: 1.5;
}
.edu strong {
  font-weight: 600;
}
.edu a {
  color: #1a4bb3;
  text-decoration: none;
}
.edu a:hover {
  text-decoration: underline;
}
</style>

<style>
.badge {
  font-size: 13px !important;
}
</style>


<span class='anchor' id='about-me'></span>

My name is **Hao Shi (石昊)**, a first-year Ph.D. student at [HKU MMLab](https://mmlab.hk), where I am advised by Prof. [Ping Luo](https://scholar.google.com/citations?user=aXdjxb4AAAAJ).

Previously, I received my Master's degree from Tsinghua University [LeapLab](https://www.leaplab.ai), where I was advised by Prof. [Gao Huang](https://scholar.google.com/citations?user=-P9LwcgAAAAJ) and Dr. [Xiangyu Zhang](https://scholar.google.com/citations?user=yuB-cfoAAAAJ).

My research focuses on Embodied AI, Robot Learning, Agentic Robotics and VLA, aiming to build foundation models for general robotic systems.


<!-- # 🔥 News

- *2022.02*: &nbsp;🎉🎉 Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet. 
- *2022.02*: &nbsp;🎉🎉 Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet.  -->


# 📝 Research
{: #research}

{% assign scholar_snapshot = site.data.google_scholar %}
<p class="citation-badge-row">
  <a class="citation-badge" href="{{ site.author.googlescholar | escape }}">
    <span>Citation</span>
    <span class="citation-badge__count" id="total_cit" aria-live="polite"{% if scholar_snapshot %} title="Citation count as of {{ scholar_snapshot.updated | date: '%Y-%m-%d' }}"{% endif %}>{{ scholar_snapshot.citedby }}</span>
  </a>
</p>

## Papers
<div class="paper-filter" role="group" aria-label="Filter publications">
  <button class="paper-filter__button is-active" type="button" data-filter="all">All</button>
  <button class="paper-filter__button" type="button" data-filter="lead">First / Co-first Author</button>
</div>

<div class="paper-list" markdown="1">

<div class='paper-box paper-box--lead'><div class='paper-box-image'><div><div class="badge">Under Review 2026</div><img src='images/papers/memoryvla_pp.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**MemoryVLA++: Temporal Modeling via Memory and Imagination in Vision-Language-Action Models**

**Hao Shi**, Weiye Li, Bin Xie, Yulin Wang, Renping Zhou, Tiancai Wang, Xiangyu Zhang, Ping Luo, Gao Huang✉

Under Review 2026 |
[Paper](https://arxiv.org/abs/2606.09827) |
[Code](https://github.com/shihao1895/MemoryVLA) |
[Homepage](https://shihao1895.github.io/MemoryVLA-PP-Web) |
[Huggingface](https://huggingface.co/collections/shihao1895/memoryvla)

- MemoryVLA++ is the extended journal version of MemoryVLA, advancing it from past-only memory modeling to full temporal modeling with both past memory and future imagination.
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Under Review 2026</div><img src='images/papers/simple_wam.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**What Makes World Action Models Generalize? An Empirical Study of Test-Time Future Modeling**

Renping Zhou\*, Zanlin Ni\*, Zihao Fan, Guohao Fu, Zeyu Liu, **Hao Shi**, Jie Zhang, Chi Bene Chen, Yang Yue, Xueyang Fu, Gao Huang✉

Under Review 2026 |
[Paper](https://arxiv.org/abs/2609.34981) |
[Code](https://github.com/LeapLabTHU/Simple-WAM) |
[Homepage](https://zrporz.github.io/Simple-WAM-Web) |
[Huggingface](https://huggingface.co/rpzhou/Simple-WAM)

- Future conditioning, rather than clean future generation, is what makes World Action Models generalize. Simple-WAM uses a single pass over fully noised future tokens, achieving stronger generalization while retaining efficiency.
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Under Review 2026</div><img src='images/papers/rmbench.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**RMBench: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design**

Tianxing Chen\*, Yuran Wang\*, Mingleyang Li\*, Yan Qin\*, **Hao Shi**, Zixuan Li, Yifan Hu, Yingsheng Zhang, Kaixuan Wang, Yue Chen, Hongcheng Wang, Renjing Xu, Ruihai Wu, Yao Mu, Yaodong Yang, Hao Dong✉, Ping Luo✉

Under Review 2026 |
[Paper](https://arxiv.org/abs/2603.01229) |
[Code](https://github.com/RoboTwin-Platform/RMBench) |
[Homepage](https://rmbench.github.io) |
[Huggingface](https://huggingface.co/datasets/TianxingChen/RMBench)

- RMBench is a memory-oriented benchmark built on the RoboTwin, and it also provides a memory-enhanced hierarchical VLA model, Mem-0.
</div>
</div>


<div class='paper-box paper-box--lead'><div class='paper-box-image'><div><div class="badge">ICLR 2026</div><img src='images/papers/memoryvla.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**MemoryVLA: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation**

**Hao Shi**, Bin Xie, Yingfei Liu, Lin Sun, Fengrong Liu, Tiancai Wang, Erjin Zhou, Haoqiang Fan, Xiangyu Zhang, Gao Huang✉

**ICLR 2026** |
**CVPR 2026 Workshop <span style="color:red">Oral</span>** |
[Paper](https://arxiv.org/abs/2508.19236) |
[Code](https://github.com/shihao1895/MemoryVLA) |
[Homepage](https://shihao1895.github.io/MemoryVLA) |
[Huggingface](https://huggingface.co/collections/shihao1895/memoryvla)

- MemoryVLA is among the early works to explore memory in VLA models, introducing a hippocampus-inspired memory to capture temporal dependencies. It has since been <span style="color:red">cited over 400 times</span>, including by [Physical Intelligence](https://www.pi.website/).
</div>
</div>


<div class='paper-box paper-box--lead'><div class='paper-box-image'><div><div class="badge">AAAI 2026 (Oral)</div><img src='images/papers/spatial_actor.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**SpatialActor: Exploring Disentangled Spatial Representations for Robust Robotic Manipulation**

**Hao Shi**, Bin Xie, Yingfei Liu, Yang Yue, Tiancai Wang, Haoqiang Fan, Xiangyu Zhang, Gao Huang✉

**AAAI 2026 <span style="color:red">Oral</span> (Accept rate≈4%)** |
[Paper](https://arxiv.org/abs/2511.09555) |
[Code](https://github.com/shihao1895/SpatialActor) |
[Homepage](https://shihao1895.github.io/SpatialActor) |
[Huggingface](https://huggingface.co/collections/shihao1895/spatialactor)

- SpatialActor is a disentangled spatial representations framework for robust robotic manipulation.
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IROS 2026</div><img src='images/papers/geovla.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**GeoVLA: Enpowering 3D Representations in Vision-Language-Action Models**

Lin Sun\*, Bin Xie\*, Yingfei Liu, **Hao Shi**, Tiancai Wang, Jiale Cao✉

**IROS 2026 <span style="color:red">Best Paper Award on Cognitive Robotics Finalist</span>** |
[Paper](https://arxiv.org/abs/2508.09071) |
[Code](https://github.com/linsun449/geovla.code) |
[Homepage](https://linsun449.github.io/GeoVLA)

- GeoVLA is a unified VLA framework that bridges 2D semantics and 3D geometry.

</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2026 Findings</div><img src='images/papers/deground.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**DEGround: An Effective Baseline for Ego-centric 3D Visual Grounding with a Homogeneous Framework**

Yani Zhang\*, Dongming Wu\*, **Hao Shi**, Yingfei Liu, Tiancai Wang, Haoqiang Fan, Xingping Dong✉

**CVPR 2026 Findings** |
[Paper](https://arxiv.org/abs/2506.05199) |
[Code](https://github.com/zyn213/DEGround)

- DEGround is an embodied perception framework for 3D grounding, achieving 1st place on EmbodiedScan. 
</div>
</div>


<div class='paper-box paper-box--lead'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/papers/densegrounding.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**DenseGrounding: Improving Dense Language-Vision Semantics for Ego-centric 3D Visual Grounding**

Henry Zheng\*, **Hao Shi\***, Qihang Peng, Yong Xien Chng, Rui Huang, Yepeng Weng, Zhongchao Shi, Gao Huang✉

*: equal contribution, ✉: corresponding author.

**ICLR 2025** |
**CVPR 2024 Workshop <span style="color:red">Oral</span>** |
[Paper](https://arxiv.org/abs/2505.04965) |
[Code]()

- DenseGrounding is an embodied perception framework for multi-view 3D visual grounding, which won the <span style="color:red">1st Place and Innovation Award</span> in CVPR 2024 Autonomous Grand Challenge ($9000).
</div>
</div>


<div class='paper-box paper-box--lead'><div class='paper-box-image'><div><div class="badge">NeurIPS 2023</div><img src='images/papers/oldm.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**Open Compound Domain Adaptation with Object Style Compensation for Semantic Segmentation**

Tingliang Feng\*, **Hao Shi\***, Xueyang Liu, Wei Feng, Liang Wan, Yanlin Zhou, Di Lin✉

*: equal contribution, ✉: corresponding author.

**NeurIPS 2023** |
[Paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/c74a3a6f44a44b204e26b1a6d7fe4a66-Abstract-Conference.html) |
[Code]()

- We propose a memory-bank-based object-style compensation method for open compound domain adaptation.
</div>
</div>

</div>

<script>
document.addEventListener('DOMContentLoaded', function () {
  var buttons = document.querySelectorAll('.paper-filter__button');
  var papers = document.querySelectorAll('.paper-list .paper-box');

  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      var filter = button.getAttribute('data-filter');

      buttons.forEach(function (item) {
        item.classList.toggle('is-active', item === button);
      });

      papers.forEach(function (paper) {
        var shouldShow = filter === 'all' || paper.classList.contains('paper-box--lead');
        paper.classList.toggle('is-hidden', !shouldShow);
      });
    });
  });
});
</script>

## Industry Projects

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report 2026</div><img src='images/papers/physical_rsi.png' alt="sym" width="100%" style="aspect-ratio: 16 / 9; object-fit: fill;"></div></div>
<div class='paper-box-text' markdown="1">

**PhysicalRSI: Recursive Self-Harness for Scaling Embodied Skills**

PhysicalRSI Team

Technical Report 2026 |
[Code](https://github.com/PhysicalRSI/PhysicalRSI) |
[Homepage](https://mmlab.hk/research/PhysicalRSI)

- PhysicalRSI is an open research framework for recursive self-improvement of embodied agentic systems that learn and refine robot skills through interaction with environments. It ranks #1 on the RoboDojo leaderboard.
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Technical Report 2025</div><img src='images/papers/dexbotic.jpeg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

**Dexbotic: Open-Source Vision-Language-Action Toolbox**

Dexbotic Team

Technical Report 2025 |
[Paper](https://arxiv.org/abs/2510.23511/v1) |
[Code](https://github.com/Dexmal/dexbotic) |
[Homepage](https://dexbotic.com) |
[Huggingface](https://huggingface.co/collections/Dexmal/dexbotic)

- Dexbotic is an open-source VLA codebase, similar to MMDetection, that unifies mainstream VLA frameworks and benchmarks, provides strong pretrained models, and has received <span style="color:red">3200+ GitHub stars</span>.
</div>
</div>


# 🎖 Awards
**Academic Awards**
- *2026.10,*  NeurIPS Top Reviewer Award.
- *2026.09,*  IROS 2026 <span style="color:red">Best Paper Award on Cognitive Robotics Finalist</span>
- *2026.06,*  Tsinghua University Outstanding Master's Thesis Award. (**Top 5%**)
- *2026.06,*  3rd Prize in CVPR 2026 ManiSkill-ViTac Challenge.
- *2026.05,*  ICML Gold Reviewer Award.
- *2026.01,*  Tsinghua University Deng Feng Fund.
- *2024.06,*  **1st Place** and **Innovation Award** in CVPR 2024 Autonomous Grand Challenge, Embodied 3D Grounding Track. (<span style="color:red">1/154 submission, $9000</span>) 

**Scholarship & Honor**
- *2026.06,*  Beijing Outstanding Graduate Award. (<span style="color:red">Only 1 Master</span> in Dept. Automation, THU)
- *2025.11,*  Minghong Scholarship, Tsinghua University Comprehensive Excellence 1st Prize. (Top 10%)
- *2024.11,*  Philobiblion Scholarship, Tsinghua University Comprehensive Excellence 1st Prize. (Top 10%)
- *2023.11,*  CXMT Scholarship, Tsinghua University Comprehensive Excellence 1st Prize. (Top 10%)
- *2023.06,*  Tianjin University Outstanding Bachelor’s Thesis Award. 
<!-- - *2023.06,*  Tianjin University Outstanding Graduate Award.  -->
- *2021.12,*  Huawei Intelligent Base Scholarship, Ministry of Education-Huawei Intelligent Base Future Star. 


# 📖 Education
<div class="edu">
  <img src="images/hku_logo.png" alt="The University of Hong Kong">
  <div>
    <strong>2026.09 – 2030.06 (expected)</strong><br>
    Ph.D. @ <a href="https://mmlab.hk">MMLAB</a>, HKU, Hong Kong.<br>
    Advisor: Prof. <a href="https://scholar.google.com/citations?user=aXdjxb4AAAAJ">Ping Luo</a><br>
  </div>
</div>

<div class="edu">
  <img src="images/thu_logo.png" alt="Tsinghua University">
  <div>
    <strong>2023.09 – 2026.06</strong><br>
    M.Eng. @ <a href="https://www.leaplab.ai">LeapLab</a>, Tsinghua University, Beijing.<br>
    Advisors: Prof. <a href="https://scholar.google.com/citations?user=-P9LwcgAAAAJ">Gao Huang</a> and Dr. <a href="https://scholar.google.com/citations?user=yuB-cfoAAAAJ">Xiangyu Zhang</a><br>
  </div>
</div>

<div class="edu">
  <img src="images/tju_logo.png" alt="Tianjin University">
  <div>
    <strong>2020.06 – 2023.06</strong><br>
    B.Eng. in Computer Science, Tianjin University.<br>
    Academic advisor: Prof. <a href="https://scholar.google.com/citations?user=rW0r-hMAAAAJ">Di Lin</a><br>
  </div>
</div>

<div class="edu">
  <img src="images/tju_logo.png" alt="Tianjin University">
  <div>
    <strong>2019.09 – 2020.06</strong><br>
    B.Eng. student in Materials Science, Tianjin University.
  </div>
</div>


# 💻 Internship
<div class="edu">
  <div style="display: flex; align-items: center; margin-right: 16px;">
    <img src="images/kinetixai_logo.png" alt="Kinetix AI" style="width: 90px;">
  </div>
  <div>
    <strong>2026.09 – present</strong><br>
    <strong>Kinetix AI</strong>, Algorithm and Data R&D Department, Shenzhen<br>
    Mentors:
    <a href="https://scholar.google.com/citations?user=aXdjxb4AAAAJ">Ping Luo</a> and
    <a href="https://scholar.google.com/citations?user=gHy232gAAAAJ">Yanming Shao</a>
  </div>
</div>

<div class="edu">
  <div style="display: flex; align-items: center; margin-right: 16px;">
    <img src="images/dexmal_logo.png" alt="Dexmal" style="width: 90px;">
  </div>
  <div>
    <strong>2025.03 – 2026.08</strong><br>
    <strong>Dexmal</strong>, Embodied Foundation Algorithm Group, Beijing<br>
    Mentors:
    <a href="https://scholar.google.com/citations?user=YI0sRroAAAAJ">Tiancai Wang</a>,
    <a href="https://scholar.google.com/citations?user=pF9KA1sAAAAJ">Yingfei Liu</a> and
    <a href="https://scholar.google.com/citations?user=em-nmLIAAAAJ">Bin Xie</a>
  </div>
</div>

<div class="edu">
  <div style="display: flex; align-items: center; margin-right: 16px;">
    <img src="images/megvii_logo.png" alt="MEGVII" style="width: 90px;">
  </div>
  <div>
    <strong>2024.08 – 2025.02</strong><br>
    <strong>MEGVII</strong>, Foundation Model Group, Beijing<br>
    Mentors:
    <a href="https://scholar.google.com/citations?user=YI0sRroAAAAJ">Tiancai Wang</a> and
    <a href="https://scholar.google.com/citations?user=pF9KA1sAAAAJ">Yingfei Liu</a>
  </div>
</div>


# 💬 Invited Talks
- *2026.06,*  invited talk about MemoryVLA, [CVPR 2026 MARS Workshop](https://mars-eai.github.io/CVPR-SCI-MARS-Webpage), Denver
- *2026.01,*  invited talk about SpatialActor, [AAAI 2026 Main Conference](https://aaai.org/conference/aaai/aaai-26), Singapore
- *2025.09,*  invited talk about MemoryVLA, [3D视觉工坊](https://mp.weixin.qq.com/s/m6aFuOkS-GTIxwEHro56BQ), Online
- *2025.09,*  invited talk about MemoryVLA, [具身智能之心](https://mp.weixin.qq.com/s/MNapDpvpS2zQ7zGML08rrA), Online
- *2024.06,*  invited talk about DenseGrounding, [CVPR 2024 Workshop on Foundation Models for Autonomous Systems](https://opendrivelab.com/cvpr2024/workshop), Seattle
- *2024.06,*  invited talk about DenseGrounding, [Technical Seminar on End-to-End Embodied Agent](https://starleague.ai/event2024), Shanghai


# 🎓 Service
**Reviewer / PC Member**
- Machine Learning: TPAMI, ICML, ICLR, NeurIPS, CVPR, ICCV, AAAI, TMLR
- Robotics: ICRA, IROS, CoRL, RAL, TRL

**Academic Service Awards**
- ICML Gold Reviewer Award
- NeurIPS Top Reviewer Award
