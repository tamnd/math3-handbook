---
title: Phép chiếu lên một tập lồi đóng
source: content/C4-optimization/01-convex-sets/04-cvxs-projection.md
source_hash: "6b917a4a"
translator: agent
reviewed_by: ""
---

Một khẩu phần thiếu một nhu cầu có thể được sửa bằng khẩu phần gần nhất đáp ứng nhu cầu đó. Trong A1, điểm gần nhất của một không gian con là hình chiếu trực giao (@thm:best-approximation). Mục này chứng minh rằng một điểm gần nhất tồn tại trong mọi tập lồi đóng khác rỗng, rằng nó duy nhất, và rằng nó được đặc trưng bởi một góc. Chuẩn là chuẩn Euclid.

::: theorem thm:cvxs-projection (Phép chiếu lên một tập lồi đóng)
Cho $C \subseteq \mathbb{R}^n$ khác rỗng, đóng và lồi, và cho $y \in \mathbb{R}^n$.

1. Có đúng một điểm $x \in C$ sao cho $\lVert y - x \rVert \le \lVert y - z \rVert$ với mọi $z \in C$.
2. Một điểm $x \in C$ là điểm gần nhất này khi và chỉ khi
$$ \langle y - x , z - x \rangle \le 0 \qquad \text{với mọi } z \in C . $$ {#eq:cvxs-obtuse}
:::

::: proof
Sự tồn tại. Chọn $z_0 \in C$ và đặt $R = \lVert y - z_0 \rVert$. Tập $C_R = C \cap \{ z : \lVert y - z \rVert \le R \}$ đóng và bị chặn, nên nó compact theo @thm:heine-borel, và nó chứa $z_0$. Hàm liên tục $z \mapsto \lVert y - z \rVert$ đạt giá trị nhỏ nhất trên $C_R$ tại một điểm $x$ nào đó, theo @thm:extreme-value-rn. Các điểm của $C$ nằm ngoài $C_R$ ở khoảng cách lớn hơn $R \ge \lVert y - x \rVert$, nên $x$ là điểm gần nhất trên toàn $C$.

Tính duy nhất. Cho $x_1, x_2 \in C$ cùng có khoảng cách nhỏ nhất $d$. Trung điểm $m$ của chúng nằm trong $C$, và đẳng thức hình bình hành $\lVert a + b \rVert^2 + \lVert a - b \rVert^2 = 2 \lVert a \rVert^2 + 2 \lVert b \rVert^2$ với $a = y - x_1$ và $b = y - x_2$ cho
$$ \lVert y - m \rVert^2 = \tfrac12 \lVert y - x_1 \rVert^2 + \tfrac12 \lVert y - x_2 \rVert^2 - \tfrac14 \lVert x_1 - x_2 \rVert^2 = d^2 - \tfrac14 \lVert x_1 - x_2 \rVert^2 . $$
Vì $\lVert y - m \rVert \ge d$, điều này buộc $x_1 = x_2$.

Tiêu chuẩn. Cho $x$ là điểm gần nhất, $z \in C$ và $0 < t \le 1$. Điểm $x + t (z - x)$ nằm trong $C$, nên
$$ \lVert y - x \rVert^2 \le \lVert y - x - t (z - x) \rVert^2 = \lVert y - x \rVert^2 - 2t \langle y - x, z - x \rangle + t^2 \lVert z - x \rVert^2 . $$
Trừ đi $\lVert y - x \rVert^2$, chia cho $2t$ và cho $t \to 0$: ta được @eq:cvxs-obtuse. Ngược lại, nếu $x \in C$ thỏa mãn @eq:cvxs-obtuse, thì với mọi $z \in C$
$$ \lVert y - z \rVert^2 = \lVert y - x \rVert^2 - 2 \langle y - x, z - x \rangle + \lVert z - x \rVert^2 \ge \lVert y - x \rVert^2 . $$
:::

::: lean thm:cvxs-projection
:::

Trong một không gian [[complete-metric-space|đầy đủ]] có tích trong, như $L^2$ của N6, Chương 8, các tập đóng bị chặn không nhất thiết compact. Ở đó điểm gần nhất là giới hạn của một dãy cực tiểu hóa, mà đẳng thức hình bình hành cho thấy là một dãy Cauchy.

::: definition def:cvxs-projection (Phép chiếu lên một tập lồi đóng)
Cho $C \subseteq \mathbb{R}^n$ khác rỗng, đóng và lồi. Ánh xạ $P_C \colon \mathbb{R}^n \to C$ biến $y$ thành điểm gần nhất của nó trong $C$ là **phép chiếu lên tập lồi**, ở đây là lên $C$. Nó còn được gọi là phép chiếu mêtric.
:::

::: lean def:cvxs-projection
:::

Điều kiện @eq:cvxs-obtuse nói rằng góc tại $P_C(y)$ giữa hướng đến $y$ và hướng đến một điểm bất kỳ của $C$ ít nhất là một góc vuông. @fig:cvxs-projection vẽ góc tù này. Nếu $y \in C$, thì $P_C(y) = y$.

::: figure fig:cvxs-projection {fig=c4-cvxs-projection width=0.7}
Hình chiếu của $y = (3.6, 3.7)$ lên đa giác lồi $C$ với các góc $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 3)$ và $(0, 2)$ là $P_C(y) = (3, 2.5)$, trung điểm của cạnh nằm trên đường thẳng $x + 2y = 8$. Vectơ $y - P_C(y) = (0.6, 1.2)$ vuông góc với cạnh đó. Với mỗi $z \in C$, góc tại $P_C(y)$ giữa $y$ và $z$ ít nhất là một góc vuông. Với $z = (0, 0)$, tích trong $\langle y - P_C(y), z - P_C(y) \rangle$ bằng $-4.8$.
:::

::: proposition prop:cvxs-nonexpansive (Phép chiếu không giãn)
Cho $C$ khác rỗng, đóng và lồi. Với mọi $y, y' \in \mathbb{R}^n$,
$$ \lVert P_C(y) - P_C(y') \rVert \le \lVert y - y' \rVert . $$
:::

::: proof
Cho $x = P_C(y)$ và $x' = P_C(y')$. Theo @eq:cvxs-obtuse với $z = x'$ và với $z = x$,
$$ \langle y - x, x' - x \rangle \le 0 , \qquad \langle y' - x', x - x' \rangle \le 0 . $$
Cộng hai bất đẳng thức: $\langle (y - y') - (x - x'), x' - x \rangle \le 0$, tức là $\lVert x - x' \rVert^2 \le \langle y - y', x - x' \rangle$. Theo bất đẳng thức Cauchy-Schwarz vế phải không quá $\lVert y - y' \rVert \, \lVert x - x' \rVert$. Chia cho $\lVert x - x' \rVert$ khi nó khác 0.
:::

::: lean prop:cvxs-nonexpansive
:::

Vậy $P_C$ là một [[lipschitz-map|ánh xạ Lipschitz]] với hằng số 1, và nói riêng nó liên tục. Các phương pháp gradient của Chương 6 chiếu sau mỗi bước, và tính chất này giữ cho sai số của chúng không tăng.

## Các phép chiếu có công thức

Với các tập trong danh mục ở @sec:cvxs-sets, phép chiếu có một công thức. Trong mỗi trường hợp @eq:cvxs-obtuse chứng minh công thức đó.

1. Một hộp $\{ x : l \le x \le u \}$ với $l \le u$. Phép chiếu cắt từng tọa độ: $P(y)_i = \min(\max(y_i, l_i), u_i)$. Với $z$ trong hộp, mỗi số hạng $(y_i - x_i)(z_i - x_i)$ của @eq:cvxs-obtuse là $\le 0$. Ví dụ: $(2, -1, 0.5)$ chiếu thành $(1, 0, 0.5)$ trong hình lập phương $[0, 1]^3$.
2. Một quả cầu $\{ x : \lVert x - c \rVert \le r \}$. Nếu $y$ ở ngoài, thì $P(y) = c + r d / \lVert d \rVert$ với $d = y - c$, điểm nơi đoạn thẳng từ $c$ đến $y$ gặp mặt cầu. Ở đây $y - x = (\lVert d \rVert - r) d / \lVert d \rVert$, và với $z$ trong quả cầu
$$ \Big\langle \frac{d}{\lVert d \rVert}, z - x \Big\rangle = \Big\langle \frac{d}{\lVert d \rVert}, z - c \Big\rangle - r \le \lVert z - c \rVert - r \le 0 . $$
3. Một nửa không gian $\{ x : \langle a, x \rangle \le \beta \}$ với $a \ne 0$. Nếu $\langle a, y \rangle > \beta$, thì $P(y) = y - \frac{\langle a, y \rangle - \beta}{\lVert a \rVert^2} \, a$, chân đường vuông góc hạ từ $y$ xuống siêu phẳng. Khoảng cách là $(\langle a, y \rangle - \beta)/\lVert a \rVert$, như trong @prop:rn-distance-hyperplane. Ở đây $y - x$ là một bội dương của $a$, và $\langle a, z - x \rangle = \langle a, z \rangle - \beta \le 0$.
4. Một tập afin $\{ x : Ax = b \}$, trong đó ma trận $A$ cỡ $m \times n$ có các hàng độc lập tuyến tính. Khi đó $P(y) = y - A^{\mathsf T} (A A^{\mathsf T})^{-1} (Ay - b)$. Ở đây $y - x = A^{\mathsf T} w$ và $A(z - x) = 0$, nên $\langle y - x, z - x \rangle = 0$.
5. Một không gian con $V$. Với $z$ và $2x - z$ cùng thuộc $V$, @eq:cvxs-obtuse trở thành $\langle y - x, z - x \rangle = 0$ với mọi $z \in V$, tức là $y - x \perp V$. Đây là [[orthogonal-projection|phép chiếu trực giao]] của A1 (@def:orthogonal-projection).

Hai trường hợp đầu chỉ là vài dòng mã. Các hàm `ProjectBox` và `ProjectBall` của gói `convex` thực hiện chúng, và phép kiểm thử `TestNonexpansive` kiểm tra @prop:cvxs-nonexpansive trên 500 cặp điểm ngẫu nhiên cho quả cầu, một hộp và đơn hình dưới đây.

::: algorithm alg:cvxs-project-box-ball (Phép chiếu lên một hộp và lên một quả cầu) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
1. hộp: với $i = 1, \dots, n$: $x_i \leftarrow \min(\max(y_i, l_i), u_i)$
2. quả cầu: $d \leftarrow y - c$
3. nếu $\lVert d \rVert \le r$: trả về $y$, ngược lại trả về $c + r d / \lVert d \rVert$
:::

```go file=examples/C4/convex/convex.go region=project-box-ball
x := make([]float64, len(y))
for i, v := range y {
    x[i] = math.Min(math.Max(v, lo[i]), hi[i]) // clip each coordinate to [lo_i, hi_i]
}
```

## Phép chiếu lên đơn hình

Đơn hình chuẩn $\Delta_n$ của @eq:cvxs-simplex không có công thức kiểu này, nhưng phép chiếu lên nó gần như rẻ bằng. Nó dời mọi tọa độ xuống cùng một lượng $\tau$ và cắt bỏ các tọa độ âm.

::: proposition prop:cvxs-simplex-projection (Phép chiếu lên đơn hình) {lean="none: công thức của phép chiếu lên đơn hình cần một lập luận sắp xếp dài mà Mathlib không có"}
Cho $y \in \mathbb{R}^n$. Có đúng một số $\tau$ với $\sum_{i=1}^n \max(y_i - \tau, 0) = 1$, và
$$ P_{\Delta_n}(y)_i = \max(y_i - \tau, 0) \qquad (i = 1, \dots, n) . $$ {#eq:cvxs-simplex-projection}
Cho $u_1 \ge u_2 \ge \dots \ge u_n$ là các tọa độ của $y$ theo thứ tự giảm dần và $S_k = u_1 + \dots + u_k$. Các số $k$ với $u_k > (S_k - 1)/k$ là $1, 2, \dots, k^*$ với một $k^* \ge 1$ nào đó, và $\tau = (S_{k^*} - 1)/k^*$.
:::

::: proof
Hàm $g(\tau) = \sum_i \max(y_i - \tau, 0)$ liên tục và không tăng. Nó bằng 0 khi $\tau \ge \max_i y_i$, dần đến $\infty$ khi $\tau \to -\infty$, và giảm thực sự ở nơi nó dương. Vậy $g(\tau) = 1$ có đúng một nghiệm. Cho $x$ là điểm @eq:cvxs-simplex-projection. Khi đó $x \ge 0$ và $\sum_i x_i = g(\tau) = 1$, nên $x \in \Delta_n$. Nếu $x_i > 0$, thì $y_i - x_i = \tau$. Nếu $x_i = 0$, thì $y_i \le \tau$ và $y_i - x_i = y_i \le \tau$. Với $z \in \Delta_n$ điều này cho
$$ \langle y - x, z \rangle = \sum_i (y_i - x_i) z_i \le \tau \sum_i z_i = \tau \qquad \text{và} \qquad \langle y - x, x \rangle = \sum_{x_i > 0} \tau x_i = \tau , $$
nên $\langle y - x, z - x \rangle \le 0$, và $x = P_{\Delta_n}(y)$ theo @thm:cvxs-projection.

Với quy tắc, đặt $h(k) = k u_k - S_k + 1$, để $u_k > (S_k - 1)/k$ khi và chỉ khi $h(k) > 0$. Khi đó $h(1) = 1$ và
$$ h(k + 1) - h(k) = (k + 1) u_{k+1} - u_{k+1} - k u_k = k (u_{k+1} - u_k) \le 0 , $$
nên $h$ không tăng, và các $k$ với $h(k) > 0$ là $1, \dots, k^*$. Đặt $\tau = (S_{k^*} - 1)/k^*$. Khi đó $h(k^*) > 0$ cho $u_{k^*} > \tau$. Nếu $k^* < n$, thì $h(k^* + 1) \le 0$ cho $k^* u_{k^*+1} \le S_{k^*} - 1$, tức là $u_{k^*+1} \le \tau$. Vậy đúng $k^*$ tọa độ lớn nhất vượt quá $\tau$, và $g(\tau) = S_{k^*} - k^* \tau = 1$.
:::

Với $y = (1, 1, 1)$, $k^* = 3$, $\tau = \frac23$ và $P(y) = (\frac13, \frac13, \frac13)$. Với $y = (0.5, 1.5, -1)$, $k^* = 1$, $\tau = \frac12$ và $P(y) = (0, 1, 0)$. Quy tắc này xuất hiện trong một bài báo của M. Held, P. Wolfe và H. Crowder về các phương pháp dưới gradient [@held1974].

::: algorithm alg:cvxs-project-simplex (Phép chiếu lên đơn hình chuẩn bằng sắp xếp) {lean="none: thủ tục làm việc với các số dấu phẩy động và sắp xếp chúng, và Mathlib không có đặc tả cho kết quả của nó"}
1. sắp xếp các tọa độ của $y$ thành $u_1 \ge \dots \ge u_n$; $S \leftarrow 0$
2. với $k = 1, \dots, n$:
3. | $S \leftarrow S + u_k$, $t \leftarrow (S - 1)/k$
4. | nếu $u_k > t$: $\tau \leftarrow t$
5. trả về $x$ với $x_i = \max(y_i - \tau, 0)$
:::

Phép sắp xếp tốn $O(n \log n)$ phép toán và phần còn lại tốn $O(n)$. Vì các $k$ với $u_k > t$ đứng trước, giá trị $t$ cuối cùng được giữ là $\tau$. Hàm `ProjectSimplex` chạy thuật toán, và phép kiểm thử `TestProjectSimplex` kiểm tra hai ví dụ ở trên. Phép kiểm thử `TestProjectSimplexCriterion` kiểm tra @eq:cvxs-obtuse tại các đỉnh $e_1, \dots, e_n$ với 200 điểm ngẫu nhiên; như vậy là đủ, vì mọi $z \in \Delta_n$ là một tổ hợp lồi của các đỉnh và @eq:cvxs-obtuse là afin theo $z$.

```go file=examples/C4/convex/convex.go region=project-simplex
n := len(y)
u := append([]float64(nil), y...)
sort.Sort(sort.Reverse(sort.Float64Slice(u))) // u₁ ≥ u₂ ≥ ... ≥ uₙ
sum, tau := 0.0, 0.0
for k := 1; k <= n; k++ {
    sum += u[k-1]
    t := (sum - 1) / float64(k) // the threshold if the k largest coordinates stay positive
    if u[k-1]-t > 0 {
        tau = t // the largest such k gives τ
    }
}
x := make([]float64, n)
for i, v := range y {
    x[i] = math.Max(v-tau, 0)
}
```

::: check chk:cvxs-projection
1. Chiếu $(2, 3)$ lên hộp $[0, 1] \times [0, 2]$ và lên hình tròn bán kính 2 tâm $(0, 0)$.
2. Chiếu $(1, 2, 3)$ lên nửa không gian $x_1 + x_2 + x_3 \le 3$.
3. Chiếu $(2, 0, -1)$ và $(0.4, 0.3, 0.2)$ lên $\Delta_3$.
:::
