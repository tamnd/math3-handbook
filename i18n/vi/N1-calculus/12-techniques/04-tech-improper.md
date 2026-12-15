---
title: Tích phân suy rộng
source: content/N1-calculus/12-techniques/04-tech-improper.md
source_hash: "0befd6ad"
translator: agent
reviewed_by: ""
---

Tích phân Riemann của Chương 10 cần một hàm bị chặn trên một khoảng đóng và bị chặn. Hai câu hỏi tự nhiên phá vỡ cả hai điều kiện này. Diện tích nằm dưới $1/x^2$ từ 1 tới vô cùng là bao nhiêu? Diện tích nằm dưới $1/\sqrt x$ từ 0 tới 1, nơi hàm số không bị chặn, là bao nhiêu? Trong cả hai trường hợp, ta lấy tích phân trên một khoảng nhỏ hơn, nơi tích phân tồn tại, rồi cho khoảng đó lớn dần.

## Hai loại tích phân suy rộng

Hãy nhìn lại @fig:tech-improper-tail. Với mỗi $b > 1$,
$$ \int_1^b \frac{dx}{x^2} = \Big[ -\frac1x \Big]_1^b = 1 - \frac1b , \qquad \int_1^b \frac{dx}{x} = \ln b . $$
Khi $b \to \infty$, tích phân thứ nhất dần tới 1 và tích phân thứ hai tăng không bị chặn. Với hàm không bị chặn $1/\sqrt x$ trên $(0, 1]$, tích phân trên $[c, 1]$ tồn tại với mọi $c \in (0, 1)$, vì hàm số liên tục ở đó. @fig:tech-improper-singular cho thấy miền này.

::: figure fig:tech-improper-singular {fig=n1-improper-singular width=0.8}
Đồ thị của $1/\sqrt x$ trên $(0, 1]$, không bị chặn ở gần 0. Miền trên $[c, 1]$ với $c = 0.04$ được tô bóng, và diện tích của nó là $2 - 2\sqrt c = 1.6$. Khi $c \to 0^+$, diện tích dần tới 2, và cái gai mảnh ở gần trục thêm vào ngày càng ít.
:::

Nguyên hàm $2 \sqrt x$ cho $\int_c^1 dx/\sqrt x = 2 - 2 \sqrt c$, dần tới 2 khi $c \to 0^+$. Các giới hạn này chính là định nghĩa.

::: definition def:improper-integral (Tích phân suy rộng)
1. Cho $f$ là một hàm trên $[a, \infty)$, khả tích trên $[a, b]$ với mọi $b > a$. **Tích phân suy rộng** của $f$ từ $a$ tới $\infty$ là
$$ \int_a^\infty f = \lim_{b \to \infty} \int_a^b f , $$ {#eq:tech-improper-infinite}
khi giới hạn này tồn tại trong $\mathbb{R}$.
2. Cho $f$ là một hàm trên $(a, b]$, khả tích trên $[c, b]$ với mọi $c \in (a, b)$. Tích phân suy rộng của $f$ từ $a$ tới $b$ là
$$ \int_a^b f = \lim_{c \to a^+} \int_c^b f , $$ {#eq:tech-improper-singular}
khi giới hạn này tồn tại trong $\mathbb{R}$.

Các tích phân $\int_{-\infty}^b f$ và $\int_a^b f$ với một hàm trên $[a, b)$ được định nghĩa tương tự, với $a \to -\infty$ và với $c \to b^-$.
:::

Các giới hạn này là giới hạn của các hàm theo $b$ và theo $c$, như trong @def:limit-at-infinity và @def:one-sided-limit. Nếu $f$ khả tích trên $[a, b]$ theo nghĩa của Chương 10 thì @eq:tech-improper-singular cho cùng một số với tích phân Riemann. Thật vậy, $\lvert \int_a^b f - \int_c^b f \rvert = \lvert \int_a^c f \rvert \le B (c - a)$ với $B$ là một cận của $\lvert f \rvert$. Vậy ký hiệu $\int_a^b f$ không gây mâu thuẫn.

::: definition def:improper-converges (Sự hội tụ của tích phân suy rộng)
Một tích phân suy rộng *hội tụ* khi giới hạn trong @def:improper-integral tồn tại trong $\mathbb{R}$, và *phân kỳ* trong trường hợp ngược lại. Nếu tích phân của $\lvert f \rvert$ hội tụ thì tích phân của $f$ hội tụ *tuyệt đối*. Nếu $f$ suy rộng tại cả hai đầu của một khoảng $(a, b)$, trong đó $a$ có thể là $-\infty$ và $b$ có thể là $\infty$, hãy chọn một điểm $m \in (a, b)$. Khi đó $\int_a^b f$ hội tụ khi cả $\int_a^m f$ và $\int_m^b f$ đều hội tụ, và giá trị của nó là tổng của chúng.
:::

Giá trị trong phần cuối không phụ thuộc vào $m$, theo tính cộng tính của tích phân (@thm:integral-properties). Cùng quy tắc đó tách một khoảng tại một điểm bên trong nơi $f$ không bị chặn.

::: example ex:tech-power-integrals (Lũy thừa của x)
Cho $p$ là một số thực, với các lũy thừa thực của Chương 16 (@def:real-power).

1. Với $p \ne 1$ và $b > 1$, $\int_1^b x^{-p} \, dx = \frac{b^{1-p} - 1}{1 - p}$. Khi $b \to \infty$, $b^{1-p} \to 0$ nếu $p > 1$ và $b^{1-p} \to \infty$ nếu $p < 1$. Với $p = 1$ tích phân bằng $\ln b \to \infty$. Vậy $\int_1^\infty x^{-p} \, dx$ hội tụ khi và chỉ khi $p > 1$, và khi đó nó bằng $\frac{1}{p - 1}$.
2. Với $p \ne 1$ và $0 < c < 1$, $\int_c^1 x^{-p} \, dx = \frac{1 - c^{1-p}}{1 - p}$. Khi $c \to 0^+$, $c^{1-p} \to 0$ nếu $p < 1$ và $c^{1-p} \to \infty$ nếu $p > 1$. Với $p = 1$ tích phân bằng $-\ln c \to \infty$. Vậy $\int_0^1 x^{-p} \, dx$ hội tụ khi và chỉ khi $p < 1$, và khi đó nó bằng $\frac{1}{1 - p}$.
3. Vậy $\int_0^\infty x^{-p} \, dx$ phân kỳ với mọi $p$: luôn có một trong hai đầu không thỏa mãn.
:::

::: example ex:tech-exponential-tail (Một đuôi mũ)
Với $a > 0$, $\int_0^b e^{-ax} \, dx = \frac{1 - e^{-ab}}{a} \to \frac1a$ khi $b \to \infty$, nên $\int_0^\infty e^{-ax} \, dx = \frac1a$. Tương tự $\int_0^\infty \frac{dx}{1 + x^2} = \lim_{b \to \infty} \arctan b = \frac\pi2$, theo Chương 16. Theo tính đối xứng của $1/(1 + x^2)$, $\int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = \pi$.
:::

::: pitfall pit:tech-symmetric-limit
Với $\int_{-\infty}^{\infty} f$, hai đầu tiến ra vô cùng một cách độc lập. Hàm $f(x) = x$ có $\int_{-b}^{b} x \, dx = 0$ với mọi $b$, nhưng $\int_0^\infty x \, dx$ phân kỳ, nên $\int_{-\infty}^{\infty} x \, dx$ phân kỳ. Giới hạn của $\int_{-b}^{b} f$ là một khái niệm khác, giá trị chính, và nó có thể tồn tại khi tích phân phân kỳ.
:::

Tích phân của @pit:ftc-unbounded bây giờ là một tích phân suy rộng tại điểm bên trong 0. Mảnh $\int_0^1 dx/x^2$ của nó phân kỳ theo phần 2 của @ex:tech-power-integrals với $p = 2$. Vậy $\int_{-1}^{1} dx/x^2$ phân kỳ, và giá trị sai $-2$ đến từ một nguyên hàm vượt qua một điểm mà tại đó nó không tồn tại.

## So sánh

Hầu hết các tích phân suy rộng không có nguyên hàm dưới dạng biểu thức đóng. Khi đó ta xét sự hội tụ bằng cách so sánh với một tích phân đã biết. Với một hàm không âm, sự hội tụ chỉ phụ thuộc vào một cận, như với chuỗi có số hạng không âm (@prop:ser-nonneg-bounded).

::: proposition prop:improper-comparison (Tiêu chuẩn so sánh cho tích phân suy rộng)
Cho $f$ và $g$ là các hàm trên $[a, \infty)$, khả tích trên $[a, b]$ với mọi $b > a$, với $0 \le f(x) \le g(x)$ với mọi $x \ge a$.

1. Nếu $\int_a^\infty g$ hội tụ thì $\int_a^\infty f$ hội tụ, và $\int_a^\infty f \le \int_a^\infty g$.
2. Nếu $\int_a^\infty f$ phân kỳ thì $\int_a^\infty g$ phân kỳ.

Điều tương tự đúng với các hàm trên $(a, b]$ và tích phân suy rộng @eq:tech-improper-singular.
:::

::: proof
Đặt $F(b) = \int_a^b f$ và $G(b) = \int_a^b g$ với $b > a$. Vì $f \ge 0$, hàm $F$ tăng: với $b < b'$, $F(b') - F(b) = \int_b^{b'} f \ge 0$ theo tính thứ tự của @thm:integral-properties. Điều tương tự đúng với $G$, nên $G(b) \le \lim_{b' \to \infty} G(b') = \int_a^\infty g$ với mọi $b$. Theo tính thứ tự, $F(b) \le G(b) \le \int_a^\infty g$. Vậy $F$ tăng và bị chặn trên. Đặt $L = \sup_{b > a} F(b)$. Với $\varepsilon > 0$ có một $b_0$ với $F(b_0) > L - \varepsilon$, và với $b > b_0$ ta được $L - \varepsilon < F(b_0) \le F(b) \le L$. Vậy $F(b) \to L$ khi $b \to \infty$, đó là phần 1, với $L \le \int_a^\infty g$. Phần 2 là mệnh đề phản đảo của phần 1. Với các hàm trên $(a, b]$, hàm $c \mapsto \int_c^b f$ tăng khi $c$ giảm về $a$, và cùng chứng minh đó dùng được.
:::

::: lean prop:improper-comparison
:::

Chứng minh cho thấy nhiều hơn: với $f \ge 0$, tích phân $\int_a^\infty f$ hội tụ khi và chỉ khi các tích phân $\int_a^b f$ bị chặn. Hội tụ tuyệt đối kéo theo hội tụ, như với chuỗi (@prop:absolute-implies-convergent).

::: proposition prop:tech-absolute-convergence (Hội tụ tuyệt đối kéo theo hội tụ)
Cho $f$ khả tích trên $[a, b]$ với mọi $b > a$. Nếu $\int_a^\infty \lvert f \rvert$ hội tụ thì $\int_a^\infty f$ hội tụ, và $\big\lvert \int_a^\infty f \big\rvert \le \int_a^\infty \lvert f \rvert$.
:::

::: proof
Hàm $\lvert f \rvert$ khả tích trên mọi $[a, b]$ theo @thm:integral-properties, và $f + \lvert f \rvert$ cũng vậy. Ta có $0 \le f + \lvert f \rvert \le 2 \lvert f \rvert$. Theo @prop:improper-comparison, $\int_a^\infty (f + \lvert f \rvert)$ hội tụ. Khi đó $\int_a^b f = \int_a^b (f + \lvert f \rvert) - \int_a^b \lvert f \rvert$ có giới hạn khi $b \to \infty$. Bất đẳng thức suy ra từ $-\lvert f \rvert \le f \le \lvert f \rvert$ và tính thứ tự, khi qua giới hạn.
:::

::: example ex:tech-comparisons (Các phép so sánh)
1. Với $x \ge 1$, $0 \le e^{-x^2} \le e^{-x}$, vì $x^2 \ge x$ và $\exp$ tăng. Theo @ex:tech-exponential-tail, $\int_1^\infty e^{-x^2} \, dx$ hội tụ, và nó không vượt quá $\int_1^\infty e^{-x} \, dx = 1/e$.
2. Với $x \ge 1$, $\lvert \sin x / x^2 \rvert \le 1/x^2$. Vậy $\int_1^\infty \frac{\sin x}{x^2} \, dx$ hội tụ tuyệt đối, theo phần 1 của @ex:tech-power-integrals với $p = 2$.
3. Với $x \ge 2$, $\ln x < x$, vì $e^x \ge 1 + x > x$ (@prop:elem-exp-positive). Vậy $\frac{1}{\ln x} > \frac1x$, và $\int_2^\infty \frac{dx}{\ln x}$ phân kỳ theo phần 2 của mệnh đề.
4. Trên $(0, 1]$, $0 < \frac{e^{-x}}{\sqrt x} \le \frac{1}{\sqrt x}$, nên $\int_0^1 \frac{e^{-x}}{\sqrt x} \, dx$ hội tụ, với giá trị không vượt quá 2.
:::

Một tích phân có thể hội tụ mà không hội tụ tuyệt đối. @exr:tech-sin-over-x chỉ ra điều này với $\int_1^\infty \frac{\sin x}{x} \, dx$. Diện tích các vòm của $\sin x / x$ đan dấu và giảm, như các số hạng của một chuỗi đan dấu (@thm:alternating-series-test).

::: check chk:tech-improper
1. Tính $\int_0^\infty x e^{-x^2} \, dx$ và $\int_0^1 \frac{dx}{\sqrt{1 - x}}$.
2. Tích phân $\int_1^\infty \frac{dx}{x^3 + x}$ có hội tụ không? Tích phân $\int_0^1 \frac{dx}{x^3 + x}$ có hội tụ không?
3. Sự hội tụ của $\int_1^\infty f$ có kéo theo $f(x) \to 0$ khi $x \to \infty$ không? Hãy nghĩ tới @exr:tech-tail-not-zero trước khi trả lời.
:::
