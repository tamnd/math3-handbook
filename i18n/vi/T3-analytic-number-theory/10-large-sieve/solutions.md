---
title: "Lời giải"
source: content/T3-analytic-number-theory/10-large-sieve/solutions.md
source_hash: "02a46514"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anls-opening
1. Lấy $M = 0$. Khi đó $S(0) = a_1 + a_2$ và $S(\frac12) = -a_1 + a_2$. Tổng các bình phương là $2|a_1|^2 + 2|a_2|^2$, nên $\Delta = 2$.
2. Hãy nhân ra. Tổng của $e(\frac{(n - m)r}N)$ trên $1 \le r \le N$ bằng $N$ khi $n = m$. Với $n \ne m$ ta có $0 < |n - m| < N$. Vậy đó là một tổng của cấp số nhân trên mọi căn bậc $N$ của đơn vị, hoặc trên một số căn trong đó có lặp lại, và nó bằng 0.
:::

::: answer chk:anls-points
1. Các khoảng cách là $0.25$, $0.45$ và $0.2$. Vậy $\delta = 0.2$ là tốt nhất.
2. Một khoảng $I_r$ có thể vượt ra ngoài $[0, 1]$. Nhờ chu kỳ, ta dời phần ở ngoài trở lại vào $[0, 1]$, và ở đó nó không chạm khoảng nào khác.
:::

::: answer chk:anls-sharp
1. Tổng này là $\frac{u_1 \overline{u_2} - u_2 \overline{u_1}}{\lambda_1 - \lambda_2}$, và giá trị tuyệt đối của nó là $\frac{2 |{\operatorname{Im} u_1 \overline{u_2}}|}{|\lambda_1 - \lambda_2|}$. Số này không vượt quá $\frac{2 |u_1 u_2|}\delta \le \frac1\delta (|u_1|^2 + |u_2|^2)$. Dấu bằng xảy ra khi $u_2 = \pm i u_1$ và $|\lambda_1 - \lambda_2| = \delta$. Vậy hằng số tốt nhất là $\frac1\delta$.
2. Hằng số là $200 + 400 = 600$.
:::

::: answer chk:anls-sieve
1. Ở đây $h(1) = h(2) = 1$, $h(3) = h(6) = \frac12$, $h(4) = 0$ và $h(5) = \frac14$, nên $L = \frac{13}4$. Cận là $\frac4{13}(N + 36)$. Thừa số $\frac4{13} = 0.308$ lớn hơn một chút so với mật độ thực sự $\frac12 \cdot \frac23 \cdot \frac45 = 0.267$.
2. Nếu $p \mid q$, thì $a + qm \equiv a \not\equiv 0 \pmod p$ với mọi $m$. Không có lớp nào của $m$ bị loại.
:::

::: answer chk:anls-characters
1. Vế trái là $\big| \sum a_n \big|^2 + \frac32 \big| \sum a_n \chi_3(n) \big|^2 + 2 \big| \sum a_n \chi_4(n) \big|^2$. Không có đặc trưng nguyên thủy nào modulo 2, và có một đặc trưng như vậy modulo 3 và một modulo 4.
2. Công thức đầu tiên không còn đúng. Với một đặc trưng chính modulo $q > 1$, vế phải của @eq:anch-chi-expansion phụ thuộc vào $\gcd(n, q)$ theo một cách khác. Tổng Gauss khi đó là $\mu(q)$ và không có độ lớn $\sqrt q$.
:::

::: answer chk:anls-dirichlet-polynomials
1. Số hạng chính là $TN$, và sai số là $O(N^2)$. Vậy công thức là tiệm cận nếu $\frac NT \to 0$.
2. Với $t$ bị chặn, số hạng $\frac{T^{1 - s}}{s - 1}$ có độ lớn cỡ $\sqrt T$. Tích phân của bình phương của nó trên $[0, T]$ có độ lớn cỡ $T$, nên ta chỉ có cận $O(T \sqrt{\log T})$ cho các số hạng hỗn hợp. Điều này đủ cho công thức tiệm cận, nhưng không đủ cho sai số $O(T)$.
:::

::: answer chk:anls-nonresidues
1. Ta có $n_7 = 3$, vì $2 \equiv 3^2$. Các thặng dư bậc hai modulo 23 là 1, 2, 3, 4, 6, 8, 9, 12, 13, 16 và 18, nên $n_{23} = 5$. Modulo 71, các số 2, 3 và 5 là thặng dư bậc hai, còn 7 là phi thặng dư. Vậy $n_{71} = 7$.
2. Ta cần $\big( \frac2p \big) = \big( \frac3p \big) = 1$, nên $p \equiv \pm1 \pmod 8$ và $p \equiv \pm1 \pmod{12}$. Điều này có nghĩa là $p \equiv \pm1 \pmod{24}$.
3. Ở bước $L \ge B$. Với $\nu(p) = 1$, mỗi số nguyên tố chỉ đóng góp $\frac1{p - 1}$ vào $L$, và tổng của các số này có thể nhỏ ngay cả khi có nhiều số nguyên tố.
:::

::: answer chk:anls-bilinear
1. Dạng trong định lý mạnh hơn. Tổng của các giá trị lớn nhất ít nhất bằng giá trị lớn nhất của tổng.
2. Với $b_1 = 1$, định lý nói về tổng theo $q$ và $\chi$ của $\frac q{\varphi(q)} \max_u \big| \sum_{m \le u} a_m \chi(m) \big|$. Tổng này không vượt quá $C \sqrt{M + Q^2} \sqrt{1 + Q^2} \, A \log 2M$. Vậy giá trị lớn nhất của các tổng riêng tính trung bình cũng chỉ tốn một lôgarit.
:::

::: answer chk:anls-computing
1. Ở đây $k_{12} = \frac{\sin(-2\pi)}{\sin(-\pi/2)} = 0$, nên $K$ bằng 4 lần ma trận đơn vị, và $\Delta = 4$.
2. Mỗi phần tử trong $R$ phần tử trên đường chéo là $N$. Với $j = 1$ ta được cận tầm thường $\Delta \le RN$.
:::

## Bài tập

::: solution exr:anls-fractions
Cho $\frac aq \ne \frac{a'}{q'}$ có khoảng cách này. Theo chứng minh của @cor:anls-farey, khoảng cách là một bội của $\frac1{qq'}$ nếu $q \ne q'$, và $qq' \le Q(Q - 1)$ với dấu bằng chỉ khi $\{q, q'\} = \{Q, Q - 1\}$. Với $q = q'$, khoảng cách ít nhất là $\frac1Q > \frac1{Q(Q - 1)}$, vì $Q \ge 3$. Vậy cho $q = Q$ và $q' = Q - 1$. Ta cần $a(Q - 1) - a'Q \equiv \pm1 \pmod{Q(Q - 1)}$. Modulo $Q$, điều này nói rằng $a \equiv \mp1$, và modulo $Q - 1$, nó nói rằng $a' \equiv \mp1$. Vậy các cặp là $\frac1Q, \frac1{Q - 1}$ và ảnh đối xứng gương $\frac{Q - 1}Q, \frac{Q - 2}{Q - 1}$.

Một phân số $\frac aq$ không phải số nguyên có khoảng cách tới 0 ít nhất là $\frac1q \ge \frac1Q$. Vậy các điểm kề của 0 là $\frac1Q$ và $\frac{Q - 1}Q$, ở khoảng cách $\frac1Q$. Số này bằng $Q - 1$ lần khoảng cách nhỏ nhất.
:::

::: solution exr:anls-lower
1. Lấy $a_n = e(-n\alpha_1)$. Khi đó $|S(\alpha_1)|^2 = N^2 = N \sum |a_n|^2$, và do đó $\Delta \ge N$. Bây giờ chỉ lấy một hệ số khác 0. Khi đó $|S(\alpha_r)|^2 = \sum |a_n|^2$ với mỗi $r$, và do đó $\Delta \ge R$.
2. Đặt $R = \lfloor \frac1\delta \rfloor \ge 2$ và $\alpha_r = \frac rR$. Các khoảng cách ít nhất là $\frac1R \ge \delta$. Theo phần 1, $\Delta \ge R > \frac1\delta - 1$.

Vậy một hằng số đúng cho mọi hệ điểm cách nhau ít nhất $\delta$ phải ít nhất bằng $\max(N, \frac1\delta - 1)$. Số này ít nhất bằng một nửa hằng số $N + \frac1\delta - 1$.
:::

::: solution exr:anls-two-rows
Ma trận có các hàng $(1, 1, 0)$ và $(0, 1, 1)$. Dạng đối ngẫu là
$$ |b_1|^2 + |b_1 + b_2|^2 + |b_2|^2 = 2|b_1|^2 + 2|b_2|^2 + 2 \operatorname{Re} b_1 \overline{b_2} \le 3 \big( |b_1|^2 + |b_2|^2 \big) , $$
vì $2 |b_1 b_2| \le |b_1|^2 + |b_2|^2$. Dấu bằng xảy ra khi và chỉ khi $b_1 = b_2$. Vậy $\Delta = 3$ là hằng số nhỏ nhất, trong cả hai dạng.

Trong dạng thứ nhất, hiệu của hai vế là một tổng các bình phương:
$$ 3 \sum_n |a_n|^2 - |a_1 + a_2|^2 - |a_2 + a_3|^2 = |a_1 - a_2 + a_3|^2 + |a_1 - a_3|^2 . $$
Vậy dấu bằng xảy ra khi và chỉ khi vectơ các hệ số là một bội của $(1, 2, 1)$. Chứng minh của tính đối ngẫu cho cùng vectơ này: với $b_1 = b_2 = 1$, các số $\sum_r c_{rn} b_r$ là $1, 2, 1$.
:::

::: solution exr:anls-hilbert-classical
Với một số nguyên $k \ne 0$, một lần tích phân từng phần cho $\int_0^1 (x - \frac12) e(kx) \, dx = \frac1{2\pi i k}$. Với $k = 0$, tích phân bằng 0. Ta nhân $|U|^2 = \sum_{r, s} u_r \overline{u_s} \, e((r - s)x)$ ra và được
$$ \int_0^1 \Big( x - \frac12 \Big) |U(x)|^2 \, dx = \frac1{2\pi i} \sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s} . $$
Trên $[0, 1]$ ta có $|x - \frac12| \le \frac12$, và $\int_0^1 |U|^2 = \sum |u_r|^2$ theo @eq:anls-parseval. Vậy tích phân có giá trị tuyệt đối không vượt quá $\frac12 \sum |u_r|^2$. Nhân với $2\pi$. Với $u \ne 0$, bất đẳng thức là ngặt, vì $|x - \frac12| < \frac12$ với $0 < x < 1$.
:::

::: solution exr:anls-gallagher-best
1. Giả sử $|f(u)| \le \frac A\delta \int_I |f| + B \int_I |f'|$ với mọi $f$. Với $f = 1$, điều này nói rằng $1 \le A$. Với $0 < \eta < \frac\delta2$, đặt $f(x) = \big( 1 - \frac{(x - u)^2}{\eta^2} \big)^2$ khi $|x - u| \le \eta$ và $f(x) = 0$ với các $x \in I$ khác. Hàm này có đạo hàm liên tục. Nó tăng từ 0 lên 1 rồi giảm về 0, nên $\int_I |f'| = 2$. Ngoài ra $\int_I |f| \le 2\eta$. Vậy $1 \le \frac{2A\eta}\delta + 2B$, và $\eta \to 0$ cho $B \ge \frac12$.
2. Cho $I = [u, u + \delta]$. Trong trung bình của $\int_x^u f'(t) \, dt$ trên $x \in I$, một điểm $t$ được tính với $x \in [t, u + \delta]$, là đoạn có độ dài không vượt quá $\delta$. Vậy các hằng số là $\frac1\delta$ và 1. Hằng số thứ hai cũng là tốt nhất: hãy lấy nửa bên phải của cái bướu ở trên.
:::

::: solution exr:anls-minus-one
Lấy $0 < \delta \le 1$. Đặt $T(\beta) = \sum_n a_n e(Kn\beta)$. Các tần số $Kn$ với $M < n \le M + N$ nằm trong một khoảng có $K(N - 1) + 1$ số nguyên, và các hệ số khác trong khoảng này bằng 0. Ta có $T(\frac{\alpha_r + k}K) = S(\alpha_r)$, vì $e(nk) = 1$.

Các điểm có khoảng cách $\frac\delta K$. Thật vậy, hiệu của hai điểm trong số đó, trừ đi một số nguyên, là $\frac1K (\alpha_r - \alpha_s + m)$ với một số nguyên $m$. Với $r \ne s$, giá trị tuyệt đối của nó ít nhất là $\frac\delta K$. Với $r = s$ và các $k$ khác nhau, ta có $m \ne 0$, và giá trị đó ít nhất là $\frac1K \ge \frac\delta K$. Vậy @thm:anls-additive cho
$$ K \sum_r |S(\alpha_r)|^2 \le \Big( K(N - 1) + 1 + \frac K\delta \Big) \sum_n |a_n|^2 . $$
Chia cho $K$ và cho $K \to \infty$. Các điểm đã cho và các hệ số không phụ thuộc vào $K$, nên bất đẳng thức vẫn đúng ở giới hạn, với hằng số $N - 1 + \frac1\delta$.
:::

::: solution exr:anls-square-plus-one
Ta có thể lấy $N \ge 4$. Đặt $Q = \lfloor \sqrt N \rfloor$. Nếu $n^2 + 1$ là một số nguyên tố lớn hơn $Q$, thì $n^2 \not\equiv -1 \pmod p$ với mỗi số nguyên tố $p \le Q$. Vậy $\nu(2) = 1$, $\nu(p) = 2$ với $p \equiv 1 \pmod 4$ và $\nu(p) = 0$ với $p \equiv 3 \pmod 4$. Các thừa số trong $L$ là $h(2) = 1$ và $h(p) = \frac2{p - 2}$ với $p \equiv 1$.

Đặt $r(n) = \frac14 r_2(n)$. Theo @ex:ands-two-squares, $r = 1 * \chi_4$. Vậy $r$ là hàm nhân tính với $r(2^k) = 1$, và $r(p^k) = k + 1$ với $p \equiv 1$. Với $p \equiv 3$, nó bằng 1 khi $k$ chẵn và bằng 0 khi $k$ lẻ. Như trong chứng minh của @cor:anls-twin, $h(p) \ge \sum_{k \ge 1} \frac{k + 1}{p^k}$ với $p \equiv 1$, và $h(2) = \sum_{k \ge 1} 2^{-k}$. Vậy $L \ge \sum \frac{r(m)}m$ trên mọi $m \le Q$ không có thừa số nguyên tố $p \equiv 3$ nào. Nếu $r(n) \ne 0$, thì $n = m\ell^2$ với một $m$ như vậy, trong đó $\ell$ chỉ có các thừa số nguyên tố $p \equiv 3$, và $r(n) = r(m)$. Do đó
$$ \sum_{n \le Q} \frac{r(n)}n \le \sum_\ell \frac1{\ell^2} \sum_m \frac{r(m)}m \le \frac{\pi^2}6 L . $$
Theo @prop:ands-circle và phép lấy tổng từng phần, vế trái là $\frac\pi4 \log Q + O(1)$. Nó ít nhất bằng $r(1) = 1$. Vậy $L \ge c \log Q$ với một hằng số tuyệt đối $c > 0$.

Có ít hơn $\sqrt Q$ số $n$ với $n^2 + 1 \le Q$. Theo @thm:anls-sieve, tổng cộng có nhiều nhất $\sqrt Q + \frac{2N}{c \log Q} = O\big( \frac N{\log N} \big)$ số.
:::

::: solution exr:anls-two-p-plus-one
Đặt $Q = \lfloor \sqrt x \rfloor$ với $x \ge 16$, và cho $n > Q$ và $2n + 1$ là các số nguyên tố. Modulo mỗi số nguyên tố lẻ $p \le Q$, số $n$ tránh lớp 0 và lớp $b$ với $2b \equiv -1$. Hai lớp này khác nhau. Modulo 2, nó tránh lớp 0. Vậy $\nu(p)$ giống như với các số nguyên tố sinh đôi, và $L$ cũng vậy. Chứng minh của @cor:anls-twin cho điều phải chứng minh.

Với $n + 6$, hai lớp là 0 và $-6$. Chúng bằng nhau với $p = 2$ và $p = 3$. Vậy $\nu(3) = 1$, và thừa số ứng với 3 là $\frac12$ chứ không phải 2. Gọi $L_0$ là tổng trên các $q \le Q$ không chia hết cho 3. Tổng cho các số nguyên tố sinh đôi không vượt quá $3L_0$, và tổng mới ít nhất là $L_0$. Vậy cỡ vẫn như cũ.
:::

::: solution exr:anls-k-classes
Ta có thể lấy $N \ge 4$. Đặt $Q = \lfloor \sqrt N \rfloor$, và đặt $\nu(p) = k$ với các số nguyên tố $p > k$ và $\nu(p) = 0$ với $p \le k$. Bất đẳng thức Bernoulli cho $(1 - \frac1p)^k \ge 1 - \frac kp$. Vậy với $p > k$
$$ \frac k{p - k} = \Big( 1 - \frac kp \Big)^{-1} - 1 \ge \Big( 1 - \frac1p \Big)^{-k} - 1 = \sum_{j \ge 1} \frac{d_k(p^j)}{p^j} , $$
trong đó $d_k(n)$ là số cách viết $n$ thành tích của $k$ số nguyên dương. Như trước, $L \ge \sum \frac{d_k(n)}n$ trên mọi $n \le Q$ không có thừa số nguyên tố $p \le k$ nào. Nếu ta cho phép cả các số nguyên tố $p \le k$, thì tổng tăng nhiều nhất theo thừa số $C_k = \prod_{p \le k} (1 - \frac1p)^{-k}$. Vậy
$$ C_k L \ge \sum_{n \le Q} \frac{d_k(n)}n \ge \Big( \sum_{a \le Q^{1/k}} \frac1a \Big)^k \ge \Big( \frac{\log Q}k \Big)^k . $$
Ở bước thứ hai, một tích của $k$ số không vượt quá $Q^{1/k}$ thì không vượt quá $Q$. Vì $Q \ge N^{1/4}$, ta được $L \ge c_k \log^k N$, và tập này có nhiều nhất $\frac{2N}L$ phần tử.
:::

::: solution exr:anls-zeta-derivative
Cho $T$ lớn, $x = 2T$ và $r = \frac1{\log x}$. Với $s$ gần đường tới hạn, đặt $D(s) = \sum_{n \le x} n^{-s}$ và $E(s) = \zeta(s) - D(s)$. Hàm $E$ chỉnh hình với $s \ne 1$, vì $x$ cố định.

*Sai số.* Cho $s_0 = \frac12 + it$ với $T \le t \le 2T$, và $|s - s_0| \le r$. Khi đó $|x^{1/2 - s}| \le x^r = e$. Theo @lem:anzf-approximation, ta có
$$ |E(s)| \le \frac{e \sqrt x}{|s - 1|} + O(e \, x^{-1/2}) = O(T^{-1/2}) . $$
Theo @thm:cif-estimates, $E'(s_0) = O(T^{-1/2} \log T)$. Vậy $\int_T^{2T} |E'(\frac12 + it)|^2 \, dt = O(\log^2 T)$.

*Phần chính.* Ta có $D'(\frac12 + it) = -\sum_{n \le x} \frac{\log n}{\sqrt n} n^{-it}$. Theo @thm:anls-mean-value và phép lấy tổng từng phần, ta có
$$ \int_T^{2T} |D'(\tfrac12 + it)|^2 \, dt = \sum_{n \le 2T} \frac{\log^2 n}n (T + O(n)) = \frac T3 \log^3 T + O(T \log^2 T) . $$
Theo bất đẳng thức Cauchy-Schwarz, các số hạng hỗn hợp là $O((T \log^3 T \cdot \log^2 T)^{1/2}) = O(T)$. Vậy tích phân của $|\zeta'|^2$ trên $[T, 2T]$ là $\frac T3 \log^3 T + O(T \log^2 T)$ với mọi $T$ lớn hơn một hằng số tuyệt đối $T_1$.

*Cả đoạn $[0, T]$.* Dùng điều này cho $2^{-j}T$ chừng nào $2^{-j}T \ge T_1$. Phần còn lại của khoảng cho $O(1)$. Vì $(\log T - j \log 2)^3 = \log^3 T + O(j^3 \log^2 T)$ với $1 \le j = O(\log T)$ và $\sum j^3 2^{-j}$ hội tụ, tổng là $\frac T3 \log^3 T + O(T \log^2 T)$.
:::

::: solution exr:anls-l-half
*Một tổng hữu hạn.* Cho $\chi \ne \chi_0$. Chuỗi cho $L(\frac12, \chi)$ hội tụ, nên ta có thể cộng nó theo từng khối có độ dài $p$. Với $1 \le a < p$, đặt
$$ w_a = \lim_{K \to \infty} \Big( \sum_{k = 0}^K \frac1{\sqrt{a + kp}} - 2 \sqrt{\frac Kp} \Big) = \frac1{\sqrt a} + c_a . $$
Các số hạng với $k \ge 1$ là $\frac1{\sqrt p} (k + \frac ap)^{-1/2}$. Tổng của chúng tới $K$ nằm giữa các tổng của $\frac1{\sqrt p} (k + 1)^{-1/2}$ và của $\frac1{\sqrt p} k^{-1/2}$, và cả hai tổng này khác $2 \sqrt{K/p}$ một lượng $O(p^{-1/2})$. Vậy $c_a = O(p^{-1/2})$ với một hằng số tuyệt đối. Giới hạn tồn tại, vì hiệu giữa các số hạng và $\frac2{\sqrt p} (\sqrt k - \sqrt{k - 1})$ là $O(p^{-1/2} k^{-3/2})$. Vì $\sum_a \chi(a) = 0$, số hạng bị trừ đi không làm thay đổi gì, và $L(\frac12, \chi) = \sum_{a = 1}^{p - 1} \chi(a) w_a$.

*Tính trực giao.* Theo @thm:anch-orthogonality, ta có
$$ \sum_{\chi \bmod p} \Big| \sum_a \chi(a) w_a \Big|^2 = (p - 1) \sum_{a = 1}^{p - 1} w_a^2 . $$
Ở đây $\sum_a w_a^2 = \sum_a \frac1a + O\big( p^{-1/2} \sum_a a^{-1/2} \big) + O(1) = \log p + O(1)$. Đặc trưng chính cho $\big( \sum_a w_a \big)^2 = O(\sqrt p)^2 = O(p)$. Ta trừ nó đi và được $p \log p + O(p)$.

Vậy căn bậc hai của trung bình bình phương của $|L(\frac12, \chi)|$ trên các đặc trưng vào khoảng $\sqrt{\log p}$, cũng như với $\zeta$ trên đường thẳng.
:::

::: solution exr:anls-one-modulus
Hãy nhân ra và dùng @thm:anch-orthogonality. Vế trái là
$$ \varphi(q) {\sum_{b \bmod q}}^{\!\!*} \, \Big| \sum_{n \equiv b} a_n \Big|^2 , $$
trong đó $n$ chạy trên $(M, M + N]$. Một lớp có nhiều nhất $\frac Nq + 1$ phần tử trong khoảng này. Theo bất đẳng thức Cauchy-Schwarz, bình phương không vượt quá $(\frac Nq + 1) \sum_{n \equiv b} |a_n|^2$. Lấy tổng theo $b$.

Cho $q \mid N$ và $a_n = 1$ khi $\gcd(n, q) = 1$, và $a_n = 0$ với các $n$ khác. Khi đó vế trái là $\varphi(q)^2 \frac{N^2}{q^2}$, và $\sum |a_n|^2 = \varphi(q) \frac Nq$. Vậy vế trái là $\varphi(q) \frac Nq \sum |a_n|^2$.
:::

::: solution exr:anls-mean-nonresidue
Cho $p_1 = 2 < p_2 < \cdots$ là các số nguyên tố, và gọi $\Pi$ là số các số nguyên tố lẻ $p \le x$. Các hằng số trong $O$ là tuyệt đối.

*Một giá trị.* Cho $k \ge 1$ và $q_k = 8p_2 \cdots p_k$. Lớp của $p > p_k$ modulo 8 xác định $\big( \frac2p \big)$, và cùng với nó, lớp modulo $p_j$ xác định $\big( \frac{p_j}p \big)$ theo @thm:rcp-reciprocity. Với một lớp modulo 8 cho trước, một nửa số lớp modulo $p_j$ cho $+1$ và một nửa cho $-1$ (@prop:qres-half). Vậy theo định lý phần dư Trung Hoa, mỗi cách chọn $k$ dấu ứng với $2^{-k} \varphi(q_k)$ lớp modulo $q_k$. Theo định lý của Chương 5, tỉ lệ các số nguyên tố với $n_p = p_k$ tiến tới $2^{-k}$.

*Các giá trị tới $c \log x$.* Nếu $k \ge 2$, $n_p \ge p_k$ và $p > p_k$, thì $k - 1$ dấu đầu tiên là $+1$. Vậy $p$ ở trong một trong $2^{1 - k} \varphi(q_{k - 1})$ lớp modulo $q_{k - 1}$. Từ $4^m \ge \prod_{p \le m} p$ ta được $q_{k - 1} \le 4 \cdot 4^{p_k}$. Cho $p_k \le \frac14 \log x$. Khi đó $q_{k - 1} \le 4x^{0.35} \le \sqrt x$ với $x$ lớn. Theo @thm:anls-brun-titchmarsh, số các số $p \le x$ này không vượt quá
$$ 2^{1 - k} \varphi(q_{k - 1}) \cdot O\Big( \frac x{\varphi(q_{k - 1}) \log x} \Big) + k = O(2^{-k} \Pi) . $$
Ta đã dùng @thm:cheb-bounds. Số hạng $k$ đếm các số nguyên tố không vượt quá $p_k$, và nó nhỏ hơn $2^{-k} \Pi$ với $x$ lớn. Vậy các số nguyên tố với $p_k = n_p > y$ và $p_k \le \frac14 \log x$ đóng góp vào trung bình nhiều nhất $O\big( \sum_{p_k > y} p_k 2^{-k} \big)$. Số này nhỏ khi $y$ lớn, đều theo $x$, vì $p_k = O(k^2)$.

*Các giá trị tới $\log^8 x$.* Gọi $K$ là chỉ số lớn nhất với $p_K \le \frac14 \log x$. Theo @thm:cheb-bounds, $K$ ít nhất bằng một hằng số nhân với $\frac{\log x}{\log\log x}$. Theo cận vừa rồi, có nhiều nhất $O(2^{-K} \Pi)$ số nguyên tố với $n_p > \frac14 \log x$. Những số với $n_p \le \log^8 x$ đóng góp vào trung bình nhiều nhất $O(2^{-K} \log^8 x)$, và số này tiến tới 0.

*Các số còn lại.* Dùng @lem:anls-exceptions với $N = x$ và $y = \log^8 x$. Đặt $m = \lfloor \frac{2 \log x}{\log y} \rfloor$. Mỗi tích của $m$ số nguyên tố không vượt quá $y$ thì không vượt quá $x^2$, và một số đến từ nhiều nhất $m! \le m^m$ tích có thứ tự. Vậy $\Psi \ge \big( \frac{\pi(y)}m \big)^m$. Với $x$ lớn ta có $\pi(y) \ge \frac y{4 \log y}$ và $m \le \frac{2 \log x}{\log y}$, nên
$$ \frac{\pi(y)}m \ge \frac y{8 \log x} = \frac{\log^7 x}8 , \qquad m \ge \frac{\log x}{4 \log\log x} - 1 . $$
Do đó $\Psi \ge x^{7/4 - \varepsilon}$ với mỗi $\varepsilon > 0$ và $x$ lớn. Vậy có nhiều nhất $2x^{1/4 + \varepsilon}$ số nguyên tố $p \le x$ với $n_p > \log^8 x$. Với chúng, $n_p < \sqrt p + 1 \le 2\sqrt x$ (@prop:qres-least-nonresidue). Chúng đóng góp nhiều nhất $4x^{3/4 + \varepsilon}$ vào tổng của mọi $n_p$, và số này chia cho $\Pi$ tiến tới 0.

*Giới hạn.* Với $y$ cố định, các số nguyên tố với $n_p \le y$ đóng góp $\sum_{p_k \le y} p_k 2^{-k} + o(1)$ vào trung bình. Phần còn lại không vượt quá một số tiến tới 0 khi $y \to \infty$, cộng với $o(1)$. Vậy trung bình tiến tới $\sum_k p_k 2^{-k}$. Các số hạng đầu tiên là $1 + 0.75 + 0.625 + 0.4375 + 0.34375 + \cdots$, và 40 số hạng cho 3.6746. Trong bảng của Mục 10.7, trung bình tới $10^5$ là 3.6004.
:::

::: solution exr:anls-large-values
1. Gọi $b_n$ là tổng của $a_{n_1} \cdots a_{n_k}$ trên mọi $n_1 \cdots n_k = n$ với $n_i \le N$. Khi đó lũy thừa bậc $k$ của $\sum a_n \chi(n)$ là $\sum_{n \le N^k} b_n \chi(n)$. Ta có $|b_n| \le d_k(n)$, số cách viết $n$ thành tích của $k$ số nguyên dương. Mỗi cặp trong $\mathcal R$ cặp cho ít nhất $V^{2k}$ ở vế trái của @eq:anls-multiplicative. Vậy
$$ \mathcal R \, V^{2k} \le (N^k + Q^2) \sum_{n \le N^k} d_k(n)^2 . $$
Thứ nhất, $d_k(n)^2 \le d_{k^2}(n)$. Cho $n = x_1 \cdots x_k = y_1 \cdots y_k$. Có một ma trận các số nguyên dương $z_{ij}$ với các tích theo hàng là $x_i$ và các tích theo cột là $y_j$. Để tìm nó, hãy xét từng số nguyên tố một. Khi đó ta phải điền một ma trận các số nguyên $\ge 0$ với các tổng cho trước. Ta điền từng phần tử một, và mỗi lần lấy số lớn nhất mà phần còn lại của hàng và của cột cho phép. Ma trận xác định các $x_i$ và các $y_j$, và $k^2$ phần tử của nó có tích là $n$.

Thứ hai, $\sum_{n \le x} d_j(n) \le x(1 + \log x)^{j - 1}$ với $x \ge 1$. Điều này đúng với $j = 1$. Bước từ $j - 1$ sang $j$ là
$$ \sum_{n \le x} d_j(n) = \sum_{a \le x} \sum_{b \le x/a} d_{j - 1}(b) \le \sum_{a \le x} \frac xa (1 + \log x)^{j - 2} \le x (1 + \log x)^{j - 1} . $$
Lấy $j = k^2$ và $x = N^k$.

2. Cận là $2Q^4 Q^{-4\sigma} (1 + 2 \log Q)^{k^2 - 1}$, nên $\mathcal R = O_{k, \varepsilon}(Q^{4(1 - \sigma) + \varepsilon})$. Với $\sigma$ gần 1, hầu như không có đặc trưng nào có tổng lớn cỡ này. Các cận loại này dẫn tới các định lý về mật độ của các không điểm của các hàm L.
:::

::: solution exr:anls-twin-constant
1. Ở đây $h(2) = 1$ và $h(p) = \frac2{p - 2}$ với $p > 2$. Đặt $f(n) = n h(n)$ với $n$ không có ước chính phương và $f(n) = 0$ trong trường hợp còn lại. Khi đó $f(2) = 2$ và $f(p) = 2 + \frac4{p - 2}$. Viết $f = \tau * g$. Chuỗi lũy thừa của $\tau$ tại $p$ là $(1 - z)^{-2}$, nên $\sum_k g(p^k) z^k = (1 + f(p) z)(1 - z)^2$, và
$$ g(p) = f(p) - 2 , \quad g(p^2) = 1 - 2f(p) , \quad g(p^3) = f(p) , \quad g(p^k) = 0 \text{ với } k \ge 4 . $$
Vậy $g(2) = 0$, $g(p) = O(\frac1p)$, còn $g(p^2)$ và $g(p^3)$ bị chặn. Do đó $\sum_d |g(d)| d^{-3/4}$ hội tụ.

Theo @thm:ands-divisor và phép lấy tổng từng phần, $\sum_{m \le y} \frac{\tau(m)}m = \frac12 \log^2 y + O(1 + \log y)$ với $y \ge 1$. Vậy
$$ L = \sum_{n \le Q} \frac{f(n)}n = \sum_{d \le Q} \frac{g(d)}d \Big( \frac12 \log^2 \frac Qd + O(1 + \log Q) \Big) = \frac G2 \log^2 Q + O(1 + \log Q) , \quad G = \sum_{d \ge 1} \frac{g(d)}d . $$
Bước cuối dùng ba điều. Ta có $\log^2 \frac Qd = \log^2 Q + O(\log Q \cdot \log d)$ với $d \le Q$, chuỗi $\sum \frac{|g(d)| \log d}d$ hội tụ, và các số hạng $d > Q$ của $G$ cộng lại là $O(Q^{-1/4})$.

Thừa số của $G$ tại 2 là $\frac14 (1 + 1) = \frac12$. Với $p > 2$, thừa số đó là
$$ \Big( 1 - \frac1p \Big)^2 \Big( 1 + \frac2{p - 2} \Big) = \frac{(p - 1)^2}{p(p - 2)} = \Big( 1 - \frac1{(p - 1)^2} \Big)^{-1} . $$
Vậy $G = \frac1{2C_2}$ và $L \sim \frac{\log^2 Q}{4C_2}$.

2. Đặt $Q = \lfloor \frac{\sqrt x}{\log x} \rfloor$. Khi đó $Q^2 = o(x)$ và $\log Q \sim \frac12 \log x$, nên $L \sim \frac{\log^2 x}{16 C_2}$. Số các số nguyên tố sinh đôi không vượt quá
$$ Q + \frac{x + Q^2}L = (1 + o(1)) \frac{16 C_2 x}{\log^2 x} = (8 + o(1)) \, \frac{2C_2 x}{\log^2 x} . $$
Số hạng đầu đếm các số nguyên tố không vượt quá $Q$, nên có thể thay $Q$ bằng $\pi(Q)$. Khi đó, với $x = 10^6$, giá trị $Q$ tốt nhất cho cận 41868.0, và con số được phỏng đoán là 6917.5. Thương là 6.1. Giới hạn 8 vẫn còn xa, vì $L$ có một số hạng thứ hai cỡ $\log Q$.
:::

::: solution exr:anls-linnik-note
1. Dùng @thm:anls-sieve với $N = X$ và $Q = \lfloor \sqrt X \rfloor$, và với $\nu(p) = f(p)$ cho $Y$ số nguyên tố đó và $\nu(p) = 0$ cho các số nguyên tố khác. Với $Y$ số nguyên tố đó, $\frac{f(p)}{p - f(p)} \ge \frac{f(p)}p \ge \tau$. Vậy $L \ge Y\tau$, và $Z \le \frac{2X}{Y\tau}$.
2. Phần này là một bài đọc. Hằng số $20\pi$ và số mũ của $\tau$ trong bài ngắn đó chưa phải là tốt nhất. Nhưng ý tưởng đã có ở đó: nhiều tổng tại các điểm hữu tỉ không thể cùng lớn tất cả. Với $\tau = \frac12$, cả hai cận có cùng cỡ. Đây là trường hợp mà Linnik cần cho phi thặng dư nhỏ nhất.
:::

::: solution exr:anls-random-points
1. Cho $\alpha_r = \frac rR$. Theo tính trực giao của các số $e(\frac{br}R)$ ta có $\sum_r |S(\frac rR)|^2 = R \sum_{b \bmod R} \big| \sum_{n \equiv b} a_n \big|^2$. Một lớp modulo $R$ có nhiều nhất $\lceil \frac NR \rceil$ phần tử trong khoảng, và có một lớp đạt đúng số này. Vậy bất đẳng thức Cauchy-Schwarz cho hằng số $R \lceil \frac NR \rceil$. Dấu bằng xảy ra nếu $a_n = 1$ trên lớp này và bằng 0 ở các lớp khác.
2. Chương trình lấy 50 tập điểm ngẫu nhiên cho mỗi $R$, với hạt giống 7, và lấy trung bình các kết quả của @alg:anls-best-constant.

| $R$ | Điểm ngẫu nhiên, trung bình của $\Delta$ | Điểm cách đều nhau |
| --- | --- | --- |
| 10 | 46.25 | 20 |
| 20 | 67.29 | 20 |
| 40 | 102.51 | 40 |

Hai điểm ngẫu nhiên thường gần nhau hơn $\frac1N$ nhiều, và khi đó các tổng của chúng gần như là cùng một số. Vậy hằng số cho các điểm ngẫu nhiên lớn gấp 2 đến 4 lần. Khoảng cách nhỏ nhất là quan trọng, như trong @thm:anls-additive. Chương trình nằm trong `examples/T3/largesieve/constant.go`.
:::

::: solution exr:anls-lean
Ta lấy $a_n = \overline{\sum_r c_{rn} b_r}$ và đi theo chứng minh của @lem:anls-duality. Các bước `h1`, `h2` và `h3` là phép đổi chỗ hai tổng, bất đẳng thức tam giác và bất đẳng thức Cauchy-Schwarz. Giả thiết $0 \le \Delta$ cần cho trường hợp $E = 0$. Chiều kia là cùng một định lý cho ma trận chuyển vị `fun n r => c r n`.

```lean
import Mathlib

open Finset ComplexConjugate

/-- One direction of the duality principle. -/
theorem duality {ι κ : Type*} [Fintype ι] [Fintype κ] (c : ι → κ → ℂ) (Δ : ℝ) (hΔ : 0 ≤ Δ)
    (h : ∀ a : κ → ℂ, ∑ r, ‖∑ n, c r n * a n‖ ^ 2 ≤ Δ * ∑ n, ‖a n‖ ^ 2) (b : ι → ℂ) :
    ∑ n, ‖∑ r, c r n * b r‖ ^ 2 ≤ Δ * ∑ r, ‖b r‖ ^ 2 := by
  set a : κ → ℂ := fun n => conj (∑ r, c r n * b r) with ha
  set E : ℝ := ∑ n, ‖∑ r, c r n * b r‖ ^ 2 with hE
  have hE0 : 0 ≤ E := sum_nonneg fun _ _ => sq_nonneg _
  have haE : ∑ n, ‖a n‖ ^ 2 = E :=
    sum_congr rfl fun n _ => by rw [show ‖a n‖ = ‖∑ r, c r n * b r‖ from RCLike.norm_conj _]
  -- exchange the two sums
  have h1 : (E : ℂ) = ∑ r, b r * ∑ n, c r n * a n := by
    have : (E : ℂ) = ∑ n, a n * ∑ r, c r n * b r := by
      rw [hE]
      push_cast
      exact sum_congr rfl fun n _ => (Complex.conj_mul' _).symm
    rw [this]
    simp_rw [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun r _ => sum_congr rfl fun n _ => by ring
  -- the triangle inequality, then Cauchy and Schwarz
  have h2 : E ≤ ∑ r, ‖b r‖ * ‖∑ n, c r n * a n‖ := by
    calc E = ‖(E : ℂ)‖ := by rw [Complex.norm_real, Real.norm_of_nonneg hE0]
      _ ≤ ∑ r, ‖b r * ∑ n, c r n * a n‖ := by rw [h1]; exact norm_sum_le _ _
      _ = _ := by simp only [norm_mul]
  have h3 : E ^ 2 ≤ (∑ r, ‖b r‖ ^ 2) * (Δ * E) := by
    calc E ^ 2 ≤ (∑ r, ‖b r‖ * ‖∑ n, c r n * a n‖) ^ 2 := by gcongr
      _ ≤ (∑ r, ‖b r‖ ^ 2) * ∑ r, ‖∑ n, c r n * a n‖ ^ 2 := sum_mul_sq_le_sq_mul_sq _ _ _
      _ ≤ _ := by
        have := h a
        rw [haE] at this
        gcongr
  rcases hE0.eq_or_lt with h0 | h0
  · rw [← h0]
    exact mul_nonneg hΔ (sum_nonneg fun _ _ => sq_nonneg _)
  · nlinarith
```
:::
