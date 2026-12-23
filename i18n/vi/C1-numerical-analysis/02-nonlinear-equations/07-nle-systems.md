---
title: Hệ phương trình
source: content/C1-numerical-analysis/02-nonlinear-equations/07-nle-systems.md
source_hash: "1c6264ff"
translator: agent
reviewed_by: ""
---

Đường tròn $x^2 + y^2 = 4$ và parabol $y = x^2 - 1$ cắt nhau tại hai điểm. Để tìm điểm gần $(1, 1)$, ta phải giải hai phương trình hai ẩn, $\mathbf{f}(\mathbf{x}) = \mathbf{0}$ với
$$ \mathbf{f}(x, y) = \begin{pmatrix} x^2 + y^2 - 4 \\ x^2 - y - 1 \end{pmatrix} . $$
Phương pháp chia đôi không có tương tự trong mặt phẳng, nhưng phép lặp điểm bất động và phương pháp Newton thì chuyển sang được.

## Điểm bất động trong $\mathbb{R}^n$

::: proposition prop:nle-contraction-rn (Ánh xạ co theo một chuẩn)
Cho $\lVert \cdot \rVert$ là một chuẩn trên $\mathbb{R}^n$, cho $D \subseteq \mathbb{R}^n$ là tập đóng, và cho $\mathbf{g} : D \to D$ thỏa mãn $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với $L < 1$. Khi đó $\mathbf{g}$ có đúng một điểm bất động $\mathbf{p}$ trong $D$, và từ mọi $\mathbf{x}_0 \in D$, các điểm $\mathbf{x}_{n + 1} = \mathbf{g}(\mathbf{x}_n)$ thỏa mãn $\lVert \mathbf{x}_n - \mathbf{p} \rVert \le L^n \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert / (1 - L)$.
:::

::: proof
Theo quy nạp, $\lVert \mathbf{x}_{k + 1} - \mathbf{x}_k \rVert \le L^k \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert$. Lấy tổng chuỗi hình học cho $\lVert \mathbf{x}_m - \mathbf{x}_n \rVert \le L^n \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert / (1 - L)$ với $m > n$. Vậy dãy là dãy Cauchy, và nó có một giới hạn $\mathbf{p}$, nằm trong $D$ vì $D$ đóng. Vì $\mathbf{g}$ liên tục nên $\mathbf{p} = \mathbf{g}(\mathbf{p})$. Cho $m \to \infty$ để được cận. Hai điểm bất động sẽ thỏa mãn $\lVert \mathbf{p} - \mathbf{q} \rVert \le L \lVert \mathbf{p} - \mathbf{q} \rVert$, nên chúng bằng nhau.
:::

::: lean prop:nle-contraction-rn
:::

Đây là @thm:cmap-banach cho $\mathbb{R}^n$, và việc chọn chuẩn là quan trọng. Ánh xạ $\mathbf{g}(\mathbf{x}) = A \mathbf{x}$ với các hàng $(0.5, 1)$ và $(0, 0.5)$ có $\lVert A \rVert_\infty = 1.5$. Theo chuẩn $\max(\lvert x_1 \rvert, 4 \lvert x_2 \rvert)$, nó là một ánh xạ co với $L = 0.75$, vì $\lvert 0.5 x_1 + x_2 \rvert \le 0.5 \lVert \mathbf{x} \rVert + \lVert \mathbf{x} \rVert/4$.

## Phương pháp Newton cho hệ

Gần $\mathbf{x}_n$ ta có $\mathbf{f}(\mathbf{x}_n + \mathbf{s}) \approx \mathbf{f}(\mathbf{x}_n) + J_{\mathbf{f}}(\mathbf{x}_n) \mathbf{s}$, với [[jacobian-matrix|ma trận Jacobi]] của @def:jacobian-matrix. Cho vế phải bằng $\mathbf{0}$ ta được bước lặp.

::: definition def:nle-newton-system (Phương pháp Newton cho hệ)
Cho $\mathbf{f} : D \to \mathbb{R}^n$ khả vi trên một tập mở $D \subseteq \mathbb{R}^n$. **Phương pháp Newton cho hệ** giải hệ tuyến tính
$$ J_{\mathbf{f}}(\mathbf{x}_n) \, \mathbf{s}_n = -\mathbf{f}(\mathbf{x}_n) $$ {#eq:nle-newton-system}
và lấy $\mathbf{x}_{n + 1} = \mathbf{x}_n + \mathbf{s}_n$, miễn là $J_{\mathbf{f}}(\mathbf{x}_n)$ khả nghịch.
:::

::: lean def:nle-newton-system
:::

Một bước tốn một giá trị của $\mathbf{f}$, một ma trận Jacobi với $n^2$ phần tử, và việc giải một hệ tuyến tính bằng phép khử Gauss, khoảng $\tfrac23 n^3$ phép toán (Chương 7). Trong Go, với chuẩn max của bước làm phép thử:

```go file=examples/C1/roots/system.go region=newton-system
x := xs[n]
fx := F(x)
for i := range fx {
    fx[i] = -fx[i]
}
s := Solve(J(x), fx) // J(x) s = -F(x)
xn := make([]float64, len(x))
size := 0.0
for i := range x {
    xn[i] = x[i] + s[i]
    size = math.Max(size, math.Abs(s[i]))
}
xs = append(xs, xn)
if size <= tol {
    break
}
```

Một phản ví dụ: giải phương trình thứ nhất theo $x$ với $y$ cố định, rồi phương trình thứ hai theo $y$ với $x$ cố định, không phải là phương pháp Newton. Cách đó bỏ qua sự liên kết giữa các ẩn, và nói chung chỉ hội tụ tuyến tính.

::: theorem thm:nle-newton-system (Sự hội tụ địa phương của phương pháp Newton cho hệ) {lean="none: chứng minh cần bất đẳng thức giá trị trung bình cho ma trận Jacobi và bổ đề Banach về nghịch đảo ở mỗi bước, và nó dài"}
Cho $\mathbf{f}$ khả vi liên tục trên một tập lồi mở $D$ với $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. Dùng chuẩn Euclid và chuẩn ma trận của nó. Cho $J = J_{\mathbf{f}}$ thỏa mãn $\lVert J(\mathbf{p})^{-1} \rVert \le \beta$ và $\lVert J(\mathbf{x}) - J(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert$ trên $D$. Cho quả cầu $B$ bán kính $r < 1/(2 \beta \gamma)$ tâm $\mathbf{p}$ nằm trong $D$. Khi đó từ mọi $\mathbf{x}_0 \in B$, phương pháp Newton ở lại trong $B$, hội tụ đến $\mathbf{p}$, và $\mathbf{e}_n = \mathbf{x}_n - \mathbf{p}$ thỏa mãn
$$ \lVert \mathbf{e}_{n + 1} \rVert \le 2 \beta \gamma \lVert \mathbf{e}_n \rVert^2 . $$ {#eq:nle-newton-system-bound}
:::

::: proof
Với $\mathbf{x} \in B$, đặt $E = J(\mathbf{p})^{-1} (J(\mathbf{p}) - J(\mathbf{x}))$. Khi đó $\lVert E \rVert \le \beta \gamma r < \tfrac12$ và $J(\mathbf{x}) = J(\mathbf{p})(I - E)$. Theo @prop:man-neumann, $J(\mathbf{x})$ khả nghịch với $\lVert J(\mathbf{x})^{-1} \rVert \le \beta/(1 - \tfrac12) = 2\beta$.

Cho $\mathbf{x}_n \in B$. Từ @eq:nle-newton-system và $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{e}_{n + 1} = J(\mathbf{x}_n)^{-1} \bigl( \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{x}_n) \bigr) , \qquad \boldsymbol{\varphi}(\mathbf{y}) = \mathbf{f}(\mathbf{y}) - J(\mathbf{x}_n) \mathbf{y} . $$
Trên đoạn thẳng từ $\mathbf{x}_n$ đến $\mathbf{p}$, đạo hàm $J(\mathbf{y}) - J(\mathbf{x}_n)$ của $\boldsymbol{\varphi}$ có chuẩn không quá $\gamma \lVert \mathbf{e}_n \rVert$. [[mean-value-inequality|Bất đẳng thức giá trị trung bình]] (@thm:mean-value-inequality) cho $\lVert \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{x}_n) \rVert \le \gamma \lVert \mathbf{e}_n \rVert^2$, và do đó cho @eq:nle-newton-system-bound. Khi đó $\lVert \mathbf{e}_{n + 1} \rVert \le 2 \beta \gamma r \lVert \mathbf{e}_n \rVert$ với $2 \beta \gamma r < 1$, nên $\mathbf{x}_{n + 1} \in B$, và $\mathbf{e}_n \to \mathbf{0}$.
:::

Với đường tròn và parabol, $J_{\mathbf{f}}(x, y)$ có các hàng $(2x, 2y)$ và $(2x, -1)$. Từ $(1, 1)$, bước đầu tiên giải $2 s_1 + 2 s_2 = 2$, $2 s_1 - s_2 = 1$, nên $\mathbf{x}_1 = (5/3, 4/3)$. Giao điểm có $y = (\sqrt{13} - 1)/2$ và $x = \sqrt{y + 1}$. Ví dụ Go in ra $n$, $\mathbf{x}_n$ và sai số theo chuẩn max:

```text
0 1 1 5.2e-01
1 1.6666666666666667 1.3333333333333333 1.5e-01
2 1.5242424242424242 1.3030303030303032 6.8e-03
3 1.5175048765213659 1.3027756557168322 1.5e-05
4 1.5174899136257489 1.3027756377319948 7.4e-11
5 1.5174899135519797 1.3027756377319946 0.0e+00
6 1.5174899135519797 1.3027756377319946 0.0e+00
```

Các thương $\lVert \mathbf{e}_{n + 1} \rVert / \lVert \mathbf{e}_n \rVert^2$ ổn định gần $0.33$. @fig:nle-system cho thấy các điểm.

::: figure fig:nle-system {fig=c1-nle-system width=0.9}
Phương pháp Newton cho đường tròn $x^2 + y^2 = 4$ và parabol $y = x^2 - 1$. Trái: hai đường cong cắt nhau tại khoảng $(\pm 1.517, 1.303)$. Phải: ô chữ nhật được phóng to, với các bước từ $(1, 1)$ đến $(5/3, 4/3)$, rồi đến $(1.524, 1.303)$ và tới giao điểm.
:::

## Điều kiện tại điểm xuất phát, và các bước rẻ hơn

@thm:nle-newton-system giả thiết các điều kiện tại nghiệm chưa biết. L. Kantorovich đã chứng minh một định lý chỉ với các giả thiết tại điểm xuất phát [@kantorovich1948; @ortega2000]. Cho $\lVert J(\mathbf{x}_0)^{-1} \rVert \le \beta$, cho bước đầu tiên có độ dài $\eta$, và cho $J$ có hằng số Lipschitz $\gamma$. Nếu $h = \beta \gamma \eta \le \tfrac12$, và quả cầu tâm $\mathbf{x}_0$ bán kính $(1 - \sqrt{1 - 2h})/(\beta \gamma)$ nằm trong $D$, thì quả cầu đó chứa một nghiệm, và phương pháp Newton từ $\mathbf{x}_0$ hội tụ đến nghiệm đó.

Khi ma trận Jacobi tốn kém, phương pháp Newton đơn giản hóa (chord method) giữ $J(\mathbf{x}_0)$ cho mọi bước, nên một phân tích LU dùng được cho tất cả các bước, và hội tụ tuyến tính. Sai phân hữu hạn có thể thay thế các đạo hàm. Phương pháp của C. Broyden thay đổi ma trận bằng một ma trận hạng một ở mỗi bước và hội tụ siêu tuyến tính [@broyden1965; @kelley2003].

::: pitfall pit:nle-inverse
Đừng tính $J_{\mathbf{f}}(\mathbf{x}_n)^{-1}$. Hãy giải @eq:nle-newton-system, cách này tốn ít hơn và chính xác hơn. Nếu sự hội tụ là tuyến tính trong khi lẽ ra phải là bậc hai, trước hết hãy kiểm tra ma trận Jacobi bằng sai phân hữu hạn.
:::

::: check chk:nle-systems
1. Viết $J_{\mathbf{f}}$ cho $\mathbf{f}(x, y) = (x y - 1, x - y)$ và thực hiện một bước từ $(2, 1)$.
2. Vì sao @thm:nle-newton-system cần $r < 1/(2 \beta \gamma)$ chứ không chỉ cần $J_{\mathbf{f}}(\mathbf{p})$ khả nghịch?
3. Phương pháp Newton đơn giản hóa được gì và mất gì?
:::
