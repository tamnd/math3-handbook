---
title: Lấy điều kiện cho vectơ Gauss và bộ lọc Kalman
source: content/P3-probability-theory/09-conditional-expectations/07-cexp-gaussian.md
source_hash: "b5554a5e"
translator: agent
reviewed_by: ""
---

Với các vectơ Gauss, mọi kỳ vọng có điều kiện đều là một hàm afin, và mọi phân phối có điều kiện đều là phân phối Gauss. Vậy một vài kỳ vọng và phương sai chứa toàn bộ thông tin. Ta bắt đầu với một mẫu.

## Một mẫu chia ô

Hàm Go `BinnedRegression` sinh $100\,000$ cặp $(X, Y)$ các biến chuẩn tắc với hệ số tương quan $\rho = 0.8$, với hạt giống $2$. Hàm này xếp các cặp theo $Y$ vào các ô $[-2.5, -2), [-2, -1.5), \ldots, [2, 2.5)$, và lấy trung bình của $X$ trong mỗi ô. Đây là sáu trong mười ô:

| ô của $Y$ | $[-2.5, -2)$ | $[-1.5, -1)$ | $[-0.5, 0)$ | $[0, 0.5)$ | $[1, 1.5)$ | $[2, 2.5)$ |
| --- | --- | --- | --- | --- | --- | --- |
| trung bình của $Y$ | $-2.2145$ | $-1.2248$ | $-0.2456$ | $0.2470$ | $1.2226$ | $2.2049$ |
| trung bình của $X$ | $-1.7659$ | $-0.9813$ | $-0.1968$ | $0.1943$ | $0.9680$ | $1.7775$ |
| $0.8 \times$ trung bình của $Y$ | $-1.7716$ | $-0.9799$ | $-0.1965$ | $0.1976$ | $0.9781$ | $1.7639$ |

Các giá trị trung bình nằm theo đường thẳng $x = 0.8 y$. P1 đã tìm ra đường thẳng này cho một hàm mật độ chuẩn hai chiều (@fig:ce-bvn-regression). @fig:cexp-gaussian cho thấy thêm rằng độ phân tán của $X$ trong một ô hẹp không phụ thuộc vào ô.

::: figure fig:cexp-gaussian {fig=p3-cexp-gaussian width=1.0 panels=2}
Một cặp Gauss với $\rho = 0.8$. (a) $1000$ điểm $(Y, X)$, các giá trị trung bình của $X$ trong các ô của $Y$ (chấm lớn), và đường thẳng $x = 0.8 y$. (b) Biểu đồ tần suất của $X$ cho các điểm trong số $100\,000$ điểm có $0.95 \le Y < 1.05$, và hàm mật độ chuẩn với kỳ vọng $0.8$ và phương sai $0.36$.
:::

## Định lý

Cho $(X, Y)$ là một vectơ Gauss trong $\mathbb{R}^{1 + m}$ (@def:lind-gaussian-vector), với $X$ thực và $Y = (Y_1, \ldots, Y_m)$. Ký hiệu $\mu_X$ và $\mu_Y$ là các kỳ vọng, $\Sigma_{YY}$ là ma trận hiệp phương sai của $Y$, và $c \in \mathbb{R}^m$ là vectơ có các thành phần $c_j = \operatorname{Cov}(X, Y_j)$.

::: proposition prop:cexp-gaussian (Lấy điều kiện trong một vectơ Gauss)
Cho $\Sigma_{YY}$ khả nghịch, đặt $a = \Sigma_{YY}^{-1} c$, và đặt $v = \operatorname{Var} X - \langle a, c \rangle$. Khi đó

1. $\mathbb{E}[X \mid Y] = \mu_X + \langle a, Y - \mu_Y \rangle$;
2. phân phối $N\big(\mu_X + \langle a, y - \mu_Y \rangle, v\big)$ là một phân phối có điều kiện chính quy của $X$ khi $Y = y$.

Hơn nữa sai số $W = X - \mathbb{E}[X \mid Y]$ độc lập với $Y$, và có phân phối $N(0, v)$.
:::

::: proof
Đặt $W = X - \mu_X - \langle a, Y - \mu_Y \rangle$. Vectơ $(W, Y)$ là một ảnh afin của $(X, Y)$, nên nó là vectơ Gauss theo @prop:lind-gaussian-linear. Kỳ vọng của nó là $(0, \mu_Y)$, và $\operatorname{Cov}(W, Y_j) = c_j - (\Sigma_{YY} a)_j = 0$. Theo @prop:lind-uncorrelated-independent, $W$ độc lập với $Y$. Phương sai của nó là $\operatorname{Var} X - 2 \langle a, c \rangle + \langle a, \Sigma_{YY} a \rangle = \operatorname{Var} X - \langle a, c \rangle = v$.

1. Viết $X = W + h(Y)$ với $h(y) = \mu_X + \langle a, y - \mu_Y \rangle$. Theo @prop:cexp-independent, $\mathbb{E}[W \mid Y] = 0$, và $\mathbb{E}[h(Y) \mid Y] = h(Y)$.

2. Với các tập Borel $A$ và $B$, phân phối tích của $(W, Y)$ (@prop:indep-product-law) và định lý Tonelli cho
$$ \mathbb{P}(X \in B, Y \in A) = \int_A \mathbb{P}\big(W + h(y) \in B\big) \, \mathbb{P}_Y(dy) . $$
Phân phối của $W + h(y)$ là $N(h(y), v)$, nên đây chính là @eq:cexp-regular.
:::

::: lean prop:cexp-gaussian
:::

Với $m = 1$ và các biến chuẩn tắc có hệ số tương quan $\rho$, ta được $a = \rho$ và $v = 1 - \rho^2$. Với $\rho = 0.8$, đây là đường thẳng của bảng và phương sai $0.36$ của @fig:cexp-gaussian. Phương sai có điều kiện $v$ không phụ thuộc vào $y$, và nó nhỏ hơn $\operatorname{Var} X$ trừ khi $c = 0$. Một phép đo Gauss luôn có ích, và có ích cùng một mức dù kết quả đo là gì.

Phần 1 cho thấy nhiều hơn thế. Vì $\mathbb{E}[X \mid Y]$ là afin theo $Y$, phép chiếu của @thm:cexp-l2-projection lên toàn bộ $L^2(\sigma(Y))$ trùng với phép chiếu lên không gian $m + 1$ chiều sinh bởi $1, Y_1, \ldots, Y_m$. Với các vectơ Gauss, dự đoán tốt nhất chính là dự đoán afin tốt nhất, và đại số tuyến tính tính được nó.

## Bộ lọc Kalman

Một đại lượng ẩn chuyển động ngẫu nhiên, và ở mỗi bước ta đo nó với nhiễu:
$$ X_k = X_{k-1} + W_k , \qquad Y_k = X_k + V_k , \qquad k = 1, 2, \ldots $$
Ở đây $X_0 \sim N(m_0, p_0)$, $W_k \sim N(0, q)$ và $V_k \sim N(0, r)$, với $q, r > 0$, tất cả đều độc lập. Đặt $\mathcal{Y}_k = \sigma(Y_1, \ldots, Y_k)$, với $\mathcal{Y}_0 = \{\emptyset, \Omega\}$. Mọi họ hữu hạn các $X_j$ và $Y_j$ là một ảnh afin của các biến chuẩn độc lập, nên nó là một vectơ Gauss. Mục tiêu là phân phối có điều kiện của $X_k$ theo $\mathcal{Y}_k$. Theo @prop:cexp-gaussian, phân phối đó là $N(m_k, p_k)$ với $m_k = \mathbb{E}[X_k \mid \mathcal{Y}_k]$ và một số $p_k$ nào đó.

::: proposition prop:cexp-kalman (Công thức truy hồi Kalman) {lean="none: thư viện này chưa định nghĩa mô hình bước ngẫu nhiên ẩn với các nhiễu Gauss độc lập, nên chưa suy ra phép truy hồi từ phép lấy điều kiện của một vectơ Gauss"}
Đặt $p_k^- = p_{k-1} + q$ và $g_k = p_k^-/(p_k^- + r)$. Khi đó
$$ m_k = m_{k-1} + g_k (Y_k - m_{k-1}) , \qquad p_k = (1 - g_k) \, p_k^- . $$ {#eq:cexp-kalman}
:::

::: proof
Giả sử $X_{k-1} - m_{k-1}$ có kỳ vọng $0$, phương sai $p_{k-1}$, và độc lập với $\mathcal{Y}_{k-1}$. Điều này đúng với $k = 1$. Bước cuối của chứng minh này cho thấy $X_k - m_k$ có cùng ba tính chất đó, với phương sai $p_k$, nên phép quy nạp tiếp tục được.

Sai số $e = X_k - m_{k-1} = (X_{k-1} - m_{k-1}) + W_k$ có kỳ vọng $0$ và phương sai $p_k^-$. Nó không tương quan với $Y_1, \ldots, Y_{k-1}$, vì cả hai số hạng đều độc lập với chúng. Phần đổi mới $I = Y_k - m_{k-1} = e + V_k$ cũng không tương quan với chúng, và $\operatorname{Var} I = p_k^- + r$ và $\operatorname{Cov}(e, I) = p_k^-$.

Đặt $Z = m_{k-1} + g_k I$, là một biến $\mathcal{Y}_k$-đo được. Khi đó $X_k - Z = e - g_k I$ có kỳ vọng $0$, không tương quan với $Y_1, \ldots, Y_{k-1}$, và
$$ \operatorname{Cov}(e - g_k I, I) = p_k^- - g_k (p_k^- + r) = 0 . $$
Vì $Y_k = I + m_{k-1}$ và $m_{k-1}$ là một hàm afin của $Y_1, \ldots, Y_{k-1}$, hiệu này cũng không tương quan với $Y_k$. Vectơ $(X_k - Z, Y_1, \ldots, Y_k)$ là vectơ Gauss, nên $X_k - Z$ độc lập với $\mathcal{Y}_k$ (@prop:lind-uncorrelated-independent). Theo @prop:cexp-independent, $\mathbb{E}[X_k - Z \mid \mathcal{Y}_k] = 0$, nên $m_k = Z$. Cuối cùng $p_k = \operatorname{Var}(e - g_k I) = p_k^- - 2 g_k p_k^- + g_k^2 (p_k^- + r) = (1 - g_k) p_k^-$.
:::

Mỗi bước gồm hai nửa. Bước dự đoán cộng thêm phương sai $q$ của bước di chuyển. Bước cập nhật dời ước lượng về phía số đo theo tỉ lệ $g_k$, gọi là hệ số Kalman, lớn khi dự đoán không chắc chắn và số đo chính xác. Đây là cảm biến của P1, Mục 8.5, được áp dụng một lần ở mỗi bước. @alg:cexp-kalman chạy công thức truy hồi.

::: algorithm alg:cexp-kalman (Bộ lọc Kalman một chiều) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/condexp/condexp.go region=kalman
// Kalman runs the Kalman filter for the hidden walk X_k = X_{k-1} + W_k and
// the observations Y_k = X_k + V_k, with W_k ~ N(0, q), V_k ~ N(0, r) and
// X_0 ~ N(m0, p0), all independent. It returns the means m_k = E[X_k | Y_1,
// ..., Y_k] and the variances p_k of the conditional laws, for k = 1, ..., n.
func Kalman(y []float64, q, r, m0, p0 float64) (m, p []float64) {
    m = make([]float64, len(y))
    p = make([]float64, len(y))
    mean, v := m0, p0
    for k, obs := range y {
        v += q                   // predict: the law of X_k given Y_1, ..., Y_{k-1}
        g := v / (v + r)         // the gain
        mean += g * (obs - mean) // update with Y_k
        v *= 1 - g
        m[k], p[k] = mean, v
    }
    return m, p
}
```
:::

Các phép thử của gói kiểm tra công thức truy hồi với một phép tính trực tiếp. Với $q = 1$, $r = 4$, $m_0 = 0$, $p_0 = 1$ và các số đo $Y_1 = 1.3$, $Y_2 = -0.4$, @eq:cexp-kalman cho $m_1 = 0.433333$, $p_1 = \frac43$, và $m_2 = 0.126316$, $p_2 = \frac{28}{19} = 1.473684$. Áp dụng @prop:cexp-gaussian cho vectơ $(X_2, Y_1, Y_2)$, không dùng công thức truy hồi, cũng cho đúng các số này.

Các phương sai $p_k$ không phụ thuộc vào các số đo. Chúng hội tụ tới điểm bất động của $p \mapsto (p + q) r/(p + q + r)$, là nghiệm dương của $p^2 + qp - qr = 0$. Với $q = 1$ và $r = 4$, điểm này là $p_\infty = 1.5616$, với hệ số Kalman $0.3904$. @fig:cexp-kalman cho thấy một lần chạy. Với hạt giống $3$, $200$ bước và điểm xuất phát $X_0 = 0$, tức là $m_0 = p_0 = 0$, căn sai số bình phương trung bình của các số đo thô là $1.9462$, gần $\sqrt{r} = 2$, và của bộ lọc là $1.3186$, gần $\sqrt{p_\infty} = 1.2496$.

::: figure fig:cexp-kalman {fig=p3-cexp-kalman width=1.0 panels=2}
Bộ lọc Kalman với $q = 1$ và $r = 4$. (a) Một bước ngẫu nhiên ẩn $X_k$ (đường mảnh), các số đo $Y_k$ (chấm), và ước lượng $m_k$ cùng dải $m_k \pm 2\sqrt{p_k}$. (b) Phương sai $p_k$ theo $k$, xuất phát từ $p_0 = 0$ và từ $p_0 = 10$. Cả hai đều tiến tới $p_\infty = 1.5616$ (nét đứt).
:::

::: check chk:cexp-gaussian
1. Cho $(X, Y)$ là cặp Gauss với $\operatorname{Var} X = 4$, $\operatorname{Var} Y = 1$, $\operatorname{Cov}(X, Y) = 1$ và các kỳ vọng bằng $0$. Tìm $\mathbb{E}[X \mid Y]$ và phương sai có điều kiện.
2. Trong bộ lọc Kalman, giới hạn của $g_k$ và $m_k$ khi $r \to 0$ là gì?
3. Chứng minh rằng $p_k \le r$ với mọi $k \ge 1$.
:::
