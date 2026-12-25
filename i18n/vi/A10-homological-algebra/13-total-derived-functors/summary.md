---
title: "Tóm tắt"
source: content/A10-homological-algebra/13-total-derived-functors/summary.md
source_hash: "adb1e6db"
translator: agent
reviewed_by: ""
---

- $\mathbf{R}F$ là hàm tử gần $F$ nhất trên phạm trù dẫn xuất (@def:tdrf-right). Một lớp tương thích cho nó qua $\mathbf{R}F(A) = F(L)$ (@thm:tdrf-existence).
- $\mathbf{R}(GF) \cong \mathbf{R}G \circ \mathbf{R}F$ nếu $F$ gửi một lớp tương thích vào một lớp tương thích với $G$ (@thm:tdrf-composite). Các phép cắt cụt cho một dãy phổ có trang $2$ và giới hạn của Grothendieck (@thm:tdrf-spectral).
- $H^n(\mathbf{R}\operatorname{Hom}_R(A, B)) = \operatorname{Hom}_{\mathsf{D}(R)}(A, B[n])$, và $M \otimes^{\mathbf{L}}_R -$ là liên hợp trái của $\mathbf{R}\operatorname{Hom}_S(M, -)$ (@thm:tdrf-adjunction).
- Với $P$ hoàn hảo, ta có $P \cong P^{\vee\vee}$ và $P^\vee \otimes^{\mathbf{L}}_R X \cong \mathbf{R}\operatorname{Hom}_R(P, X)$ (@thm:tdrf-perfect-dual).
- $\mathbf{R}(gf)_\ast \cong \mathbf{R}g_\ast \circ \mathbf{R}f_\ast$ (@cor:tdrf-leray).
- Một môđun nghiêng $T$ cho một tương đương $\mathsf{D}(R) \simeq \mathsf{D}(\operatorname{End}_R(T)^{\mathrm{op}})$ (@thm:tdrf-tilting).
- Các cấu xạ trong $\mathsf{D}(\mathcal{A})$ không dán được (@ex:tdrf-gluing). Một nâng cấp giữ lại các đồng luân (@def:tdrf-enhancement).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{R}F$, $\mathbf{L}F$ | các hàm tử dẫn xuất toàn phần phải và trái của $F$ | @sec:tdrf-universal |
| $\mathbf{R}\operatorname{Hom}_R(A, B)$ | Hom dẫn xuất | @sec:tdrf-hom-tensor |
| $A \otimes^{\mathbf{L}}_R B$ | tích tensor dẫn xuất | @sec:tdrf-hom-tensor |
| $P^\vee$ | phức đối ngẫu $\mathbf{R}\operatorname{Hom}_R(P, R)$ | @sec:tdrf-duality |
| $\mathbf{R}\Gamma$, $\mathbf{R}f_\ast$ | các hàm tử dẫn xuất của lát cắt và của ảnh trực tiếp | @sec:tdrf-sheaves |
| $\operatorname{add} T$ | các hạng tử trực tiếp của các tổng hữu hạn các bản sao của $T$ | @sec:tdrf-tilting |
| $H^0(\mathcal{C})$ | phạm trù đồng luân của một phạm trù dg | @sec:tdrf-beyond |
