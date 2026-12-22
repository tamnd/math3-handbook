---
title: Tóm tắt
source: content/A6-modules/08-tensor-algebras/summary.md
source_hash: "86567c7b"
translator: agent
reviewed_by: ""
---

- Đại số tensor $T(M) = \bigoplus_k T^k(M)$ nhân các tensor bằng cách viết tensor này tiếp sau tensor kia (@def:talg-tensor-algebra). Mỗi ánh xạ tuyến tính từ $M$ vào một $R$-đại số mở rộng được lên nó (@thm:talg-universal), và $T(R^n)$ là đại số tự do $R\langle x_1, \dots, x_n \rangle$ (@def:talg-free-algebra).
- Đại số đối xứng $S(M)$ làm cho các phần tử của $M$ giao hoán. $S(R^n) \cong R[x_1, \dots, x_n]$ (@thm:talg-polynomials), và $S(\mathbb{Z}/2) \cong \mathbb{Z}[x]/(2x)$ (@ex:talg-sym-z2).
- Đại số ngoài $\Lambda(M)$ làm cho $x \wedge x = 0$. Trên mỗi vành giao hoán, $\Lambda^k(R^n)$ là tự do có hạng $\binom{n}{k}$ với cơ sở $e_S$ (@thm:talg-exterior-basis).
- Lũy thừa cao nhất cho định thức trên một vành (@prop:talg-det-top), đẳng thức ma trận phụ hợp (@prop:talg-adjugate), định lý Cayley-Hamilton (@thm:talg-cayley-hamilton), và việc các tự đồng cấu toàn ánh của các môđun hữu hạn sinh là đơn ánh (@prop:talg-surjective-injective).
- Các iđêan Fitting, tức là các iđêan các định thức con của một ma trận trình bày, không phụ thuộc vào cách chọn trình bày (@thm:talg-fitting-invariant), và $\operatorname{Fitt}_0(M) \subseteq \operatorname{Ann}(M)$ (@prop:talg-fitting-annihilator).
- Trong đại số Clifford $\operatorname{Cl}(V, q)$, ta có $v^2 = q(v)$ (@def:talg-clifford-algebra). Nó có số chiều $2^{\dim V}$ (@thm:talg-clifford-dimension), và $\operatorname{Cl}(\mathbb{R}^2, -x^2 - y^2) \cong \mathbb{H}$ (@prop:talg-clifford-quaternions).
