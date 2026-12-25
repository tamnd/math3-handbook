---
title: "Phương pháp dưới gradient"
source: content/C4-optimization/10-proximal-methods/01-prox-subgradient.md
source_hash: "21ff13ec"
translator: agent
reviewed_by: ""
---

Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ lồi, hữu hạn khắp nơi, và có thể không khả vi. Tại mỗi điểm $x$ nó có một dưới gradient $g \in \partial f(x)$ (@thm:cvxf-subgradient-exists), tức là một vectơ với $f(y) \ge f(x) + \langle g, y - x \rangle$ với mọi $y$ (@def:cvxf-subgradient). Phương pháp đơn giản nhất thay gradient bằng một dưới gradient.

## Phương pháp

**Phương pháp dưới gradient** bắt đầu tại $x_0$, và ở bước $k = 1, 2, \dots$ chọn một dưới gradient $g_{k-1} \in \partial f(x_{k-1})$ và một bước $\alpha_k > 0$ rồi đặt
$$ x_k = x_{k-1} - \alpha_k g_{k-1} . $$ {#eq:prox-subgradient-step}
N. Shor đề xuất nó vào những năm 1960 cho các bài toán lập kế hoạch lớn [@shor1985].

::: algorithm alg:prox-subgradient (Phương pháp dưới gradient) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và một quy tắc trả về một dưới gradient tại mỗi điểm, một điểm xuất phát $x_0$, các hằng số $R$ và $G$, và một số bước $n$.
1. đặt $x = x_0$ và $f_{\mathrm{best}} = f(x_0)$
2. với $k = 1, 2, \dots, n$:
3. | chọn $g \in \partial f(x)$; nếu $g = 0$: trả về $x$
4. | đặt $x = x - \frac{R}{G \sqrt{k}} \, g$
5. | đặt $f_{\mathrm{best}} = \min(f_{\mathrm{best}}, f(x))$
6. trả về $f_{\mathrm{best}}$ và điểm tại đó nó đạt được
:::

Phương pháp này không phải là một phương pháp giảm. Cho $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ và lấy điểm $(1, 0)$. Theo các quy tắc của @prop:cvxf-subdifferential-rules, $\partial f(1, 0)$ là đoạn gồm các vectơ $(1, s)$ với $\lvert s \rvert \le 2$, và $g = (1, 2)$ là một trong số đó. Dọc theo $-g$ ta có $f(1 - t, -2t) = 1 + 3t$ với $0 \le t \le 1$, nên mọi bước theo hướng này đều đi lên. Vậy phương pháp không thể dùng tìm kiếm theo đường. Nó cố định trước các bước $\alpha_k$ và giữ lại giá trị tốt nhất tìm được đến lúc đó.

Điều mà phương pháp thực sự làm giảm là khoảng cách tới một điểm cực tiểu. Cho $x^*$ là một điểm cực tiểu và $f^* = f(x^*)$. Khi đó
$$ \lVert x_k - x^* \rVert^2 = \lVert x_{k-1} - x^* \rVert^2 - 2 \alpha_k \langle g_{k-1}, x_{k-1} - x^* \rangle + \alpha_k^2 \lVert g_{k-1} \rVert^2 , $$
và bất đẳng thức dưới gradient tại $x_{k-1}$ với $y = x^*$ cho $\langle g_{k-1}, x_{k-1} - x^* \rangle \ge f(x_{k-1}) - f^*$. Do đó
$$ \lVert x_k - x^* \rVert^2 \le \lVert x_{k-1} - x^* \rVert^2 - 2 \alpha_k \big( f(x_{k-1}) - f^* \big) + \alpha_k^2 \lVert g_{k-1} \rVert^2 . $$ {#eq:prox-subgradient-one-step}
Khi $\alpha_k$ đủ nhỏ, số hạng ở giữa thắng, và bước này tiến lại gần mọi điểm cực tiểu.

## Tốc độ

::: theorem thm:prox-subgradient-rate (Tốc độ của phương pháp dưới gradient) {lean="none: Mathlib không có tốc độ hội tụ cho phương pháp dưới gradient"}
Cho $f$ lồi trên $\mathbb{R}^n$ với một điểm cực tiểu $x^*$, cho $\lVert x_0 - x^* \rVert \le R$, và cho $\lVert g_{k-1} \rVert \le G$ với mỗi dưới gradient mà phương pháp dùng. Khi đó với mỗi $k \ge 1$
$$ \min_{0 \le j \le k} f(x_j) - f^* \le \frac{R^2 + G^2 \sum_{j=1}^k \alpha_j^2}{2 \sum_{j=1}^k \alpha_j} . $$ {#eq:prox-subgradient-rate}
Với bước cố định $\alpha_j = R/(G \sqrt{k})$ cho $j = 1, \dots, k$, cận là $RG/\sqrt{k}$. Với $\alpha_j = R/(G \sqrt{j})$, nó không quá $RG (2 + \ln k)/(2 \sqrt{k})$.
:::

Kế hoạch chứng minh gồm hai bước, và @exr:prox-subgradient-rate-proof yêu cầu các chi tiết.

1. Lấy tổng @eq:prox-subgradient-one-step trên các bước $1, \dots, k$. Các khoảng cách triệt tiêu trong tổng, và $\lVert x_k - x^* \rVert^2 \ge 0$ cho $2 \sum_j \alpha_j (f(x_{j-1}) - f^*) \le R^2 + G^2 \sum_j \alpha_j^2$.
2. Chặn dưới mỗi $f(x_{j-1}) - f^*$ bằng sai số tốt nhất, và chia cho $2 \sum_j \alpha_j$. Với hai quy tắc chọn bước, dùng các cận $\sum_j 1/j \le 1 + \ln k$ và $\sum_j 1/\sqrt{j} \ge \sqrt{k}$.

Bước cố định cần biết trước $k$. Các bước $R/(G\sqrt{j})$ thì không cần, và mất một thừa số $\ln k$. Với một bước cố định $\alpha$ dùng mãi mãi, cận tiến tới $G^2 \alpha / 2$ chứ không tới $0$.

Một sai số $\varepsilon$ tốn khoảng $(RG/\varepsilon)^2$ bước, gấp một trăm lần cho mỗi chữ số. Phương pháp hạ gradient trên một hàm L-trơn cần $LR^2/(2\varepsilon)$ bước (@thm:gdes-convex-rate), và phương pháp Nesterov cần cỡ $\sqrt{L/\varepsilon} R$ bước. Phương pháp dưới gradient không thể làm tốt hơn trên lớp hàm của nó. Giả sử $x_k$ nằm trong $x_0 + \operatorname{span}(g_0, \dots, g_{k-1})$ với mỗi $k$, như trong mô hình của @def:nest-first-order-model. Khi đó với mỗi $k < n$ có một hàm lồi $f$ trên $\mathbb{R}^n$ có một điểm cực tiểu ở khoảng cách $R$ từ $x_0$, có các dưới gradient với chuẩn không quá $G$ trên quả cầu $\lVert x - x_0 \rVert \le 2R$, sao cho
$$ \min_{0 \le j \le k} f(x_j) - f^* \ge \frac{RG}{2 (2 + \sqrt{k + 1})} . $$
Hàm đó là cực đại của $k + 1$ tọa độ cộng với một hàm bậc hai [@nesterov2018, Section 3.2.1]. Vậy tốc độ $1/\sqrt{k}$ là tốt nhất có thể cho lớp hàm này, sai khác một hằng số, và một phương pháp nhanh hơn phải dùng nhiều hơn một dưới gradient cho mỗi bước. Các phương pháp gần kề của chương này thay vào đó dùng cấu trúc của $f$.

## Một lần chạy

@fig:prox-subgradient chạy @alg:prox-subgradient trên $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ từ $x_0 = (2, 1)$, với dưới gradient $(\operatorname{sign} x, 2 \operatorname{sign} y)$ và $\operatorname{sign} 0 = 0$. Điểm cực tiểu là $x^* = 0$, nên $R = \lVert x_0 \rVert = \sqrt5$, và các dưới gradient có chuẩn không quá $G = \sqrt5$. Các bước là $\alpha_k = R/(G\sqrt{k}) = 1/\sqrt{k}$. Hàm `Subgradient` trong `examples/C4/proximal/` có thân vòng lặp

```go file=examples/C4/proximal/proximal.go region=subgradient
g := sub(x)
a := R / (G * math.Sqrt(float64(k+1))) // the step does not depend on f(x_k)
for i := range x {
    x[i] -= a * g[i]
}
```

Vòng lặp của nó đếm từ $k = 0$, nên $k + 1$ là số thứ tự bước của @alg:prox-subgradient.

::: figure fig:prox-subgradient {fig=c4-prox-subgradient width=1}
Phương pháp dưới gradient trên $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ từ $(2, 1)$ với các bước $\alpha_k = 1/\sqrt{k}$. (a) Các tập mức $f = 1, 2, 3, 4$ và các điểm lặp $x_0, \dots, x_{24}$. Các điểm lặp nhảy qua lại trục $y = 0$, nơi $f$ có nếp gấp, và tiến tới điểm cực tiểu $0$. (b) Các giá trị $f(x_k)$ (chấm), giá trị tốt nhất đến lúc đó (nét liền) và cận @eq:prox-subgradient-rate (nét đứt), theo $k$ trên thang lôgarit. Các giá trị đi lên ở $499$ trong $1000$ bước đầu tiên. Giá trị tốt nhất là $0.332$ tại $k = 10$, $0.0313$ tại $k = 100$ và $1.6 \cdot 10^{-5}$ tại $k = 1000$, nơi cận là $0.343$.
:::

Bước đầu tiên dùng $g_0 = (1, 2)$ và $\alpha_1 = 1$ và rơi vào $x_1 = (1, -1)$, với $f(x_1) = 3$. Ở đây cận còn xa mới chặt, vì nó phải đúng cho hàm xấu nhất của lớp.

::: check chk:prox-subgradient
Trong lần chạy của @fig:prox-subgradient, tính $x_2$ và $x_3$ cùng các giá trị $f(x_2)$ và $f(x_3)$. Ở bước nào trong ba bước đầu thì $f$ đi lên? $\lVert x_k - x^* \rVert^2$ có giảm ở mỗi bước này không? So sánh $f(x_{k-1}) - f^*$ với $\alpha_k G^2/2$, độ lớn mà @eq:prox-subgradient-one-step cần để chắc chắn giảm.
:::
