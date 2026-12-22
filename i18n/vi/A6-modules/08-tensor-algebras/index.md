---
title: Đại số tensor, đại số đối xứng và đại số ngoài
source: content/A6-modules/08-tensor-algebras/index.md
source_hash: "316829bf"
translator: agent
reviewed_by: ""
---

Chương này đặt tất cả các lũy thừa tensor $M \otimes \dots \otimes M$ của một môđun $M$ vào một đại số $T(M)$, trong đó phép nhân viết tensor này tiếp sau tensor kia. Với $M = R^2$ có cơ sở $x, y$, các tích là các từ theo $x$ và $y$, và $xy \neq yx$ (@fig:talg-opening). Cho $xy = yx$, ta được vành đa thức $R[x, y]$. Cho $x^2 = 0$, ta được đại số ngoài, đại số này cho định thức và các iđêan Fitting trên một vành giao hoán bất kỳ. Cho $x^2 = q(x)$, ta được các đại số Clifford, trong số đó có $\mathbb{C}$ và các quaternion.

::: figure fig:talg-opening {fig=a6-talg-opening width=0.95}
Đại số tensor của $R^2$. Hàng $k$ chứa $2^k$ từ có độ dài $k$, một cơ sở của $T^k(R^2)$. Các mũi tên chỉ tích $x \cdot yx = xyx$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- dùng tính chất phổ dụng của đại số tensor và của đại số tự do;
- tính toán trong $S(M)$ và $\Lambda(M)$, kể cả khi $M$ không tự do;
- dùng định thức trên một vành giao hoán: ma trận phụ hợp, định lý Cayley-Hamilton, và các tự đồng cấu toàn ánh;
- tính các iđêan Fitting từ một ma trận trình bày;
- tính toán trong một đại số Clifford.

## Kiến thức cần có

Bạn cần [[tensor-product-modules|tích tensor của các môđun]] và [[algebra-over-ring|đại số]] (@def:tnsm-tensor-product, @def:tnsm-algebra), [[polynomial-ring|vành đa thức]] (@prop:pring-universal), [[module-presentation|ma trận trình bày]] (@def:modh-presentation), [[exterior-algebra|đại số ngoài]] của một không gian vectơ (@thm:wedge-basis), [[quadratic-form-field|dạng toàn phương]], cùng định thức và ma trận phụ hợp của A1 (@prop:adjugate).
