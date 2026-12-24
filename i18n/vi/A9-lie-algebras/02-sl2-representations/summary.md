---
title: "Tóm tắt"
source: content/A9-lie-algebras/02-sl2-representations/summary.md
source_hash: "922c1aa9"
translator: agent
reviewed_by: ""
---

- Trong một môđun của $\mathfrak{sl}_2$, $e$ nâng trị riêng của $h$ thêm $2$ và $f$ hạ nó đi $2$ (@prop:sltw-raise-lower). Quy tắc cho $[e, f^k]$ là @lem:sltw-commutation.
- Mọi môđun khác không hữu hạn chiều trên $\mathbb{C}$ có một vectơ nguyên thủy (@prop:sltw-primitive-exists). Vectơ này sinh ra một chiếc thang với tác động @eq:sltw-action.
- Các môđun bất khả quy hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ là các môđun $V(m)$ với $m \ge 0$, trong đó $\dim V(m) = m + 1$ (@thm:sltw-classification).
- Các trọng là các số nguyên, và các bội của chúng đối xứng và đơn đỉnh trong mỗi tính chẵn lẻ (@prop:sltw-symmetric). $V(m)$ xuất hiện $\dim V_m - \dim V_{m+2}$ lần, và có $\dim V_0 + \dim V_1$ hạng tử (@cor:sltw-count).
- Một bộ ba sl2 là một bản sao của $\mathfrak{sl}_2$ trong $L$ (@def:sltw-triple). Hai bộ ba trong $\mathfrak{sl}_3$ tách môđun phụ hợp của nó theo hai cách (@prop:sltw-sl3-restrictions).
- $V(m) \otimes V(n)$ có một hạng tử $V(k)$ cho mỗi $k$ từ $\lvert m - n \rvert$ đến $m + n$ theo bước $2$ (@thm:sltw-clebsch-gordan). $S^kV(1) \cong V(k)$ (@prop:sltw-symmetric-powers).
- Toán tử $c = ef + fe + \tfrac12 h^2$ giao hoán với $\mathfrak{sl}_2$ và là $m(m + 2)/2$ trên $V(m)$ (@prop:sltw-c-central, @prop:sltw-c-scalar). Mọi môđun hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ là nửa đơn (@prop:sltw-complete-reducibility).
- Tính nửa đơn không còn đúng trong đặc số $3$ và trong số chiều vô hạn (@prop:sltw-infinite), và $\mathfrak{so}_3(\mathbb{R})$ không chứa bộ ba sl2 nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_{\lambda}$ | không gian riêng của $h$ ứng với trị riêng $\lambda$ trong một môđun $V$ của $\mathfrak{sl}_2$, tức không gian trọng của $\lambda$ | @sec:sltw-weights |
| $V(m)$ | môđun bất khả quy của $\mathfrak{sl}_2$ có số chiều $m + 1$ | @sec:sltw-irreducible |
| $c$ | toán tử $ef + fe + h^2/2$ trên một môđun của $\mathfrak{sl}_2$, giao hoán với $e$, $h$ và $f$ | @sec:sltw-casimir |
