---
title: Lời giải
source: content/A17-matrix-analysis/02-weyl-inequalities/solutions.md
source_hash: "5c0fcf39"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wmin-opening
1. Với $\theta = \pi/4$ ta có $\cos 2\theta = 0$, nên các trị riêng là $(3 + \sqrt{5})/2 \approx 2.618$ và $(3 - \sqrt{5})/2 \approx 0.382$. Giá trị $\lambda_1(A + B) = 5/2$ đòi hỏi $\sqrt{5 + 4\cos 2\theta} = 2$, tức là $\cos 2\theta = -1/4$. Góc này tồn tại, vì $-1/4$ nằm trong $[-1, 1]$.
2. Viết $B = 2uu^*$ với một vectơ đơn vị $u = (u_1, u_2)$, và đặt $t = |u_2|^2$. Khi đó $\operatorname{tr}(A + B) = 8$ và $\det(A + B) = (7 - 2t)(1 + 2t) - 4t(1 - t) = 7 + 8t$. Vậy $\lambda_1(A + B) = 4 + \sqrt{9 - 8t}$. Khi $t$ chạy trên $[0, 1]$, giá trị này nhận mọi giá trị trong $[5, 7]$.
3. Theo @lem:wmin-meet, $\dim(S \cap T) \ge 3 + 4 - 5 = 2$. Giá trị $2$ xảy ra với $S = \operatorname{span}(e_1, e_2, e_3)$ và $T = \operatorname{span}(e_1, e_2, e_4, e_5)$.
:::

::: answer chk:wmin-ky-fan
1. $U = (e_1, e_2)$ cho $\operatorname{tr}(U^*AU) = 3 + 1 = 4$. $U = (e_1, e_3)$ cho $3 - 2 = 1$.
2. Tổng của $k$ phần tử chéo lớn nhất không quá $\lambda_1(A) + \dots + \lambda_k(A)$. Vậy $\lambda_1(A) \ge 4$ và $\lambda_1(A) + \lambda_2(A) \ge 4 + 1 = 5$.
3. Với $k = 1$, hệ quả thành $\lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$. Đây là cận trên của @cor:man-weyl với chỉ số $1$.
:::

::: answer chk:wmin-weyl
1. Đặt $c_i = \lambda_i(A + B)$. Phần 1 cho $c_1 \le 5 + 2 = 7$, $c_2 \le 5 - 1 = 4$ và $c_2 \le 1 + 2 = 3$. Phần 2 cho $c_1 \ge 5 - 1 = 4$, $c_1 \ge 1 + 2 = 3$ và $c_2 \ge 1 - 1 = 0$. Vậy $c_1 \in [4, 7]$ và $c_2 \in [0, 3]$.
2. Phần 1 với $i = k$ và $j = 2$ cho $\lambda_{k + 1}(A + B) \le \lambda_k(A) + \lambda_2(B)$, và $k + 1 \le n$. Một ma trận nửa xác định dương có hạng $1$ có trị riêng $0$ với bội $n - 1$, nên $\lambda_2(B) = 0$.
3. Nếu $B - A$ nửa xác định dương, thì các trị riêng của nó $\ge 0$, nên $\operatorname{tr}(B - A) \ge 0$. Với $A = \operatorname{diag}(1, 0)$ và $B = \operatorname{diag}(0, 2)$ ta có $\operatorname{tr} A = 1 < 2 = \operatorname{tr} B$. Nhưng $B - A = \operatorname{diag}(-1, 2)$ có một trị riêng âm và một trị riêng dương, nên không có $A \preceq B$ và cũng không có $B \preceq A$.
:::

::: answer chk:wmin-interlacing
1. Với $n = 5$ và $m = 3$, @eq:wmin-interlacing thành $\lambda_i \ge \mu_i \ge \lambda_{i + 2}$. Vậy $\mu_1 \in [3, 5]$, $\mu_2 \in [2, 4]$ và $\mu_3 \in [1, 3]$.
2. Không. @thm:wmin-interlacing cho $\mu_2 \le \lambda_2 = 1$, và $2 > 1$.
3. Viết ma trận dưới dạng $\begin{pmatrix} 1 & b \\ b & d \end{pmatrix}$. Vết cho $1 + d = 2$, nên $d = 1$. Định thức cho $1 - b^2 = -3$, nên $b = \pm 2$. Lấy $b = 2$. Ma trận $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ có các trị riêng $3$ và $-1$.
:::

::: answer chk:wmin-rank-one
1. $A + vv^* = \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$ có vết $4$ và định thức $2$, nên các trị riêng của nó là $2 \pm \sqrt{2}$. Dãy bất đẳng thức là $3.414 \ge 2 \ge 0.586 \ge 0$.
2. Không. @eq:wmin-rank-one đòi hỏi $\lambda_2(B) \ge \lambda_2(A) = 2$, và $1 < 2$. Các vết cũng không khớp: $5 + 1 = 6$ sẽ cho $\lVert v \rVert^2 = 0$, nhưng khi đó các trị riêng là $4$ và $2$.
3. Với $n = 1$, hàm là $\varphi(x) = 1 + |v_1|^2/(\alpha_1 - x)$. Nghiệm của nó là $x = \alpha_1 + |v_1|^2$, phần tử duy nhất của ma trận $A + vv^*$ cỡ $1 \times 1$.
:::

::: answer chk:wmin-wielandt
1. Công thức thành
$$ \lambda_2(A) + \lambda_3(A) = \max_{S_1 \subset S_2} \; \min \{ x_1^*Ax_1 + x_2^*Ax_2 : x_1, x_2 \text{ trực chuẩn}, \ x_1 \in S_1, \ x_2 \in S_2 \} , $$
với $\dim S_1 = 2$ và $\dim S_2 = 3$. Vậy $S_2 = \mathbb{C}^3$. Với $A = \operatorname{diag}(3, 1, 0)$, phần đầu của chứng minh lấy $S_1 = \operatorname{span}(e_1, e_2)$ và $S_2 = \mathbb{C}^3$. Trên xích này, giá trị nhỏ nhất là $1 + 0 = 1$, đạt tại $x_1 = e_2$ và $x_2 = e_3$.
2. Cho $L = S_1 = W_2$. Các điều kiện là $\dim(S_1 \cap W_1) = \dim L = 1 \ge 1$, $\dim(S_2 \cap W_1) = 2 \ge 2$ và $\dim(S_2 \cap W_2) = 1 \ge 1$. Không gian $X$ có số chiều $2$, nên $X = \mathbb{C}^2$. Giao của nó với $S_1$ và với $W_2$ là $L$, có số chiều $1$, và giao của nó với $S_2$ và với $W_1$ có số chiều $2$.
3. Tập này được cho bởi các phương trình $x_j^*x_l = \delta_{jl}$ và các điều kiện $x_j \in S_j$. Đây là các phương trình giữa các hàm liên tục của $(x_1, \dots, x_k)$, nên tập này đóng. Nó cũng bị chặn, vì mỗi $x_j$ là một vectơ đơn vị. Vậy hàm liên tục $\sum_j x_j^*Ax_j$ đạt giá trị nhỏ nhất trên tập này.
:::

::: answer chk:wmin-congruence
1. $S^*AS = \begin{pmatrix} 2 & 2 \\ 2 & -1 \end{pmatrix}$, với vết $1$ và định thức $-6$. Vậy các trị riêng của nó là $3$ và $-2$. Tiếp theo, $S^*S = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ có các trị riêng $(3 \pm \sqrt{5})/2$, nên $\sigma_2(S)^2 \approx 0.382$ và $\sigma_1(S)^2 \approx 2.618$. Các tỉ số là $\theta_1 = 3/2$ và $\theta_2 = (-2)/(-3) = 2/3$. Cả hai đều nằm trong $[0.382, 2.618]$.
2. $A^*A = \operatorname{diag}(0, 4)$, nên $\sigma_1(A) = 2$ và $\sigma_2(A) = 0$, và $A$ có hạng $r = 1$. Theo @lem:wmin-jordan-wielandt, $J(A)$ có các trị riêng $2$, $-2$, và $0$ với bội $2 + 2 - 2 = 2$.
3. Ma trận còn lại là $B = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, với $BB^* = \operatorname{diag}(4, 1)$. Vậy $\sigma(B) = (2, 1)$. Với $r = 1$, phần 3 thành $3 \ge 2 \ge 2$ với $i = 1$ và $2 \ge 1 \ge 1$ với $i = 2$.
:::

::: answer chk:wmin-cube
1. Theo @eq:wmin-signed-cube,
$$ A_2 = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} . $$
Mỗi hàng có hai phần tử $\pm 1$, nên mỗi phần tử chéo của $A_2^2$ bằng $2$. Hai hàng khác nhau hoặc không có chung vị trí nào của một phần tử khác không, hoặc có chung hai vị trí. Trong trường hợp thứ hai, các tích là $1$ và $-1$, chẳng hạn $1 \cdot 1 + 1 \cdot (-1) = 0$ với hàng $1$ và hàng $4$. Vậy $A_2^2 = 2I$.
2. $Q_2$ là một chu trình độ dài $4$. Ba đỉnh bất kỳ của nó tạo thành một đường đi, và đỉnh giữa của đường đi có $2$ đỉnh kề trong tập, với $2 \ge \sqrt{2}$. Chẳng hạn, trong tập $00$, $10$, $01$, đỉnh $00$ có $2$ đỉnh kề.
3. Chứng minh chặn mỗi $|x_g|$ bởi $|x_h|$. Điều này đúng với mọi $g$ chỉ khi $|x_h|$ là phần tử lớn nhất. Tại một đỉnh khác, các đỉnh kề có thể mang các phần tử lớn hơn, và cận $d|x_h|$ có thể sai.
:::

## Bài tập

::: solution exr:wmin-weyl-two
Đặt $c_i = \lambda_i(A + B)$. Phần 1 của @thm:wmin-weyl cho $c_1 \le 3 + 2 = 5$, $c_2 \le 3 - 2 = 1$ và $c_2 \le 1 + 2 = 3$. Phần 2 cho $c_1 \ge 3 - 2 = 1$, $c_1 \ge 1 + 2 = 3$ và $c_2 \ge 1 - 2 = -1$. Vậy $c_1 \in [3, 5]$ và $c_2 \in [-1, 1]$. Tổng $\operatorname{diag}(3, 1) + \operatorname{diag}(2, -2) = \operatorname{diag}(5, -1)$ đạt đầu mút trên của $c_1$ và đầu mút dưới của $c_2$. Tổng $\operatorname{diag}(3, 1) + \operatorname{diag}(-2, 2) = \operatorname{diag}(1, 3)$ có $c_1 = 3$ và $c_2 = 1$, là hai đầu mút còn lại.
:::

::: solution exr:wmin-three-corners
Các ma trận con chính với các hàng và cột $\{1, 2\}$ và $\{2, 3\}$ đều là $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, với các trị riêng $3$ và $1$. Ma trận con chính với $\{1, 3\}$ là $2I$, với các trị riêng $2$ và $2$. Với $\lambda(A) \approx (3.414, 2, 0.586)$, @eq:wmin-interlacing với $m = 2$ đòi hỏi $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \lambda_3$. Với hai ma trận con chính đầu, điều này là $3.414 \ge 3 \ge 2 \ge 1 \ge 0.586$. Với ma trận thứ ba, nó là $3.414 \ge 2 \ge 2 \ge 2 \ge 0.586$, với hai đẳng thức.
:::

::: solution exr:wmin-ky-fan-two
Khối $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ có các trị riêng $4$ và $2$, với các vectơ riêng $(1, 1)/\sqrt{2}$ và $(1, -1)/\sqrt{2}$, và phần tử cuối cho trị riêng $1$. Vậy $\lambda_1(A) + \lambda_2(A) = 6$, và theo @thm:wmin-ky-fan, giá trị lớn nhất đạt tại
$$ U = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \\ 0 & 0 \end{pmatrix} . $$
Với $U = (e_1, e_2)$, ma trận $U^*AU$ là khối góc trên trái $2 \times 2$, với vết $3 + 3 = 6$. Lý do: nếu $U^*U = I_k$ và $Q$ là một ma trận unita $k \times k$, thì $\operatorname{tr}((UQ)^*A(UQ)) = \operatorname{tr}(Q^*(U^*AU)Q) = \operatorname{tr}(U^*AU)$. Vậy vết chỉ phụ thuộc vào bao tuyến tính của các cột của $U$. Hai ma trận có cùng bao tuyến tính $\operatorname{span}(e_1, e_2)$, và ma trận thứ hai bằng ma trận thứ nhất nhân với một ma trận unita $2 \times 2$.
:::

::: solution exr:wmin-delete-column
$AA^* = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có các trị riêng $3$ và $1$. Theo @lem:wmin-jordan-wielandt, $\sigma_i(A^*) = \sigma_i(A)$, nên $\sigma(A) = (\sqrt{3}, 1)$, và $\sigma_3(A) = 0$. Ma trận $B$ là $I_2$, với $\sigma(B) = (1, 1)$. Một cột bị xóa, nên $r = 1$, và phần 3 của @thm:wmin-singular đòi hỏi $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + 1}(A)$. Điều này là $\sqrt{3} \ge 1 \ge 1$ với $i = 1$ và $1 \ge 1 \ge 0$ với $i = 2$.
:::

::: solution exr:wmin-trace-unitary
Với các ma trận $X$ cỡ $n \times p$ và $Y$ cỡ $p \times n$, $\operatorname{tr}(XY) = \sum_{i, l} X_{il}Y_{li} = \operatorname{tr}(YX)$. Với $X = U^*$ và $Y = AU$, điều này cho $\operatorname{tr}(U^*AU) = \operatorname{tr}(AUU^*) = \operatorname{tr} A$, vì $UU^* = I$ với một ma trận unita $U$. Trong Lean, cùng hai bước đó chứng minh định lý:

```lean
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.UnitaryGroup
import Mathlib.Basic.Complex.Basic

theorem trace_conj_unitary {n : ℕ} (A U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) :
    (star U * A * U).trace = A.trace := by
  rw [Matrix.trace_mul_cycle, (Matrix.mem_unitaryGroup_iff).mp hU, Matrix.one_mul]
```

Bổ đề `Matrix.trace_mul_cycle` biến vết của $XYZ$ thành vết của $ZXY$, ở đây là $U U^* A$. Bổ đề `Matrix.mem_unitaryGroup_iff` nói rằng $U U^* = 1$ với $U$ trong nhóm unita.
:::

::: solution exr:wmin-weyl-equality-top
Phần 3 của @thm:wmin-weyl với $i = j = 1$ nói rằng đẳng thức xảy ra khi và chỉ khi có một vectơ đơn vị $x$ thỏa $Ax = \lambda_1(A)x$, $Bx = \lambda_1(B)x$ và $(A + B)x = \lambda_1(A + B)x$. Một vectơ $x$ như vậy là một vectơ riêng đơn vị chung ứng với các trị riêng lớn nhất. Ngược lại, cho $x$ là một vectơ riêng chung như vậy. Khi đó $(A + B)x = (\lambda_1(A) + \lambda_1(B))x$, nên $\lambda_1(A + B) \ge \lambda_1(A) + \lambda_1(B)$, và phần 1 cho bất đẳng thức kia.

Trong $H_3$, lấy $A = (2) \oplus \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $B = (2) \oplus \operatorname{diag}(1, 0)$. Cả hai có trị riêng lớn nhất $2$ với vectơ riêng $e_1$. Tổng $A + B = (4) \oplus \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ có $\lambda_1 = 4 = 2 + 2$, vì khối thứ hai có các trị riêng $(1 \pm \sqrt{5})/2$. Các khối $2 \times 2$ không giao hoán: tích của chúng theo hai thứ tự là $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Vậy $AB \ne BA$.

Trong $H_2$, cho $x$ là một vectơ riêng đơn vị chung, và cho $y$ là một vectơ đơn vị trực giao với $x$. Với một ma trận Hermite $A$ thỏa $Ax = ax$, ta có $x^*Ay = (Ax)^*y = a x^*y = 0$, nên $Ay$ là một bội của $y$. Vậy $y$ là một vectơ riêng của $A$ và của $B$. Trong cơ sở $x, y$, cả hai ma trận đều là ma trận chéo, và vì vậy chúng giao hoán.
:::

::: solution exr:wmin-smallest-sum
Các trị riêng của $-A$ là $\lambda_i(-A) = -\lambda_{n - i + 1}(A)$. @thm:wmin-ky-fan cho $-A$ cho
$$ -\big(\lambda_{n - k + 1}(A) + \dots + \lambda_n(A)\big) = \max_U \operatorname{tr}(U^*(-A)U) = -\min_U \operatorname{tr}(U^*AU) , $$
trên các $U$ với $U^*U = I_k$. Đây là khẳng định thứ nhất. Gọi tổng này là $s(A)$. Với mỗi $U$, ánh xạ $A \mapsto \operatorname{tr}(U^*AU)$ là tuyến tính. Vậy với $0 \le t \le 1$,
$$ \operatorname{tr}\big(U^*(tA + (1 - t)B)U\big) = t \operatorname{tr}(U^*AU) + (1 - t)\operatorname{tr}(U^*BU) \ge t s(A) + (1 - t)s(B) . $$
Giá trị nhỏ nhất của vế trái trên các $U$ là $s(tA + (1 - t)B)$, nên $s$ là hàm lõm.
:::

::: solution exr:wmin-lambda2-not-convex
Với $0 \le t \le 1$, @cor:wmin-fan-sum với $k = 1$ cho $\lambda_1(tA + (1 - t)B) \le \lambda_1(tA) + \lambda_1((1 - t)B) = t\lambda_1(A) + (1 - t)\lambda_1(B)$. Ở đây $\lambda_1(cA) = c\lambda_1(A)$ với $c \ge 0$. Vậy $\lambda_1$ là hàm lồi.

Lấy $A = \operatorname{diag}(1, 0, 0)$ và $B = \operatorname{diag}(0, 1, 0)$. Khi đó $\lambda_2(A) = \lambda_2(B) = 0$, và trung điểm $\operatorname{diag}(1/2, 1/2, 0)$ có $\lambda_2 = 1/2 > 0$. Vậy $\lambda_2$ không lồi. Lấy $A = \operatorname{diag}(1, 1, 0)$ và $B = \operatorname{diag}(0, 1, 1)$. Khi đó $\lambda_2(A) = \lambda_2(B) = 1$, và trung điểm $\operatorname{diag}(1/2, 1, 1/2)$ có $\lambda_2 = 1/2 < 1$. Vậy $\lambda_2$ không lõm.
:::

::: solution exr:wmin-independent-set
Ma trận kề $M$ là ma trận đối xứng thực, nên nó thuộc $H_n$. Các hàng và cột của tập độc lập cho một ma trận con chính $a \times a$ bằng không. Nó là ma trận nén $V^*MV$ với ma trận $V$ gồm các vectơ cơ sở chuẩn của tập đó. @thm:wmin-interlacing với $m = a$ cho $\lambda_i(M) \ge 0 \ge \lambda_{i + n - a}(M)$ với $i = 1, \dots, a$. Vậy $\lambda_1(M), \dots, \lambda_a(M)$ đều $\ge 0$, và $\lambda_{n - a + 1}(M), \dots, \lambda_n(M)$ đều $\le 0$.
:::

::: solution exr:wmin-singular-perturb
Viết $A = B + (A - B)$. Phần 1 của @thm:wmin-singular với $j = 1$ cho $\sigma_i(A) \le \sigma_i(B) + \sigma_1(A - B)$. Theo @eq:wmin-sigma-bounds, $\sigma_1(A - B) = \lVert A - B \rVert$. Vậy $\sigma_i(A) - \sigma_i(B) \le \lVert A - B \rVert$. Cùng bước đó, với $A$ và $B$ đổi chỗ cho nhau, cho $\sigma_i(B) - \sigma_i(A) \le \lVert B - A \rVert = \lVert A - B \rVert$.
:::

::: solution exr:wmin-rank-r
Một ma trận Hermite có hạng $r$ có đúng $r$ trị riêng khác $0$. Vậy $-B$ có nhiều nhất $r$ trị riêng dương, và $\lambda_{r + 1}(-B) \le 0$. Tương tự, $\lambda_{r + 1}(B) \le 0$. Cho $1 \le i \le n - r$. Viết $A = (A + B) + (-B)$. Phần 1 của @thm:wmin-weyl với các chỉ số $i$ và $j = r + 1$, trong đó $i + j - 1 = i + r \le n$, cho
$$ \lambda_{i + r}(A) \le \lambda_i(A + B) + \lambda_{r + 1}(-B) \le \lambda_i(A + B) . $$
Phần 1 cho $A + B$ với cùng các chỉ số cho $\lambda_{i + r}(A + B) \le \lambda_i(A) + \lambda_{r + 1}(B) \le \lambda_i(A)$.
:::

::: solution exr:wmin-inertia-sum
Đặt $p = \pi(A)$ và $q = \pi(B)$. Nếu $p + q \ge n$, không có gì phải chứng minh. Trường hợp còn lại, phần 1 của @thm:wmin-weyl với $i = p + 1$ và $j = q + 1$, trong đó $i + j - 1 = p + q + 1 \le n$, cho
$$ \lambda_{p + q + 1}(A + B) \le \lambda_{p + 1}(A) + \lambda_{q + 1}(B) \le 0 . $$
Vậy nhiều nhất $p + q$ trị riêng của $A + B$ là dương. Với $A = \operatorname{diag}(1, -1)$ và $B = \operatorname{diag}(-1, 1)$, ta có $\pi(A) = \pi(B) = 1$, và $A + B = 0$ có $\pi(A + B) = 0 < 2$.
:::

::: solution exr:wmin-secular-data
Hai dãy đan xen: $4 \ge 3 \ge 2 \ge 1 \ge 1/2 \ge 0$. Với $f(x) = (x - 4)(x - 2)(x - 1/2)$ và $g(x) = (x - 3)(x - 1)x$, @eq:wmin-rank-one-weights cho $v_i^2 = -f(\alpha_i)/g'(\alpha_i)$:
$$ \begin{aligned} v_1^2 &= -\frac{(-1)(1)(5/2)}{(2)(3)} = \frac{5}{12} , \qquad v_2^2 = -\frac{(-3)(-1)(1/2)}{(-2)(1)} = \frac{3}{4} , \\ v_3^2 &= -\frac{(-4)(-2)(-1/2)}{(-3)(-1)} = \frac{4}{3} . \end{aligned} $$
Vậy $v = (\sqrt{5/12}, \sqrt{3}/2, 2/\sqrt{3})$ là một đáp số, và mỗi cách đổi dấu các phần tử của nó cho một đáp số khác. Tổng là $5/12 + 9/12 + 16/12 = 5/2$. Các vết cho cùng kết quả: $(4 + 2 + 1/2) - (3 + 1 + 0) = 5/2$.
:::

::: solution exr:wmin-det-max
Cho $U^*U = I_k$ và $B = U^*AU$. Với $y \ne 0$ ta có $Uy \ne 0$ và $y^*By = (Uy)^*A(Uy) > 0$, nên $B$ xác định dương. Theo @thm:wmin-interlacing, các trị riêng $\gamma_1 \ge \dots \ge \gamma_k$ của nó thỏa $0 < \gamma_i \le \lambda_i(A)$. Vậy
$$ \det(U^*AU) = \gamma_1 \cdots \gamma_k \le \lambda_1(A) \cdots \lambda_k(A) , $$
vì đây là một tích các số dương và mỗi số đều tăng lên. Với $U = (u_1, \dots, u_k)$, gồm $k$ vectơ đầu của một cơ sở riêng, $U^*AU = \operatorname{diag}(\lambda_1(A), \dots, \lambda_k(A))$, và đẳng thức xảy ra.
:::

::: solution exr:wmin-ostrowski-tight
Đặt $D = \operatorname{diag}(s_1, s_2)$. Khi đó $S^*S = DR^{\mathsf T}RD = D^2$, nên $\sigma_1(S) = s_1$ và $\sigma_2(S) = s_2$. Tiếp theo, $A = e_1e_1^{\mathsf T}$, nên $S^*AS = ww^{\mathsf T}$ với
$$ w = DR^{\mathsf T}e_1 = (s_1 \cos\phi, \ -s_2 \sin\phi) . $$
Ma trận này có các trị riêng $\lVert w \rVert^2$ và $0$. Với $\lambda_1(A) = 1$,
$$ \theta_1 = \lambda_1(S^*AS) = s_1^2 \cos^2\phi + s_2^2 \sin^2\phi . $$
Đây là một hàm liên tục của $\phi$, có giá trị $s_1^2$ tại $\phi = 0$ và $s_2^2$ tại $\phi = \pi/2$. Theo định lý giá trị trung gian, nó nhận mọi giá trị trong $[s_2^2, s_1^2]$. Vậy mỗi số mà @thm:wmin-ostrowski cho phép đối với $\theta_1$ đều xảy ra, kể cả hai đầu mút.
:::

::: solution exr:wmin-converse-compression
Bước 1. Với $i \le m$, $\nu_i \ge \lambda_{i + 1}$ theo định nghĩa, và $\nu_i \le \lambda_i$ vì $\mu_i \le \lambda_i$ và $\lambda_{i + 1} \le \lambda_i$. Với $m < i \le n - 1$, $\nu_i = \lambda_{i + 1}$. Vậy $\lambda_i \ge \nu_i \ge \lambda_{i + 1}$ với mỗi $i$, và đây là dãy bất đẳng thức của @thm:wmin-inverse-interlacing. Tiếp theo, $\nu_i \ge \mu_i$ với $i \le m$ theo định nghĩa. Đặt $l = i + n - 1 - m$. Nếu $l > m$, thì $\nu_l = \lambda_{i + n - m} \le \mu_i$. Nếu $l \le m$, thì $\nu_l = \max(\mu_l, \lambda_{i + n - m})$, và cả hai số đều không quá $\mu_i$, vì $l \ge i$. Vậy $\nu_l \le \mu_i$.

Bước 2. Ta dùng quy nạp theo $n - m$. Với $n = m$, giả thiết buộc $\mu = \lambda$, và $\operatorname{diag}(\lambda_1, \dots, \lambda_n)$ là một nghiệm của bài toán. Cho $n > m$. Theo bước 1, dãy $\nu$ có độ dài $n - 1$ và dãy $\mu$ thỏa giả thiết với $n - 1$ thay cho $n$. Theo giả thiết quy nạp, có một ma trận đối xứng thực $C$ cỡ $(n - 1) \times (n - 1)$ có các trị riêng $\nu_i$ mà khối góc trên trái $m \times m$ của nó có các trị riêng $\mu_i$. Theo @thm:wmin-inverse-interlacing, có một ma trận đối xứng thực $A_1$ cỡ $n \times n$ có các trị riêng $\lambda_i$ mà khối góc trên trái $C_1$ cỡ $(n - 1) \times (n - 1)$ của nó có các trị riêng $\nu_i$.

Hai ma trận $C$ và $C_1$ là các ma trận đối xứng thực có cùng các trị riêng. Theo định lý phổ, $C = Q\Lambda Q^{\mathsf T}$ và $C_1 = Q_1 \Lambda Q_1^{\mathsf T}$ với các ma trận trực giao $Q$, $Q_1$ và $\Lambda = \operatorname{diag}(\nu_1, \dots, \nu_{n - 1})$. Vậy $W = Q_1Q^{\mathsf T}$ là ma trận trực giao, và $W^{\mathsf T}C_1W = C$. Đặt $\widetilde{W} = W \oplus (1)$ và $A = \widetilde{W}^{\mathsf T}A_1\widetilde{W}$. Ma trận này đối xứng thực và có các trị riêng của $A_1$, tức là các $\lambda_i$. Khối góc trên trái $(n - 1) \times (n - 1)$ của nó là $W^{\mathsf T}C_1W = C$. Vậy khối góc trên trái $m \times m$ của $A$ là khối góc đó của $C$, với các trị riêng $\mu_i$.
:::
