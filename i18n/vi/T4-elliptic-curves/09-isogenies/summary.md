---
title: Tóm tắt
source: content/T4-elliptic-curves/09-isogenies/summary.md
source_hash: "1e831f88"
translator: agent
reviewed_by: ""
---

- Một đẳng giống là một ánh xạ hữu tỉ không phải hằng $E \to E'$ với $O \mapsto O'$. Nó là một đồng cấu, và nó có dạng $(r(x), \ y\,s(x))$ (@thm:isog-homomorphism, @lem:isog-form).
- Bậc là bậc của $r$ và có tính nhân. Một đẳng giống là toàn ánh, và $\#\ker \phi \leq \deg \phi$, với dấu bằng xảy ra khi và chỉ khi $\phi$ tách được (@thm:isog-kernel-degree). Ánh xạ $[n]$ tách được khi và chỉ khi $p \nmid n$ (@lem:isog-differential).
- Các công thức Vélu cho đường cong $E/G$ và đẳng giống tách được $E \to E/G$ có hạt nhân $G$, với mọi nhóm con hữu hạn $G$. Các đẳng giống bậc 2 trên $\mathbb{F}_p$ tạo thành các đồ thị (@thm:isog-velu).
- Mọi đẳng giống bậc $m$ đều có một đẳng giống đối ngẫu với $\hat{\phi}\phi = [m]$. Vậy $\deg[n] = n^2$, $E[n] \cong (\mathbb{Z}/n)^2$ khi $p \nmid n$, và bậc là một dạng toàn phương. Khi có các sự kiện được trích dẫn, điều này hoàn tất cận Hasse (@thm:isog-dual, @prop:isog-deg-n).
- Mỗi tự đồng cấu thỏa mãn $\alpha^2 - (\alpha + \hat{\alpha})\alpha + \deg \alpha = 0$. Vành $\operatorname{End}(E)$ là $\mathbb{Z}$, một order bậc hai ảo hoặc một order quaternion, trường hợp cuối chỉ xảy ra với các đường cong siêu kỳ dị (@thm:isog-endomorphism-classification).
- Với $p \nmid n$, cặp ghép Weil song tuyến tính, thay phiên, không suy biến và đẳng biến Galois, trong đó tính song tuyến tính và tính không suy biến được trích dẫn. Nó buộc $\mu_n \subseteq K$ khi $E[n] \subseteq E(K)$ (@thm:isog-weil-properties).
- Môđun Tate $T_\ell(E) \cong \mathbb{Z}_\ell^2$ mang một tác động liên tục $\rho_\ell$ của $G_{\mathbb{Q}}$ với $\det \rho_\ell = \chi_\ell$ (@prop:isog-galois-gl2).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[n]$ | ánh xạ nhân với $n$ | @sec:isog-isogenies |
| $\operatorname{Hom}(E, E')$ | các đẳng giống từ $E$ tới $E'$ cùng với ánh xạ không | @sec:isog-isogenies |
| $\deg(\phi)$ | bậc của một đẳng giống $\phi$ | @sec:isog-degree |
| $c_\phi$ | hằng số $r'/s$ của một đẳng giống $\phi$ | @sec:isog-degree |
| $E/G$ | đường cong ảnh của đẳng giống Vélu có hạt nhân $G$ | @sec:isog-velu |
| $\hat{\phi}$ | đẳng giống đối ngẫu của một đẳng giống $\phi$ | @sec:isog-dual |
| $\operatorname{End}(E)$ | vành tự đồng cấu của một đường cong eliptic $E$ | @sec:isog-endomorphisms |
| $e_n$ | cặp ghép Weil trên $E[n]$ | @sec:isog-weil |
| $\mu_n$ | nhóm các căn bậc $n$ của 1 trong một bao đóng đại số | @sec:isog-weil |
| $T_\ell(E)$ | môđun Tate của $E$ tại số nguyên tố $\ell$ | @sec:isog-weil |
| $\rho_\ell$ | tác động Galois trên môđun Tate | @sec:isog-weil |
