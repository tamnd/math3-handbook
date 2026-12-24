---
title: Tóm tắt
source: content/N3-real-analysis/02-open-closed/summary.md
source_hash: "cc3bb793"
translator: agent
reviewed_by: ""
---

- Một tập $U$ của một không gian mêtric là mở khi mỗi điểm của nó là tâm của một hình cầu nằm trong $U$ (@def:mtop-open-set). Mỗi hình cầu mở là mở, mỗi hợp các tập mở là mở, và mỗi giao hữu hạn các tập mở là mở (@thm:mtop-open-set-algebra). Trong mêtric rời rạc, mỗi tập đều mở.
- Một dãy $x_n$ hội tụ về $x$ khi $d(x_n, x) \to 0$ (@def:mtop-limit). Giới hạn là duy nhất, và các dãy hội tụ thì bị chặn. Trong $\ell^\infty$, sự hội tụ theo từng tọa độ không kéo theo sự hội tụ, và trong $B(X)$, sự hội tụ chính là sự hội tụ đều.
- Một tập là đóng khi phần bù của nó là mở. Nó là đóng khi và chỉ khi nó chứa giới hạn của các dãy hội tụ của nó (@thm:mtop-closed-sequential), và khi và chỉ khi nó chứa các điểm giới hạn của nó. Một tập có đóng hay không có thể phụ thuộc vào mêtric.
- Phần trong của $A$ là tập mở lớn nhất nằm trong $A$, bao đóng $\overline{A}$ là tập đóng nhỏ nhất bao quanh $A$, và bao đóng là tập các giới hạn của các dãy trong $A$ (@thm:mtop-closure-limits). Bao đóng của một hình cầu mở có thể nhỏ hơn hình cầu đóng.
- Một tập là trù mật khi bao đóng của nó là toàn bộ không gian, và một không gian là khả li khi nó có một tập trù mật đếm được. Các không gian $\mathbb{R}^n$, $\ell^1$ và $C[a, b]$ là khả li, còn $\ell^\infty$ thì không (@thm:mtop-linf-not-separable).
- Hai mêtric là tương đương khi chúng có cùng các tập mở, điều này xảy ra khi và chỉ khi chúng có cùng các dãy hội tụ (@prop:mtop-equivalent-same-open). Các mêtric so sánh được thì tương đương, còn các mêtric $d$ và $d/(1 + d)$ tương đương nhưng không nhất thiết so sánh được.
- Một tập là mở trong một không gian con $Y$ khi và chỉ khi nó là vết trên $Y$ của một tập mở của $X$ (@prop:mtop-relatively-open). Vậy $[0, 1)$ là mở trong $[0, 1]$, và mỗi tập con của $\mathbb{Z}$ là mở trong $\mathbb{Z}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_n \to x$ | dãy $x_n$ hội tụ về $x$ trong một không gian mêtric, $d(x_n, x)$ dần tới 0 | @sec:mtop-convergence |
| $\operatorname{int} A$ | phần trong của một tập $A$ của một không gian mêtric, tập các tâm của các hình cầu nằm trong $A$ | @sec:mtop-closure |
| $\overline{A}$ | bao đóng của một tập $A$ của một không gian mêtric, tập các điểm có khoảng cách 0 tới $A$ | @sec:mtop-closure |
| $\partial A$ | biên của một tập $A$ của một không gian mêtric, bao đóng của $A$ bỏ đi phần trong của nó | @sec:mtop-closure |
| $B_Y(y, r)$ | hình cầu mở bán kính $r$ quanh một điểm $y$ của một không gian con $Y$, vết trên $Y$ của hình cầu của $X$ | @sec:mtop-subspaces |
