---
title: Mẫu lớn
source: content/P2-statistics/02-sampling-laws/08-sdist-large-samples.md
source_hash: "b85756dd"
translator: agent
reviewed_by: ""
---

Các phân phối chính xác của những mục trước cần dữ liệu chuẩn. Với một mẫu lớn, định lý giới hạn trung tâm giúp ta: $\frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ gần $\mathcal{N}(0, 1)$ với mọi phân phối có phương sai hữu hạn. Nhưng $\sigma$ chưa biết, và ta thay nó bằng $S$. Tỉ số có còn gần $\mathcal{N}(0, 1)$ không? **Định lý Slutsky** nói là có, và phương pháp delta mở rộng câu trả lời cho các hàm trơn của $\overline{X}$. Ta viết $\xrightarrow{d}$ cho hội tụ theo phân phối (@def:convergence-in-distribution) và $\xrightarrow{\mathbb{P}}$ cho hội tụ theo xác suất (@def:convergence-in-probability).

## Định lý Slutsky

::: theorem thm:sdist-slutsky (Định lý Slutsky)
Cho $X_n \xrightarrow{d} X$ và $Y_n \xrightarrow{\mathbb{P}} c$, trong đó $c$ là một hằng số. Khi đó

1. $X_n + Y_n \xrightarrow{d} X + c$;
2. $Y_nX_n \xrightarrow{d} cX$;
3. $\frac{X_n}{Y_n} \xrightarrow{d} \frac Xc$ nếu $c \ne 0$.
:::

::: proof
Cho $F_n$ và $F$ là các hàm phân phối của $X_n$ và $X$. Một hàm phân phối có nhiều nhất đếm được điểm gián đoạn, nên mọi khoảng đều chứa các điểm liên tục của $F$.

Phần 1. Hàm phân phối của $X + c$ là $x \mapsto F(x - c)$. Cho $x - c$ là một điểm liên tục của $F$, và cho $\varepsilon > 0$ sao cho $x - c \pm \varepsilon$ cũng là các điểm liên tục. Nếu $X_n + Y_n \le x$ và $|Y_n - c| \le \varepsilon$ thì $X_n \le x - c + \varepsilon$. Vậy
$$ \mathbb{P}(X_n + Y_n \le x) \le F_n(x - c + \varepsilon) + \mathbb{P}(|Y_n - c| > \varepsilon) . $$
Tương tự, $X_n \le x - c - \varepsilon$ và $|Y_n - c| \le \varepsilon$ cho $X_n + Y_n \le x$, nên
$$ \mathbb{P}(X_n + Y_n \le x) \ge F_n(x - c - \varepsilon) - \mathbb{P}(|Y_n - c| > \varepsilon) . $$
Khi $n \to \infty$, các xác suất $\mathbb{P}(|Y_n - c| > \varepsilon)$ tiến về 0 và $F_n \to F$ tại hai điểm đó. Mọi điểm giới hạn của $\mathbb{P}(X_n + Y_n \le x)$ nằm trong $[F(x - c - \varepsilon), F(x - c + \varepsilon)]$. Cho $\varepsilon \to 0$ qua các giá trị chấp nhận được; vì $F$ liên tục tại $x - c$, cả hai đầu mút đều tiến về $F(x - c)$.

Phần 2. Trước hết ta chứng minh $X_n$ bị chặn theo xác suất. Cho $\eta > 0$, và chọn $M > 0$ sao cho $\pm M$ là các điểm liên tục của $F$ và $F(-M) + 1 - F(M) < \eta$. Khi đó $\mathbb{P}(|X_n| > M) \le F_n(-M) + 1 - F_n(M)$, tiến về một số nhỏ hơn $\eta$, nên nó nhỏ hơn $2\eta$ với mọi $n$ đủ lớn. Bây giờ viết $Y_nX_n = cX_n + (Y_n - c)X_n$. Với $\varepsilon > 0$,
$$ \mathbb{P}(|(Y_n - c)X_n| > \varepsilon) \le \mathbb{P}(|X_n| > M) + \mathbb{P}\Big(|Y_n - c| > \frac{\varepsilon}{M}\Big) < 3\eta $$
với mọi $n$ đủ lớn, nên $(Y_n - c)X_n \xrightarrow{\mathbb{P}} 0$. Với $c > 0$, $cX_n \xrightarrow{d} cX$ theo @prop:clt-affine. Với $c = 0$, điều này hiển nhiên, và với $c < 0$, nó suy ra từ trường hợp $c > 0$ áp dụng cho $-X_n \xrightarrow{d} -X$. Phần 1, với $cX_n$ thay cho $X_n$ và hằng số 0, cho $Y_nX_n \xrightarrow{d} cX$.

Phần 3. Vì $y \mapsto \frac1y$ liên tục tại $c \ne 0$, ta có $\frac{1}{Y_n} \xrightarrow{\mathbb{P}} \frac1c$ (@exr:sdist-slutsky-quotient). Áp dụng phần 2 cho $\frac{1}{Y_n}$ và $X_n$.
:::

Định lý cần một giới hạn hằng cho $Y_n$. Với một giới hạn ngẫu nhiên, định lý sai, như lỗi hay gặp ở cuối mục này cho thấy. Evgeny Slutsky công bố kết quả này năm 1925, trong một bài báo về giới hạn của các dãy ngẫu nhiên [@slutsky1925].

## Trung bình chuẩn hóa Student của một phân phối bất kỳ

::: corollary cor:sdist-studentized-mean (Trung bình chuẩn hóa Student xấp xỉ chuẩn)
Cho $X_1, X_2, \ldots$ là i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2$, $0 < \sigma^2 < \infty$. Khi đó
$$ \frac{\sqrt n(\overline{X}_n - \mu)}{S_n} \xrightarrow{d} \mathcal{N}(0, 1) . $$
:::

::: proof
Theo định lý giới hạn trung tâm (@thm:clt), $Z_n = \frac{\sqrt n(\overline{X}_n - \mu)}{\sigma} \xrightarrow{d} Z$ với $Z$ chuẩn tắc. Tiếp theo, khai triển bình phương trong $S_n^2$:
$$ S_n^2 = \frac{n}{n - 1} \Big(\frac1n \sum_{i=1}^n X_i^2 - \overline{X}_n^2\Big) . $$
Các biến $X_i^2$ là i.i.d. với kỳ vọng hữu hạn $\sigma^2 + \mu^2$. Theo luật mạnh (@thm:strong-law), $\frac1n\sum_i X_i^2 \to \sigma^2 + \mu^2$ và $\overline{X}_n \to \mu$ hầu chắc chắn. Vậy $S_n^2 \to \sigma^2$ hầu chắc chắn, do đó cũng theo xác suất (@prop:as-implies-probability). Vì $|\sqrt u - 1| \le |u - 1|$ với $u \ge 0$, ta cũng có $\frac{S_n}{\sigma} \xrightarrow{\mathbb{P}} 1$. Phần 3 của @thm:sdist-slutsky cho $\frac{Z_n}{S_n/\sigma} \xrightarrow{d} Z$, và tỉ số này chính là trung bình chuẩn hóa Student.
:::

Hệ quả này là lý do khiến các khoảng $t$ và các kiểm định $t$ dùng được cho nhiều phân phối khác ngoài phân phối chuẩn. Với $n$ lớn, các điểm của $t(n - 1)$ và của $\mathcal{N}(0, 1)$ gần nhau (@cor:sdist-t-limit), và cả hai đều mô tả tốt trung bình chuẩn hóa Student. Hệ quả không nói gì về tốc độ. @fig:sdist-slutsky cho thấy với dữ liệu lệch, tốc độ có thể chậm.

::: figure fig:sdist-slutsky {fig=p2-sdist-slutsky width=1}
Hàm phân phối của trung bình chuẩn hóa Student $\frac{\sqrt n(\overline{X} - \mu)}{S}$ cho các mẫu mũ cỡ $n = 5, 20, 80$, mỗi hàm từ 40000 mẫu mô phỏng, cùng hàm chuẩn tắc $\Phi$ vẽ bằng nét đứt. Phân phối lệch về bên trái, vì một mẫu có trung bình nhỏ cũng thường có $S$ nhỏ. Khoảng cách lớn nhất đến $\Phi$ là 0.16, 0.07 và 0.03.
:::

Với phân phối mũ, $\mathbb{P}(T \le -1.96)$ với $n = 20$ vào khoảng 0.09, so với 0.025 của phân phối chuẩn. Đuôi trái quá nặng, vì lý do mà @fig:sdist-opening cho thấy: $\overline{X}$ và $S$ biến động cùng nhau, nên một $\overline{X}$ nhỏ bị chia cho một $S$ nhỏ. Sai số giảm như $\frac{1}{\sqrt n}$.

## Phương pháp delta

Đại lượng ta quan tâm thường là một hàm của kỳ vọng. Cường độ của một quá trình Poisson là $\frac1\mu$, trong đó $\mu$ là thời gian chờ trung bình, và phép biến đổi lôgarit thường được dùng cho dữ liệu dương. **Phương pháp delta** cho phân phối xấp xỉ của $g(\overline{X})$ bằng một khai triển Taylor bậc nhất.

::: proposition prop:sdist-delta-method (Phương pháp delta)
Cho $\sqrt n(Y_n - \theta) \xrightarrow{d} \mathcal{N}(0, \tau^2)$, và cho $g$ khả vi tại $\theta$. Khi đó
$$ \sqrt n\big(g(Y_n) - g(\theta)\big) \xrightarrow{d} \mathcal{N}\big(0, g'(\theta)^2\tau^2\big) . $$
Khi $g'(\theta) = 0$, giới hạn là điểm 0.
:::

::: proof
Định nghĩa $r(y) = \frac{g(y) - g(\theta)}{y - \theta} - g'(\theta)$ với $y \ne \theta$ và $r(\theta) = 0$. Vì $g$ khả vi tại $\theta$, $r$ liên tục tại $\theta$, và với mọi $y$
$$ g(y) - g(\theta) = \big(g'(\theta) + r(y)\big)(y - \theta) . $$
Trước hết, $Y_n \xrightarrow{\mathbb{P}} \theta$. Thật vậy, cận ở phần 2 của chứng minh @thm:sdist-slutsky, áp dụng cho $\sqrt n(Y_n - \theta)$, cho một $M$ với $\mathbb{P}(\sqrt n|Y_n - \theta| > M) < 2\eta$ với mọi $n$ đủ lớn, và $\mathbb{P}(|Y_n - \theta| > \varepsilon) \le \mathbb{P}(\sqrt n|Y_n - \theta| > M)$ khi $\sqrt n\,\varepsilon \ge M$. Tiếp theo, $r(Y_n) \xrightarrow{\mathbb{P}} 0$: với $\varepsilon > 0$, chọn $\delta > 0$ sao cho $|r(y)| < \varepsilon$ khi $|y - \theta| < \delta$; khi đó $\mathbb{P}(|r(Y_n)| \ge \varepsilon) \le \mathbb{P}(|Y_n - \theta| \ge \delta) \to 0$. Bây giờ
$$ \sqrt n\big(g(Y_n) - g(\theta)\big) = \big(g'(\theta) + r(Y_n)\big) \cdot \sqrt n(Y_n - \theta) , $$
và phần 2 của @thm:sdist-slutsky, với thừa số $g'(\theta) + r(Y_n) \xrightarrow{\mathbb{P}} g'(\theta)$, cho giới hạn $g'(\theta)W$ với $W \sim \mathcal{N}(0, \tau^2)$. Theo @thm:normal-affine, $g'(\theta)W \sim \mathcal{N}(0, g'(\theta)^2\tau^2)$.
:::

@fig:sdist-delta cho thấy ý tưởng. Gần $\theta$, đồ thị của $g$ gần với tiếp tuyến của nó, và một phân phối hẹp quanh $\theta$ chỉ “nhìn thấy” phần này của đồ thị. Tiếp tuyến là một ánh xạ tuyến tính, biến một phân phối chuẩn thành một phân phối chuẩn với độ lệch chuẩn nhân với $|g'(\theta)|$.

::: figure fig:sdist-delta {fig=p2-sdist-delta width=1}
Đồ thị của $g(y) = \ln y$ gần $\theta = 2$ cùng tiếp tuyến của nó. Bên dưới trục ngang là mật độ của $Y \sim \mathcal{N}(2, 0.2^2)$. Bên trái trục đứng là mật độ của $g(Y)$, nét liền, và mật độ chuẩn có kỳ vọng $\ln 2$ và độ lệch chuẩn $|g'(2)| \cdot 0.2 = 0.1$ mà phương pháp delta cho, nét đứt. Hai đường cong chênh nhau không quá 0.17 về chiều cao, trên một đỉnh cao 4.0.
:::

::: example ex:sdist-rate (Ước lượng một tốc độ)
Sara ghi lại thời gian giữa các chuyến xe buýt ở một trạm. Sara mô hình hóa chúng là i.i.d. có phân phối mũ với tốc độ $\lambda$, nên $\mu = \frac1\lambda$ và $\sigma^2 = \frac{1}{\lambda^2}$. Ước lượng tốc độ của Sara là $\frac{1}{\overline{X}}$. Theo định lý giới hạn trung tâm, $\sqrt n(\overline{X} - \mu) \xrightarrow{d} \mathcal{N}(0, \sigma^2)$, và với $g(y) = \frac1y$, ta có $g'(\mu) = -\frac{1}{\mu^2} = -\lambda^2$. Phương pháp delta cho
$$ \sqrt n\Big(\frac{1}{\overline{X}} - \lambda\Big) \xrightarrow{d} \mathcal{N}\Big(0, \lambda^4 \cdot \frac{1}{\lambda^2}\Big) = \mathcal{N}(0, \lambda^2) . $$
Với $n = 50$ thời gian chờ và trung bình 4 phút, ước lượng là 0.25 chuyến xe mỗi phút với sai số chuẩn xấp xỉ $\frac{0.25}{\sqrt{50}} \approx 0.035$.
:::

## Phân vị mẫu

Cùng ý tưởng đó cho phân phối của một phân vị mẫu khi mẫu lớn. Cho $F$ là hàm phân phối của phân phối, và cho $\xi_p = F^{-1}(p)$ là phân vị bậc $p$ của nó (@def:quantile-function). Phân vị mẫu $\hat\xi_p$ là thống kê thứ tự $X_{(\lceil np \rceil)}$ (@def:desc-order-statistics).

::: proposition prop:sdist-quantile-asymptotic (Phân vị mẫu xấp xỉ chuẩn)
Cho $X_1, X_2, \ldots$ là i.i.d. với hàm phân phối $F$, cho $0 < p < 1$, và cho $F$ có một mật độ $f$ liên tục và dương tại $\xi_p$. Khi đó
$$ \sqrt n(\hat\xi_p - \xi_p) \xrightarrow{d} \mathcal{N}\Big(0, \frac{p(1 - p)}{f(\xi_p)^2}\Big) . $$
:::

Ta phát biểu mệnh đề mà không chứng minh [@vandervaart1998, Corollary 21.5]. Ý tưởng là: $\hat\xi_p \le \xi_p + \frac{x}{\sqrt n}$ khi có ít nhất $\lceil np \rceil$ trong các $X_i$ không vượt quá $\xi_p + \frac{x}{\sqrt n}$, một số đếm nhị thức với xác suất khoảng $p + f(\xi_p)\frac{x}{\sqrt n}$, và định lý giới hạn trung tâm áp dụng cho số đếm này.

Với trung vị của một mẫu chuẩn, $f(\mu) = \frac{1}{\sigma\sqrt{2\pi}}$ và phương sai của giới hạn là $\frac{\pi}{2}\sigma^2$, so với $\sigma^2$ của trung bình: trung vị cần khoảng 1.57 lần số quan sát để đạt cùng độ chính xác. Với dữ liệu có đuôi nặng, thứ tự này có thể đảo ngược (@exr:sdist-median).

::: pitfall pit:sdist-slutsky-constant (Định lý Slutsky cần một giới hạn hằng)
Cho $Z$ chuẩn tắc, $X_n = Z$ và $Y_n = -Z$ với mọi $n$. Khi đó $X_n \xrightarrow{d} Z$ và $Y_n \xrightarrow{d} Z$, vì $-Z$ có cùng phân phối với $Z$. Nhưng $X_n + Y_n = 0$, trong khi $Z + Z = 2Z$ có phân phối $\mathcal{N}(0, 4)$. Định lý Slutsky tránh được điều này vì một giới hạn là hằng số sẽ xác định phân phối đồng thời.
:::

::: check chk:sdist-large-samples
1. Cho $X_n \xrightarrow{d} \mathcal{N}(0, 1)$ và $Y_n \xrightarrow{\mathbb{P}} 3$. Tìm các phân phối giới hạn của $X_n + Y_n$ và của $Y_nX_n$.
2. Với một phân phối Poisson có kỳ vọng $\mu$, hãy dùng phương pháp delta để tìm phân phối giới hạn của $\sqrt n(\sqrt{\overline{X}} - \sqrt\mu)$. Phương sai có gì đặc biệt?
3. Dữ liệu của Minh đến từ phân phối đều trên $[0, 1]$. Hãy cho biết phương sai tiệm cận của trung vị mẫu, và so sánh nó với phương sai $\frac{1}{12}$ của một quan sát, cũng là phương sai tiệm cận của trung bình mẫu đã đổi thang.
:::
