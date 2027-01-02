---
title: Bài tập
source: content/C24-control-theory/01-feedback/exercises.md
source_hash: "ce245070"
translator: agent
reviewed_by: ""
---

::: exercise exr:fbck-spring {level=1}
Một vật khối lượng $m > 0$ gắn trên một lò xo có độ cứng $k > 0$, với một bộ giảm chấn có hằng số $c \ge 0$, tuân theo $m y'' + c y' + k y = F$, trong đó lực $F$ là điều khiển. Viết hệ này dưới dạng $x' = A x + B u$, $y = C x + D u$ với $x = (y, y')$.
:::

::: exercise exr:fbck-time-constant {level=1}
Một bể nước tuân theo $x' = (u - x) / \tau$ với $\tau = 4$ s, và điều khiển $u = 1$ tác động từ $x(0) = 0$.

1. Tìm $x(t)$ và thời điểm mà tại đó $x$ đạt tới $0.95$.
2. Bể nước thật tuân theo $x' = (0.9 u - x) / \tau$. Cùng điều khiển đó cho giới hạn nào?
:::

::: exercise exr:fbck-gain {level=1}
Cho $x' = 2 x + u$ với luật điều khiển $u = -\kappa x$. Với $\kappa$ nào thì mỗi nghiệm dần tới $0$? Tìm $\kappa$ sao cho $x$ giảm như $e^{-10 t}$. Giá trị $\kappa$ này có còn dùng được không nếu hệ thật là $x' = 2 x + 0.9 u$?
:::

::: exercise exr:fbck-sample-scalar {level=1}
Lấy mẫu $x' = a x + u$ với bước $h > 0$. Tìm $A_d$ và $B_d$ với $a \ne 0$ và với $a = 0$, và chỉ ra rằng $B_d$ thứ nhất dần tới $B_d$ thứ hai khi $a \to 0$.
:::

::: exercise exr:fbck-three-polys {level=1}
Trong các đa thức $s^2 + 3 s + 2$, $s^3 + s^2 + s + 1$ và $s^3 + 4 s^2 + 5 s + 2$, đa thức nào là đa thức Hurwitz? Dùng các định thức con, rồi kiểm tra lại bằng các nghiệm của đa thức.
:::

::: exercise exr:fbck-pendulum {level=2}
Một con lắc tuân theo $\theta'' = -(g / \ell) \sin \theta - c \theta' + u$ với $c \ge 0$. Tuyến tính hóa nó tại các điểm cân bằng $(\theta, \theta') = (0, 0)$ và $(\pi, 0)$ với $u = 0$. Chỉ ra rằng với mỗi $c \ge 0$, phép tuyến tính hóa thứ hai có một trị riêng với phần thực dương.
:::

::: exercise exr:fbck-same-endpoint {level=2}
Cho $x' = x + u$ trên $[0, T]$ với $x(0) = 0$ và $U = \mathbb{R}$. Chỉ ra rằng với mỗi điều khiển chấp nhận được $u$, có vô hạn điều khiển chấp nhận được có cùng điểm cuối $x(T)$.
:::

::: exercise exr:fbck-nowhere-c1 {level=2}
Cho $q_1, q_2, \dots$ là một cách liệt kê các số hữu tỉ của $(0, 1)$. Đặt $u(t) = \sum_{j : q_j < t} 2^{-j}$ với $t \in [0, 1]$, và cho $x$ là nghiệm của $x' = u$ với $x(0) = 0$. Chỉ ra rằng $u$ là một điều khiển chấp nhận được với giá trị trong $[0, 1]$, và $x$ là một nghiệm không có đạo hàm tại bất kỳ điểm hữu tỉ nào của $(0, 1)$.
:::

::: exercise exr:fbck-actuator {level=2}
Một động cơ phản ứng chậm: $x' = a x + b v + d$ và $T v' = -v + u$, với $b \ne 0$, $T > 0$ và một hằng số $d$. Dùng luật điều khiển $u = -\kappa x - \kappa_I z$ với $z(t) = \int_0^t x$.

1. Chỉ ra rằng $T x''' + (1 - a T) x'' + (b \kappa - a) x' + b \kappa_I x = 0$.
2. Chỉ ra rằng $x(t) \to 0$ với mọi $x(0)$, $v(0)$ và $d$ khi và chỉ khi $a T < 1$, $b \kappa > a$, $b \kappa_I > 0$ và $(1 - a T)(b \kappa - a) > T b \kappa_I$.
3. Với $a = b = 1$, $T = 0.1$ và $\kappa = 3$, tìm khoảng giá trị của $\kappa_I$. Điều gì xảy ra tại đầu mút trên của khoảng đó?
:::

::: exercise exr:fbck-positive-coeffs {level=2}
Chỉ ra rằng $s^4 + s^3 + s^2 + s + 1$ có các hệ số dương và có hai nghiệm với phần thực dương. Định thức con Hurwitz nào không dương?
:::

::: exercise exr:fbck-pendulum-sampled {level=2 compute=true}
Lấy con lắc của @exr:fbck-pendulum tại điểm thấp nhất, với $g / \ell = 9.81$ và $c = 0$. Tính $A_d$ và $B_d$ với $h = 0.1$, chính xác tới bốn chữ số thập phân, và kiểm tra rằng $\det A_d = 1$.
:::

::: exercise exr:fbck-affine {level=2}
Cho $f(x, u) = g(x) + G(x) u$, trong đó $g : X \to \mathbb{R}^n$ và $G : X \to \mathbb{R}^{n \times m}$ thuộc lớp $C^1$.

1. Chỉ ra rằng $f$ thuộc lớp $C^1$ trên $X \times \mathbb{R}^m$, và tìm $A(s)$ và $B(s)$ của @thm:fbck-variational.
2. Với $x' = -x + x u$ và $x(0) = \xi$, tìm $E_T(\xi, u)$ dưới dạng tường minh, và kiểm tra @eq:fbck-endpoint-derivative tại $(\xi, u) = (1, 0)$.
:::

::: exercise exr:fbck-quadratic-bounded {level=3}
Cho $x' = x^2 + u$ với $|u| \le 1$. Chỉ ra rằng một điểm xuất phát $x^0$ có một điều khiển mà nghiệm của nó tồn tại và bị chặn trên $[0, \infty)$ khi và chỉ khi $x^0 \le 1$.
:::

::: exercise exr:fbck-hurwitz-four {level=3}
Cho $p = a_0 s^4 + a_1 s^3 + a_2 s^2 + a_3 s + a_4$ với $a_0 > 0$. Dùng @thm:fbck-routh và phép kiểm tra với $n = 3$ để chỉ ra rằng $p$ là đa thức Hurwitz khi và chỉ khi $a_1 > 0$, $a_1 a_2 - a_0 a_3 > 0$, $a_3 (a_1 a_2 - a_0 a_3) - a_1^2 a_4 > 0$ và $a_4 > 0$. So sánh với các định thức con từ $\Delta_1$ tới $\Delta_4$.
:::

::: exercise exr:fbck-weak {level=3}
Ta nói rằng các điều khiển chấp nhận được $u_k$ trên $[0, T]$ hội tụ yếu tới một điều khiển chấp nhận được $u$ nếu $|u_k| \le r$ với mọi $k$, $|u| \le r$, và $\int_a^b u_k \to \int_a^b u$ với mỗi $[a, b] \subseteq [0, T]$.

1. Cho $u_k(t) = 1$ tại những điểm mà $\sin(2 \pi k t) \ge 0$, và $u_k(t) = -1$ tại các điểm còn lại. Chỉ ra rằng $u_k \to 0$ yếu.
2. Với $x' = u^2$ và $x(0) = 0$, chỉ ra rằng các điểm cuối $x_k(T)$ không hội tụ tới điểm cuối của $u = 0$.
3. Cho $f(x, u) = g(x) + G(x) u$ trên $X = \mathbb{R}^n$, với $g$ và $G$ thuộc lớp $C^1$ và Lipschitz với hằng số $L$. Chỉ ra rằng nếu $u_k \to u$ yếu thì $x_k \to x$ đều trên $[0, T]$ với cùng điểm xuất phát. Vậy sự thất bại ở phần 2 cần một $f$ không affine theo $u$.
:::

::: exercise exr:fbck-lipschitz-bound {level=3}
Cho $|f(y, v) - f(z, v)| \le L |y - z|$ với mọi $y, z \in X$ và $v \in U$. Cho $x$ và $y$ là hai nghiệm trên $[t_0, t_1]$ với cùng một điều khiển chấp nhận được. Chỉ ra rằng $|x(t) - y(t)| \le e^{L (t - t_0)} |x(t_0) - y(t_0)|$. Chỉ ra rằng cận này là tốt nhất có thể với $x' = L x + u$, và có thể còn xa mức tốt nhất có thể với $x' = -L x + u$.
:::

::: exercise exr:fbck-lean-quadratic {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng với $b$ và $c$ thực, mọi nghiệm phức của $s^2 + b s + c$ có phần thực âm khi và chỉ khi $b > 0$ và $c > 0$. Dùng `Complex.ext`, `Real.sq_sqrt` và `linear_combination`.
:::

## Thảo luận

- Một đứa trẻ giữ một cây chổi và không viết được phương trình của nó. Đứa trẻ đo gì, và bàn tay thực hiện phần nào của @sec:fbck-feedback?
- Điều khiển tích phân khử một nhiễu tác động hằng mà không cần đo nó. Những nhiễu tác động nào nó không khử được, và một luật điều khiển cần biết gì để khử chúng?
- @prop:fbck-delay giới hạn độ lợi bằng độ trễ. Tìm một vòng phản hồi trong đời sống hằng ngày mà ở đó một độ trễ làm người ta vượt quá mức cần, và ước lượng $a$ và $\tau$.
