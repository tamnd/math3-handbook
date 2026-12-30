---
title: "Ba kiểu"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/04-gcmx-trichotomy.md
source_hash: "5ac5e62e"
translator: agent
reviewed_by: ""
---

Bốn nón của @sec:gcmx-opening là ba trường hợp của một định lý đúng ở mọi cỡ. Mục này chứng minh định lý đó bằng định lý Perron và Frobenius của A2.

Với các vectơ $v, w \in \mathbb{R}^n$ chúng ta viết $v \ge w$ nếu $v_i \ge w_i$ với mỗi $i$, và $v > w$ nếu $v_i > w_i$ với mỗi $i$. Vậy $v > 0$ nghĩa là mọi tọa độ đều dương, và $v < 0$ nghĩa là mọi tọa độ đều âm. Một vectơ $v \ge 0$ với $v \ne 0$ không nhất thiết thỏa mãn $v > 0$.

::: lemma lem:gcmx-positive (Các vectơ dương) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ không phân tích được, và cho $v \ge 0$ với $Av \ge 0$. Khi đó $v > 0$ hoặc $v = 0$.
:::

::: proof
Giả sử $v_k = 0$ với một $k$ nào đó. Khi đó $(Av)_k = \sum_{j \ne k} a_{kj} v_j \ge 0$, và mỗi số hạng $a_{kj} v_j$ nhiều nhất bằng $0$. Vậy mỗi số hạng bằng $0$, và $v_j = 0$ với mỗi đỉnh kề $j$ của $k$. Lặp lại điều này từ các đỉnh kề. Sơ đồ liên thông, nên $v_j = 0$ với mọi $j$.
:::

::: definition def:gcmx-types (Ba kiểu) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng không phân tích được cỡ $n$.

1. $A$ có *kiểu hữu hạn* nếu $\det A \ne 0$, có một $u > 0$ với $Au > 0$, và $Av \ge 0$ kéo theo $v > 0$ hoặc $v = 0$.
2. $A$ có *kiểu afin* nếu $A$ có hạng $n - 1$, có một $\delta > 0$ với $A\delta = 0$, và $Av \ge 0$ kéo theo $Av = 0$. Một **ma trận Cartan afin** là một ma trận kiểu afin.
3. $A$ có **kiểu bất định** nếu có một $u > 0$ với $Au < 0$, và $Av \ge 0$ với $v \ge 0$ kéo theo $v = 0$.

Một ma trận phân tích được có kiểu hữu hạn nếu mỗi khối không phân tích được của nó có kiểu hữu hạn, và có kiểu afin nếu mỗi khối có kiểu afin.
:::

::: theorem thm:gcmx-trichotomy (Ba kiểu) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng không phân tích được cỡ $n$. Đặt $r = 0$ nếu $n = 1$, và cho $r$ là [[perron-root|nghiệm Perron]] của $N = 2I - A$ nếu $n \ge 2$. Khi đó:

1. $A$ có đúng một trong ba kiểu: hữu hạn nếu $r < 2$, afin nếu $r = 2$, và bất định nếu $r > 2$;
2. $A^T$ có cùng kiểu với $A$;
3. nếu $A$ có kiểu hữu hạn, thì $\det A > 0$.
:::

::: proof
Kế hoạch: vectơ Perron $v$ của $N$ có $Av = (2 - r)v$, và dấu của nó cho vectơ dương của mỗi kiểu; vectơ Perron trái $u$ thử các bất đẳng thức còn lại.

Trước hết, ba kiểu loại trừ lẫn nhau. Một ma trận kiểu afin có $\det A = 0$, nên nó không có kiểu hữu hạn. Nếu $u > 0$ và $Au < 0$, thì $A(-u) \ge 0$ và $-u$ không dương cũng không bằng $0$, nên $A$ không có kiểu hữu hạn; và $A(-u) \ne 0$, nên $A$ không có kiểu afin.

Cho $n = 1$. Khi đó $A = (2)$ có $\det A = 2$, $u = 1$ cho $Au = 2 > 0$, và $2v \ge 0$ nghĩa là $v \ge 0$. Vậy $A$ có kiểu hữu hạn, và $A^T = A$.

Cho $n \ge 2$. Khi đó $N$ không âm và bất khả quy (@sec:gcmx-matrices). Theo @thm:man-perron-frobenius, $r > 0$ là một trị riêng của $N$ với một vectơ $v > 0$, $Nv = rv$, và $r$ có bội đại số $1$. Ma trận $N^T$ cũng bất khả quy, và nó có cùng đa thức đặc trưng, nên nó có cùng nghiệm Perron và có một vectơ $u > 0$ với $u^T N = r u^T$. Từ $A = 2I - N$ ta được

$$ Av = (2 - r) v, \qquad u^T A = (2 - r) u^T . $$ {#eq:gcmx-perron}

*Trường hợp $r < 2$.* Khi đó $Av > 0$. Cho $Aw \ge 0$. Giả sử $w_i < 0$ với một $i$ nào đó. Cho $c$ là số lớn nhất trong các số $-w_i / v_i$, nên $c > 0$, và đặt $x = w + cv$. Khi đó $x \ge 0$, và $x_k = 0$ với một chỉ số $k$ mà tại đó $c$ đạt được. Một mặt, $(Ax)_k = (Aw)_k + c(2 - r) v_k > 0$. Mặt khác, $(Ax)_k = 2 x_k + \sum_{j \ne k} a_{kj} x_j \le 0$, vì $x_k = 0$, $a_{kj} \le 0$ và $x_j \ge 0$. Đây là một mâu thuẫn, nên $w \ge 0$, và @lem:gcmx-positive cho $w > 0$ hoặc $w = 0$. Nếu $Aw = 0$, thì $A w \ge 0$ và $A(-w) \ge 0$, nên cả $w$ và $-w$ đều dương hoặc bằng $0$, và chỉ còn $w = 0$. Vậy $\det A \ne 0$, và $A$ có kiểu hữu hạn.

*Trường hợp $r = 2$.* Khi đó $Av = 0$, và $\delta = v$ là một vectơ dương thuộc hạt nhân. Cho $Aw \ge 0$. Theo @eq:gcmx-perron, $u^T (Aw) = (u^T A) w = 0$. Một tổng các tích của các số dương $u_i$ với các số $(Aw)_i \ge 0$ bằng $0$ chỉ khi mỗi $(Aw)_i = 0$. Vậy $Aw = 0$. Hạt nhân của $A$ là không gian riêng của $N$ ứng với trị riêng $2 = r$. Số chiều của nó nhiều nhất bằng bội đại số, là $1$. Vậy $A$ có hạng $n - 1$, và $A$ có kiểu afin.

*Trường hợp $r > 2$.* Khi đó $Av < 0$. Cho $Aw \ge 0$ và $w \ge 0$. Theo @eq:gcmx-perron, $u^T (Aw) = (2 - r) u^T w$. Vế trái ít nhất bằng $0$, và vế phải nhiều nhất bằng $0$, vì $u^T w \ge 0$. Vậy $u^T w = 0$, và cùng với $u > 0$ và $w \ge 0$ điều này buộc $w = 0$. Vậy $A$ có kiểu bất định.

Ba trường hợp bao quát mọi giá trị của $r$, và các kiểu loại trừ lẫn nhau. Điều này chứng minh phần 1. Ma trận $A^T$ không phân tích được, và $2I - A^T = N^T$ có cùng nghiệm Perron $r$. Vậy phần 1 cho cùng một kiểu, và điều này chứng minh phần 2.

Với phần 3, cho $r < 2$. Mỗi trị riêng $\mu$ của $A$ là $2 - \lambda$ với một trị riêng $\lambda$ của $N$, và $|\lambda| \le r < 2$ (@def:man-spectral-radius). Vậy mỗi trị riêng thực của $A$ đều dương. Các trị riêng khác đi thành từng cặp $\mu, \bar{\mu}$ với $\mu \bar{\mu} > 0$, vì $A$ là ma trận thực. Định thức là tích của mọi trị riêng, nên $\det A > 0$.
:::

@fig:gcmx-trichotomy đặt các nghiệm Perron của các ma trận cỡ $2$ trên một đường thẳng. Với $A = \begin{pmatrix} 2 & -a \\ -b & 2 \end{pmatrix}$ trong đó $a, b \ge 1$, ma trận $N$ có đa thức đặc trưng $t^2 - ab$, nên $r = \sqrt{ab}$. Kiểu là hữu hạn khi $ab \le 3$, afin khi $ab = 4$, và bất định khi $ab \ge 5$. Các ma trận $P_1, P_2, P_3, P_4$ của @eq:gcmx-four có $r = 1, 2, 2, 3$.

::: figure fig:gcmx-trichotomy {fig=a20-gcmx-trichotomy width=0.9}
Nghiệm Perron $r = \sqrt{ab}$ của $2I - A$ cho các ma trận cỡ $2$ với $a_{12} = -a$ và $a_{21} = -b$, khi $ab = 1, \dots, 9$. Điểm $2$ chia đường thẳng: kiểu hữu hạn ở bên trái, kiểu afin tại $2$, kiểu bất định ở bên phải.
:::

Chứng minh trên cho ta một phép thử dùng được trong thực tế, vì thường dễ đoán ra một vectơ dương.

::: corollary cor:gcmx-vector-test (Phép thử với một vectơ) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ không phân tích được, và cho $v > 0$.

1. Nếu $Av \ge 0$ và $Av \ne 0$, thì $A$ có kiểu hữu hạn.
2. Nếu $Av = 0$, thì $A$ có kiểu afin.
3. Nếu $Av \le 0$ và $Av \ne 0$, thì $A$ có kiểu bất định.
:::

::: proof
Trong trường hợp 1, $Av \ge 0$ với $Av \ne 0$ loại trừ kiểu afin, và $v \ne 0$ loại trừ kiểu bất định. Trong trường hợp 2, $\det A = 0$ loại trừ kiểu hữu hạn, và $v \ne 0$ loại trừ kiểu bất định. Trong trường hợp 3, $A(-v) \ge 0$ và $-v$ không dương cũng không bằng $0$, nên kiểu hữu hạn bị loại trừ, và $A(-v) \ne 0$ loại trừ kiểu afin. @thm:gcmx-trichotomy nói rằng còn lại một kiểu.
:::

::: example ex:gcmx-types-three (Hai ma trận cỡ ba)
Với ma trận của @ex:gcmx-not-symmetrizable và $v = (1, 1, 1)$ ta được $Av = (-1, 0, 0)$. Vậy ma trận này có kiểu bất định theo phần 3. Với ma trận kiểu $B_3$ của chúng ta, $v = (1, 1, 1)$ cho $Av = (1, 0, 0)$, nên nó có kiểu hữu hạn theo phần 1.
:::

Để tìm kiểu bằng một chương trình, chúng ta không cần vectơ Perron. Nghiệm Perron là nghiệm thực lớn nhất của đa thức đặc trưng $p(t) = \det(tI - N)$, một đa thức có hệ số nguyên. `TypeByPerron` tính $p$ với các phân số chính xác, tách hết các nhân tử $t - 2$ ra khỏi $p$, và đếm các nghiệm thực lớn hơn $2$ bằng các dãy Sturm.

```go file=examples/A20/cartan/cartan.go region=perron
two := big.NewRat(2, 1)
p, atTwo := CharPolyN(a), 0
for p.eval(two).Sign() == 0 {
    p, atTwo = p.divLinear(two), atTwo+1
}
switch {
case rootsAbove(p, two) > 0:
    return Indefinite
case atTwo > 0:
    return Affine
}
return Finite
```

Bộ kiểm thử phân loại cả 4864 ma trận không phân tích được cỡ $3$ với các phần tử ít nhất bằng $-4$ theo hai cách: bằng nghiệm Perron, và bằng các định thức con chính. Cách thứ hai nói hữu hạn khi mọi định thức con chính đều dương, afin khi các định thức con chính thực sự đều dương và $\det A = 0$, và bất định trong mọi trường hợp khác. Quy tắc này có trong [@kac1990, Chapter 4], và @exr:gcmx-minors chứng minh một phần của nó. Cả hai cách đều cho 15 ma trận kiểu hữu hạn, 25 ma trận kiểu afin và 4824 ma trận kiểu bất định, và mỗi ma trận có cùng kiểu với ma trận chuyển vị của nó.

::: check chk:gcmx-trichotomy

1. Tìm kiểu của $\begin{pmatrix} 2 & -1 \\ -5 & 2 \end{pmatrix}$ và của $\begin{pmatrix} 2 & -1 \\ -4 & 2 \end{pmatrix}$. Với mỗi ma trận, cho một vectơ $v > 0$ chứng minh điều đó.
2. Cho $A$ là ma trận cỡ $3$ mà sơ đồ của nó là một tam giác với các nét đơn. Dùng $v = (1, 1, 1)$ để chỉ ra rằng $A$ có kiểu afin.
3. Với $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, kiểm tra rằng $v = (5, 3)$ có $Av > 0$, nhưng $A^T v$ không $\ge 0$. Vì sao điều này không mâu thuẫn với phần 2 của @thm:gcmx-trichotomy?
:::
