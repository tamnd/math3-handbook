---
title: Ma trận nén và tính đan xen
source: content/A17-matrix-analysis/02-weyl-inequalities/04-wmin-interlacing.md
source_hash: "f47c60d7"
translator: agent
reviewed_by: ""
---

Một ma trận con chính của $A$ giữ lại một số hàng và các cột có cùng chỉ số. Nó là ma trận của dạng $x^*Ax$ trên không gian con gồm các vectơ bằng không ngoài các chỉ số được giữ lại. Ta có thể làm như vậy với mọi không gian con.

::: definition def:wmin-compression (Phép nén ma trận) {lean="none: Mathlib có tích các ma trận, nhưng không có tên cho phép dựng này"}
Cho $A \in H_n$, $1 \le m \le n$, và cho $V$ là một ma trận $n \times m$ với $V^*V = I_m$. **Phép nén ma trận** $A$ lên không gian cột của $V$ cho ma trận $m \times m$ $V^*AV$, và ta gọi $V^*AV$ là ma trận nén của $A$ lên không gian cột của $V$.
:::

Ma trận nén là ma trận Hermite. Với một ma trận unita $m \times m$ $W$, ma trận $VW$ có cùng không gian cột, và $(VW)^*A(VW) = W^*(V^*AV)W$ có cùng các trị riêng. Vậy các trị riêng chỉ phụ thuộc vào không gian con. Với các cột $e_{j_1}, \dots, e_{j_m}$, ma trận nén là một ma trận con chính, và với $j_i = i$ nó là khối góc trên trái $m \times m$.

::: theorem thm:wmin-interlacing (Tính đan xen cho ma trận nén) {lean="none: Mathlib không có định lý đan xen nào"}
Cho $A \in H_n$ và cho $V$ là một ma trận $n \times m$ với $V^*V = I_m$. Khi đó với $i = 1, \dots, m$,
$$ \lambda_i(A) \ge \lambda_i(V^*AV) \ge \lambda_{i + n - m}(A) . $$ {#eq:wmin-interlacing}
:::

::: proof
Đặt $B = V^*AV$. Với $y \in \mathbb{C}^m$ ta có $\lVert Vy \rVert^2 = y^*V^*Vy = \lVert y \rVert^2$ và $(Vy)^*A(Vy) = y^*By$. Ánh xạ $y \mapsto Vy$ tuyến tính và đơn ánh, nên nó biến mỗi không gian con $T$ của $\mathbb{C}^m$ thành một không gian con $VT$ của $\mathbb{C}^n$ có cùng số chiều. Theo @eq:wmin-courant-fischer cho $B$,
$$ \lambda_i(B) = \max_{\dim T = i} \; \min_{y \in T, \, \lVert y \rVert = 1} y^*By = \max_{\dim T = i} \; \min_{x \in VT, \, \lVert x \rVert = 1} x^*Ax \le \lambda_i(A) , $$
vì các không gian con $VT$ chỉ là một phần trong các không gian con có số chiều $i$ của $\mathbb{C}^n$. Tương tự, dạng thứ hai của @eq:wmin-courant-fischer cho $B$ lấy các không gian con $T$ có số chiều $m - i + 1$, và
$$ \lambda_i(B) = \min_{\dim T = m - i + 1} \; \max_{x \in VT, \, \lVert x \rVert = 1} x^*Ax \ge \min_{\dim S = m - i + 1} \; \max_{x \in S, \, \lVert x \rVert = 1} x^*Ax = \lambda_{n - (m - i + 1) + 1}(A) . $$
Chỉ số ở vế phải là $i + n - m$.
:::

Với $m = n - 1$, định lý cho dãy bất đẳng thức $\lambda_1(A) \ge \lambda_1(B) \ge \lambda_2(A) \ge \dots \ge \lambda_{n - 1}(B) \ge \lambda_n(A)$. Với một ma trận con chính, đây là @cor:man-interlacing của A2. Hai dãy số thỏa dãy bất đẳng thức này được gọi là đan xen.

::: example
Đường đi có bốn đỉnh $1, 2, 3, 4$ và các cạnh $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$ có ma trận kề $P_4$ với các số $1$ ở các vị trí $(i, i + 1)$ và $(i + 1, i)$. Các trị riêng của nó là $2\cos(k\pi/5)$ với $k = 1, 2, 3, 4$: xấp xỉ $1.618$, $0.618$, $-0.618$ và $-1.618$. Xóa đỉnh $4$. Ma trận con chính là ma trận $P_3$ của đường đi có ba đỉnh, với các trị riêng $\sqrt{2}$, $0$ và $-\sqrt{2}$. Dãy bất đẳng thức
$$ 1.618 \ge 1.414 \ge 0.618 \ge 0 \ge -0.618 \ge -1.414 \ge -1.618 $$
là tính đan xen của @eq:wmin-interlacing. @fig:wmin-interlacing vẽ hai dãy số.
:::

::: figure fig:wmin-interlacing {fig=a17-wmin-interlacing width=0.9}
Các trị riêng của đường đi $P_4$ (hàng trên) và của đồ thị con $P_3$ của nó (hàng dưới). Các khoảng tô nền chạy từ $\lambda_{i + 1}(P_4)$ tới $\lambda_i(P_4)$, và mỗi khoảng chứa một trị riêng của $P_3$.
:::

## Hai dãy đan xen đến từ một ma trận

Mỗi cặp dãy đan xen đều xuất hiện với một ma trận và khối góc của nó. Việc dựng một ma trận như vậy là **bài toán đan xen ngược**. Ta lấy một ma trận có khối góc chéo $D = \operatorname{diag}(\mu_1, \dots, \mu_{n - 1})$, một cột cuối $b$ và một phần tử chéo cuối $a$:
$$ A = \begin{pmatrix} D & b \\ b^* & a \end{pmatrix} . $$ {#eq:wmin-bordered}
Đa thức đặc trưng của nó có một dạng ngắn.

::: lemma lem:wmin-bordered (Một ma trận chéo có viền) {lean="none: Mathlib có định thức của một ma trận khối, nhưng không có công thức này"}
Với ma trận @eq:wmin-bordered, trong đó $b \in \mathbb{C}^{n - 1}$ và $a \in \mathbb{R}$,
$$ \det(xI - A) = (x - a)\prod_{l = 1}^{n - 1} (x - \mu_l) - \sum_{i = 1}^{n - 1} |b_i|^2 \prod_{l \ne i} (x - \mu_l) . $$ {#eq:wmin-bordered-det}
:::

::: proof
Cho $x$ khác mọi $\mu_l$. Trong $xI - A$, hàng $i \le n - 1$ là $(x - \mu_i)e_i^*$ theo sau là phần tử $-b_i$, và hàng cuối là $-b^*$ theo sau là $x - a$. Với mỗi $i \le n - 1$, cộng $\bar b_i/(x - \mu_i)$ lần hàng $i$ vào hàng cuối. Phép này giữ nguyên định thức. Hàng cuối trở thành $0$ ở $n - 1$ vị trí đầu và $x - a - \sum_i |b_i|^2/(x - \mu_i)$ ở vị trí cuối. Ma trận mới là ma trận tam giác trên, nên
$$ \det(xI - A) = \prod_l (x - \mu_l) \Big( x - a - \sum_i \frac{|b_i|^2}{x - \mu_i} \Big) , $$
và đây là vế phải của @eq:wmin-bordered-det. Hai vế là các đa thức theo $x$ và bằng nhau tại mọi điểm trừ hữu hạn điểm, nên chúng bằng nhau.
:::

::: theorem thm:wmin-inverse-interlacing (Bài toán đan xen ngược) {lean="none: Mathlib không có định lý đan xen nào"}
Cho $n \ge 2$, và cho $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \mu_{n - 1} \ge \lambda_n$ là các số thực. Khi đó có một ma trận đối xứng thực $n \times n$ có các trị riêng $\lambda_1, \dots, \lambda_n$ mà khối góc trên trái $(n - 1) \times (n - 1)$ của nó có các trị riêng $\mu_1, \dots, \mu_{n - 1}$. Có thể chọn ma trận đó có dạng @eq:wmin-bordered với $b$ thực.
:::

::: proof
Đặt $f(x) = \prod_k (x - \lambda_k)$ và $g(x) = \prod_l (x - \mu_l)$. Ta dùng quy nạp theo $n$, với hai trường hợp.

Trường hợp 1: dãy bất đẳng thức là ngặt, $\lambda_1 > \mu_1 > \lambda_2 > \dots > \mu_{n - 1} > \lambda_n$. Khi đó các $\mu_l$ đôi một khác nhau. Đặt $a = \sum_k \lambda_k - \sum_l \mu_l$ và $h(x) = (x - a)g(x) - f(x)$. Trong $h$ các số hạng $x^n$ triệt tiêu nhau, và hệ số của $x^{n - 1}$ là $-a - \sum_l \mu_l + \sum_k \lambda_k = 0$. Vậy $h$ có bậc không quá $n - 2$. Đặt
$$ c_i = \frac{h(\mu_i)}{g'(\mu_i)} = -\frac{f(\mu_i)}{g'(\mu_i)}, \qquad q(x) = \sum_{i = 1}^{n - 1} c_i \prod_{l \ne i} (x - \mu_l) . $$
Tại $x = \mu_i$ chỉ có số hạng thứ $i$ của $q$ khác không, và nó bằng $c_i g'(\mu_i) = h(\mu_i)$, vì $g'(\mu_i) = \prod_{l \ne i}(\mu_i - \mu_l)$. Vậy $q - h$ có bậc không quá $n - 2$ và có $n - 1$ nghiệm, nên $q = h$. Bây giờ ta tìm dấu của $c_i$. Trong $g'(\mu_i)$, các thừa số với $l < i$ âm và các thừa số còn lại dương, nên dấu là $(-1)^{i - 1}$. Trong $f(\mu_i) = \prod_k (\mu_i - \lambda_k)$, các thừa số với $k \le i$ âm và các thừa số còn lại dương, nên dấu là $(-1)^i$. Do đó $c_i > 0$. Lấy $b_i = \sqrt{c_i}$. Theo @lem:wmin-bordered,
$$ \det(xI - A) = (x - a)g(x) - q(x) = (x - a)g(x) - h(x) = f(x) . $$
Vậy $A$ có các trị riêng $\lambda_k$, và khối góc $D$ của nó có các trị riêng $\mu_l$.

Trường hợp 2: dãy bất đẳng thức không ngặt. Khi đó $\mu_i = \lambda_i$ hoặc $\mu_i = \lambda_{i + 1}$ với một $i$ nào đó. Đặt $c = \mu_i$, rồi xóa $\mu_i$ khỏi dãy thứ hai và xóa một lần xuất hiện của $c$ khỏi dãy thứ nhất. Hai dãy mới đan xen. Khi $\mu_i = \lambda_i$, khe mới đòi hỏi $\mu_{i - 1} \ge \lambda_{i + 1}$, và điều này đúng; trường hợp kia cũng vậy. Nếu $n = 2$, ma trận $\operatorname{diag}(c, \lambda')$, với $\lambda'$ là số còn lại của dãy thứ nhất, thỏa yêu cầu. Nếu $n \ge 3$, giả thiết quy nạp cho một ma trận $A'$ cỡ $n - 1$ có dạng @eq:wmin-bordered cho các dãy mới. Chèn một hàng và một cột mới ở vị trí $i$, với phần tử chéo $c$ và các số không ở mọi chỗ khác. Ma trận mới có dạng @eq:wmin-bordered với $c$ trong khối góc chéo của nó và $b_i = 0$. Sau một phép hoán vị cơ sở, nó bằng $A' \oplus (c)$, nên các trị riêng của nó là các trị riêng của $A'$ cùng với $c$. Khối góc của nó có các trị riêng của khối góc của $A'$ cùng với $c$.
:::

::: example
Lấy các dãy $3, 1, 0$ và $2, 1/2$, đan xen ngặt. Khi đó $a = 4 - 5/2 = 3/2$, $f(x) = x(x - 1)(x - 3)$ và $g(x) = (x - 2)(x - 1/2)$. Chứng minh cho
$$ b_1^2 = -\frac{f(2)}{g'(2)} = -\frac{-2}{3/2} = \frac{4}{3}, \qquad b_2^2 = -\frac{f(1/2)}{g'(1/2)} = -\frac{5/8}{-3/2} = \frac{5}{12} . $$
Vậy ma trận
$$ A = \begin{pmatrix} 2 & 0 & 2/\sqrt{3} \\ 0 & 1/2 & \sqrt{15}/6 \\ 2/\sqrt{3} & \sqrt{15}/6 & 3/2 \end{pmatrix} $$
có các trị riêng $3$, $1$ và $0$, và khối góc của nó có các trị riêng $2$ và $1/2$. Hai phép thử: $\det A = 2(3/4 - 5/12) - (2/\sqrt{3})(1/\sqrt{3}) = 0$, và $\operatorname{tr}(A^2) = 4 + 1/4 + 9/4 + 2(4/3 + 5/12) = 10 = 3^2 + 1^2 + 0^2$.
:::

Chiều đảo của @thm:wmin-interlacing với $m < n - 1$ cũng đúng: nếu $\lambda_i \ge \mu_i \ge \lambda_{i + n - m}$ với mỗi $i$, thì có một ma trận nén lên một không gian con có số chiều $m$ có các trị riêng $\mu_i$. @exr:wmin-converse-compression hướng dẫn bạn qua một chứng minh theo từng bước, mỗi bước một chiều.

::: check chk:wmin-interlacing
1. Một ma trận Hermite $5 \times 5$ có các trị riêng $5, 4, 3, 2, 1$. Các trị riêng của một ma trận con chính $3 \times 3$ có thể nằm ở đâu?
2. Một ma trận đối xứng thực $3 \times 3$ có các trị riêng $2, 1, 0$ có thể có một khối góc $2 \times 2$ với các trị riêng $2$ và $2$ không?
3. Hãy tìm một ma trận đối xứng thực $2 \times 2$ có các trị riêng $3$ và $-1$ và phần tử $1$ ở vị trí $(1, 1)$.
:::
