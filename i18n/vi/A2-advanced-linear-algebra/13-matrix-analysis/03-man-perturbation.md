---
title: Nhiễu của hệ tuyến tính
source: content/A2-advanced-linear-algebra/13-matrix-analysis/03-man-perturbation.md
source_hash: "47744fff"
translator: agent
reviewed_by: ""
---

Máy tính lưu $A$ và $b$ với sai số tương đối gần $10^{-16}$ và làm tròn ở mỗi bước. Vậy nghiệm tính được của $Ax = b$, trong trường hợp tốt nhất, là nghiệm đúng của một hệ gần đó. Mục này trả lời hai câu hỏi. Nghiệm của một hệ gần đó cách $x$ bao xa? Và hệ mà một $y$ cho trước giải đúng thì gần đến đâu? A1 chỉ chặn ảnh hưởng của một thay đổi trong $b$, trong @eq:condition-bound. Ở đây $A$ cũng thay đổi, và chuẩn có thể là chuẩn toán tử bất kỳ.

Với một $A$ khả nghịch và một chuẩn toán tử, số điều kiện là $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$. Với chuẩn 2, đây là $\sigma_1 / \sigma_n$, số của @def:condition-number, và ta viết $\kappa_1$, $\kappa_2$ và $\kappa_\infty$ khi chuẩn có vai trò. Luôn có $\kappa(A) \ge 1$, vì $1 = \lVert I \rVert \le \lVert A \rVert \, \lVert A^{-1} \rVert$.

::: lemma lem:man-near-invertible (Các ma trận gần một ma trận khả nghịch)
Cho $A$ khả nghịch và $\lVert A^{-1} \rVert \, \lVert E \rVert < 1$ theo một chuẩn toán tử. Khi đó $A + E$ khả nghịch, và
$$ \lVert (A + E)^{-1} \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} . $$
:::

::: proof
Viết $A + E = A (I + A^{-1} E)$. Vì $\lVert -A^{-1} E \rVert \le \lVert A^{-1} \rVert \, \lVert E \rVert < 1$, @prop:man-neumann cho thấy $I + A^{-1} E$ khả nghịch, với nghịch đảo có chuẩn không quá $1 / (1 - \lVert A^{-1} \rVert \, \lVert E \rVert)$. Khi đó $(A + E)^{-1} = (I + A^{-1} E)^{-1} A^{-1}$.
:::

::: lean lem:man-near-invertible
:::

Vậy mọi ma trận $A + E$ với $\lVert E \rVert / \lVert A \rVert < 1 / \kappa(A)$ đều khả nghịch: $1 / \kappa(A)$ là một cận dưới cho khoảng cách tương đối từ $A$ tới các ma trận suy biến. Với chuẩn 2, nó chính là khoảng cách đó, như A1 đã tìm ra bằng định lý Eckart và Young.

::: theorem thm:man-perturbation (Nhiễu của một hệ tuyến tính) {lean="none: chứng minh cần cận chuỗi Neumann cho nghịch đảo của A cộng E trong một chuẩn toán tử, và nó dài"}
Cho $A$ khả nghịch, $Ax = b$ với $b \ne 0$, và $(A + E) y = b + e$, theo một chuẩn toán tử với $\kappa(A) \lVert E \rVert / \lVert A \rVert < 1$. Khi đó
$$ \frac{\lVert y - x \rVert}{\lVert x \rVert} \le \frac{\kappa(A)}{1 - \kappa(A) \lVert E \rVert / \lVert A \rVert} \left( \frac{\lVert E \rVert}{\lVert A \rVert} + \frac{\lVert e \rVert}{\lVert b \rVert} \right) . $$ {#eq:man-perturbation}
:::

::: proof
Trừ $Ax = b$ khỏi $(A + E) y = b + e$ để được $(A + E)(y - x) = e - E x$. Theo @lem:man-near-invertible,
$$ \lVert y - x \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} \left( \lVert e \rVert + \lVert E \rVert \, \lVert x \rVert \right) . $$
Chia cho $\lVert x \rVert$, và dùng $\lVert b \rVert \le \lVert A \rVert \, \lVert x \rVert$ dưới dạng $\lVert e \rVert / \lVert x \rVert \le \lVert A \rVert \, \lVert e \rVert / \lVert b \rVert$. Sau đó viết $\lVert A^{-1} \rVert = \kappa(A) / \lVert A \rVert$.
:::

Khi các thay đổi tương đối của dữ liệu nhỏ, hệ số đứng trước gần với $\kappa(A)$. Vậy sai số tương đối của nghiệm không quá khoảng $\kappa(A)$ lần sai số tương đối của dữ liệu. @fig:man-perturbed-solutions cho thấy cận này hoạt động. Hướng mà các nghiệm tản ra là hướng mà $A$ co lại nhiều nhất.

::: figure fig:man-perturbed-solutions {fig=a2-man-perturbed-solutions width=0.95}
Các nghiệm $y$ của $(A + E) y = b$ với 400 ma trận ngẫu nhiên $E$ có $\lVert E \rVert_2 = 0.01$, với $b = A(1, 1)$, sao cho $x = (1, 1)$. (a) $A = \begin{bmatrix} 1 & 0.2 \\ 0.2 & 1 \end{bmatrix}$ với $\kappa_2 = 1.5$: một đám mây tròn nhỏ. (b) $A = \begin{bmatrix} 1 & 0.9 \\ 0.9 & 1 \end{bmatrix}$ với $\kappa_2 = 19$: một đám mây mảnh dọc theo $(1, -1)$, dài hơn khoảng tám lần. Mọi $y$ đều thỏa @eq:man-perturbation.
:::

## Phần dư và sai số ngược

Cho $y$ là một nghiệm tính được. Sai số $y - x$ chưa biết, nhưng phần dư $r = b - Ay$ của @def:residual chỉ tốn một phép nhân. Vì $A(x - y) = r$, ta được $\lVert x - y \rVert \le \lVert A^{-1} \rVert \, \lVert r \rVert$, và với $\lVert b \rVert \le \lVert A \rVert \, \lVert x \rVert$,
$$ \frac{\lVert y - x \rVert}{\lVert x \rVert} \le \kappa(A) \frac{\lVert r \rVert}{\lVert b \rVert} . $$ {#eq:man-residual-bound}
Phần dư nhỏ không có nghĩa là sai số nhỏ khi $\kappa(A)$ lớn. Phần dư đo một thứ khác, đó là sai số ngược.

::: proposition prop:man-backward-error (Sai số ngược của một nghiệm) {lean="none: thư viện này chưa phát biểu kết quả này: chứng minh là một phép tính với ma trận hạng một r nhân y sao"}
Cho $y \ne 0$ và $r = b - Ay$. Ma trận $E = r y^* / \lVert y \rVert_2^2$ thỏa $(A + E) y = b$ và $\lVert E \rVert_2 = \lVert r \rVert_2 / \lVert y \rVert_2$, và mọi $E'$ với $(A + E') y = b$ đều có $\lVert E' \rVert_2 \ge \lVert r \rVert_2 / \lVert y \rVert_2$.
:::

::: proof
$E y = r \, (y^* y) / \lVert y \rVert_2^2 = r$, nên $(A + E) y = Ay + r = b$. Với một vectơ đơn vị $z$, $\lVert E z \rVert_2 = |y^* z| \, \lVert r \rVert_2 / \lVert y \rVert_2^2$, và giá trị này lớn nhất khi $z = y / \lVert y \rVert_2$ theo bất đẳng thức Cauchy-Schwarz. Nếu $(A + E') y = b$, thì $E' y = r$ và $\lVert r \rVert_2 \le \lVert E' \rVert_2 \, \lVert y \rVert_2$.
:::

Vậy $y$ giải đúng một hệ có ma trận khác $A$ một lượng tương đối $\lVert r \rVert_2 / (\lVert A \rVert_2 \lVert y \rVert_2)$. Một phương pháp luôn làm số này có cỡ của đơn vị làm tròn $u = 2^{-53} \approx 1.1 \times 10^{-16}$ thì tốt đúng bằng mức dữ liệu cho phép. Chương 14 gọi một phương pháp như vậy là ổn định ngược. Theo @thm:man-perturbation, khi đó sai số của nó vào khoảng $\kappa(A) u$, và @fig:man-error-bound cho thấy điều này với phép khử Gauss với chọn trụ một phần.

::: figure fig:man-error-bound {fig=a2-man-error-bound width=0.95}
Phép khử Gauss với chọn trụ một phần trong `float64` trên 41 ma trận cấp 12 với $\kappa_2$ từ 1 tới $10^{12}$. Phần dư tương đối (vòng tròn) luôn ở gần $u$ với mọi ma trận. Sai số tương đối (chấm) tăng theo $\kappa_2$ dọc theo đường $u \kappa_2$ (nét đứt), và nó thỏa @eq:man-residual-bound.
:::

## Ước lượng số điều kiện

Các cận cần $\kappa(A)$, và $\lVert A^{-1} \rVert$ dường như cần $A^{-1}$, thứ tốn kém hơn cả chính nghiệm. W. Hager đã tìm ra một cách vượt qua điều này với chuẩn 1 [@hager1984]. Hàm $x \mapsto \lVert A^{-1} x \rVert_1$ là lồi, và giá trị lớn nhất của nó trên quả cầu $\lVert x \rVert_1 \le 1$ là $\lVert A^{-1} \rVert_1$, đạt tại một đỉnh $e_j$ theo @eq:man-norm-formulas. Phương pháp của Hager leo từ đỉnh này sang đỉnh khác bằng các phép giải với $A$ và $A^{\mathsf T}$. Khi đã biết các nhân tử LU của A1, mỗi bước tốn khoảng $n^2$ phép tính, và vài bước là đủ. Hàm `Cond1Estimate` của `examples/A2/cond` làm điều này. Trên các ma trận Hilbert $H_2, \dots, H_{10}$ của A1, nó tìm ra đúng $\kappa_1$, từ 27 tới $3.5 \times 10^{13}$. Trên 200 ma trận ngẫu nhiên, nó cho giá trị đúng 177 lần và không bao giờ dưới 0.58 lần giá trị thật. Như vậy là đủ để đếm số chữ số bị mất.

::: check chk:man-perturbation
1. Tìm $\kappa_\infty(A)$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.01 \end{bmatrix}$.
2. Một hệ với $\kappa(A) = 10^8$ có một nghiệm tính được với $\lVert r \rVert / \lVert b \rVert = 10^{-15}$. Hãy chặn sai số tương đối.
3. Cho $A = I$ và $b = (1, 1)$. Tìm $E$ có chuẩn 2 nhỏ nhất với $(A + E) y = b$ cho $y = (1, 0)$.
:::
