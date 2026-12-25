---
title: Các phân phối suy ra từ phân phối chuẩn
source: content/P1-probability/06-continuous-distributions/05-cl-normal-functions.md
source_hash: "a56b9c88"
translator: agent
reviewed_by: ""
---

Một người chơi ném phi tiêu vào tâm một tấm bảng. Sai số theo phương ngang và theo phương dọc độc lập và có phân phối chuẩn tắc, theo một đơn vị nào đó. Khoảng cách đến tâm là $R = \sqrt{X^2 + Y^2}$. Phân phối của nó là gì? Mục này nghiên cứu phân phối khi bình phương, phân phối Cauchy và phân phối lôga chuẩn.

## Phân phối khi bình phương

Cho $Z \sim \mathcal{N}(0, 1)$. Bình phương $Z^2$ của nó không âm, và có mật độ
$$ f_{Z^2}(y) = \frac{1}{\sqrt{2\pi y}} \, e^{-y/2} , \qquad y > 0 , $$
theo phương pháp của @ex:rv-square (@exr:cl-normal-square yêu cầu chứng minh điều này). Sai khác một hằng số, đây là $y^{1/2 - 1} e^{-y/2}$, một mật độ gamma với hình dạng $\frac12$ và cường độ $\frac12$. Vì $\Gamma(\frac12) = \sqrt\pi$ (@ex:tech-gamma-half), các hằng số cũng khớp nhau. Tổng của các bình phương như vậy cho họ phân phối tiếp theo.

::: definition def:cl-chi-squared (Phân phối khi bình phương)
Cho $k \ge 1$ là một số nguyên. **Phân phối khi bình phương** với $k$ bậc tự do là $\operatorname{Gamma}(\frac{k}{2}, \frac12)$, phân phối có mật độ
$$ f(x) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \, x^{k/2 - 1} e^{-x/2} , \qquad x > 0 , $$
và $f(x) = 0$ với $x \le 0$. Ta viết $\chi^2(k)$.
:::

::: lean def:cl-chi-squared
:::

Theo @thm:gamma-mean-variance, $\chi^2(k)$ có kỳ vọng $\frac{k/2}{1/2} = k$ và phương sai $\frac{k/2}{1/4} = 2k$. Phân phối $\chi^2(2)$ chính là $\operatorname{Gamma}(1, \frac12) = \operatorname{Exp}(\frac12)$. @fig:cl-chi-squared vẽ các mật độ với một vài giá trị của $k$. Chương 7 chứng minh rằng tổng của các biến gamma độc lập có cùng cường độ là một biến gamma, với hình dạng bằng tổng các hình dạng. Cùng với @exr:cl-normal-square, điều này cho sự kiện sau, mà ở đây ta chỉ dùng trong các ví dụ.

Nếu $Z_1, \ldots, Z_k$ độc lập và có phân phối chuẩn tắc thì $Z_1^2 + \cdots + Z_k^2 \sim \chi^2(k)$.

Hình (b) của @fig:cl-chi-squared kiểm tra sự kiện này với $k = 3$ bằng mô phỏng. Karl Pearson tìm ra phân phối khi bình phương năm 1900, như phân phối của đại lượng mà ông dùng để đo độ phù hợp giữa các số đếm quan sát được và các số đếm dự đoán [@pearson1900]. Đại lượng này là tổng $\sum (\text{quan sát} - \text{dự đoán})^2 / \text{dự đoán}$ trong @sec:dl-rare-events.

::: figure fig:cl-chi-squared {fig=p1-chi-squared width=1}
(a) Các mật độ khi bình phương với $k = 1$, 2, 3 và 6 bậc tự do. Mật độ của $\chi^2(1)$ không bị chặn tại 0, $\chi^2(2)$ là phân phối mũ, và với $k \ge 3$ đỉnh nằm tại $k - 2$. (b) Một tổ chức đồ của 20000 giá trị mô phỏng của $Z_1^2 + Z_2^2 + Z_3^2$, với các $Z_i$ chuẩn tắc độc lập, co về diện tích 1. Mật độ của $\chi^2(3)$ nằm khớp trên nó.
:::

::: example ex:cl-dart (Ví dụ mẫu: phi tiêu)
Các sai số $X$ và $Y$ của một phi tiêu độc lập và có phân phối $\mathcal{N}(0, 1)$, tính bằng centimét. Tìm xác suất để phi tiêu cắm cách tâm hơn 2 cm, và trung vị của khoảng cách.

Bình phương khoảng cách là $R^2 = X^2 + Y^2 \sim \chi^2(2) = \operatorname{Exp}(\frac12)$. Vậy $\mathbb{P}(R > 2) = \mathbb{P}(R^2 > 4) = e^{-4/2} = e^{-2} \approx 0.135$. Trung vị $m$ của $R$ thỏa mãn $\mathbb{P}(R^2 > m^2) = e^{-m^2/2} = \frac12$, nên $m = \sqrt{2 \ln 2} \approx 1.18$ cm.
:::

Một phản ví dụ: nếu $X \sim \mathcal{N}(1, 1)$ thì $X^2$ không có phân phối khi bình phương. Kỳ vọng của nó là $\mathbb{E}[X^2] = 1 + 1 = 2$, trong khi $\chi^2(1)$ có kỳ vọng 1. Phân phối khi bình phương cần các biến chuẩn tắc, với kỳ vọng 0 và phương sai 1.

## Phân phối Cauchy

Một ngọn hải đăng đứng cách một bờ biển thẳng một khoảng $\gamma$, đối diện điểm $x_0$ trên bờ. Đèn của nó quay, và vào một thời điểm ngẫu nhiên nó phát một tia sáng theo hướng hợp với đường vuông góc một góc $\Theta$, có phân phối đều trên $(-\frac\pi2, \frac\pi2)$. Tia sáng chạm bờ tại điểm $x_0 + \gamma \tan \Theta$. Chương 4 đã gặp phân phối của $\tan\Theta$ dưới tên phân phối Cauchy tiêu chuẩn (@ex:exp-cauchy).

::: definition def:cauchy-law (Phân phối Cauchy)
Cho $x_0 \in \mathbb{R}$ và $\gamma > 0$. Một biến ngẫu nhiên $X$ có **phân phối Cauchy** với tâm $x_0$ và tham số tỉ lệ $\gamma$ nếu nó có mật độ
$$ f(x) = \frac{\gamma}{\pi \big( \gamma^2 + (x - x_0)^2 \big)} , \qquad x \in \mathbb{R} . $$
Ta viết $X \sim \operatorname{Cauchy}(x_0, \gamma)$. Phân phối $\operatorname{Cauchy}(0, 1)$ là phân phối Cauchy tiêu chuẩn.
:::

::: lean def:cauchy-law
:::

::: proposition prop:cl-cauchy-tangent (Ngọn hải đăng)
Cho $\Theta \sim \operatorname{Unif}(-\frac\pi2, \frac\pi2)$, $x_0 \in \mathbb{R}$ và $\gamma > 0$. Khi đó $x_0 + \gamma \tan\Theta \sim \operatorname{Cauchy}(x_0, \gamma)$. Hàm phân phối của $\operatorname{Cauchy}(x_0, \gamma)$ là
$$ F(x) = \frac12 + \frac1\pi \arctan\Big( \frac{x - x_0}{\gamma} \Big) . $$
:::

::: proof
Áp dụng @thm:density-transform với $I = (-\frac\pi2, \frac\pi2)$, mật độ $\frac1\pi$ của $\Theta$ trên $I$, và $g(\theta) = x_0 + \gamma \tan\theta$. Khi đó $g'(\theta) = \gamma / \cos^2\theta > 0$, $J = \mathbb{R}$, và hàm ngược là $h(x) = \arctan\big( (x - x_0)/\gamma \big)$, với
$$ h'(x) = \frac{1}{\gamma} \cdot \frac{1}{1 + (x - x_0)^2 / \gamma^2} = \frac{\gamma}{\gamma^2 + (x - x_0)^2} . $$
Vậy mật độ của $g(\Theta)$ là $\frac1\pi h'(x)$, chính là mật độ Cauchy. Vì $h$ tăng nên $\mathbb{P}(g(\Theta) \le x) = \mathbb{P}(\Theta \le h(x)) = \big( h(x) + \frac\pi2 \big) / \pi$, đó là công thức của $F$.
:::

::: lean prop:cl-cauchy-tangent
:::

Mật độ Cauchy trông giống một mật độ chuẩn: nó đối xứng và có một đỉnh (@fig:cl-cauchy-normal). Các đuôi của nó nặng hơn nhiều. Với phân phối Cauchy tiêu chuẩn, $\mathbb{P}(\lvert X \rvert > x) = 1 - \frac2\pi \arctan x$, và đại lượng này xấp xỉ $\frac{2}{\pi x}$ khi $x$ lớn. Tại $x = 3$, nó bằng 0.205, so với 0.0027 của phân phối chuẩn tắc. Các đuôi này là lý do phân phối Cauchy không có kỳ vọng (@ex:exp-cauchy). Trung vị $x_0$ và các tứ phân vị $x_0 \pm \gamma$ tồn tại, và chúng mô tả phân phối thay cho kỳ vọng và độ lệch chuẩn.

::: figure fig:cl-cauchy-normal {fig=p1-cauchy-normal width=1}
Phân phối Cauchy tiêu chuẩn và phân phối chuẩn tắc. (a) Các mật độ: đỉnh Cauchy thấp hơn, $\frac1\pi \approx 0.32$ so với $0.40$, và các đuôi của nó cao hơn. (b) Các đuôi $\mathbb{P}(\lvert X \rvert > x)$ trên thang lôgarit. Đuôi chuẩn giảm nhanh hơn mọi lũy thừa của $x$, trong khi đuôi Cauchy chỉ giảm như $\frac{2}{\pi x}$.
:::

Phân phối Cauchy cũng xuất hiện từ các biến chuẩn. Nếu $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc thì $Z_1 / Z_2$ có phân phối Cauchy tiêu chuẩn, và Chương 7 chứng minh điều này. Chương 7 cũng chỉ ra rằng trung bình của $n$ biến Cauchy tiêu chuẩn độc lập lại có phân phối Cauchy tiêu chuẩn.

## Phân phối lôga chuẩn, phân phối t và phân phối F

Nhiều đại lượng dương là tích của nhiều thừa số: thu nhập, kích thước của các hạt sau nhiều lần vỡ, giá cổ phiếu sau nhiều ngày. Lôgarit của chúng là tổng, nên thường gần với phân phối chuẩn. Nếu $X \sim \mathcal{N}(\mu, \sigma^2)$ thì $Y = e^X$ có phân phối lôga chuẩn. Theo @thm:density-transform với $g = \exp$ và $h = \ln$, mật độ của nó là
$$ f_Y(y) = \frac{1}{y \sigma \sqrt{2\pi}} \exp\Big( -\frac{(\ln y - \mu)^2}{2\sigma^2} \Big) , \qquad y > 0 . $$
Trung vị của nó là $e^\mu$, và kỳ vọng của nó là $e^{\mu + \sigma^2/2}$, lớn hơn trung vị (@exr:cl-lognormal). Đuôi dài bên phải kéo kỳ vọng lên trên trung vị, như với thu nhập.

Phân phối t Student và phân phối F cũng được dựng từ các biến chuẩn và các biến khi bình phương, và giáo trình thống kê dùng chúng trong các kiểm định. William Gosset tìm ra phân phối t năm 1908 và công bố nó dưới bút danh Student [@student1908].

::: pitfall pit:cl-chi-squared-conditions (Khi nào một tổng bình phương không có phân phối khi bình phương)
Phân phối $\chi^2(k)$ là phân phối của tổng bình phương của $k$ biến chuẩn tắc độc lập. Nếu các biến có kỳ vọng hoặc phương sai khác, hoặc nếu chúng phụ thuộc lẫn nhau, thì tổng bình phương có phân phối khác. Chẳng hạn, $(2Z)^2 = 4Z^2$ có kỳ vọng 4, không phải 1. Sự phụ thuộc cũng quan trọng: $Z^2 + Z^2 = 2Z^2$ có phương sai 8, trong khi $\chi^2(2)$ có phương sai 4.
:::

::: check chk:cl-normal-functions
1. Cho $V \sim \chi^2(4)$. Tìm $\mathbb{E}[V]$, $\operatorname{Var}(V)$ và $\mathbb{P}(V > 4)$. Dùng $\Gamma(2) = 1$.
2. Tìm các tứ phân vị của $\operatorname{Cauchy}(1, 2)$, và xác suất $\mathbb{P}(X > 3)$ với phân phối đó.
3. Cho $Y$ có phân phối lôga chuẩn với $\mu = 0$ và $\sigma = 1$. Tìm $\mathbb{P}(Y \le 1)$ và $\mathbb{P}(Y > e^2)$.
:::
