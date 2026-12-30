---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/summary.md
source_hash: "2cc770ed"
translator: agent
reviewed_by: ""
---

- Một đại số là một cấu trúc của một ngôn ngữ bậc nhất không có ký hiệu quan hệ. Các tập con đóng của một đại số lập thành một dàn đại số (@prop:alc-sg-algebraic).
- Một tương đẳng là một quan hệ tương đương tương thích với các phép toán. Các tương đẳng đúng là các hạt nhân của các đồng cấu. Với các nhóm và các vành, một lớp xác định một tương đẳng (@prop:alc-rings-ideals). Với các dàn, một lớp không nhất thiết xác định tương đẳng (@ex:alc-n5-congruences).
- Một quan hệ tương đương là một tương đẳng khi và chỉ khi các phép tịnh tiến cơ bản tương thích với nó (@lem:alc-one-place). Mô tả của Mal'cev: $\operatorname{Cg}(a, b)$ gồm các cặp được nối bởi các xích ảnh $\{p(a), p(b)\}$ qua các đa thức một ngôi (@prop:alc-principal).
- Các định lý đẳng cấu thứ nhất, thứ hai và thứ ba và định lý tương ứng đúng với mọi đại số (@thm:alc-isomorphism, @prop:alc-correspondence).
- $\operatorname{Con} A$ là một dàn con đầy đủ của $\operatorname{Eq}(A)$ và là một dàn đại số, có các phần tử compact là các tương đẳng sinh bởi tập hữu hạn (@thm:alc-con-algebraic). Mỗi dàn đại số là một dàn tương đẳng (@thm:alc-gratzer-schmidt, chỉ phát biểu). Ngày 29 tháng 12 năm 2026, câu hỏi mỗi dàn hữu hạn có phải là dàn tương đẳng của một đại số hữu hạn hay không chưa có câu trả lời đã được phản biện (@rem:alc-flrp).
- $A \cong B \times C$ khi và chỉ khi $A$ có một cặp tương đẳng nhân tử với các đại số thương $B$ và $C$ (@prop:alc-factor).
- Một đại số là bất khả quy trực tiếp con khi và chỉ khi nó có một monolith, tức là trong các tương đẳng khác $\Delta$ của nó có một tương đẳng nhỏ nhất (@prop:alc-si-monolith). Mỗi đại số là một tích trực tiếp con của các đại số thương bất khả quy trực tiếp con, theo bổ đề Zorn (@thm:alc-birkhoff-subdirect). Đại số Boole bất khả quy trực tiếp con duy nhất là $\mathbf{2}$ (@ex:alc-si-boolean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Sg}^A(X)$ | tập con đóng của $A$ sinh bởi $X$ | @sec:alc-algebras |
| $\ker h$ | hạt nhân của $h$, các cặp có cùng ảnh | @sec:alc-homomorphisms-products |
| $\pi_i$ | phép chiếu của một tích lên nhân tử $A_i$ của nó | @sec:alc-homomorphisms-products |
| $\operatorname{Con} A$ | dàn các tương đẳng của $A$ | @sec:alc-congruences |
| $\Delta_A$ | quan hệ bằng nhau trên $A$ | @sec:alc-congruences |
| $\nabla_A$ | quan hệ $A^2$ | @sec:alc-congruences |
| $A/\theta$, $a/\theta$ | đại số thương, và lớp của $a$ | @sec:alc-congruences |
| $\nu_\theta$ | ánh xạ tự nhiên $a \mapsto a/\theta$ | @sec:alc-congruences |
| $\operatorname{Cg}^A(X)$, $\operatorname{Cg}^A(a, b)$ | tương đẳng sinh bởi $X$, và tương đẳng chính | @sec:alc-congruences |
| $B^\theta$ | các phần tử có quan hệ $\theta$ với ít nhất một phần tử của $B$ | @sec:alc-isomorphism-theorems |
| $\varphi/\theta$ | tương đẳng của $A/\theta$ cho bởi $\varphi \supseteq \theta$ | @sec:alc-isomorphism-theorems |
| $\operatorname{Eq}(A)$ | dàn các quan hệ tương đương trên $A$ | @sec:alc-congruence-lattices |
| $\theta \circ \varphi$ | tích quan hệ, trước hết là $\theta$ và sau đó là $\varphi$ | @sec:alc-congruence-lattices |
| $A \leq_{\mathrm{sd}} \prod A_i$ | $A$ là một tích trực tiếp con của các $A_i$ | @sec:alc-subdirect |
| $\mu$ | monolith (tương đẳng nhỏ nhất khác $\Delta$) của một đại số bất khả quy trực tiếp con | @sec:alc-subdirect |
| $\mathbb{Z}(p^\infty)$ | nhóm các căn phức của đơn vị có cấp là một lũy thừa của $p$ | @sec:alc-subdirect |
