---
title: Lời giải
source: content/N1-calculus/03-completeness/solutions.md
source_hash: "df7e8b82"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpl-monotone
1. Có, dãy giảm ngặt từ $a_1 = \tfrac12$. Quy đồng mẫu số,
$$ a_n - a_{n+1} = \frac{n((n+1)^2 + 1) - (n+1)(n^2 + 1)}{(n^2 + 1)((n+1)^2 + 1)} = \frac{n^2 + n - 1}{(n^2 + 1)((n+1)^2 + 1)} > 0 . $$
2. $x_1 = 2$, $x_2 = \tfrac74 = 1.75$, $x_3 = \tfrac{97}{56} \approx 1.73214$. So sánh với $\sqrt{3} \approx 1.73205$.
3. Theo quy nạp, $a_n < 4$: nếu $a_n < 4$ thì $a_{n+1} < (4 + 4)/2 = 4$. Khi đó $a_{n+1} - a_n = (4 - a_n)/2 > 0$, nên dãy tăng. Dãy hội tụ theo @thm:monotone-convergence, và giới hạn thỏa $L = (L + 4)/2$, nên $L = 4$.
:::

::: answer chk:cpl-number-e
1. $e_2 = \tfrac94 = 2.25$, $e_3 = \tfrac{64}{27} \approx 2.370$, $f_3 = \tfrac{256}{81} \approx 3.160$, $f_2 = \tfrac{27}{8} = 3.375$.
2. $3/n < 10^{-4}$ khi $n > 30000$, nên $n = 30001$ là đủ.
3. Với $n = 1$, số hạng $f_{n-1} = f_0$ không xác định, vì nó chứa $1/0$; ngoài ra $n^2 - 1 = 0$.
:::

::: answer chk:cpl-subsequences
1. Có, với $n_k = 2k + 1$. Có, với $n_k = k^2$. Không, chỉ số 2 được dùng hai lần.
2. $a_{4k+1} = \sin(2k\pi + \pi/2) = 1$ và $a_{4k+3} = \sin(2k\pi + 3\pi/2) = -1$.
3. Với $1/n$, mọi số hạng đều là đỉnh, vì $1/m > 1/n$ khi $n > m$. Với $a_n = n$, không có số hạng nào là đỉnh.
:::

::: answer chk:cpl-cauchy
1. Có một $\varepsilon > 0$ sao cho với mọi $N$ đều có $m, n \ge N$ với $\lvert a_m - a_n \rvert \ge \varepsilon$.
2. $N = 100$. Với $m, n \ge 100$, cả $1/m$ và $1/n$ đều nằm trong $(0, \tfrac1{100}]$, nên chúng khác nhau ít hơn $\tfrac1{100}$.
3. $\lvert a_{n+1} - a_n \rvert = 1/3^n$, nên mệnh đề áp dụng được với $C = 1$ và $r = \tfrac13$. Nó cho $\lvert a_5 - L \rvert \le 3^{-5} / (1 - \tfrac13) = \tfrac{1}{162}$. Thật ra $L = -\tfrac14$ và $a_5 = -\tfrac{20}{81}$, nên sai số là $\tfrac{1}{324}$.
:::

::: answer chk:cpl-limsup
1. $\limsup a_n = 1$ và $\liminf a_n = -1$.
2. $\sup_n a_n = a_2 = \tfrac32$ và $\limsup a_n = 1$.
3. Không: theo điều kiện 1 của @prop:limsup-characterization, chỉ có hữu hạn số hạng lớn hơn $3.01$. Có, và bắt buộc phải như vậy: theo điều kiện 2, có vô số số hạng lớn hơn $2.99$.
:::

## Bài tập

::: solution exr:cpl-recursions
1. Các số hạng là $1, \tfrac73, \tfrac{25}{9}, \tfrac{79}{27}, \dots$. Nếu $a_n < 3$ thì $a_{n+1} < (3 + 6)/3 = 3$, nên $a_n < 3$ với mọi $n$. Khi đó $a_{n+1} - a_n = (6 - 2a_n)/3 > 0$. Giới hạn thỏa $L = (L + 6)/3$, nên $L = 3$.
2. Nếu $0 \le a_n < 3$ thì $0 < a_{n+1} < \sqrt{9} = 3$. Ngoài ra $a_{n+1}^2 - a_n^2 = 6 + a_n - a_n^2 = (3 - a_n)(2 + a_n) > 0$. Giới hạn thỏa $L^2 = 6 + L$ và $L \ge 0$, nên $L = 3$.
3. Nếu $0 < a_n \le \tfrac12$ thì $0 < a_{n+1} = a_n \cdot a_n \le \tfrac12 a_n < a_n$. Dãy giảm và bị chặn dưới bởi 0. Giới hạn thỏa $L = L^2$ và $L \le \tfrac12$, nên $L = 0$. Thật ra $a_n = 2^{-2^{n-1}}$.
:::

::: solution exr:cpl-divergence
1. $a_{2k} = 2k/(2k + 1) \to 1$ và $a_{2k+1} \to -1$.
2. $a_{3k} = \cos(2k\pi) = 1$ và $a_{3k+1} = \cos(2k\pi + 2\pi/3) = -\tfrac12$.
3. $a_{8k} = 1/(8k) \to 0$ và $a_{8k+2} = 1 + 1/(8k + 2) \to 1$.
4. Với $n$ lẻ, $\sin^2(n\pi/2) = 1$, nên $a_{2k+1} = 2k + 1$ không bị chặn. Một dãy hội tụ thì bị chặn (@prop:convergent-bounded).
:::

::: solution exr:cpl-limsup-compute
1. Các số hạng chẵn $2 - 1/n$ tăng dần về 2 và các số hạng lẻ $-(2 - 1/n)$ giảm dần về $-2$. Vậy $\sup_n a_n = \limsup a_n = 2$ và $\inf_n a_n = \liminf a_n = -2$, và cả 2 lẫn $-2$ đều không phải là số hạng.
2. Số mũ $n(n+1)/2$ lẻ với $n = 1, 2$ và chẵn với $n = 3, 4$, và quy luật này lặp lại với chu kỳ 4. Các số hạng là $-1, -1, 1, 1, -1, -1, \dots$. Vậy $\sup = \limsup = 1$ và $\inf = \liminf = -1$, và tất cả đều đạt được.
3. Các số hạng là $2, 3, 0, \tfrac54, \tfrac{12}{5}, 0, \tfrac87, \tfrac94, 0, \dots$. Cận trên đúng là $a_2 = 3$ và cận dưới đúng là 0, cả hai đều là số hạng. Các số hạng với $r_n = 2$ dần tới 2, và mọi số hạng đều không vượt quá $2(1 + 1/n)$, nên $\limsup a_n = 2$ theo @prop:limsup-characterization. Các số hạng với $r_n = 0$ bằng 0, nên $\liminf a_n = 0$.
:::

::: solution exr:cpl-cauchy-check
1. Là dãy Cauchy: với $m, n \ge N$, $\lvert a_m - a_n \rvert = \lvert 1/m - 1/n \rvert < 1/N$, và số này nhỏ hơn $\varepsilon$ khi $N > 1/\varepsilon$.
2. Không là dãy Cauchy: $\lvert a_{n+1} - a_n \rvert = 2$ với mọi $n$, nên với $\varepsilon = 1$ không có $N$ nào thỏa.
3. Là dãy Cauchy: $a_{n+1} - a_n = 1/(n+1)! \le 1/2^n$, vì $(n+1)! \ge 2^n$ theo quy nạp. Áp dụng @prop:cpl-geometric-steps với $C = 1$ và $r = \tfrac12$.
4. Không là dãy Cauchy: $a_{2n} - a_n$ là tổng của $n$ số hạng, mỗi số hạng ít nhất bằng $1/\sqrt{2n}$, nên nó ít nhất bằng $\sqrt{n/2} \ge 1/\sqrt{2}$. Vậy với $\varepsilon = \tfrac12$ không có $N$ nào thỏa.
:::

::: solution exr:cpl-e-variants
1. $(1 + 1/n)^{2n} = e_n^2 \to e^2$.
2. $(1 + 1/n)^{n+5} = e_n (1 + 1/n)^5 \to e \cdot 1 = e$.
3. Với $n \ge 2$, $(1 - 1/n)^n = \bigl( n/(n-1) \bigr)^{-n} = \bigl( 1 + 1/(n-1) \bigr)^{-n} = 1/f_{n-1} \to 1/e$.
4. Đặt $g_n = (1 + 1/(2n))^n$. Khi đó $g_n^2 = (1 + 1/(2n))^{2n} = e_{2n}$, một dãy con của $(e_n)$, nên $g_n^2 \to e$ theo @prop:cpl-subsequence-limit. Theo @exr:seq-root-limit, $g_n \to \sqrt{e}$.
:::

::: solution exr:cpl-e-bounds
1. $e > e_6 \approx 2.5216 > 2.5$; số hạng $e_5 \approx 2.4883$ thì chưa đủ. $e < f_5 = (6/5)^6 = 46656/15625 \approx 2.9860 < 3$; số hạng $f_4 \approx 3.0518$ thì chưa đủ.
2. $f_n - e_n = e_n / n < 3/n$, nên $n \ge 3000$ là đủ. Với khoảng cách chính xác $e_n / n$, số $n$ nhỏ nhất như vậy là 2718.
3. Cả hai dãy đều đơn điệu ngặt, nên $e_n < e_{n+1} \le e$ và $e \le f_{n+1} < f_n$. Vậy $e$ khác mọi $e_n$ và mọi $f_n$.
:::

::: solution exr:cpl-heron-compute
1. $3, \tfrac{19}{6}, \tfrac{721}{228}, \tfrac{1039681}{328776}$. Mỗi $p/q$ sau số đầu tiên thỏa $p^2 - 10 q^2 = 1$, nên các độ lệch là $-1$, $\tfrac1{36}$, $\tfrac1{51984}$ và $1/108093658176 \approx 9.3 \times 10^{-12}$.
2. $2, \tfrac94, \tfrac{161}{72}, \tfrac{51841}{23184}$, với $p^2 - 5q^2 = 1$ và các độ lệch $-1$, $\tfrac1{16}$, $\tfrac1{5184}$ và $1/537497856$.
3. $1, \tfrac{11}{2}, \tfrac{161}{44} \approx 3.659, \tfrac{45281}{14168} \approx 3.196$. Vì $x_1 = 1$ nằm dưới $\sqrt{10}$ rất xa, số $c/x_1 = 10$ nằm trên nó rất xa, và trung bình $5.5$ vượt quá đích. Sau ba bước, số hạng xuống dưới $3.2$, và từ đó trở đi mỗi bước bình phương sai số.
4. Với $n \ge 2$, $x_n \ge \sqrt{c}$, nên $2 x_n \ge 2 \sqrt{c}$ trong @eq:cpl-heron-error. Với $c = 10$: $x_3 - \sqrt{10} \approx 3.04 \times 10^{-6}$, nên $x_4 - \sqrt{10} \le (3.04 \times 10^{-6})^2 / 6.32 \approx 1.5 \times 10^{-12}$. Thật vậy, $x_4 = 3.16227766016984\dots$ và $\sqrt{10} = 3.16227766016838\dots$, nên $x_4$ có 11 chữ số thập phân đúng.
:::

::: solution exr:cpl-pell-recursion
1. $0, \tfrac12, \tfrac25, \tfrac5{12}, \tfrac{12}{29}, \tfrac{29}{70}$. Dãy không đơn điệu: các số hạng lên, xuống, lên, xuống.
2. Nếu $0 \le a_n \le \tfrac12$ thì $2 \le 2 + a_n \le \tfrac52$ và $\tfrac25 \le a_{n+1} \le \tfrac12$. Tiếp theo, $a_{n+1} - a_n = \dfrac{1}{2 + a_n} - \dfrac{1}{2 + a_{n-1}} = \dfrac{a_{n-1} - a_n}{(2 + a_n)(2 + a_{n-1})}$, và mẫu số ít nhất bằng 4.
3. Theo quy nạp, $\lvert a_{n+1} - a_n \rvert \le 4^{-(n-1)} \lvert a_2 - a_1 \rvert = 2 \cdot 4^{-n}$. Vậy @prop:cpl-geometric-steps áp dụng được với $C = 2$ và $r = \tfrac14$. Giới hạn $L \in [0, \tfrac12]$ thỏa $L(2 + L) = 1$, nên $L = \sqrt{2} - 1 \approx 0.41421$. So sánh với $\tfrac{29}{70} \approx 0.41429$.
:::

::: solution exr:cpl-nested-roots
Đặt $L = \tfrac12 (1 + \sqrt{1 + 4c})$, nghiệm dương của $L^2 = c + L$. Vì $L^2 > c$ nên $a_1 = \sqrt{c} < L$, và nếu $a_n < L$ thì $a_{n+1} = \sqrt{c + a_n} < \sqrt{c + L} = L$. Tiếp theo, $a_2 = \sqrt{c + \sqrt{c}} > a_1$, và nếu $a_n > a_{n-1}$ thì $a_{n+1} = \sqrt{c + a_n} > \sqrt{c + a_{n-1}} = a_n$. Vậy dãy tăng và bị chặn bởi $L$. Giới hạn $M$ của nó thỏa $M^2 = c + M$ và $M \ge \sqrt{c} > 0$, nên $M = L$. Với $c = 6$ giới hạn là 3, và với $c = 12$ giới hạn là 4.
:::

::: solution exr:cpl-subsequence-tests
1. Giả sử $(a_n)$ tăng và $a_{n_k} \to L$. Dãy con cũng tăng, nên $a_{n_k} \le L$ với mọi $k$. Với mỗi $n$ có một $k$ với $n_k \ge n$, và khi đó $a_n \le a_{n_k} \le L$. Vậy $(a_n)$ bị chặn trên và hội tụ theo @thm:monotone-convergence. Theo @prop:cpl-subsequence-limit, giới hạn của nó bằng giới hạn $L$ của dãy con.
2. Giả sử $a_n \not\to L$. Khi đó có một $\varepsilon > 0$ với $\lvert a_n - L \rvert \ge \varepsilon$ với vô số $n$. Các số hạng này lập thành một dãy con bị chặn, và theo @thm:bolzano-weierstrass dãy con đó có một dãy con hội tụ, với giới hạn $x$. Khi đó $\lvert x - L \rvert \ge \varepsilon$ theo @prop:limit-preserves-le. Đây là một dãy con hội tụ của $(a_n)$ có giới hạn khác $L$, mâu thuẫn.
3. Cho $a_n = n$ với $n$ lẻ và $a_n = 0$ với $n$ chẵn. Một dãy con hội tụ thì bị chặn, nên từ một $k$ nào đó trở đi nó chỉ dùng các chỉ số chẵn, và nó dần tới 0. Nhưng $(a_n)$ phân kỳ.
:::

::: solution exr:cpl-limsup-sum
1. Với mỗi $n$ và $k \ge n$, $a_k + b_k \le S_n(a) + S_n(b)$, trong đó $S_n$ là cận trên đúng của phần đuôi. Vậy $S_n(a + b) \le S_n(a) + S_n(b)$. Cho $n \to \infty$.
2. $a_n = (-1)^n$ và $b_n = -(-1)^n$. Khi đó $a_n + b_n = 0$, nên vế trái bằng 0 và vế phải bằng 2.
3. Giả sử $b_n \to b$, khi đó $\limsup b_n = b$ và $\limsup (-b_n) = -b$. Phần 1 cho $\limsup (a_n + b_n) \le \limsup a_n + b$. Áp dụng phần 1 cho $a_n = (a_n + b_n) + (-b_n)$, ta được $\limsup a_n \le \limsup (a_n + b_n) - b$.
4. $\inf \{ a_k : k \ge n \} = -\sup \{ -a_k : k \ge n \}$ với mỗi $n$. Cho $n \to \infty$.
:::

::: solution exr:cpl-subsequential-limits
1. $E = \{-1, 1\}$; $E = \{0\}$; $E = \{0, 1, 2\}$.
2. Theo @prop:cpl-limsup-subsequence, $\limsup a_n \in E$ và mọi $x \in E$ đều thỏa $x \le \limsup a_n$.
3. Chọn các chỉ số lần lượt từng bước. Vì $x_k \in E$ nên có một dãy con dần tới $x_k$, do đó $\lvert a_n - x_k \rvert < 1/k$ với vô số $n$. Gọi $n_k > n_{k-1}$ là một trong các chỉ số đó. Khi đó $\lvert a_{n_k} - x \rvert \le 1/k + \lvert x_k - x \rvert \to 0$, nên $x \in E$.
4. Liệt kê các phân số $j/q$ với $q = 1, 2, 3, \dots$ và $j = 0, 1, \dots, q$ theo thứ tự đó: $0, 1, 0, \tfrac12, 1, 0, \tfrac13, \tfrac23, 1, \dots$. Mỗi số hữu tỉ trong $[0, 1]$ xuất hiện vô số lần, nên nó thuộc $E$. Mỗi $x \in [0, 1]$ là giới hạn của các số hữu tỉ trong $[0, 1]$ (@thm:reals-rationals-dense), nên $x \in E$ theo phần 3. Mọi số hạng đều nằm trong $[0, 1]$, nên $E \subseteq [0, 1]$.
:::

::: solution exr:cpl-mct-implies-complete
Cho $A$ khác rỗng có một cận trên $b$, và chọn $a \in A$. Ta dựng các khoảng $[c_k, d_k]$ với $c_0 = a$ và $d_0 = b$, giữ hai tính chất: $d_k$ là một cận trên của $A$, và có một phần tử của $A$ lớn hơn hoặc bằng $c_k$. Gọi $m$ là trung điểm. Nếu $m$ là một cận trên, đặt $[c_{k+1}, d_{k+1}] = [c_k, m]$; nếu không, đặt nó bằng $[m, d_k]$. Cả hai tính chất lại được giữ, và $d_k - c_k = (b - a)/2^k$.

Dãy $(c_k)$ tăng và bị chặn trên bởi $b$, nên hội tụ về một số $s$. Dãy $(-d_k)$ tăng và bị chặn trên bởi $-a$, nên $(d_k)$ hội tụ về một số $t$. Theo tính chất Archimedes, $1/2^k \le 1/k \to 0$, nên $t - s = \lim (d_k - c_k) = 0$.

Bây giờ $s$ là một cận trên: mỗi $x \in A$ thỏa $x \le d_k$ với mọi $k$, nên $x \le t = s$. Và không có $u < s$ nào là cận trên: lấy $k$ với $c_k > u$; có một $x \in A$ với $x \ge c_k > u$. Vậy $s = \sup A$.
:::

::: hint exr:cpl-cauchy-implies-complete
Dựng $c_k$ và $d_k$ như trong lời giải của @exr:cpl-mct-implies-complete. Với $m > n$, cả $c_m$ và $c_n$ đều nằm trong $[c_n, d_n]$, nên $\lvert c_m - c_n \rvert \le (b - a)/2^n$. Theo tính chất Archimedes, $(c_k)$ là một dãy Cauchy, nên nó hội tụ về một số $s$. Khi đó $d_k = c_k + (b - a)/2^k \to s$, và đoạn cuối của lời giải đó chứng tỏ $s = \sup A$.
:::

::: solution exr:cpl-root-test-limsup
1. Nếu $q < 1$, chọn $r$ với $q < r < 1$. Điều kiện 1 của @prop:limsup-characterization với $\varepsilon = r - q$ cho $\sqrt[n]{a_n} < r$, tức là $a_n < r^n$, với $n \ge N$. Chuỗi hội tụ theo tiêu chuẩn so sánh với chuỗi hình học (@thm:comparison-test). Nếu $q > 1$, điều kiện 2 với $\varepsilon = q - 1$ cho $\sqrt[n]{a_n} > 1$, tức là $a_n > 1$, với vô số $n$. Khi đó $a_n \not\to 0$, và chuỗi phân kỳ theo @prop:ser-terms-to-zero.
2. Các căn bằng $\tfrac12$ với $n$ chẵn và $\tfrac13$ với $n$ lẻ, nên chúng không có giới hạn, và $q = \tfrac12 < 1$. Chuỗi hội tụ. Tiêu chuẩn tỉ số cũng không kết luận được: $a_{n+1}/a_n$ bằng $(2/3)^n / 3$ với $n$ chẵn và $(3/2)^n / 2$ với $n$ lẻ.
:::

::: hint exr:cpl-sin-n-dense
Bước dùng nguyên lý chuồng bồ câu cho các số nguyên $k < l$ với $\lvert (l - k) - 2\pi m \rvert < 2\pi / N$ với một số nguyên $m$ nào đó. Đặt $h = l - k$ và $\delta = h - 2\pi m$. Khi đó $\delta \ne 0$ vì $\pi$ là số vô tỉ, và $\sin(n + jh) = \sin(n + j\delta)$ với mọi $j$. Các điểm $j\delta$ với $j = 1, 2, 3, \dots$ đi qua một khoảng có độ dài $2\pi$ với các bước ngắn hơn $2\pi/N$. Vậy với mỗi $t$, có một $jh$ sao cho $\sin(jh)$ cách $\sin t$ không quá $2\pi/N$, vì $\lvert \sin x - \sin y \rvert \le \lvert x - y \rvert$. Cho $N$ tăng, và chọn các chỉ số tăng dần.
:::
