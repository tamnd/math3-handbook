---
title: Bài tập
source: content/C24-control-theory/02-controllability/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctrb-four-ranks {level=1}
Tính hạng của $\mathcal{C}(A, b)$ với bốn cặp sau, và cho biết cặp nào điều khiển được.

1. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_1$.
2. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_2$.
3. $A = \operatorname{diag}(1, 2)$, $b = (1, 1)^{\mathsf T}$.
4. $A = I_2$, $b = (1, 1)^{\mathsf T}$.
:::

::: exercise exr:ctrb-reachable-space {level=1}
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ và $b = (1, 0, 1)^{\mathsf T}$. Tìm không gian $R_T(0)$ và một phương trình của nó.
:::

::: exercise exr:ctrb-scalar-gramian {level=1}
Với $x' = -x + u$, tính $W_T$ và giới hạn $W_\infty$ của nó, và kiểm tra @eq:ctrb-lyapunov. Năng lượng nhỏ nhất từ $0$ tới $1$, và từ $1$ về $0$, trong thời gian $T$ là bao nhiêu? Điều gì xảy ra khi $T \to \infty$?
:::

::: exercise exr:ctrb-diagonal {level=1}
Cho $A = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ là ma trận thực và $b \in \mathbb{R}^n$. Chỉ ra rằng $(A, b)$ điều khiển được khi và chỉ khi các $\lambda_i$ phân biệt và mọi $b_i \ne 0$.
:::

::: exercise exr:ctrb-two-inputs {level=2}
Cho $\lambda$ là một trị riêng của $A$ có hai vectơ riêng độc lập tuyến tính. Chỉ ra rằng nếu $(A, B)$ điều khiển được thì $\operatorname{rank} B \ge 2$.
:::

::: exercise exr:ctrb-double-integrator-cost {level=2}
Với bộ tích phân kép, tìm năng lượng nhỏ nhất để đưa $(a, b)$ về $0$ trong thời gian $T$. Kiểm tra kết quả với @ex:ctrb-double-integrator khi $(a, b) = (1, 0)$.
:::

::: exercise exr:ctrb-gramian-grows {level=2}
1. Chỉ ra rằng $W_T \le W_{T'}$ theo thứ tự của các dạng toàn phương với $0 < T \le T'$.
2. Cho $P$ xác định dương. Chỉ ra rằng $x^{\mathsf T} P^{-1} x = \max_y \big( 2 x^{\mathsf T} y - y^{\mathsf T} P y \big)$.
3. Suy ra rằng $W_{T'}^{-1} \le W_T^{-1}$ khi $(A, B)$ điều khiển được, và so sánh với lập luận bằng các điều khiển trong @sec:ctrb-cost.
:::

::: exercise exr:ctrb-bbt {level=2}
Chỉ ra rằng $(A, B)$ điều khiển được khi và chỉ khi $(A, B B^{\mathsf T})$ điều khiển được.
:::

::: exercise exr:ctrb-broom-form {level=2}
Cây chổi trên một chiếc xe có trạng thái $(z, z', \theta, \theta')$ với $z'' = u$ và $\theta'' = (g/\ell) \theta - u/\ell$. Tìm $\chi_A$, các vectơ $v_1, \dots, v_4$ trong chứng minh của @thm:ctrb-companion, và phương trình @eq:ctrb-order-n.
:::

::: exercise exr:ctrb-triple-integrator {level=2 compute=true}
Xét ba bộ tích phân nối tiếp nhau: $x_1' = x_2$, $x_2' = x_3$, $x_3' = u$.

1. Tính $W_T$ và $\det W_T$, và các phần tử trên đường chéo của $W_T^{-1}$.
2. Chỉ ra rằng $T^5 / (720 + 192 T^2 + 9 T^4) \le \lambda_{\min}(W_T) \le T^5 / 720$.
3. Dùng một chương trình để tính $\lambda_{\min}(W_T) / T^5$ với $T = 1, 0.1, 0.01$, và so sánh với @prop:ctrb-short-time.
:::

::: exercise exr:ctrb-discrete-steps {level=2}
Cho $x_{k+1} = A x_k + b u_k$ với $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $b = e_2$. Hãy đưa $x_0 = (1, 0)$ về $0$ trong hai bước. Vì sao một bước là không đủ?
:::

::: exercise exr:ctrb-two-systems {level=3}
Hai hệ $y' = A_1 y + b_1 u$ trong $\mathbb{R}^{n_1}$ và $z' = A_2 z + b_2 u$ trong $\mathbb{R}^{n_2}$ dùng chung một điều khiển $u$. Chỉ ra rằng hệ ghép với $x = (y, z)$ điều khiển được khi và chỉ khi cả hai cặp $(A_i, b_i)$ đều điều khiển được và $A_1$ và $A_2$ không có trị riêng phức chung nào. Điều này nói gì về hai con lắc của @sec:ctrb-opening?
:::

::: exercise exr:ctrb-energy-ball {level=3}
Cho $(A, B)$ điều khiển được và $T > 0$. Chỉ ra rằng các trạng thái tới được từ $0$ tại thời điểm $T$ bằng các điều khiển với $\int_0^T |u|^2 \le 1$ tạo thành elipxoit $x^{\mathsf T} W_T^{-1} x \le 1$. Suy ra rằng các điều khiển này không tới được toàn bộ $\mathbb{R}^n$.
:::

::: exercise exr:ctrb-flat {level=3}
Cho $b(t) = e^{-1/t}$ với $t > 0$ và $b(t) = 0$ với $t \le 0$. Hàm $b$ này thuộc lớp $C^\infty$, và mọi đạo hàm của nó bằng không tại $0$. Xét $x' = b(t) u$ với $n = m = 1$.

1. Chỉ ra rằng $B_i(0) = 0$ với mọi $i$ trong @thm:ctrb-silverman.
2. Chỉ ra rằng hệ điều khiển được trên $[-1, 1]$ nhưng không điều khiển được trên $[-1, 0]$.
3. Vì sao điều này không mâu thuẫn với chiều ngược lại cho dữ liệu giải tích?
:::

::: exercise exr:ctrb-positive-control {level=3}
Với bộ tích phân kép và $0 \le u \le 1$, chứng minh rằng các trạng thái có thể được đưa về $0$ là $0$ và các trạng thái với $x_2 < 0$ và $x_1 \ge x_2^2 / 2$. Vì sao @thm:ctrb-bounded không áp dụng được?
:::

::: exercise exr:ctrb-polynomial-control {level=3}
Cho $(A, B)$ điều khiển được và $T > 0$.

1. Chỉ ra rằng có một $N$ sao cho với mọi $x^0, x^1$, có một điều khiển với các phần tử là đa thức theo $t$ có bậc nhiều nhất là $N$ đưa $x^0$ tới $x^1$ trong thời gian $T$. Dùng @thm:weierstrass-approximation.
2. Với $x_1' = x_2$, $x_2' = -x_1 + u$ và $T = 2\pi$, chứng minh rằng bậc $1$ là không đủ và bậc $2$ là đủ.
:::

::: exercise exr:ctrb-lean-rank {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng phép đổi tọa độ $x = Sz$ với một $S$ khả nghịch không làm thay đổi hạng của $[B, AB]$: cặp mới $(S^{-1} A S, S^{-1} B)$ cho một ma trận có cùng hạng. Dùng `Matrix.fromCols`, `Matrix.mul_fromCols` và `Matrix.rank_mul_eq_right_of_isUnit_det`.
:::

## Thảo luận

- Về lý thuyết, có thể giữ thăng bằng hai con lắc có độ dài gần bằng nhau. @eq:ctrb-pendulum-det và @prop:ctrb-short-time gợi ý điều gì về lực cần dùng trong thực tế?
- Các cặp điều khiển được tạo thành một tập mở và trù mật (@prop:ctrb-generic), vậy mà các bể với lưu lượng vào ở bể giữa lại không điều khiển được. Những đặc điểm nào của các thiết kế thực tế đặt một cặp vào tập mỏng đó?
- Vệ tinh di chuyển dọc theo quỹ đạo của nó với cái giá rẻ nếu nó được phép chờ. Hãy tìm một hệ khác mà ở đó việc chờ làm cho một phép di chuyển trở nên rẻ, và một hệ mà ở đó việc chờ không giúp được gì.
