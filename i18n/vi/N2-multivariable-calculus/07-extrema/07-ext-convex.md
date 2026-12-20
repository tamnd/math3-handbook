---
title: Hàm lồi và phương pháp hạ gradient
source: content/N2-multivariable-calculus/07-extrema/07-ext-convex.md
source_hash: "3af43844"
translator: agent
reviewed_by: ""
---

Với phần lớn các hàm, một điểm tới hạn có thể là một cực tiểu, một cực đại hay một điểm yên ngựa, và một cực tiểu địa phương không nhất thiết là toàn cục. Có một lớp hàm không gặp những vấn đề này. Đồ thị của chúng nằm dưới mỗi dây cung của nó, như các hàm lồi của N1 (@def:convex-function).

## Hàm lồi trên $\mathbb{R}^n$

Nhắc lại từ Chương 2 rằng một tập $C \subseteq \mathbb{R}^n$ là lồi khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó (@sec:top-connected).

::: definition def:convex-function-rn (Hàm lồi trên $\mathbb{R}^n$)
Cho $C \subseteq \mathbb{R}^n$ là một tập lồi. Một hàm $f \colon C \to \mathbb{R}$ là **lồi** khi
$$ f\big((1 - t)\mathbf{x} + t\mathbf{y}\big) \le (1 - t) f(\mathbf{x}) + t f(\mathbf{y}) $$ {#eq:ext-convex}
với mọi $\mathbf{x}, \mathbf{y} \in C$ và mọi $t \in [0, 1]$. Hàm đó là **lồi ngặt** khi bất đẳng thức là ngặt với $\mathbf{x} \ne \mathbf{y}$ và $0 < t < 1$.
:::

Điểm $(1 - t)\mathbf{x} + t\mathbf{y}$ chạy dọc đoạn thẳng từ $\mathbf{x}$ đến $\mathbf{y}$, và vế phải của @eq:ext-convex chạy dọc dây cung của đồ thị. Vậy $f$ lồi đúng khi, trên mỗi đoạn thẳng nằm trong $C$, hàm một biến $\varphi(t) = f\big(\mathbf{x} + t(\mathbf{y} - \mathbf{x})\big)$ lồi theo nghĩa của N1. @fig:ext-convex-bowl cho thấy một dây cung và một hạn chế.

::: figure fig:ext-convex-bowl {fig=n2-convex-bowl width=0.95}
Hàm lồi $f(x, y) = \tfrac12 x^2 + \tfrac14 xy + y^2$. (a) Đồ thị, cùng với đường cong trên đoạn thẳng từ $P = (-0.9, -0.5)$ đến $Q = (0.8, 0.7)$ và dây cung nối hai đầu của nó, dây cung này nằm trên đường cong. (b) Hạn chế $\varphi(t) = f\big(P + t(Q - P)\big)$ với $0 \le t \le 1$: một parabol lồi nằm dưới dây cung của nó.
:::

Các hàm tuyến tính là lồi, với dấu bằng trong @eq:ext-convex. Một chuẩn là lồi, vì $\lVert (1 - t)\mathbf{x} + t\mathbf{y} \rVert \le (1 - t)\lVert \mathbf{x} \rVert + t \lVert \mathbf{y} \rVert$ theo bất đẳng thức tam giác. Với các hàm khả vi có hai tiêu chuẩn, một tiêu chuẩn dùng gradient và một tiêu chuẩn dùng ma trận Hesse.

::: proposition prop:ext-convex-tangent (Mặt phẳng tiếp xúc nằm dưới)
Cho $C \subseteq \mathbb{R}^n$ mở và lồi, và cho $f \colon C \to \mathbb{R}$ khả vi. Khi đó $f$ lồi khi và chỉ khi
$$ f(\mathbf{y}) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) \qquad \text{với mọi } \mathbf{x}, \mathbf{y} \in C . $$ {#eq:ext-tangent-below}
:::

::: proof
Giả sử $f$ lồi, và cho $\mathbf{x}, \mathbf{y} \in C$. Vì $C$ mở và lồi, tập các $t$ với $\mathbf{x} + t(\mathbf{y} - \mathbf{x}) \in C$ là một khoảng mở $I$ chứa $[0, 1]$. Trên $I$ hàm $\varphi(t) = f\big(\mathbf{x} + t(\mathbf{y} - \mathbf{x})\big)$ lồi, và theo quy tắc dây chuyền (@eq:chain-along-curve) nó khả vi với $\varphi'(0) = \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x})$. Phần 3 của @prop:convex-second-derivative cho $\varphi(1) \ge \varphi(0) + \varphi'(0)$, đó chính là @eq:ext-tangent-below.

Ngược lại, giả sử @eq:ext-tangent-below đúng, và cho $\mathbf{z} = (1 - t)\mathbf{x} + t\mathbf{y}$ với $t \in [0, 1]$. Áp dụng @eq:ext-tangent-below tại $\mathbf{z}$, một lần hướng về $\mathbf{x}$ và một lần hướng về $\mathbf{y}$:
$$ f(\mathbf{x}) \ge f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{x} - \mathbf{z}), \qquad f(\mathbf{y}) \ge f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{y} - \mathbf{z}) . $$
Nhân bất đẳng thức thứ nhất với $1 - t$ và bất đẳng thức thứ hai với $t$, rồi cộng lại. Vì $(1 - t)(\mathbf{x} - \mathbf{z}) + t(\mathbf{y} - \mathbf{z}) = \mathbf{0}$, kết quả là $(1 - t) f(\mathbf{x}) + t f(\mathbf{y}) \ge f(\mathbf{z})$.
:::

::: proposition prop:ext-convex-hessian (Tính lồi và ma trận Hesse)
Cho $C \subseteq \mathbb{R}^n$ mở và lồi, và cho $f \colon C \to \mathbb{R}$ thuộc lớp $C^2$.

1. Hàm $f$ lồi khi và chỉ khi $H_f(\mathbf{x})$ nửa xác định dương với mỗi $\mathbf{x} \in C$.
2. Nếu $H_f(\mathbf{x})$ xác định dương với mỗi $\mathbf{x} \in C$ thì $f$ lồi ngặt.
:::

::: proof
Giả sử $H_f$ nửa xác định dương trên $C$, và cho $\mathbf{x}, \mathbf{y} \in C$. Đoạn thẳng $[\mathbf{x}, \mathbf{y}]$ nằm trong $C$. Công thức Taylor với phần dư dạng Lagrange (@eq:hder-taylor-lagrange) cho một điểm $\mathbf{c}$ trên đoạn thẳng đó với
$$ f(\mathbf{y}) = f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) + \tfrac12 (\mathbf{y} - \mathbf{x})^{\mathsf T} H_f(\mathbf{c}) (\mathbf{y} - \mathbf{x}) . $$
Số hạng cuối $\ge 0$, nên @eq:ext-tangent-below đúng, và $f$ lồi theo @prop:ext-convex-tangent.

Ngược lại, giả sử $f$ lồi, cho $\mathbf{x} \in C$ và $\mathbf{h} \in \mathbb{R}^n$. Trên một khoảng mở nhỏ quanh 0, hàm $\varphi(t) = f(\mathbf{x} + t\mathbf{h})$ lồi và khả vi hai lần. Theo phần 2 của @prop:convex-second-derivative, $\varphi''(0) \ge 0$, và $\varphi''(0) = \mathbf{h}^{\mathsf T} H_f(\mathbf{x}) \mathbf{h}$ theo @eq:hder-second-along-segment. Điều này chứng minh phần 1.

Với phần 2, cho $\mathbf{x} \ne \mathbf{y}$, cho $0 < t < 1$ và $\mathbf{z} = (1 - t)\mathbf{x} + t\mathbf{y}$. Khi đó $\mathbf{x} \ne \mathbf{z}$, và công thức Taylor ở trên, từ $\mathbf{z}$ đến $\mathbf{x}$, có số hạng cuối dương. Vậy $f(\mathbf{x}) > f(\mathbf{z}) + \nabla f(\mathbf{z}) \cdot (\mathbf{x} - \mathbf{z})$, và tương tự với $\mathbf{y}$. Tổng có trọng số trong chứng minh của @prop:ext-convex-tangent bây giờ cho $(1 - t) f(\mathbf{x}) + t f(\mathbf{y}) > f(\mathbf{z})$.
:::

Chiều ngược lại của phần 2 không đúng: $x^4 + y^4$ lồi ngặt, nhưng ma trận Hesse của nó bằng không tại gốc tọa độ.

::: example ex:ext-convex-examples (Một số hàm lồi)
1. Một hàm bậc hai $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x}$ với ma trận đối xứng $A$ có $H_f = A$. Hàm này lồi khi $A$ nửa xác định dương, và lồi ngặt khi $A$ xác định dương. Hàm của @fig:ext-convex-bowl có $A = \begin{bmatrix} 1 & 1/4 \\ 1/4 & 2 \end{bmatrix}$, với $D = 2 - \tfrac{1}{16} > 0$.
2. Bình phương sai số $E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2$ của @sec:ext-least-squares có $H_E = 2A^{\mathsf T}A$, ma trận này nửa xác định dương. Vậy $E$ lồi.
3. Hàm $e^{x + y}$ có $H = e^{x + y} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, ma trận này nửa xác định dương. Vậy hàm này lồi, nhưng không lồi ngặt: nó không đổi trên mỗi đường thẳng $x + y = s$.
:::

## Điểm tới hạn của một hàm lồi

Lý do chính để nghiên cứu các hàm lồi là định lý sau. Với chúng, tiêu chuẩn địa phương của Fermat tìm ra cực tiểu toàn cục.

::: theorem thm:convex-critical-global (Điểm tới hạn của một hàm lồi là một cực tiểu toàn cục)
Cho $C \subseteq \mathbb{R}^n$ mở và lồi, cho $f \colon C \to \mathbb{R}$ lồi và khả vi, và cho $\mathbf{a} \in C$ là một điểm tới hạn của $f$. Khi đó $f(\mathbf{a}) \le f(\mathbf{x})$ với mọi $\mathbf{x} \in C$. Nếu $f$ lồi ngặt thì $\mathbf{a}$ là điểm duy nhất tại đó $f$ nhận giá trị này.
:::

::: proof
Theo @prop:ext-convex-tangent với $\nabla f(\mathbf{a}) = \mathbf{0}$, $f(\mathbf{x}) \ge f(\mathbf{a}) + \mathbf{0} \cdot (\mathbf{x} - \mathbf{a}) = f(\mathbf{a})$ với mọi $\mathbf{x} \in C$. Giả sử $f$ lồi ngặt, và $f(\mathbf{b}) = f(\mathbf{a})$ với $\mathbf{b} \ne \mathbf{a}$. Trung điểm $\mathbf{m} = \tfrac12 (\mathbf{a} + \mathbf{b})$ nằm trong $C$, và $f(\mathbf{m}) < \tfrac12 f(\mathbf{a}) + \tfrac12 f(\mathbf{b}) = f(\mathbf{a})$. Điều này mâu thuẫn với phần đầu.
:::

::: lean thm:convex-critical-global
:::

Vậy với một hàm lồi khả vi, phương trình $\nabla f = \mathbf{0}$ là tất cả những gì cần biết: mỗi nghiệm là một điểm cực tiểu toàn cục, và không cần đến đạo hàm cấp hai. Cực tiểu của @ex:ext-three-variables và các nghiệm bình phương tối thiểu của @prop:least-squares-minimum là những ví dụ. Với hàm bậc hai của @ex:ext-convex-examples có $A$ xác định dương, $\nabla f(\mathbf{x}) = A\mathbf{x} - \mathbf{b}$, và điểm cực tiểu duy nhất là $A^{-1}\mathbf{b}$.

## Phương pháp hạ gradient

Với một hàm nhiều biến, hệ $\nabla f = \mathbf{0}$ có thể quá khó để giải bằng tay, hoặc thậm chí quá lớn để giải bằng phép khử. Khi đó ta đi xuống dốc. Theo @thm:gradient-steepest, $-\nabla f(\mathbf{x})$ chỉ theo hướng mà $f$ giảm nhanh nhất. Vậy ta đi một bước có độ dài tỉ lệ với $\lVert \nabla f(\mathbf{x}) \rVert$ theo hướng này, rồi lặp lại:
$$ \mathbf{x}_{k+1} = \mathbf{x}_k - t_k \nabla f(\mathbf{x}_k) , \qquad k = 0, 1, 2, \dots $$ {#eq:ext-descent-step}
Đây là phương pháp **hạ gradient**. Số $t_k > 0$ là bước. Nếu $t_k$ quá nhỏ, quá trình đi xuống chậm. Nếu nó quá lớn, quá trình có thể vượt qua đáy thung lũng và leo lên sườn bên kia. Một quy tắc an toàn bắt đầu với một bước thử $t_0$ và chia đôi nó cho đến khi $f$ giảm một lượng đủ lớn. Đây là quy tắc quay lui của Armijo.

::: algorithm alg:gradient-descent (Hạ gradient với quy tắc quay lui)
1. cho $f$, gradient của nó, một điểm xuất phát $\mathbf{x}_0$, một bước thử $t_0 > 0$, một hằng số $c \in (0, 1)$ và một dung sai $\varepsilon > 0$
2. đặt $\mathbf{x} = \mathbf{x}_0$
3. lặp lại
4. | đặt $\mathbf{g} = \nabla f(\mathbf{x})$; nếu $\lVert \mathbf{g} \rVert \le \varepsilon$ thì trả về $\mathbf{x}$
5. | đặt $t = t_0$
6. | khi $f(\mathbf{x} - t\mathbf{g}) > f(\mathbf{x}) - c \, t \lVert \mathbf{g} \rVert^2$, đặt $t = t/2$
7. | đặt $\mathbf{x} = \mathbf{x} - t\mathbf{g}$
:::

Với một bước cố định $t$, bỏ các bước 5 và 6. Vòng lặp ở bước 6 kết thúc. Hàm $\psi(t) = f(\mathbf{x} - t\mathbf{g})$ có $\psi'(0) = -\lVert \mathbf{g} \rVert^2$ theo quy tắc dây chuyền, nên $\psi(t) = f(\mathbf{x}) - t \lVert \mathbf{g} \rVert^2 + o(t)$. Vì $c < 1$, giá trị này nhỏ hơn $f(\mathbf{x}) - ct\lVert \mathbf{g} \rVert^2$ với mọi $t > 0$ đủ nhỏ. Khi đó mỗi bước làm $f$ giảm ít nhất $ct\lVert \mathbf{g} \rVert^2$. Một $c$ nhỏ, chẳng hạn $10^{-4}$, chấp nhận phần lớn các bước có làm $f$ giảm.

Hai hàm Go đi theo thuật toán này. Hàm `Fixed` thực hiện $n$ bước với một $t$ cố định:

```go file=examples/N2/graddescent/graddescent.go region=fixed
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < n; k++ {
    x = step(x, grad(x), t) // x <- x - t grad f(x)
    path = append(path, x)
}
return path
```

Hàm `Backtracking` chọn mỗi bước theo quy tắc của bước 6:

```go file=examples/N2/graddescent/graddescent.go region=backtracking
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < maxIter; k++ {
    g := grad(x)
    gg := dot(g, g)
    if math.Sqrt(gg) <= tol {
        break // the gradient is small: stop
    }
    fx, t := f(x), t0
    y := step(x, g, t)
    for f(y) > fx-c*t*gg {
        t /= 2 // not enough decrease: halve the step
        y = step(x, g, t)
    }
    x = y
    path = append(path, x)
}
return path
```

## Hạ gradient trên một hàm bậc hai

Trên một hàm bậc hai ta có thể theo dõi chính xác từng bước. Cho $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ với $A$ xác định dương, có các trị riêng $0 < \lambda_{\min} \le \dots \le \lambda_{\max}$ và một cơ sở trực chuẩn gồm các vectơ riêng. Điểm cực tiểu là $\mathbf{0}$. Vì $\nabla f(\mathbf{x}) = A\mathbf{x}$, một bước cố định $t$ cho
$$ \mathbf{x}_{k+1} = (I - tA)\mathbf{x}_k . $$
Trong cơ sở gồm các vectơ riêng, tọa độ theo một vectơ riêng ứng với trị riêng $\lambda$ được nhân với $1 - t\lambda$ ở mỗi bước. Vậy $\mathbf{x}_k \to \mathbf{0}$ từ mọi điểm xuất phát đúng khi $|1 - t\lambda| < 1$ với mỗi trị riêng, tức là
$$ 0 < t < \frac{2}{\lambda_{\max}} . $$ {#eq:ext-descent-stable}
Tọa độ chậm nhất co lại theo hệ số $\max\big(|1 - t\lambda_{\min}|, |1 - t\lambda_{\max}|\big)$. Hệ số này nhỏ nhất khi $1 - t\lambda_{\min} = t\lambda_{\max} - 1$, tức là với $t = 2/(\lambda_{\min} + \lambda_{\max})$, và khi đó nó bằng
$$ \frac{\lambda_{\max} - \lambda_{\min}}{\lambda_{\max} + \lambda_{\min}} = \frac{\kappa - 1}{\kappa + 1}, \qquad \kappa = \frac{\lambda_{\max}}{\lambda_{\min}} . $$ {#eq:ext-descent-rate}
Khi tỉ số $\kappa$ lớn, các tập mức là những elip dài và hẹp, và hệ số gần bằng 1. Khi đó phương pháp hạ gradient chậm.

::: example ex:ext-descent-valley (Một thung lũng hẹp)
Cho $f(x, y) = \tfrac12 (x^2 + 10y^2)$, nên $A = \operatorname{diag}(1, 10)$ và $\kappa = 10$. Bước cố định tốt nhất là $t = 2/11$, và hệ số là $9/11$. Từ $(4, 1)$ bước đầu tiên cho
$$ \mathbf{x}_1 = \big( (1 - \tfrac{2}{11}) \cdot 4, \ (1 - \tfrac{20}{11}) \cdot 1 \big) = \big( \tfrac{36}{11}, -\tfrac{9}{11} \big) . $$
Cả hai tọa độ được nhân với $\pm \tfrac{9}{11}$ ở mỗi bước, nên $\lVert \mathbf{x}_k \rVert = (9/11)^k \lVert \mathbf{x}_0 \rVert$. Dấu của $y$ đổi ở mỗi bước, và đường đi chạy zíc zắc qua lại giữa hai sườn thung lũng, như trong @fig:ext-gradient-descent-path. Để đạt $\lVert \mathbf{x}_k \rVert \le 10^{-6} \lVert \mathbf{x}_0 \rVert$ cần $k \ge 6 \ln 10 / \ln(11/9) \approx 68.9$, tức là 69 bước. Bài kiểm thử Go kiểm tra số bước này. Với $t = 0.21$, lớn hơn cận $2/10$ của @eq:ext-descent-stable, hệ số với $y$ là $1 - 2.1 = -1.1$, và $|y_{50}| = 1.1^{50} \approx 117$: quá trình phân kỳ.
:::

::: figure fig:ext-gradient-descent-path {fig=n2-gradient-descent-path width=0.95}
Phương pháp hạ gradient trong hai thung lũng. (a) Thung lũng $\tfrac12(x^2 + 10y^2)$ với bước cố định $t = 2/11$ từ $(4, 1)$: mỗi bước băng qua thung lũng, và khoảng cách đến điểm cực tiểu co lại theo hệ số $9/11$. (b) Hàm Rosenbrock $100(y - x^2)^2 + (1 - x)^2$ với quy tắc quay lui từ $(-1.2, 1)$: đường đi rơi vào thung lũng cong dọc theo parabol nét đứt $y = x^2$ rồi bò chậm dọc theo nó về phía điểm cực tiểu $(1, 1)$.
:::

::: example ex:ext-rosenbrock (Hàm Rosenbrock)
Hàm Rosenbrock $f(x, y) = 100(y - x^2)^2 + (1 - x)^2$ là một hàm thử chuẩn. Hàm này không âm, và chỉ bằng 0 tại $(1, 1)$, nên cực tiểu của nó nằm ở đó. Điểm cực tiểu nằm ở đáy của một thung lũng cong hẹp dọc theo parabol $y = x^2$. Ma trận Hesse tại $(1, 1)$ là
$$ H = \begin{bmatrix} 802 & -400 \\ -400 & 200 \end{bmatrix}, \qquad \det H = 400, \qquad \operatorname{tr} H = 1002 , $$
với các trị riêng xấp xỉ $1001.6$ và $0.40$, nên $\kappa \approx 2500$. Khi đó hệ số @eq:ext-descent-rate xấp xỉ $0.9992$. Trong bài kiểm thử Go, quy tắc quay lui với $t_0 = 0.01$ và $c = 10^{-4}$ từ $(-1.2, 1)$ cần khoảng 6400 bước để đưa $\lVert \nabla f \rVert$ xuống dưới $10^{-4}$. Nó kết thúc gần $(1, 1)$, và $f$ giảm ở mỗi bước, như trong @fig:ext-gradient-descent-path. Chương 8 sẽ gặp phương pháp Newton, phương pháp này dùng ma trận Hesse và giải những bài toán như vậy trong vài bước.
:::

::: check chk:ext-convex
1. Hàm $f(x, y) = x^2 + xy + y^2 - 3y$ có lồi không? Dùng điều này để nói điểm tới hạn $(-1, 2)$ của nó trong @chk:ext-critical là loại điểm gì.
2. Với $f(x, y) = \tfrac12(x^2 + 4y^2)$, với những bước cố định $t$ nào thì phương pháp hạ gradient hội tụ từ mọi điểm xuất phát?
:::
