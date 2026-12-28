---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/12-chow-groups/summary.md
source_hash: "ee8c36a9"
translator: agent
reviewed_by: ""
---

- Một chu trình là một tổng các đa tạp con, và mỗi lược đồ con đóng có một chu trình với các độ dài là hệ số (@def:chgr-cycle).
- Cấp của một hàm là hiệu của hai độ dài. Nó là tổng các cấp trên phép chuẩn hóa, với các bậc làm trọng số (@prop:chgr-order).
- Nhóm $A_k(X)$ là thương của nhóm các $k$-chu trình theo các ước của các hàm (@def:chgr-rational-equivalence), hay theo các hiệu của các thớ trên $\mathbb{P}^1$ (@prop:chgr-families).
- Phép đẩy tới riêng và phép kéo lùi phẳng tương thích với tương đương hữu tỉ (@thm:chgr-push-forward, @thm:chgr-pull-back).
- Phép cắt bỏ là một dãy khớp (@prop:chgr-excision), và phép kéo lùi lên một phân thớ afin là toàn ánh (@prop:chgr-affine-bundle).
- Ta có $A_k(\mathbb{P}^n) = \mathbb{Z}$, và lớp của một đa tạp con là bậc của nó (@thm:chgr-projective-space).
- Một ước Cartier hữu hiệu $D$ biến một $k$-chu trình $\alpha$ thành một lớp $D \cdot \alpha$ trong $A_{k-1}(D)$ (@def:chgr-divisor-product, @lem:chgr-divisor-product).
- Một phân thớ đường cho ta một ánh xạ $A_k(X) \to A_{k-1}(X)$, và hai ánh xạ như vậy giao hoán với nhau (@thm:chgr-commute). Các bậc là các số giao của Chương 9 (@prop:chgr-agreement).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z_k(X)$, $A_k(X)$ | các $k$-chu trình và nhóm Chow | @sec:chgr-cycles |
| $[V]$, $[Z]$, $[\mathcal{F}]_k$ | chu trình của một đa tạp con, một lược đồ, một bó | @sec:chgr-cycles |
| $\operatorname{ord}_V(r)$, $\operatorname{div}_W(r)$ | cấp và ước của một hàm | @sec:chgr-cycles |
| $\operatorname{Rat}_k(X)$, $\alpha \sim \beta$ | tương đương hữu tỉ | @sec:chgr-cycles |
| $f_\ast\alpha$, $f^\ast\alpha$, $\deg(\alpha)$ | phép đẩy tới, phép kéo lùi phẳng, bậc | @sec:chgr-functoriality |
| $c_1(\mathcal{L}) \cap \alpha$ | lớp Chern thứ nhất tác động lên một chu trình | @sec:chgr-first-chern |
| $D \cdot \alpha$ | lớp Chern thứ nhất của bó của một ước Cartier $D$ tác động lên một lớp chu trình, và với $D$ hữu hiệu thì đó là một lớp trên $D$ | @sec:chgr-first-chern |
