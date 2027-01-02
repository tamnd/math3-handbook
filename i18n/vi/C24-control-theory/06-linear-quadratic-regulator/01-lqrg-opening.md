---
title: Bàn tay nên đẩy mạnh đến mức nào?
source: content/C24-control-theory/06-linear-quadratic-regulator/01-lqrg-opening.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một vật trên một đường ray tuân theo $x'' = u$, trong đó $u$ là lực của một bàn tay. Vật xuất phát ở trạng thái đứng yên, cách vị trí gốc $x = 0$ của nó một khoảng $1$. Với $x_1 = x$ và $x_2 = x'$, đây là bộ tích phân kép
$$ x' = Ax + Bu , \qquad A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad x(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$ {#eq:lqrg-double}
Theo @ex:stbz-double-integrator, vòng kín của một luật điều khiển $u = k_1 x_1 + k_2 x_2$ có đa thức $s^2 - k_2 s - k_1$, nên mỗi luật điều khiển với $k_1 < 0$ và $k_2 < 0$ đều đưa vật về vị trí gốc. Các độ lợi lớn đưa vật về nhanh, nhưng chúng cần một lực lớn. Ta đặt một chi phí cho cả hai điều: khoảng cách có chi phí $x_1^2$ trên mỗi đơn vị thời gian, lực có chi phí $\rho u^2$, và tổng chi phí là
$$ J = \int_0^\infty \bigl( x_1(t)^2 + \rho \, u(t)^2 \bigr) \, dt , $$ {#eq:lqrg-price}
với một số cố định $\rho > 0$. Điều khiển nào cho chi phí nhỏ nhất?

## Chi phí của một luật điều khiển tuyến tính

Với một luật điều khiển $u = Kx$, chi phí là một dạng toàn phương theo điểm xuất phát, và một phương trình Lyapunov cho ta dạng đó. Chương 10 của N4 giải phương trình này khi vế phải xác định dương (@thm:lyap-equation). Ở đây vế phải thường chỉ nửa xác định dương, nên ta chứng minh dạng mà ta cần. Trong toàn bộ chương, $M \succeq 0$ có nghĩa là ma trận đối xứng $M$ là [[positive-semidefinite|nửa xác định dương]], và $M \succ 0$ có nghĩa là nó [[positive-definite|xác định dương]]. Ta viết $M \preceq N$ cho $N - M \succeq 0$.

::: lemma lem:lqrg-lyapunov (Phương trình Lyapunov với vế phải nửa xác định dương) {lean="none: Mathlib chưa có công thức tích phân cho phương trình Lyapunov"}
Cho $F \in \mathbb{R}^{n \times n}$ là một ma trận Hurwitz và cho $M \in \mathbb{R}^{n \times n}$ là ma trận đối xứng.

1. Phương trình $F^{\mathsf T} X + X F = -M$ có đúng một nghiệm $X \in \mathbb{R}^{n \times n}$, cụ thể là $X = \int_0^\infty e^{F^{\mathsf T} t} M e^{Ft} \, dt$, và $X$ đối xứng.
2. Nếu $M \succeq 0$ thì $X \succeq 0$. Nếu $M \succ 0$ thì $X \succ 0$.
3. Mỗi nghiệm của $x' = Fx$ thỏa $\int_0^\infty x(t)^{\mathsf T} M x(t) \, dt = x(0)^{\mathsf T} X x(0)$.
:::

::: proof
Theo @cor:jor-stability, $e^{Ft} \to 0$ khi $t \to \infty$. Vậy có $t_0 > 0$ với $\|e^{F t_0}\| \le \tfrac12$, theo chuẩn phổ. Đặt $c = \max_{0 \le s \le t_0} \|e^{Fs}\|$. Với $t = k t_0 + s$, trong đó $k \in \mathbb{N}$ và $0 \le s < t_0$, ta có $\|e^{Ft}\| \le \|e^{Fs}\| \, \|e^{F t_0}\|^k \le c \, 2^{-k} \le 2c \, e^{-\alpha t}$ với $\alpha = (\ln 2) / t_0$. Vậy tích phân hội tụ tuyệt đối, và $X$ đối xứng vì $M$ đối xứng.

Đạo hàm của $e^{F^{\mathsf T} t} M e^{Ft}$ là $F^{\mathsf T} e^{F^{\mathsf T} t} M e^{Ft} + e^{F^{\mathsf T} t} M e^{Ft} F$. Ta lấy tích phân của nó từ $0$ tới $T$ và cho $T \to \infty$: vế trái tiến tới $0 - M$, và vế phải tiến tới $F^{\mathsf T} X + XF$. Vậy $X$ là một nghiệm. Các trị riêng $\lambda$ của $F^{\mathsf T}$ và $\mu$ của $F$ thỏa $\operatorname{Re} (\lambda + \mu) < 0$, nên $\lambda + \mu \ne 0$. Theo @cor:tp-sylvester, phương trình không có nghiệm nào khác.

Với phần 3, $x(t) = e^{Ft} x(0)$, và $x(0)^{\mathsf T} X x(0) = \int_0^\infty x(t)^{\mathsf T} M x(t) \, dt$ theo công thức của $X$. Nếu $M \succeq 0$ thì hàm dưới dấu tích phân lớn hơn hoặc bằng $0$, nên $X \succeq 0$. Nếu $M \succ 0$ và $x(0) \ne 0$ thì $x(t) \ne 0$ vì $e^{Ft}$ khả nghịch, hàm dưới dấu tích phân dương, và $X \succ 0$.
:::

Với luật điều khiển $u = Kx$, vòng kín là $x' = (A + BK) x$, và hàm dưới dấu tích phân của @eq:lqrg-price là $x^{\mathsf T} (Q + K^{\mathsf T} \rho K) x$ với $Q = \operatorname{diag}(1, 0)$. Vậy nếu $A + BK$ là ma trận Hurwitz thì chi phí từ điểm xuất phát $x^0$ là $(x^0)^{\mathsf T} X x^0$, trong đó
$$ (A + BK)^{\mathsf T} X + X (A + BK) = -(Q + \rho K^{\mathsf T} K) . $$ {#eq:lqrg-price-lyapunov}

::: example ex:lqrg-two-laws (Hai luật điều khiển cho chi phí với $\rho = 1$)
Lấy $\rho = 1$ và $K = (-1, -1)$. Khi đó $F = A + BK$ có các hàng $(0, 1)$ và $(-1, -1)$, và $Q + K^{\mathsf T} K$ có các hàng $(2, 1)$ và $(1, 1)$. Với $X$ có các hàng $(a, b)$ và $(b, c)$,
$$ F^{\mathsf T} X + XF = \begin{bmatrix} -2b & a - b - c \\ a - b - c & 2b - 2c \end{bmatrix} . $$
@eq:lqrg-price-lyapunov cho $b = 1$, $c = \tfrac32$ và $a = \tfrac32$. Chi phí từ $x(0) = (1, 0)$ là $a = 1.5$.

Bây giờ lấy $K = (-1, -\sqrt2)$. Cùng các bước đó cho $b = 1$, $2 - 2\sqrt2 \, c = -2$ và $a - \sqrt2 \, b - c = -\sqrt2$, nên $c = \sqrt2$, $a = \sqrt2$, và chi phí là $\sqrt2 = 1.41421$. Luật điều khiển này rẻ hơn.
:::

@sec:lqrg-infinite chứng minh rằng $u = -x_1 - \sqrt2 \, x_2$ là điều khiển tốt nhất trong mọi điều khiển khi $\rho = 1$, và cho điều khiển tốt nhất với mỗi $\rho$: đó là $u = -\rho^{-1/2} x_1 - \sqrt2 \, \rho^{-1/4} x_2$. Chương trình của chương này tính các phần của chi phí của nó.

| $\rho$ | $k_1$ | $k_2$ | $\int x_1^2$ | $\rho \int u^2$ | $J$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $-0.1$ | $-0.44721$ | $3.35410$ | $1.11803$ | $4.47214$ |
| $1$ | $-1$ | $-1.41421$ | $1.06066$ | $0.35355$ | $1.41421$ |
| $0.01$ | $-10$ | $-4.47214$ | $0.33541$ | $0.11180$ | $0.44721$ |

@fig:lqrg-tradeoff cho thấy ba chuyển động. Có hai điều lạ. Thứ nhất, ta đã tìm điều khiển tốt nhất trong mọi hàm theo thời gian, và câu trả lời là một luật điều khiển phản hồi. Thứ hai, luật điều khiển đó tuyến tính theo trạng thái. Không ai đòi hỏi tính chất nào trong hai tính chất này. Phần còn lại của chương giải thích cả hai.

## Khi vòng kín không ổn định

@lem:lqrg-lyapunov cần một ma trận Hurwitz. Không có điều kiện này, phương trình có thể có một nghiệm không phải là chi phí. Lấy $n = 1$, $F = 1$ và $M = 1$. Phương trình $2X = -1$ có nghiệm $X = -\tfrac12$, nhưng $x(t) = e^t x^0$ và $\int_0^\infty x(t)^2 \, dt = \infty$ với $x^0 \ne 0$. Với bộ tích phân kép và $u = 0$, phương trình $A^{\mathsf T} X + XA = -Q$ hoàn toàn không có nghiệm, vì phần tử $(1, 1)$ của nó là $0 = -1$, và chi phí là vô hạn vì $x_1(t) = 1$ với mọi $t$.

::: check chk:lqrg-opening
1. Tìm chi phí của luật điều khiển $u = -2 x_1 - 2 x_2$ với $\rho = 1$ từ $x(0) = (1, 0)$.
2. Với $n = 1$, $F = -3$ và $M = 6$, giải $F X + X F = -M$ và kiểm tra công thức tích phân của $X$.
3. Vì sao chi phí của một luật điều khiển $u = Kx$ chỉ phụ thuộc vào điểm xuất phát qua một dạng toàn phương?
:::
