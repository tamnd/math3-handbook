---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/summary.md
source_hash: "8214ee40"
translator: agent
reviewed_by: ""
---

- Sai số trong một lớp modulo $q$ là một trung bình theo các đặc trưng modulo $q$. Ta có thể thay chúng bằng các đặc trưng nguyên thủy, và việc này tốn $O(\log^2 qy)$ (@lem:anbv-reduction). Khi đó một đặc trưng nguyên thủy modulo $r$ được tính với trọng số khoảng $\frac{1}{\varphi(r)}$, sai khác một lôgarit (@lem:anbv-phi-sum).
- Các dẫn tử tới một lũy thừa của $\log x$ cần định lý Siegel-Walfisz (@lem:anbv-small-conductors). Với các lũy thừa lớn, chứng minh của nó không cho cách nào để tính hằng số trong số hạng sai số.
- Với các dẫn tử lớn hơn, đồng nhất thức Vaughan và sàng lớn chặn tổng của mọi $\max_y |\psi(y, \chi)|$ bởi $(x + x^{5/6} Q + x^{1/2} Q^2) \log^4 x$ (@thm:anbv-vaughan-mean).
- Các sai số lớn nhất với mọi $q \le \sqrt x \, (\log x)^{-A - 5}$ có tổng là $O_A(x (\log x)^{-A})$ (@thm:anbv-bombieri-vinogradov). Điều này cũng đúng cho $\pi$ (@cor:anbv-pi-form), với các trọng số $\tau(q)^k$ và một lũy thừa lớn hơn (@cor:anbv-weighted), và cho $\mu$ (@thm:anbv-mobius).
- Trung bình bình phương trên mọi lớp là nhỏ với các môđun tới $x (\log x)^{-A}$ (@thm:anbv-bdh). Nó không nói gì về lớp xấu nhất hoặc về một lớp cố định.
- Các số $p - 1$ với $p \le x$ có tổng cộng $1.9436 x$ ước, sai khác một sai số nhỏ hơn (@thm:anbv-titchmarsh).
- Các số nguyên tố có mức phân bố $\frac12$ (@def:anbv-level). Giả thuyết Elliott-Halberstam nói rằng mức này là 1. Mọi mức trên $\frac12$ cho các khoảng cách bị chặn giữa các số nguyên tố, và Zhang và Maynard đã chứng minh các khoảng cách bị chặn mà không cần đến mức như vậy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E(y; q, a)$ | $\psi(y; q, a) - \frac{y}{\varphi(q)}$ | @sec:anbv-opening |
| $E^*(x, q)$ | giá trị lớn nhất của $\lvert E(y; q, a) \rvert$ trên $1 \le y \le x$ và $a$ nguyên tố cùng nhau với $q$ | @sec:anbv-opening |
| $\psi(y, \chi)$ | $\sum_{n \le y} \Lambda(n) \chi(n)$ | @sec:anbv-reduction |
| $C$ | $\prod_p \big( 1 + \frac{1}{p(p - 1)} \big) = 1.9436\ldots$ | @sec:anbv-reduction |
| $R_1$ | giới hạn giữa dẫn tử nhỏ và dẫn tử lớn, một lũy thừa của $\log x$ | @sec:anbv-theorem |
| $M(y, \chi)$ | $\sum_{n \le y} \mu(n) \chi(n)$ | @sec:anbv-forms |
| $\theta$ | một số mũ của $x$, một mức phân bố | @sec:anbv-level |
