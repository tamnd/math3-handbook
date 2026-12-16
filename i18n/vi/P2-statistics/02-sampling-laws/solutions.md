---
title: Lời giải
source: content/P2-statistics/02-sampling-laws/solutions.md
source_hash: "5d13dadb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdist-statistics
1. $\overline{X}$, $\max_i X_i - \min_i X_i$ và $\frac{\overline{X}}{S}$ là các thống kê. $\overline{X} - \mu$ thì không, vì $\mu$ chưa biết.
2. $\frac{12}{\sqrt n} \le 1.5$ đòi hỏi $\sqrt n \ge 8$, nên $n \ge 64$.
3. Thống kê của anh ấy là $\frac{n-1}{n}S^2$, có kỳ vọng $\frac45 \cdot 10 = 8$.
:::

::: answer chk:sdist-mvn
1. $X_1 + X_2 + X_3 \sim \mathcal{N}(0, 3)$. Cặp này là $B\mathbf{X}$ với các hàng $(1, 1, 0)$ và $(1, -1, 0)$ của $B$, và $BB^{\mathsf T} = 2I_2$, nên cặp này có phân phối $\mathcal{N}_2(\mathbf{0}, 2I_2)$. Các thành phần của nó là các phần không tương quan của một vectơ chuẩn, nên chúng độc lập (@thm:sdist-mvn-independence).
2. Không. Với $\mathbf{a} = (1, -1)^{\mathsf T}$, $\mathbf{a}^{\mathsf T}\Sigma\mathbf{a} = 1 - 4 + 1 = -2 < 0$, mà một phương sai không thể âm.
3. $\operatorname{Cov}(X_2 - bX_1, X_1) = 3 - 4b = 0$ khi $b = \frac34$. Cặp $(X_1, X_2 - \frac34 X_1)$ là một ảnh affine của $\mathbf{X}$, nên nó có phân phối chuẩn, và không tương quan nghĩa là độc lập.
:::

::: answer chk:sdist-orthogonal
1. Ma trận với các hàng $(0.6, 0.8)$ và $(0.8, -0.6)$ là ma trận trực giao, nên cặp này lại là một vectơ chuẩn tắc: hai biến $\mathcal{N}(0, 1)$ độc lập.
2. $H\mathbf{x} = (8, -\sqrt2, -\frac{2}{\sqrt6}, -\frac{8}{\sqrt{12}})^{\mathsf T}$. Bình phương của ba tọa độ cuối có tổng $2 + \frac23 + \frac{16}{3} = 8$, và $\sum_i (x_i - 4)^2 = 4 + 0 + 0 + 4 = 8$.
3. Không. $Q\mathbf{X} = (-X_2, X_1)^{\mathsf T}$ có ma trận hiệp phương sai với đường chéo $(4, 1)$, không phải $(1, 4)$.
:::

::: answer chk:sdist-chi-squared
1. $\chi^2(3)$, có kỳ vọng 3 và phương sai 6.
2. Mặt phẳng này là một không gian con có số chiều 3, nên $\mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(3)$ và $\operatorname{tr} P = 3$.
3. $\chi^2_{2,0.01} = -2\ln 0.01 = 9.210$, và $1.96^2 = 3.8416$, làm tròn thành $3.841$ với $z_{0.025} = 1.95996$.
:::

::: answer chk:sdist-normal-sample
1. $\overline{X} \sim \mathcal{N}(50, 4)$ và $\frac{15S^2}{64} \sim \chi^2(15)$. $\mathbb{E}[S^2] = 64$ và $\operatorname{Var}(S^2) = \frac{2 \cdot 64^2}{15} \approx 546$.
2. $I - P = I - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$, có vết $n - 1$.
3. Phân phối mũ: $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n} = \frac2n > 0$ với kỳ vọng 1.
:::

::: answer chk:sdist-t
1. $\mathbb{P}(-2.228 \le T \le 2.228) = 0.95$ và $\mathbb{P}(T < -2.228) = 0.025$, do tính đối xứng.
2. $t = \frac{3 \cdot 2.1}{2.4} = 2.625$. Giá trị này lớn hơn $2.306$. Khi $\mu = 500$, một giá trị lớn như vậy của $|T|$ có xác suất dưới 0.05.
3. $\mathbb{E}[|T|^r]$ hữu hạn chỉ khi $r < k = 2$. Vậy kỳ vọng tồn tại, ứng với $r = 1$, và $\mathbb{E}[T^2] = \infty$.
:::

::: answer chk:sdist-f
1. $F_{1,20,0.05} = 2.086^2 = 4.351$.
2. $c = \frac{1}{F_{10,5,0.05}} = \frac{1}{4.735} = 0.211$.
3. $Y = \frac{U}{U + V}$ với $\frac m2 = 2$ và $\frac n2 = 3$, nên $m = 4$, $n = 6$, và $\frac{3Y}{2(1 - Y)} = \frac{U/4}{V/6} \sim F(4, 6)$.
:::

::: answer chk:sdist-large-samples
1. $X_n + Y_n \xrightarrow{d} \mathcal{N}(3, 1)$ và $Y_nX_n \xrightarrow{d} \mathcal{N}(0, 9)$.
2. Với $g(y) = \sqrt y$, $g'(\mu) = \frac{1}{2\sqrt\mu}$ và $\sigma^2 = \mu$, giới hạn là $\mathcal{N}(0, \frac14)$. Phương sai không phụ thuộc vào $\mu$: căn bậc hai làm ổn định phương sai.
3. $f = 1$ tại trung vị $\frac12$, nên phương sai tiệm cận là $\frac14$, gấp ba lần $\frac{1}{12}$ của trung bình.
:::

## Bài tập

::: solution exr:sdist-die-sample
1. Một con xúc xắc có $\mu = 3.5$ và $\sigma^2 = \frac{35}{12}$. Vậy $\mathbb{E}[\overline{X}] = 3.5$, $\operatorname{Var}(\overline{X}) = \frac{35}{48} \approx 0.729$ và $\mathbb{E}[S^2] = \frac{35}{12} \approx 2.917$.
2. Tổng bình phương các độ lệch của bốn số trong $[1, 6]$ lớn nhất khi có hai số ở mỗi đầu: $(1, 1, 6, 6)$ theo thứ tự bất kỳ, với $\overline{x} = 3.5$ và $S^2 = \frac{4 \cdot 2.5^2}{3} = \frac{25}{3}$.
3. Cả hai đều không. $\overline{X}$ chỉ nhận hữu hạn giá trị, nên nó không có mật độ. $\frac{3S^2}{\sigma^2}$ cũng chỉ nhận hữu hạn giá trị. @thm:sdist-normal-sample cần một mẫu chuẩn.
:::

::: solution exr:sdist-t-table
1. $\mathbb{P}(T > 2.228) = 0.025$ và $\mathbb{P}(|T| \le 1.812) = 1 - 2 \cdot 0.05 = 0.90$.
2. $\mathbb{P}(T < -2.764) = 0.01$ và $\mathbb{P}(-1.812 < T < 2.764) = 1 - 0.05 - 0.01 = 0.94$.
3. $c = t_{10,0.025} = 2.228$.
:::

::: solution exr:sdist-f-from-t
Theo @prop:sdist-t-squared-f, $F_{1,15,0.05} = 2.131^2 \approx 4.54$ và $F_{1,15,0.01} = 2.947^2 \approx 8.68$. Với $F \sim F(15, 1)$, ta có $\frac1F \sim F(1, 15)$, nên $c = \frac{1}{4.54} \approx 0.220$.
:::

::: solution exr:sdist-chi-squared-mgf
1. $\mathbb{E}[e^{tZ^2}] = \int \frac{1}{\sqrt{2\pi}} e^{-(1 - 2t)z^2/2} \, dz = (1 - 2t)^{-1/2}$, bằng phép thế $u = \sqrt{1 - 2t}\,z$.
2. Các bình phương độc lập, nên hàm sinh mômen của tổng là $(1 - 2t)^{-k/2}$, như trong @prop:sdist-chi-squared-mgf.
3. $M'''(t) = k(k + 2)(k + 4)(1 - 2t)^{-k/2 - 3}$, nên $\mathbb{E}[V^3] = k(k + 2)(k + 4)$.
:::

::: solution exr:sdist-pairs-variance
1. $\sum_{i<j} (X_i - X_j)^2 = \frac12 \sum_{i,j} (X_i - X_j)^2 = n\sum_i X_i^2 - (\sum_i X_i)^2 = n\big(\sum_i X_i^2 - n\overline{X}^2\big) = n\sum_i (X_i - \overline{X})^2$.
2. Với $i \ne j$, $X_i - X_j$ có kỳ vọng 0 và phương sai $2\sigma^2$, nên $\mathbb{E}[(X_i - X_j)^2] = 2\sigma^2$. Có $\frac{n(n - 1)}{2}$ cặp, nên $\mathbb{E}[S^2] = \frac{1}{n(n - 1)} \cdot \frac{n(n - 1)}{2} \cdot 2\sigma^2 = \sigma^2$.
:::

::: solution exr:sdist-t1-cauchy
1. $V = Z'^2 \sim \chi^2(1)$ độc lập với $Z$, và $\sqrt{V/1} = |Z'|$. Vậy $T$ có phân phối $t(1)$ theo @def:sdist-t.
2. Góc $\Theta$ của điểm $(Z', Z)$ có phân phối đều trên $(-\pi, \pi]$. Vì $\tan$ có chu kỳ $\pi$, $\tan\Theta$ có cùng phân phối với $\tan\Theta'$ với $\Theta'$ đều trên $(-\frac\pi2, \frac\pi2)$, và đó là phân phối Cauchy.
3. $\frac{Z}{Z'} = \frac{\varepsilon Z}{|Z'|}$ với $\varepsilon$ là dấu của $Z'$. Dấu $\varepsilon$ độc lập với $|Z'|$ và với $Z$, nên $\varepsilon Z$ có phân phối chuẩn tắc và độc lập với $|Z'|$. Vậy $\frac{Z}{Z'}$ có cùng phân phối với $\frac{Z}{|Z'|}$.
:::

::: solution exr:sdist-t-squared-density
Với $y > 0$, $\mathbb{P}(T^2 \le y) = 2\int_0^{\sqrt y} f_k$, do tính đối xứng. Đạo hàm của nó là $2f_k(\sqrt y)\frac{1}{2\sqrt y}$. Với $\mathrm{B}(\frac12, \frac k2) = \frac{\sqrt\pi \, \Gamma(k/2)}{\Gamma((k+1)/2)}$, @eq:sdist-f-density với $m = 1$, $n = k$ là
$$ f_{1,k}(y) = \frac{\Gamma(\frac{k+1}{2})}{\sqrt{k\pi}\,\Gamma(\frac k2)} y^{-1/2}\Big(1 + \frac yk\Big)^{-(k+1)/2} = \frac{f_k(\sqrt y)}{\sqrt y} . $$
:::

::: solution exr:sdist-helmert-three
1. Các hàng là $\frac{1}{\sqrt3}(1, 1, 1)$, $\frac{1}{\sqrt2}(1, -1, 0)$ và $\frac{1}{\sqrt6}(1, 1, -2)$. Mỗi hàng có độ dài 1, và tích của hai hàng khác nhau bằng $0$.
2. $\mathbf{y} = (7\sqrt3, -\frac{3}{\sqrt2}, -\frac{9}{\sqrt6})^{\mathsf T}$. Khi đó $y_2^2 + y_3^2 = 4.5 + 13.5 = 18$, và $\sum_i (x_i - 7)^2 = 9 + 0 + 9 = 18$.
3. $Y_1, Y_2, Y_3$ độc lập, $Y_1 \sim \mathcal{N}(\sqrt3\,\mu, \sigma^2)$ và $Y_2, Y_3 \sim \mathcal{N}(0, \sigma^2)$.
:::

::: solution exr:sdist-delta-log
1. Ở đây $\sigma = \mu$, $g = \ln$ và $g'(\mu) = \frac1\mu$, nên phương sai giới hạn là $\frac{\mu^2}{\mu^2} = 1$.
2. Với phân phối Poisson, $\sigma^2 = \mu$, và $\ln$ cho phương sai $\frac{\mu}{\mu^2} = \frac1\mu$. Căn bậc hai $g(y) = \sqrt y$ cho $\frac{\mu}{4\mu} = \frac14$, không phụ thuộc vào $\mu$.
:::

::: hint exr:sdist-normal-sample-helmert
Theo @prop:sdist-orthogonal-invariance, $Y_1, \ldots, Y_n$ độc lập với phương sai $\sigma^2$, và $Y_2, \ldots, Y_n$ có kỳ vọng 0. Khi đó $\overline{X} = \frac{Y_1}{\sqrt n}$, và theo @eq:sdist-helmert-split thì $(n - 1)S^2 = Y_2^2 + \cdots + Y_n^2$.
:::

::: hint exr:sdist-slutsky-quotient
1. Với $\varepsilon > 0$, chọn $\delta$ sao cho $|h(y) - h(c)| < \varepsilon$ khi $|y - c| < \delta$.
2. Dùng $h(y) = \frac1y$, liên tục tại $c \ne 0$.
3. $\mathbb{P}(|Y_n - c| > \varepsilon) \le \mathbb{P}(Y_n \le c - \varepsilon) + 1 - \mathbb{P}(Y_n \le c + \frac\varepsilon2)$, và $c \pm \varepsilon$, $c + \frac\varepsilon2$ là các điểm liên tục của hàm phân phối của hằng số $c$.
:::

::: hint exr:sdist-t-density-conditional
Hàm dưới dấu tích phân là $\frac{1}{\sqrt{2\pi k}} \frac{1}{2^{k/2}\Gamma(k/2)} v^{(k+1)/2 - 1} e^{-v(1 + t^2/k)/2}$. Đó là mật độ đồng thời của $(T, W)$ trong chứng minh của @prop:sdist-t-density, viết thành mật độ có điều kiện của $T$ nhân với mật độ của $V$.
:::

::: hint exr:sdist-var-s2
1. $\operatorname{Var}(\chi^2(n - 1)) = 2(n - 1)$.
2. Lấy $\mu = 0$ và dùng $(n - 1)S^2 = \sum_j X_j^2 - n\overline{X}^2$. Khi đó $\mathbb{E}[\overline{X}\sum_j X_j^2] = \mu_3$ và $\mathbb{E}[\overline{X}^3] = \frac{\mu_3}{n^2}$.
3. Với $\mu = 0$, khai triển $\mathbb{E}[(\sum_j X_j^2 - n\overline{X}^2)^2]$; chỉ những tích trong đó mỗi chỉ số xuất hiện ít nhất hai lần mới có kỳ vọng khác không.
:::

::: hint exr:sdist-median
Trung vị của một phân phối đối xứng là $m$, và phương sai của giới hạn là $\frac{1}{4f(m)^2}$.

1. Trung bình $\sigma^2$, trung vị $\frac\pi2\sigma^2$.
2. Trung bình 2, trung vị 1: trung vị tốt hơn.
3. Trung bình không có phân phối giới hạn dạng này, vì $\overline{X}$ lại có phân phối Cauchy. Trung vị có $\frac{\pi^2}{4} \approx 2.47$.
4. Trung bình $3$, trung vị $\frac{3\pi^2}{16} \approx 1.85$, từ $f_3(0) = \frac{2}{\pi\sqrt3}$.
:::

::: hint exr:sdist-student-z
1. $s^2 = \frac{n-1}{n}S^2$. Đổi biến trong @eq:sdist-t-density với $k = n - 1$ và $t = \sqrt{n - 1}\,z$.
2. Với $V = \frac{ns^2}{\sigma^2} \sim \chi^2(n - 1)$, $\mathbb{E}[V^j] = k(k + 2)\cdots(k + 2j - 2)$ với $k = n - 1$, chính là các mômen của $\operatorname{Gamma}(\frac k2, \frac12)$.
3. Với $n = 4$, $|z| > 1$ nghĩa là $|t| > \sqrt3$ cho $t(3)$, với xác suất $2\,\mathrm{TSF}(\sqrt3, 3) \approx 0.182$. Trong 750 mẫu, ta chờ đợi khoảng 136 mẫu, với độ lệch chuẩn gần 11.
:::

::: hint exr:sdist-fisher-geometry
1. $\overline{X} - \mu = \frac{\lVert \mathbf{D} \rVert\cos\theta}{\sqrt n}$, và vectơ các độ lệch có độ dài $\lVert \mathbf{D} \rVert\sin\theta = \sqrt{n - 1}\,S$.
2. Mật độ của $\theta$ là $c_n\sin^{n-2}\theta$ trên $(0, \pi)$.
3. $\frac{dt}{d\theta} = -\frac{\sqrt{n - 1}}{\sin^2\theta}$ và $\sin^2\theta = \frac{1}{1 + t^2/(n - 1)}$, nên mật độ của $t$ tỉ lệ với $\sin^n\theta = (1 + \frac{t^2}{n - 1})^{-n/2}$.
:::

::: solution exr:sdist-tables-compute
Gói này cho, chẳng hạn, $t_{10,0.025} = 2.228$, $t_{60,0.025} = 2.000$, $t_{120,0.025} = 1.980$; $\chi^2_{1,0.05} = 3.841$, $\chi^2_{2,0.05} = 5.991 = -2\ln 0.05$, $\chi^2_{4,0.95} = 0.711$; $F_{3,20,0.05} = 3.098$, $F_{m,10,0.05} = 4.965, 4.103, 3.708, 3.326, 2.978$ với $m = 1, 2, 3, 5, 10$, và $F_{1,10,0.05} = 4.965 = 2.2281^2$. Với phần 4, $t_{k,0.025} < 1.965$ lần đầu tiên khi $k = 473$, tại đó nó bằng $1.96499$. Hiệu $t_{k,0.025} - z_{0.025}$ gần với $\frac{2.37}{k}$, nên một quy tắc dừng bảng ở 30 có độ chính xác khoảng $0.08$ tại đó.
:::
