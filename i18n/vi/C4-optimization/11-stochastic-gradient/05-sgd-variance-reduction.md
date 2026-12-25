---
title: "Giảm phương sai"
source: content/C4-optimization/11-stochastic-gradient/05-sgd-variance-reduction.md
source_hash: "6d60360d"
translator: agent
reviewed_by: ""
---

Nhiễu của SGD không triệt tiêu tại điểm cực tiểu, vì $\sigma^2(x^*) > 0$. Điều này buộc phải dùng các bước ngắn và chịu tốc độ chậm $1/k$. Phương pháp hạ gradient không có nhiễu và có tốc độ tuyến tính, nhưng mỗi bước của nó tốn $n$ gradient. Trên một tổng hữu hạn ta có thể có cả hai: một bước rẻ mà nhiễu của nó triệt tiêu tại $x^*$. Các phương pháp làm được điều này được gọi là các phương pháp **giảm phương sai**.

## SVRG

Giữ một điểm chụp $\tilde x$ cùng gradient đầy đủ $\nabla f(\tilde x)$ của nó, được tính một lần. Gần $\tilde x$, sai số $\nabla f_i(x) - \nabla f(x)$ của một số hạng gần với sai số $\nabla f_i(\tilde x) - \nabla f(\tilde x)$ của nó tại điểm chụp, mà ta đã biết. Hãy trừ đi sai số đã biết đó.

::: definition def:sgd-svrg (SVRG)
Cho $f$ là một tổng hữu hạn @eq:sgd-finite-sum. Với một điểm chụp $\tilde x$ và một điểm $x$, gradient **SVRG** với chỉ số $i$ là
$$ v = \nabla f_i(x) - \nabla f_i(\tilde x) + \nabla f(\tilde x) . $$ {#eq:sgd-svrg-gradient}
Phương pháp SVRG chạy theo các epoch. Mỗi epoch tính $\nabla f(\tilde x)$, bắt đầu tại $x_0 = \tilde x$, thực hiện $m$ bước $x_{t+1} = x_t - \eta v_t$ với gradient @eq:sgd-svrg-gradient tại $x_t$ và một chỉ số đều mới $i_t$ ở mỗi bước, rồi đặt một điểm chụp mới.
:::

::: lean def:sgd-svrg
:::

::: algorithm alg:sgd-svrg (SVRG) {lean="none: thủ tục rút các chỉ số ngẫu nhiên, nên kết quả của nó là ngẫu nhiên và không có giá trị chính xác để chứng minh"}
Đầu vào: các số hạng $f_1, \dots, f_n$ cùng một quy tắc tính $\nabla f_i$, một điểm xuất phát $\tilde x_0$, một bước $\eta$, một số $m$ bước trong, và một số $S$ epoch.
1. đặt $\tilde x = \tilde x_0$
2. với $s = 1, \dots, S$:
3. | tính $\tilde g = \nabla f(\tilde x)$, với chi phí $n$ gradient của các số hạng
4. | đặt $x = \tilde x$
5. | với $t = 0, \dots, m - 1$:
6. | | rút $i$ ngẫu nhiên đều từ $\{1, \dots, n\}$
7. | | đặt $x = x - \eta \big( \nabla f_i(x) - \nabla f_i(\tilde x) + \tilde g \big)$
8. | đặt $\tilde x = x$
9. trả về $\tilde x$
:::

Một epoch tốn $n + 2m$ gradient của các số hạng. Hàm `SVRG` trong `examples/C4/stochastic/` có bước trong

```go file=examples/C4/stochastic/stochastic.go region=svrg
i := r.Intn(p.N())
p.GradI(i, x, g1)
p.GradI(i, xt, g2)
for j := range x { // v = ∇f_i(x) − ∇f_i(x̃) + ∇f(x̃)
    x[j] -= eta * (g1[j] - g2[j] + mu[j])
}
```

Dòng 8 lấy điểm lặp trong cuối cùng làm điểm chụp mới, như thường làm trong thực hành. Chứng minh dưới đây dùng một biến thể: điểm chụp mới là $x_t$ với một chỉ số $t$ rút ngẫu nhiên đều từ $\{0, \dots, m - 1\}$.

::: proposition prop:sgd-svrg-variance (Gradient SVRG) {lean="none: cận phương sai cần tính đồng bức của các hàm lồi trơn, mà Mathlib không có"}
Cho mỗi $f_i$ lồi và L-trơn, và cho $x^*$ là một điểm cực tiểu của $f$. Gradient SVRG @eq:sgd-svrg-gradient với một chỉ số đều thỏa mãn $\mathbb{E}\, v = \nabla f(x)$ và
$$ \mathbb{E} \lVert v \rVert^2 \le 4L \big( f(x) - f^* + f(\tilde x) - f^* \big) . $$ {#eq:sgd-svrg-variance}
:::

::: proof
Trung bình của $\nabla f_i(x) - \nabla f_i(\tilde x)$ là $\nabla f(x) - \nabla f(\tilde x)$ theo @prop:sgd-unbiased, nên $\mathbb{E}\, v = \nabla f(x)$. Với khẳng định thứ hai, trước hết ta chứng minh rằng với mọi $y$
$$ \frac1n \sum_{i=1}^n \lVert \nabla f_i(y) - \nabla f_i(x^*) \rVert^2 \le 2L \big( f(y) - f^* \big) . $$ {#eq:sgd-gradient-gap}
Hàm $\phi_i(z) = f_i(z) - f_i(x^*) - \langle \nabla f_i(x^*), z - x^* \rangle$ lồi và L-trơn, với $\nabla \phi_i(x^*) = 0$, nên giá trị nhỏ nhất của nó là $\phi_i(x^*) = 0$. Theo @eq:cvxf-sufficient-decrease, $0 \le \phi_i(y) - \frac{1}{2L} \lVert \nabla \phi_i(y) \rVert^2$, tức là $\lVert \nabla f_i(y) - \nabla f_i(x^*) \rVert^2 \le 2L \phi_i(y)$. Trung bình của các $\phi_i(y)$ là $f(y) - f^* - \langle \nabla f(x^*), y - x^* \rangle = f(y) - f^*$, và điều này cho @eq:sgd-gradient-gap.

Bây giờ viết $v = p + q$ với $p = \nabla f_i(x) - \nabla f_i(x^*)$ và $q = -\big( \nabla f_i(\tilde x) - \nabla f_i(x^*) - \nabla f(\tilde x) \big)$, ở đây ta đã dùng $\nabla f(x^*) = 0$. Khi đó $\lVert v \rVert^2 \le 2 \lVert p \rVert^2 + 2 \lVert q \rVert^2$. Vectơ $-q$ là vectơ ngẫu nhiên $u = \nabla f_i(\tilde x) - \nabla f_i(x^*)$ trừ đi trung bình $\nabla f(\tilde x)$ của nó. Một phương sai không vượt quá trung bình bình phương, nên $\mathbb{E} \lVert q \rVert^2 \le \mathbb{E} \lVert u \rVert^2$ theo @eq:sgd-variance-shortcut. Áp dụng @eq:sgd-gradient-gap cho $\mathbb{E} \lVert p \rVert^2$ với $y = x$ và cho $\mathbb{E} \lVert u \rVert^2$ với $y = \tilde x$.
:::

Vậy trung bình bình phương của gradient SVRG triệt tiêu khi $x$ và $\tilde x$ tiến tới $x^*$, và một cỡ bước hằng có thể hội tụ mà không vướng mức nền của @thm:sgd-constant-step.

## Tốc độ tuyến tính

::: theorem thm:sgd-svrg-rate (Tốc độ tuyến tính của SVRG) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp giảm phương sai"}
Cho mỗi $f_i$ lồi và L-trơn, và cho $f$ lồi mạnh với môđun $\mu$. Chạy SVRG với một bước $\eta < 1/(2L)$, $m$ bước trong, và điểm chụp mới được rút ngẫu nhiên đều từ các điểm lặp trong $x_0, \dots, x_{m-1}$. Nếu
$$ \rho = \frac{1}{\mu \eta (1 - 2L\eta) m} + \frac{2L\eta}{1 - 2L\eta} < 1 , $$ {#eq:sgd-svrg-rho}
thì các điểm chụp thỏa mãn $\mathbb{E} f(\tilde x_s) - f^* \le \rho^s \big( f(\tilde x_0) - f^* \big)$.
:::

Kế hoạch chứng minh (chi tiết trong @exr:sgd-svrg-rate-proof):

1. Trong một epoch, khai triển $\lVert x_{t+1} - x^* \rVert^2$ như trong @prop:sgd-one-step, với $v_t$ thay cho gradient ngẫu nhiên. Dùng $\mathbb{E}\, v_t = \nabla f(x_t)$, tính lồi và @eq:sgd-svrg-variance. Điều này cho $\mathbb{E} \lVert x_{t+1} - x^* \rVert^2 \le \mathbb{E} \lVert x_t - x^* \rVert^2 - 2\eta (1 - 2L\eta) \mathbb{E}(f(x_t) - f^*) + 4L\eta^2 (f(\tilde x) - f^*)$.
2. Lấy tổng theo $t = 0, \dots, m - 1$ với $x_0 = \tilde x$. Trung bình của các $f(x_t)$ là giá trị kỳ vọng của $f$ tại điểm chụp mới. Chặn $\lVert \tilde x - x^* \rVert^2 \le \frac{2}{\mu} (f(\tilde x) - f^*)$ theo @eq:cvxf-strong-lower, rồi chia cho $2\eta(1 - 2L\eta)m$.

Lựa chọn $\eta = 1/(10L)$ và $m = 50L/\mu$ cho $\rho = \frac14 + \frac14 = \frac12$. Tỉ số $\kappa = L/\mu$ đóng vai trò của một số điều kiện, với hằng số $L$ của các số hạng.

::: corollary cor:sgd-total-cost (Chi phí của SVRG) {lean="none: chứng minh cần tốc độ hội tụ của SVRG, mà Mathlib không có"}
Dưới các điều kiện của @thm:sgd-svrg-rate, đặt $\kappa = L/\mu$, $\eta = 1/(10L)$ và $m \ge 50\kappa$. Khi đó $\mathbb{E} f(\tilde x_s) - f^* \le \varepsilon \big( f(\tilde x_0) - f^* \big)$ sau $s = \lceil \log_2(1/\varepsilon) \rceil$ epoch, với chi phí $(n + 2m) s$ gradient của các số hạng. Với $m = \lceil 50 \kappa \rceil$, chi phí này là $O\big( (n + \kappa) \log(1/\varepsilon) \big)$.
:::

::: proof
Số $\rho$ của @eq:sgd-svrg-rho giảm theo $m$, và $m = 50\kappa$ cho $\rho = \frac12$. Vậy $\rho^s \le 2^{-s} \le \varepsilon$. Mỗi epoch tốn $n + 2m \le n + 100\kappa + 2$ gradient của các số hạng.
:::

Phương pháp hạ gradient với bước $1/L$ giảm khoảng cách giá trị theo thừa số $1 - \mu/L$ ở mỗi bước (@thm:gdes-strong-rate). Nó cần khoảng $\kappa \log(1/\varepsilon)$ bước, mỗi bước tốn $n$ gradient, tức là $O(n \kappa \log(1/\varepsilon))$ gradient của các số hạng. SVRG thay tích $n\kappa$ bằng tổng $n + \kappa$. Hằng số $L$ của các số hạng có thể lớn hơn hằng số $L_f$ của $f$, nhưng nhiều nhất là gấp $n$ lần. Vậy $n + \kappa \le n(1 + L_f/\mu)$, và SVRG không bao giờ kém hơn về bậc.

@fig:sgd-svrg chạy ba phương pháp trên bài toán hồi quy logistic của @sec:sgd-finite-sums. SVRG dùng $\eta = 1/(10 L_{\max})$ và giá trị thường dùng trong thực hành $m = 2n$, nên mỗi epoch tốn năm lượt. Nó cần $40$ lượt để đạt khoảng cách giá trị $10^{-8}$, so với $222$ lượt của phương pháp hạ gradient.

::: figure fig:sgd-svrg {fig=c4-sgd-svrg width=1}
Khoảng cách giá trị $f(x) - f^*$ trên bài toán hồi quy logistic với $n = 1000$ mẫu trong $\mathbb{R}^{10}$ và $\lambda = 10^{-3}$, theo số lượt qua dữ liệu, trên thang lôgarit. SGD với bước $0.1$ giảm trong vài lượt rồi ở lại giữa $2.0 \cdot 10^{-4}$ và $8.1 \cdot 10^{-3}$. Phương pháp hạ gradient với bước $1/L$ đạt $10^{-4}$ sau $87$ lượt và $10^{-8}$ sau $222$ lượt. SVRG với $\eta = 1/(10 L_{\max})$ và các epoch gồm $m = 2n$ bước, được đánh dấu bằng các chấm, đạt $10^{-4}$ sau $15$ lượt, $10^{-8}$ (đường chấm chấm) sau $40$ lượt, và $6.9 \cdot 10^{-13}$ sau $60$ lượt.
:::

SVRG tính một gradient đầy đủ tại mỗi điểm chụp. Hai phương pháp khác tránh được việc này, với cái giá là bộ nhớ. SAG giữ trong một bảng gradient được tính gần nhất cho mỗi số hạng, và bước theo trung bình của bảng [@schmidt2017]. SAGA dùng bảng như SVRG dùng điểm chụp: với bảng $y_1, \dots, y_n$, gradient $\nabla f_i(x) - y_i + \frac1n \sum_j y_j$ của nó là không chệch [@defazio2014]. Nói chung cả hai đều lưu $n$ vectơ. Với các mô hình tuyến tính, mỗi $\nabla f_i$ là một bội của $a_i$, nên bảng chỉ chứa $n$ số. Cả hai đều có tốc độ tuyến tính với chi phí cỡ $(n + \kappa) \log(1/\varepsilon)$.

::: check chk:sgd-svrg
Cho $L = 1$ và $\mu = 0.01$, và lấy $\eta = 0.1$ và $m = 5000$ trong @thm:sgd-svrg-rate. Tính $\rho$. Với $n = 10^5$, SVRG cần bao nhiêu gradient của các số hạng để giảm khoảng cách giá trị theo thừa số $10^{-6}$? Phương pháp hạ gradient cần bao nhiêu, với thừa số $1 - \mu/L$ cho mỗi bước?
:::
