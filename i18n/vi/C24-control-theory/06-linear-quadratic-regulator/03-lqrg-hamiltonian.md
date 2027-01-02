---
title: Phương trình Riccati là một hệ tuyến tính trá hình
source: content/C24-control-theory/06-linear-quadratic-regulator/03-lqrg-hamiltonian.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trong ví dụ với $Q = -1$ ở cuối @sec:lqrg-finite, nghiệm là $p = -\tan(T - t)$, một thương của $-\sin(T - t)$ và $\cos(T - t)$. Hai hàm này là nghiệm của một hệ tuyến tính: $X = \cos(T - t)$ và $Y = -\sin(T - t)$ thỏa $X' = -Y$, $Y' = X$, với $X(T) = 1$ và $Y(T) = 0$. Sự bùng nổ của $p$ là một không điểm của $X$. Mục này chỉ ra rằng mỗi phương trình Riccati ma trận đều là một thương thuộc loại này.

## Hệ tuyến tính đằng sau phương trình

::: proposition prop:lqrg-linear (Dạng tuyến tính của phương trình Riccati) {lean="none: Mathlib chưa có các phương trình vi phân ma trận loại này"}
Cho dữ liệu thỏa các giả thiết của @thm:lqrg-finite, và cho $X, Y \colon [0, T] \to \mathbb{R}^{n \times n}$ là nghiệm của hệ tuyến tính
$$ X' = A X - B R^{-1} B^{\mathsf T} Y , \qquad Y' = -Q X - A^{\mathsf T} Y , \qquad X(T) = I , \quad Y(T) = S . $$ {#eq:lqrg-linear}
Khi đó $X(t)$ khả nghịch với mỗi $t \in [0, T]$, và $P(t) = Y(t) X(t)^{-1}$ là nghiệm của @eq:lqrg-riccati.
:::

::: proof
Cho $P$ là nghiệm trong @thm:lqrg-finite, và cho $\Phi$ là nghiệm của $\Phi' = (A - B R^{-1} B^{\mathsf T} P) \Phi$ trên $[0, T]$ với $\Phi(T) = I$. Theo @prop:fbck-linear, $\Phi(t)$ là ma trận nghiệm chính từ thời điểm $T$ tới thời điểm $t$, và nó khả nghịch. Đặt $\Psi = P \Phi$. Theo @eq:lqrg-riccati,
$$ \Psi' = P' \Phi + P \Phi' = -(A^{\mathsf T} P + Q) \Phi + P B R^{-1} B^{\mathsf T} P \Phi + P (A - B R^{-1} B^{\mathsf T} P) \Phi - P A \Phi , $$
và các số hạng chứa $B$ và chứa $PA$ triệt tiêu nhau, nên $\Psi' = -Q \Phi - A^{\mathsf T} \Psi$. Ngoài ra $\Phi' = A \Phi - B R^{-1} B^{\mathsf T} \Psi$, $\Phi(T) = I$ và $\Psi(T) = S$. Vậy $(\Phi, \Psi)$ là nghiệm của @eq:lqrg-linear. Một hệ tuyến tính với hệ số liên tục chỉ có một nghiệm với các giá trị cho trước tại $T$, nên $X = \Phi$ và $Y = \Psi$. Do đó $X(t)$ khả nghịch và $Y X^{-1} = P$.
:::

Chiều ngược lại là một phép tính trực tiếp: trên mỗi khoảng mà $X(t)$ khả nghịch, $Y X^{-1}$ là nghiệm của @eq:lqrg-riccati, không cần điều kiện nào về dấu của $Q$ và $S$. Với $x' = u$, $Q = -1$ và $S = 0$, hệ @eq:lqrg-linear là $X' = -Y$, $Y' = X$, và hệ này cho các hàm ở phần mở đầu. Nghiệm của phương trình Riccati tồn tại khi và chỉ khi $X$ chưa có không điểm, tức là khi $T - t < \pi/2$.

## Ma trận Hamilton

Với dữ liệu hằng, @eq:lqrg-linear là $Z' = H Z$ với $Z = \begin{bmatrix} X \\ Y \end{bmatrix}$ và một ma trận hằng $H$ cỡ $2n$. Ma trận này có một tính đối xứng đặc biệt. Đặt
$$ J = \begin{bmatrix} 0 & I \\ -I & 0 \end{bmatrix} \in \mathbb{R}^{2n \times 2n} , \qquad J^{\mathsf T} = J^{-1} = -J . $$

::: definition def:lqrg-hamiltonian-matrix (Ma trận Hamilton) {lean="none: Mathlib có nhóm symplectic nhưng chưa có các ma trận Hamilton"}
Một ma trận $H \in \mathbb{R}^{2n \times 2n}$ là một **ma trận Hamilton** nếu $J H$ đối xứng. Với $A$, $B$, $Q$ và $R$ là hằng như trong @thm:lqrg-finite, ma trận Hamilton của bài toán là
$$ H = \begin{bmatrix} A & -B R^{-1} B^{\mathsf T} \\ -Q & -A^{\mathsf T} \end{bmatrix} . $$ {#eq:lqrg-hamiltonian}
:::

Với @eq:lqrg-hamiltonian, $J H$ có các khối $-Q$, $-A^{\mathsf T}$ ở hàng thứ nhất và $-A$, $B R^{-1} B^{\mathsf T}$ ở hàng thứ hai, và nó đối xứng. Tổng quát, một ma trận $\begin{bmatrix} A & G \\ -Q & -A^{\mathsf T} \end{bmatrix}$ là ma trận Hamilton khi và chỉ khi $G$ và $Q$ đối xứng.

::: proposition prop:lqrg-pairs (Các trị riêng của một ma trận Hamilton) {lean="none: Mathlib chưa có các ma trận Hamilton"}
Cho $H \in \mathbb{R}^{2n \times 2n}$ là một ma trận Hamilton. Khi đó $H$ đồng dạng với $-H^{\mathsf T}$, và $\det(sI - H) = \det(-sI - H)$ với mọi $s \in \mathbb{C}$. Vậy nếu $\lambda$ là một trị riêng của $H$ thì $-\lambda$, $\bar\lambda$ và $-\bar\lambda$ cũng là trị riêng của $H$, và $\lambda$ và $-\lambda$ có cùng bội đại số.
:::

::: proof
Vì $J H$ đối xứng nên $J H = (J H)^{\mathsf T} = H^{\mathsf T} J^{\mathsf T} = -H^{\mathsf T} J$. Vậy $H = J^{-1} (-H^{\mathsf T}) J$. Các ma trận đồng dạng có cùng đa thức đặc trưng, và một ma trận với ma trận chuyển vị của nó cũng vậy. Do đó
$$ \det(sI - H) = \det(sI + H^{\mathsf T}) = \det(sI + H) = \det(-sI - H) , $$
trong đó bước cuối nhân mỗi hàng trong $2n$ hàng với $-1$. Vậy $\chi_H(s) = \chi_H(-s)$, và một nghiệm $\lambda$ bội $k$ cho nghiệm $-\lambda$ bội $k$. Đa thức có hệ số thực, nên $\bar\lambda$ cũng là một nghiệm.
:::

::: example ex:lqrg-double-hamiltonian (Bộ tích phân kép)
Với @eq:lqrg-double, $Q = \operatorname{diag}(1, 0)$ và $R = \rho$, cho $H z = s z$ với $z = (x_1, x_2, y_1, y_2) \ne 0$. Bốn hàng của @eq:lqrg-hamiltonian cho
$$ x_2 = s x_1 , \qquad -\rho^{-1} y_2 = s x_2 , \qquad -x_1 = s y_1 , \qquad -y_1 = s y_2 . $$
Vậy $y_2 = -\rho s^2 x_1$, $y_1 = \rho s^3 x_1$ và $-x_1 = \rho s^4 x_1$. Nếu $x_1 = 0$ thì mọi phần tử đều bằng $0$. Vậy $s$ là một trị riêng khi và chỉ khi $\rho s^4 + 1 = 0$, và $\chi_H(s) = s^4 + 1/\rho$. Bốn nghiệm $\rho^{-1/4} (\pm 1 \pm i) / \sqrt2$ nằm trên các đường chéo của mặt phẳng, thành từng cặp $\lambda, -\lambda$ như @prop:lqrg-pairs nói.
:::

Hai nghiệm có phần thực âm sẽ trở lại trong @sec:lqrg-subspace với vai trò các nghiệm của vòng kín tối ưu.

## Khi khối thứ nhất trở nên suy biến

@prop:lqrg-linear dùng @thm:lqrg-finite, nên nó cần $Q \succeq 0$ và $S \succeq 0$. Hệ tuyến tính @eq:lqrg-linear có nghiệm trên $[0, T]$ với mọi dữ liệu, nhưng khối thứ nhất của nó có thể trở nên suy biến. Với $x' = u$, $Q = -1$ và $S = 0$, khối $X(t) = \cos(T - t)$ bằng $0$ tại $T - t = \pi/2$. Điều tương tự xảy ra với $Q = 0$ và một chi phí cuối không xác định dấu: với $x' = u$, $R = 1$ và $S = -1$, hệ là $X' = -Y$, $Y' = 0$, nên $Y = -1$ và $X(t) = 1 - (T - t)$. Khi đó $p = Y / X = -1/(1 - T + t)$ bùng nổ tại $T - t = 1$.

::: check chk:lqrg-hamiltonian
1. Với $n = 1$ và các hằng số $a$, $b$, $q$, $r$, hãy viết $H$ và tìm các trị riêng của nó.
2. Ma trận $\begin{bmatrix} 1 & 2 \\ 3 & -1 \end{bmatrix}$ có phải là một ma trận Hamilton không?
3. Trong @prop:lqrg-linear, vì sao nghiệm của @eq:lqrg-linear là duy nhất?
:::
