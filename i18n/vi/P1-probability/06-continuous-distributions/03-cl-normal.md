---
title: Phân phối chuẩn
source: content/P1-probability/06-continuous-distributions/03-cl-normal.md
source_hash: "e27dfa8f"
translator: agent
reviewed_by: ""
---

Một người khảo sát đo một góc mười lần và nhận được mười số hơi khác nhau. Sai số đến từ nhiều nguyên nhân nhỏ. Phần lớn sai số nhỏ, sai số lớn thì hiếm, và sai số dương và âm có khả năng như nhau. Năm 1809, Carl Friedrich Gauss đặt câu hỏi: phân phối sai số nào làm cho trung bình của các phép đo là ước lượng tốt nhất [@gauss1809]. Câu trả lời của ông là một mật độ tỉ lệ với $e^{-x^2 / (2\sigma^2)}$, đường cong hình chuông. Chương 11 giải thích vì sao phân phối này xuất hiện thường xuyên đến vậy.

## Định nghĩa

::: definition def:normal-law (Phân phối chuẩn)
Cho $\mu \in \mathbb{R}$ và $\sigma > 0$. Một biến ngẫu nhiên $X$ có **phân phối chuẩn** với các tham số $\mu$ và $\sigma^2$ nếu nó có mật độ
$$ f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp\Big( -\frac{(x - \mu)^2}{2 \sigma^2} \Big) , \qquad x \in \mathbb{R} . $$ {#eq:cl-normal-density}
Ta viết $X \sim \mathcal{N}(\mu, \sigma^2)$. Phân phối $\mathcal{N}(0, 1)$ là **phân phối chuẩn tắc**, và mật độ của nó là
$$ \varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2} . $$
:::

::: lean def:normal-law
:::

Phân phối chuẩn còn được gọi là phân phối Gauss. Chữ $Z$ thường dùng để chỉ một biến chuẩn tắc. Giáo trình giải tích đã gặp $\varphi$ như một ví dụ về tích phân suy rộng (@ex:tech-normal-density).

::: theorem thm:normal-density-integrates (Tích phân của mật độ chuẩn bằng 1)
Với mọi $\mu \in \mathbb{R}$ và $\sigma > 0$, hàm $f$ trong @eq:cl-normal-density thỏa mãn $\int_{-\infty}^{\infty} f(x) \, dx = 1$.
:::

::: proof
Hàm $f$ dương và liên tục. Đổi biến $x = \mu + \sigma \sqrt 2 \, u$ trên một khoảng bị chặn (@cor:ftc-linear-substitution). Khi đó $(x - \mu)^2 / (2\sigma^2) = u^2$ và $dx = \sigma \sqrt 2 \, du$, nên với $a < b$
$$ \int_a^b f(x) \, dx = \frac{\sigma \sqrt 2}{\sigma \sqrt{2\pi}} \int_{a'}^{b'} e^{-u^2} \, du = \frac{1}{\sqrt \pi} \int_{a'}^{b'} e^{-u^2} \, du , $$
với $a' = (a - \mu)/(\sigma\sqrt2)$ và $b' = (b - \mu)/(\sigma\sqrt2)$. Khi $a \to -\infty$ và $b \to \infty$, ta cũng có $a' \to -\infty$ và $b' \to \infty$. Vế phải tiến tới $\frac{1}{\sqrt\pi} \cdot \sqrt\pi = 1$ theo tích phân Gauss @eq:tech-gaussian (@thm:gaussian-integral).
:::

::: lean thm:normal-density-integrates
:::

Vậy $f$ là một mật độ, và theo @thm:quantile-transform có một biến ngẫu nhiên với mật độ này. Mật độ đối xứng qua $\mu$, đạt giá trị lớn nhất $1/(\sigma\sqrt{2\pi})$ tại $\mu$, và giảm nhanh ở cả hai phía. Đạo hàm cấp hai của nó là $f''(x) = \sigma^{-4} \big( (x - \mu)^2 - \sigma^2 \big) f(x)$, nên đường cong chuyển từ lõm sang lồi tại hai điểm $\mu \pm \sigma$. Trong @fig:cl-normal-family, $\mu$ dịch chuyển quả chuông, còn $\sigma$ làm nó rộng hơn và thấp hơn.

::: figure fig:cl-normal-family {fig=p1-normal-family width=1}
Các mật độ chuẩn. (a) $\mathcal{N}(\mu, 1)$ với $\mu = -2$, 0 và 2: cùng một quả chuông được dịch dọc theo trục. (b) $\mathcal{N}(0, \sigma^2)$ với $\sigma = \frac12$, 1 và 2. Độ cao tại tâm là $1/(\sigma\sqrt{2\pi})$, nên $\sigma$ nhỏ cho một quả chuông hẹp và cao, còn $\sigma$ lớn cho một quả chuông rộng và dẹt.
:::

Ví dụ về các biến gần với phân phối chuẩn:

- sai số của một phép đo cẩn thận;
- chiều cao của một phụ nữ trưởng thành, chọn ngẫu nhiên trong một nước đông dân;
- tổng các số hiện trên 100 con xúc xắc (Chương 11 giải thích vì sao);
- vị trí của một hạt nhỏ trong chất lỏng sau một khoảng thời gian, theo một trục.

Một phản ví dụ: thu nhập của một người chọn ngẫu nhiên. Mật độ có một đuôi dài về bên phải và không đối xứng. Phân phối lôga chuẩn trong @sec:cl-normal-functions mô tả thu nhập tốt hơn.

## Kỳ vọng, phương sai và các ánh xạ affine

::: proposition prop:cl-standard-normal-moments (Kỳ vọng và phương sai của phân phối chuẩn tắc)
Nếu $Z \sim \mathcal{N}(0, 1)$ thì $\mathbb{E}[Z] = 0$ và $\operatorname{Var}(Z) = 1$.
:::

::: proof
Trước hết, $\int_0^b z \varphi(z) \, dz = \frac{1}{\sqrt{2\pi}} \big( 1 - e^{-b^2/2} \big) \to \frac{1}{\sqrt{2\pi}}$, vì $-\varphi$ có đạo hàm $z \varphi(z)$. Do tính đối xứng, $\int_{-\infty}^\infty |z| \varphi(z) \, dz = \frac{2}{\sqrt{2\pi}}$ hữu hạn, nên $Z$ có kỳ vọng. Hàm $z \varphi(z)$ là hàm lẻ, nên tích phân của nó trên $[-b, b]$ bằng 0, và $\mathbb{E}[Z] = 0$.

Với mômen cấp hai, tích phân từng phần trên $[-b, b]$ với các thừa số $z$ và $z \varphi(z) = (-\varphi)'(z)$:
$$ \int_{-b}^{b} z^2 \varphi(z) \, dz = \big[ -z \varphi(z) \big]_{-b}^{b} + \int_{-b}^{b} \varphi(z) \, dz = -2b \varphi(b) + \int_{-b}^{b} \varphi(z) \, dz . $$
Khi $b \to \infty$, $b \varphi(b) \to 0$, vì $b e^{-b^2/2} \le b e^{-b} \to 0$ với $b \ge 2$ (@prop:exp-dominates-polynomials). Tích phân cuối tiến tới 1 theo @thm:normal-density-integrates. Vậy $\mathbb{E}[Z^2] = 1$ theo @thm:lotus, và $\operatorname{Var}(Z) = 1 - 0^2 = 1$.
:::

::: lean prop:cl-standard-normal-moments
:::

Mọi phân phối chuẩn đều là phân phối chuẩn tắc đã được dịch chuyển và co giãn.

::: theorem thm:normal-affine (Ánh xạ affine của các biến chuẩn)
Cho $X \sim \mathcal{N}(\mu, \sigma^2)$, và cho $a \neq 0$ và $b$ là các số thực. Khi đó
$$ aX + b \sim \mathcal{N}(a\mu + b, \, a^2 \sigma^2) . $$
Nói riêng, $Z = (X - \mu)/\sigma \sim \mathcal{N}(0, 1)$, và nếu $Z \sim \mathcal{N}(0, 1)$ thì $\mu + \sigma Z \sim \mathcal{N}(\mu, \sigma^2)$.
:::

::: proof
Áp dụng @thm:density-transform với $I = \mathbb{R}$, nơi mật độ $f$ của $X$ liên tục, và $g(x) = ax + b$, với $g'(x) = a \neq 0$. Khi đó $J = \mathbb{R}$, $h(y) = (y - b)/a$ và $\lvert h'(y) \rvert = 1/\lvert a \rvert$. Vậy $Y = aX + b$ có mật độ
$$ f_Y(y) = \frac{1}{\lvert a \rvert \sigma \sqrt{2\pi}} \exp\Big( -\frac{\big( (y - b)/a - \mu \big)^2}{2\sigma^2} \Big) = \frac{1}{\lvert a \rvert \sigma \sqrt{2\pi}} \exp\Big( -\frac{(y - a\mu - b)^2}{2 a^2 \sigma^2} \Big) , $$
vì $\big( (y - b)/a - \mu \big)^2 = (y - b - a\mu)^2 / a^2$. Đây là @eq:cl-normal-density với kỳ vọng $a\mu + b$ và độ lệch chuẩn $\lvert a \rvert \sigma$. Hai trường hợp đặc biệt là $a = 1/\sigma$, $b = -\mu/\sigma$ và $a = \sigma$, $b = \mu$.
:::

::: lean thm:normal-affine
:::

Với $X = \mu + \sigma Z$, tính tuyến tính và @prop:variance-formula cho $\mathbb{E}[X] = \mu$ và $\operatorname{Var}(X) = \sigma^2$. Vậy các tham số của $\mathcal{N}(\mu, \sigma^2)$ là kỳ vọng và phương sai của nó, và $\sigma$ là độ lệch chuẩn của nó.

## Hàm phân phối

::: definition def:standard-normal-cdf (Hàm phân phối chuẩn tắc)
Hàm phân phối của $\mathcal{N}(0, 1)$ là
$$ \Phi(x) = \int_{-\infty}^{x} \varphi(t) \, dt = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} \, dt , \qquad x \in \mathbb{R} . $$
:::

::: lean def:standard-normal-cdf
:::

Do tính đối xứng của $\varphi$, $\Phi(0) = \frac12$ và $\Phi(-x) = 1 - \Phi(x)$. Theo @thm:normal-affine, mọi xác suất của phân phối chuẩn đều là một giá trị của $\Phi$: nếu $X \sim \mathcal{N}(\mu, \sigma^2)$ thì
$$ \mathbb{P}(a < X \le b) = \mathbb{P}\Big( \frac{a - \mu}{\sigma} < Z \le \frac{b - \mu}{\sigma} \Big) = \Phi\Big( \frac{b - \mu}{\sigma} \Big) - \Phi\Big( \frac{a - \mu}{\sigma} \Big) . $$ {#eq:cl-normal-standardize}
Hàm $\Phi$ không có công thức qua các hàm sơ cấp. Đây là một định lý của đại số vi phân, và ta không chứng minh nó. Vì vậy $\Phi$ được lấy từ bảng hoặc từ chương trình. Phần mềm thường cho hàm sai số $\operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_0^x e^{-t^2} \, dt$. Phép đổi biến $t = u/\sqrt2$ cho mối liên hệ
$$ \Phi(x) = \frac12 \Big( 1 + \operatorname{erf}\Big( \frac{x}{\sqrt 2} \Big) \Big) . $$ {#eq:cl-phi-erf}
Sau đây là một bảng ngắn. Với $x$ âm, dùng $\Phi(-x) = 1 - \Phi(x)$.

| $x$ | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.25 |
|---|---|---|---|---|---|---|
| $\Phi(x)$ | 0.5000 | 0.5987 | 0.6915 | 0.7734 | 0.8413 | 0.8944 |

| $x$ | 1.5 | 1.645 | 1.96 | 2 | 2.5 | 3 |
|---|---|---|---|---|---|---|
| $\Phi(x)$ | 0.9332 | 0.9500 | 0.9750 | 0.9772 | 0.9938 | 0.9987 |

Bảng cho quy tắc 68, 95 và 99.7. Với $X \sim \mathcal{N}(\mu, \sigma^2)$ và $k > 0$, @eq:cl-normal-standardize cho $\mathbb{P}(\lvert X - \mu \rvert \le k\sigma) = \Phi(k) - \Phi(-k) = 2\Phi(k) - 1$. Với $k = 1$, 2 và 3, giá trị này vào khoảng 0.683, 0.954 và 0.997 (@fig:cl-normal-68-95). Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) chỉ cho cận $1 - \frac19 \approx 0.89$ với $k = 3$, vì nó đúng cho mọi phân phối có phương sai.

::: figure fig:cl-normal-68-95 {fig=p1-normal-68-95 width=1}
Mật độ chuẩn với các diện tích trong phạm vi một, hai và ba độ lệch chuẩn quanh kỳ vọng được tô bóng. (a) $\mathbb{P}(\lvert X - \mu \rvert \le \sigma) \approx 0.683$. (b) $\mathbb{P}(\lvert X - \mu \rvert \le 2\sigma) \approx 0.954$. (c) $\mathbb{P}(\lvert X - \mu \rvert \le 3\sigma) \approx 0.997$.
:::

## Tính hàm phân phối

Một chương trình tìm $\Phi(x)$ như thế nào? Với $x \ge 0$, $\Phi(x) = \frac12 + \int_0^x \varphi(t) \, dt$, và tích phân này lấy trên một khoảng bị chặn với hàm dưới dấu tích phân trơn. Công thức Simpson (@def:simpson-rule) tính được nó. Gói `examples/P1/normalcdf` làm việc này. Hàm `Simpson` của nó dùng các trọng số $1, 4, 2, 4, \ldots, 2, 4, 1$.

```go file=examples/P1/normalcdf/normalcdf.go region=simpson
h := (b - a) / float64(n)
s := f(a) + f(b)
for k := 1; k < n; k++ {
    if k%2 == 1 {
        s += 4 * f(a+float64(k)*h) // the odd nodes
    } else {
        s += 2 * f(a+float64(k)*h) // the even nodes inside
    }
}
```

Hàm `Phi` lấy tích phân mật độ từ 0 đến $x$, và dùng tính đối xứng cho $x$ âm.

```go file=examples/P1/normalcdf/normalcdf.go region=phi
if x < 0 {
    return 1 - Phi(-x, n) // the symmetry Phi(-x) = 1 - Phi(x)
}
return 0.5 + Simpson(Density, 0, x, n)
```

Thư viện Go có hàm sai số, và @eq:cl-phi-erf biến nó thành một giá trị tham chiếu. Bảng sau cho khoảng cách giữa `Phi(x, n)` và giá trị tham chiếu $\Phi(x)$, với $n$ đoạn chia trên $[0, x]$.

| $n$ | $x = 1$ | $x = 2$ | $x = 3$ |
|---|---|---|---|
| 2 | $1.8 \cdot 10^{-4}$ | $3.6 \cdot 10^{-3}$ | $3.8 \cdot 10^{-2}$ |
| 4 | $1.1 \cdot 10^{-5}$ | $4.9 \cdot 10^{-5}$ | $1.7 \cdot 10^{-4}$ |
| 8 | $6.6 \cdot 10^{-7}$ | $2.5 \cdot 10^{-6}$ | $8.6 \cdot 10^{-6}$ |
| 16 | $4.1 \cdot 10^{-8}$ | $1.5 \cdot 10^{-7}$ | $5.5 \cdot 10^{-7}$ |
| 32 | $2.6 \cdot 10^{-9}$ | $9.2 \cdot 10^{-9}$ | $3.4 \cdot 10^{-8}$ |
| 64 | $1.6 \cdot 10^{-10}$ | $5.7 \cdot 10^{-10}$ | $2.1 \cdot 10^{-9}$ |

Từ $n = 8$ trở đi, mỗi lần nhân đôi $n$ thì sai số giảm khoảng 16 lần. Đây là thừa số $2^4$ mà cận sai số của công thức Simpson dự đoán (@thm:simpson-error). Ở đây $\varphi''''(t) = (t^4 - 6t^2 + 3) \varphi(t)$, và giá trị tuyệt đối lớn nhất của nó là $3\varphi(0) \approx 1.20$. Với $x = 3$ và $n = 64$, cận là $9.6 \cdot 10^{-8}$, trong khi sai số thật là $2.1 \cdot 10^{-9}$. @exr:cl-normalcdf-compute hỏi thêm về điều này.

::: example ex:cl-heights (Ví dụ mẫu: chiều cao)
Chiều cao của phụ nữ trưởng thành ở một nước gần với $\mathcal{N}(165, 7^2)$, tính bằng centimét. Tìm tỉ lệ phụ nữ cao hơn 180 cm, và chiều cao mà 90% phụ nữ không vượt quá.

Theo @eq:cl-normal-standardize, $\mathbb{P}(X > 180) = 1 - \Phi\big( \frac{180 - 165}{7} \big) = 1 - \Phi(2.14) \approx 1 - 0.984 = 0.016$. Vậy khoảng 1.6% phụ nữ cao hơn 180 cm. Với câu hỏi thứ hai, ta cần $x$ sao cho $\Phi\big( \frac{x - 165}{7} \big) = 0.9$. Bảng của một chương trình cho $\Phi(1.2816) \approx 0.9000$, nên $x = 165 + 7 \cdot 1.2816 \approx 174.0$ cm. Một quần thể thật không có phân phối chuẩn chính xác, và các đuôi xa của mô hình cần được dùng cẩn thận: mô hình gán một xác suất rất nhỏ nhưng dương cho chiều cao $-10$ cm.
:::

::: pitfall pit:cl-variance-or-sd (Phương sai hay độ lệch chuẩn)
Trong $\mathcal{N}(\mu, \sigma^2)$, tham số thứ hai là phương sai. Vậy $\mathcal{N}(0, 4)$ có độ lệch chuẩn 2, không phải 4, và với nó $\mathbb{P}(X > 2) = 1 - \Phi(1) \approx 0.16$. Một số sách và chương trình dùng $\sigma$ làm tham số thứ hai. Mathlib viết `gaussianReal μ v` với phương sai `v`, là một số thực không âm.
:::

::: check chk:cl-normal
1. Cho $X \sim \mathcal{N}(10, 4)$. Tìm $\mathbb{P}(X \le 13)$, $\mathbb{P}(8 < X \le 12)$ và $\mathbb{P}(X > 6)$.
2. Cho $Z \sim \mathcal{N}(0, 1)$. Tìm phân phối của $3 - 2Z$, và tìm $c$ sao cho $\mathbb{P}(\lvert Z \rvert \le c) = 0.95$.
3. Công thức Simpson với $n = 16$ đoạn chia có sai số $5.5 \cdot 10^{-7}$ tại $x = 3$. Dự đoán sai số với $n = 128$, và giải thích vì sao.
:::
