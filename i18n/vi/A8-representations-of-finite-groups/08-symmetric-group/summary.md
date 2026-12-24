---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/08-symmetric-group/summary.md
source_hash: "878c8901"
translator: agent
reviewed_by: ""
---

- Các lớp của $S_n$ tương ứng với các phân hoạch của $n$, nên $S_n$ có $p(n)$ đặc trưng bất khả quy. Một hoán vị có kiểu chu trình $\lambda$ có tâm hóa tử cấp $z_\lambda = \prod_k k^{m_k} m_k!$ (@prop:symr-class-count, @prop:symr-centralizer-order).
- Môđun hoán vị Young $M^\lambda = \operatorname{Ind}_{S_\lambda}^{S_n} 1$ được dựng trên các tabloid, và đặc trưng $\xi^\lambda$ của nó đếm số cách xếp các chu trình vào các hàng (@def:symr-young-subgroup, @def:symr-tabloid, @def:symr-permutation-module).
- $\mu \trianglerighteq \lambda$ đúng khi $\lambda' \trianglerighteq \mu'$. Nếu các hàng của một cách điền của $\lambda$ gặp các cột của một cách điền của $\mu$ tại nhiều nhất một số, thì $\mu \trianglerighteq \lambda$ (@prop:symr-dominance-transpose, @lem:symr-row-column).
- Các lớp kép $S_\nu \backslash S_n / S_\lambda$ tương ứng với các ma trận có tổng hàng $\lambda$ và tổng cột $\nu$ (@lem:symr-double-cosets).
- $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$ có chung đúng một đặc trưng bất khả quy $\chi^\lambda$, và các đặc trưng này là tất cả các đặc trưng bất khả quy của $S_n$. $\chi^{\lambda'} = \varepsilon\chi^\lambda$ (@thm:symr-unique-common, @thm:symr-irreducibles, @prop:symr-conjugate).
- $\xi^\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} m_{\lambda\mu}\chi^\mu$, nên quá trình Gram-Schmidt theo thứ tự từ điển giảm dần cho ra bảng, và mọi đặc trưng của $S_n$ đều nhận giá trị nguyên (@prop:symr-triangular, @prop:symr-gram, @cor:symr-rational).
- Trên $A_n$, $\chi^\lambda$ vẫn bất khả quy khi $\lambda \ne \lambda'$ và tách thành hai đặc trưng khi $\lambda = \lambda'$ (@prop:symr-alternating-split).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda'$ | phân hoạch liên hợp, có các phần là độ dài các cột của biểu đồ của $\lambda$ | @sec:symr-opening |
| $z_\lambda$ | cấp của tâm hóa tử của một hoán vị có kiểu chu trình $\lambda$ | @sec:symr-opening |
| $S_\lambda$ | nhóm con Young gồm các hoán vị giữ mỗi khối của $\lambda$ | @sec:symr-young-modules |
| $\{t\}$ | tabloid của một cách điền $t$ | @sec:symr-young-modules |
| $M^\lambda$ | môđun hoán vị Young trên các tabloid có dạng $\lambda$ | @sec:symr-young-modules |
| $\xi^\lambda$ | đặc trưng của $M^\lambda$, số tabloid bất động | @sec:symr-young-modules |
| $\mu \trianglerighteq \lambda$ | $\mu$ trội hơn $\lambda$ | @sec:symr-dominance |
| $\mu \triangleright \lambda$ | quan hệ trội ngặt giữa các phân hoạch, $\mu$ trội hơn $\lambda$ và $\mu$ khác $\lambda$ | @sec:symr-dominance |
| $\chi^\lambda$ | đặc trưng bất khả quy của $S_n$ ứng với phân hoạch $\lambda$ | @sec:symr-characters |
| $f^\lambda$ | số đường đi từ biểu đồ rỗng đến $\lambda$ trong dàn Young | @sec:symr-lattice |
