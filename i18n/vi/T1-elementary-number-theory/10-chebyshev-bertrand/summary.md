---
title: Tóm tắt
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/summary.md
source_hash: "d921e737"
translator: agent
reviewed_by: ""
---

- Hàm đếm số nguyên tố $\pi(x)$ đếm các số nguyên tố đến $x$ (@def:cheb-prime-counting). Các hàm Chebyshev $\theta(x)$ và $\psi(x)$ gán cho mỗi số nguyên tố, hoặc lũy thừa nguyên tố, trọng số $\log p$ (@def:cheb-theta-psi). Gauss và Legendre phỏng đoán rằng $\pi(x)$ gần với $x/\log x$.
- Số mũ của một số nguyên tố trong $n!$ là $\sum_k \lfloor n/p^k \rfloor = (n - s_p(n))/(p - 1)$ (@def:cheb-valuation, @thm:cheb-legendre-formula). Số mũ trong $\binom{m + n}{m}$ là số lần nhớ trong phép cộng $m + n$ trong cơ số $p$ (@prop:cheb-kummer).
- $\binom{2n}{n}$ nằm giữa $4^n/(2n)$ và $4^n$ (@prop:cheb-central-bounds). Các lũy thừa nguyên tố của nó không vượt quá $2n$, nó chứa mỗi số nguyên tố trong $(n, 2n]$ đúng một lần và không chứa số nguyên tố nào trong $(2n/3, n]$ (@prop:cheb-central-primes).
- Tích các số nguyên tố đến $n$ nhỏ hơn $4^n$ (@prop:cheb-primorial). Cùng với hệ số trung tâm, điều này cho $\frac12 \log 2 \cdot n/\log n \leq \pi(n) < 4n/\log n$ (@thm:cheb-bounds). Định lý số nguyên tố, $\pi(x) \log x/x \to 1$, được chứng minh năm 1896 (@rem:cheb-pnt).
- Với mọi $n \geq 1$ có một số nguyên tố trong $(n, 2n]$ (@thm:cheb-bertrand), nên $p_{k + 1} < 2p_k$ (@prop:cheb-gaps).
- $\sum_{p \leq x} 1/p > \log \log x - 1$, nên tổng các $1/p$ phân kỳ (@prop:cheb-reciprocals).
- Một số nguyên tố $q \nmid n$ chia hết $\Phi_n(a)$ thì $\equiv 1 \pmod n$ (@def:cheb-cyclotomic, @prop:cheb-cyclotomic-divisors), nên có vô hạn số nguyên tố $\equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). Định lý Dirichlet cho vô hạn số nguyên tố trong mỗi lớp $a$ với $\gcd(a, n) = 1$ (@thm:cheb-dirichlet).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi(x)$ | số các số nguyên tố $p$ với $p$ không vượt quá $x$ | @sec:cheb-counting |
| $\theta(x)$ | hàm Chebyshev, tổng các $\log p$ trên các số nguyên tố $p$ không vượt quá $x$ | @sec:cheb-counting |
| $\psi(x)$ | hàm Chebyshev, tổng các $\Lambda(n)$ trên các $n$ không vượt quá $x$ | @sec:cheb-counting |
| $v_p(n)$ | định giá $p$-adic của một số nguyên khác không $n$, số $k$ lớn nhất mà $p^k$ chia hết $n$ | @sec:cheb-legendre-formula |
| $s_p(n)$ | tổng các chữ số của $n$ trong cơ số $p$ | @sec:cheb-legendre-formula |
| $n\#$ | giai thừa nguyên tố, tích các số nguyên tố $p$ không vượt quá $n$ | @sec:cheb-bounds |
| $\Phi_n(x)$ | đa thức chia đường tròn thứ $n$, tích các $x - \zeta$ trên các căn nguyên thủy bậc $n$ của đơn vị $\zeta$ | @sec:cheb-progressions |
| $\operatorname{li}(x)$ | tích phân lôgarit, tích phân của $1/\log t$ từ 2 đến $x$ | @sec:cheb-bounds |
