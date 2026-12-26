---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/05-primes-in-progressions/summary.md
source_hash: "dcb3f386"
translator: agent
reviewed_by: ""
---

- Với $\sigma > 1$, lôgarit của $L(s, \chi)$ là tổng của $\frac{\chi(p)^k}{k p^{ks}}$, và tổng các số hạng với $k \ge 2$ không vượt quá $\frac12$ (@lem:anpr-log-l).
- Nếu $L(1, \chi) \ne 0$ với mọi $\chi \ne \chi_0$ modulo $q$, thì mỗi lớp nguyên tố cùng nhau với $q$ chứa vô hạn số nguyên tố (@prop:anpr-reduction).
- Tích của mọi $L(s, \chi)$ ít nhất là 1 với $s > 1$, nên $L(1, \chi) \ne 0$ với $\chi$ phức (@prop:anpr-complex).
- Với $\chi$ thực, các số $r(n) = \sum_{d \mid n} \chi(d)$ không âm, và $\ge 1$ tại các số chính phương (@lem:anpr-positive). Từ đó ta được $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$ với một hằng số hữu hiệu $c$ (@thm:anpr-lower-bound), và vì thế $L(1, \chi) \ne 0$ trong mọi trường hợp (@thm:anpr-nonvanishing).
- Tổng của $\frac{\log p}{p}$ trên một lớp là $\frac{\log x}{\varphi(q)} + O_q(1)$ (@thm:anpr-dirichlet), và tổng của $\frac1p$ có một hằng số $B(q, a)$ (@cor:anpr-mertens).
- Ta có $L(1 + it, \chi) \ne 0$ (@thm:anpr-line), nên trong giới hạn mọi lớp nguyên tố cùng nhau với $q$ có cùng một tỉ lệ các số nguyên tố (@thm:anpr-prime-number).
- Bình phương của các số nguyên tố chỉ nằm trong các lớp chứa số chính phương, và phần đóng góp của chúng có độ lớn cỡ $\frac{\sqrt x}{\log x}$ (@prop:anpr-squares).
- Với mọi bộ ký hiệu Legendre cho trước đều có các số nguyên tố thỏa mãn (@prop:anpr-prescribed-symbols). Một số là bình phương modulo mọi số nguyên tố, trừ hữu hạn số nguyên tố, thì là số chính phương (@cor:anpr-squares).
- Một cái sàng đếm các lớp và tìm mọi lần thay đổi lớp dẫn đầu (@alg:anpr-class-count, @alg:anpr-race).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi(x; q, a)$, $\theta(x; q, a)$, $\psi(x; q, a)$ | các hàm đếm số nguyên tố trong lớp $a$ modulo $q$ | @sec:anpr-opening |
| $r(n)$ | tổng của một đặc trưng thực theo các ước của $n$ | @sec:anpr-real |
| $B(q, a)$ | hằng số trong tổng của $1/p$ trên một lớp | @sec:anpr-dirichlet |
| $\Pi(x; q, a)$ | các lũy thừa nguyên tố trong một lớp, với các trọng số $1/k$ | @sec:anpr-races |
| $N_q(a)$ | số các căn bậc hai của $a$ modulo $q$ | @sec:anpr-races |
