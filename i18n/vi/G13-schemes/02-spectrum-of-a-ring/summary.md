---
title: "Tóm tắt"
source: content/G13-schemes/02-spectrum-of-a-ring/summary.md
source_hash: "4631bd93"
translator: agent
reviewed_by: ""
---

- Một phần tử $f \in A$ là một hàm trên $\operatorname{Spec} A$ với giá trị $f(x) \in \kappa(x)$ (@def:aff-residue-field). Nó có giá trị $0$ tại mọi điểm khi và chỉ khi nó lũy linh.
- Không gian $\operatorname{Spec}\mathbb{Z}[x]$ là họ các đường thẳng afin trên $\mathbb{Q}$ và trên mọi $\mathbb{F}_p$ (@fig:aff-zx).
- Các hàm trên $D(f)$ là các phân thức $a/f^n$. Vành $A_f$ chỉ phụ thuộc vào tập $D(f)$ (@lem:aff-canonical).
- Các phân thức trùng nhau trên các phần giao thì dán được, nhờ một hệ thức $1 = \sum_i c_if_i^N$ (@thm:aff-exact, @alg:aff-glue).
- Phổ $\operatorname{Spec} A$ là một không gian vành địa phương với các hàm toàn cục là $A$ và các thớ của bó cấu trúc là $A_{\mathfrak{p}}$ (@thm:aff-structure-sheaf).
- Các cấu xạ $X \to \operatorname{Spec} A$ là các đồng cấu vành $A \to \Gamma(X, \mathcal{O}_X)$ (@thm:aff-adjunction). Vậy các lược đồ afin đối ngẫu với các vành (@cor:aff-duality).
- Một lược đồ con đóng $\operatorname{Spec} A/I$ nhớ iđêan, chứ không chỉ các không điểm của nó (@prop:aff-closed). Giao có iđêan $I + J$, và nó giữ lại sự tiếp xúc (@ex:aff-tangent-line).
- Mặt phẳng bỏ đi gốc tọa độ không phải là afin (@prop:aff-punctured).
- Thớ trên $y$ có vành $B \otimes_A \kappa(y)$ (@prop:aff-fibre). Nếu $B$ là tự do hạng $n$ thì các điểm của mỗi thớ, được đếm cùng với độ dài và bậc, cho tổng là $n$ (@prop:aff-fibre-degree).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa(x)$, $f(x)$ | trường thặng dư của $x$, và giá trị của $f$ trong đó | @sec:aff-points |
| $S(U)$ | các phần tử của $A$ không có không điểm trên $U$ | @sec:aff-structure-sheaf |
| $\mathcal{O}_{\operatorname{Spec} A}$ | bó cấu trúc, với $A_f$ trên $D(f)$ | @sec:aff-structure-sheaf |
| $u_X$ | ánh xạ chính tắc $X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ | @sec:aff-duality |
| $R[\varepsilon]$ | các số đối ngẫu, $\varepsilon^2 = 0$ | @sec:aff-nilpotents |
