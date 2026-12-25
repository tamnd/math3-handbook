---
title: "Bài tập"
source: content/C4-optimization/07-acceleration/exercises.md
source_hash: "38c6dd55"
translator: agent
reviewed_by: ""
---

::: exercise exr:nest-t-values {level=1}
Tính $t_1, \dots, t_5$ của @eq:nest-agd từ $t_0 = 1$ với bốn chữ số, và các động lượng $(t_k - 1)/t_{k+1}$ với $k = 0, \dots, 4$. So sánh chúng với $(k + 2)/2$ và với $k/(k + 3)$. Những bước nào của phương pháp là bước của phương pháp hạ gradient?
:::

::: exercise exr:nest-t-lower {level=1}
Chứng minh rằng $t_k \ge (k + 2)/2$ với mọi $k$, từ $\sqrt{1 + 4t^2} \ge 2t$. Dùng @thm:nest-convex-rate, tìm một $k$ làm cho $f(x_k) - f^* \le 10^{-6} L \lVert x_0 - x^* \rVert^2$. Cận của @thm:gdes-convex-rate cần bao nhiêu bước cho cùng độ chính xác?
:::

::: exercise exr:nest-heavy-ball-step {level=1}
Cho $f(x) = x^2$ trên $\mathbb{R}$. Chạy năm bước của quả cầu nặng @eq:nest-heavy-ball với $\alpha = \frac14$, $\beta = \frac12$ và $x_0 = x_{-1} = 1$, và ba bước của phương pháp hạ gradient với bước $\frac14$. Tìm các nghiệm của @eq:nest-char cho hàm $f$ này. Ở đây động lượng có giúp ích không? Giải thích bằng $\kappa$.
:::

::: exercise exr:nest-heavy-ball-roots {level=2}
Cho $f(x) = \frac{\lambda}{2} x^2$ với $\lambda > 0$, và cho $0 \le \beta < 1$ và $\alpha > 0$. Chứng minh rằng quả cầu nặng hội tụ về $0$ từ mọi điểm xuất phát khi và chỉ khi $0 < \alpha \lambda < 2(1 + \beta)$. Với những $\alpha \lambda$ nào thì các nghiệm của @eq:nest-char là số phức, và khi đó môđun của chúng bằng bao nhiêu?
:::

::: exercise exr:nest-heavy-ball-optimal {level=2}
Tìm các tham số @eq:nest-heavy-ball-parameters từ hai điều kiện: tại $\lambda = \mu$ đa thức @eq:nest-char có nghiệm kép $\sqrt\beta$, và tại $\lambda = L$ có nghiệm kép $-\sqrt\beta$. Chứng minh rằng chúng là giới hạn của các tham số của @eq:nest-chebyshev-step.
:::

::: exercise exr:nest-one-variable {level=2}
Chạy @alg:nest-agd-strong trên $f(x) = \frac12 x^2$ từ $x_0 = 1$, với $\mu = 1$ và một $L \ge 1$ nào đó. Đặt $\kappa = L$ và $s = \sqrt\kappa$.

1. Chứng minh rằng $x_{k+1} = \theta(1 + \beta) x_k - \theta \beta x_{k-1}$ với $\theta = 1 - 1/\kappa$ và $\beta = (s - 1)/(s + 1)$.
2. Chứng minh rằng đa thức đặc trưng có nghiệm kép $1 - 1/s$, và $x_k = (1 + k/s)(1 - 1/s)^k$.
3. Với $\kappa = 100$, tìm $k$ nhỏ nhất với $f(x_k) < 10^{-6}$. Vì sao đó là con số $84$ trên @eq:gdes-valley từ $(1, 1)$?
:::

::: exercise exr:nest-t-identity {level=2}
Chứng minh @eq:nest-t-identity từ định nghĩa của $t_{k+1}$. Sau đó chứng minh rằng $t_{k+1} - t_k \to \frac12$, rằng $t_k / k \to \frac12$, và rằng động lượng $m_k = (t_k - 1)/t_{k+1}$ thỏa $k(1 - m_k) \to 3$. So sánh với động lượng $k/(k + 3)$.
:::

::: exercise exr:nest-worst-smooth {level=2}
Chứng minh phần 2 của @prop:nest-worst-function: hàm xấu nhất $f_n$ của @eq:nest-worst là lồi và L-trơn.
:::

::: exercise exr:nest-chebyshev-steps {level=2}
Cho $\lambda_1 < \dots < \lambda_k$ là các nghiệm của $c_k$ trong @eq:nest-chebyshev. Chứng minh rằng $k$ bước gradient với các bước $1/\lambda_1, \dots, 1/\lambda_k$, theo thứ tự bất kỳ, cho đa thức $c_k$. Với $\mu = 1$, $L = 100$ và $k = 8$, tìm bước lớn nhất và hệ số mà bước đó nhân vào thành phần sai số ứng với $\lambda = L$. Vì sao thứ tự các bước lại quan trọng trong số học dấu phẩy động?
:::

::: exercise exr:nest-heavy-ball-proof {level=3}
Chứng minh @thm:nest-heavy-ball-quadratic: chứng minh rằng mọi trị riêng của $T$ có môđun $\sqrt\beta$, và suy ra cận với $C_\varepsilon$ từ công thức Gelfand. Sau đó chứng minh rằng không thể bỏ $\varepsilon$ khi $L$ là một trị riêng của $A$: tìm thành phần sai số ứng với $\lambda = L$ dưới dạng tường minh.
:::

::: exercise exr:nest-lower-convex-proof {level=3}
Chứng minh @thm:nest-lower-convex với hàm $f_{2k+1}$ của @eq:nest-worst, tịnh tiến tới $x_0$. Điền đầy đủ phần đại số của ba bước trong chứng minh: các số không của $x_k - x_0$, giá trị $f(x_k)$, và phép so sánh với $\lVert x_0 - x^* \rVert^2$.
:::

::: exercise exr:nest-convex-rate-proof {level=3}
Viết đầy đủ bước 1 và bước 3 của chứng minh @prop:nest-lyapunov, kể cả cận cho $E_1$. Sau đó cho $(t_k)$ là một dãy bất kỳ với $t_0 = 1$, $t_k \ge 1$ và $t_{k+1}^2 - t_{k+1} \le t_k^2$, được dùng trong @eq:nest-agd thay cho dãy của phương pháp. Chứng minh rằng $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2 t_{k-1}^2)$. Chứng minh rằng $t_k = (k + 2)/2$ là một dãy như vậy, với động lượng $k/(k + 3)$, và nó cho cùng cận như @thm:nest-convex-rate.
:::

::: exercise exr:nest-strong-rate-proof {level=3}
Hoàn thành chứng minh của @thm:nest-strong-rate.

1. Suy ra @eq:nest-strong-identities từ @eq:nest-agd-strong và @eq:nest-strong-energy.
2. Chứng minh đẳng thức cho $\lVert (1 - q) a + q b \rVert^2$ được dùng ở bước 2 của chứng minh.
3. Viết đầy đủ bước 2 và bước 3 của chứng minh, và kiểm tra rằng các giá trị $f(y_k)$ và các số hạng chứa $\lVert y_k - x^* \rVert^2$ triệt tiêu trong tổng.
4. Chứng minh rằng $\Phi_0 \le 2 \bigl( f(x_0) - f^* \bigr)$, nên $\sqrt\kappa \log \bigl( 2(f(x_0) - f^*)/\varepsilon \bigr)$ bước là đủ. So sánh con số này với con số $84$ trên @eq:gdes-valley với $\kappa = 100$ và $\varepsilon = 10^{-6}$.
:::

::: exercise exr:nest-nesterov-1983 {level=4 source=nesterov1983}
Phương pháp năm 1983 của Y. Nesterov không cần $L$. Ở bước $k$ nó thử các bước $h_{k-1}, h_{k-1}/2, h_{k-1}/4, \dots$ từ $y_k$ và chấp nhận $h$ đầu tiên thỏa $f(y_k - h g) \le f(y_k) - \frac{h}{2} \lVert g \rVert^2$, với $g = \nabla f(y_k)$.

1. Chứng minh rằng các bước được chấp nhận không tăng và $h_k \ge \min(h_{-1}, 1/(2L))$.
2. Lặp lại chứng minh của @prop:nest-lyapunov với $1/L$ được thay bằng $h_k$ và $E_k = 2 h_{k-1} t_{k-1}^2 v_k + \lVert u_k \rVert^2$. Ở đâu cần đến việc các bước không tăng?
3. Suy ra $f(x_k) - f^* \le 4L \lVert x_0 - x^* \rVert^2/(k + 1)^2$ khi $h_{-1} \ge 1/(2L)$. Chặn số giá trị hàm phụ thêm mà phép tìm kiếm tốn.
:::

::: exercise exr:nest-polyak-1964 {level=4 source=polyak1964}
Năm 1964 B. Polyak đã chứng minh một tốc độ địa phương của quả cầu nặng. Cho $f$ khả vi liên tục hai lần gần một điểm cực tiểu $x^*$, với các trị riêng của $\nabla^2 f(x^*)$ nằm trong $[\mu, L]$ và $\mu > 0$.

1. Viết quả cầu nặng thành một ánh xạ của cặp $(x_k, x_{k-1})$, và tìm đạo hàm của nó tại $(x^*, x^*)$.
2. Chứng minh rằng với @eq:nest-heavy-ball-parameters, các điểm lặp hội tụ về $x^*$ từ mọi điểm xuất phát đủ gần $x^*$, với $\lVert x_k - x^* \rVert \le C (r + \varepsilon)^k$ và $r = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$.
3. Với $\alpha = h^2$ và $\beta = 1 - ah$ như trong @eq:nest-heavy-ball-ode, tìm ma sát $a$ của các tham số tốt nhất. So sánh nó với ma sát làm tắt dần chuyển động $\ddot x + a \dot x + \mu x = 0$ nhanh nhất.
:::

::: exercise exr:nest-counts-kappa {level=2 compute=true}
Trên @eq:gdes-valley từ $(1, 1)$, đếm số bước để đưa $f$ xuống dưới $10^{-6}$ với $\kappa = 10$, $100$, $1000$ và $10^4$, bằng phương pháp hạ gradient với bước $1/L$ và bằng @alg:nest-agd-strong. Chia các số đếm cho $\kappa$ và cho $\sqrt\kappa$. Giải thích giới hạn của các tỉ số này bằng @exr:nest-one-variable.
:::

::: exercise exr:nest-logistic-restart {level=2 compute=true}
Lấy $m = 1000$ mẫu $a_i \in \mathbb{R}^{20}$ và một vectơ $w_0$, tất cả có các phần tử phân phối chuẩn tắc, và các nhãn $b_i = \operatorname{sign}(a_i^{\mathsf T} w_0 + 0.5 \, \xi_i)$ với nhiễu chuẩn tắc $\xi_i$. Cực tiểu hóa
$$ f(w) = \frac1m \sum_{i=1}^m \log \bigl( 1 + e^{-b_i a_i^{\mathsf T} w} \bigr) + \frac{10^{-3}}{2} \lVert w \rVert^2 , $$
từ $w = 0$ với $L = \lVert A \rVert^2/(4m) + 10^{-3}$, trong đó $A$ là ma trận có các hàng $a_i^{\mathsf T}$. So sánh phương pháp hạ gradient, @eq:nest-agd và @alg:nest-restart. Đếm số bước để đạt $f - f^* < 10^{-4}$, $10^{-8}$ và $10^{-12}$, và giải thích các gợn sóng của phương pháp không khởi động lại.
:::

::: exercise exr:nest-lean-t-sequence {level=2 lean=true}
Bước $t \mapsto (1 + \sqrt{1 + 4t^2})/2$ của @eq:nest-agd thỏa @eq:nest-t-identity. Hãy chứng minh điều này trong Lean bằng `Real.sq_sqrt` và `nlinarith`.

```lean
import Mathlib

theorem nest_t_sequence (t : ℝ) :
    ((1 + Real.sqrt (1 + 4 * t ^ 2)) / 2) ^ 2
      - (1 + Real.sqrt (1 + 4 * t ^ 2)) / 2 = t ^ 2 := by
  sorry
```
:::

::: lean exr:nest-lean-t-sequence
:::
