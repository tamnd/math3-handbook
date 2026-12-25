---
title: Phân phối t của Student
source: content/P2-statistics/02-sampling-laws/06-sdist-t.md
source_hash: "765a930c"
translator: agent
reviewed_by: ""
---

Với một mẫu chuẩn, $\frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ có phân phối chuẩn tắc. Khi $\sigma$ chưa biết, bước tự nhiên là đặt $S$ vào chỗ của nó. Tỉ số mới không có phân phối chuẩn: $S$ là ngẫu nhiên, và đôi khi nó nhỏ hơn $\sigma$ rất nhiều, làm cho tỉ số lớn. Gosset gặp bài toán này với các mẫu từ bốn đến mười số ở nhà máy bia Guinness tại Dublin, và giải nó năm 1908 [@student1908]. Mục này dẫn ra phân phối của ông.

## Định nghĩa và mật độ

::: definition def:sdist-t (Phân phối $t$)
Cho $Z$ và $V$ độc lập, với $Z \sim \mathcal{N}(0, 1)$ và $V \sim \chi^2(k)$. Phân phối của
$$ T = \frac{Z}{\sqrt{V / k}} $$
là **phân phối t** với $k$ bậc tự do, còn gọi là phân phối $t$ của Student. Ta viết $T \sim t(k)$.
:::

::: lean def:sdist-t
:::

Mẫu số $\sqrt{V/k}$ có trung bình bình phương $\mathbb{E}[\frac{V}{k}] = 1$, và nó gần 1 khi $k$ lớn. Khi $k$ nhỏ, nó thường nhỏ, và khi đó $T$ lớn.

::: proposition prop:sdist-t-density (Mật độ của phân phối $t$) {lean="none: Mathlib không có phân phối Student, cũng không có mật độ của thương hai biến độc lập; chứng minh dài"}
Phân phối $t(k)$ có mật độ
$$ f_k(t) = \frac{\Gamma\big(\frac{k + 1}{2}\big)}{\sqrt{k\pi} \, \Gamma\big(\frac{k}{2}\big)} \Big(1 + \frac{t^2}{k}\Big)^{-(k+1)/2} , \qquad t \in \mathbb{R} . $$ {#eq:sdist-t-density}
:::

::: proof
Cặp $(Z, V)$ có mật độ đồng thời $\varphi(z) g_k(v)$ trên $\mathbb{R} \times (0, \infty)$, trong đó $g_k$ là mật độ $\chi^2(k)$ của @eq:sdist-chi-squared-density. Đổi biến thành $t = \frac{z}{\sqrt{v/k}}$ và $w = v$. Ánh xạ ngược $z = t\sqrt{w/k}$, $v = w$ là một song ánh của $\mathbb{R} \times (0, \infty)$ với định thức Jacobi $\sqrt{w/k}$. Theo @thm:jd-change-of-variables, cặp $(T, W)$ có mật độ $\varphi(t\sqrt{w/k}) \, g_k(w) \sqrt{w/k}$. Lấy tích phân theo $w$:
$$ f_k(t) = \frac{1}{\sqrt{2\pi k} \, 2^{k/2} \, \Gamma(k/2)} \int_0^\infty w^{\frac{k+1}{2} - 1} \exp\Big(-\frac{w}{2}\Big(1 + \frac{t^2}{k}\Big)\Big) \, dw . $$
Tích phân gamma $\int_0^\infty w^{a-1}e^{-cw} \, dw = \Gamma(a)c^{-a}$, với $a = \frac{k+1}{2}$ và $c = \frac12(1 + \frac{t^2}{k})$, cho $\Gamma(\frac{k+1}{2}) \, 2^{(k+1)/2} (1 + \frac{t^2}{k})^{-(k+1)/2}$. Các lũy thừa của 2 còn lại $\frac{\sqrt 2}{\sqrt{2\pi k}} = \frac{1}{\sqrt{k\pi}}$, và đó là @eq:sdist-t-density.
:::

Mật độ đối xứng qua 0, có hình chuông, nhưng các đuôi của nó giảm như $|t|^{-(k+1)}$ chứ không như $e^{-t^2/2}$. Vậy $\mathbb{E}[|T|^r]$ chỉ hữu hạn khi $r < k$. Với $k > 2$, tính độc lập của $Z$ và $V$ và giá trị $\mathbb{E}[\frac1V] = \frac{1}{k - 2}$ của phân phối gamma cho
$$ \operatorname{Var}(T) = k \, \mathbb{E}[Z^2] \, \mathbb{E}\Big[\frac1V\Big] = \frac{k}{k - 2} . $$
Với $k = 1$, hằng số trong @eq:sdist-t-density là $\frac{\Gamma(1)}{\sqrt\pi \, \Gamma(1/2)} = \frac1\pi$, và $f_1(t) = \frac{1}{\pi(1 + t^2)}$: phân phối $t(1)$ là phân phối Cauchy của P1 (@def:cauchy-law), không có kỳ vọng. Ở đầu kia, $t(k)$ tiến gần tới $\mathcal{N}(0, 1)$.

::: corollary cor:sdist-t-limit (Phân phối $t$ tiến tới phân phối chuẩn)
Cho $T_k \sim t(k)$. Khi đó $\mathbb{P}(T_k \le x) \to \Phi(x)$ với mỗi số thực $x$ khi $k \to \infty$.
:::

::: proof
Khi biết $V = v$, biến $Z$ vẫn có phân phối chuẩn tắc, nên quy tắc tháp (@thm:tower-rule) cho $\mathbb{P}(T_k \le x) = \mathbb{E}[\Phi(x\sqrt{V/k})]$. Cố định $x$ và $\varepsilon > 0$, và lấy $\delta > 0$ sao cho $|\Phi(x\sqrt u) - \Phi(x)| < \varepsilon$ khi $|u - 1| < \delta$. Hiệu này không quá 1 với mọi $u$, nên theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality) với $\operatorname{Var}(\frac Vk) = \frac2k$,
$$ |\mathbb{P}(T_k \le x) - \Phi(x)| \le \varepsilon + \mathbb{P}\Big(\Big|\frac Vk - 1\Big| \ge \delta\Big) \le \varepsilon + \frac{2}{k\delta^2} , $$
và vế phải nhỏ hơn $2\varepsilon$ với mọi $k$ đủ lớn.
:::

::: lean cor:sdist-t-limit
:::

@fig:sdist-t-densities so sánh các mật độ. Ở phần giữa, các đường cong gần nhau khi $k \ge 10$. Ở các đuôi, chúng khác nhau những thừa số lớn, như thang lôgarit của khung bên phải cho thấy. Đuôi $\mathbb{P}(T > 3)$ bằng 0.102 khi $k = 1$, 0.0288 khi $k = 3$, 0.0067 khi $k = 10$ và 0.00135 với phân phối chuẩn.

::: figure fig:sdist-t-densities {fig=p2-sdist-t-densities width=1}
Bên trái: các mật độ của $t(1)$, $t(3)$, $t(10)$ và $\mathcal{N}(0, 1)$. Các mật độ $t$ thấp hơn tại 0 và cao hơn ở các đuôi. Bên phải: đuôi trên $\mathbb{P}(T > x)$ với $0 \le x \le 6$ trên thang lôgarit. Đuôi chuẩn giảm như $e^{-x^2/2}$, còn đuôi $t(k)$ giảm như $x^{-k}$.
:::

## Trung bình chuẩn hóa Student

::: corollary cor:sdist-t-normal-sample (Trung bình chuẩn hóa Student của một mẫu chuẩn)
Cho $X_1, \ldots, X_n$ là i.i.d. có phân phối $\mathcal{N}(\mu, \sigma^2)$ với $n \ge 2$. Khi đó
$$ \frac{\sqrt n \, (\overline{X} - \mu)}{S} \sim t(n - 1) . $$ {#eq:sdist-studentized}
:::

::: proof
Đặt $Z = \frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ và $V = \frac{(n - 1)S^2}{\sigma^2}$. Theo @thm:sdist-normal-sample, $Z \sim \mathcal{N}(0, 1)$ và $V \sim \chi^2(n - 1)$, và chúng độc lập, vì $Z$ là một hàm của $\overline{X}$ còn $V$ là một hàm của $S^2$. Vậy $\frac{Z}{\sqrt{V/(n-1)}} \sim t(n - 1)$. Trong tỉ số này, $\sigma$ triệt tiêu:
$$ \frac{Z}{\sqrt{V/(n - 1)}} = \frac{\sqrt n(\overline{X} - \mu)/\sigma}{S/\sigma} = \frac{\sqrt n(\overline{X} - \mu)}{S} . $$
:::

::: lean cor:sdist-t-normal-sample
:::

Đại lượng trong @eq:sdist-studentized là **trung bình chuẩn hóa Student**: sai số của trung bình chia cho sai số chuẩn ước lượng $\frac{S}{\sqrt n}$ của nó. Phân phối của nó không phụ thuộc vào $\mu$ hay $\sigma$, nên nó là đại lượng trục của Chương 5 và 6. Với điểm trên $t_{k,\alpha}$, định nghĩa bởi $\mathbb{P}(T > t_{k,\alpha}) = \alpha$ cho $T \sim t(k)$, và tính đối xứng của phân phối,
$$ \mathbb{P}\Big(\Big|\frac{\sqrt n(\overline{X} - \mu)}{S}\Big| \le t_{n-1,\alpha/2}\Big) = 1 - \alpha . $$
Các điểm $t_{k,0.025}$ là 12.706, 4.303, 2.571, 2.042 và 1.984 với $k = 1, 2, 5, 30, 100$, và chúng giảm về $z_{0.025} = 1.960$, đúng như @cor:sdist-t-limit nói.

::: example ex:sdist-sleep (Dữ liệu giấc ngủ của Student)
Phần mở đầu của sách đã kể câu chuyện về dữ liệu mà Gosset dùng năm 1908. Mười bệnh nhân ngủ nhiều hơn trung bình 1.58 giờ với một loại thuốc so với loại kia, và mười hiệu số có $s = 1.23$ giờ. Nếu hai loại thuốc tác dụng như nhau, các hiệu số là một mẫu từ $\mathcal{N}(0, \sigma^2)$, và theo @cor:sdist-t-normal-sample, trung bình chuẩn hóa Student
$$ t = \frac{\sqrt{10} \cdot 1.58}{1.23} = 4.06 $$
là một giá trị của $t(9)$. Xác suất để $|T| \ge 4.06$ với $T \sim t(9)$ là 0.0028, nên khó giải thích hiệu số này bằng sự ngẫu nhiên. Phân phối chuẩn sẽ cho $\mathbb{P}(|Z| \ge 4.06) \approx 0.00005$, nhỏ hơn năm mươi lần: với mười con số, phân phối chuẩn phóng đại bằng chứng.
:::

::: check chk:sdist-t
1. Cho $T \sim t(10)$. Dùng $t_{10,0.025} = 2.228$ để tìm $\mathbb{P}(-2.228 \le T \le 2.228)$ và $\mathbb{P}(T < -2.228)$.
2. Lan đo 9 chai: $\overline{x} = 502.1$ ml và $s = 2.4$ ml. Tính trung bình chuẩn hóa Student với $\mu = 500$, và so sánh nó với $t_{8,0.025} = 2.306$.
3. Vì sao $t(2)$ không có phương sai, dù nó có kỳ vọng?
:::
