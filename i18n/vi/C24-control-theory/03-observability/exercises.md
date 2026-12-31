---
title: Bài tập
source: content/C24-control-theory/03-observability/exercises.md
source_hash: "955f4234"
translator: agent
reviewed_by: ""
---

::: exercise exr:obsv-three-pairs {level=1}
Những cặp nào sau đây quan sát được? Tìm $N(C, A)$ cho mỗi cặp.

1. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$.
2. $A = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$.
3. $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:obsv-mass-spring {level=1}
Một vật có khối lượng $m > 0$ gắn với một lò xo có hằng số $k > 0$ và một bộ giảm chấn có hằng số $c \ge 0$ tuân theo $m x'' + c x' + k x = u$, và ta đo $y = x$. Viết hệ với trạng thái $(x, x')$, và tính $G(s)$.
:::

::: exercise exr:obsv-tanks {level=1}
Ba bể nối thành một chuỗi tuân theo $x_1' = -x_1 + u$, $x_2' = x_1 - x_2$, $x_3' = x_2 - x_3$. Đầu ra đơn $y = x_i$ nào cho một cặp quan sát được? Tìm $N$ cho hai đầu ra còn lại.
:::

::: exercise exr:obsv-diagonal-parts {level=1}
Cho $A = \operatorname{diag}(-1, -2, -3, -4)$, $B = (1, 1, 0, 0)^{\mathsf T}$ và $C = \begin{bmatrix} 1 & 0 & 1 & 0 \end{bmatrix}$. Tìm $R$, $N$ và bốn phần của @thm:obsv-four-parts, và tính $G(s)$.
:::

::: exercise exr:obsv-discrete-duality {level=2}
Với $x_{k+1} = A x_k + B u_k$, chỉ ra rằng mỗi trạng thái tới được từ $0$ trong $n$ bước khi và chỉ khi các đầu ra $y_k = B^{\mathsf T} (A^{\mathsf T})^k p$ với $k = 0, \dots, n - 1$ xác định $p \in \mathbb{R}^n$.
:::

::: exercise exr:obsv-invariant-direct {level=2}
Chứng minh rằng $z \in N$ kéo theo $Az \in N$, xuất phát từ @eq:obsv-kernels và không dùng ma trận $\mathcal{O}(C, A)$. Dùng đạo hàm của $t \mapsto C e^{At} z$.
:::

::: exercise exr:obsv-known-control {level=2}
Với chiếc xe $x_1' = x_2$, $x_2' = u$, $y = x_1$ và điều khiển $u = 1$ trên $[0, 1]$, ta đo được $y(t) = 1 + 2t + t^2/2$. Tìm $x^0$ bằng @eq:obsv-recover.
:::

::: exercise exr:obsv-output-injection {level=2}
Chỉ ra rằng $(C, A)$ và $(C, A + LC)$ có cùng không gian con không quan sát được với mỗi ma trận thực $L$ cỡ $n \times p$.
:::

::: exercise exr:obsv-double-integrator-forms {level=2}
Các hệ $\bigl( \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, e_2, e_1^{\mathsf T} \bigr)$ và $\bigl( \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}, e_1, e_2^{\mathsf T} \bigr)$ đều là thể hiện của $1/s^2$. Chỉ ra rằng cả hai đều cực tiểu, và tìm ma trận $T$ của @thm:obsv-minimal.
:::

::: exercise exr:obsv-noisy-ho-kalman {level=2 compute=true}
Lấy dữ liệu có nhiễu đo của @fig:obsv-hankel. Các ma trận $H_{9,9}$ và $H^\sigma_{9,9}$ dùng $h_1, \dots, h_{18}$. Từ chúng, dựng $A$, $B$, $C$ có số chiều $3$ bằng các thừa số của phân tích giá trị kỳ dị, và so sánh các trị riêng của $A$ với $0.8$, $0.5$ và $-0.6$. Điều gì xảy ra với số chiều $4$?
:::

::: exercise exr:obsv-detectable-pair {level=2}
Cho $A = \operatorname{diag}(-1, 2)$ và $C = \begin{bmatrix} c_1 & c_2 \end{bmatrix}$. Với những $c$ nào thì cặp này phát hiện được, và với những $c$ nào thì nó quan sát được?
:::

::: exercise exr:obsv-four-entries {level=2}
Tìm số chiều nhỏ nhất của một thể hiện của ma trận $G$ cỡ $2 \times 2$ có bốn phần tử đều là $1/(s + 1)$, và cho một thể hiện cực tiểu.
:::

::: exercise exr:obsv-two-output-samples {level=3}
Hai bộ dao động $x_1' = x_2$, $x_2' = -x_1$ và $x_3' = x_4$, $x_4' = -x_3$ được đo bởi $y = (x_1, x_3)$. Chỉ ra rằng hai mẫu $y(0)$ và $y(h)$ xác định điểm xuất phát khi $h$ không là một bội của $\pi$. Vì sao $p$ đầu ra luôn cần ít nhất $n/p$ mẫu?
:::

::: exercise exr:obsv-square {level=3}
Chỉ ra rằng $(C, A)$ quan sát được nếu $(C, A^2)$ quan sát được. Cho một cặp quan sát được $(C, A)$ mà $(C, A^2)$ không quan sát được.
:::

::: exercise exr:obsv-cube {level=3}
Cho $n = 1$, $x' = 0$ và $y = x^3$. Chỉ ra rằng giả thiết của @thm:obsv-nonlinear không thỏa mãn tại $x^0 = 0$, và rằng các điểm xuất phát khác nhau vẫn cho các đầu ra khác nhau.
:::

::: exercise exr:obsv-harmonic {level=3}
Cho $h_k = 1/k$. Chỉ ra rằng $\operatorname{rank} H_{r,r} = r$ với mỗi $r$, nên không có hệ nào là thể hiện của dãy này. Gợi ý: $1/(i + j - 1) = \int_0^1 t^{i + j - 2} \, dt$.
:::

::: exercise exr:obsv-lean-kernel {level=2 lean=true}
Trong Lean với Mathlib, cho $A$ là một ma trận thực cỡ $2 \times 2$, $C$ là một ma trận thực cỡ $p \times 2$ và $v \in \mathbb{R}^2$ với $Cv = 0$ và $CAv = 0$. Chứng minh rằng $CA(Av) = 0$, tức là hạt nhân của ma trận với các khối $C$ và $CA$ bất biến dưới $A$. Dùng `Matrix.mulVec`, và công thức $A^2 = (\operatorname{tr} A) A - (\det A) I$ hoặc `Matrix.aeval_self_charpoly`.
:::

## Thảo luận

- Một trạm chỉ đo bán kính của vệ tinh thì bỏ sót góc. Bạn sẽ thêm gì vào trạm đó, và bạn sẽ kiểm tra lựa chọn ấy như thế nào trước khi xây dựng nó?
- Gần $h = \pi$, bộ dao động quan sát được từ các mẫu của nó, nhưng việc khôi phục phải chia cho $\sin h$. Ở chỗ nào khác trong chương này một số khác $0$ vẫn gây ra khó khăn?
- @fig:obsv-hankel cho thấy một khoảng cách rõ ràng. Bạn sẽ làm gì nếu các giá trị kỳ dị giảm chậm và không có khoảng cách nào?
