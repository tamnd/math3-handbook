---
title: "Công thức Mehler"
source: content/N12-spectral-theory/10-schrodinger-operators/03-schr-mehler.md
source_hash: "d5d09524"
translator: agent
reviewed_by: ""
---

Theo @cor:schr-oscillator-spectrum, $e^{-t \bar H} u = \sum_n e^{-(2n+1)t} \langle \varphi_n, u \rangle \varphi_n$ với $t > 0$. Nhân của nó có công thức tường minh. Công cụ là hàm sinh của các $\varphi_n$: với $s \in \mathbb{C}$ đặt
$$ g_s(x) = \pi^{-1/4} \exp\Big( -\frac{x^2}{2} + \sqrt 2 \, s x - \frac{s^2}{2} \Big) . $$ {#eq:schr-coherent}

::: lemma lem:schr-generating (Hàm sinh)
Với mọi $s \in \mathbb{C}$, $g_s = \sum_{n \ge 0} \frac{s^n}{\sqrt{n!}} \varphi_n$ trong $L^2(\mathbb{R})$.
:::

::: proof
Ta có $g_s \in \mathcal{S}(\mathbb{R})$, và $g_s' = (-x + \sqrt 2 s) g_s$, nên $a g_s = s g_s$. Theo @eq:schr-phi, $\langle \varphi_n, g_s \rangle = \langle \varphi_0, a^n g_s \rangle / \sqrt{n!} = s^n \langle \varphi_0, g_s \rangle / \sqrt{n!}$. Cuối cùng $\langle \varphi_0, g_s \rangle = \pi^{-1/2} \int e^{-x^2 + \sqrt 2 s x - s^2/2} \, dx = 1$, vì $\int e^{-x^2 + bx} \, dx = \sqrt\pi \, e^{b^2/4}$ với $b$ thực, và cả hai vế là các hàm nguyên của $b$. Vì các $\varphi_n$ lập thành một cơ sở nên khai triển đúng.
:::

::: theorem thm:schr-mehler (Công thức Mehler)
Với $t > 0$, $e^{-t \bar H}$ là toán tử tích phân $(e^{-t \bar H} u)(x) = \int K_t(x, y) u(y) \, dy$ với
$$ K_t(x, y) = \frac{1}{\sqrt{2\pi \sinh 2t}} \exp\Big( -\frac{(x^2 + y^2) \cosh 2t - 2xy}{2 \sinh 2t} \Big) . $$ {#eq:schr-mehler}
:::

::: proof
Đặt $c = \cosh 2t$, $\sigma = \sinh 2t$ và $w = e^{-2t}$. Vì $c > 1$ nên dạng toàn phương trong số mũ xác định dương, do đó $K_t \in L^2(\mathbb{R}^2)$ xác định một toán tử bị chặn $T$. Ta chứng minh rằng $T$ và $e^{-t \bar H}$ trùng nhau trên mọi $g_s$.

Theo @lem:schr-generating và @cor:schr-oscillator-spectrum,
$$ e^{-t \bar H} g_s = \sum_n \frac{s^n e^{-(2n+1)t}}{\sqrt{n!}} \varphi_n = e^{-t} g_{ws} . $$
Mặt khác, số mũ của $K_t(x, y) g_s(y)$ là $-A y^2 + B y + C$ với
$$ A = \frac{c + \sigma}{2\sigma} = \frac{e^{2t}}{2\sigma} , \qquad B = \frac{x}{\sigma} + \sqrt 2 s , \qquad C = -\frac{c x^2}{2\sigma} - \frac{s^2}{2} . $$
Vậy $(T g_s)(x) = (2\pi\sigma)^{-1/2} \pi^{-1/4} \sqrt{\pi / A} \, e^{B^2/(4A) + C}$. Ở đây $\sqrt{\pi/A} = \sqrt{2\pi\sigma} \, e^{-t}$, và $1/(4A) = w\sigma/2$ cho
$$ \frac{B^2}{4A} + C = \frac{w - c}{2\sigma} x^2 + \sqrt 2 \, w s x + \Big( w \sigma - \frac12 \Big) s^2 = -\frac{x^2}{2} + \sqrt 2 (ws) x - \frac{(ws)^2}{2} , $$
vì $c - w = \sigma$ và $w \sigma = \frac12 (1 - w^2)$. Vậy $T g_s = e^{-t} g_{ws} = e^{-t \bar H} g_s$.

Các $g_s$ sinh ra một không gian con trù mật: nếu $\langle f, g_s \rangle = 0$ với mọi $s$ thì hàm nguyên $\sum_n s^n \langle f, \varphi_n \rangle / \sqrt{n!}$ đồng nhất bằng không, nên $f = 0$. Do đó $T = e^{-t \bar H}$.
:::

Đây là **công thức Mehler** [@mehler1866]. Khi tách thành bình phương, số mũ là $-\frac{(x - y)^2}{2 \sinh 2t} - \frac{x^2 + y^2}{2} \tanh t$, vì $(\cosh 2t - 1)/\sinh 2t = \tanh t$, và $K_t > 0$.

::: example ex:schr-heat-times (Thời gian nhỏ và thời gian lớn)
*Khi $t$ nhỏ.* Theo dạng ở trên, $K_t(x, y)$ bằng $(2\pi \sinh 2t)^{-1/2} e^{-(x - y)^2/(2 \sinh 2t)}$ nhân với $e^{-(x^2 + y^2) (\tanh t)/2}$. Khi $t \to 0$, $\sinh 2t = 2t (1 + O(t^2))$. Vậy thừa số thứ nhất là nhân nhiệt tự do $(4\pi t)^{-1/2} e^{-(x - y)^2/(4t)}$ của $-\frac{d^2}{dx^2}$, sai khác một thừa số dần đều tới $1$ với $|x - y| \le 1$. Thừa số thứ hai dần đều tới $1$ trên các tập bị chặn. Trong thời gian ngắn, hạt không cảm nhận được thế.

*Khi $t$ lớn.* Khi $t \to \infty$, $\sinh 2t = \frac12 e^{2t} (1 + O(e^{-4t}))$ và $\tanh t \to 1$, nên
$$ K_t(x, y) = e^{-t} \pi^{-1/2} e^{-(x^2 + y^2)/2} \big( 1 + O(e^{-2t}) \big) = e^{-t} \varphi_0(x) \varphi_0(y) + O(e^{-3t}) $$
với $x, y$ cố định. Tại $t = 1$ nhân đã gần với tích này (@fig:schr-mehler).
:::

::: figure fig:schr-mehler {fig=n12-schr-mehler width=0.95}
Nhân $K_t(x, y)$ của @eq:schr-mehler trên $-3 \le x, y \le 3$. (a) Tại $t = 0.1$, nó là một sống núi dọc theo đường chéo, gần với nhân nhiệt tự do. (b) Tại $t = 1$, nó gần với $e^{-t} \varphi_0(x) \varphi_0(y)$, một gò tròn có độ cao khoảng $0.21$.
:::

::: proposition prop:schr-mehler-trace (Vết của nhân nhiệt)
Với $t > 0$, $e^{-t \bar H}$ là toán tử lớp vết, và
$$ \operatorname{tr} e^{-t \bar H} = \sum_{n \ge 0} e^{-(2n+1)t} = \frac{1}{2 \sinh t} = \int K_t(x, x) \, dx . $$
:::

Chứng minh là @exr:schr-mehler-trace. Khi $t \to 0$, vết là $\frac{1}{2t} + O(t)$, phản ánh việc mỗi khoảng có độ dài $2$ chứa một trị riêng.

::: check chk:schr-mehler
1. Kiểm tra rằng $K_t(x, y) = K_t(y, x)$, và rằng $\int K_t(x, y) \varphi_0(y) \, dy = e^{-t} \varphi_0(x)$ tại $x = 0$.
2. Dùng @eq:schr-mehler để chứng minh $K_t(x, x) \le (2\pi \sinh 2t)^{-1/2}$.
:::
