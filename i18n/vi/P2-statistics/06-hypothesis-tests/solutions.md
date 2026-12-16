---
title: Lời giải
source: content/P2-statistics/06-hypothesis-tests/solutions.md
source_hash: "9a7a6385"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hyt-logic
1. $P_0(T \ge 3) = \frac{17}{70} = 0.243$. Chỉ có miền $\{4\}$, với kích thước $\frac{1}{70} = 0.014$, là dưới 0.05.
2. $\sqrt{25} \cdot \frac12 = 2.5$, nên lực là $\Phi(2.5 - 1.645) = \Phi(0.855) = 0.804$.
3. $n \ge \bigl(\frac{2.326 + 1.282}{0.5}\bigr)^2 = 52.1$, nên cần 53 quan sát.
:::

::: answer chk:hyt-p-values
1. $p = \sum_{k=9}^{30} \binom{30}{k} (\frac16)^k (\frac56)^{30-k} = 0.0506$. Nó dùng đuôi trên.
2. $p(2.1) = 1 - \Phi(2.1) = 0.0179$. Với $z_u = \Phi^{-1}(1 - u)$, $P(p(T) \le u) = P(T \ge z_u) = 1 - \Phi(z_u - 1) = \Phi(1 - z_u)$ với $0 < u < 1$.
3. Các giá trị p độc lập và có phân phối đều, nên xác suất là $1 - 0.95^{10} = 0.401$.
:::

::: answer chk:hyt-neyman-pearson
1. $L(x) = 2x$ tăng, nên kiểm định tốt nhất bác bỏ khi $x > 0.95$, với lực $1 - 0.95^2 = 0.0975$.
2. Kích thước là $P_{1/2}(X \ge 9) = 0.0107$, và lực là $P_{0.8}(X \ge 9) = 0.3758$.
3. Bước cuối chặn dưới $k\,(\alpha - E_0 \phi)$ bởi 0. Nó dùng $\alpha - E_0 \phi \ge 0$, và nó cần $k \ge 0$.
:::

::: answer chk:hyt-ump
1. Với $\lambda < \lambda'$, tỉ số là $(\frac{\lambda'}{\lambda})^n e^{(\lambda' - \lambda) T}$, tăng theo $T$. Kiểm định UMP bác bỏ khi $\sum_i x_i < \frac12 \chi^2_{2n, 1 - \alpha}$, vì $2\sum_i X_i \sim \chi^2_{2n}$ dưới $\lambda = 1$.
2. Không. Tỉ số $\frac{1 + x^2}{1 + (x - 1)^2}$ bằng $\frac12$ tại $x = 0$, bằng 2 tại $x = 1$, và tiến về 1 khi $x \to \infty$.
3. $P_{0.8}(T \ge 15) = 0.0173$, nên bác bỏ ở mức 5 phần trăm.
:::

::: answer chk:hyt-t-tests
1. $t = \frac{\sqrt 9 (996 - 1000)}{6} = -2$, và $|t| < 2.306$. Kiểm định không bác bỏ $\mu = 1000$.
2. Kiểm định ghép cặp có $10 - 1 = 9$, kiểm định gộp có $10 + 10 - 2 = 18$.
3. Lực tại $d$ là $P(|Z + \delta| > c\sqrt{V/k})$, và $|Z - \delta| = |-Z + \delta|$ có cùng phân phối, vì $-Z$ có phân phối của $Z$.
:::

::: answer chk:hyt-likelihood-ratio
1. $-2 \log \Lambda = 2\Bigl(x \log \frac{x}{n p_0} + (n - x) \log \frac{n - x}{n (1 - p_0)}\Bigr)$, với $0 \log 0 = 0$.
2. Giả thuyết không áp đặt ba ràng buộc, nên $r = 3$.
3. $\Lambda_n^{1/5} = \bigl(1 + \frac{2.262^2}{9}\bigr)^{-1} = 0.638$, nên $\Lambda_n = 0.638^5 = 0.105$.
:::

::: answer chk:hyt-chi-squared
1. $6 - 1 - 2 = 3$.
2. $\sum_j E_{ij} = \frac{R_i}{n} \sum_j C_j = \frac{R_i}{n} \cdot n = R_i$.
3. Theo phần 2, mỗi hàng và mỗi cột của $O_{ij} - E_{ij}$ có tổng bằng 0, nên $O_{11} - E_{11} = -(O_{12} - E_{12}) = -(O_{21} - E_{21}) = O_{22} - E_{22}$.
:::

::: answer chk:hyt-duality
1. Nó bác bỏ mọi $\mu_0 < 2.1$ và mọi $\mu_0 > 3.4$.
2. Các ngưỡng là 0.0125, 0.0167, 0.025 và 0.05. Thủ tục Holm bác bỏ ba giả thuyết đầu, còn hiệu chỉnh Bonferroni bác bỏ một.
3. Cận hợp đúng với mọi biến cố, và nó chỉ dùng phân phối của từng giá trị p.
:::

## Bài tập

::: solution exr:hyt-t-data
$t = \frac{\sqrt{10}\,(17.58 - 18)}{\sqrt{1.753}} = -1.003$, và $|t| < 2.262$, nên kiểm định không bác bỏ. Vì $|t| < t_{9, 0.10} = 1.383$, giá trị p hai phía lớn hơn 0.2; nó bằng 0.342. Kiểm định không cho thấy trung bình bằng 18 (@pit:hyt-accept).
:::

::: solution exr:hyt-binomial-p
$p = P_{1/2}(X \le 8) = \sum_{k=0}^{8} \binom{20}{k} 2^{-20} = 0.252$. Giá trị p hai phía là $2 \cdot 0.252 = 0.503$. Dữ liệu phù hợp với $p = \frac12$.
:::

::: solution exr:hyt-size-region
1. $P(X = 5) = \frac1{32} = 0.031$ và $P(X \ge 4) = \frac{6}{32} = 0.1875$.
2. $0.8^5 = 0.328$, và $0.8^5 + 5 \cdot 0.8^4 \cdot 0.2 = 0.737$.
3. Các kích thước $P(X \ge c)$ là $1, \frac{31}{32}, \frac{26}{32}, \frac{16}{32}, \frac{6}{32}, \frac{1}{32}$ và 0. Không kiểm định nào như vậy có kích thước 0.05.
:::

::: solution exr:hyt-exponential-np
1. Với $s = \sum_i x_i$, $L = \frac{2^5 e^{-2s}}{e^{-s}} = 32 e^{-s}$, giảm theo $s$. Kiểm định tốt nhất bác bỏ khi $s < c$. Dưới $\lambda = 1$, $2S \sim \chi^2_{10}$, nên $P(2S < 3.940) = 0.05$ và $c = 1.970$.
2. Dưới $\lambda = 2$, $4S \sim \chi^2_{10}$, nên lực là $P(\chi^2_{10} < 7.880) = 0.359$.
3. Kiểm định không phụ thuộc vào giả thuyết đối $\lambda = 2$, và họ phân phối có tỉ số hợp lý đơn điệu theo $-S$. Ta áp dụng được @thm:hyt-karlin-rubin.
:::

::: solution exr:hyt-z-power
1. $n \ge \bigl(\frac{1.645 + 0.842}{0.3}\bigr)^2 = 68.7$, nên cần 69.
2. $n \ge \bigl(\frac{1.960 + 0.842}{0.3}\bigr)^2 = 87.2$, nên cần 88.
3. $\beta(d) = \Phi\bigl(\sqrt n\,(d - \frac{z_\alpha}{\sqrt n})\bigr)$ là hàm phân phối của $\mathcal N(\frac{z_\alpha}{\sqrt n}, \frac1n)$. Trung vị của nó là $\frac{z_\alpha}{\sqrt n}$, nơi lực bằng $\frac12$.
:::

::: solution exr:hyt-die
Mỗi $E_i = 10$, nên $X^2 = \frac{25 + 4 + 1 + 4 + 0 + 100}{10} = 13.4 > 11.070$. Kiểm định bác bỏ giả thuyết con xúc xắc cân đối, với giá trị p 0.020. Mặt 6 đóng góp 10 trong 13.4.
:::

::: solution exr:hyt-two-by-two
1. Với $E_{11} = \frac{(a + b)(a + c)}{n}$, $a - E_{11} = \frac{a(a + b + c + d) - (a + b)(a + c)}{n} = \frac{ad - bc}{n}$. Theo @chk:hyt-chi-squared, cả bốn hiệu đều có giá trị tuyệt đối $\frac{|ad - bc|}{n}$. Vậy $X^2 = \frac{(ad - bc)^2}{n^2} \sum_{ij} \frac{1}{E_{ij}}$. Bốn số hạng $\frac{n}{R_i C_j}$ có tổng $\frac{n \cdot n \cdot n}{(a + b)(c + d)(a + c)(b + d)}$, vì $\sum_i \frac{1}{R_i} = \frac{n}{R_1 R_2}$, và tương tự cho các cột.
2. $a = 30$, $b = 20$, $c = 15$, $d = 35$: $ad - bc = 750$, và $X^2 = \frac{100 \cdot 750^2}{50 \cdot 50 \cdot 45 \cdot 55} = 9.09 > 6.635$. Kiểm định bác bỏ tính độc lập ở mức 1 phần trăm, với $p = 0.0026$.
:::

::: solution exr:hyt-sleep-paired
1. $t = \frac{\sqrt{10}\,(1.58 - 1)}{1.230} = 1.491 < 1.833$. Kiểm định không bác bỏ; giá trị p một phía là 0.085. Dữ liệu cho thấy có số giờ tăng thêm, nhưng không cho thấy nó vượt quá một giờ.
2. $t_W = \frac{2.33 - 0.75}{\sqrt{(3.201 + 4.009)/10}} = 1.861$, với $\nu = 17.8$ và $p = 0.079$, so với 0.0028 của kiểm định ghép cặp. Hai cột tương quan mạnh, vì một bệnh nhân ngủ tốt với thuốc này thì cũng ngủ tốt với thuốc kia. Kiểm định Welch tính độ biến thiên giữa các bệnh nhân vào nhiễu, còn việc ghép cặp loại bỏ nó.
:::

::: solution exr:hyt-t-power-compute
1. `TPower` cho lực 0.782 tại $n = 32$, 0.795 tại $n = 33$ và 0.808 tại $n = 34$, nên $n = 34$. Công thức z cho $\bigl(\frac{1.960 + 0.842}{0.5}\bigr)^2 = 31.4$, tức là 32: nó bỏ qua cái giá của việc ước lượng $\sigma$.
2. Lực mô phỏng có sai số chuẩn $\sqrt{0.8 \cdot 0.2 / 20000} = 0.0028$, nên hai con số nên khớp nhau trong khoảng 0.006.
3. Với $d = 0.2$, $n = 199$; với $d = 0.8$, $n = 15$. Trên thang lôgarit, các điểm nằm gần một đường thẳng có hệ số góc $-2$: $n$ lớn hơn một chút so với $\frac{7.85}{d^2}$, công thức z, và khoảng chênh quan trọng nhất khi $d$ lớn.
:::

::: solution exr:hyt-prove-np
1. Kiểm định $\phi \equiv \alpha$ có kích thước $\alpha$ và lực $\alpha$. Vì $\phi^*$ là tốt nhất, $E_1 \phi^* \ge \alpha$.
2. Nếu $E_1 \phi^* = \alpha$ thì $\phi \equiv \alpha$ cũng là một kiểm định tốt nhất. Lập luận trong chứng minh của @prop:hyt-no-two-sided-ump cho thấy mọi kiểm định tốt nhất bằng 1 ở nơi $f_1 > k f_0$ và bằng 0 ở nơi $f_1 < k f_0$, hầu khắp nơi. Vì $\phi \equiv \alpha$ không nhận giá trị nào trong hai giá trị đó, $f_1 = k f_0$ hầu khắp nơi. Lấy tích phân ta được $k = 1$, nên $f_1 = f_0$ hầu khắp nơi.
3. Trên một không gian mẫu đếm được, $E_1 \phi^* - E_1 \phi - k(E_0 \phi^* - E_0 \phi) = \sum_x (\phi^*(x) - \phi(x))(f_1(x) - k f_0(x))$, và mỗi số hạng không âm theo lập luận về dấu trong chứng minh.
:::

::: solution exr:hyt-prove-p-uniform
1. Cho $F$ là hàm phân phối của $T$ dưới $H_0$. Khi đó $p = P_0(T \ge t) = 1 - F(t)$, vì $P_0(T = t) = 0$. Theo @thm:quantile-transform, $F(T)$ có phân phối đều trên $[0, 1]$, nên $1 - F(T)$ cũng có phân phối đều.
2. Với $U$ có phân phối đều, $P(-2 \log U > x) = P(U < e^{-x/2}) = e^{-x/2}$, là phân phối $\chi^2_2$. Tổng của $k$ biến $\chi^2_2$ độc lập có phân phối $\chi^2_{2k}$ (@prop:sdist-chi-squared-additive).
3. $-2(\log 0.08 + \log 0.11 + \log 0.06) = 15.09 > 12.592$, nên kiểm định gộp bác bỏ, với $p = 0.020$, dù không nghiên cứu nào tự nó bác bỏ.
:::

::: solution exr:hyt-t-lrt
Cho $N = m + n$. Với các trung bình cố định, $\sigma^2$ tốt nhất là trung bình của các bình phương độ lệch, và giá trị lớn nhất của hàm hợp lý là một hằng số nhân với $(\hat\sigma^2)^{-N/2}$. Trên toàn bộ $\Theta$, $N \hat\sigma^2 = \sum_i (x_i - \bar x)^2 + \sum_j (y_j - \bar y)^2 = (N - 2) s_p^2$. Dưới $H_0$, trung bình chung là $\bar z = \frac{m \bar x + n \bar y}{N}$, và
$$ N \hat\sigma_0^2 = (N - 2) s_p^2 + m(\bar x - \bar z)^2 + n(\bar y - \bar z)^2 = (N - 2) s_p^2 + \frac{mn}{N}(\bar x - \bar y)^2 . $$
Vậy $\Lambda^{-2/N} = \frac{\hat\sigma_0^2}{\hat\sigma^2} = 1 + \frac{mn (\bar x - \bar y)^2}{N (N - 2) s_p^2} = 1 + \frac{T^2}{N - 2}$, vì $\frac{mn}{N} = (\frac1m + \frac1n)^{-1}$.
:::

::: solution exr:hyt-prove-holm
1. Thủ tục Holm bác bỏ $H_{(j)}$ khi và chỉ khi $p_{(i)} \le \frac{\alpha}{m - i + 1}$ với mọi $i \le j$, tức là khi $(m - i + 1) p_{(i)} \le \alpha$ với mọi $i \le j$. Với $\alpha < 1$, điều này tương đương $\tilde p_{(j)} \le \alpha$.
2. Các tích $(m - i + 1) p_{(i)}$ là 0.010, 0.036, 0.048, 0.063, 0.120, 0.205, 0.48, 0.81, 0.96 và 0.81. Các giá trị lớn nhất tích lũy của chúng là 0.010, 0.036, 0.048, 0.063, 0.120, 0.205, 0.48, 0.81, 0.96 và 0.96. Ba giá trị không vượt quá 0.05.
3. Cho $j$ là vị trí của giá trị p nhỏ nhất trong các giả thuyết không đúng. Nếu một giả thuyết không đúng nào đó bị bác bỏ thì $H_{(j)}$ bị bác bỏ, nên $(m - j + 1) p_{(j)} \le \alpha$. Vì $m - j + 1 \ge m_0$, ta có $p_{(j)} \le \frac{\alpha}{m_0}$, một biến cố có xác suất không vượt quá $\alpha$ theo cận hợp.
:::

::: solution exr:hyt-uniform-ump
1. Cho $c = (1 - \alpha)^{1/n}$. Với $\theta \ge c$, $\beta(\theta) = P_\theta(\max_i X_i > c) = 1 - (\frac{c}{\theta})^n$, và $\beta(\theta) = 0$ với $\theta < c$. Hàm này tăng, nên kích thước là $\beta(1) = 1 - c^n = \alpha$.
2. Cố định $\theta_1 > 1$, và cho $\psi$ có mức $\alpha$. Trên $\{\max_i x_i \le 1\}$, mật độ dưới $\theta_1$ là $\theta_1^{-n}$, và dưới $\theta = 1$ là 1. Vậy $E_{\theta_1}[\psi \mathbf 1\{\max \le 1\}] = \theta_1^{-n} E_1 \psi \le \theta_1^{-n} \alpha$. Trên $\{\max_i x_i > 1\}$, $\psi \le 1$, và tập này có xác suất $1 - \theta_1^{-n}$. Vậy $E_{\theta_1} \psi \le 1 - \theta_1^{-n}(1 - \alpha) = \beta(\theta_1)$.
3. $c = 0.95^{0.1} = 0.99488$, và $\beta(1.2) = 1 - \frac{0.95}{1.2^{10}} = 0.847$.
:::

::: hint exr:hyt-neyman-pearson-1933
Hai loại sai lầm xuất hiện sớm trong bài báo, dưới tên sai lầm loại thứ nhất và loại thứ hai, và kết quả chính chọn miền bằng tỉ số của hai hàm hợp lý. Hãy so sánh điều kiện của họ với phần 2 của @thm:hyt-neyman-pearson.
:::

::: hint exr:hyt-pearson-1900
Thống kê của Pearson là $X^2$ của @def:sim-chi-squared. Với mỗi ví dụ, hãy đếm số ô và số tham số được khớp từ dữ liệu, và so sánh $k - 1$ với $k - 1 - d$.
:::

::: hint exr:hyt-holm-1979
Chứng minh của Holm dựa trên bất đẳng thức Boole, giống như chứng minh của @prop:hyt-holm. Với dạng có trọng số, hãy theo cùng chứng minh với biến cố $p_i > \alpha w_i / W_0$ với mọi giả thuyết không đúng $i$, trong đó $W_0$ là tổng trọng số của các giả thuyết không đúng.
:::
