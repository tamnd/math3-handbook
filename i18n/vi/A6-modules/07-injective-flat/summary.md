---
title: Tóm tắt
source: content/A6-modules/07-injective-flat/summary.md
source_hash: "7ac4425a"
translator: agent
reviewed_by: ""
---

- Một môđun $E$ là nội xạ khi mỗi ánh xạ $A \to E$ mở rộng được dọc theo mỗi đơn ánh $A \to B$. Khi đó $\operatorname{Hom}_R(-, E)$ khớp, và $E$ là một hạng tử trực tiếp của mỗi môđun chứa nó (@prop:injf-injective-forms).
- Theo tiêu chuẩn Baer, chỉ cần mở rộng các ánh xạ từ các iđêan trái vào $R$ (@thm:injf-baer). Trên một miền iđêan chính, nội xạ nghĩa là chia được (@thm:injf-pid-divisible). Vì vậy $\mathbb{Q}$, $\mathbb{Q}/\mathbb{Z}$ và các nhóm Prüfer $\mathbb{Z}(p^\infty)$ là nội xạ, còn $\mathbb{Z}$ và $\mathbb{Z}/n$ thì không.
- $\mathbb{Q}/\mathbb{Z}$ là tổng trực tiếp của các nhóm $\mathbb{Z}(p^\infty)$, và các nhóm con thực sự của chúng là các nhóm cyclic hữu hạn $H_k$ (@prop:injf-prufer). Phép chia cho $n$ trong $\mathbb{Z}(p^\infty)$ có $p^j$ nghiệm, với $p^j$ là lũy thừa của $p$ trong $n$ (@alg:injf-prufer).
- Các đặc trưng $M \to \mathbb{Q}/\mathbb{Z}$ phân biệt được các phần tử của $M$ (@prop:injf-character). Vì vậy mỗi môđun là một môđun con của một môđun nội xạ $\operatorname{Hom}_{\mathbb{Z}}(R, D)$, với $D$ là một tích các bản sao của $\mathbb{Q}/\mathbb{Z}$ (@thm:injf-enough-injectives).
- Một môđun $N$ là phẳng khi $- \otimes_R N$ bảo toàn đơn ánh. Các môđun xạ ảnh là phẳng (@prop:injf-projective-flat), và trên một miền iđêan chính, phẳng nghĩa là không xoắn (@thm:injf-flat-torsion-free). Vì vậy $\mathbb{Q}$, $\mathbb{Z}_{(p)}$ và $\mathbb{Z}^{\mathbb{N}}$ phẳng nhưng không xạ ảnh. Trên một vành giao hoán, $N$ phẳng khi và chỉ khi $N^+$ nội xạ (@prop:injf-lambek).
- Môđun địa phương hóa $S^{-1}M$ gồm các phân số $m/s$, với $m/s = m'/s'$ khi $u(s'm - sm') = 0$ với một $u \in S$ nào đó (@def:injf-localized-module). Nó là $S^{-1}R \otimes_R M$ (@thm:injf-localization-tensor), và $\mathbb{Z}_{(p)} \otimes \mathbb{Z}/n \cong \mathbb{Z}/p^e$ với $p^e$ là lũy thừa của $p$ trong $n$ (@eq:injf-zp-zn).
- Phép địa phương hóa là khớp, nên $S^{-1}R$ phẳng (@prop:injf-localization-exact). Một môđun bằng $0$, và một ánh xạ là đơn ánh hay toàn ánh, khi và chỉ khi điều đó đúng tại mỗi iđêan tối đại (@thm:injf-local-global).
- Trên $\mathbb{Z}$: tự do và xạ ảnh là một, phẳng là không xoắn, và nội xạ là chia được. @fig:injf-table đánh dấu tám nhóm với các tính chất này.
