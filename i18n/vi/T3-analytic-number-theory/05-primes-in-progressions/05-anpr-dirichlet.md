---
title: "Định lý Dirichlet"
source: content/T3-analytic-number-theory/05-primes-in-progressions/05-anpr-dirichlet.md
source_hash: "4be33cf1"
translator: agent
reviewed_by: ""
---

Ta cộng $\frac{\log p}{p}$ theo các số nguyên tố của hai lớp modulo 4. Theo định lý Mertens, tổng theo mọi số nguyên tố $p \le x$ là $\log x + O(1)$.

| $x$ | lớp 1, trừ $\frac12 \log x$ | lớp 3, trừ $\frac12 \log x$ |
| --- | --- | --- |
| $10^2$ | $-1.0138$ | $-0.5685$ |
| $10^3$ | $-1.0860$ | $-0.5589$ |
| $10^4$ | $-1.0991$ | $-0.5670$ |
| $10^5$ | $-1.1083$ | $-0.5669$ |
| $10^6$ | $-1.1120$ | $-0.5665$ |

Các cột đều bị chặn. Vậy mỗi lớp nhận một nửa của $\log x$, và trong @fig:anpr-mertens hai tổng nằm gần hai đường thẳng song song. Định lý nói rằng điều này đúng với mọi môđun.

::: figure fig:anpr-mertens {fig=t3-anpr-mertens width=0.85}
Tổng của $\frac{\log p}{p}$ theo các số nguyên tố $p \le x$ thuộc lớp 1 (nét liền) và thuộc lớp 3 (nét đứt) modulo 4, với trục $x$ theo thang lôgarit. Các đường chấm chấm có độ dốc $\frac12$ theo $\log x$.
:::

::: theorem thm:anpr-dirichlet (Định lý Dirichlet ở dạng định lượng)
Cho $q \ge 1$ và $\gcd(a, q) = 1$. Khi đó với $x \ge 2$
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac{\log p}{p} = \frac{\log x}{\varphi(q)} + O_q(1) . $$ {#eq:anpr-dirichlet}
Nói riêng, lớp $a$ modulo $q$ chứa vô hạn số nguyên tố.
:::

::: proof
*Bước 1: một tổng với $\chi$ và $\log$.* Xét $\chi \ne \chi_0$. Theo @prop:anch-l-basic, chuỗi $L(s, \chi)$ hội tụ với $\sigma > 0$, và theo @thm:ands-convergence ta có thể lấy đạo hàm từng số hạng. Vậy $\sum \frac{\chi(n) \log n}{n}$ hội tụ, và các tổng riêng của chuỗi này là $O_q(1)$.

*Bước 2: thừa số $L(1, \chi)$ xuất hiện.* Ta có $\log n = \sum_{d \mid n} \Lambda(d)$ (@ex:arf-mangoldt-inversion). Viết $n = dm$ và dùng $\chi(dm) = \chi(d) \chi(m)$:
$$ \sum_{n \le x} \frac{\chi(n) \log n}{n} = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} \sum_{m \le x/d} \frac{\chi(m)}{m} . $$
Theo @eq:anch-l-tail với $s = 1$, tổng bên trong là $L(1, \chi)$ với sai số không vượt quá $\frac{q d}{x}$. Tổng các sai số không vượt quá $\frac qx \sum_{d \le x} \Lambda(d) = \frac{q\, \psi(x)}{x} \le 4q$, theo @eq:anpt-psi-bound. Vậy
$$ L(1, \chi) \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} = O_q(1) . $$ {#eq:anpr-times-l}

*Bước 3: phép chia.* Theo @thm:anpr-nonvanishing, $L(1, \chi) \ne 0$. Đây là nơi duy nhất cần điều này. Ta chia, và với mỗi $\chi \ne \chi_0$
$$ \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} = O_q(1) . $$ {#eq:anpr-chi-lambda}

*Bước 4: đặc trưng chính.* Tổng của $\frac{\Lambda(n)}{n}$ theo mọi $n \le x$ là $\log x + O(1)$, theo định lý Mertens (@eq:ands-mertens-first). Các số $n$ với $\gcd(n, q) > 1$ và $\Lambda(n) \ne 0$ là các lũy thừa của những số nguyên tố $p \mid q$. Phần đóng góp của chúng không vượt quá $\sum_{p \mid q} \frac{\log p}{p - 1} = O_q(1)$. Vậy $\sum_{n \le x} \frac{\chi_0(n) \Lambda(n)}{n} = \log x + O_q(1)$.

*Bước 5: một lớp.* Hệ thức trực giao @eq:anch-class-sum cho
$$ \sum_{\substack{n \le x \\ n \equiv a \, (q)}} \frac{\Lambda(n)}{n} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_{n \le x} \frac{\chi(n) \Lambda(n)}{n} = \frac{\log x}{\varphi(q)} + O_q(1) . $$
Các lũy thừa $p^k$ với $k \ge 2$ đóng góp không quá $\sum_p \frac{\log p}{p(p - 1)}$, và đây là một hằng số hữu hạn. Bỏ chúng đi, ta được @eq:anpr-dirichlet. Vế phải không bị chặn, nên lớp này có vô hạn số nguyên tố.
:::

::: example ex:anpr-four (Chứng minh với q = 4 trong một trang)
Đặt $\chi = \chi_{-4}$. Vậy $\chi(n) = 1, -1$ với $n \equiv 1, 3 \pmod 4$ và $\chi(n) = 0$ với $n$ chẵn.

Chuỗi $\sum \frac{\chi(m)}{m} = 1 - \frac13 + \frac15 - \cdots$ đan dấu, và các số hạng giảm về giá trị tuyệt đối. Vậy tổng $L$ của nó ít nhất là $1 - \frac13 = \frac23$. Phần với $m > y$ có giá trị tuyệt đối không vượt quá giá trị tuyệt đối của số hạng đầu tiên bị bỏ đi, nên không vượt quá $\frac1y$.

Chuỗi $\sum \frac{\chi(n) \log n}{n} = -\frac{\log 3}{3} + \frac{\log 5}{5} - \cdots$ cũng đan dấu. Các số hạng của nó giảm về giá trị tuyệt đối, vì $\frac{\log t}{t}$ giảm với $t \ge e$. Vậy mọi tổng riêng nằm giữa $-\frac{\log 3}{3}$ và 0.

Viết $\log n = \sum_{d \mid n} \Lambda(d)$ và $T(x) = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d}$. Như trong Bước 2,
$$ -\frac{\log 3}{3} \le \sum_{n \le x} \frac{\chi(n) \log n}{n} = L \, T(x) + R , \qquad |R| \le \sum_{d \le x} \frac{\Lambda(d)}{d} \cdot \frac dx = \frac{\psi(x)}{x} \le 4 . $$
Vậy $|L\, T(x)| \le 4 + \frac{\log 3}{3} < 4.4$, và $|T(x)| \le \frac32 \cdot 4.4 = 6.6$ với mọi $x \ge 1$.

Gọi $U(x)$ là tổng của $\frac{\Lambda(n)}{n}$ theo các số lẻ $n \le x$. Tổng này là $\log x + O(1)$, vì các lũy thừa của 2 cho không quá $\log 2$. Các tổng trên các lớp 1 và 3 là $\frac12 (U(x) \pm T(x))$, nên cả hai là $\frac12 \log x + O(1)$. Các lũy thừa $p^k$ với $k \ge 2$ có tổng hữu hạn, nên cả hai lớp chứa vô hạn số nguyên tố.
:::

## Tổng của 1/p

::: corollary cor:anpr-mertens (Định lý Mertens thứ hai cho một lớp)
Cho $q \ge 1$ và $\gcd(a, q) = 1$. Tồn tại một hằng số thực $B(q, a)$ sao cho với $x \ge 2$
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac1p = \frac{\log\log x}{\varphi(q)} + B(q, a) + O_q\Big( \frac{1}{\log x} \Big) . $$ {#eq:anpr-mertens}
:::

::: proof
Gọi $S(t)$ là tổng trong @eq:anpr-dirichlet tới $t$, và viết $S(t) = \frac{\log t}{\varphi(q)} + \rho(t)$ với $\rho(t) = O_q(1)$ khi $t \ge 2$. Phép lấy tổng từng phần (@thm:ands-partial-summation) với hàm $\frac{1}{\log t}$ cho
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac1p = \frac{S(x)}{\log x} + \int_2^x \frac{S(t)}{t \log^2 t} \, dt = \frac{1}{\varphi(q)} + \frac{\rho(x)}{\log x} + \frac{\log\log x - \log\log 2}{\varphi(q)} + \int_2^x \frac{\rho(t)}{t \log^2 t} \, dt . $$
Tích phân cuối hội tụ khi $x \to \infty$, và phần từ $x$ trở đi là $O_q\big( \frac{1}{\log x} \big)$. Vậy @eq:anpr-mertens đúng với $B(q, a) = \frac{1 - \log\log 2}{\varphi(q)} + \int_2^\infty \frac{\rho(t)}{t \log^2 t}\, dt$.
:::

Với $q = 4$, các hằng số là $B(4, 1) = -0.286742\ldots$ và $B(4, 3) = 0.048239\ldots$ (@sec:anpr-computing). Tổng của mọi $B(q, a)$ là $B - \sum_{p \mid q} \frac1p$, với hằng số Mertens $B = 0.261497\ldots$

::: pitfall pit:anpr-rate
Hệ thức @eq:anpr-dirichlet không chứng tỏ rằng các lớp có tỉ lệ bằng nhau trong các số nguyên tố không vượt quá $x$. Các số nguyên tố giữa $\frac x{10}$ và $x$ chỉ thêm khoảng $\log 10$ vào tổng theo mọi lớp, nên một sai số $O_q(1)$ có thể che khuất chúng. Trong mục tiếp theo, chỉ xét điểm $s = 1$ là chưa đủ.
:::

::: check chk:anpr-dirichlet
1. Phần nào trong chứng minh của @thm:anpr-dirichlet không còn đúng nếu $L(1, \chi) = 0$ với một $\chi$? Những hệ thức nào vẫn đúng?
2. Từ @cor:anpr-mertens, suy ra rằng $\sum_{p \le x} \frac{\chi_{-4}(p)}{p}$ có giới hạn. Giới hạn đó là gì?
3. Vì sao điều kiện $\gcd(a, q) = 1$ là cần thiết trong @thm:anpr-dirichlet?
:::
