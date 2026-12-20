---
title: Đại số đơn tâm và nhóm Brauer
source: content/A6-modules/13-central-simple-algebras/index.md
source_hash: "e5d70537"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$, các đại số đơn tâm là $M_n(\mathbb{R})$ và $M_n(\mathbb{H})$. Sai khác cỡ của các ma trận, chỉ có hai đại số, $\mathbb{R}$ và $\mathbb{H}$, và tích tensor nhân chúng như trong nhóm $\mathbb{Z}/2$, với $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{H} \cong M_4(\mathbb{R})$ (@fig:csa-opening). Chương này xây dựng nhóm này, nhóm Brauer, cho mỗi trường, với định lý Skolem-Noether và định lý tâm hóa tử kép làm công cụ. Chương bắt đầu với các đại số quaternion $(a, b)_k$.

::: figure fig:csa-opening {fig=a6-csa-opening width=0.8}
Nhóm Brauer của $\mathbb{R}$. Mỗi điểm là một lớp các đại số đơn tâm: $[\mathbb{R}]$ chứa các vành $M_n(\mathbb{R})$, và $[\mathbb{H}]$ chứa các vành $M_n(\mathbb{H})$. Bảng cho tích $[A][B] = [A \otimes_{\mathbb{R}} B]$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong một đại số quaternion, và xác định nó là một vành chia hay là $M_2(k)$;
- chứng minh rằng mỗi tự đẳng cấu của một đại số đơn tâm là tự đẳng cấu trong, và viết các tự đẳng cấu của $\mathbb{H}$ dưới dạng các phép quay;
- tìm các tâm hóa tử và các trường con tối đại bằng định lý tâm hóa tử kép;
- tính toán trong nhóm Brauer, và tìm $\operatorname{Br}(\mathbb{R})$, $\operatorname{Br}(\mathbb{C})$ và $\operatorname{Br}(\mathbb{F}_q)$;
- chứng minh rằng một vành chia hữu hạn là một trường, và phân rã một đại số quaternion trên $\mathbb{F}_p$ bằng một thuật toán.

## Kiến thức cần có

Bạn cần [[simple-ring|các vành đơn]] và định lý Wedderburn của Chương 11 (@def:artw-simple-ring, @thm:artw-matrix-simple, @thm:artw-wedderburn, @cor:artw-closed), [[tensor-product-algebras|tích tensor của các đại số]] của Chương 5 (@thm:tnsm-algebra, @thm:tnsm-free) và [[clifford-algebra|các đại số Clifford]] của Chương 8 (@def:talg-clifford-algebra). Từ A4, bạn cần các quaternion (@sec:rng-examples), và từ A3, bạn cần [[class-equation|phương trình lớp]] (@thm:act-class-equation). Mục 13.2 dùng một bao đóng đại số của $k$, từ A5 (@thm:aclo-existence).
