---
title: Bài tập
source: content/G4-manifolds/05-vector-fields-flows/exercises.md
source_hash: "16178d60"
translator: agent
reviewed_by: ""
---

::: exercise exr:vff-saddle {level=1}
Cho $X = x \, \partial/\partial x - y \, \partial/\partial y$ trên $\mathbb{R}^2$. Tìm đường cong tích phân qua mỗi điểm $(x_0, y_0)$, và dòng $\theta_t$. Kiểm tra luật nhóm, và chứng minh rằng mỗi đường cong nằm trên một hyperbol $xy = c$ hoặc trên một trục tọa độ. Có bao nhiêu đường cong tích phân nằm trên hai trục? $X$ có đầy đủ không?
:::

::: exercise exr:vff-circle-sine {level=1}
Trên $S^1$, với góc $\theta$, cho $X = \sin\theta \, \partial_\theta$, trong đó $\partial_\theta$ là trường quay của @ex:vff-circle.

1. Viết $X$ như một trường của $\mathbb{R}^2$ dọc theo $S^1$, và tìm các không điểm của nó.
2. Chứng minh rằng đường cong tích phân qua góc $\theta_0 \in (0, \pi)$ thỏa mãn $\tan(\theta/2) = e^t \tan(\theta_0/2)$.
3. Đường cong này đi về đâu khi $t \to \infty$ và khi $t \to -\infty$? $X$ có đầy đủ không?
:::

::: exercise exr:vff-plane-brackets {level=1}
Tính các móc sau trên $\mathbb{R}^2$ bằng @eq:vff-bracket-coordinates.

1. $[x \, \partial/\partial y - y \, \partial/\partial x, \ x \, \partial/\partial x + y \, \partial/\partial y]$. Kết quả nói gì về các phép quay và các phép co giãn?
2. $[\partial/\partial x, \ x^2 \, \partial/\partial y]$ và $[x \, \partial/\partial x, \ x^2 \, \partial/\partial y]$.
:::

::: exercise exr:vff-linear-pushforward {level=1}
Cho $A$ và $B$ là các ma trận thực $n \times n$ với $A$ khả nghịch, và cho $X(\mathbf{x}) = B\mathbf{x}$ trên $\mathbb{R}^n$. Chứng minh rằng $A_*X$ là trường $\mathbf{x} \mapsto ABA^{-1}\mathbf{x}$. Với $A = \operatorname{diag}(2, 1)$ và trường quay $X = -y \, \partial/\partial x + x \, \partial/\partial y$, tìm $A_*X$ và các đường cong của $A_*X$.
:::

::: exercise exr:vff-stereographic-coordinate {level=2}
Cho $\varphi_N$ và $\varphi_S$ là các bản đồ chiếu nổi của $S^2$, với $\varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \mathbf{u}/\lVert \mathbf{u} \rVert^2$. Viết $\mathbf{u} = (u^1, u^2)$ cho các tọa độ của $\varphi_N$ và $\mathbf{w} = (w^1, w^2)$ cho các tọa độ của $\varphi_S$.

1. Chứng minh rằng trên phần giao của hai bản đồ
$$ \frac{\partial}{\partial u^1} = \big( (w^2)^2 - (w^1)^2 \big) \frac{\partial}{\partial w^1} - 2 w^1 w^2 \, \frac{\partial}{\partial w^2} . $$
2. Suy ra $\partial/\partial u^1$ mở rộng thành một trường vectơ trơn trên $S^2$ có đúng một không điểm. Không điểm đó ở đâu?
:::

::: exercise exr:vff-bracket-derivation {level=2}
Cho $X$ và $Y$ là các trường trơn trên $M$, và cho $f, g \in C^\infty(M)$. Chứng minh rằng $[X, Y](fg) = f \, [X, Y]g + g \, [X, Y]f$. Sau đó chứng minh bằng một ví dụ trên $\mathbb{R}$ rằng riêng toán tử $f \mapsto X(Yf)$ không tuân theo quy tắc tích này.
:::

::: exercise exr:vff-s3-frame {level=2}
Trên $S^3 \subseteq \mathbb{R}^4$ cho
$$ X_1 = (-x_2, x_1, -x_4, x_3) , \quad X_2 = (-x_3, x_4, x_1, -x_2) , \quad X_3 = (-x_4, -x_3, x_2, x_1) . $$

1. Chứng minh rằng $X_1$, $X_2$ và $X_3$ là các trường trơn trên $S^3$, và tại mỗi điểm $p$ chúng là một cơ sở trực chuẩn của $T_pS^3$.
2. Với các ma trận $A$ và $B$, chứng minh rằng các trường tuyến tính $A\mathbf{x}$ và $B\mathbf{x}$ có móc $[A\mathbf{x}, B\mathbf{x}] = (BA - AB)\mathbf{x}$.
3. Tính $[X_1, X_2]$, $[X_2, X_3]$ và $[X_3, X_1]$.
:::

::: exercise exr:vff-linear-growth {level=2}
Cho $X$ là một trường trơn trên $\mathbb{R}^n$ với $\lVert X(\mathbf{x}) \rVert \le C(1 + \lVert \mathbf{x} \rVert)$ với một hằng số $C$. Chứng minh rằng $X$ đầy đủ. Dùng @prop:vff-escape, và chặn $1 + \lVert \gamma(t) \rVert$ bởi $(1 + \lVert \gamma(0) \rVert) e^{Ct}$ với $t \ge 0$.
:::

::: exercise exr:vff-reparametrize {level=2}
Cho $X$ là một trường trơn trên $\mathbb{R}^n$, và cho $f$ là một hàm trơn với $f > 0$.

1. Cho $\gamma \colon J \to \mathbb{R}^n$ là một đường cong tích phân của $fX$ với $0 \in J$. Đặt $\tau(s) = \int_0^s f(\gamma(r)) \, dr$. Chứng minh rằng $\tau$ là một vi phôi từ $J$ lên một khoảng $J'$, và $\beta = \gamma \circ \tau^{-1}$ là một đường cong tích phân của $X$.
2. Chứng minh rằng $X / \sqrt{1 + \lVert X \rVert^2}$ đầy đủ.

Vậy mỗi trường trên $\mathbb{R}^n$ có cùng các đường cong với một trường đầy đủ, chỉ khác tốc độ.
:::

::: exercise exr:vff-cube {level=2}
Cho $F \colon \mathbb{R} \to \mathbb{R}$, $F(x) = x^3$. Chứng minh rằng $d/dx$ không liên hệ $F$ với trường trơn nào trên $\mathbb{R}$. Chứng minh rằng $x \, d/dx$ liên hệ $F$ với $3y \, d/dy$, và kiểm tra mục 2 của @prop:vff-related-flows với hai dòng.
:::

::: exercise exr:vff-projective {level=2}
Cho $X_0 = d/dx$, $X_1 = x \, d/dx$ và $X_2 = x^2 \, d/dx$ trên $\mathbb{R}$.

1. Chứng minh rằng $[f \, d/dx, \ g \, d/dx] = (fg' - gf') \, d/dx$, và tính ba móc $[X_i, X_j]$ với $i < j$.
2. Tìm các dòng của $X_0$, $X_1$ và $X_2$, cùng với miền của dòng của chúng. Chứng minh rằng mỗi ánh xạ $\theta_t$ có dạng $x \mapsto (ax + b)/(cx + d)$.
3. Trường nào trong ba trường là đầy đủ?
:::

::: exercise exr:vff-stereographic-x {level=2}
Cho $L_x = (0, -z, y)$ trên $S^2$, và cho $(u, v)$ là các tọa độ của $\varphi_N(x, y, z) = (x, y)/(1 - z)$.

1. Chứng minh rằng $(\varphi_N)_* L_x = uv \, \partial/\partial u + \frac12 (1 - u^2 + v^2) \, \partial/\partial v$, và tìm các không điểm của nó.
2. Các đường cong của $L_x$ nằm trên các mặt phẳng $x = c$. Dùng @prop:vff-related-flows để chứng minh rằng các đường cong của $(\varphi_N)_* L_x$ nằm trên đường thẳng $u = 0$ và trên các đường tròn $(u - 1/c)^2 + v^2 = 1/c^2 - 1$ với $0 < |c| < 1$.
3. Kiểm tra trực tiếp rằng trường tiếp xúc với các đường tròn này.
:::

::: exercise exr:vff-kronecker-period {level=2}
Cho $\gamma$ là đường cong @eq:vff-kronecker.

1. Cho $\alpha = a/b$ với các số nguyên $a$ và $b > 0$ không có ước chung. Chứng minh rằng số $T > 0$ nhỏ nhất với $\gamma(t + T) = \gamma(t)$ là $2\pi b$. Đường cong đi bao nhiêu vòng theo góc $u$ và theo góc $v$ trước khi khép lại?
2. Cho $\alpha$ vô tỉ. Chứng minh rằng không có $T \ne 0$ nào với $\gamma(t + T) = \gamma(t)$.
:::

::: exercise exr:vff-rotation-derivative {level=2}
Kiểm tra @eq:vff-lie-derivative với $X = L_z$ và $Y = L_x$ trên $S^2$. Dòng của $L_z$ là $R_t$ của @ex:vff-sphere-flow, và $R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b}$ với mỗi phép quay $R$. Chứng minh rằng vectơ của @eq:vff-lie-derivative tại $p$ là $(R_{-t}\mathbf{e}_1) \times p$, và so sánh đạo hàm của nó tại $t = 0$ với @eq:vff-rotation-brackets.
:::

::: exercise exr:vff-commuting-local {level=3}
Cho $X$ và $Y$ là các trường trơn trên $M$, không nhất thiết đầy đủ, với các dòng $\theta$ và $\psi$. Giả sử $[X, Y] = 0$ trên một lân cận $W$ của $p$. Chứng minh rằng có một $\varepsilon > 0$ và một tập mở $U \ni p$ sao cho $\theta_t \circ \psi_s(q)$ và $\psi_s \circ \theta_t(q)$ xác định và bằng nhau với $q \in U$ và $|s|, |t| < \varepsilon$.
:::

::: exercise exr:vff-two-parameter {level=3}
Cho $X$ và $Y$ là các trường trơn trên $M$ với các dòng $\theta$ và $\psi$, và cho $p \in M$. Với $s$ và $t$ nhỏ, đặt $c(s, t) = \psi_{-s} \circ \theta_{-t} \circ \psi_s \circ \theta_t(p)$. Chứng minh rằng trong một bản đồ tại $p$
$$ \hat{c}(s, t) = \hat{p} + st \, [X, Y]^\wedge(\hat{p}) + O\big( (|s| + |t|)^3 \big) . $$
Dùng $c(s, 0) = c(0, t) = p$ và @eq:vff-gap.
:::

::: exercise exr:vff-linear-part {level=3}
Cho $X$ là một trường trơn trên $M$ với $X_p = 0$. Cho $\hat{X}$ và $\tilde{X}$ là các biểu diễn địa phương của nó trong hai bản đồ tại $p$, với ánh xạ chuyển $\tau$.

1. Chứng minh rằng $\tilde{X}(\tau(\mathbf{x})) = D\tau(\mathbf{x}) \, \hat{X}(\mathbf{x})$.
2. Chứng minh rằng $D\tilde{X}(\tau(\hat{p})) = D\tau(\hat{p}) \, D\hat{X}(\hat{p}) \, D\tau(\hat{p})^{-1}$. Tại sao điều này cần $X_p = 0$?
3. Cho $X = d/dx$ trên $\mathbb{R}$, với bản đồ thứ hai $y = e^x$. Tìm $\tilde{X}$, và chứng minh rằng công thức của mục 2 sai tại mọi điểm.
:::

::: exercise exr:vff-lie {level=4 source=lie1888}
Đọc các chương đầu của tập một bộ *Theorie der Transformationsgruppen* của Lie và Engel [@lie1888]. Lie viết một phép biến đổi vô cùng bé như thế nào, và nó liên hệ thế nào với một nhóm một tham số các phép biến đổi? Ông lập tổ hợp nào của hai phép biến đổi vô cùng bé $Xf$ và $Yf$, và tại sao tổ hợp đó lại là một phép biến đổi vô cùng bé? Ông đưa ra điều kiện nào trên các tổ hợp này để $r$ phép biến đổi vô cùng bé sinh ra một nhóm?
:::

::: exercise exr:vff-jacobi {level=4 source=jacobi1862}
Đọc các mục mở đầu của *Nova methodus* của Jacobi [@jacobi1862], được Clebsch công bố sau khi Jacobi mất. Jacobi muốn giải bài toán nào về phương trình đạo hàm riêng? Ông lập tổ hợp nào của hai toán tử tuyến tính cấp một $A(f)$ và $B(f)$, và tại sao tổ hợp đó không chứa đạo hàm cấp hai nào của $f$? Ông chứng minh đồng nhất thức nào giữa ba móc, và nó liên hệ thế nào với @eq:vff-jacobi?
:::

::: exercise exr:vff-compute {level=2 compute=true}
Gói `examples/G4/flow` có `Flow`, `Hopf`, `Rotation` và `Gap`.

1. Chạy `Flow` cho trường `Hopf` từ $(\frac12, \frac12, \frac12, \frac12)$ tới $t = 2$ với $n = 10$, $20$ và $40$ bước, và so sánh với đường cong chính xác $t \mapsto e^{it}z$. Sai số giảm theo hệ số nào khi $n$ tăng gấp đôi? Điều này nói gì về phương pháp?
2. Cho $\mathbf{q} = (0.3, -0.5, 0.7)$. Tính $\lVert \texttt{Gap}(L_x, L_y, \mathbf{q}, t, 50) \rVert / t^2$ với $t = 0.2, 0.1, \dots, 0.00625$. Giá trị này tiến tới số nào, và nhanh đến mức nào? Độ lệch chia cho $t^2$ tiến tới vectơ nào?
:::

::: exercise exr:vff-lean {level=2 lean=true}
Trong Mathlib, `VectorField.lieBracket 𝕜 V W x` là móc của hai trường vectơ trên một không gian định chuẩn, cho dưới dạng các ánh xạ $V, W \colon E \to E$. Nó bằng $DW(x) \, V(x) - DV(x) \, W(x)$, như trong @prop:vff-bracket-coordinates. Chứng minh rằng móc phản đối xứng, tức là mục 1 của @thm:vff-bracket-jacobi.

```lean
example (V W : ℝ × ℝ → ℝ × ℝ) (x : ℝ × ℝ) :
    VectorField.lieBracket ℝ V W x = - VectorField.lieBracket ℝ W V x := by
  sorry
```
:::

::: lean exr:vff-lean
:::
