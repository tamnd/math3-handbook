---
title: "Quả cầu nặng"
source: content/C4-optimization/07-acceleration/01-nest-heavy-ball.md
source_hash: "7d3fec29"
translator: agent
reviewed_by: ""
---

[[gradient-descent|Phương pháp hạ gradient]] quên quá khứ: bước từ $x_k$ chỉ dùng $\nabla f(x_k)$. Trên một thung lũng dài, các điểm lặp lắc từ vách này sang vách kia và tiến chậm dọc theo đáy. Ý tưởng của Polyak là giữ lại một phần của bước trước [@polyak1964]. Các bước ngang qua thung lũng đổi dấu và triệt tiêu nhau, còn các bước dọc theo đáy cộng dồn lại.

## Phương pháp

::: definition def:nest-heavy-ball (Phương pháp quả cầu nặng)
Cho $f$ khả vi, cho $\alpha > 0$ và $0 \le \beta < 1$, và cho $x_0$ là một điểm xuất phát. **Phương pháp quả cầu nặng** đặt $x_{-1} = x_0$ và, với $k = 0, 1, 2, \dots$,
$$ x_{k+1} = x_k - \alpha \nabla f(x_k) + \beta (x_k - x_{k-1}) . $$ {#eq:nest-heavy-ball}
Số hạng $\beta (x_k - x_{k-1})$ là **động lượng**, và số $\beta$ là hệ số của nó.
:::

::: lean def:nest-heavy-ball
:::

Phương pháp này còn được gọi là phương pháp động lượng. Với $\beta = 0$ nó là phương pháp hạ gradient với bước $\alpha$. Cái tên đến từ một quả cầu có khối lượng đơn vị lăn trên đồ thị của $f$, bị hãm bởi một lực ma sát với hệ số $a > 0$:
$$ \ddot x(t) + a \dot x(t) + \nabla f(x(t)) = 0 . $$ {#eq:nest-heavy-ball-ode}
Thay các đạo hàm bằng các hiệu $(x_{k+1} - 2x_k + x_{k-1})/h^2$ và $(x_k - x_{k-1})/h$ với một bước thời gian $h$, rồi giải ra $x_{k+1}$. Kết quả là @eq:nest-heavy-ball với $\alpha = h^2$ và $\beta = 1 - ah$. @fig:nest-heavy-ball vẽ quả cầu trong một thung lũng một biến.

::: figure fig:nest-heavy-ball {fig=c4-nest-heavy-ball width=1}
Quả cầu nặng trên $f(x) = \frac12 x^2$ với $\alpha = 0.1$ và $\beta = 0.7$, từ $x_0 = x_{-1} = 2$. (a) Các vị trí $x_0, \dots, x_{10}$ trên đồ thị của $f$: $2$, $1.8$, $1.48$, $1.108$, và cứ thế. Quả cầu đi qua đáy giữa $x_6$ và $x_7$ rồi leo lên tới $x_{10} = -0.308$. (b) Quả cầu nặng so với phương pháp hạ gradient cùng bước, $x_k = 2 \cdot 0.9^k$. Biên độ của quả cầu nặng co lại như $0.837^k$.
:::

Trong @fig:nest-heavy-ball hệ thức truy hồi là $x_{k+1} = 1.6 x_k - 0.7 x_{k-1}$. Đa thức đặc trưng $z^2 - 1.6 z + 0.7$ của nó có hai nghiệm phức với môđun $\sqrt{0.7} \approx 0.837$, nên $x_k$ là một dao động tắt dần.

::: algorithm alg:nest-heavy-ball (Phương pháp quả cầu nặng) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm xuất phát $x_0$, một bước $\alpha > 0$, một động lượng $\beta \in [0, 1)$ và một số bước $n$.
1. đặt $x = x_0$ và $x_{\text{prev}} = x_0$; ghi lại $f(x)$ và $\lVert \nabla f(x) \rVert$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $g = \nabla f(x)$
4. | đặt $x_{\text{new}} = x - \alpha g + \beta (x - x_{\text{prev}})$, rồi $x_{\text{prev}} = x$ và $x = x_{\text{new}}$
5. | ghi lại $f(x)$ và $\lVert \nabla f(x) \rVert$
6. trả về $x$ và bản ghi
:::

Mỗi bước tốn một gradient. Hàm `HeavyBall` trong `examples/C4/accel/` có thân vòng lặp

```go file=examples/C4/accel/accel.go region=heavy-ball
for i := range x {
    next := x[i] - alpha*g[i] + beta*(x[i]-prev[i]) // a gradient step plus the momentum β (x_k − x_{k−1})
    prev[i], x[i] = x[i], next
}
```

## Quả cầu nặng trên một hàm bậc hai

Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, trong đó $A$ đối xứng với các trị riêng nằm trong $[\mu, L]$, $0 < \mu \le L$. Khi đó $\nabla f(x) = A (x - x^*)$, và các sai số $e_k = x_k - x^*$ thỏa $e_{k+1} = \big( (1 + \beta) I - \alpha A \big) e_k - \beta e_{k-1}$. Theo các cặp $(e_k, e_{k-1})$ đây là một hệ thức truy hồi bậc nhất:
$$ \begin{pmatrix} e_{k+1} \\ e_k \end{pmatrix} = T \begin{pmatrix} e_k \\ e_{k-1} \end{pmatrix} , \qquad T = \begin{pmatrix} (1 + \beta) I - \alpha A & -\beta I \\ I & 0 \end{pmatrix} . $$ {#eq:nest-pair}
Vậy $(e_k, e_{k-1}) = T^k (e_0, e_0)$, và theo công thức Gelfand (@thm:man-gelfand) tốc độ là [[spectral-radius|bán kính phổ]] $\rho(T)$.

Cho $Q$ trực giao với $Q^{\mathsf T} A Q = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Liên hợp $T$ bởi $\operatorname{diag}(Q, Q)$ và đặt các tọa độ $i$ và $n + i$ cạnh nhau. Kết quả là một ma trận chéo khối, với các khối $2 \times 2$
$$ M(\lambda_i) = \begin{pmatrix} 1 + \beta - \alpha \lambda_i & -\beta \\ 1 & 0 \end{pmatrix} , \qquad i = 1, \dots, n . $$ {#eq:nest-block}
Vậy các trị riêng của $T$ là các nghiệm của các đa thức đặc trưng
$$ z^2 - (1 + \beta - \alpha \lambda) z + \beta , \qquad \lambda = \lambda_1, \dots, \lambda_n . $$ {#eq:nest-char}
Hai nghiệm có tích bằng $\beta$. Khi $(1 + \beta - \alpha \lambda)^2 \le 4\beta$ chúng là hai số phức liên hợp hoặc bằng nhau, và cả hai có môđun $\sqrt{\beta}$.

::: theorem thm:nest-heavy-ball-quadratic (Tốc độ của quả cầu nặng trên một hàm bậc hai) {lean="none: chứng minh cần phân tích phổ của ma trận lặp, mà Mathlib không có cho phương pháp này"}
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng và mọi trị riêng của nó nằm trong $[\mu, L]$, trong đó $0 < \mu \le L$, và cho $\kappa = L / \mu$. Chạy phương pháp quả cầu nặng với
$$ \alpha = \frac{4}{(\sqrt{L} + \sqrt{\mu})^2} , \qquad \beta = \Big( \frac{\sqrt{L} - \sqrt{\mu}}{\sqrt{L} + \sqrt{\mu}} \Big)^2 . $$ {#eq:nest-heavy-ball-parameters}
Khi đó mọi trị riêng của ma trận $T$ trong @eq:nest-pair có môđun $\sqrt{\beta}$, nên
$$ \rho(T) = \sqrt{\beta} = \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} . $$
Với mọi $\varepsilon > 0$ có một hằng số $C_\varepsilon$, phụ thuộc vào $A$ và $\varepsilon$ nhưng không phụ thuộc vào $x_0$, sao cho $\lVert x_k - x^* \rVert \le C_\varepsilon (\rho(T) + \varepsilon)^k \lVert x_0 - x^* \rVert$ với mọi $k$.
:::

::: proof
Viết $s = \sqrt{L} + \sqrt{\mu}$ và $d = \sqrt{L} - \sqrt{\mu}$, nên $\alpha = 4/s^2$ và $\beta = d^2/s^2$. Vì $s^2 + d^2 = 2(L + \mu)$, hệ số giữa của @eq:nest-char là
$$ c(\lambda) = 1 + \beta - \alpha \lambda = \frac{2(L + \mu) - 4\lambda}{s^2} . $$
Nó tuyến tính theo $\lambda$, với $c(\mu) = 2(L - \mu)/s^2 = 2d/s = 2\sqrt{\beta}$ và $c(L) = -2\sqrt{\beta}$. Vậy $c(\lambda)^2 \le 4\beta$ trên $[\mu, L]$. Nếu $c(\lambda)^2 = 4\beta$, nghiệm là nghiệm kép $\pm\sqrt{\beta}$. Nếu không, các nghiệm là $\frac12 \big( c(\lambda) \pm i \sqrt{4\beta - c(\lambda)^2} \big)$, với bình phương môđun $\frac14 \big( c(\lambda)^2 + 4\beta - c(\lambda)^2 \big) = \beta$. Vậy $\rho(T) = \sqrt{\beta} = d/s$, và chia $d$ và $s$ cho $\sqrt{\mu}$ ta được $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Cận với $C_\varepsilon$ suy ra từ công thức Gelfand; @exr:nest-heavy-ball-proof cho các chi tiết.
:::

Trong @fig:nest-spectral động lượng đưa các trị riêng ra khỏi trục thực, trong khi phương pháp hạ gradient với bước tốt nhất $2/(\mu + L)$ của nó giữ chúng trên trục đó (@prop:gdes-optimal-step).

::: figure fig:nest-spectral {fig=c4-nest-spectral width=0.7}
Các trị riêng của $T$ với $\mu = 1$ và $L = 100$, với $\alpha = \frac{4}{121}$ và $\beta = \frac{81}{121}$, cho $25$ giá trị của $\lambda$ trong $[1, 100]$ (chấm đặc). Chúng chạy theo các cặp liên hợp từ trị riêng kép $\frac{9}{11}$ tại $\lambda = 1$ tới $-\frac{9}{11}$ tại $\lambda = 100$. Các chấm rỗng là các trị riêng của phương pháp hạ gradient với bước $\frac{2}{101}$, nằm trong $[-\frac{99}{101}, \frac{99}{101}]$. Đường tròn liền có bán kính $\frac{9}{11}$, và đường tròn đơn vị là nét đứt.
:::

Một chữ số thập phân của sai số tốn $\log 10 / \log \frac{11}{9} \approx 11.5$ bước của quả cầu nặng, và $\log 10 / \log \frac{101}{99} \approx 115$ bước của phương pháp hạ gradient với bước tốt nhất của nó. Với $\kappa$ lớn các hệ số là khoảng $1 - 2/\sqrt{\kappa}$ và $1 - 2/\kappa$: động lượng thay $\kappa$ bằng $\sqrt{\kappa}$. Trên thung lũng với $\kappa = 100$ từ $(1, 1)$, quả cầu nặng đưa $f$ xuống dưới $10^{-6}$ trong $69$ bước, so với $653$ bước của phương pháp hạ gradient với bước $1/L$ (`TestCounts`). Khi số chiều tăng, không cặp $(\alpha, \beta)$ nào khác làm tốt hơn cho mọi hàm bậc hai với các hằng số $\mu$ và $L$, theo cận dưới @thm:nest-lower-strong của mục sau.

## Một hàm làm quả cầu nặng thất bại

Trên một hàm bậc hai ma trận $T$ như nhau ở mọi bước. Với các hàm khác nó thay đổi, và các trị riêng của từng ma trận không điều khiển được tích của chúng. Lessard, Recht và Packard đã tìm ra một ví dụ một biến [@lessard2016].

::: proposition prop:nest-heavy-ball-fails (Quả cầu nặng có thể đi theo chu trình) {lean="none: khẳng định cần một phân tích dài về các bước lặp trên một hàm bậc hai từng khúc"}
Cho $f : \mathbb{R} \to \mathbb{R}$ là
$$ f(x) = \begin{cases} \frac{25}{2} x^2 , & x < 1 , \\ \frac12 x^2 + 24 x - 12 , & 1 \le x < 2 , \\ \frac{25}{2} x^2 - 24 x + 36 , & x \ge 2 . \end{cases} $$ {#eq:nest-lrp}
Khi đó $f$ lồi mạnh với $\mu = 1$, L-trơn với $L = 25$, và $x^* = 0$. Các tham số @eq:nest-heavy-ball-parameters là $\alpha = \frac19$ và $\beta = \frac49$. Với chúng, phương pháp quả cầu nặng có chu trình chu kỳ $3$
$$ \frac{792}{1225} \;\to\; -\frac{2208}{1225} \;\to\; \frac{2592}{1225} \;\to\; \frac{792}{1225} \;\to\; \cdots $$
từ $x_{-1} = \frac{2592}{1225}$ và $x_0 = \frac{792}{1225}$, nên nó không hội tụ từ mọi điểm xuất phát. Phương pháp hạ gradient với bước $1/L$ hội tụ từ mọi điểm xuất phát.
:::

::: proof
Đạo hàm là $f'(x) = 25x$ với $x < 1$, $x + 24$ trên $[1, 2)$, và $25x - 24$ với $x \ge 2$. Các mảnh khớp nhau tại $1$ và tại $2$, nên $f'$ liên tục, với các độ dốc $25$, $1$ và $25$. Vậy $(f'(x) - f'(y))/(x - y) \in [1, 25]$ với $x \ne y$. Cận trên làm $f'$ Lipschitz với hằng số $25$. Cận dưới làm $f'(x) - x$ không giảm, nên $f(x) - \frac12 x^2$ lồi. Ngoài ra $f'(0) = 0$. Với $\sqrt{L} = 5$ và $\sqrt{\mu} = 1$ ta được $\alpha = \frac{4}{36} = \frac19$ và $\beta = (\frac46)^2 = \frac49$.

Viết $a = \frac{792}{1225}$, $b = -\frac{2208}{1225}$ và $c = \frac{2592}{1225} \approx 2.116$. Với $x_k < 1$ bước là $x_{k+1} = x_k - \frac{25}{9} x_k + \frac49 (x_k - x_{k-1}) = -\frac{12 x_k + 4 x_{k-1}}{9}$.

1. Từ $(x_{k-1}, x_k) = (c, a)$: $x_{k+1} = -\frac{12 \cdot 792 + 4 \cdot 2592}{9 \cdot 1225} = -\frac{19872}{9 \cdot 1225} = b$.
2. Từ $(a, b)$: $x_{k+1} = -\frac{12 \cdot (-2208) + 4 \cdot 792}{9 \cdot 1225} = \frac{23328}{9 \cdot 1225} = c$.
3. Từ $(b, c)$, với $c \ge 2$: $x_{k+1} = c - \frac{25c - 24}{9} + \frac49 (c - b) = \frac{-12c + 24 - 4b}{9} = \frac{-31104 + 29400 + 8832}{9 \cdot 1225} = \frac{7128}{9 \cdot 1225} = a$.

Vậy các điểm lặp lặp lại $a, b, c$ mãi mãi. Với phương pháp hạ gradient, @thm:gdes-strong-rate cho $f(x_k) - f^* \le (1 - \frac{1}{25})^k (f(x_0) - f^*)$.
:::

Từ $x_0 = x_{-1} = 3.3$ các điểm lặp tiến tới cùng chu trình đó, qua khoảng $0.6465$, $-1.8024$ và $2.1159$, trong khi phương pháp hạ gradient với bước $\frac{1}{25}$ hội tụ (`TestHeavyBallCycles`). Vậy tốc độ của quả cầu nặng là một sự kiện về các hàm bậc hai, không phải một bảo đảm cho lớp các hàm lồi mạnh L-trơn. Phương pháp Nesterov ở @sec:nest-method lấy gradient tại điểm mà động lượng đưa tới, và với thay đổi này sự tăng tốc đúng cho cả lớp.

::: check chk:nest-heavy-ball
Cho $f(x) = \frac12 \lambda x^2$ với $\lambda > 0$ trong một biến, và chạy quả cầu nặng với bước $\alpha$ và động lượng $\beta$. Viết ma trận lặp $2 \times 2$. Với $\lambda = 4$, $\alpha = \frac14$ và $\beta = \frac14$, tìm các trị riêng của nó và bán kính phổ. So sánh với phương pháp hạ gradient với bước $\frac14$.
:::
