---
title: Bất đẳng thức Grönwall
source: content/N4-ordinary-differential-equations/04-dependence/01-dep-gronwall.md
source_hash: "1a549222"
translator: agent
reviewed_by: ""
---

N1 đã chứng minh rằng một hàm liên tục $u \ge 0$ với $u(t) \le C + L \int_{a}^t u$ không vượt quá $C e^{L(t - a)}$ (@thm:gronwall). Hằng số $C$ và hằng số $L$ quá cứng nhắc cho chương này. Hiệu của hai nghiệm của các phương trình bị nhiễu thỏa một bất đẳng thức có thêm một số hạng tăng theo $t$, và đạo hàm của một nghiệm thỏa một bất đẳng thức có hệ số thay đổi dọc theo nghiệm. Mục này chứng minh dạng tổng quát.

## Dạng tích phân

Giả thiết nói rằng $u$ bị chặn bởi một hàm cho trước cộng với một tích phân của chính $u$. Kết luận loại $u$ khỏi vế phải.

::: theorem thm:dep-gronwall (Bất đẳng thức Grönwall)
Cho $u$, $\alpha$ và $\beta$ liên tục trên $[a, b]$, với $\beta \ge 0$, và cho
$$ u(t) \le \alpha(t) + \int_a^t \beta(s) u(s) \, ds \qquad \text{với mọi } t \in [a, b] . $$ {#eq:dep-gronwall-hyp}
Khi đó
$$ u(t) \le \alpha(t) + \int_a^t \alpha(s) \beta(s) \exp\Big( \int_s^t \beta(r) \, dr \Big) \, ds \qquad \text{với mọi } t \in [a, b] . $$ {#eq:dep-gronwall-general}
Nếu thêm $\alpha$ tăng thì $u(t) \le \alpha(t) \exp\big( \int_a^t \beta(r) \, dr \big)$.
:::

::: proof
Cho $v(t) = \int_a^t \beta(s) u(s) \, ds$ và $B(t) = \int_a^t \beta(r) \, dr$. Theo định lý cơ bản của giải tích $v' = \beta u$, và theo @eq:dep-gronwall-hyp và $\beta \ge 0$,
$$ v'(t) = \beta(t) u(t) \le \beta(t) \alpha(t) + \beta(t) v(t) . $$
Vậy đạo hàm của $e^{-B(t)} v(t)$ là $e^{-B(t)} \big( v'(t) - \beta(t) v(t) \big) \le e^{-B(t)} \alpha(t) \beta(t)$. Lấy tích phân từ $a$ tới $t$ và dùng $v(a) = 0$:
$$ e^{-B(t)} v(t) \le \int_a^t e^{-B(s)} \alpha(s) \beta(s) \, ds . $$
Nhân với $e^{B(t)}$. Vì $B(t) - B(s) = \int_s^t \beta$, ta được $v(t) \le \int_a^t \alpha(s) \beta(s) e^{\int_s^t \beta} \, ds$, và @eq:dep-gronwall-general suy ra từ $u \le \alpha + v$.

Nếu $\alpha$ tăng thì $\alpha(s) \le \alpha(t)$ với $s \le t$, nên tích phân trong @eq:dep-gronwall-general không vượt quá
$$ \alpha(t) \int_a^t \beta(s) e^{B(t) - B(s)} \, ds = \alpha(t) \Big[ -e^{B(t) - B(s)} \Big]_{s = a}^{s = t} = \alpha(t) \big( e^{B(t)} - 1 \big) . $$
Khi đó $u(t) \le \alpha(t) + \alpha(t)(e^{B(t)} - 1) = \alpha(t) e^{B(t)}$.
:::

Ta gọi @thm:dep-gronwall và các trường hợp riêng của nó là **bất đẳng thức Grönwall**. Định lý không cần $u \ge 0$, và $\alpha$ có thể âm. Với $\alpha = C$ và $\beta = L$ là hằng số, nó cho lại dạng của N1: $u(t) \le C e^{L(t - a)}$. Cận này đạt được: $u(t) = C e^{L(t - a)}$ thỏa giả thiết với dấu bằng.

@fig:dep-gronwall cho thấy một hàm thỏa giả thiết với $C = L = 1$, cùng với vế phải của giả thiết và cận. Vế phải $U(t) = 1 + \int_0^t u$ nằm giữa $u$ và $e^t$. Đây là thứ tự của chứng minh: trước hết $u \le U$, rồi $U \le e^t$ nhờ một bất đẳng thức vi phân cho $U$.

::: figure fig:dep-gronwall {fig=n4-dep-gronwall width=0.55}
Hàm $u(t) = \exp\big( t/2 + \tfrac18 \sin 4t \big)$ trên $[0, 2]$, hàm này thỏa $u' = \tfrac12(1 + \cos 4t) u \le u$ và do đó $u(t) \le 1 + \int_0^t u$. Đường nét đứt là vế phải $U(t) = 1 + \int_0^t u$, và đường cong trên cùng là cận $e^t$ của bất đẳng thức Grönwall. Tại $t = 2$ ba giá trị xấp xỉ $3.1$, $4.5$ và $7.4$.
:::

## Dạng với tốc độ hằng và sai số hằng

Hiệu của hai nghiệm của hai phương trình khác nhau thỏa một giả thiết có một số hạng tăng tuyến tính theo $t$. Dạng tiếp theo xử lý trường hợp này. Đó là dạng mà Mathlib dùng, dưới tên `gronwallBound`.

::: corollary cor:dep-gronwall-affine (Một tốc độ và một sai số)
Cho $u$ liên tục trên $[a, b]$, cho $C \ge 0$, $L > 0$ và $\varepsilon \ge 0$, và cho
$$ u(t) \le C + \int_a^t \big( L u(s) + \varepsilon \big) \, ds \qquad \text{với mọi } t \in [a, b] . $$
Khi đó
$$ u(t) \le C e^{L(t - a)} + \frac{\varepsilon}{L} \big( e^{L(t - a)} - 1 \big) \qquad \text{với mọi } t \in [a, b] . $$ {#eq:dep-gronwall-affine}
:::

::: proof
Cho $w = u + \varepsilon / L$. Khi đó
$$ w(t) \le C + \frac{\varepsilon}{L} + L \int_a^t u(s) \, ds + \varepsilon (t - a) = C + \frac{\varepsilon}{L} + L \int_a^t w(s) \, ds . $$
@thm:dep-gronwall với hằng số $\alpha = C + \varepsilon/L$ và $\beta = L$ cho $w(t) \le (C + \varepsilon/L) e^{L(t - a)}$. Trừ đi $\varepsilon / L$.
:::

::: lean cor:dep-gronwall-affine
:::

Với $L$ nhỏ, cận @eq:dep-gronwall-affine gần với $C + \varepsilon (t - a)$, cận mà giả thiết cho khi $L = 0$. Thật vậy $(e^{Lx} - 1)/L \to x$ khi $L \to 0$.

## Dạng vi phân

Thông tin thường là một cận của đạo hàm. Nếu $u$ khả vi và $u' \le \beta u + \gamma$ trên $[a, b]$ với $\beta$ và $\gamma$ liên tục, thì lấy tích phân ta được $u(t) \le u(a) + \int_a^t \gamma + \int_a^t \beta u$, đó là @eq:dep-gronwall-hyp. Khi $\beta \ge 0$ định lý áp dụng được. Nhưng với dạng vi phân thì dấu của $\beta$ không quan trọng, và chứng minh ngắn hơn.

::: proposition prop:dep-gronwall-differential (Dạng vi phân)
Cho $u$ khả vi trên $[a, b]$ với $u'(t) \le \beta(t) u(t)$, trong đó $\beta$ liên tục với dấu bất kỳ. Khi đó $u(t) \le u(a) \exp\big( \int_a^t \beta \big)$ trên $[a, b]$.
:::

::: proof
Với $B(t) = \int_a^t \beta$, đạo hàm của $e^{-B} u$ là $e^{-B}(u' - \beta u) \le 0$. Vậy $e^{-B(t)} u(t) \le u(a)$.
:::

::: lean prop:dep-gronwall-differential
:::

Dạng tích phân cần $\beta \ge 0$. Với $\beta = -1$ và $\alpha = 1$ trên $[0, 1]$, hằng số $u = \tfrac12$ thỏa $u(t) \le 1 - \int_0^t u = 1 - t/2$. Kết luận của định lý sẽ là $\tfrac12 \le e^{-t}$, điều này sai tại $t = 1$. Dạng vi phân không áp dụng được cho $u$ này, vì $u' = 0$ không nhỏ hơn hay bằng $-u$.

::: example ex:dep-gronwall-norm (Chuẩn của một nghiệm của một hệ tuyến tính)
Cho $\mathbf{x}$ là nghiệm của $\mathbf{x}' = A(t) \mathbf{x}$ trên $[a, b]$, trong đó $A$ là một hàm ma trận liên tục. Phương trình tích phân cho
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}(a) \rVert + \int_a^t \lVert A(s) \rVert \, \lVert \mathbf{x}(s) \rVert \, ds , $$
với chuẩn toán tử $\lVert A(s) \rVert$. @thm:dep-gronwall với hằng số $\alpha = \lVert \mathbf{x}(a) \rVert$ cho $\lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}(a) \rVert \exp \int_a^t \lVert A(s) \rVert \, ds$. Với một ma trận hằng, đây là $\lVert e^{(t - a)A} \mathbf{x}(a) \rVert \le e^{(t - a) \lVert A \rVert} \lVert \mathbf{x}(a) \rVert$, cận của Chương 2.
:::

::: check chk:dep-gronwall
1. Một hàm liên tục $u$ thỏa $u(t) \le 2 + \int_0^t 3u(s) \, ds$ trên $[0, 1]$. Hãy cho một cận của $u(1)$.
2. Một hàm liên tục $u$ thỏa $u(t) \le t + \int_0^t u(s) \, ds$ trên $[0, 2]$. Hãy cho một cận của $u(t)$ từ @cor:dep-gronwall-affine.
3. Tại sao nói chung không thể cải thiện cận của bất đẳng thức Grönwall?
:::
