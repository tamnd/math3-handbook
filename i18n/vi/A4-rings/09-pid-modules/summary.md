---
title: Tóm tắt
source: content/A4-rings/09-pid-modules/summary.md
source_hash: "d58459b8"
translator: agent
reviewed_by: ""
---

- Hai ma trận trên $R$ tương đương khi $B = PAQ$ với $P$ và $Q$ khả nghịch (@def:snf-equivalent). Các ma trận tương đương trình bày các môđun đẳng cấu. Ma trận đặc trưng $xI - A$ trên $F[x]$ và một ma trận số nguyên là hai trường hợp của một lý thuyết.
- Trên một miền iđêan chính, mọi môđun con của $R^n$ tự do với hạng không quá $n$ (@thm:snf-submodule-free), và mọi môđun hữu hạn sinh có một ma trận trình bày với các cột độc lập (@prop:snf-presentation-exists). Trên $\mathbb{Z}[x]$, iđêan $(2, x)$ không tự do (@pit:snf-not-pid).
- Bước Bézout thay hai phần tử $a, b$ bằng một ước chung lớn nhất và $0$ nhờ một ma trận có định thức $1$ (@lem:snf-bezout-step). Nhờ nó, mọi ma trận trên một miền iđêan chính tương đương với một ma trận đường chéo $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ với $d_1 \mid d_2 \mid \dots \mid d_r$ (@thm:snf-smith). Các tích $d_1 \cdots d_k$ là các ước chung lớn nhất $\Delta_k(A)$ của các định thức con cỡ $k \times k$, nên dạng này duy nhất sai khác phần tử khả nghịch (@prop:snf-minors). Trên một miền Euclid, phép chia có dư tính được nó (@alg:snf-smith).
- Một môđun con $N$ của $R^n$ có các cơ sở xếp chồng: một cơ sở $e_1, \dots, e_n$ của $R^n$ và $d_1 \mid \dots \mid d_r$ sao cho $d_1 e_1, \dots, d_r e_r$ là một cơ sở của $N$ (@prop:snf-stacked). Khi đó $R^n / N \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r}$ (@cor:snf-quotient-of-stacked).
- Định lý cấu trúc: một môđun hữu hạn sinh trên một miền iđêan chính là $R^s \oplus R/(d_1) \oplus \dots \oplus R/(d_t)$ với các phần tử không khả nghịch $d_1 \mid \dots \mid d_t$ (@thm:snf-structure), và cũng là $R^s$ cộng các môđun cyclic $R/(p^e)$ với $p$ bất khả quy (@thm:snf-elementary). Linh hóa tử của phần xoắn là $(d_t)$ (@prop:snf-annihilator).
- Hạng, các nhân tử bất biến và các ước sơ cấp được xác định bởi $M$ (@thm:snf-uniqueness). Chứng minh đếm các số chiều $c_k(p)$ của $p^{k-1}T / p^kT$ trên trường $R/(p)$.
- Hệ quả. Một môđun hữu hạn sinh không xoắn là tự do (@cor:snf-torsion-free). Phần xoắn chẻ ra, với một phần bù không duy nhất (@cor:snf-torsion-split); $M$ cần đúng $s + t$ phần tử sinh (@prop:snf-generators); và $\mathbb{Z}/m \oplus \mathbb{Z}/n$ là cyclic khi và chỉ khi $\gcd(m, n) = 1$ (@cor:snf-cyclic-test).
- Với $R = \mathbb{Z}$, chương này cho cấu trúc của các nhóm abel hữu hạn sinh của A3 (@cor:snf-abelian-groups). Mặt phẳng $\mathbb{Z}^2$ có $\sigma(n)$ nhóm con có chỉ số $n$ (@prop:snf-sublattice-count).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \sim b$ | $a$ và $b$ liên kết | @sec:snf-smith |
| $\ell(a)$ | số nhân tử bất khả quy của $a \neq 0$, tính cả bội | @sec:snf-smith |
| $\Delta_k(A)$ | một ước chung lớn nhất của các định thức con cỡ $k \times k$ của $A$ | @sec:snf-smith |
| $\operatorname{diag}(d_1, \dots, d_r)$ | ma trận đường chéo với các phần tử $d_1, \dots, d_r$ | @sec:snf-smith |
| $M_{\mathrm{tors}}$ | môđun con xoắn của $M$ | @sec:snf-uniqueness |
| $c_k(p)$ | số chiều của $p^{k-1}T / p^k T$ trên $R/(p)$ | @sec:snf-uniqueness |
| $\sigma(n)$ | tổng các ước dương của $n$ | @sec:snf-abelian |
