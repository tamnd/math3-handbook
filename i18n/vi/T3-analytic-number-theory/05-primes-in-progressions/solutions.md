---
title: "Lời giải"
source: content/T3-analytic-number-theory/05-primes-in-progressions/solutions.md
source_hash: "24358de8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anpr-opening
1. Mọi số trong các lớp này là bội của 3. Lớp 3 chứa số nguyên tố 3 và không chứa số nguyên tố nào khác. Lớp 6 không chứa số nguyên tố nào.
2. Số $N$ nguyên tố cùng nhau với 6, nên các ước nguyên tố của nó $\equiv 1$ hoặc $5 \pmod 6$. Nếu tất cả đều $\equiv 1$, thì $N \equiv 1$. Modulo 12 có các lớp 1, 5, 7 và 11, và $77 = 7 \cdot 11 \equiv 5 \pmod{12}$ không có ước nguyên tố nào thuộc lớp 5.
3. Các số là $1, 6, 11, 16, 21, 26$. Chỉ 11 và $16 = 2^4$ là lũy thừa nguyên tố, nên $\psi(30; 5, 1) = \log 11 + \log 2 = 3.09$.
:::

::: answer chk:anpr-reduction
1. $\frac12 \big( \chi_0(n) + \chi_{-4}(n) \big)$.
2. Chứng minh chỉ dùng $|\chi(p)| \le 1$ và tổng theo mọi số nguyên tố. Các số nguyên tố là ước của $q$ cho 0, và điều này làm tổng nhỏ đi.
3. Ở cận của $\frac{L'(s, \chi)}{L(s, \chi)}$ trên $[1, 2]$. Nếu $L(1, \chi) = 0$, thì $\log L(s, \chi)$ chứa $-\log \frac{1}{s - 1}$, và số hạng này có thể khử số hạng chính.
:::

::: answer chk:anpr-complex
1. Thặng dư của $L(s, \chi_0)$ tại 1 là $\frac45$. Giới hạn là $\frac45 \cdot (0.8648^2 + 0.2042^2) \cdot 0.4304 = 0.2719$. Hàng cuối cho $0.001 \cdot 272.44 = 0.2724$.
2. Chẳng hạn $q = 3, 4, 8$: mọi lớp khả nghịch có bình phương bằng 1. (Danh sách đầy đủ là 3, 4, 6, 8, 12, 24.) Nhiều nhất một trong các đặc trưng $\chi \ne \chi_0$ có không điểm tại 1. Với $q = 3$ và $q = 4$ chỉ có một đặc trưng như vậy, và mệnh đề chỉ nói rằng một không điểm là đơn.
3. Với giả thiết này, $P(s) \to \infty$ khi $s \to 1$, do cực điểm của $L(s, \chi_0)$. Nếu chỉ có hữu hạn lũy thừa nguyên tố $p^k \equiv 1$, thì tổng trong @eq:anpr-product sẽ bị chặn. Nhưng $p^{\varphi(q)} \equiv 1$ với mọi $p \nmid q$, nên dù thế nào cũng có vô hạn lũy thừa như vậy.
:::

::: answer chk:anpr-real
1. $r(45) = r(9) r(5) = 1 \cdot 2 = 2$, và $45 = 3^2 + 6^2$ cho 8 cặp, kể cả dấu và thứ tự. $r(50) = r(2) r(25) = 1 \cdot 3 = 3$, và $50 = 1^2 + 7^2 = 5^2 + 5^2$ cho $8 + 4 = 12$ cặp.
2. Bây giờ $|E(x)| \le E$ với $E = \frac12 \sqrt q \log q$. Với $\sqrt x = 4eE$ ta được $x L(1, \chi) \ge E$, nên $L(1, \chi) \ge \frac{1}{16 e^2 E}$. Vậy $c = \frac{1}{8 e^2}$.
3. Ở Bước 1. Với một đặc trưng phức, nói chung $r(n)$ không phải là số thực, và ta không được bỏ các số hạng. Các bước khác đúng với mọi $\chi \ne \chi_0$.
:::

::: answer chk:anpr-dirichlet
1. Bước 3, phép chia. Hệ thức @eq:anpr-times-l vẫn đúng, nhưng vế trái bằng 0. Các bước 1, 2 và 4 vẫn đúng, còn Bước 5 thì thiếu dữ liệu đầu vào. Theo @eq:anpr-ghost, khi đó ta dự đoán $-\log x + O_q(1)$ cho tổng với $\chi$ này.
2. Ta trừ @eq:anpr-mertens của hai lớp cho nhau. Các số hạng $\frac12 \log\log x$ triệt tiêu nhau, và giới hạn là $B(4, 1) - B(4, 3) = -0.334981\ldots$
3. Nếu $d = \gcd(a, q) > 1$, thì $d$ là ước của mọi số trong lớp. Vậy lớp chứa nhiều nhất một số nguyên tố, và tổng bị chặn.
:::

::: answer chk:anpr-asymptotic
1. Khi đó $\chi^2 = \chi_0$, và $L(\sigma, \chi_0)^3 \, |L(\sigma + it, \chi_0)|^4 \, |L(\sigma + 2it, \chi_0)| \ge 1$. Đây là bất đẳng thức cho $\zeta(s)$ sau khi bỏ các số nguyên tố là ước của $q$, và nó chứng minh rằng $\zeta(1 + it) \ne 0$.
2. Giới hạn là 0. Nếu $\Lambda(n) \ne 0$ trong lớp này, thì $n$ là lũy thừa của một số nguyên tố $p \mid q$. Vậy $\psi(x; q, a) \le \sum_{p \mid q} \log x = O_q(\log x)$.
3. Một nửa: hai trong bốn lớp modulo 10.
:::

::: answer chk:anpr-races
1. Chỉ lớp 1, vì $5^2$, $7^2$, $11^2$ và $1$ đều $\equiv 1 \pmod{12}$. Ta dự đoán lớp này đứng cuối cùng. Tới $10^6$ nó có $19\,564$ số nguyên tố, và các lớp khác có $19\,611$, $19\,667$ và $19\,654$.
2. Không. Tại một số nguyên tố như vậy, chỉ số đếm của lớp 3 tăng. Nếu lớp 1 dẫn trước sau số đó, thì trước số đó nó đã dẫn trước rồi.
3. Các số nguyên tố là $5, 13, 17, 29$ và $3, 7, 11, 19, 23$. Các lũy thừa $9$ và $25$ đều $\equiv 1$ với trọng số $\frac12$, và $27 \equiv 3$ với trọng số $\frac13$. Vậy $\Pi(30; 4, 1) = 5$ và $\Pi(30; 4, 3) = 5\frac13$.
:::

::: answer chk:anpr-uses
1. Các ký hiệu của $-1$ và $2$ cho $p \equiv 5 \pmod 8$. Khi đó $\big( \frac 3p \big) = \big( \frac p3 \big) = -1$ cho $p \equiv 2 \pmod 3$. Vậy $p \equiv 5 \pmod{24}$, và số nhỏ nhất là $p = 5$.
2. Một nửa. Theo luật thuận nghịch, $\big( \frac{-3}{p} \big) = \big( \frac p3 \big)$, nên đó là các số nguyên tố $p \equiv 1 \pmod 3$.
3. @thm:anpr-dirichlet cho vô hạn số nguyên tố của mỗi mẫu, và các tỉ lệ bằng nhau nếu mỗi $p$ có trọng số $\frac{\log p}{p}$. Số các số nguyên tố không vượt quá $x$ cần định lý mạnh hơn.
:::

::: answer chk:anpr-computing
1. Cái sàng đếm mọi số nguyên tố trong lớp của nó, và $2 \equiv 2 \pmod 4$. Cuộc đua chỉ lấy các lớp 1 và 3.
2. $-0.20883445 + 0.39609648 + 0.13865040 - 0.26441522 = 0.06149721$, và $B - \frac15 = 0.06149721$.
3. $\log L(1, \chi_{-4}) = \log \frac\pi4 = -0.2416$, rồi $-\frac12 \log L(2, \chi_0) = -\frac12 \log \frac{\pi^2}{8} = -0.1050$, và $-\frac13 \log L(3, \chi_{-4}) = -\frac13 \log \frac{\pi^3}{32} = 0.0105$. Tổng là $-0.3361$, gần $-0.3350$. Với $k$ lẻ, hàm của $\chi_{-4}$ xuất hiện, và với $k$ chẵn, hàm của $\chi_0$ xuất hiện.
:::

## Bài tập

::: solution exr:anpr-six-k-five
Lấy các số nguyên tố $p_1, \dots, p_k$ đều $\equiv 5 \pmod 6$, và đặt $N = 6 p_1 \cdots p_k - 1$. Khi đó $N \equiv 5 \pmod 6$ và $N \ge 5$. Số $N$ nguyên tố cùng nhau với 6, nên các ước nguyên tố của nó $\equiv 1$ hoặc $5$. Chúng không thể đều $\equiv 1$, vì khi đó $N \equiv 1$. Vậy $N$ có một ước nguyên tố $p \equiv 5 \pmod 6$. Số này khác mọi $p_i$, vì $p_i \mid N + 1$. Vậy không danh sách hữu hạn nào đầy đủ. Với danh sách $5, 11$ ta được $N = 329 = 7 \cdot 47$, và số nguyên tố mới là 47.
:::

::: solution exr:anpr-three-square
Với $p = 2$ và $p = 3$, số 3 là bình phương. Với $p > 3$ ta có $\big( \frac 3p \big) = 1$ khi và chỉ khi $p \equiv \pm 1 \pmod{12}$ (@prop:rcp-three-five). Đó là hai trong bốn lớp khả nghịch modulo 12. Theo @thm:anpr-prime-number, tỉ lệ này tiến tới $\frac12$. Tới $10^6$, hai lớp này có $19\,564 + 19\,654 = 39\,218$ số nguyên tố, và hai lớp kia có $39\,278$.
:::

::: solution exr:anpr-last-digits
1. Ta cần các số nguyên tố $p \equiv m \pmod{10^k}$. Vì $m$ có chữ số tận cùng là 1, 3, 7 hoặc 9 nên nó nguyên tố cùng nhau với 10, và do đó $\gcd(m, 10^k) = 1$. @thm:anpr-dirichlet cho vô hạn số như vậy. Với $m = 1111$, các số cần xét là $1111 = 11 \cdot 101$, $11\,111 = 41 \cdot 271$, $21\,111$, $31\,111$ và cứ thế tiếp tục. Số nguyên tố đầu tiên trong đó là $101\,111$.
2. Tỉ lệ là $\frac{1}{\varphi(10^k)} = \frac{1}{4 \cdot 10^{k - 1}}$, theo @thm:anpr-prime-number.
:::

::: solution exr:anpr-detector-eight
Các đặc trưng là $\chi_0$, $\chi_{-4}$, $\chi_8$ và $\chi_{-8}$, với các giá trị

| $n$ | 1 | 3 | 5 | 7 |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{-4}$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_8$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_{-8}$ | $1$ | $1$ | $-1$ | $-1$ |

Cộng các hàng ta được $4, 0, 0, 0$. Vậy $\frac14 (\chi_0 + \chi_{-4} + \chi_8 + \chi_{-8})$ là hàm thứ nhất. Với lớp 3, các hệ số là các giá trị tại 3, và hàm cần tìm là $\frac14 (\chi_0 - \chi_{-4} - \chi_8 + \chi_{-8})$. Theo @lem:anpr-log-l
$$ \sum_{p \equiv 1 \, (8)} \frac{1}{p^s} = \frac14 \big( \log L(s, \chi_0) + \log L(s, \chi_{-4}) + \log L(s, \chi_8) + \log L(s, \chi_{-8}) \big) + R , \qquad |R| \le \frac12 . $$
:::

::: solution exr:anpr-cyclotomic
1. Đa thức $X^q - 1$ là tích của các $\Phi_d$ với $d \mid q$. Vậy $m^q \equiv 1 \pmod p$, và cấp $d$ của $m$ là ước của $q$. Tạm giả sử $d < q$. Khi đó $m$ là nghiệm của $X^d - 1$ và của $\Phi_q$ modulo $p$, và $X^q - 1$ chia hết cho $(X^d - 1) \Phi_q(X)$. Vậy $m$ là nghiệm kép của $X^q - 1$ modulo $p$, và đạo hàm $q m^{q - 1}$ phải $\equiv 0$. Điều này không thể xảy ra, vì $p \nmid q$ và $p \nmid m$. Vậy $d = q$. Cấp này là ước của $p - 1$, và $p \equiv 1 \pmod q$.
2. Lấy các số nguyên tố $p_1, \dots, p_k$ đều $\equiv 1 \pmod q$. Đặt $m = t q p_1 \cdots p_k$ với $t \ge 1$ đủ lớn để $\Phi_q(m) > 1$. Số hạng tự do của $\Phi_q$ là $\pm 1$, vì nó là ước của số hạng tự do $-1$ của $X^q - 1$. Vậy $\Phi_q(m) \equiv \pm 1 \pmod m$. Một ước nguyên tố $p$ của $\Phi_q(m)$ không phải là ước của $m$. Vậy $p \nmid q$, và $p$ khác mọi $p_i$. Theo phần 1, $p \equiv 1 \pmod q$. Vậy không danh sách hữu hạn nào đầy đủ.
:::

::: solution exr:anpr-s-version
1. Ta có $1 < s \le 2$. Theo @eq:anpr-class-series, tổng của $\frac{\Lambda(n)}{n^s}$ theo $n \equiv a$ là $-\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \frac{L'(s, \chi)}{L(s, \chi)}$. Với $\chi \ne \chi_0$, thương này liên tục trên $[1, 2]$ theo @thm:anpr-nonvanishing, nên nó là $O_q(1)$. Với $\chi_0$, cực điểm đơn cho $-\frac{L'(s, \chi_0)}{L(s, \chi_0)} = \frac{1}{s - 1} + O_q(1) = \log x + O_q(1)$. Các lũy thừa nguyên tố với $k \ge 2$ đóng góp không quá $\sum_p \frac{\log p}{p(p - 1)}$. Từ đó ta được điều phải chứng minh.
2. Với $p \le x$ ta có $p^{-s} = p^{-1} p^{-1/\log x} \ge \frac{1}{ep}$. Mọi số hạng đều dương, nên
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac{\log p}{p} \le e \sum_{p \equiv a \, (q)} \frac{\log p}{p^s} = \frac{e \log x}{\varphi(q)} + O_q(1) . $$
Cận này kém hơn $e$ lần. Tổng theo mọi $p$ không cho biết các số nguyên tố dừng ở đâu, nên phép cắt trơn tại $x$ làm mất một thừa số hằng.
:::

::: solution exr:anpr-grouping
Modulo 3, chuỗi là $\sum_{k \ge 0} \big( \frac{1}{3k + 1} - \frac{1}{3k + 2} \big)$. Mọi nhóm đều dương, và nhóm đầu tiên là $\frac12$. Vậy $L(1, \chi_{-3}) > \frac12$.

Modulo 4, chuỗi là $\sum_{k \ge 0} \big( \frac{1}{4k + 1} - \frac{1}{4k + 3} \big)$, và nhóm đầu tiên là $\frac23$. Vậy $L(1, \chi_{-4}) > \frac23$.

Với $\chi_5$, các nhóm là $\frac{1}{u} - \frac{1}{u + 1} - \frac{1}{u + 2} + \frac{1}{u + 3}$ với $u = 5k + 1$. Hàm $\frac1u - \frac{1}{u + 1} = \frac{1}{u(u + 1)}$ giảm, nên $\frac1u - \frac1{u + 1} > \frac{1}{u + 2} - \frac{1}{u + 3}$. Mọi nhóm đều dương, và nhóm đầu tiên là $1 - \frac12 - \frac13 + \frac14 = \frac{5}{12}$. Vậy $L(1, \chi_5) > \frac{5}{12} = 0.41\ldots$ Giá trị đúng là $0.430409$.
:::

::: solution exr:anpr-landau-quotient
Với $\sigma > 1$, tích Euler của $F$ có thừa số ứng với số nguyên tố $p$ là
$$ \frac{1 - p^{-2s}}{(1 - p^{-s})(1 - \chi(p) p^{-s})} = \frac{1 + p^{-s}}{1 - \chi(p) p^{-s}} . $$
Với $\chi(p) = 1$, thừa số này là $1 + 2 p^{-s} + 2 p^{-2s} + \cdots$. Với $\chi(p) = -1$ nó là 1, và với $\chi(p) = 0$ nó là $1 + p^{-s}$. Vậy $F(s) = \sum c_n n^{-s}$ với $c_n \ge 0$ và $c_1 = 1$.

Tạm giả sử $L(1, \chi) = 0$. Khi đó $\zeta(s) L(s, \chi)$ chỉnh hình với $\sigma > 0$. Với $\sigma > \frac12$ ta có $\zeta(2s) \ne 0$, và cực điểm của $\zeta(2s)$ nằm tại $s = \frac12$. Vậy $F$ chỉnh hình với $\sigma > \frac12$. Theo bổ đề Landau (@thm:ands-landau), chuỗi hội tụ với mọi $s > \frac12$ thực, và tại đó $F(s) \ge c_1 = 1$. Nhưng khi $s \to \frac12$ từ bên phải, $\zeta(2s) \to \infty$, và $\zeta(s) L(s, \chi)$ có giới hạn hữu hạn. Vậy $F(s) \to 0$. Đây là một mâu thuẫn.
:::

::: solution exr:anpr-neighbours
Gọi $P_1$ là tích của $k + 1$ số nguyên tố lẻ đầu tiên, và gọi $P_2$ là tích của $k + 1$ số nguyên tố tiếp theo. Theo định lý số dư Trung Hoa, có một số nguyên $a$ với $a \equiv 1 \pmod{P_1}$ và $a \equiv -1 \pmod{P_2}$. Số này nguyên tố cùng nhau với $P_1 P_2$. Theo @thm:anpr-dirichlet, có vô hạn số nguyên tố $p \equiv a \pmod{P_1 P_2}$. Với mỗi số như vậy, $P_1 \mid p - 1$ và $P_2 \mid p + 1$.

Với $k = 2$, tìm trực tiếp ta được số nguyên tố nhỏ nhất: $p = 131$, với $130 = 2 \cdot 5 \cdot 13$ và $132 = 2^2 \cdot 3 \cdot 11$.
:::

::: solution exr:anpr-chi-sum
1. Đặt $S(t) = \sum_{p \le t} \frac{\chi(p) \log p}{p}$. Theo @eq:anpr-chi-lambda, và vì các lũy thừa $p^k$ với $k \ge 2$ có tổng bị chặn, ta được $|S(t)| \le C$ với một hằng số $C$ phụ thuộc vào $q$. Với $2 \le x < y$, phép lấy tổng từng phần cho
$$ \sum_{x < p \le y} \frac{\chi(p)}{p} = \frac{S(y)}{\log y} - \frac{S(x)}{\log x} + \int_x^y \frac{S(t)}{t \log^2 t} \, dt , $$
và giá trị tuyệt đối không vượt quá $\frac{3C}{\log x}$. Vậy chuỗi hội tụ theo tiêu chuẩn Cauchy, và khi $y \to \infty$ ta được cận của phần còn lại.
2. Lôgarit của tích là $\sum_{p \le x} \sum_k \frac{\chi(p)^k}{k p^k}$. Nó hội tụ theo phần 1, vì các số hạng với $k \ge 2$ hội tụ tuyệt đối. Gọi $\lambda$ là giới hạn. Xét chuỗi Dirichlet có hệ số $c_n = \frac{\chi(p)^k}{k}$ tại $n = p^k$ và 0 tại các $n$ khác. Tại $s = 1$, chuỗi này hội tụ tới $\lambda$, vì việc đổi thứ tự của phần hội tụ tuyệt đối không làm thay đổi gì. Theo @thm:ands-convergence, tổng của chuỗi liên tục trên $[1, 2]$. Với $s > 1$, tổng này là $\log L(s, \chi)$. Vậy $e^\lambda = \lim_{s \to 1} L(s, \chi) = L(1, \chi)$.
:::

::: solution exr:anpr-gaps
1. Có vô hạn $p_n$. Nếu mọi khoảng cách không vượt quá $G$, thì lớp sẽ chứa ít nhất $\frac{x - p_1}{G}$ số nguyên tố không vượt quá $x$. Nhưng $\pi(x) = O\big( \frac{x}{\log x} \big)$, và đây là một mâu thuẫn khi $x$ lớn.
2. Tạm giả sử $p_{n + 1} - p_n \le c \log p_n$ với mọi $n \ge n_0$. Khi đó tới $x$ lớp có ít nhất $\frac{x - p_{n_0}}{c \log x} - 1$ số nguyên tố. Vậy $\pi(x; q, a) \cdot \frac{\log x}{x}$ có giới hạn dưới ít nhất là $\frac1c > \frac{1}{\varphi(q)}$. Điều này mâu thuẫn với @thm:anpr-prime-number.
:::

::: solution exr:anpr-local-root
1. Với $p = 2$, lấy $X = 0$. Với $p$ lẻ, tích các ký hiệu của $-1$, $2$ và $-2$ là $\big( \frac 4p \big) = 1$. Vậy chúng không thể đều bằng $-1$, và một trong ba nhân tử có nghiệm. Các nghiệm thực của $f$ là $\pm \sqrt 2$, và chúng không phải là số hữu tỉ. Modulo 8, một bình phương là 0, 1 hoặc 4. Với $X^2 \equiv 0, 1, 4$, các giá trị của $f$ lần lượt $\equiv 4, 2, 4 \pmod 8$. Vậy $f$ không có nghiệm modulo 8.
2. Theo định lý số dư Trung Hoa, chỉ cần tìm một nghiệm modulo mỗi lũy thừa nguyên tố $p^k$. Với $p = 2$ ta có $17 \equiv 1 \pmod 8$, nên 17 là bình phương modulo $2^k$ (@prop:qres-mod-2k). Với $p = 13$ ta có $17 \equiv 2^2$, và với $p = 17$ ta có $13 \equiv 8^2$. Với các $p$ khác, tích các ký hiệu của 13, 17 và $221 = 13 \cdot 17$ là 1, nên một trong ba số là bình phương modulo $p$. Với $p$ lẻ, một nghiệm modulo $p$ của $X^2 - n$ với $p \nmid n$ nâng được lên thành một nghiệm modulo $p^k$ (@thm:zn-hensel). Không số nào trong ba số là số chính phương, nên $g$ không có nghiệm hữu tỉ.
3. Với $X^2 - n$, đây là @cor:anpr-squares. Xét hai số nguyên $n$ và $m$ không phải là số chính phương. Viết cả hai như trong chứng minh của hệ quả đó, với một danh sách chung các số nguyên tố $\ell_1, \dots, \ell_r$. Khi đó $\big( \frac np \big)$ là tích của các $\varepsilon_i$ với $i$ thuộc một tập $I$, và $\big( \frac mp \big)$ là tích với $i$ thuộc một tập $J$. Cả hai tập đều khác rỗng. Ta muốn có các dấu sao cho cả hai tích bằng $-1$. Nếu có một $i \in I \cap J$, đặt $\varepsilon_i = -1$ và mọi dấu khác bằng 1. Nếu không, đặt $\varepsilon_i = \varepsilon_j = -1$ với một $i \in I$ và một $j \in J$. Theo @prop:anpr-prescribed-symbols, có vô hạn số nguyên tố với các dấu này, và modulo một $p$ như vậy, tích $(X^2 - n)(X^2 - m)$ không có nghiệm.
:::

::: solution exr:anpr-error-constant
Đặt $Y = \sqrt q \log q$. Theo @thm:anch-polya-vinogradov, các tổng $\sum_{n \le N} \chi(n)$ có giá trị tuyệt đối không vượt quá $2Y$. Phép lấy tổng từng phần cho $\big| \sum_{m > y} \frac{\chi(m)}{m} \big| \le \frac{4Y}{y}$ với $y \ge 1$. Với $1 \le y \le Y$, tổng theo $y < m \le Y$ không vượt quá $1 + \log Y$, và vì thế toàn bộ phần còn lại là $O(\log q)$.

1. Trong tổng của $\frac{\chi(n) \log n}{n}$, tổng các số hạng với $n \le Y$ là $O(\log^2 q)$. Hàm $\frac{\log t}{t}$ giảm với $t \ge e$, nên theo phép lấy tổng từng phần, các số hạng khác cho $O\big( Y \cdot \frac{\log Y}{Y} \big) = O(\log q)$. Bây giờ ta viết tổng này như trong Bước 2 của chứng minh @thm:anpr-dirichlet. Nó bằng $L(1, \chi)\, T_\chi(x)$ trừ đi tổng của $\frac{\chi(d) \Lambda(d)}{d} \sum_{m > x/d} \frac{\chi(m)}{m}$. Với $d \le \frac xY$, tổng các số hạng này không vượt quá $\frac{4Y}{x} \psi\big( \frac xY \big) \le 16$. Với $\frac xY < d \le x$, tổng của chúng không vượt quá $O(\log q) \sum_{x/Y < d \le x} \frac{\Lambda(d)}{d} = O(\log q)(\log Y + O(1)) = O(\log^2 q)$.
2. Chia cho $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$.
3. Với $\chi$ phức ta có $\chi^2 \ne \chi_0$. Lấy $1 < \sigma \le 2$. Từ @eq:anpr-three-four-one với $t = 0$, từ $L(\sigma, \chi_0) \le \frac{2}{\sigma - 1}$ và từ $L(\sigma, \chi^2) = O(\log q)$, ta được $|L(\sigma, \chi)| \ge c_1 (\sigma - 1)^{3/4} (\log q)^{-1/4}$. Theo cận của $L'$, ta cũng có $|L(\sigma, \chi) - L(1, \chi)| \le C (\sigma - 1) \log^2 q$. Đặt $\sigma - 1 = \delta (\log q)^{-9}$. Khi đó
$$ |L(1, \chi)| \ge \big( c_1 \delta^{3/4} - C \delta \big) (\log q)^{-7} , $$
và với một $\delta > 0$ nhỏ cố định, biểu thức trong ngoặc là dương.
4. Trong Bước 5 của chứng minh, sai số là một trung bình theo các đặc trưng. Đặc trưng $\chi_0$ cho $O(\log q)$, vì $\sum_{p \mid q} \frac{\log p}{p - 1} \le \sum_{p \mid q} \log p \le \log q$. Mỗi $\chi$ phức cho $O(\log^2 q \cdot \log^7 q)$. Số các đặc trưng thực bằng số các lớp $a$ với $a^2 \equiv 1$. Số này không vượt quá $2^{\omega(q) + 1} \le 2 \tau(q) \le 4 \sqrt q$. Vậy chúng cho không quá $\frac{1}{\varphi(q)} \cdot 4 \sqrt q \cdot O(\sqrt q \log^3 q) = \frac{q}{\varphi(q)} \cdot O(\log^3 q)$. Nếu $q$ có $w$ ước nguyên tố, thì $\frac{q}{\varphi(q)} = \prod_{p \mid q} \frac{p}{p - 1} \le \prod_{i = 1}^{w} \frac{i + 1}{i} = w + 1 = O(\log q)$. Kết hợp lại, sai số là $O(\log^9 q)$. Thừa số $\sqrt q$ chỉ thuộc về một số ít đặc trưng thực, và trung bình có thừa số $\frac{1}{\varphi(q)}$.
:::

::: solution exr:anpr-first-digits
1. Các số nguyên tố có chữ số đầu tiên là 1 nằm trong các khoảng $[10^j, 2 \cdot 10^j)$. Theo định lý số nguyên tố, một khoảng như vậy chứa $\pi(2 \cdot 10^j) - \pi(10^j) \sim \frac{10^j}{j \log 10}$ số nguyên tố. Trong tổng theo $j \le k$, các số hạng cuối chiếm phần chính, và $D(2 \cdot 10^k) \sim \frac{10^k}{k \log 10} \big( 1 + \frac{1}{10} + \frac{1}{100} + \cdots \big) = \frac{10}{9} \cdot \frac{10^k}{k \log 10}$. Vì $\pi(2 \cdot 10^k) \sim \frac{2 \cdot 10^k}{k \log 10}$ nên tỉ số tiến tới $\frac59$. Tới $10^{k + 1}$, không có thêm số nguyên tố nào của $D$, nhưng $\pi(10^{k + 1}) \sim \frac{10 \cdot 10^k}{k \log 10}$. Vậy tỉ số tiến tới $\frac19$.
2. Đặt $u = d \cdot 10^k$ và $v = (d + 1) 10^k$. Theo phép lấy tổng từng phần và $\pi(t) \sim \frac{t}{\log t}$
$$ \sum_{u \le p < v} \frac1p = \frac{\pi(v)}{v} - \frac{\pi(u)}{u} + \int_u^v \frac{\pi(t)}{t^2} \, dt + O\Big( \frac 1u \Big) = o\Big( \frac1k \Big) + (1 + o(1)) \int_u^v \frac{dt}{t \log t} , $$
vì cả $\frac{\pi(v)}{v}$ và $\frac{\pi(u)}{u}$ đều là $\frac{1 + o(1)}{k \log 10}$. Trong tích phân, $\log t = k \log 10 + O(1)$. Vậy tổng là $\frac{\log(1 + 1/d)}{k \log 10} + o\big( \frac1k \big)$. Cộng theo $k \le K$ với $10^K \le x < 10^{K + 1}$, ta được $\log_{10}\big( 1 + \frac1d \big) \log K + o(\log K)$, và $\log\log x = \log K + O(1)$. Một khoảng không đầy đủ làm tổng thay đổi $O(\frac1K)$.
:::

::: solution exr:anpr-mobius-classes
*Trường hợp thứ nhất: $\gcd(a, q) = 1$.* Đặt $a_n = 1 + \mu(n)$ với $n \equiv a \pmod q$ và $a_n = 0$ với các $n$ khác. Khi đó $0 \le a_n \le 2$ và $A(x) \le 2x$. Với $\sigma > 1$, chuỗi $\sum \chi(n) \mu(n) n^{-s}$ là $\frac{1}{L(s, \chi)}$. Theo @eq:anch-class-sum
$$ F(s) = \sum_n \frac{a_n}{n^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \Big( L(s, \chi) + \frac{1}{L(s, \chi)} \Big) . $$
Theo @thm:anpr-line, mọi hàm $\frac{1}{L(s, \chi)}$ chỉnh hình ở gần mỗi điểm với $\sigma \ge 1$. Tại $s = 1$, hàm $\frac{1}{L(s, \chi_0)}$ có giá trị 0. Các hàm $L(s, \chi)$ với $\chi \ne \chi_0$ cũng chỉnh hình, và $L(s, \chi_0)$ có cực điểm đơn tại 1 với thặng dư $\frac{\varphi(q)}{q}$. Vậy $F(s) - \frac{1/q}{s - 1}$ chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$. Theo @thm:anpt-tauberian, $A(x) \sim \frac xq$. Số các $n \le x$ thuộc lớp là $\frac xq + O(1)$. Hiệu của chúng là $M(x; q, a) = o(x)$.

*Trường hợp thứ hai: $d = \gcd(a, q) > 1$.* Viết $n = dm$. Khi đó $n \equiv a \pmod q$ có nghĩa là $m \equiv \frac ad \pmod{\frac qd}$. Nếu $\gcd(m, d) > 1$, thì $n$ chia hết cho bình phương của một số nguyên tố và $\mu(n) = 0$. Nếu $\gcd(m, d) = 1$, thì $\mu(n) = \mu(d) \mu(m)$. Vì $\frac ad$ nguyên tố cùng nhau với $\frac qd$, các $m$ này nguyên tố cùng nhau với $\frac qd$ và với $d$, nên chúng nguyên tố cùng nhau với $q$. Cả hai điều kiện chỉ phụ thuộc vào $m$ modulo $q$. Vậy $M(x; q, a)$ bằng $\mu(d)$ nhân với một tổng của không quá $q$ hàm $M(\frac xd; q, b)$ với $\gcd(b, q) = 1$. Theo trường hợp thứ nhất, mỗi hàm này là $o(x)$.
:::

::: solution exr:anpr-dirichlet-memoir
Ghi chú để đọc. Ở đây $a$ chạy qua các bình phương modulo $p$ và $b$ chạy qua các số không phải là bình phương modulo $p$, cả hai đều nằm giữa 0 và $p$.

1. Với $p = 4k + 3$, Dirichlet tìm được $L(1, \chi) = \frac{\pi}{p \sqrt p} \big( \sum b - \sum a \big)$. Tổng $\sum a + \sum b = \frac{p(p - 1)}{2}$ là số lẻ. Vậy hiệu cũng là số lẻ, và nó khác 0. Với $p = 4k + 1$, ông tìm được $L(1, \chi) = \frac{1}{\sqrt p} \log \frac{\prod \sin(\pi b/p)}{\prod \sin(\pi a/p)}$. Lúc này một định lý của Gauss giúp ta. Với $\zeta = e^{2\pi i/p}$, có các đa thức $Y$, $Z$ với hệ số nguyên và $2 \prod (X - \zeta^a) = Y - Z \sqrt p$, $2 \prod (X - \zeta^b) = Y + Z \sqrt p$. Tại $X = 1$, tích của hai đẳng thức là $g^2 - p h^2 = 4p$, với $g = Y(1)$ và $h = Z(1)$. Vậy $g = pj$ và $h^2 - p j^2 = -4$. Nếu hai tích các sin bằng nhau, thì $h = 0$ và $p j^2 = 4$. Điều này không thể xảy ra với một số nguyên tố $p = 4k + 1$.
2. Với $s = 1 + \rho$ thực, ông cộng lôgarit của mọi hàm L. Tổng này không âm, và hàm của đặc trưng chính cho $\log \frac1\rho$ cùng một số hạng bị chặn. Nếu một hàm của đặc trưng phức có không điểm tại 1, thì hàm liên hợp cũng có không điểm tại đó, và hai hàm này cho không quá $-2 \log \frac1\rho$ cùng một số hạng bị chặn. Đây là lập luận của @prop:anpr-complex.
3. Ông chia các hàm thành ba loại: hàm chính, các hàm thực và các hàm phức. Với các hàm thực, ông nói rằng chứng minh đầu tiên của mình gián tiếp và phức tạp, và ông bỏ qua nó. Ông nhắc tới một mối liên hệ với số các dạng toàn phương có định thức cho trước. Trong mối liên hệ này, $L(1, \chi)$ là một bội dương của số lớp tương ứng, mà số lớp nào cũng ít nhất là 1. Các bài báo của ông năm 1839 và 1840 chứa công thức này, và T2 có dạng hiện đại của nó.
:::

::: solution exr:anpr-races
Hàm `RunRace` trong `examples/T3/progressions/race.go` là một chương trình như vậy. Phép thử in ra các cuộc đua có một tùy chọn cho điểm cuối. Trong thư mục `examples`, chạy:

```sh
go test -count=1 -timeout 3h -v -run TestRaces ./T3/progressions -args -upto 100000000
```

1. Có $5\,761\,455$ số nguyên tố không vượt quá $10^8$. Với mỗi $q$, một trong số đó là ước của $q$ và không thuộc lớp nào của cuộc đua.

| $q$ | số các số nguyên tố mà tại đó một lớp dẫn đầu | số lần hòa | số lần thay đổi |
| --- | --- | --- | --- |
| 3 | lớp 2: $5\,761\,454$ | 0 | 1 |
| 4 | lớp 1: $1\,940$, lớp 3: $5\,759\,230$ | 284 | 125 |
| 5 | lớp 1: $111\,919$, lớp 2: $2\,822\,658$, lớp 3: $2\,799\,305$, lớp 4: $292$ | $27\,280$ | $5\,791$ |
| 8 | lớp 3: $1\,702\,523$, lớp 5: $2\,117\,331$, lớp 7: $1\,907\,447$ | $34\,153$ | $7\,453$ |

2. Giữa $10^6$ và $10^8$, lớp 1 vươn lên dẫn đầu 38 lần. Mọi khoảng này nằm giữa $12\,306\,137$ và $12\,382\,367$. Khoảng dài nhất bắt đầu tại $12\,361\,513$ và kết thúc tại $12\,377\,311$, khi lớp 3 lại dẫn đầu.
3. Không, ít nhất là tới $10^8$. Các lớp 1 và 4 modulo 5 cũng là các lớp chứa số chính phương, nhưng chúng dẫn đầu tại một số số nguyên tố. Vậy một lớp chứa số chính phương vẫn có thể dẫn đầu, và kết quả này không chứng minh điều gì với mọi $x$.
:::

::: solution exr:anpr-lean
Điều kiện $\gcd(a, q) = 1$ nói rằng $a$ khả nghịch modulo $q$, và một tập vô hạn các số tự nhiên có một phần tử lớn hơn mỗi $n$. Với phần thứ hai, lấy $q = 4$ và $a = 1$. Mathlib có định lý về tổng của hai bình phương là `Nat.Prime.sq_add_sq`.

```lean
import Mathlib

theorem prime_in_class {q : ℕ} [NeZero q] {a : ℕ} (ha : a.Coprime q) (n : ℕ) :
    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] := by
  have hu : IsUnit (a : ZMod q) := (ZMod.isUnit_iff_coprime a q).mpr ha
  obtain ⟨p, ⟨hp, hpa⟩, hn⟩ := (Nat.infinite_setOfPred_prime_and_eq_mod hu).exists_gt n
  exact ⟨p, hn, hp, (ZMod.natCast_eq_natCast_iff p a q).mp hpa⟩

theorem prime_sum_of_squares (n : ℕ) : ∃ p > n, p.Prime ∧ ∃ x y : ℕ, x ^ 2 + y ^ 2 = p := by
  obtain ⟨p, hn, hp, h1⟩ := prime_in_class (q := 4) (a := 1) (by decide) n
  have : Fact p.Prime := ⟨hp⟩
  have h3 : p % 4 ≠ 3 := by
    have : p % 4 = 1 % 4 := h1
    omega
  exact ⟨p, hn, hp, Nat.Prime.sq_add_sq h3⟩
```
:::
