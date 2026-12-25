---
title: Tóm tắt
source: content/A3-groups/03-homomorphisms-quotients/summary.md
source_hash: "82adce9d"
translator: agent
reviewed_by: ""
---

- Một đồng cấu là một ánh xạ với $\varphi(ab) = \varphi(a)\varphi(b)$ (@def:hom-homomorphism). Nó đưa $e$ tới $e$ và nghịch đảo tới nghịch đảo. Các ví dụ là $\det$, $\operatorname{sgn}$, $\exp$, phép rút gọn modulo $n$ và $k \mapsto g^k$.
- Hạt nhân và ảnh của một đồng cấu là các nhóm con. Các thớ của $\varphi$ là các lớp kề của hạt nhân, nên $\varphi$ là đơn ánh khi và chỉ khi hạt nhân của nó là $\{e\}$, và $|G| = |\ker \varphi| \cdot |\operatorname{im} \varphi|$ với $G$ hữu hạn.
- Một tự đẳng cấu là một đẳng cấu từ $G$ tới chính nó, và $\operatorname{Aut}(\mathbb{Z}/n) \cong U(n)$. Phép liên hợp $c_g(x) = gxg^{-1}$ là một tự đẳng cấu, và $g \mapsto c_g$ là một đồng cấu với hạt nhân là tâm $Z(G)$ và ảnh là $\operatorname{Inn}(G)$.
- Một nhóm con $N$ là chuẩn tắc khi $gNg^{-1} = N$ với mọi $g$, hay khi các lớp kề trái và phải của nó trùng nhau. Hạt nhân, tâm và các nhóm con có chỉ số 2 là chuẩn tắc. Một nhóm con chuẩn tắc của một nhóm con chuẩn tắc không nhất thiết chuẩn tắc. Chỉ cần kiểm tra các phần tử sinh (@alg:hom-normal-test).
- Với một nhóm con chuẩn tắc $N$, các lớp kề lập thành nhóm thương $G/N$ với $(aN)(bN) = abN$, và quy tắc này chỉ xác định tốt khi $N$ chuẩn tắc. Các nhóm con chuẩn tắc chính là các hạt nhân.
- Định lý đẳng cấu thứ nhất: $G/\ker \varphi \cong \operatorname{im} \varphi$ (@thm:hom-first-isomorphism). Vậy $\mathbb{R}/\mathbb{Z}$ là nhóm đường tròn, $\mathrm{GL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{R}) \cong \mathbb{R}^{\times}$, $S_n/A_n$ có cấp 2, và mọi nhóm cyclic là $\mathbb{Z}$ hoặc $\mathbb{Z}/m$.
- Định lý thứ hai: $HN/N \cong H/(H \cap N)$, nên $S_4/V \cong S_3$. Định lý thứ ba: $(G/K)/(N/K) \cong G/N$. Định lý tương ứng: các nhóm con của $G/N$ tương ứng với các nhóm con của $G$ chứa $N$, và quan hệ bao hàm, chỉ số và tính chuẩn tắc được giữ nguyên.
- Nhóm con hoán tử $G'$ được sinh bởi các hoán tử $[a, b] = aba^{-1}b^{-1}$. Nó chuẩn tắc, $G/N$ là abel khi và chỉ khi $G' \subseteq N$, và $G/G'$ là nhóm thương abel lớn nhất.
- Các không gian thương của A2 là các nhóm thương của nhóm cộng của một không gian vectơ, với các vô hướng được giữ lại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ker \varphi$ | hạt nhân của một đồng cấu | @sec:hom-homomorphisms |
| $\operatorname{im} \varphi$ | ảnh của một đồng cấu | @sec:hom-homomorphisms |
| $\operatorname{Aut}(G)$ | các tự đẳng cấu của $G$ | @sec:hom-automorphisms |
| $c_g$ | phép liên hợp bởi $g$, ánh xạ $x \mapsto g x g^{-1}$ | @sec:hom-automorphisms |
| $\operatorname{Inn}(G)$ | các tự đẳng cấu trong của $G$ | @sec:hom-automorphisms |
| $Z(G)$ | tâm của $G$ | @sec:hom-automorphisms |
| $N \trianglelefteq G$ | $N$ là một nhóm con chuẩn tắc của $G$ | @sec:hom-normal |
| $G/N$ | nhóm thương của $G$ theo một nhóm con chuẩn tắc $N$ | @sec:hom-quotients |
| $[a, b]$ | hoán tử $a b a^{-1} b^{-1}$ | @sec:hom-abelianization |
| $G'$ | nhóm con hoán tử của $G$ | @sec:hom-abelianization |
