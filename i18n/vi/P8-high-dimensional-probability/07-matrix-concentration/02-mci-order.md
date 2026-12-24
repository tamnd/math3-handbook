---
title: "Thứ tự của các ma trận đối xứng"
source: content/P8-high-dimensional-probability/07-matrix-concentration/02-mci-order.md
source_hash: "33c7662f"
translator: agent
reviewed_by: ""
---

Để nói rằng một ma trận không vượt quá một ma trận khác, ta so sánh các dạng toàn phương.

::: definition def:mci-loewner (Thứ tự Loewner)
Cho $A$ và $B$ là các ma trận đối xứng $n \times n$. Ta viết $A \preceq B$ khi $B - A$ là [[positive-semidefinite|nửa xác định dương]], tức là $\langle x, Ax \rangle \le \langle x, Bx \rangle$ với mọi $x \in \mathbb{R}^n$. Đây là **thứ tự Loewner**.
:::

Đây là một thứ tự bộ phận: nếu $A \preceq B$ và $B \preceq A$ thì mọi giá trị riêng của $B - A$ đều bằng $0$, và $A = B$. Với $n \ge 2$, thứ tự này không toàn phần. @fig:mci-cone vẽ các ma trận $X \succeq 0$ và tập $0 \preceq X \preceq B$ với $n = 2$.

::: figure fig:mci-cone {fig=p8-mci-cone width=0.85 panels=2}
Các ma trận đối xứng có các hàng $(z + x, y)$ và $(y, z - x)$ được vẽ thành các điểm $(x, y, z)$. (a) Nón $z \ge \sqrt{x^2 + y^2}$ gồm các ma trận nửa xác định dương. (b) Phần nằm giữa $0$ và ma trận $B$, tức là chấm phía trên. Hai mặt nón của phần này gặp nhau tại elip nét đứt.
:::

::: lemma lem:mci-order-rules (Các quy tắc của thứ tự)
Cho $A$ và $B$ là các ma trận đối xứng $n \times n$.

1. Nếu $A \preceq B$ và $C$ là một ma trận $m \times n$ thì $CAC^{\mathsf T} \preceq CBC^{\mathsf T}$.
2. Nếu $A \preceq B$ thì, với mọi $k$, giá trị riêng lớn thứ $k$ của $A$ không vượt quá giá trị riêng lớn thứ $k$ của $B$.
3. Nếu $f \le g$ trên một khoảng chứa mọi giá trị riêng của $A$ thì $f(A) \preceq g(A)$.
4. Nếu $A \preceq B$ và $P \succeq 0$ thì $\operatorname{tr}(PA) \le \operatorname{tr}(PB)$.
:::

::: proof
1. $\langle x, C(B - A)C^{\mathsf T} x \rangle = \langle C^{\mathsf T} x, (B - A) C^{\mathsf T} x \rangle \ge 0$.
2. Đây là @cor:man-weyl cho $B = A + (B - A)$, trong đó $\lambda_{\min}(B - A) \ge 0$.
3. Ma trận $g(A) - f(A)$ có các giá trị riêng $g(\lambda_i) - f(\lambda_i) \ge 0$.
4. Đặt $D = B - A$. Vết của $PD$ bằng vết của $P^{1/2} D P^{1/2}$, và theo phần 1, ma trận này nửa xác định dương.
:::

Quy tắc 3 có cùng một ma trận $A$ ở cả hai vế. Quy tắc tiếp theo có hai ma trận, nhưng chỉ nói về vết.

::: proposition prop:mci-trace-monotone (Các hàm vết đơn điệu) {lean="none: không có trong Mathlib"}
Cho $f$ là một hàm số tăng trên một khoảng chứa mọi giá trị riêng của $A$ và $B$. Nếu $A \preceq B$ thì $\operatorname{tr} f(A) \le \operatorname{tr} f(B)$.
:::

Chứng minh là @exr:mci-trace-monotone. Nếu bỏ vết thì khẳng định sai, ngay cả với hàm bình phương.

::: example ex:mci-square (Phép bình phương không giữ nguyên thứ tự)
Đặt $P = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ và $Q = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. Khi đó $Q - P = \operatorname{diag}(1, 0)$, nên $0 \preceq P \preceq Q$. Nhưng
$$ Q^2 - P^2 = \begin{bmatrix} 5 & 3 \\ 3 & 2 \end{bmatrix} - \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 1 \\ 1 & 0 \end{bmatrix} $$
có định thức $-1$ và các giá trị riêng $(3 \pm \sqrt{13})/2$. Một trong hai giá trị riêng này là $-0.303$.
:::

Một hàm số $f$ trên một khoảng là một **hàm đơn điệu toán tử** nếu $A \preceq B$ kéo theo $f(A) \preceq f(B)$, với mọi cặp ma trận đối xứng $A$ và $B$ cùng cấp, cấp này tùy ý, có mọi giá trị riêng nằm trong khoảng đó.

::: theorem thm:mci-log-monotone (Nghịch đảo và lôgarit)
Cho $A$ là một ma trận xác định dương và $A \preceq B$. Khi đó $B$ xác định dương, và
$$ B^{-1} \preceq A^{-1} , \qquad \log A \preceq \log B . $$ {#eq:mci-log-monotone}
:::

::: proof
Với $x \ne 0$, ta có $\langle x, Bx \rangle \ge \langle x, Ax \rangle > 0$. Theo quy tắc 1 với $C = B^{-1/2}$, ma trận $D = B^{-1/2} A B^{-1/2}$ thỏa mãn $D \preceq I$. Vậy các giá trị riêng của $D$ nằm trong $(0, 1]$, các giá trị riêng của $D^{-1} = B^{1/2} A^{-1} B^{1/2}$ ít nhất là $1$, và $I \preceq D^{-1}$. Dùng quy tắc 1 với $C = B^{-1/2}$ một lần nữa, ta được $B^{-1} \preceq A^{-1}$.

Lôgarit là một tích phân của các nghịch đảo. Với một số $a > 0$
$$ \log a = \int_0^\infty \Big( \frac{1}{1 + s} - \frac{1}{a + s} \Big) \, ds , $$ {#eq:mci-log-integral}
vì tích phân từ $0$ đến $R$ bằng $\log(1 + R) - \log(a + R) + \log a$. Thay $a$ bằng các giá trị riêng của $A$, ta được $\log A = \int_0^\infty \big( (1 + s)^{-1} I - (A + sI)^{-1} \big) \, ds$, theo từng phần tử. Với mọi $s \ge 0$, ta có $A + sI \preceq B + sI$, và phần thứ nhất cho $-(A + sI)^{-1} \preceq -(B + sI)^{-1}$. Vậy với mọi $x$, hàm dưới dấu tích phân của $\langle x, (\log A) x \rangle$ không vượt quá hàm dưới dấu tích phân của $\langle x, (\log B) x \rangle$.
:::

Trong @fig:mci-monotone, với một ma trận $P$ khác, ta có $P \preceq Q_s$, nhưng trong hình (a) cả hai đường cong đều xuống dưới $0$. Vậy hàm mũ không phải là hàm đơn điệu toán tử. Từ $X \preceq Y$, ta có thể lấy lôgarit hai vế, nhưng khi lấy hàm mũ thì chỉ so sánh được vết của hai vế.

::: figure fig:mci-monotone {fig=p8-mci-monotone width=0.85 panels=2}
Giá trị riêng nhỏ nhất của $f(Q_s) - f(P)$ theo $s$, với $Q_s = P + s \operatorname{diag}(1, \frac1{20})$ và $P$ có các hàng $(2, 1)$ và $(1, 1)$. (a) $f(x) = e^x$, nét liền, và $f(x) = x^2$, nét đứt. (b) $f(x) = \log x$, nét liền, và $f(x) = -1/x$, nét đứt.
:::

::: check chk:mci-order
1. Hãy tìm hai ma trận đối xứng $2 \times 2$ là $A$ và $B$ sao cho $A \preceq B$ sai và $B \preceq A$ cũng sai.
2. Cho $A \preceq B$. Bất đẳng thức $\operatorname{tr} A^3 \le \operatorname{tr} B^3$ có đúng không? Còn $\operatorname{tr} A^2 \le \operatorname{tr} B^2$ thì sao?
3. Với những ma trận đối xứng $A$ nào thì $A \preceq \lVert A \rVert I$, và với những ma trận nào thì $I + A \preceq e^A$?
:::
