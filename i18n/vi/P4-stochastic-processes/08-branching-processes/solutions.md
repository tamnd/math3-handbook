---
title: Lời giải
source: content/P4-stochastic-processes/08-branching-processes/solutions.md
source_hash: "7d99f3ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brp-opening
1. Cả ba dòng tuyệt chủng với xác suất $(1 - s)^3$, nên xác suất cần tìm là $1 - (1 - s)^3$.
2. Trung bình đếm cả những người đàn ông này lẫn những người có $0$ con trai. Vậy nó bằng $1.1451/(1 - 0.4981) = 2.28$.
3. Tất cả hơn 1000 dòng độc lập đều phải tuyệt chủng. Điều này có xác suất nhỏ hơn $0.88^{1000} < 10^{-55}$.
:::

::: answer chk:brp-criticality
1. Ta có $f(0) = 0$, nên $q = 0$. Kích thước không bao giờ giảm, và $Z_n \to \infty$ hầu chắc chắn.
2. Xác suất đó là $q^{10} = 0.8797^{10} = 0.278$.
3. Với $p_0 = 0$, xích phải có khả năng rời khỏi $k$, và điều này cần $p_1 < 1$. Với $p_0 > 0$, điều đó luôn đúng.
:::

::: answer chk:brp-critical
1. Xác suất vào khoảng $\frac{2}{0.5 \cdot 200} = 0.02$, và khi đó kích thước trung bình vào khoảng 50.
2. Khai triển $f_n$: $\mathbb{P}(Z_n = k \mid Z_n > 0) = \frac{1}{n+1} \big( \frac{n}{n+1} \big)^{k-1}$ với $k \ge 1$, một phân phối hình học.
3. Xác suất đó là $1 - (1 - \mathbb{P}(Z_n > 0))^n \to 1 - e^{-2/\sigma^2}$.
:::

::: answer chk:brp-martingale
1. Ta có $\hat p_2 = 1$. Mỗi cá thể trên xương sống có đúng hai con, và anh chị em của cá thể kế tiếp khởi đầu một dòng bình thường.
2. Cho $B < \infty$: các số $X_j$ tăng nhiều nhất như $e^{cj}$ với $c < \log m$, điều chỉ có thể xảy ra khi $\log m > 0$. Bước cuối cùng lại dùng $m > 1$.
3. Ta có $W_n = Z_n \to 0$ hầu chắc chắn dưới $\mathbb{P}$, nên $\mathbb{E}[W] = 0$ và $\liminf_n Z_n = \infty$ hầu chắc chắn dưới $\mathbb{Q}$. Cây có xương sống tăng ra vô cùng.
:::

::: answer chk:brp-progeny
1. Biến cố $S_3 = 2$ chiếm 6 trong 27 kết cục, nên $\mathbb{P}(N = 3) = \frac13 \cdot \frac{6}{27} = \frac{2}{27}$. Hai cây đó là đường đi, với $p_1^2 p_0 = \frac{1}{27}$, và cá thể gốc với hai con, với $p_2 p_0^2 = \frac{1}{27}$.
2. Các tổng $h_0, \ldots, h_4$ là $0, -1, 1, 0, -1$. Giá trị nhỏ nhất đầu tiên ở tại $r = 1$, và phép dịch là $(2, -1, -1, 0, -1)$.
3. Biến cố $N = n$ chỉ phụ thuộc vào $\xi_1, \ldots, \xi_n$. Với $m > 1$, các xác suất có tổng $q < 1$.
:::

::: answer chk:brp-multitype
1. Không: $M$ có các hàng $(0, 1)$ và $(1, 0)$, và các lũy thừa của nó luân phiên. Cứ cách một thế hệ, ta có một quá trình tới hạn với 0 hoặc 2 con, nên dòng tuyệt chủng.
2. Ta có $q_1 < q_2$. Các số con có phân phối Poisson, và loại 1 có trung bình lớn hơn đối với mỗi loại con. Vậy $f_1(s) < f_2(s)$ với $s \ne (1, 1)$, và tại $s = q$ điều này là $q_1 < q_2$.
3. Trong kết luận $q_i \le 1 - \varepsilon u_i < 1$, điều cần cho mọi $i$.
:::

::: answer chk:brp-epidemics
1. Có. Hiệu là $0.0008$, nhỏ hơn cận rất nhiều.
2. Xác suất là $1 - q^3 = 1 - 0.2032^3 = 0.992$.
3. Khi đó cận là hằng số $R_0 + R_0^2$, không tiến tới $0$.
:::

## Bài tập

::: solution exr:brp-one-quarter
Phương trình $f(s) = \frac14 + \frac34 s^2 = s$ có các nghiệm $\frac13$ và $1$, nên $q = \frac13$. Các phép lặp là $f_1(0) = \frac14$, $f_2(0) = \frac14 + \frac{3}{64} = \frac{19}{64} = 0.2969$ và $f_3(0) = \frac14 + \frac34 \big( \frac{19}{64} \big)^2 = 0.3161$.
:::

::: solution exr:brp-moments
Khi biết $Z_n$, biến $Z_{n+1}$ có trung bình $m Z_n$ và phương sai $\sigma^2 Z_n$. Do đó $\operatorname{Var}(Z_{n+1}) = \mathbb{E}[\sigma^2 Z_n] + \operatorname{Var}(m Z_n)$. Với $Z_0 = 1$, nghiệm là $\operatorname{Var}(Z_n) = \sigma^2 m^{n-1} (1 + m + \cdots + m^{n-1})$. Với phân phối Lotka và $n = 10$, trung bình là $3.88$, phương sai là $170.8$ và độ lệch chuẩn là $13.1$. Phần lớn các dòng đã tuyệt chủng, và trung bình đến từ số ít dòng lớn: khi biết $Z_{10} > 0$, nó bằng $3.88/0.1535 = 25.3$.
:::

::: solution exr:brp-lotka-mean
Có 9999 bé trai với tổng cộng $\sum_k k \cdot (\text{số bé trai có } k \text{ con trai}) = 11450$ con trai, nên trung bình là $11450/9999 = 1.1451$. Một người con trai ngẫu nhiên thuộc về một gia đình có $k$ con trai với xác suất $\hat p_k$. Vậy trung bình cậu có $\sum_k (k - 1) \hat p_k = \mathbb{E}[\xi^2]/m - 1 = 2.37$ anh em trai.
:::

::: solution exr:brp-gf-criticality
1. Với $s \le q$, ta có $f_n(0) \le f_n(s) \le f_n(q) = q$, và $f_n(0) \to q$. Với $q < s < 1$, hàm $f$ lồi ngặt, vì $q < 1$ và $p_1 < 1$ cho $f$ một số hạng với $k \ge 2$. Vậy $f(s) < s$ trên $(q, 1)$. Do đó $f_n(s)$ giảm tới một nghiệm của $f(x) = x$ trong $[q, s]$, tức là $q$.
2. Với $0 < s < 1$, ta có $s^K \, \mathbb{P}(1 \le Z_n \le K) \le \sum_{k \ge 1} \mathbb{P}(Z_n = k) s^k = f_n(s) - f_n(0) \to 0$.
3. Nó cho thấy tại một thời điểm cố định muộn, một kích thước vừa phải là khó xảy ra, nên $Z_n \to \infty$ theo xác suất trên biến cố sống sót. Nó không loại trừ việc một đường đi quay lại các kích thước vừa phải hết lần này đến lần khác tại những thời điểm hiếm hoi. Định lý loại trừ điều này hầu chắc chắn, nhờ tính tạm thời.
:::

::: solution exr:brp-lotka-digits
Ta tìm được $f(0.879) - 0.879 = 8.6 \cdot 10^{-5} > 0$ và $f(0.880) - 0.880 = -4.3 \cdot 10^{-5} < 0$. Hàm $f(s) - s$ lồi và bằng $0$ tại $q$ và tại $1$, nên nó dương trên $[0, q)$ và âm trên $(q, 1)$. Do đó $0.879 < q < 0.880$. Thêm một giá trị nữa, $f(0.8795) - 0.8795 = 2.1 \cdot 10^{-5} > 0$, cho $0.8795 < q < 0.880$, nên $q = 0.880$ tới ba chữ số.
:::

::: solution exr:brp-dwass-founders
*Bổ đề.* Trong $n$ phép dịch vòng, có đúng $k$ phép có các tổng riêng đạt $-k$ lần đầu tại $n$. Gọi $h_i$ là các tổng riêng, và tiếp tục bước ngẫu nhiên tới mọi số nguyên $i$ bằng $h_{i+n} = h_i - k$. Phép dịch theo $r$ là tốt đúng khi $h_{r+n-l} > h_r - k$ với $1 \le l < n$, tức là $h_{r-l} > h_r$. Các giá trị trước đó cao hơn $k, 2k, \ldots$, nên phép dịch là tốt đúng khi $h_r$ nằm dưới mọi giá trị của bước ngẫu nhiên trước $r$. Bước ngẫu nhiên đi từ $+\infty$, tiến tới $-\infty$ và đi xuống nhiều nhất 1 ở mỗi bước. Vậy với mỗi mức nguyên có đúng một vị trí $r$ như vậy, tức lần đầu tiên ở mức đó. Nếu $r$ là lần đầu tiên ở mức $a$ thì $r + n$ là lần đầu tiên ở mức $a - k$. Vậy mỗi chu kỳ gồm $n$ vị trí có đúng $k$ lần đầu tiên.

*Công thức.* Với $k$ cá thể gốc, danh sách có độ dài $k + S_j - j$ sau $j$ bước, nên $N$ là thời điểm đầu tiên mà $S_j - j = -k$. Như trong chứng minh của @prop:brp-dwass, $n$ biến cố $E_r$ có cùng xác suất, và trên biến cố $S_n - n = -k$ có đúng $k$ biến cố trong số đó xảy ra. Vậy $n \, \mathbb{P}(N = n) = k \, \mathbb{P}(S_n = n - k)$.
:::

::: solution exr:brp-borel-dual
Từ $q = e^{-m(1 - q)}$ ta được $m' e^{-m'} = m q e^{-mq} = m e^{-m}$. Theo tính lồi của $f$, $m' = m q = f'(q) < 1$. Theo @cor:brp-borel,
$$ \mathbb{P}(N = n \mid N < \infty) = \frac{(m e^{-m})^n n^{n-1}}{q m \, n!} = \frac{(m' e^{-m'})^n n^{n-1}}{m' \, n!} , $$
và đây là phân phối Borel với $m'$. Với $m = 2$, ta có $m' = 0.4064$, và trung bình là $\frac{1}{1 - m'} = 1.68$.
:::

::: solution exr:brp-vaccination
1. Các xác suất là $1 - q = 0.797$ và $1 - q^3 = 0.992$.
2. Một người đang nhiễm chỉ lây nhiễm cho những người dễ nhiễm, nên trung bình lúc đầu là $R_0 (1 - v)$. Nó nhiều nhất là 1 khi $v \ge \frac12$, và trong trường hợp tổng quát khi $v \ge 1 - \frac{1}{R_0}$.
3. Trung bình là $1.4$. Phép lặp cho phân phối Poisson cho $q = 0.489$, nên xác suất là $0.511$.
:::

::: solution exr:brp-two-schools
Trị riêng lớn nhất của $cM$ là $1.1 c$, nên dòng tuyệt chủng đúng khi $c \le \frac{1}{1.1} = 0.909$. Với $a$ thay cho $0.9$, đa thức $\lambda^2 - (a + 0.5) \lambda + 0.5 a - 0.12$ có nghiệm lớn hơn bằng 1 khi $1 - a - 0.5 + 0.5a - 0.12 = 0$, nên $a = 0.76$. Với $a \le 0.76$, giá trị tại 1 không âm và tổng các nghiệm nhiều nhất là $1.26 < 2$, nên cả hai nghiệm đều nhiều nhất là 1.
:::

::: solution exr:brp-infinite-variance
Cho $0 < s < t < 1$, và gọi $g$ là hàm trong chứng minh của @lem:brp-iterates. Định lý Taylor tại điểm $t$, với $f''$ tăng, cho $f(s) \ge f(t) + f'(t)(s - t) + \frac12 f''(s) (t - s)^2$. Cho $t \uparrow 1$: $f(s) - s \ge \frac12 f''(s) (1 - s)^2$. Vì $f(s) \ge s$, ta cũng có $\frac{1 - s}{1 - f(s)} \ge 1$, nên $g(s) \ge \frac12 f''(s)$. Đại lượng này tiến tới $\infty$ khi $s \uparrow 1$, vì $\mathbb{E}[\xi(\xi - 1)] = \infty$. Vì $g \ge 0$ và $f_j(0) \to 1$, các trung bình $\frac1n \sum_{j < n} g(f_j(0))$ tiến tới $\infty$. Đây chính là $\frac{1}{n \mathbb{P}(Z_n > 0)} - \frac1n \to \infty$. Kích thước trung bình khi biết dòng còn sống là $1/\mathbb{P}(Z_n > 0)$.
:::

::: solution exr:brp-kolmogorov-rate
Bây giờ $f'''$ bị chặn trên $[0, 1)$ bởi $\mathbb{E}[\xi(\xi-1)(\xi-2)]$. Vậy $f(s) = s + \frac{\sigma^2}{2}(1 - s)^2 + O((1 - s)^3)$ và $\frac{1 - s}{1 - f(s)} = 1 + O(1 - s)$, từ đó $g(s) = \frac{\sigma^2}{2} + O(1 - s)$. Theo định lý, $1 - f_j(0) = \mathbb{P}(Z_j > 0) = O(1/j)$ với $j \ge 1$. Do đó $\frac{1}{\mathbb{P}(Z_n > 0)} = 1 + \sum_{j < n} g(f_j(0)) = \frac{\sigma^2}{2} n + O\big( 1 + \sum_{1 \le j < n} \frac1j \big)$.
:::

::: solution exr:brp-growth-rate
*Cận trên.* Với $\varepsilon > 0$, bất đẳng thức Markov cho $\mathbb{P}(Z_n > m^n e^{\varepsilon n}) \le e^{-\varepsilon n}$. Tổng theo $n$ là hữu hạn, nên theo bổ đề Borel-Cantelli thứ nhất, $\limsup_n \frac1n \log Z_n \le \log m + \varepsilon$.

*Cận dưới.* Đặt $m_K = \mathbb{E}[\min(\xi, K)]$, đại lượng tiến tới $m$, và lấy $K$ với $m_K > 1$. Quá trình bị cắt cụt có số con bị chặn. Theo @thm:brp-kesten-stigum, nó tăng như một bội dương của $m_K^n$, trừ khi xảy ra tuyệt chủng, với xác suất tuyệt chủng $q_K < 1$. Nếu thế hệ $j$ có $k$ thành viên thì $k$ dòng bị cắt cụt của họ độc lập, và mỗi dòng là một phần của dòng thật. Vậy khi biết $Z_j = k$, biến cố $A = \{\liminf_n \frac1n \log Z_n < \log m_K\}$ có xác suất nhiều nhất $q_K^k$. Do đó $\mathbb{P}(A \cap \{Z_n \to \infty\}) \le \mathbb{P}(A, Z_j \ge k) + \mathbb{P}(Z_j < k, Z_n \to \infty) \le q_K^k + \mathbb{P}(Z_j < k, Z_n \to \infty)$. Cho $j \to \infty$ rồi $k \to \infty$: xác suất bằng $0$. Bây giờ cho $K \to \infty$.
:::

::: solution exr:brp-general-epidemic
Ta có $p_k = \int_0^\infty e^{-x} e^{-R_0 x} \frac{(R_0 x)^k}{k!} \, dx = \frac{1}{1 + R_0} \big( \frac{R_0}{1 + R_0} \big)^k$, một phân phối hình học với trung bình $R_0$ và $f(s) = \frac{1}{1 + R_0 (1 - s)}$. Các nghiệm của $f(s) = s$ là $1$ và $\frac{1}{R_0}$. Vậy quá trình sống sót với xác suất $1 - \frac{1}{R_0}$ khi $R_0 > 1$. Với $R_0 = 2$, xác suất này là $0.5$, so với $0.797$. Trong dịch bệnh này, người đầu tiên không lây nhiễm cho ai với xác suất $\frac13$, so với $e^{-2} = 0.135$. Số $R_0$ chỉ là trung bình, còn rủi ro phụ thuộc vào toàn bộ phân phối.
:::

::: solution exr:brp-progeny-gf
1. Khi biết $\xi = k$, ta có $N = 1 + N_1 + \cdots + N_k$ với các bản sao độc lập $N_i$ của $N$, và $s^N = 0$ khi $N = \infty$ và $s < 1$. Vậy $G(s) = \sum_k p_k \, s \, G(s)^k$, và trường hợp $s = 1$ suy ra nhờ tính liên tục. Gọi $G_n$ là cùng hàm đó cho số thành viên trong các thế hệ $0, \ldots, n$, trên biến cố $Z_{n+1} = 0$. Khi đó $G_{n+1} = s f(G_n)$ với $G_0 = s p_0 \ge 0$. Nếu $x = s f(x)$ với $x \in [0, 1]$ thì $G_0 = s f(0) \le x$, và quy nạp cho $G_n \le x$. Vì $G_n \uparrow G$ nên $G(s) \le x$.
2. Lấy điều kiện theo $\xi$, với $\mu = \mathbb{E}[N] = \frac{1}{1 - m}$. Nếu $V = \operatorname{Var}(N)$ hữu hạn thì $V = m V + \sigma^2 \mu^2$, nên $V = \frac{\sigma^2}{(1 - m)^3}$. Để chứng minh tính hữu hạn, gọi $V_n$ là phương sai của $Z_0 + \cdots + Z_n$. Theo cùng cách đó, $V_{n+1} \le m V_n + \sigma^2 \mu^2$ với $V_0 = 0$, nên $V_n \le \frac{\sigma^2 \mu^2}{1 - m}$ với mọi $n$. Theo định lý hội tụ đơn điệu, $\mathbb{E}[N^2] < \infty$.
:::

::: solution exr:brp-watson
1. Đặt $x = 1 - q > 0$ và $c = \mathbb{E}[\xi(\xi - 1)]$. Tiếp tục $f$ ra ngoài 1 bằng $1 + m(s - 1) + \frac12 c (s - 1)^2$, như trong chứng minh của @lem:brp-iterates. Nếu $q > 0$ thì định lý Taylor cho $q = f(1 - x) = 1 - m x + \frac12 f''(\theta) x^2 \le 1 - mx + \frac12 c x^2$. Vậy $(m - 1) x \le \frac12 c x^2$, và ta chia cho $x$. Với $q = 0$, dùng điểm $s > 0$ thay cho $q$ và cho $s \downarrow 0$: $f(0) = 0 \le 1 - m + \frac12 c$.
2. Ở đây $f''(s) = m^2 e^{-m(1 - s)} \ge m^2 e^{-m(1 - q)} = m^2 q$ với $s \ge q$. Cùng công thức đó cho $\varepsilon x \ge \frac12 m^2 q x^2$, nên
$$ \frac{2}{m^2} \le \frac{1 - q}{\varepsilon} \le \frac{2}{m^2 q} . $$
Với $s < 1$, giá trị $e^{-m(1 - s)}$ nhỏ hơn khi $m$ lớn hơn, nên $q$ giảm theo $m$. Do đó với $1 < m \le 2$, số $q$ ít nhất bằng giá trị $0.2032$ của nó tại $m = 2$. Bất đẳng thức bên phải bây giờ cho $1 - q \to 0$ khi $\varepsilon \downarrow 0$. Vậy cả hai cận đều tiến tới 2.
3. Ta có $c = \sigma^2 + m^2 - m = 2.7107$, và cận là $0.107$. Giá trị thực là $0.120$. Vậy họ đó sống sót với cơ hội khoảng một phần tám, và nghiệm 1 che giấu điều này.
:::

::: solution exr:brp-dying-lines
1. Một cây hữu hạn $t$ có xác suất $\prod_v p_{c(v)}$. Số nút là $1 + \sum_v c(v)$, nên $\prod_v q^{c(v) - 1} = q^{-1}$. Do đó xác suất của $t$ khi biết dòng tuyệt chủng, $\frac1q \prod_v p_{c(v)}$, bằng $\prod_v p_{c(v)} q^{c(v) - 1}$. Các số $p_k q^{k-1}$ tạo thành một phân phối, vì $f(q)/q = 1$, và hàm sinh của chúng là $f(qs)/q$. Vậy mọi cây hữu hạn có các xác suất của quá trình phân nhánh này, và quá trình đó tuyệt chủng hầu chắc chắn, vì các xác suất có tổng bằng 1.
2. Trung bình là $f'(q)$. Hàm lồi $f(s) - s$ bằng $0$ tại $q$ và tại $1$ và âm ở giữa, và nó lồi ngặt, nên $f'(q) < 1$. Với phân phối Lotka, $f'(q) = 0.871$.
3. Chúng trông như những gia đình có trung bình $0.871$ con trai, và có nhiều người đàn ông không có con trai hơn: $p_0/q = 0.566$ thay vì $0.498$. Từ những hồ sơ như vậy, người ta sẽ kết luận rằng mọi họ đều phải tuyệt chủng.
:::

::: solution exr:brp-compute
Phép lặp cho $q = 0.879662$. Mô phỏng với hạt giống 1 và giới hạn 1000 có 88 061 dòng tuyệt chủng, tức một tỉ lệ $0.8806$. Tỉ lệ này nên gần với $\mathbb{P}(Z_{50} = 0) = f_{50}(0) = 0.8796$, số chỉ nhỏ hơn $q$ có $0.0001$. Độ lệch chuẩn của tỉ lệ là $\sqrt{0.8796 \cdot 0.1204/10^5} = 0.0010$, và tỉ lệ cách giá trị đó một độ lệch như vậy. Chương trình đã dừng 10 247 dòng trước thế hệ 50, vì chúng vượt quá giới hạn. Mỗi dòng như vậy tuyệt chủng với xác suất nhỏ hơn $q^{1000} < 10^{-55}$, nên giới hạn không thay đổi gì.
:::

::: solution exr:brp-lean-chord
Viết $s = (1 - s) \cdot 0 + s \cdot 1$ và dùng bất đẳng thức trong định nghĩa của `ConvexOn`.

```lean
import Mathlib

theorem below_chord (f : ℝ → ℝ) (hf : ConvexOn ℝ (Set.Icc 0 1) f)
    {s : ℝ} (hs : s ∈ Set.Icc (0 : ℝ) 1) :
    f s ≤ (1 - s) * f 0 + s * f 1 := by
  have h := hf.2 (x := 0) (y := 1) (by simp) (by simp)
    (sub_nonneg.2 hs.2) hs.1 (by ring)
  simpa [smul_eq_mul] using h
```
:::
