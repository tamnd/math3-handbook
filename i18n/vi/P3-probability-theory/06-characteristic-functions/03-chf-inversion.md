---
title: Công thức nghịch đảo và tính duy nhất
source: content/P3-probability-theory/06-characteristic-functions/03-chf-inversion.md
source_hash: "84628377"
translator: agent
reviewed_by: ""
---

Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $[0, 1]$. Tổng $U_1 + U_2$ có mật độ tam giác, tăng từ $0$ tại $x = 0$ lên $1$ tại $x = 1$ rồi giảm về $0$ tại $x = 2$. Theo @prop:chf-basic và @prop:chf-sum, hàm đặc trưng của nó là
$$ \varphi(t) = \Big( \frac{e^{it} - 1}{it} \Big)^2 . $$
Ta có lấy lại được hình tam giác từ $\varphi$ không? Hãy thử tích phân cắt cụt
$$ f_T(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \varphi(t) \, dt . $$
Chương trình Go tính nó bằng công thức hình thang và so sánh nó với hình tam giác trên $[-0.5, 2.5]$. Sai lệch lớn nhất là $0.10449$ với $T = 5$, $0.03320$ với $T = 20$ và $0.00633$ với $T = 100$. Điểm tệ nhất là đỉnh $x = 1$, tại đó $f_{100}(1) = 0.99367$. Tại $x = 0.5$ và $x = 1.5$, giá trị bằng $0.5$ tới năm chữ số thập phân. @fig:chf-inversion vẽ hình tam giác và $f_T$ với $T = 2$, $5$ và $20$.

::: figure fig:chf-inversion {fig=p3-chf-inversion width=0.8}
Mật độ tam giác của $U_1 + U_2$ (nét đứt) và các tích phân nghịch đảo cắt cụt $f_T$ với $T = 2$, $5$ và $20$. Khi $T$ tăng, $f_T$ tiến tới hình tam giác. Các gợn sóng nhỏ còn lại gần ba góc, nơi mật độ không trơn.
:::

Sai lệch giảm như $1/T$. Thật vậy, $\lvert e^{it} - 1 \rvert = 2 \lvert \sin(t/2) \rvert \le 2$, nên $\lvert \varphi(t) \rvert \le 4/t^2$, và phần tích phân với $\lvert t \rvert > T$ không vượt quá $\frac{1}{2\pi} \cdot 2 \int_T^\infty 4 t^{-2} \, dt = \frac{4}{\pi T}$. Cận này bằng $0.255$, $0.0637$ và $0.0127$ với $T = 5$, $20$ và $100$, khoảng gấp đôi các sai lệch đo được. Mục này chứng minh rằng tích phân luôn trả lại phân phối, kể cả với các phân phối không có mật độ.

## Tích phân sin

::: lemma lem:chf-sine-integral (Tích phân sin)
Cho $S(T) = \int_0^T \frac{\sin x}{x} \, dx$ với $T \ge 0$. Khi đó $\lvert S(T) \rvert \le 4$ với mọi $T$, và $S(T) \to \frac{\pi}{2}$ khi $T \to \infty$. Với $\theta$ thực và $T \ge 0$,
$$ \int_0^T \frac{\sin \theta x}{x} \, dx = \operatorname{sgn}(\theta) \, S(\lvert \theta \rvert T) , $$
trong đó $\operatorname{sgn}(\theta)$ bằng $1$, $0$ hoặc $-1$ tùy theo $\theta$ dương, bằng không hay âm.
:::

::: proof
Giới hạn $S(T) \to \frac{\pi}{2}$ là @exr:mct-sinc-limit. Phần 1 của bài tập đó với $h(x) = 1/x$ cho $\lvert S(T') - S(T) \rvert \le 2/T$ với $T' > T > 0$, nên $\lvert S(T) - \frac{\pi}{2} \rvert \le 2/T$. Do đó $\lvert S(T) \rvert \le \frac{\pi}{2} + 2 < 4$ với $T \ge 1$. Với $T < 1$, bất đẳng thức $\lvert \sin x / x \rvert \le 1$ cho $\lvert S(T) \rvert \le 1$. Với $\theta > 0$, đặt $y = \theta x$. Với $\theta < 0$, dùng $\sin(\theta x) = -\sin(\lvert \theta \rvert x)$. Với $\theta = 0$, cả hai vế đều bằng $0$.
:::

::: lean lem:chf-sine-integral
:::

## Công thức nghịch đảo

::: theorem thm:chf-inversion (Công thức nghịch đảo)
Cho $\mu$ là một độ đo xác suất trên $\mathbb{R}$ với hàm đặc trưng $\varphi$. Với các số thực $a < b$,
$$ \lim_{T \to \infty} \frac{1}{2\pi} \int_{-T}^{T} \frac{e^{-ita} - e^{-itb}}{it} \, \varphi(t) \, dt = \mu\big((a, b)\big) + \tfrac12 \mu(\{a\}) + \tfrac12 \mu(\{b\}) . $$
Tại $t = 0$, phân thức nhận giá trị $b - a$, tức là giới hạn của nó.
:::

::: lean thm:chf-inversion
:::

Ta gọi công thức này là **công thức nghịch đảo**. Lévy chứng minh nó năm 1925. Phân thức là một tích phân trên $[a, b]$:
$$ \frac{e^{-ita} - e^{-itb}}{it} = \int_a^b e^{-itu} \, du . $$
Vậy, một cách hình thức, công thức nói rằng khối lượng của $(a, b)$ là tích phân trên $[a, b]$ của $\frac{1}{2\pi} \int e^{-itu} \varphi(t) \, dt$. Giới hạn theo $T$ và các nửa khối lượng tại hai đầu mút làm cho nó đúng với mọi phân phối.

::: proof
Cho $I_T$ là tích phân ở vế trái, không có thừa số $\frac{1}{2\pi}$, và cho $k(t) = \int_a^b e^{-itu} \, du$. Theo @lem:chf-modulus, $\lvert k(t) \rvert \le b - a$. Viết $\varphi(t) = \int e^{itx} \, d\mu(x)$. Hàm $(t, x) \mapsto k(t) e^{itx}$ liên tục và bị chặn bởi $b - a$ trên $[-T, T] \times \mathbb{R}$. Tập này có độ đo tích hữu hạn $2T$ đối với tích của độ đo Lebesgue và $\mu$. Vậy định lý Fubini (@thm:fub-fubini), áp dụng cho phần thực và phần ảo, cho phép ta đổi thứ tự các tích phân:
$$ I_T = \int_{\mathbb{R}} \Big( \int_{-T}^{T} \frac{e^{it(x - a)} - e^{it(x - b)}}{it} \, dt \Big) \, d\mu(x) . $$
Trong tích phân trong, ta gộp các giá trị tại $t$ và $-t$. Với $c$ thực, $\frac{e^{itc} - e^{-itc}}{it} = \frac{2 \sin tc}{t}$ theo @lem:chf-complex-exp. Vậy tích phân trong là
$$ J_T(x) = 2 \int_0^T \frac{\sin t(x - a)}{t} \, dt - 2 \int_0^T \frac{\sin t(x - b)}{t} \, dt = 2 \operatorname{sgn}(x - a) S(\lvert x - a \rvert T) - 2 \operatorname{sgn}(x - b) S(\lvert x - b \rvert T) $$
theo @lem:chf-sine-integral. Do đó $\lvert J_T(x) \rvert \le 16$ với mọi $x$ và $T$, và khi $T \to \infty$,
$$ J_T(x) \to \pi \big( \operatorname{sgn}(x - a) - \operatorname{sgn}(x - b) \big) = \begin{cases} 0 & x < a \text{ hoặc } x > b , \\ \pi & x = a \text{ hoặc } x = b , \\ 2\pi & a < x < b . \end{cases} $$
Theo định lý hội tụ bị chặn (@cor:mct-bounded) dọc theo một dãy bất kỳ $T_n \to \infty$, $I_T \to 2\pi \mu((a, b)) + \pi \mu(\{a\}) + \pi \mu(\{b\})$. Chia cho $2\pi$.
:::

## Tính duy nhất

::: theorem thm:chf-uniqueness (Hàm đặc trưng xác định phân phối)
Nếu hai độ đo xác suất $\mu$ và $\nu$ trên $\mathbb{R}$ có cùng hàm đặc trưng, thì $\mu = \nu$. Vậy hai biến ngẫu nhiên có cùng hàm đặc trưng thì có cùng phân phối.
:::

::: proof
Một độ đo xác suất có ít hơn $n$ điểm với khối lượng lớn hơn $1/n$. Vậy tập $A$ các điểm với $\mu(\{x\}) > 0$ hoặc $\nu(\{x\}) > 0$ là đếm được. Phần bù $D$ của nó trù mật trong $\mathbb{R}$, vì không có khoảng nào đếm được. Với $a < b$ trong $D$, vế phải của @thm:chf-inversion là $\mu((a, b])$ đối với $\mu$ và $\nu((a, b])$ đối với $\nu$, và các vế trái bằng nhau. Vậy $\mu((a, b]) = \nu((a, b])$.

Cố định $b \in D$ và cho $a_n \in D$ giảm về $-\infty$. Theo tính liên tục từ dưới của độ đo, $\mu((-\infty, b]) = \lim_n \mu((a_n, b]) = \nu((-\infty, b])$. Vậy các hàm phân phối $F_\mu$ và $F_\nu$ trùng nhau trên $D$. Với $x$ bất kỳ, chọn $b_n \in D$ giảm về $x$. Cả hai hàm đều liên tục phải, nên $F_\mu(x) = F_\nu(x)$. Theo @thm:pspace-law-unique, $\mu = \nu$.
:::

::: lean thm:chf-uniqueness
:::

Vậy giờ đây @prop:chf-sum chứng minh được các sự kiện về phân phối. Tổng của các biến Poisson độc lập với kỳ vọng $\lambda$ và $\kappa$ là biến Poisson với kỳ vọng $\lambda + \kappa$. Tổng của các biến chuẩn độc lập $N(m_1, s_1^2)$ và $N(m_2, s_2^2)$ là $N(m_1 + m_2, s_1^2 + s_2^2)$, vì $e^{itm_1 - s_1^2 t^2/2} e^{itm_2 - s_2^2 t^2/2}$ là hàm đặc trưng của phân phối đó. Ngoài ra, $\varphi$ thực khi và chỉ khi $X$ và $-X$ có cùng phân phối, theo phần 2 của @prop:chf-basic.

## Hàm đặc trưng khả tích

::: proposition prop:chf-density (Mật độ từ một hàm đặc trưng khả tích)
Nếu $\int_{\mathbb{R}} \lvert \varphi(t) \rvert \, dt < \infty$, thì $\mu$ có một hàm mật độ liên tục bị chặn
$$ f(x) = \frac{1}{2\pi} \int_{\mathbb{R}} e^{-itx} \varphi(t) \, dt . $$
:::

::: proof
Cho $C = \int \lvert \varphi \rvert$. Hàm $x \mapsto e^{-itx} \varphi(t)$ liên tục theo $x$, với hàm bao $\lvert \varphi(t) \rvert$. Theo @thm:mct-parameter-continuity, áp dụng cho phần thực và phần ảo, $f$ liên tục, và $\lvert f \rvert \le C / (2\pi)$.

Trong @thm:chf-inversion, hàm dưới dấu tích phân không vượt quá $(b - a) \lvert \varphi(t) \rvert$, một hàm khả tích. Theo định lý hội tụ bị trội (@thm:mct-dominated), giới hạn là tích phân trên $\mathbb{R}$:
$$ \mu\big((a, b)\big) + \tfrac12 \mu(\{a\}) + \tfrac12 \mu(\{b\}) = \frac{1}{2\pi} \int_{\mathbb{R}} \Big( \int_a^b e^{-itu} \, du \Big) \varphi(t) \, dt . $$ {#eq:chf-inversion-integrable}
Vế phải không vượt quá $(b - a) C / (2\pi)$. Cố định $a$ và cho $b$ giảm về $a$. Vế trái ít nhất bằng $\frac12 \mu(\{a\})$, nên $\mu(\{a\}) = 0$. Do đó $\mu$ không có nguyên tử. Trên $[a, b] \times \mathbb{R}$, hàm dưới dấu tích phân $e^{-itu} \varphi(t)$ bị chặn bởi $\lvert \varphi(t) \rvert$, một hàm khả tích, nên @thm:fub-fubini cho phép đổi thứ tự các tích phân trong @eq:chf-inversion-integrable:
$$ \mu\big((a, b]\big) = \int_a^b f(u) \, du . $$
Vế trái là số thực và lớn hơn hoặc bằng $0$ với mọi $a < b$. Vì $f$ liên tục, phần ảo của nó bằng $0$ và $f \ge 0$: nếu không, một khoảng ngắn sẽ cho một tích phân không thực, hoặc âm. Cho $\lambda_f(B) = \int_B f \, du$. Cho $a \to -\infty$ và $b \to \infty$, theo định lý hội tụ đơn điệu (@thm:mct-monotone), ta được $\lambda_f(\mathbb{R}) = 1$. Vậy $\lambda_f$ và $\mu$ là các độ đo xác suất trùng nhau trên π-hệ các khoảng $(a, b]$. Theo @thm:pspace-law-unique, $\mu = \lambda_f$.
:::

::: lean prop:chf-density
:::

Phân phối đều trên $[-1, 1]$ có mật độ, nhưng $\int \lvert \sin t / t \rvert \, dt = \infty$ (@prop:lint-sinc). Vậy điều kiện này là đủ nhưng không cần. Một mật độ có bước nhảy không thể có $\varphi$ khả tích, vì mật độ của @prop:chf-density liên tục.

::: example ex:chf-laplace-cauchy (Hàm đặc trưng Cauchy)
Phân phối Laplace có hàm mật độ $\frac12 e^{-\lvert x \rvert}$. Nó là phân phối của $\varepsilon E$, trong đó $E$ có phân phối mũ với kỳ vọng $1$ và $\varepsilon = \pm 1$ là một dấu cân đối độc lập. Vậy hàm đặc trưng của nó là trung bình của các hàm đặc trưng của $E$ và $-E$:
$$ \varphi(t) = \frac12 \Big( \frac{1}{1 - it} + \frac{1}{1 + it} \Big) = \frac{1}{1 + t^2} . $$
Hàm này khả tích, với $\int \frac{dt}{1 + t^2} = \pi$. Theo @prop:chf-density, với mọi $x$,
$$ \frac12 e^{-\lvert x \rvert} = \frac{1}{2\pi} \int_{\mathbb{R}} \frac{e^{-itx}}{1 + t^2} \, dt , \qquad \text{nên} \qquad e^{-\lvert s \rvert} = \int_{\mathbb{R}} e^{its} \, \frac{1}{\pi (1 + t^2)} \, dt $$
với $s = -x$. Vế phải là hàm đặc trưng của phân phối Cauchy chuẩn tắc tại $s$. Điều này chứng minh dòng cuối của @prop:chf-table. Vai trò của hai phân phối được hoán đổi: mỗi hàm mật độ, sai khác một hằng số, là hàm đặc trưng của phân phối kia.
:::

## Nguyên tử

::: proposition prop:chf-atoms (Các nguyên tử từ hàm đặc trưng)
Với mỗi số thực $a$,
$$ \mu(\{a\}) = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} e^{-ita} \varphi(t) \, dt . $$
:::

::: proof
Theo định lý Fubini như trong chứng minh của @thm:chf-inversion, vế phải trước khi lấy giới hạn là $\int g_T(x - a) \, d\mu(x)$, trong đó $g_T(0) = 1$ và
$$ g_T(y) = \frac{1}{2T} \int_{-T}^{T} e^{ity} \, dt = \frac{\sin Ty}{Ty} \qquad (y \ne 0) . $$
Do đó $\lvert g_T \rvert \le 1$ và $g_T(y) \to 0$ với $y \ne 0$. Theo định lý hội tụ bị chặn, giới hạn là $\mu(\{a\})$.
:::

::: lean prop:chf-atoms
:::

Với phân phối Bernoulli có $p = 0.3$ và $a = 1$, ta có $e^{-it} \varphi(t) = 0.7 e^{-it} + 0.3$, và trung bình trên $[-T, T]$ là $0.3 + 0.7 \frac{\sin T}{T}$. Nó dần về $0.3$, khối lượng tại $1$. Với một phân phối có mật độ, mọi giới hạn đều bằng $0$.

## Nghịch đảo trên máy tính

::: algorithm alg:chf-inversion (Nghịch đảo bằng phương pháp số) {lean="none: được các phép thử Go kiểm tra"}
Cho trước $\varphi$, một điểm $x$, một ngưỡng cắt $T$ và một số bước $m$, trả về giá trị của công thức hình thang cho $\frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \varphi(t) \, dt$ với bước $h = 2T/m$, chỉ lấy phần thực.

```go file=examples/P3/charfn/charfn.go region=inversion
h := 2 * T / float64(m)
s := 0.0
for j := 0; j <= m; j++ {
    t := -T + h*float64(j)
    w := 1.0
    if j == 0 || j == m {
        w = 0.5
    }
    s += w * real(cmplx.Exp(complex(0, -t*x))*phi(t))
}
return s * h / (2 * math.Pi)
```
:::

Kết quả có hai nguồn sai số: phép cắt, không vượt quá $\frac{1}{2\pi} \int_{\lvert t \rvert > T} \lvert \varphi \rvert$, và công thức hình thang. Với phân phối chuẩn tắc, $T = 10$ và $m = 2000$, chương trình Go cho $0.398942$, $0.241971$ và $0.053991$ tại $x = 0$, $1$ và $2$. Các giá trị này khớp với $e^{-x^2/2} / \sqrt{2\pi}$ tới cả sáu chữ số, vì $e^{-t^2/2}$ nhỏ hơn $10^{-21}$ khi $\lvert t \rvert > 10$.

::: check chk:chf-inversion
1. Phân phối nào có hàm đặc trưng $\cos t$? Dùng @thm:chf-uniqueness.
2. Hàm đặc trưng của phân phối Poisson có khả tích trên $\mathbb{R}$ không? @prop:chf-atoms cho gì đối với nó tại $a = 0$?
3. Phân phối đều trên $[-1, 1]$ có mật độ, nhưng $\sin t / t$ không khả tích. Điều này có mâu thuẫn với @prop:chf-density không?
:::
