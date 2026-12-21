---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/01-representations-modules/summary.md
source_hash: "a721cadb"
translator: agent
reviewed_by: ""
---

- Một biểu diễn của $G$ trên $k$ là một đồng cấu $\rho: G \to \mathrm{GL}(V)$, và bậc của nó là $\dim V$ (@def:rgal-representation). Tam giác cho $S_3$ hai biểu diễn như vậy, có bậc $2$ và $3$, và một phép đổi cơ sở giữ nguyên các vết.
- Các biểu diễn tầm thường, biểu diễn dấu, biểu diễn hoán vị (@def:rgal-permutation) và biểu diễn chính quy (@def:rgal-regular) tồn tại cho nhiều nhóm. Vết của một ma trận hoán vị đếm số điểm bất động. $C_n$ tác động bằng các căn của đơn vị, $D_4$ và $Q_8$ bằng các ma trận $2 \times 2$, $S_n$ trên các vectơ có tổng $0$, còn $A_4$ và $S_4$ bằng các phép quay.
- Ánh xạ đan xen dùng để so sánh các biểu diễn (@def:rgal-intertwining), và hạt nhân và ảnh của chúng là các biểu diễn con (@prop:rgal-kernel-image). Mặt phẳng của tam giác là bất khả quy (@prop:rgal-s3-irreducible), và tính bất khả quy phụ thuộc vào trường.
- Các biểu diễn của $G$ trên $k$ là các $k[G]$-môđun, với ánh xạ đan xen là đồng cấu và biểu diễn bất khả quy là môđun đơn (@thm:rgal-modules). Theo bổ đề Schur, các biểu diễn bất khả quy của một nhóm abel hữu hạn trên $\mathbb{C}$ có bậc $1$ (@thm:rgal-abelian-degree-one), và tâm tác động bằng vô hướng.
- Biểu diễn đối ngẫu tác động bằng $\rho(g^{-1})^{\mathsf{T}}$ (@def:rgal-dual), tích tensor tác động bằng tích Kronecker (@def:rgal-tensor), và $\operatorname{Hom}(V, W) \cong V^{*} \otimes W$ (@prop:rgal-dual-tensor-hom).
- $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$ (@thm:rgal-hom-invariants). Các đặc trưng tuyến tính phân tích qua $G/G'$ (@prop:rgal-linear-abelianization), và $S_n$ có đúng hai đặc trưng tuyến tính là biểu diễn tầm thường và biểu diễn dấu (@prop:rgal-sign-standard).
- $S_3$ có các biểu diễn bất khả quy bậc $1, 1, 2$ và $D_4$ có các biểu diễn bất khả quy bậc $1, 1, 1, 1, 2$. Trên $\mathbb{F}_2$, phép trượt của $C_2$ có một đường thẳng bất biến không có phần bù bất biến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho(g)$ | một biểu diễn của nhóm G trên không gian vectơ V | @sec:rgal-opening |
| $\mathrm{GL}(V)$ | nhóm các ánh xạ tuyến tính khả nghịch của không gian vectơ V | @sec:rgal-opening |
| $\operatorname{Hom}_G(V, W)$ | các ánh xạ đan xen từ V tới W | @sec:rgal-intertwiners |
| $V^{*}$ | không gian đối ngẫu của V, với biểu diễn đối ngẫu | @sec:rgal-constructions |
| $V^G$ | các vectơ bất biến của một biểu diễn V của G | @sec:rgal-invariants |
| $\chi(g)$ | một đặc trưng của G; trong chương này là một đặc trưng tuyến tính | @sec:rgal-invariants |
