---
title: "Bài toán Cauchy"
source: content/N9-partial-differential-equations/05-heat-equation/02-pht-cauchy.md
source_hash: "7cf0b50b"
translator: agent
reviewed_by: ""
---

## Nhiều giọt

Bây giờ giá trị ban đầu là một hàm $g$ cho trước trên $\mathbb{R}^n$. Hãy hình dung nhiều giọt, với lượng $g(y) \, dy$ tại điểm $y$. Mỗi giọt lan ra như $K_t(x - y)$, và phương trình là tuyến tính, nên ta cộng lại:
$$ u(x, t) = \int_{\mathbb{R}^n} K_t(x - y) g(y) \, dy = (K_t * g)(x) , \qquad t > 0 . $$ {#eq:pht-solution}
Bài toán Cauchy đòi tìm một nghiệm của
$$ u_t = \Delta u \ \text{ với } t > 0 , \qquad u(x, 0) = g(x) . $$ {#eq:pht-cauchy}
Tích phân có nghĩa với $g$ bị chặn, và cả với dữ kiện tăng, nếu nhân giảm nhanh hơn. Cho $A, a \ge 0$, và giả sử rằng
$$ |g(x)| \le A e^{a|x|^2} \qquad (x \in \mathbb{R}^n) . $$ {#eq:pht-growth}
Nhân chứa $e^{-|y|^2/(4t)}$, nên ta cần $\frac{1}{4t} > a$. Đặt $T_a = \frac{1}{4a}$ khi $a > 0$ và $T_a = \infty$ khi $a = 0$.

::: lemma lem:pht-gaussian-data (Dữ kiện Gauss) {lean="none: Mathlib has the Gaussian integrals, but the completion of the square for the heat kernel against e^(c|y|^2) in R^n is a long computation not done here"}
Cho $c \in \mathbb{R}$ và $t > 0$ với $4ct < 1$. Khi đó
$$ \int_{\mathbb{R}^n} K_t(x - y) \, e^{c|y|^2} \, dy = (1 - 4ct)^{-n/2} \exp\Big( \frac{c|x|^2}{1 - 4ct} \Big) . $$ {#eq:pht-gaussian-data}
:::

::: proof
Đặt $q = 1 - 4ct > 0$. Ta bổ sung thành bình phương:
$$ -\frac{|x - y|^2}{4t} + c|y|^2 = -\frac{q}{4t} \Big| y - \frac xq \Big|^2 + \frac{|x|^2}{4t} \Big( \frac1q - 1 \Big) = -\frac{q}{4t} \Big| y - \frac xq \Big|^2 + \frac{c|x|^2}{q} . $$
Tích phân của $(4\pi t)^{-n/2} e^{-q|y - x/q|^2/(4t)}$ theo $y$ bằng $q^{-n/2}$, vì $K_{t/q}$ có tích phân bằng $1$.
:::

::: theorem thm:pht-cauchy (Nghiệm của bài toán Cauchy) {lean="none: Mathlib has no differentiation under the integral for the convolution with the heat kernel and no boundary limits of it"}
Cho $g$ là một hàm đo được trên $\mathbb{R}^n$ với $|g(x)| \le A e^{a|x|^2}$ với mọi $x$, và cho $u$ xác định bởi @eq:pht-solution với $0 < t < T_a$. Một hàm $g$ bị chặn ứng với trường hợp $a = 0$, khi đó $T_a = \infty$.

1. Hàm $u$ có các đạo hàm riêng liên tục mọi cấp trên $\mathbb{R}^n \times (0, T_a)$. Mỗi đạo hàm đó là tích phân của cùng đạo hàm ấy của $K_t(x - y)$ với $g(y) \, dy$, và $u_t = \Delta u$.
2. Nếu $g$ liên tục tại $x_0$ thì $u(x, t) \to g(x_0)$ khi $(x, t) \to (x_0, 0)$ với $t > 0$.
3. Nếu $g$ liên tục trên $\mathbb{R}^n$ thì $u(\cdot, t) \to g$ đều trên mỗi tập bị chặn khi $t \to 0$. Với $u(x, 0) = g(x)$, hàm $u$ liên tục trên $\mathbb{R}^n \times [0, T_a)$.
4. Nếu $m \le g \le M$ với các hằng số $m, M$ thì $m \le u \le M$. Trong trường hợp tổng quát
$$ |u(x, t)| \le A (1 - 4at)^{-n/2} \exp\Big( \frac{a|x|^2}{1 - 4at} \Big) . $$ {#eq:pht-solution-growth}
:::

::: proof
Kế hoạch như sau. Bước 1 chặn các đạo hàm của nhân bằng một hàm khả tích của $y$, và điều này cho phần 1. Bước 2 chứng minh các giới hạn tại $t = 0$ với $g$ bị chặn. Bước 3 sửa Bước 2 cho dữ kiện tăng. Bước 4 chứng minh phần 4.

Bước 1. Bằng quy nạp, mỗi đạo hàm riêng của $K_t(z)$ theo $z$ và $t$ có dạng $p(z, \frac1t) K_t(z)$ với một đa thức $p$.

Trước hết cho $g$ bị chặn, $|g| \le A$. Cho $|x| \le R$ và $0 < \tau_0 \le t \le \tau_1$. Từ $|y| \le |x - y| + R$ ta được $|y|^2 \le 2|x - y|^2 + 2R^2$, nên
$$ K_t(x - y) \le \frac{1}{(4\pi\tau_0)^{n/2}} \, e^{-|x - y|^2/(4\tau_1)} \le \frac{e^{R^2/(4\tau_1)}}{(4\pi\tau_0)^{n/2}} \, e^{-|y|^2/(8\tau_1)} . $$ {#eq:pht-envelope}
Với các $(x, t)$ này, đa thức thỏa mãn $|p(x - y, \frac1t)| \le C(1 + |y|)^m$, với các số $C$ và $m$. Vậy hàm dưới dấu tích phân của tích phân đã lấy đạo hàm không vượt quá một hằng số nhân với $(1 + |y|)^m e^{-|y|^2/(8\tau_1)}$, một hàm khả tích và không phụ thuộc vào $(x, t)$. Theo @thm:mct-parameter-derivative, áp dụng cho từng biến một, các đạo hàm riêng mọi cấp của $u$ tồn tại và có thể lấy dưới dấu tích phân. Theo @thm:mct-parameter-continuity, chúng liên tục. Vì $R$, $\tau_0$ và $\tau_1$ là tùy ý, điều này đúng trên $\mathbb{R}^n \times (0, \infty)$. Với mỗi $y$, nhân $K_t(x - y)$ giải phương trình theo $(x, t)$, nên $u$ cũng vậy.

Bây giờ cho $a > 0$ và $\tau_1 < T_a$. Khi đó $4a\tau_1 < 1$, và ta chọn $\eta > 0$ với $4a\tau_1(1 + \eta) < 1$. Với $|x| \le R$ ta có $|y|^2 \le (1 + \eta)|x - y|^2 + (1 + \frac1\eta)R^2$. Thay cho $e^{-|y|^2/(8\tau_1)}$, cùng với thừa số $e^{a|y|^2}$ của dữ kiện, giờ đây ta được một hằng số nhân với $(1 + |y|)^m e^{-\gamma|y|^2}$, trong đó $\gamma = \frac{1}{4\tau_1(1 + \eta)} - a > 0$. Hàm này lại khả tích, và phần còn lại của lập luận không đổi.

Bước 2. Cho $|g| \le A$, cho $g$ liên tục tại $x_0$, và cho $\varepsilon > 0$. Chọn $\delta > 0$ sao cho $|g(y) - g(x_0)| \le \varepsilon$ khi $|y - x_0| \le 2\delta$. Cho $|x - x_0| \le \delta$. Vì $K_t$ có tích phân bằng $1$,
$$ |u(x, t) - g(x_0)| \le \int_{\mathbb{R}^n} K_t(z) \, |g(x - z) - g(x_0)| \, dz \le \varepsilon + 2A \int_{|z| > \delta} K_t(z) \, dz . $$ {#eq:pht-near-far}
Theo phần 3 của @prop:pht-kernel, số hạng cuối dần tới $0$ khi $t \to 0$. Điều này chứng minh phần 2.

Cho $g$ liên tục khắp nơi, và cho $R > 0$. Khi đó $g$ liên tục đều trên hình cầu đóng bán kính $R + 1$. Vậy có một số $\delta \le 1$ chung sao cho $|g(x - z) - g(x)| \le \varepsilon$ với mọi $|x| \le R$ và $|z| \le \delta$. Như trên, $|u(x, t) - g(x)| \le \varepsilon + 2A \int_{|z| > \delta} K_t \, dz$ với mọi $|x| \le R$, nên giới hạn là đều trên tập đó. Tính liên tục của $u$ tại các điểm $(x_0, 0)$ suy ra từ phần 2 và tính liên tục của $g$, còn phần 1 cho tính liên tục khi $t > 0$.

Bước 3. Cho $a > 0$. Chỉ có tích phân trên $|z| > \delta$ cần một chặn mới. Với $|x| \le R$, trong đó $R \ge |x_0| + \delta$, ta có $|x - z|^2 \le 2R^2 + 2|z|^2$. Vậy $|g(x - z) - g(x_0)| \le 2A e^{2aR^2 + 2a|z|^2}$, và cùng chặn đó đúng khi thay $g(x_0)$ bằng $g(x)$. Cho $t \le \frac{1}{16a}$. Khi đó $2a|z|^2 \le \frac{|z|^2}{8t}$, và $K_t(z) e^{2a|z|^2} \le (4\pi t)^{-n/2} e^{-|z|^2/(8t)} = 2^{n/2} K_{2t}(z)$. Tích phân trên $|z| > \delta$ không vượt quá $2A e^{2aR^2} \, 2^{n/2} \int_{|z| > \delta} K_{2t}(z) \, dz$, và số này dần tới $0$ khi $t \to 0$, đều theo $|x| \le R$. Phần còn lại như ở Bước 2.

Bước 4. Nếu $m \le g \le M$ thì $u - m = K_t * (g - m) \ge 0$ và $M - u \ge 0$, vì nhân dương và có tích phân bằng $1$. Chặn @eq:pht-solution-growth chính là @lem:pht-gaussian-data với $c = a$.
:::

Định lý không nói rằng $u$ là nghiệm duy nhất. Câu hỏi này phải chờ đến @sec:pht-growth.

## Các ví dụ

::: example ex:pht-gaussian (Ba nghiệm)
Cho $n = 1$. Với $g(x) = e^{-x^2}$, @lem:pht-gaussian-data với $c = -1$ cho
$$ u(x, t) = \frac{1}{\sqrt{1 + 4t}} \, e^{-x^2/(1 + 4t)} . $$ {#eq:pht-gaussian-solution}
Tại thời điểm $t = 2$, độ cao đã giảm còn $\frac13$.

Với $g(x) = \cos x$, tích phân là biến đổi Fourier của $K_t$ tại tần số $\xi = \frac{1}{2\pi}$, dịch đi $x$. Biến đổi đó bằng $e^{-4\pi^2 t \xi^2} = e^{-t}$, nên $u(x, t) = e^{-t} \cos x$. Tương tự, $\cos \omega x$ trở thành $e^{-\omega^2 t} \cos \omega x$: các sóng ngắn biến mất trước.

Với $g(x) = x^2$ ta có $u(x, t) = \int K_t(z) (x - z)^2 \, dz = x^2 + 2t$, theo tính đối xứng của nhân và phần 2 của @prop:pht-kernel. Một parabol giữ dạng của nó và đi lên.
:::

::: pitfall pit:pht-blow-up (Dữ kiện trơn, và một nghiệm chấm dứt)
Với $g(x) = e^{ax^2}$ và $a > 0$, @lem:pht-gaussian-data cho $u(0, t) = (1 - 4at)^{-1/2}$. Số này dần tới $\infty$ khi $t \to T_a = \frac{1}{4a}$. Vậy chặn cho $t$ trong @thm:pht-cauchy là cần thiết.
:::

Giá trị ban đầu tiếp theo không liên tục. Nghiệm ứng với nó dùng hàm sai số
$$ \operatorname{erf}(z) = \frac{2}{\sqrt\pi} \int_0^z e^{-s^2} \, ds . $$ {#eq:pht-erf}
Hàm này lẻ và tăng, và $\operatorname{erf}(z) \to 1$ khi $z \to \infty$. Nói cách khác, $\int_{-r}^r K_t(x) \, dx = \operatorname{erf}\big( r/\sqrt{4t} \big)$ với $n = 1$.

::: example ex:pht-layer (Một lớp nóng)
Một lớp $|x| < 1$ trong một vật lớn có nhiệt độ ban đầu $1$, và phần còn lại có nhiệt độ $0$. Nhiệt độ chỉ phụ thuộc vào $x$, nên $n = 1$ và $g = \mathbf{1}_{(-1, 1)}$. Khi đó
$$ u(x, t) = \int_{-1}^1 K_t(x - y) \, dy = \frac12 \Big( \operatorname{erf}\Big( \frac{x + 1}{\sqrt{4t}} \Big) - \operatorname{erf}\Big( \frac{x - 1}{\sqrt{4t}} \Big) \Big) . $$ {#eq:pht-layer}
Tại tâm, $u(0, t) = \operatorname{erf}\big( \frac{1}{2\sqrt t} \big)$. Giá trị này bằng $0.9747$ tại $t = 0.1$, bằng $0.5205$ tại $t = 1$ và bằng $0.1769$ tại $t = 10$. Với $t$ lớn, nó gần với $\frac{1}{\sqrt{\pi t}}$, tức là $2K_t(0)$: nhìn từ xa, lớp nóng giống như một giọt có lượng $2$. @fig:pht-layer vẽ ba đường cong này.

Theo @thm:pht-cauchy, $u(x, t) \to g(x)$ khi $t \to 0$ tại mọi điểm trừ $x = \pm 1$. Tại các bước nhảy, $u(1, t) = \frac12 \operatorname{erf}\big( \frac{1}{\sqrt t} \big) \to \frac12$.
:::

::: figure fig:pht-layer {fig=n9-pht-layer width=0.8}
Lớp nóng @eq:pht-layer tại $t = 0.1$, $1$ và $10$, cùng với giá trị ban đầu (nét mảnh). Các điểm đánh dấu là các giá trị $0.9747$, $0.5205$ và $0.1769$ tại tâm.
:::

## Tốc độ vô hạn

::: definition def:pht-infinite-speed (Tốc độ lan truyền vô hạn) {lean="none: an informal name for the fact that the solution is positive everywhere for t > 0, not a definition to state"}
Xét một phương trình tiến hóa và một giá trị ban đầu bằng $0$ ở ngoài một tập bị chặn. Nếu tại mỗi thời điểm về sau, nghiệm có thể khác $0$ tại những điểm xa tùy ý, thì phương trình có **tốc độ lan truyền vô hạn**.
:::

Phương trình truyền nhiệt có tính chất này. Cho $g \ge 0$ bị chặn và đo được, với $\int g \, dx > 0$. Khi đó $u(x, t) > 0$ với mọi $x$ và mọi $t > 0$, vì nhân dương khắp nơi. Phương trình vận chuyển và phương trình sóng (Chương 6) có tốc độ hữu hạn.

Không nhiệt kế nào thấy được hiệu ứng này. Trong lớp nóng, $u(10, 1) = 9.8 \cdot 10^{-11}$. Ảnh hưởng của các điểm ở khoảng cách $r \gg \sqrt t$ vào cỡ $e^{-r^2/(4t)}$.

## Sự suy giảm

::: proposition prop:pht-decay (Sự suy giảm với dữ kiện khả tích) {lean="none: needs the solution formula of the Cauchy problem for the heat equation, which Mathlib does not have"}
Cho $g$ bị chặn và khả tích trên $\mathbb{R}^n$, cho $m = \int g \, dx$, và cho $u = K_t * g$. Với mọi $t > 0$:

1. ta có $|u(x, t)| \le (4\pi t)^{-n/2} \int |g| \, dy$ với mọi $x$;
2. ta có $\int u(x, t) \, dx = m$;
3. ta có $t^{n/2} \sup_x |u(x, t) - m K_t(x)| \to 0$ khi $t \to \infty$.
:::

@exr:pht-decay yêu cầu chứng minh mệnh đề này. Theo phần 3, mọi giá trị ban đầu có cùng tổng lượng đều trông giống nhau sau một thời gian dài.

## Chương trình

Tích phân @eq:pht-solution dễ tính nếu $g$ bằng $0$ ở ngoài một khoảng.

::: algorithm alg:pht-convolve (Nhân nhiệt bằng công thức hình thang)
Đầu vào: một hàm $g$ trên $[a, b]$, một điểm $x$, một thời điểm $t > 0$ và một số $m$ đoạn con. Đầu ra: một giá trị xấp xỉ của $\int_a^b K_t(x - y) g(y) \, dy$.

1. Đặt $h = \frac{b - a}{m}$.
2. Cộng các giá trị $K_t(x - y) g(y)$ tại các điểm $y = a + ih$ với $0 < i < m$, và một nửa các giá trị tại $a$ và $b$.
3. Trả về $h$ nhân với tổng.
:::

```go file=examples/N9/heat/heat.go region=convolve
// Convolve returns the trapezoid rule with m panels for the integral of
// K_t(x-y) g(y) over the interval [a, b], for t > 0.
func Convolve(g func(float64) float64, a, b, x, t float64, m int) float64 {
    h := (b - a) / float64(m)
    sum := (Kernel(x-a, t)*g(a) + Kernel(x-b, t)*g(b)) / 2
    for i := 1; i < m; i++ {
        y := a + float64(i)*h
        sum += Kernel(x-y, t) * g(y)
    }
    return h * sum
}
```

Với lớp nóng tại $x = 0$ và $t = 0.1$, sai số bằng $2.4 \cdot 10^{-5}$ khi $m = 100$ và bằng $2.4 \cdot 10^{-7}$ khi $m = 1000$: cấp chính xác là $2$ theo $h$. Với $t$ nhỏ, nhân là một đỉnh hẹp, và $h$ phải nhỏ so với $\sqrt t$.

::: check chk:pht-cauchy
1. Giải bài toán Cauchy với $n = 1$ và $g(x) = 3 + \cos 2x$.
2. Với những thời điểm nào thì @thm:pht-cauchy cho một nghiệm với dữ kiện $g(x) = e^{x^2/8}$ trên $\mathbb{R}$?
3. Ở Bước 1 của chứng minh, vì sao ta cần $t \ge \tau_0 > 0$?
4. Cho $g = 1$ khi $x > 0$ và $g = 0$ khi $x < 0$. Tìm $u(x, t)$, và giới hạn của $u(x, t)$ khi $t \to \infty$ với $x$ cố định.
:::
