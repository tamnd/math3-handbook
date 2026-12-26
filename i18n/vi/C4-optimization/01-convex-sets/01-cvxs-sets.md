---
title: Tập lồi và tổ hợp lồi
source: content/C4-optimization/01-convex-sets/01-cvxs-sets.md
source_hash: "44b64f60"
translator: agent
reviewed_by: ""
---

Nhắc lại từ N2 rằng một tập $C \subseteq \mathbb{R}^n$ là một [[convex-set|tập lồi]] khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó (@sec:top-connected). Với $x, y \in \mathbb{R}^n$ đoạn thẳng đó là
$$ [x, y] = \{ (1 - t) x + t y : 0 \le t \le 1 \} . $$
Tập rỗng và một điểm là lồi. Trong cuốn sách này các vectơ không in đậm, và $\langle x, y \rangle = x^{\mathsf T} y$ là tích trong của $\mathbb{R}^n$.

Một hình tròn và một đa giác không có góc lõm là lồi, còn một tập hình chữ L thì không. Để chứng minh một tập không lồi, chỉ cần một đoạn thẳng có hai đầu mút trong tập mà đi ra ngoài tập.

## Tổ hợp lồi

::: definition def:cvxs-convex-combination (Tổ hợp lồi)
Cho $x_1, \dots, x_k \in \mathbb{R}^n$. Một **tổ hợp lồi** của $x_1, \dots, x_k$ là một điểm
$$ \lambda_1 x_1 + \dots + \lambda_k x_k \qquad \text{với } \lambda_i \ge 0 \text{ và } \lambda_1 + \dots + \lambda_k = 1 . $$ {#eq:cvxs-convex-combination}
:::

::: lean def:cvxs-convex-combination
:::

Các trọng số $\lambda_i$ là tỉ lệ của một hỗn hợp. Với $k = 2$ các tổ hợp lồi tạo thành đoạn thẳng $[x_1, x_2]$. Với ba điểm của mặt phẳng không thẳng hàng, chúng tạo thành tam giác có các đỉnh đó, và các trọng số là tọa độ trọng tâm của điểm. Ví dụ: $(1, 1) = \frac12 (0, 0) + \frac14 (4, 0) + \frac14 (0, 4)$, và điểm này nằm bên trong tam giác có các đỉnh đó.

::: lemma lem:cvxs-combinations (Tập lồi chứa các tổ hợp lồi của nó)
Một tập $C$ là lồi khi và chỉ khi nó chứa mọi tổ hợp lồi của hữu hạn điểm của nó.
:::

::: proof
Nếu $C$ chứa mọi tổ hợp lồi, nó chứa các tổ hợp lồi của hai điểm, nên nó lồi. Với chiều ngược lại ta quy nạp theo số điểm $k$. Với $k = 1$ tổ hợp là $x_1 \in C$. Cho $k \ge 2$, và cho $x = \sum_{i=1}^k \lambda_i x_i$ là một tổ hợp lồi của các điểm của $C$. Nếu $\lambda_k = 1$, thì $x = x_k \in C$. Nếu không, đặt $s = 1 - \lambda_k > 0$. Các trọng số $\lambda_i / s$ với $i < k$ không âm và có tổng bằng 1, nên $z = \sum_{i < k} (\lambda_i/s) x_i$ thuộc $C$ theo giả thiết quy nạp. Khi đó $x = s z + (1 - s) x_k$ nằm trên đoạn $[z, x_k]$, nên $x \in C$.
:::

::: lean lem:cvxs-combinations
:::

## Các phép toán giữ tính lồi

Dựng một tập từ các tập lồi đơn giản thường dễ hơn là kiểm tra định nghĩa. Với các tập $A, B \subseteq \mathbb{R}^n$ và một số $c$, viết $A + B = \{ a + b : a \in A, \ b \in B \}$ cho tổng Minkowski và $cA = \{ ca : a \in A \}$. Một ánh xạ $F \colon \mathbb{R}^n \to \mathbb{R}^m$ là afin khi $F(x) = Mx + v$ với một ma trận $M$ và một vectơ $v$.

::: proposition prop:cvxs-operations (Các phép toán giữ tính lồi)
1. Giao của một họ bất kỳ các tập lồi là lồi.
2. Nếu $C \subseteq \mathbb{R}^n$ lồi và $F \colon \mathbb{R}^n \to \mathbb{R}^m$ afin, thì ảnh $F(C)$ lồi. Nếu $D \subseteq \mathbb{R}^m$ lồi, thì nghịch ảnh $F^{-1}(D)$ lồi.
3. Nếu $A, B \subseteq \mathbb{R}^n$ lồi và $c \in \mathbb{R}$, thì $A + B$ và $cA$ lồi.
4. Nếu $A \subseteq \mathbb{R}^n$ và $B \subseteq \mathbb{R}^m$ lồi, thì $A \times B \subseteq \mathbb{R}^{n+m}$ lồi.
:::

::: proof
Cố định $0 \le t \le 1$. (1) Nếu $x$ và $y$ nằm trong mỗi tập của họ, thì $(1 - t) x + t y$ cũng vậy. (2) Một ánh xạ afin giữ các tổ hợp lồi: $F((1 - t) x + t y) = (1 - t) F(x) + t F(y)$, vì $(1 - t) v + t v = v$. Do đó với $x, y \in C$ điểm $(1 - t) F(x) + t F(y)$ thuộc $F(C)$, và nếu $F(x), F(y) \in D$, nó thuộc $D$. (4) Mỗi khối tọa độ của $(1 - t)(a, b) + t (a', b')$ là một điểm của một đoạn thẳng của $A$ hoặc của $B$. (3) $A + B$ là ảnh của $A \times B$ qua ánh xạ tuyến tính $(a, b) \mapsto a + b$, và $cA$ là ảnh của $A$ qua $x \mapsto cx$. Áp dụng (4) và (2).
:::

::: lean prop:cvxs-operations
:::

Hợp của hai tập lồi không nhất thiết lồi (hai hình tròn rời nhau), và phần bù của một tập lồi cũng vậy (phần bù của một hình tròn).

## Một danh mục các tập lồi

1. Siêu phẳng và nửa không gian. Cho $a \ne 0$ và $\beta \in \mathbb{R}$. [[hyperplane|Siêu phẳng]] $\{ x : \langle a, x \rangle = \beta \}$ và nửa không gian đóng $\{ x : \langle a, x \rangle \le \beta \}$ là lồi: nếu $\langle a, x \rangle \le \beta$ và $\langle a, y \rangle \le \beta$, thì $\langle a, (1 - t) x + t y \rangle \le (1 - t) \beta + t \beta = \beta$. Nửa không gian mở với $<$ lồi theo cùng cách. Theo @prop:cvxs-operations tập $\{ x : Ax \le b \}$ gồm mọi nghiệm của hữu hạn bất đẳng thức tuyến tính là lồi. Ở đây và về sau một bất đẳng thức giữa các vectơ đúng theo từng thành phần. Miền khẩu phần của @eq:cvxs-diet là một tập như vậy. Nó không bị chặn, nhưng phần của nó nằm dưới một đường thẳng $x + y = s$ với $s \ge 6$ là một [[convex-polygon|đa giác lồi]].
2. Quả cầu chuẩn. Cho $\lVert \cdot \rVert$ là một [[norm|chuẩn]] bất kỳ trên $\mathbb{R}^n$ (@def:rn-norm). Quả cầu $\{ x : \lVert x - c \rVert \le r \}$ là lồi: với $x, y$ trong nó, bất đẳng thức tam giác cho $\lVert (1 - t) x + t y - c \rVert \le (1 - t) \lVert x - c \rVert + t \lVert y - c \rVert \le r$. Trong mặt phẳng, các quả cầu đơn vị của chuẩn 1, chuẩn max và chuẩn Euclid là một hình thoi, một hình vuông và một hình tròn.
3. Đơn hình chuẩn. Tập
$$ \Delta_n = \{ x \in \mathbb{R}^n : x \ge 0 , \ x_1 + \dots + x_n = 1 \} $$ {#eq:cvxs-simplex}
là giao của $n$ nửa không gian và một siêu phẳng. Các điểm của nó là các vectơ xác suất trên $n$ kết cục và là các trọng số của các tổ hợp lồi của $n$ điểm. Mỗi $x \in \Delta_n$ là tổ hợp lồi $\sum_i x_i e_i$ của các vectơ đơn vị.
4. Ellipsoid. Cho $A$ là một ma trận khả nghịch $n \times n$ và $c \in \mathbb{R}^n$. Tập $E = \{ c + Au : \lVert u \rVert \le 1 \}$ là một ảnh afin của quả cầu đơn vị Euclid, nên nó lồi. Với $P = A A^{\mathsf T}$, một ma trận xác định dương, $E = \{ x : (x - c)^{\mathsf T} P^{-1} (x - c) \le 1 \}$, vì $u = A^{-1}(x - c)$.
5. Nón bậc hai. Tập
$$ \mathcal{Q}_n = \{ (x, t) \in \mathbb{R}^{n} \times \mathbb{R} : \lVert x \rVert \le t \} $$ {#eq:cvxs-soc}
là lồi: nếu $\lVert x \rVert \le t$ và $\lVert y \rVert \le s$, thì $\lVert (1 - \lambda) x + \lambda y \rVert \le (1 - \lambda) t + \lambda s$. Với $n = 2$ nó là khối nón kem trên hình tròn, được vẽ trong @fig:cvxs-cones.
6. Nón nửa xác định dương. Cho $\mathbb{S}^n$ là không gian các ma trận đối xứng $n \times n$, và $\mathbb{S}^n_+$ là tập các ma trận [[positive-semidefinite|nửa xác định dương]] của nó, các ma trận có $v^{\mathsf T} X v \ge 0$ với mọi $v$ (@def:positive-semidefinite). Với mỗi $v$ điều kiện $v^{\mathsf T} X v \ge 0$ tuyến tính theo các phần tử của $X$, nên $\mathbb{S}^n_+$ là một giao của các nửa không gian của $\mathbb{S}^n$ và là lồi. Với $n = 2$ ma trận có các hàng $(a, b)$ và $(b, c)$ nửa xác định dương khi và chỉ khi $a \ge 0$, $c \ge 0$ và $ac \ge b^2$.

Hai tập cuối là các nón theo nghĩa của @sec:cvxs-cones. @exr:cvxs-psd-not-polyhedral chỉ ra rằng hữu hạn nửa không gian không thể cắt ra tập cuối cùng.

## Phần trong và bao đóng

[[interior|Phần trong]] và [[closure|bao đóng]] của một tập lồi là lồi, nhờ một bổ đề về đoạn thẳng mà các mục sau dùng đến.

::: lemma lem:cvxs-segment (Nguyên lý đoạn thẳng)
Cho $C \subseteq \mathbb{R}^n$ lồi, cho $x$ là một điểm trong của $C$, và cho $y \in \overline{C}$. Khi đó mọi điểm $(1 - t) x + t y$ với $0 \le t < 1$ là một điểm trong của $C$.
:::

::: proof
Cho $B(x, r) \subseteq C$ là một quả cầu mở, và cho $z = (1 - t) x + t y$ với $0 \le t < 1$. Nếu $t = 0$, thì $z = x$. Cho $t > 0$. Vì $y$ thuộc bao đóng, có $y' \in C$ với $\lVert y - y' \rVert < (1 - t) r / (2t)$. Cho $w$ thuộc quả cầu $B(z, (1 - t) r/2)$, và đặt $x' = (w - t y')/(1 - t)$, để $w = (1 - t) x' + t y'$. Khi đó
$$ \lVert x' - x \rVert = \frac{\lVert w - z + t (y - y') \rVert}{1 - t} \le \frac{\lVert w - z \rVert + t \lVert y - y' \rVert}{1 - t} < \frac{(1 - t) r/2 + (1 - t) r/2}{1 - t} = r . $$
Do đó $x' \in B(x, r) \subseteq C$, và $w \in [x', y'] \subseteq C$. Vậy $B(z, (1 - t) r/2) \subseteq C$.
:::

::: lean lem:cvxs-segment
:::

Nếu $x, y \in \operatorname{int} C$, bổ đề đặt cả đoạn $[x, y]$ vào $\operatorname{int} C$, nên phần trong là lồi. Nếu $x_k \to x$ và $y_k \to y$ với $x_k, y_k \in C$, thì $(1 - t) x_k + t y_k \in C$ dần đến $(1 - t) x + t y$, nên bao đóng là lồi.

::: check chk:cvxs-sets
1. Viết $(2, 1)$ thành một tổ hợp lồi của $(0, 0)$, $(4, 0)$ và $(0, 4)$.
2. Tập $\{ (x, y) : y \ge x^2 \}$ có lồi không? Tập $\{ (x, y) : y \le x^2 \}$ thì sao?
3. Cho $C = \{ x \in \mathbb{R}^2 : \lVert x \rVert \le 1 \}$ và $F(x) = (2x_1, x_2)$. Mô tả $F(C)$ và $F^{-1}(C)$, và kiểm tra rằng cả hai đều lồi.
:::
