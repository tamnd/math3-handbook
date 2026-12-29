---
title: "Lời giải"
source: content/D9-boolean-functions/08-sharp-thresholds/solutions.md
source_hash: "4892d808"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shth-opening

1. Ở đây $\mu_p(A) = p^2$, vì chỉ $x_1$ và $x_2$ có tác dụng. Vậy $p_t = \sqrt{t}$, $p_c = 2^{-1/2} = 0.7071$ và $W(0.1) = \sqrt{0.9} - \sqrt{0.1} = 0.6325$, với mỗi $n \ge 2$.
2. Tổng theo $x \in A$ không có số hạng nào, nên nó bằng $0$. Khi đó không có $p$ nào với $\mu_p(A) = t$ khi $0 < t < 1$, và $p_t$ không tồn tại. Với $A = \{0, 1\}^n$, độ đo bằng $1$ với mọi $p$, và cùng vấn đề đó xảy ra.
3. Ở đây $p_t = 1 - (1 - t)^{1/10}$. Vậy $p_c = 1 - 2^{-1/10} = 0.06697$, $p_{0.1} = 0.01048$ và $p_{0.9} = 0.20567$. Khi đó $W(0.1)/p_c = 2.915$, nhỏ hơn giới hạn $\ln 9/\ln 2 = 3.170$ một chút.
:::

::: answer chk:shth-basis

1. Ở đây $\sigma = \sqrt{3}/4$, và $\varphi(x_1) = (x_1 - p)/\sigma$ cho $x_1 = p + \sigma \varphi(x_1)$. Vậy $a = \frac{1}{4}$ và $b = \sqrt{3}/4$.
2. Tọa độ $1$ là tọa độ then chốt khi và chỉ khi $x_2 = 0$. Vậy $\operatorname{Inf}_1^{(p)}[A] = 1 - p$, và do tính đối xứng, $\mathbf{I}^{(p)}[A] = 2(1 - p)$. Đây là đạo hàm của $\mu_p(A) = 2p - p^2$.
3. Với $p = 0$, mọi khối lượng nằm trên điểm $0$, nên $\mathbb{E}_{\mu_0}[f^2] = f(0)^2$. Một hàm $f \ne 0$ với $f(0) = 0$ có chuẩn $0$. Chứng minh dùng $0 < p < 1$ để có $\sigma > 0$, sao cho $\varphi$ được xác định, và để có $\mathbb{E}[X_i^2] = p(1 - p)/\sigma^2 = 1$.
:::

::: answer chk:shth-russo

1. Tọa độ $1$ là tọa độ then chốt khi điều kiện $x_2 = x_3 = 1$ không xảy ra, nên $\operatorname{Inf}_1^{(p)} = 1 - p^2$. Tọa độ $2$ là tọa độ then chốt khi $x_1 = 0$ và $x_3 = 1$, nên $\operatorname{Inf}_2^{(p)} = p(1 - p)$, và điều tương tự đúng với $3$. Tổng là $1 + 2p - 3p^2$. Ngoài ra $\mu_p(A) = p + (1 - p) p^2 = p + p^2 - p^3$, và đạo hàm của nó là $1 + 2p - 3p^2$.
2. Trong Phần 2: $x^{i \to 0} \le x^{i \to 1}$, nên từ $x^{i \to 0} \in A$ ta được $x^{i \to 1} \in A$. Do đó $1_A(x^{i \to 1}) - 1_A(x^{i \to 0})$ không bao giờ bằng $-1$.
3. Cận theo tỉ số cược với $\varepsilon = 0.1$ cho $p_{0.9}/(1 - p_{0.9}) \le 9 \cdot (0.01/0.99) = \frac{1}{11}$. Vậy $p_{0.9} \le \frac{1}{12} = 0.0833$. Tương tự, $p_{0.1} \ge \frac{1}{892}$.
:::

::: answer chk:shth-kkl

1. Ở đây $L = \ln 2$ và $K = \ln(10^6)/(40 \ln 2) = 0.498$. Phần 1 cho $\frac{1}{4} \mathbf{I} \ge 0.498 \cdot \frac{1}{4}$, nên $\mathbf{I} \ge 0.498$. Bất đẳng thức Poincaré cho $\mathbf{I} \ge 1$, tốt hơn. Định lý chỉ cho nhiều hơn bất đẳng thức Poincaré khi $K > 1$, nghĩa là khi $n > 2^{40}$.
2. Trong Bước 2, thông qua @lem:shth-equal, bổ đề cho $\delta_i = I/n$. Nếu không có nó, Bước 2 cho cận $\sigma^2 \sum_i \delta_i^{3/2} \le \sigma^2 I \, (\max_i \delta_i)^{1/2}$. Khi đó lập luận chỉ ra rằng có một tọa độ có độ ảnh hưởng lớn, chứ không chỉ ra rằng $I$ lớn.
3. Vế trái dần tới $\frac{1}{2} \ln 2 = 0.347$, như ở đầu @sec:shth-kkl. Ở vế phải, $\mu(1 - \mu) = \frac{1}{4}$ và $p_c \approx \ln 2/n$, nên $L/\ln n \to 1$, và vế phải dần tới $\frac{1}{160} = 0.00625$. Bất đẳng thức đúng, và hai vế chênh nhau nhiều.
:::

::: answer chk:shth-friedgut-kalai

1. Ở đây $\lambda_c = \frac{1}{2}$, và cận là $320 \ln 10 \cdot \frac{1}{2} \ln 2/\ln(10^9) = 12.3$. Mỗi cửa sổ đều nhiều nhất là $1$, nên cận này không nói gì với giá trị $n$ này.
2. Trong trường hợp này, $p_c < \delta \Lambda < \delta \ln(1/\varepsilon)$, nên $\delta \ln(1/\varepsilon)/p_c > 1$ và $k \ge 2$. @lem:shth-union cần một số nguyên $k \ge 1$. Số $kq$ có thể lớn hơn $1$, và $\mu_p$ chỉ được xác định với $p \le 1$, nên bổ đề dùng $\min(1, kq)$.
3. Với hàm đa số, $\bar{x} \notin A$ nghĩa là $\bar{x}$ có nhiều nhất một số $1$, nghĩa là $x$ có ít nhất hai số $1$. Vậy $A^* = A$. Với $A = \{x_1 = x_2 = 1\}$, $\bar{x} \notin A$ nghĩa là điều kiện $x_1 = x_2 = 0$ không xảy ra. Vậy $A^* = \{ x : x_1 = 1 \text{ hoặc } x_2 = 1 \}$.
:::

::: answer chk:shth-coarse

1. Với $n = 100$, $c_{1/2}^3 = 6 \ln 2 = 4.159$ và $c_{1/2} = 1.6081$. Vậy $p_c \ge 0.016081 \, (1 + 4.159 \cdot 10^{-6})^{-1/3}$, và $p_c(T_{100}) \ge 0.016081$ chính xác đến năm chữ số có nghĩa.
2. Chứng minh dùng $p_{1 - \varepsilon} \le p_c + W \le (1 + 1/\gamma) W$, và điều này cần $W \ge \gamma p_c$. Với $\lambda_c$, bổ đề sai. Hàm AND của $n$ bit có $W(\varepsilon)/\lambda_c$ bị chặn dưới, theo @rem:shth-d4. Nhưng trong cửa sổ, $p \, \mathbf{I}^{(p)} = n p^n = n \mu_p \ge n \varepsilon$, và số này dần tới $\infty$.
3. Lấy một số hạng $x_{uv} \wedge x_{uw}$ cho mỗi đỉnh $u$ và mỗi cặp $\{v, w\}$ các đỉnh khác. Một đồ thị thỏa mãn công thức này khi và chỉ khi có một đỉnh $u$ có hai đỉnh kề.
:::

::: answer chk:shth-known

1. Chu trình Hamilton có $p_c \sim \ln n/n$ (@prop:gnp-hamilton). Vậy $\ln(1/p_c)/\ln N \to \frac{1}{2}$, và định lý chỉ cho một cận hằng số cho $W(\varepsilon)/p_c$. D4 phát biểu giới hạn này mà không chứng minh, và giới hạn đó cho một ngưỡng sắc.
2. Tọa độ $x_1$ được giữ nguyên với xác suất $\rho$ và được lấy mới trong trường hợp ngược lại, nên $T_\rho F = \rho x_1 + (1 - \rho) p$. Ngoài ra $\lVert F \rVert_2 = \sqrt{p}$, vì $F^2 = F$. Trên $x_1 = 1$, $T_\rho F \ge \rho$. Vậy $\lVert T_\rho F \rVert_4 \ge p^{1/4} \rho > p^{1/4} p^{1/4} = \sqrt{p}$.
3. Theo @pit:shth-normalization, tổng độ ảnh hưởng của O'Donnell là $4p(1 - p) \mathbf{I}^{(p)}[A]$, gấp đôi đại lượng của Liu và Meng. Vậy điều kiện trở thành $\mathbf{I}[f^{(p)}] \le 2K$.
:::

## Bài tập

::: solution exr:shth-and
Ở đây $\mu_p(A) = p^n$, với đạo hàm $n p^{n - 1}$. Tọa độ $i$ là tọa độ then chốt khi và chỉ khi $n - 1$ bit còn lại bằng $1$, nên $\operatorname{Inf}_i^{(p)} = p^{n - 1}$, và tổng là $n p^{n - 1}$. Tiếp theo, $p_t = t^{1/n}$, $p_c = 2^{-1/n} \ge \frac{1}{2}$ và $\lambda_c = 1 - 2^{-1/n}$. Ngoài ra $W(\varepsilon) = (1 - \varepsilon)^{1/n} - \varepsilon^{1/n}$. Với $a^{1/n} = 1 + (\ln a)/n + O(1/n^2)$, $n W(\varepsilon) \to \ln((1 - \varepsilon)/\varepsilon)$ và $n \lambda_c \to \ln 2$. Chia hai giới hạn cho nhau.
:::

::: solution exr:shth-dictator
Ở đây $1_A = x_1 = p + \sigma \varphi(x_1)$. Vậy $\hat{f}(\emptyset) = p$, $\hat{f}(\{1\}) = \sigma$, và các hệ số khác bằng $0$. Tọa độ $1$ là tọa độ then chốt tại mọi điểm, và không tọa độ nào khác là tọa độ then chốt. Vậy $\operatorname{Inf}_1^{(p)} = 1$, $\operatorname{Inf}_i^{(p)} = 0$ với $i \ne 1$, và $\sum_{S \ni 1} \hat{f}(S)^2 = \sigma^2$, như hệ quả nói. Cuối cùng, $\mu = p$ và $\mu' = 1$, nên $p(1 - p) \mu' = p(1 - p) = \mu(1 - \mu)$.
:::

::: solution exr:shth-phi
Ở đây $\sigma = \sqrt{3}/4$ và $x_i = \frac{1}{4} + \sigma \varphi(x_i)$. Vậy
$$ x_1 x_2 = \tfrac{1}{16} + \tfrac{\sqrt{3}}{16} \varphi_{\{1\}} + \tfrac{\sqrt{3}}{16} \varphi_{\{2\}} + \tfrac{3}{16} \varphi_{\{1, 2\}} . $$
Tổng các bình phương là $(1 + 3 + 3 + 9)/256 = \frac{1}{16}$. Ngoài ra $\mathbb{E}[(x_1 x_2)^2] = \Pr[x_1 = x_2 = 1] = \frac{1}{16}$.
:::

::: solution exr:shth-or-coefficients
Ở đây $f = 1 - \prod_i (1 - x_i) = 1 - \prod_i ((1 - p) - \sigma \varphi(x_i))$. Khai triển tích. Khi đó $\hat{f}(\emptyset) = 1 - (1 - p)^n$, và với $S \ne \emptyset$
$$ \hat{f}(S) = (-1)^{\lvert S \rvert + 1} \sigma^{\lvert S \rvert} (1 - p)^{n - \lvert S \rvert} . $$
Cố định $i$ và viết $\lvert S \rvert = j + 1$, trong đó $j$ đếm các phần tử khác của $S$. Khi đó
$$ \begin{aligned} \sum_{S \ni i} \hat{f}(S)^2 &= \sigma^2 \sum_{j = 0}^{n - 1} \binom{n - 1}{j} \sigma^{2j} (1 - p)^{2(n - 1 - j)} \\ &= \sigma^2 \big( \sigma^2 + (1 - p)^2 \big)^{n - 1} . \end{aligned} $$
Vì $\sigma^2 + (1 - p)^2 = (1 - p)(p + 1 - p) = 1 - p$, số này bằng $\sigma^2 (1 - p)^{n - 1}$. Tọa độ $i$ là tọa độ then chốt khi và chỉ khi mọi bit khác bằng $0$, nên $\operatorname{Inf}_i^{(p)} = (1 - p)^{n - 1}$, như hệ quả nói.
:::

::: solution exr:shth-signed
Với một bit, $\frac{d}{dp} \big( p^b (1 - p)^{1 - b} \big) = \frac{b - p}{p(1 - p)} \, p^b (1 - p)^{1 - b}$, với $b = 0$ và với $b = 1$. Theo quy tắc đạo hàm của tích,
$$ \begin{aligned} \frac{d}{dp} \mu_p(A) &= \sum_{x} f(x) \, \mu_p(x) \sum_{i = 1}^n \frac{x_i - p}{\sigma^2} \\ &= \sum_{i = 1}^n \frac{\mathbb{E}[f \cdot \sigma \varphi(x_i)]}{\sigma^2} = \frac{1}{\sigma} \sum_{i = 1}^n \hat{f}(\{i\}) . \end{aligned} $$
Với hàm OR loại trừ, $\mathbb{E}[f (x_1 - p)] = p(1 - p)(1 - p) - (1 - p) p \, p = \sigma^2 (1 - 2p)$, từ các điểm $10$ và $01$. Vậy $\hat{f}(\{1\}) = \sigma(1 - 2p)$, điều tương tự đúng với $\{2\}$, và công thức cho $2 - 4p$. Đây là đạo hàm của $2p(1 - p)$.
:::

::: solution exr:shth-union
Với hàm OR, $1 - \mu_r = (1 - r)^n = (1 - q)^{kn} = (1 - \mu_q)^k$. Với $A = \{x_1 = x_2 = 1\}$, $k = 2$ và $q = \frac{1}{2}$, ta được $r = \frac{3}{4}$. Khi đó $1 - \mu_r = 1 - \frac{9}{16} = \frac{7}{16}$, và $(1 - \mu_q)^2 = \frac{9}{16}$.
:::

::: solution exr:shth-transitive
1. Cho $\{a, b\}$ và $\{c, d\}$ là hai cặp. Có một hoán vị $\pi$ của các đỉnh với $\pi(a) = c$ và $\pi(b) = d$, vì $a \ne b$ và $c \ne d$. Hoán vị này biến cặp thứ nhất thành cặp thứ hai.
2. Một phép quay giữ nguyên $v - u \bmod n$, nên nó giữ nguyên khoảng cách $d = \min(\lvert u - v \rvert, n - \lvert u - v \rvert)$ của cặp $\{u, v\}$, với $1 \le d \le \lfloor n/2 \rfloor$. Ngược lại, một cặp có khoảng cách $d$ là $\{u, u + d\}$ với một $u$ nào đó, và phép quay đi $-u$ vị trí biến nó thành $\{0, d\}$. Vậy các quỹ đạo là $\lfloor n/2 \rfloor$ giá trị của $d$. Nhóm này bắc cầu trên các cặp khi và chỉ khi $n = 2$ hoặc $n = 3$.
3. $N = n(n - 1)/2 < n^2/2$. Ngoài ra $n(n - 1)/2 \ge n^2/4$ khi và chỉ khi $2(n - 1) \ge n$, nghĩa là $n \ge 2$. Vậy $2 \ln n - \ln 4 \le \ln N < 2 \ln n$, và $\ln N/\ln n \to 2$.
:::

::: solution exr:shth-no-symmetry
Ở đây $\mu = p^k$. Tọa độ $i \le k$ là tọa độ then chốt khi và chỉ khi $k - 1$ bit còn lại trong $k$ bit đầu tiên bằng $1$, và tọa độ $i > k$ không bao giờ là tọa độ then chốt. Vậy $\mathbf{I}^{(p)} = k p^{k - 1}$ và $p(1 - p) \mathbf{I}^{(p)} = k(1 - p) p^k$. Thương của số này với $\mu(1 - \mu) = p^k(1 - p^k)$ là
$$ \frac{k(1 - p)}{1 - p^k} = \frac{k}{1 + p + \dots + p^{k - 1}} \le k . $$
Thương này không phụ thuộc vào $n$, trong khi @eq:shth-kkl đòi hỏi ít nhất $\ln n/(40 L)$. Vậy bất đẳng thức sai với $n > (1/\lambda)^{40k}$. Với $k < n$, các độ ảnh hưởng $p^{k - 1}$ và $0$ khác nhau, nên theo @lem:shth-equal, tập này không bắc cầu. Chứng minh không còn đúng ở Bước 2, nơi @lem:shth-equal cho $\delta_i = I/n$. Với $k$ cố định, $\mu_p = p^k$ không phụ thuộc vào $n$. Vậy $p_t = t^{1/k}$, và $W(\varepsilon)/\lambda_c$ là một hằng số dương. Ngưỡng là thô.
:::

::: solution exr:shth-tribes
1. Phương trình $1 - (1 - p_t^w)^s = t$ cho $p_t^w = 1 - (1 - t)^{1/s}$. Với $L_t = \ln(1/(1 - t))$, $s(1 - e^{-L_t/s}) \to L_t$, vì $(1 - e^{-u})/u \to 1$ khi $u \to 0$. Vậy $s \, p_t^w \to L_t$, và
$$ \frac{p_t}{p_c} = \Big( \frac{s \, p_t^w}{s \, p_c^w} \Big)^{1/w} \to \Big( \frac{L_t}{\ln 2} \Big)^{1/w} = \big( \log_2(1/(1 - t)) \big)^{1/w} . $$
Lấy $t = 0.9$ và $t = 0.1$ rồi trừ. Các giới hạn là $3.1699$, $1.4327$ và $0.9584$ với $w = 1$, $2$ và $3$.
2. Một tọa độ là tọa độ then chốt khi và chỉ khi $w - 1$ bit còn lại trong khối của nó là các số một và không khối nào khác đầy. Vậy $\mu'(p) = w s \, p^{w - 1} (1 - p^w)^{s - 1}$. Tại $p_c$, $p_c^w = 1 - 2^{-1/s}$ và $(1 - p_c^w)^{s - 1} = 2^{1/s}/2$, nên
$$ \mu'(p_c) = \frac{w s \, (1 - 2^{-1/s}) \, 2^{1/s}}{2 p_c} = \frac{w \, s (2^{1/s} - 1)}{2 p_c} . $$
Ở đây $s(2^{1/s} - 1) \to \ln 2$. Theo phần 1, $s \, p_c^w \to \ln 2$, nên $w \ln(1/p_c) - \ln s \to -\ln \ln 2$. Với $\ln n = \ln w + \ln s$, điều này cho $\ln(1/p_c)/\ln n \to 1/w$. Vậy $p_c \ln(1/p_c) \, \mu'(p_c)/\ln n \to \frac{w \ln 2}{2} \cdot \frac{1}{w} = \frac{1}{2} \ln 2$.
:::

::: solution exr:shth-runs
Với $n \ge 2$, $r \le n$, nên điểm $1$ thuộc $A$ và điểm $0$ không thuộc $A$, và $A$ là một tập trên không tầm thường. Tập $A$ là hợp của $n$ biến cố “$r$ số một bắt đầu từ vị trí $j$”. Mỗi biến cố có xác suất $4^{-r}$ tại $p = \frac{1}{4}$, và $4^{-r} \le 4^{-\log_2 n} = n^{-2}$. Vậy $\mu_{1/4}(A) \le 1/n < \frac{1}{2}$ với $n \ge 3$. Vì $\mu_p$ tăng ngặt, $p_c > \frac{1}{4}$.

Lấy $b = \lfloor n/r \rfloor$ khối rời nhau, mỗi khối gồm $r$ vị trí liên tiếp. Các biến cố “khối toàn số một” độc lập, nên $1 - \mu_{3/4}(A) \le (1 - (3/4)^r)^b \le \exp(-b (3/4)^r)$. Vì $r < \log_2 n + 1$, $(3/4)^r > \frac{3}{4} n^{-0.416}$. Ngoài ra $b > n/r - 1$. Vậy $b (3/4)^r \to \infty$, và $\mu_{3/4}(A) > \frac{1}{2}$ với $n$ lớn. Khi đó $p_c < \frac{3}{4}$ và $\lambda_c > \frac{1}{4}$. Các phép quay giữ nguyên $A$ và đưa một vị trí bất kỳ đến một vị trí bất kỳ khác, nên $A$ là bắc cầu. Vì $\ln(1/\lambda_c) < \ln 4 = o(\ln n)$, @cor:shth-sharp cho một ngưỡng sắc.
:::

::: solution exr:shth-hamilton-six
Chương trình lấy mỗi $x < 2^{15}$ làm một tập cạnh, thử mọi thứ tự của các đỉnh để tìm một chu trình Hamilton, và đếm theo $\lvert x \rvert$. Phép thử `TestHamiltonSix` trong `examples/D9/threshold` làm việc này. Với $6$ đến $15$ cạnh, các số đếm là
$$ 60, \ 540, \ 1890, \ 3070, \ 2607, \ 1335, \ 455, \ 105, \ 15, \ 1 , $$
với tổng $10078$, và không có đồ thị nào dưới $6$ cạnh. Một đồ thị có $6$ cạnh và một chu trình Hamilton chính là chu trình đó. Có $6!/(6 \cdot 2) = 60$ chu trình, vì mỗi chu trình có $6$ điểm xuất phát và $2$ hướng. Trên $5$ đỉnh có $4!/2 = 12$ chu trình. Khi đó $\mu_p = \sum_k c_k p^k (1 - p)^{15 - k}$, và một phép tìm nghiệm cho $p_c = 0.5756$, $p_{0.1} = 0.3846$ và $p_{0.9} = 0.7543$. Vậy $W(0.1) = 0.3697$ và $\lambda_c = 0.4244$.
:::

::: solution exr:shth-triangle-second
1. Cho $Y_U$ là hàm chỉ thị của biến cố bộ ba $U$ là một tam giác. Khi đó $\mathbb{E} X = M p^3$ và $\mathbb{E}[X^2] = \sum_{U, U'} \Pr[Y_U = Y_{U'} = 1]$. Các cặp với $U = U'$ cho $\mathbb{E} X$. Các cặp có chung hai đỉnh thì có chung một cạnh và cần $5$ cạnh; có $M \cdot 3 (n - 3)$ cặp như vậy. Các cặp có chung nhiều nhất một đỉnh cần $6$ cạnh, và có nhiều nhất $M^2$ cặp như vậy. Điều này cho cận cần tìm.
2. Tại $p = c/n$, $\mathbb{E} X = \binom{n}{3} c^3/n^3 \to a$, và $3M(n - 3) p^5 \le n^4 c^5/(2 n^5) \to 0$. Vậy
$$ \liminf \mu_{c/n}(T_n) \ge \lim \frac{(\mathbb{E} X)^2}{\mathbb{E} X + 3M(n - 3) p^5 + (\mathbb{E} X)^2} = \frac{a^2}{a + a^2} = \frac{a}{1 + a} . $$
3. Cho $c > b = (6\varepsilon/(1 - \varepsilon))^{1/3}$. Khi đó $a/(1 + a) > \varepsilon$, nên $\mu_{c/n} > \varepsilon$ và $n p_\varepsilon \le c$ với $n$ lớn. Vậy $\limsup n p_\varepsilon \le b$. Phần 1 của @prop:shth-triangle cho $\liminf n p_{1 - \varepsilon} \ge c_{1 - \varepsilon} = (6 \ln(1/\varepsilon))^{1/3}$. Trừ hai cận. Với $\varepsilon = 0.1$, cận là $2.3995 - 0.8736 = 1.5259$. Trường hợp $a > 1$, nghĩa là $c > 6^{1/3} = 1.8171$, cho $\limsup n p_c \le 1.8171$. Vậy $p_c \to 0$, $\lambda_c = p_c$ với $n$ lớn, và $\liminf W(0.1)/\lambda_c \ge 1.5259/1.8171 = 0.840 > 0$.
:::

::: solution exr:shth-isoperimetric
Theo @thm:shth-margulis-russo, $\frac{d}{dp} \mu_p(A) = \mathbf{I}^{(p)}[A]$. Vì $\ln p < 0$, khẳng định là $p \ln(1/p) \, \mathbf{I}^{(p)}[A] \ge h(\mu)$, với $h(u) = u \ln(1/u)$ và $h(0) = 0$. Ta chứng minh điều này bằng quy nạp theo $n$.

1. Với $n = 0$, $A$ rỗng hoặc là toàn bộ hình lập phương, $\mathbf{I}^{(p)} = 0$, và $h(0) = h(1) = 0$.
2. Cho $A_b = \{ y : (y, b) \in A \}$ với $b = 0, 1$. Chúng là các tập trên, và $A_0 \subseteq A_1$ vì $(y, 0) \le (y, 1)$. Khi đó $\mu = (1 - p) a + p b = m$. Với $i < n$, $\operatorname{Inf}_i^{(p)}[A] = (1 - p) \operatorname{Inf}_i^{(p)}[A_0] + p \operatorname{Inf}_i^{(p)}[A_1]$. Tọa độ $n$ là tọa độ then chốt tại $(y, \cdot)$ khi và chỉ khi $y \in A_1 \setminus A_0$, nên $\operatorname{Inf}_n^{(p)}[A] = b - a$. Với giả thiết quy nạp cho $A_0$ và $A_1$,
$$ p \ln(1/p) \, \mathbf{I}^{(p)}[A] \ge (1 - p) h(a) + p \, h(b) + p (b - a) \ln(1/p) . $$
Vế phải trừ $h(m)$ bằng $D(a)$.
3. Tại $a = b$, $m = b$ và $D(b) = b \ln b \, (1 - (1 - p) - p) = 0$. Tại $a = 0$, $m = pb$ và $D(0) = pb \ln(pb) - pb \ln b - pb \ln p = 0$. Trên $(0, b]$,
$$ \begin{aligned} D''(a) &= \frac{(1 - p)^2}{m} - \frac{1 - p}{a} = \frac{(1 - p)((1 - p) a - m)}{m a} \\ &= -\frac{p (1 - p) b}{m a} \le 0 . \end{aligned} $$
Hàm $D$ liên tục trên $[0, b]$ và lõm, và nó bằng $0$ tại cả hai đầu mút. Vậy $D \ge 0$ trên $[0, b]$. Nếu $b = 0$, thì $a = 0$ và $D(0) = 0$.
4. Với $\lvert S \rvert = k$, $\mu = p^k$ và $\mathbf{I}^{(p)} = k p^{k - 1}$. Cả hai vế đều bằng $k p^k$.
:::

::: solution exr:shth-compare
Cho $\psi(p) = \ln \mu_p/\ln p$, hàm này được xác định vì từ $1 \in A$ ta được $\mu_p > 0$. Khi đó
$$ \psi'(p) = \frac{p \, \mu' \ln p - \mu \ln \mu}{p \, \mu \, (\ln p)^2} \le 0 , $$
vì $p \mu' \ge \mu \ln \mu/\ln p$ và $\ln p < 0$. Vậy $\psi(p) \ge \psi(q)$, nghĩa là $\ln \mu_p \le (\ln p/\ln q) \ln \mu_q$, và đó là khẳng định cần chứng minh.

Với $p = q^2$, số mũ bằng $2$, nên $\mu_{q^2}(A) \le \mu_q(A)^2$. Với $A = \{ x : x_i = 1 \text{ với } i \in S \}$, cả hai vế đều bằng $q^{2 \lvert S \rvert}$. Vì $\psi$ không tăng, dấu bằng xảy ra khi và chỉ khi $\psi$ là hằng số trên $[p, q]$, nghĩa là khi $\mu_t = t^c$ với một hằng số $c$ và mọi $t$ ở đó. Một đa thức chỉ có thể làm được điều này nếu $c = k$ là một số nguyên $\ge 0$, và khi đó $\mu_t = t^k$ với mọi $t$. Khi $t \to 0$, lũy thừa thấp nhất cho thấy $A$ có đúng một điểm có $k$ số một và không có điểm nào có ít số một hơn. Cho $S$ là tập các số một của điểm này. Khi đó $A$ chứa tập trên $\{ x : x_i = 1 \text{ với } i \in S \}$, tập này đã có độ đo $t^k$, nên hai tập bằng nhau. Vậy các tập này là những trường hợp duy nhất có dấu bằng.
:::

::: solution exr:shth-lean
Hàm này là hàm afin theo $p$. Viết lại nó, rồi dùng đạo hàm của hàm đồng nhất.

```lean
theorem russo_two_bits (a b c d q p : ℝ) :
    HasDerivAt (fun p => mu2 a b c d p q) ((1 - q) * (b - a) + q * (d - c)) p := by
  have h : (fun p => mu2 a b c d p q) =
      fun p => ((1 - q) * (b - a) + q * (d - c)) * p + ((1 - q) * a + q * c) := by
    funext p
    unfold mu2
    ring
  rw [h]
  simpa using
    ((hasDerivAt_id p).const_mul ((1 - q) * (b - a) + q * (d - c))).add_const
      ((1 - q) * a + q * c)
```

Đạo hàm là $(1 - q)(b - a) + q(d - c)$. Đây là $\Pr[x^{1 \to 1} \in A] - \Pr[x^{1 \to 0} \in A]$ của @thm:shth-margulis-russo, cho hàm có bốn giá trị này.
:::
