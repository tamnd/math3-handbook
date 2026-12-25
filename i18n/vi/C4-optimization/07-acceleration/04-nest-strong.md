---
title: "Trường hợp lồi mạnh"
source: content/C4-optimization/07-acceleration/04-nest-strong.md
source_hash: "18be8ab7"
translator: agent
reviewed_by: ""
---

Với một hàm $f$ $\mu$-lồi mạnh, phương pháp hạ gradient có hệ số $1 - 1/\kappa$ (@thm:gdes-strong-rate), nhưng phương pháp với $t_k$ chỉ có cận $1/k^2$. Một động lượng hằng, chọn theo $\kappa$, cho hệ số $1 - 1/\sqrt{\kappa}$. Trong mục này $f$ là $\mu$-lồi mạnh và L-trơn, $\kappa = L/\mu$, và $x^*$ là điểm cực tiểu.

## Động lượng hằng

::: algorithm alg:nest-agd-strong (Phương pháp Nesterov với động lượng hằng) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, các hằng số $L$ và $\mu$, một điểm xuất phát $x_0$ và một số bước $n$.
1. đặt $\beta = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ với $\kappa = L/\mu$, và $x = y = x_0$; ghi lại $f(x)$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $x^+ = y - \nabla f(y)/L$
4. | đặt $y = x^+ + \beta (x^+ - x)$ và $x = x^+$; ghi lại $f(x)$
5. trả về $x$ và bản ghi
:::

Viết bằng công thức, từ $x_{-1} = x_0$,
$$ x_{k+1} = y_k - \frac1L \nabla f(y_k) , \qquad y_{k+1} = x_{k+1} + \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \big( x_{k+1} - x_k \big) . $$ {#eq:nest-agd-strong}
Với $\kappa = 100$ động lượng là $\beta = 9/11 \approx 0.818$; quả cầu nặng của @thm:nest-heavy-ball-quadratic dùng bình phương của số này. Hàm `AGDStrong` trong `examples/C4/accel/` làm theo thuật toán. Thân vòng lặp của nó là

```go file=examples/C4/accel/accel.go region=agd-strong
for i := range x {
    next := y[i] - g[i]/L
    y[i] = next + beta*(next-x[i]) // constant momentum
    x[i] = next
}
```

## Tốc độ tuyến tính

::: theorem thm:nest-strong-rate (Tốc độ của phương pháp Nesterov cho các hàm lồi mạnh) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp tăng tốc"}
Cho $f$ là $\mu$-lồi mạnh và L-trơn với điểm cực tiểu $x^*$, và chạy @eq:nest-agd-strong từ $x_{-1} = x_0$. Khi đó với mỗi $k \ge 0$
$$ f(x_k) - f^* \le \Big( 1 - \frac{1}{\sqrt{\kappa}} \Big)^k \Big( f(x_0) - f^* + \frac{\mu}{2} \lVert x_0 - x^* \rVert^2 \Big) . $$ {#eq:nest-strong-rate}
:::

Nesterov chứng minh tốc độ này bằng các dãy ước lượng [@nesterov2018, Theorem 2.2.3]. Ta đưa ra một chứng minh bằng một [[lyapunov-function-algorithm|hàm Lyapunov của phương pháp]], như trong @sec:nest-method. Viết $q = 1/\sqrt{\kappa} = \sqrt{\mu/L}$, khi đó $\beta = (1 - q)/(1 + q)$ và $q^2 = \mu/L$. Đặt
$$ z_k = x_k + (\sqrt{\kappa} - 1)(x_k - x_{k-1}) , \qquad \Phi_k = f(x_k) - f^* + \frac{\mu}{2} \lVert z_k - x^* \rVert^2 . $$ {#eq:nest-strong-energy}
Khi đó $z_0 = x_0$, và $\Phi_0$ là số trong cặp ngoặc lớn của @eq:nest-strong-rate. Hai đẳng thức suy ra từ @eq:nest-agd-strong bằng phép thế:
$$ (1 + q) y_k = x_k + q z_k , \qquad z_{k+1} = (1 - q) z_k + q y_k - \frac{q}{\mu} \nabla f(y_k) . $$ {#eq:nest-strong-identities}
Đẳng thức thứ nhất cho $x_k - y_k = q (y_k - z_k)$. @exr:nest-strong-rate-proof viết đầy đủ phần đại số của chứng minh.

::: proof
Cố định $k$, và viết $y = y_k$, $z = z_k$ và $g = \nabla f(y)$.

Bước 1. Mức giảm đủ @eq:cvxf-sufficient-decrease cho $f(x_{k+1}) \le f(y) - \frac{1}{2L} \lVert g \rVert^2$.

Bước 2. Khai triển $\frac{\mu}{2} \lVert z_{k+1} - x^* \rVert^2$ bằng đẳng thức thứ hai và $\lVert (1 - q) a + q b \rVert^2 = (1 - q) \lVert a \rVert^2 + q \lVert b \rVert^2 - q (1 - q) \lVert a - b \rVert^2$, với $a = z - x^*$ và $b = y - x^*$. Số hạng $\frac{q^2}{2\mu} \lVert g \rVert^2 = \frac{1}{2L} \lVert g \rVert^2$ triệt tiêu với bước 1, và số hạng chéo là $-q \langle g, (y - x^*) + (1 - q)(z - y) \rangle$.

Bước 3. Tính lồi mạnh @eq:cvxf-strong-lower tại $y$ hướng về $x^*$ chặn $-q \langle g, y - x^* \rangle$ bởi $q (f^* - f(y)) - \frac{q\mu}{2} \lVert y - x^* \rVert^2$. Theo đẳng thức thứ nhất và tính lồi hướng về $x_k$, $-q(1 - q) \langle g, z - y \rangle = (1 - q) \langle g, x_k - y \rangle \le (1 - q)(f(x_k) - f(y))$.

Cộng ba bước. Các giá trị $f(y)$ và các số hạng chứa $\lVert y - x^* \rVert^2$ triệt tiêu, và
$$ \Phi_{k+1} \le (1 - q) \Phi_k - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 \le (1 - q) \Phi_k . $$
Vậy $f(x_k) - f^* \le \Phi_k \le (1 - q)^k \Phi_0$.
:::

## Đếm số bước

Vì $1 - q \le e^{-q}$, cận @eq:nest-strong-rate nhỏ hơn $\varepsilon$ khi $k \ge \sqrt{\kappa} \log(\Phi_0/\varepsilon)$. Phương pháp hạ gradient cần khoảng $\kappa \log(1/\varepsilon)$ bước (@cor:gdes-iteration-count). Theo @thm:nest-lower-strong, không phương pháp bậc nhất nào cần ít hơn một hằng số nhân $\sqrt{\kappa} \log(1/\varepsilon)$ bước, nên @alg:nest-agd-strong là tối ưu, sai khác một hệ số hằng.

Trên thung lũng $\frac12 (x^2 + 100 y^2)$ từ $(1, 1)$, phương pháp đạt $f < 10^{-6}$ sau $84$ bước, trong khi cận với $\Phi_0 = 51.5$ chỉ nhỏ hơn $10^{-6}$ từ $k = 169$. Phương pháp hạ gradient với bước $1/L$ cần $653$ bước (`TestCounts`).

Với $\kappa = 10$, $100$, $1000$ và $10^4$, phương pháp hạ gradient cần $63$, $653$, $6558$ và $65609$ bước, còn phương pháp Nesterov cần $23$, $84$, $275$ và $880$ bước (`TestCountsKappa`, @fig:nest-counts). Số điều kiện lớn gấp một trăm lần thì phương pháp hạ gradient tốn khoảng gấp một trăm lần số bước, còn phương pháp Nesterov tốn khoảng gấp mười lần.

::: figure fig:nest-counts {fig=c4-nest-counts width=0.85}
Số bước để đạt $f(x_k) < 10^{-6}$ trên $\frac12 (x^2 + \kappa y^2)$ từ $(1, 1)$, theo $\kappa$, trên các trục lôgarit. Phương pháp hạ gradient với bước $1/L$ nằm trên một đường thẳng có hệ số góc $1$, và phương pháp Nesterov với động lượng hằng @alg:nest-agd-strong nằm gần một đường thẳng có hệ số góc $\frac12$.
:::

## Các dãy ước lượng

Nesterov tìm ra phương pháp bằng một con đường khác [@nesterov2018, Section 2.2]. Một **dãy ước lượng** của $f$ là một dãy hàm $\phi_k$ cùng với các số $\lambda_k \to 0$ sao cho
$$ \phi_k(x) \le (1 - \lambda_k) f(x) + \lambda_k \phi_0(x) \qquad \text{for all } x \text{ and } k . $$ {#eq:nest-estimate}
Nếu một phương pháp giữ được $f(x_k) \le \min \phi_k$, thì
$$ f(x_k) \le \phi_k(x^*) \le (1 - \lambda_k) f^* + \lambda_k \phi_0(x^*) , $$
nên $f(x_k) - f^* \le \lambda_k \big( \phi_0(x^*) - f^* \big)$. Nesterov xây dựng các $\phi_k$ là các hàm bậc hai, mỗi hàm là một tổ hợp của $\phi_{k-1}$ và cận dưới @eq:cvxf-strong-lower tại một điểm mới, và ông chọn các điểm sao cho $f(x_k) \le \min \phi_k$ luôn đúng. Với $\phi_0(x) = f(x_0) + \frac{\mu}{2} \lVert x - x_0 \rVert^2$ và $\lambda_k = (1 - 1/\sqrt{\kappa})^k$, cách này cho @eq:nest-strong-rate.

::: check chk:nest-strong
Cho $\kappa = 400$. Tính động lượng $\beta$ của @alg:nest-agd-strong và hệ số $1 - 1/\sqrt{\kappa}$ của @thm:nest-strong-rate. Cận cần bao nhiêu bước để giảm $\Phi_0$ đi một hệ số $10^{-6}$? So sánh với hệ số $1 - 1/\kappa$ của phương pháp hạ gradient.
:::
