---
title: "Bài tập"
source: content/T3-analytic-number-theory/10-large-sieve/exercises.md
source_hash: "3bd36795"
translator: agent
reviewed_by: ""
---

::: exercise exr:anls-fractions {level=1}
Cho $Q \ge 3$. Hãy tìm mọi cặp phân số có mẫu số không vượt quá $Q$ và có khoảng cách nhỏ nhất $\frac1{Q(Q - 1)}$ trên đường tròn. Khoảng cách từ 0 đến các điểm kề nó là bao nhiêu?
:::

::: exercise exr:anls-lower {level=1}
1. Hãy chứng tỏ rằng hằng số tốt nhất $\Delta$ trong @eq:anls-ls thỏa mãn $\Delta \ge N$ và $\Delta \ge R$.
2. Cho $0 < \delta \le \frac12$. Hãy tìm các điểm cách nhau ít nhất $\delta$ và có $\Delta > \frac1\delta - 1$ với mọi $N$.
:::

::: exercise exr:anls-two-rows {level=1}
Hãy tìm số $\Delta$ nhỏ nhất với $|a_1 + a_2|^2 + |a_2 + a_3|^2 \le \Delta (|a_1|^2 + |a_2|^2 + |a_3|^2)$ cho mọi số phức $a_1, a_2, a_3$. Hãy dùng @lem:anls-duality. Khi nào thì dấu bằng xảy ra?
:::

::: exercise exr:anls-hilbert-classical {level=1}
Cho $u_1, \dots, u_R$ là các số phức và $U(x) = \sum_r u_r e(rx)$. Hãy tính $\int_0^1 (x - \frac12) \, |U(x)|^2 \, dx$, và chứng tỏ rằng $\big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s} \big| \le \pi \sum_r |u_r|^2$.
:::

::: exercise exr:anls-gallagher-best {level=2}
1. Hãy chứng tỏ rằng trong @lem:anls-gallagher, cả $\frac1\delta$ lẫn $\frac12$ đều không thể thay bằng một hằng số nhỏ hơn.
2. Chứng minh cho những hằng số nào nếu $u$ là một đầu mút của một khoảng $I$ có độ dài $\delta$?
:::

::: exercise exr:anls-minus-one {level=2}
Cho $K$ là một số nguyên dương. Hãy áp dụng @thm:anls-additive cho $RK$ điểm $\frac{\alpha_r + k}K$ với $1 \le k \le K$ và cho một tổng với các tần số $Kn$. Từ đó hãy suy ra @eq:anls-additive với hằng số $N + \frac1\delta - 1$.
:::

::: exercise exr:anls-square-plus-one {level=2}
Hãy chứng tỏ rằng có $O\big(\frac N{\log N}\big)$ số nguyên dương $n \le N$ có giá trị $n^2 + 1$ là số nguyên tố, với $N \ge 2$. Hãy so sánh $L$ với tổng của $\frac{r_2(n)}n$.
:::

::: exercise exr:anls-two-p-plus-one {level=2}
Hãy chứng tỏ rằng có $O\big(\frac x{\log^2 x}\big)$ số nguyên tố $p \le x$ có giá trị $2p + 1$ là số nguyên tố, với $x \ge 2$. Điều gì thay đổi với $p + 6$?
:::

::: exercise exr:anls-k-classes {level=2}
Cho $k \ge 1$, và cho một tập trong một khoảng có độ dài $N \ge 2$ bỏ trống $k$ lớp modulo mỗi số nguyên tố $p$ với $k < p \le \sqrt N$. Hãy chứng tỏ rằng tập này có $O_k\big(\frac N{\log^k N}\big)$ phần tử.
:::

::: exercise exr:anls-zeta-derivative {level=2}
Hãy chứng tỏ rằng $\int_0^T |\zeta'(\frac12 + it)|^2 \, dt \sim \frac T3 \log^3 T$ khi $T \to \infty$. Hãy dùng @thm:cif-estimates cho đạo hàm của sai số.
:::

::: exercise exr:anls-l-half {level=2}
Cho $p$ là một số nguyên tố lẻ. Hãy chứng tỏ rằng $\sum_{\chi \ne \chi_0} |L(\frac12, \chi)|^2 = p \log p + O(p)$, trong đó $\chi$ chạy trên các đặc trưng modulo $p$.
:::

::: exercise exr:anls-one-modulus {level=2}
Hãy chứng tỏ rằng với mọi $q \ge 1$, trong đó tổng được lấy trên mọi đặc trưng modulo $q$,
$$ \sum_{\chi \bmod q} \Big| \sum_{n = M + 1}^{M + N} a_n \chi(n) \Big|^2 \le \varphi(q) \Big( \frac Nq + 1 \Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$
Hãy tìm một trường hợp có dấu bằng nếu không kể số 1 trong ngoặc.
:::

::: exercise exr:anls-mean-nonresidue {level=3}
Giả sử rằng mỗi lớp nguyên tố cùng nhau với $q$ chiếm tỉ lệ $\frac1{\varphi(q)}$ trong các số nguyên tố, như Chương 5 chứng minh. Hãy chứng tỏ rằng trung bình của $n_p$ trên các số nguyên tố lẻ $p \le x$ tiến tới $\sum_{k \ge 1} \frac{p_k}{2^k} = 3.6746\dots$ Hãy dùng @thm:anls-brun-titchmarsh cho $n_p \le c \log x$ và @lem:anls-exceptions cho phần còn lại.
:::

::: exercise exr:anls-large-values {level=3}
Cho $|a_n| \le 1$ với $n \le N$ và $V > 0$. Gọi $\mathcal R$ là số các cặp $(q, \chi)$ với $q \le Q$, một đặc trưng nguyên thủy $\chi$ modulo $q$ và $\big| \sum_{n \le N} a_n \chi(n) \big| \ge V$.

1. Hãy chứng tỏ rằng $\mathcal R \le \frac{(N^k + Q^2) N^k}{V^{2k}} (1 + k \log N)^{k^2 - 1}$ với mọi số nguyên $k \ge 1$.
2. Cho $N^k = Q^2$ và $V = N^\sigma$. Lũy thừa nào của $Q$ chặn $\mathcal R$?
:::

::: exercise exr:anls-twin-constant {level=3}
Cho $C_2 = \prod_{p > 2} \big(1 - \frac1{(p - 1)^2}\big) = 0.6601\dots$

1. Hãy chứng tỏ rằng $L \sim \frac{\log^2 Q}{4C_2}$ khi $Q \to \infty$ trong cái sàng cho các số nguyên tố sinh đôi.
2. Từ đó hãy suy ra rằng số các số nguyên tố sinh đôi không vượt quá $x$ nhiều nhất là $8 + o(1)$ lần $\frac{2C_2 x}{\log^2 x}$, con số mà Hardy và Littlewood phỏng đoán.
:::

::: exercise exr:anls-linnik-note {level=4 source=linnik1941}
Cho $\mathcal Z$ là một tập gồm $Z$ số nguyên dương không vượt quá $X$. Với $Y$ số nguyên tố $p \le \sqrt X$, giả sử tập này bỏ trống ít nhất $f(p)$ lớp modulo $p$, với $0 < \tau \le \frac{f(p)}p < 1$. Bài điểm về bài ngắn này trên zbMATH (Zbl 0024.29302) ghi cận của Linnik là $YZ \le 20\pi X \tau^{-2}$.

1. Hãy suy ra $YZ \le 2X\tau^{-1}$ từ @thm:anls-sieve.
2. Hãy đọc bài ngắn đó, và so sánh chứng minh của nó với các Mục 10.2 đến 10.4. Thừa số $\tau^{-1}$ thứ hai đến từ đâu?
:::

::: exercise exr:anls-random-points {level=2 compute=true}
1. Hãy chứng tỏ rằng $R$ điểm cách đều nhau có hằng số tốt nhất $\Delta = R \lceil \frac NR \rceil$.
2. Hãy tính trung bình của $\Delta$ với $R = 10, 20, 40$ điểm ngẫu nhiên và $N = 20$. Hãy so sánh.
:::

::: exercise exr:anls-lean {level=2 lean=true}
Hãy phát biểu và chứng minh trong Lean rằng khẳng định 1 của @lem:anls-duality kéo theo khẳng định 2.
:::

## Thảo luận

- Vì sao 32 số $S(\frac aq)$ không thể cùng lớn tất cả? Hãy giải thích bằng một hình vẽ đường tròn.
- “Sàng lớn không biết gì về các số nguyên tố.” Vì sao nó vẫn nói được điều gì đó về chúng?
- Dự án: sàng một khoảng bằng các lớp modulo các số nguyên tố không vượt quá 50. Với những lớp nào thì số các số còn lại gần với cận của @alg:anls-sieve-bound?
