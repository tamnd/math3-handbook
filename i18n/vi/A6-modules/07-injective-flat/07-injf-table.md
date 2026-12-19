---
title: Một bảng các nhóm abel
source: content/A6-modules/07-injective-flat/07-injf-table.md
source_hash: "2c7cf4e8"
translator: agent
reviewed_by: ""
---

## Ba loại môđun

@fig:injf-dual-triangles đặt ba tính chất của chương này và Chương 3 cạnh nhau. Một môđun xạ ảnh nâng các ánh xạ qua các toàn ánh, một môđun nội xạ mở rộng các ánh xạ dọc theo các đơn ánh, và một môđun phẳng bảo toàn tính đơn ánh của các đơn ánh sau khi lấy tích tensor. Với mỗi loại, một trong các hàm tử $\operatorname{Hom}_R(P, -)$, $\operatorname{Hom}_R(-, E)$ và $- \otimes_R N$ trở thành khớp.

::: figure fig:injf-dual-triangles {fig=a6-injf-dual-triangles width=0.95}
Ba tính chất của một môđun. (a) $P$ là xạ ảnh: mỗi ánh xạ $P \to C$ nâng được qua mỗi toàn ánh $B \to C$. (b) $E$ là nội xạ: mỗi ánh xạ $A \to E$ mở rộng được dọc theo mỗi đơn ánh $A \to B$. (c) $N$ là phẳng: mỗi đơn ánh $A \to B$ vẫn là đơn ánh sau khi tác động $- \otimes N$.
:::

Mỗi môđun xạ ảnh đều phẳng (@prop:injf-projective-flat), và trên một vành giao hoán, $N$ phẳng khi và chỉ khi $N^+$ nội xạ (@prop:injf-lambek). Trên một miền iđêan chính, ba tính chất này dễ kiểm tra. Một môđun hữu hạn sinh là xạ ảnh khi và chỉ khi nó tự do (@thm:proj-pid-free). Một môđun là phẳng khi và chỉ khi nó không xoắn (@thm:injf-flat-torsion-free), và là nội xạ khi và chỉ khi nó chia được (@thm:injf-pid-divisible). Trên $\mathbb{Z}$, mỗi môđun xạ ảnh đều tự do, vì nó là một nhóm con của một nhóm tự do, và một nhóm con của một nhóm abel tự do là tự do [@rotman1995, Chapter 10].

## Bảng

@fig:injf-table đánh dấu tám $\mathbb{Z}$-môđun. Ở đây $\mathbb{Z}^{(\mathbb{N})}$ là tổng trực tiếp của một họ đếm được các bản sao của $\mathbb{Z}$, và $\mathbb{Z}^{\mathbb{N}}$ là tích của chúng.

::: figure fig:injf-table {fig=a6-injf-table width=0.9}
Tám $\mathbb{Z}$-môđun và năm tính chất: hữu hạn sinh, tự do, xạ ảnh, phẳng và nội xạ. Một chấm đặc đánh dấu một tính chất mà môđun có, và một vòng tròn rỗng đánh dấu một tính chất mà nó không có. Trên $\mathbb{Z}$, phẳng nghĩa là không xoắn, và nội xạ nghĩa là chia được.
:::

Lý do của các dấu như sau.

- $\mathbb{Z}$ và $\mathbb{Z}^{(\mathbb{N})}$ là tự do, nên xạ ảnh và phẳng. Chúng không chia được.
- $\mathbb{Z}/n$ với $n \geq 2$ có xoắn, nên nó không phẳng, và nó hữu hạn, nên nó không chia được.
- $\mathbb{Z}^{\mathbb{N}}$ không xoắn, nên nó phẳng. Nó không tự do (@thm:pidm-baer-specker), nên không xạ ảnh, và nó không chia được.
- $\mathbb{Z}_{(p)}$ và $\mathbb{Q}$ phẳng theo @prop:injf-localization-exact, và chúng không hữu hạn sinh, vì một nhóm con hữu hạn sinh của $\mathbb{Q}$ có một mẫu số chung. Một nhóm xạ ảnh khác không có một ánh xạ khác không tới $\mathbb{Z}$, theo chứng minh của @prop:injf-q-not-projective, và hai nhóm này không có ánh xạ nào như vậy (@exr:injf-zp-not-projective). $\mathbb{Q}$ chia được, còn $\mathbb{Z}_{(p)}$ thì không, vì $1 \notin p\mathbb{Z}_{(p)}$.
- $\mathbb{Q}/\mathbb{Z}$ và $\mathbb{Z}(p^\infty)$ chia được, nên nội xạ. Chúng là các nhóm xoắn, nên chúng không phẳng, và chúng không hữu hạn sinh.

Một nhóm hữu hạn sinh khác không $A$ không bao giờ chia được. Theo @cor:snf-abelian-groups, $A \cong \mathbb{Z}^r \oplus T$ với $T$ hữu hạn. Nếu $r > 0$, thì $A$ có một toàn ánh lên $\mathbb{Z}$, và một thương của một nhóm chia được là chia được (@exr:injf-quotient-divisible). Nếu $r = 0$, thì $A$ hữu hạn. Vậy không có nhóm abel hữu hạn sinh khác không nào là nội xạ.
