---
title: Lời giải
source: content/P3-probability-theory/13-brownian-motion/solutions.md
source_hash: "fdd6778e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brown-scaling-walks
1. Với $n = 100$ giá trị này là $\min(25, 75)/100 = 0.25$. Với $n = 10$ giá trị này là $\min(\lfloor 2.5 \rfloor, \lfloor 7.5 \rfloor)/10 = 0.2$.
2. Theo chứng minh của @prop:brown-walk-fdd với các thời điểm $\frac12$ và $1$, vectơ gồm hai số gia dần tới một vectơ $D$ có các tọa độ độc lập $N(0, \frac12)$.
3. Có: vectơ này là ảnh tuyến tính của các bước chuẩn độc lập, nên nó là vectơ Gauss với mỗi $n$. Hiệp phương sai của nó là $\min(\lfloor nt_i \rfloor, \lfloor nt_j \rfloor)/n$, bằng $\min(t_i, t_j)$ khi các $nt_i$ là số nguyên.
:::

::: answer chk:brown-definition
1. $B_3 - B_1 \sim N(0, 2)$, và $\operatorname{Cov}(B_1, B_3 - B_1) = 1 - 1 = 0$.
2. Không: $c(1, 1) - 2c(1, 2) + c(2, 2) = 1 - 4 + 2 = -1 < 0$.
3. Có, mỗi vectơ $(t_i Z)_i$ là một ảnh tuyến tính của $Z$. Hiệp phương sai là $st$. Đây không phải là một chuyển động Brown: $\operatorname{Var} X_2 = 4 \ne 2$, và các số gia $X_1 = Z$ và $X_2 - X_1 = Z$ không độc lập.
:::

::: answer chk:brown-levy
1. $P_1(\frac12) = \frac12 Z_0 + \frac12 Z_{1,1}$ và $P_1(\frac14) = \frac14 Z_0 + \frac14 Z_{1,1}$, vì $s_{1,1}(\frac14) = \frac14$.
2. $\operatorname{Var} P_1(\frac14) = \frac1{16} + \frac1{16} = \frac18$. Phần $\frac18 = s_{2,1}(\frac14)^2$ còn thiếu đến từ mức $2$. Các mức cao hơn triệt tiêu tại $\frac14$.
3. Cận trên đúng của $\lvert F_n \rvert$ là số lớn nhất trong $2^{n-1}$ số hạng của mức $n$. Tất cả chúng phải nhỏ cùng một lúc. Cận hợp tốn thừa số $2^{n-1}$, và đuôi Gauss thắng được thừa số đó.
:::

::: answer chk:brown-invariance
1. $2 B_{t/4}$ là phép co giãn với $c = \frac14$, nên nó có phân phối $N(0, t)$. Ngoài ra $B_9 - B_5 \sim N(0, 4)$.
2. $\mathbb{P}(M_4 \ge 2) = \mathbb{P}(M_1 \ge 2/\sqrt{4}) = \mathbb{P}(M_1 \ge 1)$. Chúng bằng nhau.
3. Phương sai là $2t - 2t + t = t$. Với $s < t$ hiệp phương sai là $2s - \min(2s, t) - s + s = 2s - \min(2s, t)$, bằng $0$ khi $t \ge 2s$ chứ không bằng $\min(s, t) = s$. Vậy đây không phải là một chuyển động Brown.
:::

::: answer chk:brown-paths
1. $Q = n \cdot n^{-2} = 1/n$, với giới hạn $0$.
2. $\mathbb{E} Q = 1$ và $\operatorname{Var} Q = 2\big(\frac1{16} + \frac9{16}\big) = \frac54$.
3. $B_t / t \sim N(0, 1/t)$, và $\mathbb{P}(\lvert B_t / t \rvert > 1) = \mathbb{P}(\lvert Z \rvert > \sqrt{t}) \to 1$. Giả sử $B$ có đạo hàm tại $0$ trên một biến cố có xác suất $p > 0$. Khi đó với một $K$ và một $\delta > 0$ nào đó, biến cố $\{\lvert B_t / t \rvert \le K$ với mọi $t \in (0, \delta]\}$ có xác suất ít nhất $p/2$. Vậy $\mathbb{P}(\lvert B_t / t \rvert \le K) \ge p/2$ với mỗi $t \le \delta$. Nhưng $\mathbb{P}(\lvert B_t / t \rvert \le K) = \mathbb{P}(\lvert Z \rvert \le K\sqrt{t}) \to 0$, mâu thuẫn. Vậy $B$ có đạo hàm tại $0$ với xác suất $0$.
:::

::: answer chk:brown-martingales
1. Với $a = 1$ và $b = 3$: $\mathbb{P}(B_\tau = 3) = \frac{a}{a + b} = \frac14$ và $\mathbb{E}[\tau] = 3$.
2. $\mathbb{P}(M_4 = 1) = \mathbb{P}(S_4 = 1) + \mathbb{P}(S_4 = 2) = 0 + \frac{4}{16} = \frac14$. Bốn quỹ đạo đó là $+-+-$, $+--+$, $+---$ và $-++-$.
3. $2\,\mathbb{P}(B_4 \ge 2) = 2\big(1 - \Phi(1)\big) \approx 0.3173$.
:::

::: answer chk:brown-simulation
1. Theo @eq:brown-bridge, $B_{1/4} \sim N\big(\frac14, \frac{(1/4)(3/4)}{1}\big) = N(\frac14, \frac3{16})$.
2. Ta cần $0.25/\sqrt{n} < 0.001$, nên $n > 62\,500$: mức $16$, với $65\,536$ bước.
3. Nếu một giá trị nào đó trên lưới đạt $1$, thì cực đại trên $[0, 1]$ đạt $1$. Giá trị $B_1$ tự nó là một giá trị trên lưới với phân phối chính xác $N(0, 1)$, nên hàm chỉ thị của nó có kỳ vọng chính xác.
:::

::: answer chk:brown-next
1. Có, $\lvert w(1) - v(1) \rvert \le \sup_t \lvert w(t) - v(t) \rvert$. Định lý Donsker cho $\widetilde{W}_n(1) = S_n / \sqrt{n} \Rightarrow N(0, 1)$, tức là định lý giới hạn trung tâm.
2. $X_t \ge 1$ khi và chỉ khi $B_t \ge t/2$, nên $\mathbb{P}(X_t \ge 1) = 1 - \Phi(\sqrt{t}/2) \to 0$.
3. Có, $\lvert \int_0^1 w - \int_0^1 v \rvert \le \sup_t \lvert w(t) - v(t) \rvert$. Phân phối giới hạn là phân phối của $\int_0^1 B_t \, dt$, tức là $N(0, \frac13)$ theo @exr:brown-wiener1923.
:::

## Bài tập

::: solution exr:brown-covariance
$\operatorname{Cov}(B_2, B_5) = 2$. Tiếp theo, $\operatorname{Cov}(B_2 + B_5, B_5 - B_2) = \operatorname{Var} B_5 - \operatorname{Var} B_2 = 3$. Cuối cùng, $\operatorname{Var}(B_1 + B_2 + B_3) = 1 + 2 + 3 + 2(1 + 1 + 2) = 14$.
:::

::: solution exr:brown-increment-law
$B_2 - B_1 \sim N(0, 1)$, và $\mathbb{P}(B_2 - B_1 > 1) = 1 - \Phi(1) \approx 0.1587$. Biến cố $\{B_2 > B_1 > 0\}$ là $\{B_1 > 0\} \cap \{B_2 - B_1 > 0\}$, giao của hai biến cố độc lập có xác suất $\frac12$, nên xác suất của nó là $\frac14$.
:::

::: solution exr:brown-bridge-variance
1. $\operatorname{Var} X_t = t - 2t \cdot t + t^2 = t(1 - t)$. Với $s \le t$, $\operatorname{Cov}(X_s, X_t) = s - st - ts + st = s(1 - t)$.
2. $\operatorname{Cov}(X_t, B_1) = t - t \cdot 1 = 0$.
:::

::: solution exr:brown-sum-law
$B_1 + B_2 = 2 B_1 + (B_2 - B_1)$ là tổng của hai biến chuẩn độc lập có phương sai $4$ và $1$, nên nó có phân phối $N(0, 5)$. Khi đó $\mathbb{P}(B_1 + B_2 > \sqrt{5}) = 1 - \Phi(1) \approx 0.1587$.
:::

::: solution exr:brown-exit-numbers
Theo @prop:brown-exit với $a = 2$ và $b = 3$: quỹ đạo rời khoảng tại $-2$ với xác suất $\frac35$ và tại $3$ với xác suất $\frac25$, và $\mathbb{E}[\tau] = 6$.
:::

::: solution exr:brown-scaling-covariance
1. Với mỗi $a$, quá trình là quá trình Gauss với kỳ vọng $0$ và có quỹ đạo liên tục. Hiệp phương sai của nó là $c^{-2a} \min(cs, ct) = c^{1 - 2a} \min(s, t)$. Đại lượng này bằng $\min(s, t)$ với mọi $c$ chỉ khi $a = \frac12$.
2. $\widetilde{B}_u = \frac12 B_{4u}$ là một chuyển động Brown theo phần 2 của @thm:brown-invariance, và $\max_{s \le 4} B_s = \max_{u \le 1} B_{4u} = 2 \max_{u \le 1} \widetilde{B}_u$. Vậy $\mathbb{P}(\max_{s \le 4} B_s \ge 2) = \mathbb{P}(\max_{u \le 1} \widetilde{B}_u \ge 1) = 2(1 - \Phi(1)) \approx 0.3173$, theo @prop:brown-maximum.
:::

::: solution exr:brown-time-inversion
Với $0 < s < t$, ta có $1/t < 1/s$, nên
$$ \operatorname{Var}(X_t - X_s) = t^2 \cdot \frac1t + s^2 \cdot \frac1s - 2ts \cdot \frac1t = t - s . $$
Với $0 < u \le s < t$, $\operatorname{Cov}(X_u, X_t - X_s) = ut \cdot \frac1t - us \cdot \frac1s = 0$, và với $u = 0$ hiệp phương sai bằng $0$ vì $X_0 = 0$. Với $0 = t_0 < t_1 < \cdots < t_m$, các số gia của $X$ tuyến tính theo $B$ tại các thời điểm $1/t_i$, nên chúng lập thành một vectơ Gauss. Một số gia trên $[t_{j-1}, t_j]$ không tương quan với $X_{t_i}$ và $X_{t_{i-1}}$ khi $i < j$, nên không tương quan với các số gia trước nó. Theo @prop:lind-uncorrelated-independent, các số gia độc lập với các phân phối $N(0, t_i - t_{i-1})$. @prop:brown-increments cho phần 1 của @def:brown-brownian.
:::

::: solution exr:brown-qv-moments
1. Như trong chứng minh của @thm:brown-quadratic-variation: $\mathbb{E}\, \Delta_k^2 = h_k$ và $\operatorname{Var} \Delta_k^2 = 2h_k^2$, và các số hạng độc lập.
2. Theo bất đẳng thức Cauchy-Schwarz, $t^2 = (\sum_k h_k)^2 \le n \sum_k h_k^2$, với đẳng thức chỉ khi $h_k = t/n$. Vậy $\operatorname{Var} Q \ge 2t^2/n$.
3. $2/64 = 0.03125$. Phương sai mẫu của $20\,000$ giá trị gần chuẩn có sai số chuẩn tương đối khoảng $\sqrt{2/20\,000} = 1\%$. Hiệu $0.03171 - 0.03125$ bằng $1.5\%$, nằm trong phạm vi hai sai số chuẩn.
:::

::: solution exr:brown-reflection-ten
1. $S_{10}$ là số chẵn, nên $\mathbb{P}(S_{10} \ge 3) = \mathbb{P}(S_{10} > 3) = \mathbb{P}(S_{10} \ge 4) = (120 + 45 + 10 + 1)/1024 = 176/1024$. Vậy $\mathbb{P}(M_{10} \ge 3) = 352/1024 = 0.34375$. Các số đếm cho $120 + 120 + 45 + 45 + 10 + 10 + 1 + 1 = 352$ quỹ đạo có cực đại ít nhất $3$.
2. Với $a = 3$ và $b = 0$: $\mathbb{P}(S_{10} = 6) = \binom{10}{8}/1024 = 45/1024$.
:::

::: solution exr:brown-bridge-psd
Vì $t_i \le 1$, $\sum_{i,j} a_i a_j \min(t_i, t_j) = \int_0^1 f^2$ và $\sum_i a_i t_i = \int_0^1 f$. Vậy
$$ \sum_{i,j} a_i a_j \big(\min(t_i, t_j) - t_i t_j\big) = \int_0^1 f^2 - \Big(\int_0^1 f\Big)^2 \ge 0 , $$
theo bất đẳng thức Cauchy-Schwarz $\big(\int_0^1 f \cdot 1\big)^2 \le \int_0^1 f^2 \cdot \int_0^1 1$.
:::

::: solution exr:brown-levy-route
1. Theo bất đẳng thức Markov, $\mathbb{P}(\lvert Z \rvert > x) \le 3/x^4$. Lấy hợp theo $2^{n-1}$ biến của mức $n$, ta được $\mathbb{P}(M_n > 2^{n/3}) \le 2^{n-1} \cdot 3 \cdot 2^{-4n/3} = \frac32 2^{-n/3}$. Các chặn này có tổng hữu hạn, nên theo bổ đề Borel-Cantelli, hầu chắc chắn $M_n \le 2^{n/3}$ với $n$ đủ lớn. Khi đó $\sup \lvert F_n \rvert \le 2^{-(n+1)/2} 2^{n/3} = 2^{-1/2} 2^{-n/6}$, một chặn khả tổng, và tiêu chuẩn M áp dụng được.
2. Trên nửa trái của giá, $\int_0^t h_{n,k}$ tăng tuyến tính với độ dốc $2^{(n-1)/2}$, từ $0$ đến $2^{(n-1)/2} 2^{-n} = 2^{-(n+1)/2}$ tại điểm giữa. Trên nửa phải nó giảm trở về $0$, và nó giữ giá trị $0$ sau giá. Đây chính là $s_{n,k}$. Ngoài ra $\int h_{n,k}^2 = 2^{n-1} \cdot 2 \cdot 2^{-n} = 1$, và $s_0(t) = \int_0^t h_0$.
3. Mỗi hàm Schauder là $e(t) = \langle \mathbf{1}_{[0, t]}, h \rangle$ với hàm Haar $h$ tương ứng của nó. Đẳng thức Parseval cho $\min(s, t) = \langle \mathbf{1}_{[0, s]}, \mathbf{1}_{[0, t]} \rangle = \sum_h \langle \mathbf{1}_{[0, s]}, h \rangle \langle \mathbf{1}_{[0, t]}, h \rangle = \sum_e e(s) \, e(t)$.
:::

::: solution exr:brown-qv-route
1. Với $\mathbb{E} Z^2 = 1$, $\mathbb{E} Z^4 = 3$, $\mathbb{E} Z^6 = 15$ và $\mathbb{E} Z^8 = 105$: $\mathbb{E}(Z^2 - 1)^4 = 105 - 60 + 18 - 4 + 1 = 60$.
2. Đặt $h = t/n$. Khi đó $Q(B, \pi_n) - t = \sum_k Y_k$ với các $Y_k = h(Z_k^2 - 1)$ độc lập có kỳ vọng $0$. Trong khai triển của $(\sum_k Y_k)^4$, mọi số hạng có một chỉ số chỉ xuất hiện một lần đều có kỳ vọng $0$. Vậy
$$ \mathbb{E}\Big(\sum_k Y_k\Big)^4 = n \, \mathbb{E} Y_1^4 + 3n(n - 1) (\mathbb{E} Y_1^2)^2 = 60 n h^4 + 12 n(n - 1) h^4 \le 72 n^2 h^4 = \frac{72 t^4}{n^2} . $$
3. Bất đẳng thức Markov cho $\mathbb{P}(\lvert Q(B, \pi_n) - t \rvert > \varepsilon) \le 72 t^4 / (n^2 \varepsilon^4)$, một chặn khả tổng. Bổ đề Borel-Cantelli cho giới hạn hầu chắc chắn.
:::

::: solution exr:brown-nowhere-route
1. Cố định $M$ và $m$, và gọi $A$ là tập các quỹ đạo có một điểm $t$ như vậy với một $\delta \ge (K + 1)/m$ nào đó. Cho $n \ge m$ và $(k - 1)/n \le t < k/n$. Với $j = k + 1, \ldots, k + K$, cả hai đầu mút của $[(j - 1)/n, j/n]$ đều nằm trong $[t, t + (K + 1)/n]$. Vậy mỗi số gia trong $K$ số gia này có giá trị tuyệt đối không vượt quá $c_n = 2M (K + 1)^\alpha n^{-\alpha}$. Các số gia này độc lập và có phân phối $N(0, 1/n)$, nên
$$ \mathbb{P}(A) \le n \Big( \frac{2 c_n \sqrt{n}}{\sqrt{2\pi}} \Big)^K = C n^{1 - K(\alpha - 1/2)} \to 0 . $$
Một hợp đếm được theo $M$ và $m$ cho khẳng định.
2. Một đạo hàm tại $t$ cho $\lvert B_s - B_t \rvert \le M(s - t)$ với $s \in [t, t + \delta]$. Đây là phần 1 với $\alpha = 1$ và $K = 3$. Các phép dịch mở rộng kết quả từ $[0, 1)$ sang $[0, \infty)$.
:::

::: solution exr:brown-reflection-route
1. Lấy điều kiện theo $\xi_1$. Bước ngẫu nhiên $S_{k+1} - S_1$, $k \le n - 1$, có $n - 1$ bước và độc lập với $\xi_1$. Với $a \ge 1$, $M_n \ge a$ cần một thời điểm $k \ge 1$ với $S_k \ge a$. Nếu $\xi_1 = 1$, bước ngẫu nhiên mới phải đạt tới $a - 1$, và nếu $\xi_1 = -1$, nó phải đạt tới $a + 1$. Vì luôn có $M_{n-1} \ge 0$, ta có $p_{n-1}(0) = 1$.
2. Với mỗi số nguyên $a$, lấy điều kiện theo $\xi_1$ cho $\mathbb{P}(S_n \ge a) = \frac12 \mathbb{P}(S_{n-1} \ge a - 1) + \frac12 \mathbb{P}(S_{n-1} \ge a + 1)$, và điều tương tự với $>$. Cộng hai đẳng thức lại. Theo tính đối xứng $\mathbb{P}(S_n > 0) = \mathbb{P}(S_n < 0)$, nên $r_n(0) = \mathbb{P}(S_n \ge 0) + \mathbb{P}(S_n < 0) = 1$. Với $n = 0$, $p_0(a) = r_0(a) = 0$ khi $a \ge 1$, và cả hai bằng $1$ tại $a = 0$.
3. Theo quy nạp theo $n$, $p_n$ và $r_n$ được tạo ra từ cùng các giá trị bởi cùng một hệ thức truy hồi, nên chúng bằng nhau. Phân phối giới hạn suy ra như trong @eq:brown-walk-max-limit.
:::

::: solution exr:brown-wiener1923
1. Với mỗi $n$, $(t, \omega) \mapsto B_{\lceil nt \rceil / n}(\omega)$ đo được, vì nó là hằng theo $t$ trên mỗi đoạn. Theo tính liên tục của các quỹ đạo, nó dần tới $B_t(\omega)$, nên giới hạn đo được. Theo định lý Tonelli (N6, @thm:fub-tonelli), $\mathbb{E} \int_0^1 B_t^2 \, dt = \int_0^1 t \, dt = \frac12$.
2. Vì $\mathbb{E} \int\!\!\int \lvert B_s B_t \rvert \le \int\!\!\int \sqrt{st} < \infty$, định lý Fubini cho $\mathbb{E}(\int_0^1 B_t \, dt)^2 = \int_0^1\!\int_0^1 \min(s, t) \, ds \, dt = \int_0^1 (t - t^2/2) \, dt = \frac13$. Các tổng Riemann $R_n = \frac1n \sum_{k=1}^{n} B_{k/n}$ có các phân phối $N(0, v_n)$, với $v_n = n^{-2} \sum_{j,k} \min(j, k)/n \to \frac13$. Theo tính liên tục, $R_n \to \int_0^1 B_t \, dt$ với mỗi quỹ đạo. Áp dụng hội tụ bị trội cho các hàm đặc trưng, ta được $e^{-v_n u^2/2} \to \mathbb{E} e^{iu \int B}$, nên phân phối là $N(0, \frac13)$.
:::

::: solution exr:brown-levy1948
Theo bước 2 của chứng minh @thm:brown-levy-construction, có một $N$ ngẫu nhiên với $\lvert Z_{n,k} \rvert \le 2\sqrt{n}$ với mọi $n \ge N$. Với $n \ge 1$, $F_n$ tuyến tính từng khúc với các độ dốc không vượt quá $2^{(n-1)/2} \max_k \lvert Z_{n,k} \rvert$, và $\lvert F_n \rvert \le 2^{-(n+1)/2} \max_k \lvert Z_{n,k} \rvert$. Vậy với $n \ge N$ và $\lvert t - s \rvert \le h$,
$$ \lvert F_n(t) - F_n(s) \rvert \le \min\big(2\sqrt{n} \, 2^{(n-1)/2} h, \; 4\sqrt{n} \, 2^{-(n+1)/2}\big) . $$
Cho $2^{-m-1} < h \le 2^{-m}$, nên $m \le \log_2(1/h)$. Tổng các chặn theo độ dốc với $N \le n \le m$ không vượt quá $C_1 h \sqrt{m} \, 2^{m/2} \le C_1 \sqrt{m h}$, vì các số hạng tăng theo cấp số nhân. Tổng các chặn theo chiều cao với $n > m$ không vượt quá $C_2 \sqrt{m} \, 2^{-m/2} \le C_2 \sqrt{2 m h}$. Hữu hạn hàm $F_n$ với $n < N$ là Lipschitz với một hằng số ngẫu nhiên $L$, và $L h \le L \sqrt{h \log(1/h)}$ khi $h \le \frac12$. Vì $m \le \log(1/h) / \log 2$, khẳng định được chứng minh. Kết quả chính xác của Lévy là $\limsup_{h \downarrow 0} \sup_{\lvert t - s \rvert \le h} \lvert B_t - B_s \rvert / \sqrt{2h \log(1/h)} = 1$ hầu chắc chắn.
:::

::: solution exr:brown-grid-max
Hàm Go `GridHit` với hạt giống $7$ và $100\,000$ quỹ đạo cho các giá trị sau.

| $n$ | ước lượng | sai số | sai số $\times \sqrt{n}$ | $2(1 - \Phi(1 + 0.5826/\sqrt{n}))$ |
| --- | --- | --- | --- | --- |
| $10$ | $0.2407$ | $0.0766$ | $0.242$ | $0.2363$ |
| $100$ | $0.2885$ | $0.0288$ | $0.288$ | $0.2899$ |
| $1000$ | $0.3098$ | $0.0075$ | $0.238$ | $0.3085$ |

1. Các sai số nhân với $\sqrt{n}$ nằm giữa $0.24$ và $0.29$, gần với giá trị $0.25$ cho các quỹ đạo Lévy trong @sec:brown-simulation. Sai số ngẫu nhiên có độ lệch chuẩn $0.0015$, thành $0.015$ sau khi nhân với $\sqrt{100}$ và $0.047$ sau khi nhân với $\sqrt{1000}$. Mức đã dời dự đoán giá trị $2\varphi(1) \cdot 0.5826 \approx 0.28$ khi $n$ lớn.
2. Mức đã dời khớp với các ước lượng trong phạm vi $0.005$ với $n = 10$ và trong phạm vi $0.0015$ với $n = 100$ và $1000$, khoảng một độ lệch chuẩn. Hằng số là $0.5826 = -\zeta(\frac12)/\sqrt{2\pi}$, với $\zeta$ là hàm zeta Riemann.
:::

::: solution exr:brown-lean-increment
`hasLaw_sub` nói rằng $B_t - B_s$ có phân phối $N(0, \operatorname{nndist}(t, s))$. Viết lại phương sai của nó bằng `variance_id_gaussianReal`, và đổi khoảng cách thành $t - s$ nhờ $s \le t$.

```lean
open MeasureTheory ProbabilityTheory
open scoped NNReal

#check @ProbabilityTheory.IsPreBrownianReal.hasIndepIncrements

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {B : ℝ≥0 → Ω → ℝ}
    (hB : IsPreBrownianReal B P) (s t : ℝ≥0) (hst : s ≤ t) :
    Var[B t - B s; P] = (t : ℝ) - s := by
  rw [(hB.hasLaw_sub t s).variance_eq, variance_id_gaussianReal, coe_nndist, Real.dist_eq,
    abs_of_nonneg (sub_nonneg.mpr (by exact_mod_cast hst))]
  rfl
```

Lệnh `#check` cho thấy `IsPreBrownianReal` cho `HasIndepIncrements`, tính độc lập của các số gia trong @prop:brown-increments.
:::
