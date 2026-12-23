---
title: "Bổ đề Johnson-Lindenstrauss trong C5"
source: content/P8-high-dimensional-probability/03-concentration/10-cms-link.md
source_hash: "0f2d5b77"
translator: agent
reviewed_by: ""
---

## Khoảng cách và bình phương khoảng cách {#sec:cms-c5-link link=C5}

C5, Chương 10 chứng minh @cor:cms-few-dimensions bằng một ma trận Gauss, cho các bảng dữ liệu. Ở đó kết quả này được gọi là [[johnson-lindenstrauss-lemma|bổ đề Johnson-Lindenstrauss]] (@thm:jll-lemma), và công cụ là phân phối khi bình phương (@thm:jll-chi-squared).

Ánh xạ $Gx/\sqrt k$ của C5, trong đó $G$ có $k$ hàng, giữ bình phương của các khoảng cách, sai khác một nhân tử $1 \pm \varepsilon$. Nếu bình phương của một tỉ số nằm trong $[1 - \varepsilon, 1 + \varepsilon]$ thì chính tỉ số đó cũng vậy. Do đó kết quả của C5 kéo theo @eq:cms-distances.

Ước lượng trực tiếp các mômen mũ cho một hằng số tốt hơn so với dùng sự tập trung. Với các điểm của @ex:cms-million, @prop:jll-signs với $\beta = 1$ chỉ cần $k = 17763$ hàng. Cỡ $\varepsilon^{-2} \log N$ vẫn như cũ, và không thể cải thiện (@prop:jll-lower-bound).
