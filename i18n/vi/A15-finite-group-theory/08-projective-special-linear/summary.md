---
title: "Tóm tắt"
source: content/A15-finite-group-theory/08-projective-special-linear/summary.md
source_hash: "7845016b"
translator: agent
reviewed_by: ""
---

- Với mỗi lũy thừa nguyên tố $q$, có đúng một trường có $q$ phần tử, và các tự đẳng cấu của nó là các lũy thừa của $x \mapsto x^p$ (@prop:pslq-finite-field).
- $|\mathrm{PSL}_n(q)| = \frac{1}{d}\,q^{n(n-1)/2}\prod_{i=2}^{n}(q^i - 1)$ với $d = \gcd(n, q - 1)$ (@thm:pslq-orders).
- Các phép co dịch sinh ra $\mathrm{SL}_n(q)$. Nhóm này là nhóm hoàn hảo, trừ khi $(n, q) = (2, 2)$ hoặc $(2, 3)$ (@thm:pslq-generate, @thm:pslq-perfect).
- Bổ đề Iwasawa: một nhóm nguyên thủy hoàn hảo là nhóm đơn nếu một nhóm con chuẩn tắc abel của nhóm con ổn định của một điểm có đủ nhiều nhóm con liên hợp để sinh ra cả nhóm (@lem:pslq-iwasawa). Từ đó suy ra $\mathrm{PSL}_n(q)$ là nhóm đơn, với cùng hai ngoại lệ ấy (@thm:pslq-simple).
- Các $p$-nhóm con Sylow của $\mathrm{GL}_n(q)$ ứng với các cờ đầy đủ (@thm:pslq-flags). Nhóm là hợp rời của $n!$ ô $BwB$, và $|BwB| = |B|q^{\ell(w)}$ (@thm:pslq-bruhat).
- Các đẳng cấu giữa các nhóm nhỏ là $\mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5) \cong A_5$, $\mathrm{PSL}_2(9) \cong A_6$ và $\mathrm{PSL}_3(2) \cong \mathrm{PSL}_2(7)$ (@thm:pslq-isomorphisms, @thm:pslq-168). Các nhóm $A_8$ và $\mathrm{PSL}_3(4)$ có cùng cấp nhưng không đẳng cấu (@prop:pslq-20160).
- Mỗi phần tử khác 1 của $\mathrm{PSL}_2(q)$ có một, hai hoặc không có điểm bất động nào. Các nhóm con tương ứng tạo thành một phân hoạch của nhóm (@thm:pslq-partition).
- $\mathrm{PSL}_2(p)$ với $p \ge 5$ chỉ có nhóm con chỉ số $p$ khi $p = 5, 7, 11$ (@thm:pslq-galois).
- $\operatorname{Aut}(\mathrm{PSL}_2(q)) \cong \mathrm{P}\Gamma\mathrm{L}_2(q)$ (@thm:pslq-aut-two).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V$, $X$ | không gian $\mathbb{F}_q^n$ và tập các điểm của nó, tức là các không gian con có số chiều 1 | @sec:pslq-orders |
| $\mathrm{SL}_n(q)$, $\mathrm{PSL}_n(q)$ | nhóm các ma trận có định thức 1, và nhóm thương của nó theo các ma trận vô hướng | @sec:pslq-orders |
| $S$ | tập các bình phương khác 0 của $\mathbb{F}_q$ | @sec:pslq-orders |
| $t_{a,f}$, $u_{ij}(c)$ | các phép co dịch $v \mapsto v + f(v)a$ và $1 + cE_{ij}$ | @sec:pslq-transvections |
| $B$ | nhóm các ma trận tam giác trên khả nghịch | @sec:pslq-flags |
| $U$ | nhóm các ma trận tam giác trên có các số 1 trên đường chéo | @sec:pslq-flags |
| $T$ | nhóm các ma trận chéo khả nghịch | @sec:pslq-flags |
| $\ell(w)$ | số nghịch thế của một hoán vị $w$ | @sec:pslq-flags |
| $U_x$ | nhóm các phần tử chỉ giữ cố định điểm $x$, thêm phần tử 1 | @sec:pslq-subgroups |
| $\mathrm{P}\Gamma\mathrm{L}_2(q)$ | nhóm sinh bởi $\mathrm{PGL}_2(q)$ và $x \mapsto x^p$ | @sec:pslq-automorphisms |
