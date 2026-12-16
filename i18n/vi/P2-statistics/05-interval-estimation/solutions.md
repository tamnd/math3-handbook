---
title: Lời giải
source: content/P2-statistics/05-interval-estimation/solutions.md
source_hash: "d8c96468"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cint-meaning
1. Mười biến cố độc lập, nên xác suất là $0.9^{10} \approx 0.349$.
2. $\alpha^{1/5} = 0.01^{0.2} = 0.398$, nên khoảng là $[4.7, \frac{4.7}{0.398}] = [4.7, 11.81]$. Mức cao hơn cho khoảng dài hơn.
3. Hệ số tin cậy là $\inf_\theta \gamma(\theta) = 0.93$. Khoảng này không phải là một khoảng 95 phần trăm, vì độ phủ của nó dưới 0.95 khi $\theta \ge 1$.
:::

::: answer chk:cint-pivots
1. $t_{15, 0.025} = 2.131$ và $\frac{s}{\sqrt n} = 0.6$, nên khoảng là $20.3 \pm 1.279 = [19.02, 21.58]$.
2. $\frac{\bar X_n - \mu}{S_n} = \frac{1}{\sqrt n} \cdot \frac{\bar X_n - \mu}{S_n / \sqrt n}$ có phân phối của $\frac{T}{\sqrt n}$ với $T \sim t_{n-1}$, và phân phối này không phụ thuộc vào $\mu$ hay $\sigma$. Phân phối của $\bar X_n - \mu$ là $\mathcal N(0, \frac{\sigma^2}{n})$, phụ thuộc vào $\sigma$.
3. $s^2 = 1.513$, nên cận là $\frac{9 \cdot 1.513}{4.168} = 3.267$.
:::

::: answer chk:cint-two-samples
1. $s_p^2 = \frac{4 \cdot 4 + 6 \cdot 6}{10} = 5.2$, với $5 + 7 - 2 = 10$ bậc tự do.
2. $w_1 = 0.8$ và $w_2 = 0.857$, nên $\nu = \frac{1.657^2}{0.8^2/4 + 0.857^2/6} = 9.72$.
3. Khoảng ghép cặp dùng phương sai của các hiệu số, $\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}$. Khi hai giá trị của một cặp có hiệp phương sai dương, phương sai này nhỏ hơn $\sigma_1^2 + \sigma_2^2$ nhiều, và phần lợi lớn hơn phần mất về bậc tự do.
:::

::: answer chk:cint-proportion
1. $\hat p = 0.3$ và $\sqrt{\hat p(1 - \hat p)/50} = 0.0648$. Khoảng Wald là $0.3 \pm 0.127 = [0.173, 0.427]$. Với Wilson, $c = 0.314$ và $h = 0.123$, nên khoảng là $[0.191, 0.438]$.
2. $c = \frac{n}{n + z^2} \hat p + \frac{z^2}{n + z^2} \cdot \frac12$ là một trung bình có trọng số của $\hat p$ và $\frac12$ với các trọng số dương, nên nó nằm giữa hai số này.
3. Giới hạn trên là nghiệm của $P_p(X \le 0) = (1 - p)^n = \frac\alpha2$. Với $n = 20$, $p = 1 - 0.025^{1/20} = 0.1684$.
:::

::: answer chk:cint-wald
1. $\hat\lambda = \frac{1}{2.4} = 0.4167$, và sai số chuẩn là $\frac{\hat\lambda}{\sqrt{50}} = 0.0589$. Khoảng là $0.4167 \pm 0.1155 = [0.301, 0.532]$.
2. $g'(\lambda) = \sqrt{I(\lambda)} = \frac1\lambda$ cho $g(\lambda) = \log\lambda$, và $\sqrt n (\log\hat\lambda - \log\lambda) \to \mathcal N(0, 1)$ theo phân phối.
3. $\log\hat\lambda \pm \frac{1.96}{\sqrt{50}} = -0.876 \pm 0.277$, và ánh xạ mũ cho $[0.316, 0.550]$. Khoảng này không đối xứng quanh $\hat\lambda$.
:::

::: answer chk:cint-likelihood
1. Với $\ell(p) = 7 \log p + 13 \log(1 - p)$ và $\hat p = 0.35$, khoảng là tập các $p$ với $2\bigl(\ell(0.35) - \ell(p)\bigr) \le 3.841$.
2. Là hàm của $\mu = \frac1\lambda$, hàm log hợp lý là $-n\log\mu - \frac{s}{\mu}$, và tại $\mu$ nó nhận cùng giá trị mà $\ell$ nhận tại $\lambda = \frac1\mu$. Giá trị cực đại là như nhau, nên hai tập của định nghĩa tương ứng với nhau qua $x \mapsto \frac1x$.
3. Nếu tổng số đếm $t$ dương, thì $\ell(\lambda) = t \log\lambda - n\lambda \to -\infty$ khi $\lambda \to 0$, nên bất đẳng thức không thỏa mãn ở gần 0.
:::

::: answer chk:cint-prediction
1. Khoảng tin cậy là $50 \pm 2.064 \cdot 0.8 = [48.35, 51.65]$. Khoảng dự báo là $50 \pm 2.064 \cdot 4\sqrt{1.04} = 50 \pm 8.42 = [41.58, 58.42]$, rộng khoảng gấp năm lần.
2. $n \ge \frac{1.96^2}{4 \cdot 0.01^2} = 9604$.
3. $n$ chỉ phụ thuộc vào $\frac{\sigma}{E}$, nên nó không thay đổi.
:::

::: answer chk:cint-simultaneous
1. $0.95^{12} \approx 0.540$.
2. Mỗi khoảng cần mức $1 - \frac{0.05}{12} = 0.9958$. Khi đó một khoảng chuẩn hai phía dùng $z_{0.05/24} = 2.865$.
3. $\varepsilon = \sqrt{\frac{\log(2/0.1)}{800}} = 0.0612$, nên $2\varepsilon = 0.122$.
:::

## Bài tập

::: solution exr:cint-t-data
Với nhãn hiệu B, $\bar y = 17.58$, $s_2 = 1.324$ và sai số chuẩn là 0.419. Với $t_{9, 0.025} = 2.262$, khoảng là $[16.63, 18.53]$. Với nhãn hiệu A, $s_1 = 1.986$, sai số chuẩn là 0.702 và $t_{7, 0.025} = 2.365$, nên khoảng là $[18.16, 21.49]$. Hai khoảng chồng lên nhau, từ 18.16 đến 18.53. Nhưng khoảng gộp của @thm:cint-two-sample-t cho $\mu_1 - \mu_2$ là $[0.59, 3.90]$, không chứa 0. Việc hai khoảng chồng lên nhau không cho thấy hai trung bình có thể bằng nhau, vì sai số chuẩn của một hiệu nhỏ hơn tổng hai sai số chuẩn.
:::

::: solution exr:cint-variance
$7 s_1^2 = 27.615$, nên khoảng cho $\sigma^2$ là $[\frac{27.615}{14.067}, \frac{27.615}{2.167}] = [1.963, 12.74]$, và khoảng cho $\sigma$ là $[1.401, 3.570]$.
:::

::: solution exr:cint-wilson-eight
$\hat p = 0.4$ và sai số chuẩn là 0.1095, nên khoảng Wald là $0.4 \pm 0.215 = [0.185, 0.615]$. Với Wilson, $c = \frac{0.4 + 0.096}{1.192} = 0.416$ và $h = 0.197$, nên khoảng là $[0.219, 0.613]$. Tâm Wilson dịch từ 0.4 về phía $\frac12$, và khoảng ngắn hơn.
:::

::: solution exr:cint-sleep-99
Sai số chuẩn là $\frac{1.230}{\sqrt{10}} = 0.389$. Khoảng 99 phần trăm là $1.58 \pm 3.250 \cdot 0.389 = [0.316, 2.844]$. Cận dưới là $1.58 - 2.821 \cdot 0.389 = 0.483$. Cả hai đều không chứa 0, nên kết luận vẫn đứng vững ở mức 99 phần trăm.
:::

::: solution exr:cint-pooled
1. $s_p^2 = \frac{11 \cdot 0.64 + 14 \cdot 0.81}{25} = 0.735$, và sai số chuẩn là $\sqrt{0.735 (\frac1{12} + \frac1{15})} = 0.332$. Với $t_{25, 0.025} = 2.060$, khoảng là $0.6 \pm 0.684 = [-0.084, 1.284]$.
2. $w_1 = 0.0533$ và $w_2 = 0.054$, nên sai số chuẩn là 0.328 và $\nu = 24.7$. Với $t_{24.7, 0.025} \approx 2.061$, khoảng là $[-0.075, 1.275]$. Hai khoảng gần như trùng nhau, vì các phương sai và các cỡ mẫu gần nhau. Cả hai đều chứa 0.
:::

::: solution exr:cint-welch-df
Viết $a = w_1$ và $b = w_2$, để $\nu = \frac{(a + b)^2}{a^2/(m-1) + b^2/(n-1)}$. Theo bất đẳng thức Cauchy-Schwarz,
$$ (a + b)^2 \le \Bigl(\frac{a^2}{m-1} + \frac{b^2}{n-1}\Bigr)\bigl((m - 1) + (n - 1)\bigr), $$
nên $\nu \le m + n - 2$, với dấu bằng khi $\frac{a}{m-1} = \frac{b}{n-1}$. Với $k = \min(m, n) - 1$, mẫu số không quá $\frac{a^2 + b^2}{k} \le \frac{(a+b)^2}{k}$, nên $\nu \ge k$.
:::

::: solution exr:cint-plan
1. $n \ge \frac{1.96^2}{4 \cdot 0.02^2} = 2401$. Với 99 phần trăm, $n \ge \frac{2.576^2}{4 \cdot 0.02^2} = 4147.4$, vậy cần 4148.
2. $n \ge \bigl(\frac{1.96 \cdot 15}{2}\bigr)^2 = 216.1$, vậy cần 217 bao.
:::

::: solution exr:cint-zero
$\hat p = 0$, nên khoảng Wald chỉ là một điểm $\{0\}$. Khoảng Wilson là $[0, 0.278]$, và khoảng Clopper-Pearson là $[0, 1 - 0.025^{1/10}] = [0, 0.3085]$. Hãy báo cáo khoảng của Wilson hoặc của Clopper-Pearson. Khoảng Wald tuyên bố một sự chắc chắn mà mười chi tiết không thể cho.
:::

::: solution exr:cint-exponential-mean
Khoảng cho tốc độ là $[\frac{\chi^2_{10, 0.975}}{13}, \frac{\chi^2_{10, 0.025}}{13}]$, và $x \mapsto \frac1x$ giảm. Vậy khoảng cho $\frac1\lambda$ là $[\frac{13}{20.483}, \frac{13}{3.247}] = [0.635, 4.004]$ phút. Cận dưới là $\frac{13}{18.307} = 0.710$ phút.
:::

::: solution exr:cint-coverage-curves
1. Các đường cong là các đường cong của @fig:cint-coverage. Trên $p \in [0.01, 0.99]$, độ phủ trung bình là 0.889 với Wald, 0.953 với Wilson và 0.973 với Clopper-Pearson.
2. Với $n = 100$, giá trị nhỏ nhất của độ phủ Wald trên lưới là 0.633, và với $n = 1000$ là 0.914, cả hai đều ở gần hai đầu. Đường cong Wald tiến tới 0.95 tại mỗi $p$ cố định, nhưng không đều theo $p$.
3. Một `Method` cho Agresti và Coull tính $\tilde p = \frac{k+2}{n+4}$ và trả về $\tilde p \pm z\sqrt{\tilde p(1 - \tilde p)/(n+4)}$. Với $n = 30$, độ phủ trung bình của nó là 0.959 và giá trị nhỏ nhất là 0.934, so với 0.953 và 0.899 của Wilson. Nó thận trọng hơn khoảng của Wilson một chút.
:::

::: solution exr:cint-one-sided-exact
1. $F_p(x) = P_p(X \le x)$ giảm theo $p$ khi $x < n$. Vậy $p > p_U^1(x)$ khi và chỉ khi $F_p(x) < \alpha$. Cho $x^*$ là $x$ lớn nhất với $F_p(x) < \alpha$. Khi đó $P_p(p > p_U^1(X)) = P_p(X \le x^*) = F_p(x^*) < \alpha$. Nếu không có $x$ nào như vậy, xác suất bằng 0.
2. $P_p(X \le 0) = (1 - p)^n = \alpha$ cho $p_U^1(0) = 1 - \alpha^{1/n}$. Vì $\alpha^{1/n} = e^{(\log\alpha)/n} \approx 1 + \frac{\log\alpha}{n}$, ta có $p_U^1(0) \approx \frac{-\log 0.05}{n} = \frac{2.996}{n}$. Với $n = 10$, cận chính xác là 0.259, và với $n = 100$ là 0.0295.
:::

::: solution exr:cint-arcsine
1. Áp dụng phương pháp delta (@prop:sdist-delta-method) cho $\sqrt n(\hat p - p) \to \mathcal N(0, p(1-p))$ với $g(p) = \arcsin\sqrt p$. Khi đó $g'(p) = \frac{1}{2\sqrt{p(1-p)}}$, và $g'(p)^2 p(1 - p) = \frac14$.
2. $\arcsin\sqrt{0.4} = 0.6847$, và nửa độ rộng là $\frac{1.96}{2\sqrt{20}} = 0.219$. Qua $u \mapsto \sin^2 u$, khoảng $[0.466, 0.904]$ được ánh xạ ngược về $[0.202, 0.617]$. Khoảng này nằm gần khoảng Wilson $[0.219, 0.613]$.
:::

::: solution exr:cint-wald-low
Nếu $X = 0$, thì $\hat p = 0$ và khoảng Wald là $\{0\}$, bỏ lỡ mọi $p > 0$. Vậy độ phủ tại $p$ không quá $1 - (1 - p)^n$. Với $0 < p < 1 - 0.05^{1/n}$, $(1 - p)^n > 0.05$, và độ phủ thấp hơn 0.95.
:::

::: solution exr:cint-predict-exponential
1. $2\lambda X_{n+1} \sim \chi^2_2$ và $2\lambda n\bar X_n \sim \chi^2_{2n}$, và chúng độc lập. Vậy $\frac{X_{n+1}}{\bar X_n} = \frac{2\lambda X_{n+1}/2}{2\lambda n\bar X_n/(2n)}$ có phân phối $F(2, 2n)$, không phụ thuộc vào $\lambda$.
2. Theo @thm:cint-pivot-interval, $[\bar X_n F_{2, 2n, 1-\alpha/2}, \bar X_n F_{2, 2n, \alpha/2}]$ chứa $X_{n+1}$ với xác suất $1 - \alpha$.
3. $[1.3 \cdot 0.0254, 1.3 \cdot 5.456] = [0.033, 7.09]$ phút. Khoảng này rất không đối xứng quanh $\bar x$, giống như phân phối mũ.
:::

::: hint exr:cint-neyman
Hãy tìm hai hàm của mẫu, một giới hạn dưới và một giới hạn trên. Hãy tìm điều kiện rằng xác suất của biến cố “giới hạn dưới $\le \theta \le$ giới hạn trên” bằng cùng một số với mọi giá trị của $\theta$. Sau đó hãy hỏi xác suất đó nói về cái gì khi mẫu đã biết.
:::

::: hint exr:cint-brown
Với $p = 0.2$, độ phủ thấp nhất trong khoảng từ $n = 10$ đến $n = 100$ là 0.815, tại $n = 15$, và độ phủ là 0.946 tại $n = 30$ nhưng 0.905 tại $n = 40$. Khi $n$ tăng, tập các $k$ mà khoảng của chúng phủ $p$ thay đổi từng giá trị một, và khối lượng nhị thức tại các giá trị ở hai đầu của tập đó lúc tăng lúc giảm.
:::

::: hint exr:cint-wilson-1927
Wilson viết biến cố $|\hat p - p| \le z\sqrt{p(1-p)/n}$, bình phương nó và giải tam thức bậc hai theo $p$, như trong chứng minh của @prop:cint-wilson-solves. Hãy so sánh tâm $c$ với quy tắc của Laplace $\frac{x+1}{n+2}$.
:::
