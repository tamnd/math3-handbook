---
title: "Liên hệ: các tập mở của $\\mathbb{R}^n$"
source: content/G1-topology/01-spaces-and-bases/06-tsp-euclidean.md
source_hash: "a4c1a49e"
translator: agent
reviewed_by: ""
---

Mục này nối chương với các tập mở của $\mathbb{R}^n$ trong N2. Các chương sau không phụ thuộc vào nó.

## Các tập mở của $\mathbb{R}^n$ {#sec:tsp-link-n2 link=N2}

N2 gọi một tập $U \subseteq \mathbb{R}^n$ là [[open-set|mở]] khi mỗi điểm của nó là tâm của một hình cầu nằm trong $U$ (@def:open-set). Theo @prop:top-unions-intersections, các hợp và các giao hữu hạn của các tập này là mở, và $\emptyset$ và $\mathbb{R}^n$ là mở. Vậy chúng tạo thành một tôpô trên $\mathbb{R}^n$, tôpô chuẩn, và các hình cầu là một cơ sở của nó.

Các khái niệm khác của N2 khớp với chương này. Các [[closed-set|tập đóng]] của @def:closed-set là các phần bù của các tập mở. [[interior|Phần trong]] của @def:interior là hợp của các tập mở nằm trong một tập, và [[closure|bao đóng]] của @def:closure là giao của các tập đóng chứa tập đó, như @prop:top-interior-closure cho thấy. Vậy một định lý của chương này về một không gian tôpô đúng cho $\mathbb{R}^n$ với các nghĩa của N2.

N2 cũng dùng các hình cầu của chuẩn max, vốn là các hình lập phương mở. Mỗi hình cầu Euclid quanh một điểm chứa một hình lập phương quanh điểm đó, và mỗi hình lập phương chứa một hình cầu. Theo @prop:tsp-finer-bases, hai cơ sở này sinh ra cùng một tôpô. Với $n = 2$, các hình lập phương là các tích $(a, b) \times (c, d)$ của các khoảng mở.

::: check chk:tsp-link-n2
1. Tập $\{(x, y) : x > 0\}$ có mở trong tôpô chuẩn của $\mathbb{R}^2$ không? Tìm một tập cơ sở quanh $(1, 5)$ nằm trong nó.
2. Các hình cầu có bán kính nhỏ hơn $1$ có cũng tạo thành một cơ sở của tôpô chuẩn của $\mathbb{R}^n$ không?
:::
