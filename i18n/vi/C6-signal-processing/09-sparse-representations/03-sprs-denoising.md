---
title: "Loại bỏ nhiễu bằng một ngưỡng"
source: content/C6-signal-processing/09-sparse-representations/03-sprs-denoising.md
source_hash: "0101178c"
translator: agent
reviewed_by: ""
---

Một bộ lọc làm trơn loại bỏ được nhiễu, nhưng nó cũng làm mờ các bước nhảy. Bây giờ ta dùng một cơ sở mà trong đó tín hiệu có ít hệ số lớn. Còn nhiễu thì trải đều trên mọi hệ số.

Cho $y = f + \sigma z$, trong đó $f \in \mathbb{R}^N$ là tín hiệu, $\sigma > 0$ và $z_1, \dots, z_N$ là các biến chuẩn tắc độc lập. Đây là nhiễu trắng (@def:ltis-white-noise). Cho $g_1, \dots, g_N$ là một cơ sở trực chuẩn của $\mathbb{R}^N$, và cho $\theta_i = \langle g_i, f \rangle$. Các hệ số của $y$ là $c_i = \theta_i + \sigma w_i$ với $w_i = \langle g_i, z \rangle$. Mỗi $w_i$ là một tổng của các biến chuẩn độc lập, với phương sai $\sum_n g_i(n)^2 = 1$, nên nó cũng có phân phối chuẩn tắc (@ex:jd-normal-sum).

Nếu biết một mức mà nhiễu hiếm khi vượt quá, ta có thể đặt bằng $0$ những gì nằm dưới mức đó.

::: proposition prop:sprs-largest-noise (Số lớn nhất trong N biến chuẩn) {lean="none: the bound for the largest of N normal variables needs the Mills ratio bound for the Gaussian tail, which Mathlib does not have"}
Cho $N \ge 2$ và cho $w_1, \dots, w_N$ là các biến chuẩn tắc. Khi đó
$$ \mathbb{P}\Big( \max_i |w_i| > \sqrt{2 \log N} \Big) \le \frac{1}{\sqrt{\pi \log N}} . $$ {#eq:sprs-largest-noise}
:::

Chứng minh chặn đuôi của một biến chuẩn và cộng $N$ cận như vậy (@exr:sprs-largest-noise). Nó không cần tính độc lập. Với $N = 1024$, mức là $3.7233$ và cận là $0.2143$. Với các biến độc lập, xác suất này là $0.1824$.

Cho $\lambda = \sigma \sqrt{2 \log N}$. **Lấy ngưỡng sóng con** là áp dụng [[soft-thresholding|ngưỡng mềm]] (@def:prox-soft-thresholding) ở mức $\lambda$ cho các hệ số trong một cơ sở sóng con:
$$ \hat f = \sum_i S_\lambda(c_i) \, g_i , \qquad S_\lambda(c) = \operatorname{sign}(c) \max(|c| - \lambda, 0) . $$ {#eq:sprs-threshold}
Theo @prop:prox-soft-thresholding, quy tắc này làm cho $\frac12 \lVert u - c \rVert^2 + \lambda \lVert u \rVert_1$ nhỏ nhất theo $u$.

## So sánh với một nhà tiên tri (oracle)

Một quy tắc như vậy có thể tốt đến đâu? Giả sử một *nhà tiên tri* cho ta biết những $\theta_i$ nào có $|\theta_i| > \sigma$. Ta giữ $c_i$ với các chỉ số này, mỗi hệ số có sai số bình phương trung bình $\sigma^2$. Ta đặt $0$ cho các hệ số còn lại, với sai số $\theta_i^2$. Tổng cộng là $\sum_i \min(\theta_i^2, \sigma^2)$. Không cách chọn chỉ số nào được định ra trước khi thấy dữ liệu cho một trung bình nhỏ hơn. Nếu bỏ qua một số hạng thêm cỡ $\sigma^2 \log N$, phép lấy ngưỡng chỉ kém hơn khoảng $2 \log N$ lần.

::: theorem thm:sprs-oracle (Donoho và Johnstone) {lean="none: Donoho and Johnstone's oracle bound needs the risk of soft thresholding for a normal variable with Gaussian integrals, which Mathlib does not give as a short proof"}
Cho $N \ge 2$, $c_i = \theta_i + \sigma w_i$ với các biến chuẩn tắc $w_1, \dots, w_N$, và $\lambda = \sigma \sqrt{2 \log N}$. Khi đó
$$ \mathbb{E} \sum_{i=1}^{N} \big( S_\lambda(c_i) - \theta_i \big)^2 \le (2 \log N + 1) \Big( \sigma^2 + \sum_{i=1}^{N} \min(\theta_i^2, \sigma^2) \Big) . $$ {#eq:sprs-oracle}
:::

::: proof
Chia $c$, $\theta$ và $\lambda$ cho $\sigma$, ta có thể giả sử $\sigma = 1$ và $\lambda = \sqrt{2 \log N}$. Cho $w$ là một biến chuẩn tắc, $\theta \in \mathbb{R}$ và $R(\theta) = \mathbb{E}(S_\lambda(\theta + w) - \theta)^2$. Ta chứng minh hai cận.

Thứ nhất, $R(\theta) \le 1 + \lambda^2$. Viết $S_\lambda(\theta + w) = \theta + w - b(w)$. Ở đây $b(w)$ là $\theta + w$ được cắt tại $\pm \lambda$, nên $|b| \le \lambda$, và $b$ là một hàm tăng. Vậy $w \, (b(w) - b(0)) \ge 0$, và cùng với $\mathbb{E} w = 0$ ta được $\mathbb{E}\, w b(w) \ge 0$. Do đó
$$ R(\theta) = \mathbb{E}(w - b(w))^2 = 1 - 2 \, \mathbb{E} \, w b(w) + \mathbb{E} \, b(w)^2 \le 1 + \lambda^2 . $$ {#eq:sprs-risk-large}

Thứ hai, $R(\theta) \le \frac1N + \theta^2$. Để có điều này, ta chứng tỏ
$$ (S_\lambda(\theta + w) - \theta)^2 \le \max\big( S_\lambda(w)^2, \theta^2 \big) . $$ {#eq:sprs-risk-cases}
Nếu $S_\lambda(\theta + w) = 0$, vế trái là $\theta^2$. Nếu $\theta + w > \lambda$, vế trái là $(w - \lambda)^2$. Với $w \ge \lambda$ số này là $S_\lambda(w)^2$, và với $w < \lambda$ ta có $0 < \lambda - w < \theta$, nên nó nhỏ hơn $\theta^2$. Trường hợp $\theta + w < -\lambda$ là đối xứng. Còn lại là chặn $\mathbb{E} S_\lambda(w)^2$. Cho $\varphi$ là mật độ chuẩn tắc. Với $u \ge 0$, $\varphi(\lambda + u) = e^{-\lambda^2/2} e^{-\lambda u} \varphi(u) \le \frac1N \varphi(u)$, nên
$$ \mathbb{E} S_\lambda(w)^2 = 2 \int_0^\infty u^2 \varphi(\lambda + u) \, du \le \frac2N \int_0^\infty u^2 \varphi(u) \, du = \frac1N . $$ {#eq:sprs-risk-zero}

Gộp lại, $R(\theta) \le (1 + \lambda^2) \big( \frac1N + \min(\theta^2, 1) \big)$: dùng cận thứ nhất cho $|\theta| > 1$ và cận thứ hai cho $|\theta| \le 1$. Tổng theo $i$ là khẳng định cần chứng minh, vì $1 + \lambda^2 = 2 \log N + 1$.
:::

Chẳng hạn, cho $N = 1024$, $\sigma = 1$, và cho $20$ hệ số bằng $8$ còn các hệ số khác bằng $0$. Dữ liệu thô có sai số bình phương trung bình $1024$. Phép lấy ngưỡng có sai số $1004 \cdot 0.000021 + 20 \cdot 14.8629 = 297.3$, và định lý cho $14.863 \cdot 21 = 312.1$. Nhà tiên tri có sai số $20$. Vậy gần như toàn bộ sai số đến từ các hệ số lớn: ngưỡng mềm dời mỗi hệ số này một đoạn $\lambda$ về phía $0$.

## Chương trình

Trong thực tế ta không biết $\sigma$. Mức mịn nhất chứa một nửa số hệ số, và với một tín hiệu có ít bước nhảy thì hầu hết chúng gần như chỉ là nhiễu. Với một biến chuẩn có kỳ vọng $0$ và độ lệch chuẩn $\sigma$, trung vị của độ lớn là $0.6745\,\sigma$. Vậy [[median|trung vị]] của các độ lớn ở mức này, chia cho $0.6745$, là một ước lượng của $\sigma$.

::: algorithm alg:sprs-denoise (Lấy ngưỡng sóng con với mức được ước lượng)
`Haar` trả về các hệ số trong cơ sở Haar của $\mathbb{R}^n$ với $n$ là một lũy thừa của $2$. Đầu tiên là hệ số của vectơ hằng, hệ số này không bị thay đổi, và mức mịn nhất chiếm nửa thứ hai.

```go file=examples/C6/sparse/sparse.go region=denoise
n := len(y)
c := Haar(y)
sigma = Median(c[n/2:]) / 0.6745
level = sigma * math.Sqrt(2*math.Log(float64(n)))
for i := 1; i < n; i++ {
    c[i] = Soft(c[i], level)
}
return InverseHaar(c), sigma, level
```
:::

::: example ex:sprs-block (Tám giá trị tính bằng tay)
Cho $y = (3, 5, 4, 8, 13, 11, 7, 5)$ và lấy mức $2$. Các hệ số là $\frac{56}{\sqrt8} = 19.80$ cho vectơ hằng, $\frac{20 - 36}{\sqrt8} = -5.66$, rồi $\frac{8 - 12}{2} = -2$ và $\frac{24 - 12}{2} = 6$. Ở mức mịn nhất chúng là $\frac{1}{\sqrt2}(-2, -4, 2, 2) = (-1.41, -2.83, 1.41, 1.41)$.

Phép lấy ngưỡng cho $-3.66$, rồi $0$ và $4$, rồi $(0, -0.83, 0, 0)$. Phép biến đổi ngược là
$$ \hat f = (5.71, 5.71, 5.12, 6.29, 10.29, 10.29, 6.29, 6.29) . $$
Trung bình $7$ được giữ nguyên, và các chênh lệch nhỏ đã biến mất.
:::

@fig:sprs-threshold cho thấy chương trình làm việc trên một bản ghi dài hơn.

::: figure fig:sprs-threshold {fig=c6-sprs-threshold width=0.95}
Bên trái: tín hiệu của @fig:sprs-coefficients tại $1024$ điểm với nhiễu có $\sigma = 0.5$. Ở giữa: các hệ số Haar của nó và mức $\pm 1.85$. Hệ số của vectơ hằng và bảy hệ số khác có độ lớn trên $8$ không được vẽ. Bên phải: kết quả, với tín hiệu có màu xám.
:::

Chương trình ước lượng $\sigma$ là $0.4966$. Nó giữ $21$ trong số $1023$ hệ số mà nó kiểm tra. Bình phương sai số giảm từ $253.7$ xuống $73.5$. Cận với nhà tiên tri @eq:sprs-oracle với $\sigma$ thật cho $128.4$ đối với trung bình của nó. Kết quả có dạng bậc thang ở nơi tín hiệu là một đoạn dốc.

::: check chk:sprs-denoising
1. Phương pháp trả về gì nếu mọi hệ số trừ hệ số đầu tiên đều nằm dưới mức ngưỡng?
2. Với một hệ số lớn hơn $\lambda$ nhiều, ngưỡng mềm thay đổi nó một lượng bằng bao nhiêu?
3. Bản ghi trong @fig:sprs-threshold có $\lambda = 1.85$. $\lambda$ trở thành bao nhiêu nếu ta nhân bản ghi với $10$?
4. Vì sao độ lệch chuẩn của các hệ số ở mức mịn nhất cho một ước lượng của $\sigma$ kém hơn so với trung vị?
:::
