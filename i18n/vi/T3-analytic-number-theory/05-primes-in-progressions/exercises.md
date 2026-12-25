---
title: "Bài tập"
source: content/T3-analytic-number-theory/05-primes-in-progressions/exercises.md
source_hash: "63070441"
translator: agent
reviewed_by: ""
---

::: exercise exr:anpr-six-k-five {level=1}
Hãy dùng lập luận của Euclid để chứng tỏ rằng có vô hạn số nguyên tố $p \equiv 5 \pmod 6$. Chứng minh của bạn cho số nguyên tố mới nào với danh sách $5, 11$?
:::

::: exercise exr:anpr-three-square {level=1}
Với những số nguyên tố $p$ nào thì 3 là bình phương modulo $p$? Hãy tìm giới hạn của tỉ lệ của chúng trong mọi số nguyên tố. Hãy so sánh giới hạn này với các số đếm của các lớp modulo 12 tới $10^6$.
:::

::: exercise exr:anpr-last-digits {level=1}
1. Cho $m$ là một số có $k$ chữ số với chữ số tận cùng là 1, 3, 7 hoặc 9. Hãy chứng tỏ rằng có vô hạn số nguyên tố mà $k$ chữ số cuối là các chữ số của $m$. Hãy tìm số nhỏ nhất với $m = 1111$.
2. Tỉ lệ các số nguyên tố kết thúc bằng các chữ số của $m$ là bao nhiêu?
:::

::: exercise exr:anpr-detector-eight {level=1}
Hãy viết hàm bằng 1 với $n \equiv 1 \pmod 8$ và bằng 0 với $n$ khác qua bốn đặc trưng modulo 8. Hãy làm như vậy với lớp 3. Sau đó hãy viết $\sum_{p \equiv 1 \, (8)} p^{-s}$ qua các hàm $\log L(s, \chi)$.
:::

::: exercise exr:anpr-cyclotomic {level=2}
Cho $q \ge 2$, và cho $\Phi_q$ là đa thức chia đường tròn của T1 (@def:cheb-cyclotomic). Bạn không được dùng các đặc trưng.

1. Cho $p \nmid q$ là một ước nguyên tố của $\Phi_q(m)$ với một số nguyên $m$. Hãy chứng tỏ rằng $m$ có cấp $q$ modulo $p$, và suy ra $p \equiv 1 \pmod q$.
2. Hãy suy ra rằng có vô hạn số nguyên tố $\equiv 1 \pmod q$.
:::

::: exercise exr:anpr-s-version {level=2}
Cho $\gcd(a, q) = 1$, $x \ge e$ và $s = 1 + \frac{1}{\log x}$.

1. Hãy chứng tỏ rằng $\sum_{p \equiv a \, (q)} \frac{\log p}{p^s} = \frac{\log x}{\varphi(q)} + O_q(1)$, trong đó tổng lấy theo mọi số nguyên tố của lớp.
2. Hãy suy ra một cận trên của tổng các $\frac{\log p}{p}$ theo các $p \le x$ trong lớp. Cận này kém @thm:anpr-dirichlet bao nhiêu lần?
:::

::: exercise exr:anpr-grouping {level=2}
Không dùng lý thuyết, hãy chứng tỏ rằng $L(1, \chi) > 0$ với đặc trưng $\chi \ne \chi_0$ modulo 3, với đặc trưng như vậy modulo 4, và với $\chi_5$. Hãy nhóm các số hạng của chuỗi.
:::

::: exercise exr:anpr-landau-quotient {level=2}
Cho $\chi \ne \chi_0$ là một đặc trưng thực. Hãy chứng minh $L(1, \chi) \ne 0$ bằng hàm $F(s) = \frac{\zeta(s) L(s, \chi)}{\zeta(2s)}$ và bổ đề Landau. Bạn không được dùng @lem:anpr-positive. Gợi ý: điều gì xảy ra với $F$ tại $s = \frac12$?
:::

::: exercise exr:anpr-neighbours {level=2}
Cho $k \ge 1$. Hãy chứng tỏ rằng có vô hạn số nguyên tố $p$ sao cho mỗi số $p - 1$ và $p + 1$ có nhiều hơn $k$ ước nguyên tố khác nhau. Hãy tìm một số nguyên tố như vậy với $k = 2$.
:::

::: exercise exr:anpr-chi-sum {level=2}
Cho $\chi \ne \chi_0$ là một đặc trưng modulo $q$.

1. Hãy chứng tỏ rằng $\sum_p \frac{\chi(p)}{p}$ hội tụ, và phần với $p > x$ là $O_q\big( \frac{1}{\log x} \big)$.
2. Hãy suy ra rằng $\prod_{p \le x} \big( 1 - \frac{\chi(p)}{p} \big)^{-1} \to L(1, \chi)$ khi $x \to \infty$.
:::

::: exercise exr:anpr-gaps {level=2}
Cho $\gcd(a, q) = 1$, và cho $p_1 < p_2 < \cdots$ là các số nguyên tố thuộc lớp $a$ modulo $q$.

1. Hãy chứng tỏ rằng các khoảng cách $p_{n + 1} - p_n$ không bị chặn.
2. Hãy chứng tỏ rằng $\frac{p_{n + 1} - p_n}{\log p_n} > c$ với vô hạn $n$, với mỗi $c < \varphi(q)$.
:::

::: exercise exr:anpr-local-root {level=3}
1. Hãy chứng tỏ rằng $f(X) = (X^2 + 1)(X^2 - 2)(X^2 + 2)$ có nghiệm modulo mọi số nguyên tố, nhưng không có nghiệm hữu tỉ và không có nghiệm modulo 8.
2. Hãy chứng tỏ rằng $g(X) = (X^2 - 13)(X^2 - 17)(X^2 - 221)$ có nghiệm modulo mọi số nguyên $m \ge 1$ nhưng không có nghiệm hữu tỉ.
3. Hãy chứng tỏ rằng không đa thức $X^2 - n$ nào và không tích nào của hai đa thức như vậy có nghiệm modulo mọi số nguyên tố, trừ khi nó có một nghiệm nguyên.
:::

::: exercise exr:anpr-error-constant {level=3}
Sai số trong @thm:anpr-dirichlet phụ thuộc vào $q$ như thế nào? Cho $q \ge 3$ và $T_\chi(x) = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d}$. Mọi hằng số ở đây là tuyệt đối.

1. Hãy chứng tỏ rằng $L(1, \chi)\, T_\chi(x) = O(\log^2 q)$ với $\chi \ne \chi_0$. Hãy dùng @thm:anch-polya-vinogradov cho các tổng bên trong với $m > \sqrt q \log q$ và một cận tầm thường cho các tổng khác.
2. Hãy suy ra $T_\chi(x) = O(\sqrt q \, \log^3 q)$ với $\chi$ thực.
3. Hãy chứng tỏ rằng $|L(1, \chi)| \ge \frac{c}{\log^7 q}$ với $\chi$ phức. Hãy dùng @eq:anpr-three-four-one với $t = 0$, và @prop:anch-near-one.
4. Hãy chứng tỏ rằng sai số trong @eq:anpr-dirichlet là $O(\log^9 q)$. Vì sao thừa số $\sqrt q$ biến mất?
:::

::: exercise exr:anpr-first-digits {level=3}
Cho $D$ là tập các số nguyên tố có chữ số thập phân đầu tiên là $d$, và cho $D(x)$ là số các $p \le x$ thuộc $D$.

1. Với $d = 1$, hãy chứng tỏ rằng $\frac{D(x)}{\pi(x)}$ tiến tới $\frac59$ dọc theo $x = 2 \cdot 10^k$ và tiến tới $\frac19$ dọc theo $x = 10^k$.
2. Hãy chứng tỏ rằng $\frac{1}{\log\log x} \sum_{p \le x,\, p \in D} \frac1p \to \log_{10} \big( 1 + \frac1d \big)$.
:::

::: exercise exr:anpr-mobius-classes {level=3}
Cho $M(x; q, a)$ là tổng của $\mu(n)$ theo các $n \le x$ với $n \equiv a \pmod q$. Hãy chứng tỏ rằng $M(x; q, a) = o(x)$ khi $x \to \infty$, với mỗi $q \ge 1$ và mỗi số nguyên $a$. Hãy bắt đầu với $\gcd(a, q) = 1$ và các số $1 + \mu(n) \ge 0$.
:::

::: exercise exr:anpr-dirichlet-memoir {level=4 source=dirichlet1837}
Hãy đọc công trình năm 1837. Một bản dịch tiếng Anh có trên arXiv với số hiệu 0808.1408.

1. Trước hết Dirichlet lấy một môđun nguyên tố. Ông chứng tỏ $L(1, \chi) \ne 0$ với đặc trưng thực modulo $p$ như thế nào khi $p = 4k + 3$, và khi $p = 4k + 1$? Hãy viết cả hai chứng minh theo ký hiệu của chúng ta.
2. Ông xử lý các đặc trưng phức như thế nào?
3. Ông nói gì về các đặc trưng thực với một môđun không phải là số nguyên tố?
:::

::: exercise exr:anpr-races {level=2 compute=true}
Hãy viết @alg:anpr-race thành một chương trình. Hãy chạy các cuộc đua của mọi lớp nguyên tố cùng nhau với $q$, với $q = 3, 4, 5, 8$ tới $10^8$.

1. Với mỗi $q$, hãy tìm số lần thay đổi, và số các số nguyên tố mà tại đó mỗi lớp dẫn đầu.
2. Modulo 4, hãy tìm các khoảng sau $10^6$ mà lớp 1 dẫn đầu.
3. Lớp 1 modulo 8 có bao giờ dẫn đầu không?
:::

::: exercise exr:anpr-lean {level=2 lean=true}
Mathlib có định lý Dirichlet là `Nat.infinite_setOfPred_prime_and_eq_mod`. Hãy chứng minh trong Lean:

1. với $\gcd(a, q) = 1$ và mỗi $n$, có một số nguyên tố $p > n$ với $p \equiv a \pmod q$;
2. với mỗi $n$, có một số nguyên tố $p > n$ là tổng của hai bình phương.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao các đặc trưng phức là trường hợp dễ.
- Một tờ báo viết: "Các số nguyên tố thích các chữ số tận cùng 3 và 7." Điều gì đúng trong câu này, và điều gì sai?
- Dự án: chọn một môđun $q$ mà 1 có nhiều căn bậc hai modulo $q$, chẳng hạn 24. Hãy chạy cuộc đua của mọi lớp, và so sánh các hiệu đã chuẩn hóa với @prop:anpr-squares.
