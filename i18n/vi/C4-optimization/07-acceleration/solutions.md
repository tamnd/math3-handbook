---
title: "Lời giải"
source: content/C4-optimization/07-acceleration/solutions.md
source_hash: "74201c90"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nest-heavy-ball
Ở đây $f'(x) = \lambda x$, nên $x_{k+1} = (1 + \beta - \alpha \lambda) x_k - \beta x_{k-1}$, và cặp $(x_{k+1}, x_k)$ bằng $M (x_k, x_{k-1})$ với $M = \begin{pmatrix} 1 + \beta - \alpha \lambda & -\beta \\ 1 & 0 \end{pmatrix}$, chính là khối @eq:nest-block. Với $\lambda = 4$, $\alpha = \frac14$ và $\beta = \frac14$ ta được $M = \begin{pmatrix} \frac14 & -\frac14 \\ 1 & 0 \end{pmatrix}$, có đa thức đặc trưng $z^2 - \frac14 z + \frac14$. Biệt thức $\frac{1}{16} - 1$ của nó âm, nên các trị riêng là $\frac18 \pm \frac{\sqrt{15}}{8} i$. Môđun của chúng là $\sqrt{\frac{1}{64} + \frac{15}{64}} = \frac12 = \sqrt{\beta}$, nên $\rho(M) = \frac12$, và sai số giảm khoảng hệ số $\frac12$ sau mỗi bước. Phương pháp hạ gradient với cỡ bước $\frac14 = 1/\lambda$ có hệ số $1 - \alpha \lambda = 0$: nó đạt $x^* = 0$ sau một bước. Khi chỉ có một trị riêng, một cỡ bước chọn tốt là chính xác, và động lượng chỉ làm phương pháp chậm đi. Động lượng có lợi khi một cỡ bước phải phục vụ cả một khoảng $[\mu, L]$ các trị riêng, như trong @thm:nest-heavy-ball-quadratic.
:::

::: answer chk:nest-lower-bounds
Với $L = 4$ hệ số $\frac{L}{4}$ bằng $1$, nên $A_3 = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}$ và $b = e_1 = (1, 0, 0)$. Công thức cho $x^* = (\frac34, \frac12, \frac14)$, và thật vậy $A_3 x^* = (\frac32 - \frac12, -\frac34 + 1 - \frac14, -\frac12 + \frac12) = (1, 0, 0)$. Giá trị là $f_3^* = -\frac12 b^{\mathsf T} x^* = -\frac38$, và công thức $\frac{L}{8} (\frac{1}{n+1} - 1) = \frac12 (\frac14 - 1)$ cho cùng kết quả. Ngoài ra $\lVert x^* \rVert^2 = \frac{9 + 4 + 1}{16} = \frac78$, bằng $\frac{n(2n+1)}{6(n+1)} = \frac{21}{24}$ và không quá $\frac{n+1}{3} = \frac43$. Từ $x_0 = 0$ gradient đầu tiên là $\nabla f_3(0) = -b = -e_1$, nên $x_1$ nằm trong bao tuyến tính của $e_1$, và chỉ thành phần đầu tiên của nó có thể khác không (@prop:nest-krylov-zeros). Trên các vectơ này $f_3(t, 0, 0) = t^2 - t = f_1(t)$, có giá trị nhỏ nhất $f_1^* = -\frac14$, tại $t = \frac12$. Vậy mọi phương pháp bậc nhất có $f_3(x_1) - f_3^* \ge -\frac14 + \frac38 = \frac18$ sau một bước.
:::

::: answer chk:nest-method
Gradient là $(x, 4y)$. Từ $y_0 = x_0 = (1, 1)$, $x_1 = (1, 1) - \frac14 (1, 4) = (0.75, 0)$. Vì $m_0 = 0$, $y_1 = x_1$ và $x_2 = (0.5625, 0)$. Với $t_1 \approx 1.618$ và $t_2 \approx 2.194$ động lượng là $m_1 \approx 0.2818$, nên $y_2 \approx 0.5625 - 0.2818 \cdot 0.1875 \approx (0.5097, 0)$ và $x_3 = \frac34 y_2 \approx (0.3823, 0)$. Khi đó $f(x_3) \approx 0.0731$, thấp hơn nhiều so với cận $2 \cdot 4 \cdot 2/16 = 1$. Phương pháp hạ gradient cho $(0.75^3, 0) = (0.4219, 0)$ với $f \approx 0.0890$.
:::

::: answer chk:nest-strong
Với $\sqrt{\kappa} = 20$, $\beta = 19/21 \approx 0.905$ và hệ số là $1 - 1/20 = 0.95$. Cận đòi hỏi $k \ge \log(10^6)/(-\log 0.95) \approx 269.3$, nên cần $270$ bước; ước lượng thô hơn $\sqrt{\kappa} \log(10^6)$ cho $277$. Phương pháp hạ gradient với hệ số $1 - 1/400$ cần $\log(10^6)/(-\log(1 - 1/400)) \approx 5519.3$, nên cần $5520$ bước, nhiều hơn khoảng hai mươi lần.
:::

::: answer chk:nest-restart
Điều kiện là $K + 1 \ge \sqrt{800} \approx 28.3$, nên $K = 28$. Vì $2^{-19} > 10^{-6} \ge 2^{-20}$, mệnh đề cần $20$ chu kỳ, tức là $560$ bước. Bảo đảm này yếu hơn $84$ bước mà @alg:nest-agd-strong cần khi biết $\mu$, nhưng tốt hơn $653$ bước của phương pháp hạ gradient, và nó chỉ dùng $\mu$ để chọn $K$.
:::

::: answer chk:nest-link-cg
Ở đây $\kappa = 4$, $y(\lambda) = (5 - 2\lambda)/3$ và $\sigma = \frac53$, nên $T_2(\sigma) = 2 \cdot \frac{25}{9} - 1 = \frac{41}{9}$ và
$$ c_2(\lambda) = \frac{2(5 - 2\lambda)^2/9 - 1}{41/9} = \frac{41 - 40\lambda + 8\lambda^2}{41} . $$
Trên $[1, 4]$ nó nhận các giá trị $\frac{9}{41}$ tại $\lambda = 1$, $-\frac{9}{41}$ tại $\lambda = \frac52$ và $\frac{9}{41}$ tại $\lambda = 4$, nên môđun lớn nhất của nó là $\frac{9}{41} \approx 0.220$. Cận @eq:nest-chebyshev-bound cho $2 (\frac13)^2 = \frac29 \approx 0.222$. Hai bước gradient với cỡ bước $\frac25$ cho $(1 - \frac{2\lambda}{5})^2$, với giá trị lớn nhất $(\frac35)^2 = 0.36$ tại cả hai đầu mút. Để tìm các cỡ bước, viết $c_2(\lambda) = (1 - h_0 \lambda)(1 - h_1 \lambda)$. Khi đó $h_0 + h_1 = \frac{40}{41}$ và $h_0 h_1 = \frac{8}{41}$, nên $h_{0,1} = (20 \pm 6\sqrt2)/41 \approx 0.695$ và $0.281$. Đây là nghịch đảo của các nghiệm $\lambda = (5 \pm 3/\sqrt2)/2$ của $c_2$. Cỡ bước $0.695$ lớn hơn $2/L = 0.5$. Riêng nó nhân thành phần ứng với $\lambda = 4$ với $\lvert 1 - 4 \cdot 0.695 \rvert \approx 1.78$, và cỡ bước kia bù lại điều đó.
:::

## Bài tập

::: solution exr:nest-t-values
Từ $t_{k+1} = (1 + \sqrt{1 + 4t_k^2})/2$:
$$ t_1 = 1.6180 , \quad t_2 = 2.1935 , \quad t_3 = 2.7498 , \quad t_4 = 3.2949 , \quad t_5 = 3.8326 . $$
Giá trị $t_1 = (1 + \sqrt5)/2$ là tỉ số vàng. Các động lượng $(t_k - 1)/t_{k+1}$ với $k = 0, \dots, 4$ là $0$, $0.2818$, $0.4340$, $0.5311$ và $0.5988$, so với $k/(k + 3) = 0$, $0.25$, $0.4$, $0.5$ và $0.5714$. Các giá trị $(k + 2)/2$ với $k = 1, \dots, 5$ là $1.5$, $2$, $2.5$, $3$ và $3.5$, thấp hơn các $t_k$ một chút, và hiệu số tăng chậm. Vì động lượng tại $k = 0$ bằng $0$, ta có $y_1 = x_1$. Vậy $x_1$ và $x_2$ là các bước của phương pháp hạ gradient với cỡ bước $1/L$ từ $x_0$ và $x_1$. Từ $x_3$ trở đi, động lượng có tác dụng.
:::

::: solution exr:nest-t-lower
Với $t \ge 0$ ta có $\sqrt{1 + 4t^2} \ge \sqrt{4t^2} = 2t$, nên $t_{k+1} \ge (1 + 2t_k)/2 = t_k + \frac12$. Vì $t_0 = 1 = (0 + 2)/2$, quy nạp cho $t_k \ge 1 + k/2 = (k + 2)/2$. Theo @thm:nest-convex-rate chỉ cần $2/(k + 1)^2 \le 10^{-6}$, tức là $(k + 1)^2 \ge 2 \cdot 10^6$, hay $k + 1 \ge 1414.2$. Vậy $k = 1414$ bước là đủ. Cận $L \lVert x_0 - x^* \rVert^2/(2k)$ của phương pháp hạ gradient cần $1/(2k) \le 10^{-6}$, tức là $k \ge 500000$ bước, nhiều hơn khoảng $350$ lần.
:::

::: solution exr:nest-heavy-ball-step
Ở đây $\nabla f(x) = 2x$, nên phương pháp quả cầu nặng là $x_{k+1} = x_k - \frac12 x_k + \frac12 (x_k - x_{k-1}) = x_k - \frac12 x_{k-1}$. Từ $x_0 = x_{-1} = 1$ nó cho
$$ x_1 = 0.5 , \quad x_2 = 0 , \quad x_3 = -0.25 , \quad x_4 = -0.25 , \quad x_5 = -0.125 . $$
Phương pháp hạ gradient với cỡ bước $\frac14$ là $x_{k+1} = \frac12 x_k$, với $x_1 = 0.5$, $x_2 = 0.25$, $x_3 = 0.125$. Với $\lambda = 2$ đa thức @eq:nest-char là $z^2 - (1 + \frac12 - \frac12) z + \frac12 = z^2 - z + \frac12$, có các nghiệm $(1 \pm i)/2$ với môđun $1/\sqrt2 \approx 0.707$. Phương pháp hạ gradient có hệ số $0.5$, nên động lượng gây hại: sai số của phương pháp quả cầu nặng vượt quá $0$ và giảm chậm hơn. Trong một biến $\mu = L = 2$ và $\kappa = 1$. Khi đó @eq:nest-heavy-ball-parameters cho $\beta = 0$ và $\alpha = \frac12$, và một bước của phương pháp hạ gradient với cỡ bước $\frac12$ đạt $x^* = 0$. Động lượng chỉ có lợi khi $\kappa$ lớn.
:::

::: solution exr:nest-heavy-ball-roots
Phương pháp quả cầu nặng là $x_{k+1} = c x_k - \beta x_{k-1}$ với $c = 1 + \beta - \alpha\lambda$, và đa thức đặc trưng của nó là $p(z) = z^2 - cz + \beta$. Từ $x_0 = x_{-1}$ nghiệm là $x_k = A z_1^k + B z_2^k$ (hoặc $(A + Bk) z_1^k$ khi có nghiệm kép), và $A = 0$ hoặc $B = 0$ sẽ buộc một nghiệm bằng $1$, tức là $\alpha\lambda = 0$. Vậy $x_k \to 0$ với mọi $x_0$ khi và chỉ khi cả hai nghiệm có môđun nhỏ hơn $1$.

Nếu các nghiệm là phức, tích $\beta$ của chúng bằng $\lvert z \rvert^2$, nên $\lvert z \rvert = \sqrt\beta < 1$. Nếu chúng là thực, cả hai nằm trong $(-1, 1)$ khi và chỉ khi $p(1) > 0$, $p(-1) > 0$ và đỉnh $c/2$ nằm trong $(-1, 1)$. Ở đây $p(1) = \alpha\lambda$ và $p(-1) = 2(1 + \beta) - \alpha\lambda$. Nếu cả hai dương thì $\lvert c \rvert < 1 + \beta < 2$, nên điều kiện về đỉnh thỏa mãn. Nếu $\alpha\lambda \le 0$ thì $p(1) \le 0$ và có một nghiệm thực ít nhất bằng $1$. Nếu $\alpha\lambda \ge 2(1 + \beta)$ thì có một nghiệm thực không quá $-1$. Điều này chứng minh điều kiện $0 < \alpha\lambda < 2(1 + \beta)$.

Các nghiệm là phức khi $c^2 < 4\beta$, tức là $\lvert 1 + \beta - \alpha\lambda \rvert < 2\sqrt\beta$, hay
$$ (1 - \sqrt\beta)^2 < \alpha\lambda < (1 + \sqrt\beta)^2 . $$
Khi đó cả hai có môđun $\sqrt\beta$. Tại hai đầu mút nghiệm là kép, $\pm\sqrt\beta$, cũng có môđun $\sqrt\beta$. Trong mặt phẳng $(\alpha\lambda, \beta)$ miền này nằm giữa hai parabol $\alpha\lambda = (1 \mp \sqrt\beta)^2$, chúng gặp nhau tại $(1, 0)$, bên trong tam giác hội tụ $0 < \alpha\lambda < 2(1 + \beta)$, $0 \le \beta < 1$.
:::

::: solution exr:nest-heavy-ball-optimal
Nghiệm kép $\sqrt\beta$ tại $\lambda = \mu$ có nghĩa là $p(z) = (z - \sqrt\beta)^2$, tức là $1 + \beta - \alpha\mu = 2\sqrt\beta$, hay $\alpha\mu = (1 - \sqrt\beta)^2$. Nghiệm kép $-\sqrt\beta$ tại $\lambda = L$ cho $1 + \beta - \alpha L = -2\sqrt\beta$, hay $\alpha L = (1 + \sqrt\beta)^2$. Chia hai đẳng thức: $\kappa = \bigl( (1 + \sqrt\beta)/(1 - \sqrt\beta) \bigr)^2$, nên $\sqrt\beta = (\sqrt\kappa - 1)/(\sqrt\kappa + 1) = (\sqrt L - \sqrt\mu)/(\sqrt L + \sqrt\mu)$. Khi đó $1 + \sqrt\beta = 2\sqrt L/(\sqrt L + \sqrt\mu)$, và $\alpha = (1 + \sqrt\beta)^2/L = 4/(\sqrt L + \sqrt\mu)^2$. Đây chính là @eq:nest-heavy-ball-parameters.

Các trọng số của @eq:nest-chebyshev-step thỏa $\omega_{k+1} = g(\omega_k)$ với $g(\omega) = 1/(1 - \omega/(4\sigma^2))$. Các điểm bất động là nghiệm của $\omega^2 - 4\sigma^2 \omega + 4\sigma^2 = 0$, nên $\omega = 2\sigma(\sigma \mp \sqrt{\sigma^2 - 1})$. Ánh xạ $g$ tăng, $\omega_2 = g(2) < 2$, và dãy giảm về điểm bất động nhỏ hơn
$$ \omega_\infty = \frac{2\sigma}{\sigma + \sqrt{\sigma^2 - 1}} = \frac{2(\kappa + 1)}{\kappa - 1} \cdot \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} = \frac{2(\kappa + 1)}{(\sqrt\kappa + 1)^2} , $$
với $\sigma + \sqrt{\sigma^2 - 1} = (\sqrt\kappa + 1)/(\sqrt\kappa - 1)$ lấy từ chứng minh của @thm:itm-cg-chebyshev. Vậy $\beta_\infty = \omega_\infty - 1 = (\kappa - 2\sqrt\kappa + 1)/(\sqrt\kappa + 1)^2 = \bigl( (\sqrt\kappa - 1)/(\sqrt\kappa + 1) \bigr)^2$. Với $\gamma = 2/(\mu + L) = 2/(\mu(\kappa + 1))$, $\alpha_\infty = \omega_\infty \gamma = 4/(\mu(\sqrt\kappa + 1)^2) = 4/(\sqrt L + \sqrt\mu)^2$.
:::

::: solution exr:nest-one-variable
1. Ở đây $\nabla f(y) = y$, nên $x_{k+1} = y_k - y_k/L = \theta y_k$ với $\theta = 1 - 1/\kappa$, và $y_k = (1 + \beta) x_k - \beta x_{k-1}$. Do đó $x_{k+1} = \theta(1 + \beta) x_k - \theta\beta x_{k-1}$.
2. Đặt $r = 1 - 1/s$. Khi đó $\theta = (1 - 1/s)(1 + 1/s)$ và $\beta = (1 - 1/s)/(1 + 1/s)$, nên $\theta\beta = r^2$ và $\theta(1 + \beta) = (1 - 1/s)(1 + 1/s) \cdot 2/(1 + 1/s) = 2r$. Đa thức đặc trưng là $z^2 - 2rz + r^2 = (z - r)^2$, có nghiệm kép $r$. Vậy $x_k = (A + Bk) r^k$. Từ $x_0 = 1$ ta được $A = 1$, và từ $x_1 = \theta x_0 = (1 - 1/s)(1 + 1/s)$ ta được $(1 + B) r = r(1 + 1/s)$, nên $B = 1/s$ và $x_k = (1 + k/s)(1 - 1/s)^k$.
3. Với $\kappa = 100$, $f(x_k) = \frac12 \bigl( (1 + k/10) \, 0.9^k \bigr)^2$. Giá trị này là $1.10 \cdot 10^{-6}$ tại $k = 83$ và $9.08 \cdot 10^{-7}$ tại $k = 84$, nên $k$ nhỏ nhất là $84$. Trên @eq:gdes-valley tọa độ $x$ có $\mu = 1$ và tọa độ $y$ có $L = \kappa$. Phương pháp tác động lên từng tọa độ riêng rẽ. Cỡ bước $1/L$ nhân tọa độ $y$ của $y_k$ với $1 - L/L = 0$, nên tọa độ $y$ của mọi $x_k$ với $k \ge 1$ bằng $0$. Do đó $f(x_k)$ trên thung lũng bằng giá trị của bài tập này với $k \ge 1$.
:::

::: solution exr:nest-t-identity
Từ định nghĩa, $2t_{k+1} - 1 = \sqrt{1 + 4t_k^2}$. Bình phương: $4t_{k+1}^2 - 4t_{k+1} + 1 = 1 + 4t_k^2$, rồi chia cho $4$. Tiếp theo,
$$ t_{k+1} - t_k = \frac12 + \frac{\sqrt{1 + 4t_k^2} - 2t_k}{2} = \frac12 + \frac{1}{2 \bigl( \sqrt{1 + 4t_k^2} + 2t_k \bigr)} . $$
Vì $t_k \ge (k + 2)/2 \to \infty$, số hạng cuối dần về $0$, nên $t_{k+1} - t_k \to \frac12$. Trung bình của $k$ hiệu số đầu tiên dần về cùng giới hạn, nên $(t_k - t_0)/k \to \frac12$ và $t_k/k \to \frac12$. Cuối cùng
$$ k(1 - m_k) = \frac{k}{t_{k+1}} \bigl( t_{k+1} - t_k + 1 \bigr) \to 2 \cdot \frac32 = 3 . $$
Về mặt số, $k(1 - m_k)$ bằng $2.18$ tại $k = 10$, $2.86$ tại $k = 100$ và $2.98$ tại $k = 1000$. Động lượng $k/(k + 3)$ có $k(1 - m_k) = 3k/(k + 3)$, cũng dần về $3$. Vậy hai động lượng khớp nhau đến bậc nhất theo $1/k$, và cả hai đều dần về $1$.
:::

::: solution exr:nest-worst-smooth
Theo phần 1 của @prop:nest-worst-function, $f_n(x) = \frac12 x^{\mathsf T} A_n x - b^{\mathsf T} x$ với $A_n = \frac{L}{4} T_n$, nên ma trận Hesse của nó là ma trận hằng $A_n$ và $\nabla f_n(x) = A_n x - b$. Dạng $x^{\mathsf T} T_n x = x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2$ là một tổng các bình phương, nên nó ít nhất bằng $0$. Theo $(s - t)^2 \le 2s^2 + 2t^2$ mỗi bình phương $(x_i - x_{i+1})^2$ không quá $2x_i^2 + 2x_{i+1}^2$. Khi đó mỗi $x_i^2$ có tổng hệ số không quá $4$: hai từ mỗi bình phương trong hai bình phương chứa nó, hoặc $2 + 1$ ở hai đầu. Vậy $0 \le x^{\mathsf T} T_n x \le 4 \lVert x \rVert^2$ và $0 \le x^{\mathsf T} A_n x \le L \lVert x \rVert^2$, và các trị riêng của ma trận đối xứng $A_n$ nằm trong $[0, L]$. Ma trận Hesse nửa xác định dương, nên $f_n$ lồi. Với gradient, $\lVert \nabla f_n(x) - \nabla f_n(y) \rVert = \lVert A_n (x - y) \rVert \le L \lVert x - y \rVert$, vì chuẩn của một ma trận đối xứng là môđun lớn nhất của các trị riêng của nó. Vậy $f_n$ là L-trơn (@def:cvxf-l-smooth).
:::

::: solution exr:nest-chebyshev-steps
Đa thức $q(\lambda) = \prod_{j=1}^k (1 - \lambda/\lambda_j)$ có bậc $k$, các nghiệm $\lambda_1, \dots, \lambda_k$ và giá trị $1$ tại $0$. Đa thức $c_k$ có cùng các nghiệm và cùng giá trị tại $0$, nên $c_k / q$ là một hằng số, bằng $1$. Theo @eq:nest-poly một bước gradient với cỡ bước $t$ nhân sai số với $I - tA$, và các ma trận này giao hoán, nên thứ tự không quan trọng trong số học chính xác.

Với $\mu = 1$, $L = 100$ và $k = 8$ các nghiệm là $\lambda_j = 50.5 - 49.5\cos\bigl( (2j - 1)\pi/16 \bigr)$:
$$ 1.951 , \quad 9.342 , \quad 23.00 , \quad 40.84 , \quad 60.16 , \quad 78.00 , \quad 91.66 , \quad 99.05 . $$
Cỡ bước lớn nhất là $1/1.951 \approx 0.513$, khoảng $51$ lần $1/L$ và $26$ lần cận $2/L$ của phương pháp hạ gradient. Nó nhân thành phần ứng với $\lambda = 100$ với $\lvert 1 - 100/1.951 \rvert \approx 50.3$. Các cỡ bước khác đưa tích trở lại $1/T_8(\sigma) = 0.386$.

Trong số học dấu phẩy động mỗi bước thêm một sai số làm tròn, và các bước sau nhân nó với hệ số của chúng. Nếu các cỡ bước lớn đi trước, các sai số trung gian tăng lên. Theo thứ tự $\lambda_j$ tăng dần, giá trị lớn nhất của các tích riêng phần trên $[1, 100]$ là $50.3$, $488$, $1630$ và $2360$ sau một đến bốn bước. Với $k$ lớn các số này tăng nhanh, và các sai số làm tròn mà chúng nhân lên có thể vượt quá sai số cuối cùng. Các thứ tự xen kẽ cỡ bước lớn và nhỏ giữ các tích riêng phần nhỏ. Hệ thức truy hồi ba số hạng của phép lặp Chebyshev tránh được vấn đề này, vì nó không bao giờ lập các thừa số.
:::

::: solution exr:nest-heavy-ball-proof
Cho $Q$ trực giao với $Q^{\mathsf T} A Q = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Phép liên hợp bởi $\operatorname{diag}(Q, Q)$ và một phép hoán vị đặt các tọa độ $i$ và $n + i$ cạnh nhau làm cho $T$ chéo khối, với các khối $M(\lambda_i)$ của @eq:nest-block. Vậy các trị riêng của $T$ là các nghiệm của @eq:nest-char với $\lambda = \lambda_1, \dots, \lambda_n$.

Đặt $s = \sqrt{L} + \sqrt{\mu}$ và $d = \sqrt{L} - \sqrt{\mu}$, nên $\alpha = 4/s^2$ và $\beta = d^2/s^2$. Vì $s^2 + d^2 = 2(L + \mu)$, hệ số giữa là $c(\lambda) = 1 + \beta - \alpha \lambda = (2(L + \mu) - 4\lambda)/s^2$. Tại $\lambda = \mu$ nó bằng $2(L - \mu)/s^2 = 2d/s = 2\sqrt{\beta}$, và tại $\lambda = L$ nó bằng $-2\sqrt{\beta}$. Hàm $c$ tuyến tính, nên $\lvert c(\lambda) \rvert \le 2\sqrt{\beta}$ trên $[\mu, L]$, và biệt thức $c(\lambda)^2 - 4\beta$ không dương. Nếu nó bằng không, đa thức có nghiệm kép $c(\lambda)/2 = \pm\sqrt{\beta}$. Nếu nó âm, các nghiệm là $\frac12 \big( c(\lambda) \pm i \sqrt{4\beta - c(\lambda)^2} \big)$, với bình phương môđun $\frac14 \big( c(\lambda)^2 + 4\beta - c(\lambda)^2 \big) = \beta$. Vậy mọi trị riêng của $T$ có môđun $\sqrt{\beta}$, và $\rho(T) = d/s = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ sau khi chia $d$ và $s$ cho $\sqrt{\mu}$.

Với cận, cho $\varepsilon > 0$. Theo công thức Gelfand (@thm:man-gelfand), $\lVert T^k \rVert^{1/k} \to \rho(T)$, nên có $K$ với $\lVert T^k \rVert \le (\rho(T) + \varepsilon)^k$ khi $k \ge K$. Gọi $C$ là số lớn nhất trong $1$ và các số $\lVert T^k \rVert / (\rho(T) + \varepsilon)^k$ với $k < K$. Khi đó $\lVert T^k \rVert \le C (\rho(T) + \varepsilon)^k$ với mọi $k$. Vì $(e_k, e_{k-1}) = T^k (e_0, e_0)$ và $\lVert (e_0, e_0) \rVert = \sqrt{2} \lVert e_0 \rVert$, ta được $\lVert e_k \rVert \le \sqrt{2} \, C (\rho(T) + \varepsilon)^k \lVert e_0 \rVert$. Đặt $C_\varepsilon = \sqrt{2} \, C$. Hằng số này chỉ phụ thuộc vào $T$, tức là vào $A$, $\alpha$ và $\beta$, chứ không phụ thuộc vào $x_0$.

Để thấy $\varepsilon$ là cần thiết, cho $A v = L v$ với $\lVert v \rVert = 1$ và $e_0 = v$. Khi đó $e_k = a_k v$ với $a_{k+1} = c(L) a_k - \beta a_{k-1}$, trong đó $c(L) = -2r$, $\beta = r^2$ và $r = \sqrt\beta$. Đa thức đặc trưng $(z + r)^2$ có nghiệm kép $-r$, nên $a_k = (A' + B'k)(-r)^k$. Từ $a_0 = 1$ ta được $A' = 1$, và từ $a_{-1} = 1$ ta được $(1 - B')/(-r) = 1$, nên $B' = 1 + r$. Do đó
$$ a_k = \bigl( 1 + (1 + r) k \bigr) (-r)^k . $$
Với $\kappa = 100$ đây là $(1 + 20k/11)(-9/11)^k$, đa thức của @sec:nest-link-c1. Tỉ số $\lVert e_k \rVert / (r^k \lVert e_0 \rVert) = 1 + (1 + r)k$ không bị chặn, nên không có cận $C \rho(T)^k$ nào đúng.
:::

::: solution exr:nest-lower-convex-proof
Cho $m = 2k + 1$, cho $P : \mathbb{R}^n \to \mathbb{R}^m$ giữ lại $m$ tọa độ đầu tiên, và đặt $f(x) = f_m(P(x - x_0))$. Ma trận Hesse của nó là $A_m$ ở góc trên bên trái và bằng không ở chỗ khác, nên $f$ lồi và L-trơn theo phần 2 của @prop:nest-worst-function. Giá trị nhỏ nhất của nó là $f^* = f_m^*$, đạt tại $x^* = x_0 + (x^*_1, \dots, x^*_m, 0, \dots, 0)$, trong đó $x^*_i = 1 - i/(m+1)$ là điểm cực tiểu của $f_m$ từ phần 3.

1. Các số không. Gradient của $f$ tại $x_0 + z$ là $\nabla f_m(Pz)$ theo sau bởi $n - m$ số không. Các điểm dịch chuyển $y_j - x_0$ và $x_k - x_0$ nằm trong bao tuyến tính của các gradient này, nên chứng minh của @prop:nest-krylov-zeros áp dụng nguyên văn cho chúng. Do đó $x_k - x_0$ bằng không ở các tọa độ $k + 1, \dots, n$.
2. Giá trị tại $x_k$. Đặt $u = P(x_k - x_0)$. Theo bước 1 và $k < m$, các thành phần của $u$ sau tọa độ $k$ bằng không. Phần 5 của @prop:nest-worst-function cho $f(x_k) = f_m(u) \ge f_k^* = \frac{L}{8} \big( \frac{1}{k+1} - 1 \big)$.
3. Phép so sánh. Theo phần 3, $f^* = f_m^* = \frac{L}{8} \big( \frac{1}{2k+2} - 1 \big)$, nên $f(x_k) - f^* \ge \frac{L}{8} \big( \frac{1}{k+1} - \frac{1}{2(k+1)} \big) = \frac{L}{16 (k+1)}$. Theo phần 4, $\lVert x_0 - x^* \rVert^2 = \sum_{i=1}^m (x^*_i)^2 \le \frac{m+1}{3} = \frac{2(k+1)}{3}$. Vậy $\frac{3L \lVert x_0 - x^* \rVert^2}{32 (k+1)^2} \le \frac{3L}{32 (k+1)^2} \cdot \frac{2(k+1)}{3} = \frac{L}{16 (k+1)} \le f(x_k) - f^*$, chính là @eq:nest-lower-convex.
:::

::: solution exr:nest-convex-rate-proof
Trước hết, ta viết đầy đủ các bước của chứng minh @prop:nest-lyapunov.

Bước 1. Đặt $g = \nabla f(y)$ và $y^+ = y - g/L$. Mức giảm đủ @eq:cvxf-sufficient-decrease cho $f(y^+) \le f(y) - \frac{1}{2L} \lVert g \rVert^2$, và @eq:cvxf-first-order cho $f(x) \ge f(y) + \langle g, x - y \rangle$. Trừ hai bất đẳng thức: $f(x) - f(y^+) \ge \langle g, x - y \rangle + \frac{1}{2L} \lVert g \rVert^2$. Vì $g = -L(y^+ - y)$, $\langle g, x - y \rangle = L \langle y^+ - y, y - x \rangle$ và $\frac{1}{2L} \lVert g \rVert^2 = \frac L2 \lVert y^+ - y \rVert^2$. Đây là @eq:nest-basic.

Bước 2. Với $y = y_k$ và $y^+ = x_{k+1}$, @eq:nest-basic đối với $x_k$ và đối với $x^*$ trở thành
$$ v_k - v_{k+1} \ge \frac L2 \lVert d \rVert^2 + L \langle d, y_k - x_k \rangle , \qquad -v_{k+1} \ge \frac L2 \lVert d \rVert^2 + L \langle d, y_k - x^* \rangle . $$
Bất đẳng thức thứ nhất nhân với $s - 1 \ge 0$ cộng với bất đẳng thức thứ hai là bất đẳng thức của bước 2.

Bước 3. Sau khi nhân với $s$ vế phải là $\frac L2 (s^2 \lVert d \rVert^2 + 2s \langle d, b \rangle) = \frac L2 (\lVert a \rVert^2 + 2 \langle a, b \rangle) = \frac L2 (\lVert a + b \rVert^2 - \lVert b \rVert^2)$. Công thức cập nhật $y$ trong @eq:nest-agd với $k - 1$ thay cho $k$ cho $t_k y_k = t_k x_k + (t_{k-1} - 1)(x_k - x_{k-1})$. Vậy
$$ b = t_k x_k + (t_{k-1} - 1)(x_k - x_{k-1}) - (t_k - 1) x_k - x^* = t_{k-1} x_k - (t_{k-1} - 1) x_{k-1} - x^* = u_k , $$
và $a + b = s x_{k+1} - s y_k + s y_k - (s - 1) x_k - x^* = u_{k+1}$.

Cận cho $E_1$. Vì $t_0 = 1$, $u_1 = x_1 - x^*$ và $E_1 = \frac2L v_1 + \lVert x_1 - x^* \rVert^2$. @eq:nest-basic với $y = y_0 = x_0$ và $x = x^*$ cho
$$ -v_1 \ge \frac L2 \lVert x_1 - x_0 \rVert^2 + L \langle x_1 - x_0, x_0 - x^* \rangle = \frac L2 \bigl( \lVert x_1 - x^* \rVert^2 - \lVert x_0 - x^* \rVert^2 \bigr) . $$
Nhân với $2/L$ và sắp xếp lại: $E_1 \le \lVert x_0 - x^* \rVert^2$.

Bây giờ xét dãy tổng quát. Lặp lại chứng minh với dãy mới. Bước 1 không dùng dãy. Bước 2 chỉ dùng $s = t_k \ge 1$, để trọng số $s - 1$ không âm. Trong bước 3 vế trái sau khi nhân với $s$ là $s(s - 1) v_k - s^2 v_{k+1}$. Lúc này $s(s - 1) = t_k^2 - t_k \le t_{k-1}^2$ và $v_k \ge 0$, nên
$$ t_{k-1}^2 v_k - t_k^2 v_{k+1} \ge s(s - 1) v_k - s^2 v_{k+1} \ge \frac L2 \bigl( \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 \bigr) . $$
Các tên gọi $a + b$ và $b$ chỉ dùng công thức cập nhật $y_k$ trong @eq:nest-agd, công thức này có cùng dạng. Vậy $E_{k+1} \le E_k$, và vì $t_0 = 1$ nên cũng có $E_1 \le \lVert x_0 - x^* \rVert^2$. Khi đó $\frac2L t_{k-1}^2 v_k \le E_k \le \lVert x_0 - x^* \rVert^2$ cho $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2/(2 t_{k-1}^2)$.

Với $t_k = (k + 2)/2$: $t_0 = 1$, $t_k \ge 1$, và
$$ t_{k+1}^2 - t_{k+1} = \frac{(k + 3)^2}{4} - \frac{k + 3}{2} = \frac{(k + 3)(k + 1)}{4} = \frac{(k + 2)^2 - 1}{4} \le t_k^2 . $$
Động lượng là $(t_k - 1)/t_{k+1} = (k/2)/((k + 3)/2) = k/(k + 3)$. Với $t_{k-1} = (k + 1)/2$ cận là $L \lVert x_0 - x^* \rVert^2 \cdot 4/(2(k + 1)^2) = 2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, chính là cận của @thm:nest-convex-rate.
:::

::: solution exr:nest-strong-rate-proof
1. Đặt $s = \sqrt\kappa = 1/q$, nên $\beta = (1 - q)/(1 + q)$ và $z_k = x_k + (s - 1)(x_k - x_{k-1})$. Khi đó $(1 + q) y_k = (1 + q) x_k + (1 - q)(x_k - x_{k-1})$, và $x_k + q z_k = (1 + q) x_k + q(s - 1)(x_k - x_{k-1})$. Vì $q(s - 1) = 1 - q$, hai biểu thức bằng nhau. Đây là đẳng thức thứ nhất, và nó cho $z_k = (s + 1) y_k - s x_k$. Với đẳng thức thứ hai, $z_{k+1} = s x_{k+1} - (s - 1) x_k$ và $x_{k+1} = y_k - \nabla f(y_k)/L$, nên $z_{k+1} = s y_k - (s/L) \nabla f(y_k) - (s - 1) x_k$. Mặt khác, $(1 - q) z_k + q y_k = (1 - q)(s + 1) y_k - (1 - q) s x_k + q y_k = s y_k - (s - 1) x_k$, vì $(1 - q)(s + 1) = s - q$ và $(1 - q)s = s - 1$. Cuối cùng $q/\mu = 1/(\sqrt\kappa \, \mu) = \sqrt\kappa/L = s/L$.
2. Khai triển: $\lVert (1 - q) a + q b \rVert^2 = (1 - q)^2 \lVert a \rVert^2 + 2q(1 - q) \langle a, b \rangle + q^2 \lVert b \rVert^2$. Thay $2\langle a, b \rangle = \lVert a \rVert^2 + \lVert b \rVert^2 - \lVert a - b \rVert^2$. Hệ số của $\lVert a \rVert^2$ trở thành $(1 - q)^2 + q(1 - q) = 1 - q$, hệ số của $\lVert b \rVert^2$ trở thành $q(1 - q) + q^2 = q$, và còn lại $-q(1 - q) \lVert a - b \rVert^2$.
3. Đặt $y = y_k$, $z = z_k$ và $g = \nabla f(y)$. Theo đẳng thức thứ hai, $z_{k+1} - x^* = w - \frac{q}{\mu} g$ với $w = (1 - q)(z - x^*) + q (y - x^*) = (y - x^*) + (1 - q)(z - y)$. Vì $\frac{q^2}{2\mu} = \frac{1}{2L}$ và theo mục 2,
$$ \frac{\mu}{2} \lVert z_{k+1} - x^* \rVert^2 = \frac{\mu}{2} \Bigl( (1 - q) \lVert z - x^* \rVert^2 + q \lVert y - x^* \rVert^2 - q (1 - q) \lVert z - y \rVert^2 \Bigr) - q \langle g, w \rangle + \frac{1}{2L} \lVert g \rVert^2 . $$
Tính lồi mạnh @eq:cvxf-strong-lower tại $y$ hướng về $x^*$ cho $-q \langle g, y - x^* \rangle \le q (f^* - f(y)) - \frac{q\mu}{2} \lVert y - x^* \rVert^2$. Đẳng thức thứ nhất cho $z - y = (y - x_k)/q$, nên tính lồi tại $y$ hướng về $x_k$ cho $-q (1 - q) \langle g, z - y \rangle = (1 - q) \langle g, x_k - y \rangle \le (1 - q)(f(x_k) - f(y))$. Cộng các cận này vào $f(x_{k+1}) - f^* \le f(y) - f^* - \frac{1}{2L} \lVert g \rVert^2$:
$$ \Phi_{k+1} \le \bigl( 1 - q - (1 - q) \bigr) f(y) - (1 - q) f^* + (1 - q) f(x_k) + (1 - q) \frac{\mu}{2} \lVert z - x^* \rVert^2 - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 . $$
Các số hạng chứa $\lVert g \rVert^2$ và chứa $\lVert y - x^* \rVert^2$ triệt tiêu, và hệ số của $f(y)$ bằng $0$. Phần còn lại là $(1 - q) \Phi_k - \frac{\mu}{2} q (1 - q) \lVert z - y \rVert^2 \le (1 - q) \Phi_k$.
4. Tính lồi mạnh tại $x^*$, nơi $\nabla f(x^*) = 0$, cho $f(x_0) \ge f^* + \frac{\mu}{2} \lVert x_0 - x^* \rVert^2$. Vậy $\Phi_0 \le 2(f(x_0) - f^*)$, và với $1 - q \le e^{-q}$ cận nhỏ hơn $\varepsilon$ khi $k \ge \sqrt\kappa \log(2(f(x_0) - f^*)/\varepsilon)$. Trên thung lũng với $\kappa = 100$ từ $(1, 1)$, $f(x_0) - f^* = 50.5$, nên $10 \log(1.01 \cdot 10^8) \approx 184.3$, và $185$ bước là đủ. Giá trị chính xác $\Phi_0 = 51.5$ cho $178$. Phương pháp cần $84$. Trên hàm bậc hai này sai số của tọa độ chậm là $(1 + k/10) \, 0.9^k$ theo @exr:nest-one-variable, nên $f$ giảm với hệ số $0.81 = (1 - q)^2$ mỗi bước, sai khác một thừa số đa thức. Cận có hệ số $1 - q$, đúng với mọi hàm của lớp.
:::

::: solution exr:nest-nesterov-1983
1. Phép tìm kiếm bắt đầu tại $h_{k-1}$ và chỉ chia đôi, nên $h_k \le h_{k-1}$. Theo bổ đề giảm, $f(y - hg) \le f(y) - h \lVert g \rVert^2 + \frac{L h^2}{2} \lVert g \rVert^2 \le f(y) - \frac h2 \lVert g \rVert^2$ khi $h \le 1/L$. Vậy mọi $h \le 1/L$ đều được chấp nhận. Nếu $h_{k-1} \le 1/L$ thì $h_k = h_{k-1}$. Nếu không, phép chia đôi đạt tới một $h \le 1/L$ đầu tiên, lớn hơn $1/(2L)$, và nó dừng tại đó hoặc trước đó. Vậy $h_k \ge \min(h_{k-1}, 1/(2L))$, và theo quy nạp $h_k \ge \min(h_{-1}, 1/(2L))$.
2. Với $y^+ = y - hg$ phép kiểm tra cho $f(y^+) \le f(y) - \frac{1}{2h} \lVert y^+ - y \rVert^2$, và tính lồi cho $f(x) \ge f(y) + \langle g, x - y \rangle$ với $g = -(y^+ - y)/h$. Vậy @eq:nest-basic đúng khi thay $L$ bởi $1/h$:
$$ f(x) - f(y^+) \ge \frac{1}{2h} \lVert y^+ - y \rVert^2 + \frac1h \langle y^+ - y, y - x \rangle . $$
Các bước 2 và 3 của chứng minh @prop:nest-lyapunov, với $h = h_k$ và một phép nhân với $2h_k$, cho
$$ 2h_k t_{k-1}^2 v_k - 2h_k t_k^2 v_{k+1} \ge \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 . $$
Để có $E_{k+1} \le E_k$ ta cần $2h_k t_{k-1}^2 v_k \le 2h_{k-1} t_{k-1}^2 v_k$, tức là $h_k \le h_{k-1}$. Đây là chỗ các cỡ bước không được tăng. Nếu $h_k$ lớn hơn $h_{k-1}$, trọng số của $v_k$ trong năng lượng sẽ nhảy lên, và năng lượng có thể tăng. Bước đầu tiên cho $E_1 = 2h_0 v_1 + \lVert x_1 - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2$ như trước.
3. Từ $2h_{k-1} t_{k-1}^2 v_k \le \lVert x_0 - x^* \rVert^2$, với $h_{k-1} \ge 1/(2L)$ và $t_{k-1} \ge (k + 1)/2$,
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 h_{k-1} t_{k-1}^2} \le \frac{4L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} , $$
gấp đôi cận của @thm:nest-convex-rate. Mỗi bước kiểm tra ít nhất một điểm thử. Mỗi lần kiểm tra thêm chia đôi cỡ bước, và các cỡ bước luôn lớn hơn $1/(2L)$, nên số lần kiểm tra thêm trong cả quá trình chạy không quá $\log_2(2L h_{-1})$. Phương pháp tốn một gradient và khoảng một giá trị hàm mỗi bước.
:::

::: solution exr:nest-polyak-1964
1. Phương pháp là $(x_{k+1}, x_k) = \Psi(x_k, x_{k-1})$ với $\Psi(x, x') = \bigl( x - \alpha\nabla f(x) + \beta(x - x'), x \bigr)$. Vì $f$ khả vi liên tục hai lần, $\Psi$ khả vi liên tục gần $(x^*, x^*)$, nó giữ cố định điểm này, và đạo hàm của nó tại đó là
$$ T = \begin{pmatrix} (1 + \beta) I - \alpha H & -\beta I \\ I & 0 \end{pmatrix} , \qquad H = \nabla^2 f(x^*) , $$
chính là ma trận @eq:nest-pair của hàm bậc hai với $A = H$.
2. Theo @thm:nest-heavy-ball-quadratic, $\rho(T) = r$. Cho $\varepsilon > 0$ và $\rho' = r + \varepsilon/2$. Theo công thức Gelfand có $K$ với $\lVert T^K \rVert \le \rho'^K$. Chuẩn $\lVert w \rVert_* = \sum_{j=0}^{K-1} \lVert T^j w \rVert / \rho'^j$ thỏa $\lVert T w \rVert_* = \rho' \bigl( \lVert w \rVert_* - \lVert w \rVert + \lVert T^K w \rVert/\rho'^K \bigr) \le \rho' \lVert w \rVert_*$. Đặt $w = (x, x') - (x^*, x^*)$. Theo định nghĩa đạo hàm, $\Psi(x, x') - (x^*, x^*) = T w + o(\lVert w \rVert)$. Vậy có $\delta > 0$ với $\lVert \Psi(x, x') - (x^*, x^*) \rVert_* \le (r + \varepsilon) \lVert w \rVert_*$ khi $\lVert w \rVert_* \le \delta$. Hình cầu này được ánh xạ vào chính nó, và các điểm lặp xuất phát từ một điểm trong nó thỏa $\lVert w_k \rVert_* \le (r + \varepsilon)^k \lVert w_0 \rVert_*$. Vì mọi chuẩn trên $\mathbb{R}^{2n}$ đều tương đương, $\lVert x_k - x^* \rVert \le C (r + \varepsilon)^k$.
3. Với $\alpha = h^2$ ta được $h = 2/(\sqrt L + \sqrt\mu)$, và $1 - \beta = 4\sqrt{L\mu}/(\sqrt L + \sqrt\mu)^2$. Vậy
$$ a = \frac{1 - \beta}{h} = \frac{2\sqrt{L\mu}}{\sqrt L + \sqrt\mu} = 2\sqrt\mu \cdot \frac{\sqrt\kappa}{\sqrt\kappa + 1} . $$
Chuyển động $\ddot x + a\dot x + \mu x = 0$ có các số mũ $s = \bigl( -a \pm \sqrt{a^2 - 4\mu} \bigr)/2$. Với $a \le 2\sqrt\mu$ phần thực của chúng là $-a/2$, và với $a > 2\sqrt\mu$ số mũ chậm hơn lớn hơn $-\sqrt\mu$. Vậy ma sát tới hạn $a = 2\sqrt\mu$ cho tốc độ suy giảm nhanh nhất, $e^{-\sqrt\mu \, t}$. Các tham số tốt nhất dùng gần đúng ma sát này, nhỏ hơn một hệ số $\sqrt\kappa/(\sqrt\kappa + 1)$. Mỗi bước, mức suy giảm khoảng $e^{-\sqrt\mu \, h} \approx 1 - 2/\sqrt\kappa$, chính là hệ số $r$.
:::

::: solution exr:nest-counts-kappa
Các số đếm là các số của @sec:nest-strong (`TestCountsKappa`):

| $\kappa$ | phương pháp hạ gradient | tỉ số với $\kappa$ | @alg:nest-agd-strong | tỉ số với $\sqrt\kappa$ |
| --- | --- | --- | --- | --- |
| $10$ | $63$ | $6.30$ | $23$ | $7.27$ |
| $100$ | $653$ | $6.53$ | $84$ | $8.40$ |
| $1000$ | $6558$ | $6.558$ | $275$ | $8.70$ |
| $10^4$ | $65609$ | $6.561$ | $880$ | $8.80$ |

Với cả hai phương pháp tọa độ $y$ bằng $0$ sau một bước, như trong @exr:nest-one-variable, nên các số đếm suy ra từ tọa độ $x$. Phương pháp hạ gradient cho $f(x_k) = \frac12 (1 - 1/\kappa)^{2k}$, nên số đếm khoảng $\kappa \log(5 \cdot 10^5)/2 = 6.561\kappa$. Phương pháp Nesterov cho $f(x_k) = \frac12 (1 + k/s)^2 (1 - 1/s)^{2k}$ với $s = \sqrt\kappa$. Với $k = cs$ và $s$ lớn giá trị này khoảng $\frac12 (1 + c)^2 e^{-2c}$, và nó đạt $10^{-6}$ khi $c - \log(1 + c) = 6.561$, tức là $c \approx 8.85$. Các tỉ số dần về $6.561$ và $8.85$. Tỉ số thứ hai lớn hơn tỉ số thứ nhất vì thừa số đa thức $(1 + k/s)^2$.
:::

::: solution exr:nest-logistic-restart
Chúng tôi dùng numpy với `default_rng(0)`: trước hết $A$ ($1000 \times 20$), rồi $w_0$, rồi nhiễu. Khi đó $L = 0.3162$, và số hạng ridge cho $\mu = 10^{-3}$ và $\kappa \approx 316$. Tại điểm cực tiểu trị riêng nhỏ nhất của ma trận Hesse là $0.0035$. Năm mươi bước Newton cho $f^* = 0.126439$, với gradient có chuẩn nhỏ hơn $10^{-16}$. Mỗi phương pháp chạy $3000$ bước từ $w = 0$. Bước mà sau đó $f - f^*$ luôn nhỏ hơn $\varepsilon$ là:

| $\varepsilon$ | phương pháp hạ gradient | @eq:nest-agd | khởi động lại |
| --- | --- | --- | --- |
| $10^{-4}$ | $217$ | $50$ | $26$ |
| $10^{-8}$ | $625$ | $373$ | $62$ |
| $10^{-12}$ | $1037$ | $940$ | $106$ |

Tại $k = 100$ các khoảng cách giá trị là $1.8 \cdot 10^{-3}$, $8.9 \cdot 10^{-6}$ và $3.0 \cdot 10^{-14}$. Phương pháp không khởi động lại đạt $1.65 \cdot 10^{-9}$ tại $k = 59$, nhưng sau đó khoảng cách giá trị của nó tăng lên $3.6 \cdot 10^{-5}$ tại $k = 72$. Giá trị của nó tăng ở $878$ trong $3000$ bước. Động lượng của nó dần về $1$, nên gần điểm cực tiểu, nơi $f$ lồi mạnh, nó hành xử như một khối lượng có quá ít ma sát và dao động. Điều này làm số bước để luôn nhỏ hơn $\varepsilon$ lớn hơn nhiều so với lần đầu tiên nhỏ hơn nó ($59$ với $10^{-8}$, $327$ với $10^{-12}$). Phép khởi động lại đặt lại $t = 1$ và $y = x$ khi $f$ tăng. Như trong @sec:nest-restart, $k$ đếm bước mà tại đó $f$ tăng. Các lần khởi động lại đầu tiên của nó là tại các bước $k = 28$, $64$ và $100$, và các khoảng cách giá trị $f(x_{k+1}) - f^*$ là $6.2 \cdot 10^{-6}$, $2.5 \cdot 10^{-9}$ và $1.1 \cdot 10^{-12}$: khoảng ba chữ số sau mỗi $36$ bước. Các lần khởi động lại sau xảy ra gần mức làm tròn $10^{-15}$. Phương pháp hạ gradient được khoảng một chữ số sau mỗi $100$ bước. Phép khởi động lại đạt tốc độ tuyến tính mà không cần biết $\mu$.
:::

::: solution exr:nest-lean-t-sequence
Đặt $s = \sqrt{1 + 4t^2}$. Khi đó $s^2 = 1 + 4t^2$ theo `Real.sq_sqrt`, vì $1 + 4t^2 \ge 0$, và vế trái bằng $(s^2 - 1)/4 = t^2$. `nlinarith` tìm ra điều này từ giả thiết $s^2 = 1 + 4t^2$.

```lean
import Mathlib

theorem nest_t_sequence (t : ℝ) :
    ((1 + Real.sqrt (1 + 4 * t ^ 2)) / 2) ^ 2
      - (1 + Real.sqrt (1 + 4 * t ^ 2)) / 2 = t ^ 2 := by
  have h := Real.sq_sqrt (show (0 : ℝ) ≤ 1 + 4 * t ^ 2 by positivity)
  nlinarith [h]
```
:::
