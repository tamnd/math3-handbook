---
title: Phép đẳng cự
source: content/G2-classical-geometry/02-plane-isometries/01-ipl-isometries.md
source_hash: "9e31fed8"
translator: agent
reviewed_by: ""
---

Trong chương này, mặt phẳng là $\mathbb{R}^2$. Các điểm của nó là các cặp $P = (p_1, p_2)$, và ta cộng chúng và nhân chúng với các số như với vectơ. Khoảng cách giữa hai điểm là $|PQ| = \lVert Q - P \rVert$, trong đó $\lVert x \rVert = \sqrt{x \cdot x}$ là độ dài sinh ra từ [[dot-product|tích vô hướng]]. Ta viết $O$ cho gốc tọa độ $(0, 0)$.

::: definition def:ipl-isometry (Phép đẳng cự)
Một **phép đẳng cự của mặt phẳng** là một ánh xạ $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ sao cho $|f(P) f(Q)| = |PQ|$ với mọi điểm $P$ và $Q$.
:::

::: lean def:ipl-isometry
:::

[Phép tịnh tiến]{.idx} theo một vectơ $\mathbf{v}$ là ánh xạ $\tau_{\mathbf{v}}(x) = x + \mathbf{v}$. Nó là một phép đẳng cự, vì $\tau_{\mathbf{v}}(Q) - \tau_{\mathbf{v}}(P) = Q - P$. [Phép quay]{.idx} quanh gốc tọa độ một góc $\theta$ là $x \mapsto R_\theta x$, với
$$R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
Phép quay quanh một điểm $P$ một góc $\theta$ là $\rho_{P, \theta}(x) = P + R_\theta (x - P)$. Nó là một phép đẳng cự, vì $R_\theta$ là một ma trận trực giao nên giữ nguyên độ dài. Các phép phản xạ qua các đường thẳng có trong @sec:ipl-reflections. Hợp $g f$ của hai phép đẳng cự, tức ánh xạ $x \mapsto g(f(x))$, là một phép đẳng cự. Định nghĩa không đòi hỏi một song ánh; trong @thm:ipl-three-reflections ta chứng minh rằng mỗi phép đẳng cự là một song ánh.

Công cụ thứ nhất là trường hợp dấu bằng của bất đẳng thức tam giác. Với ba điểm $A$, $B$, $C$, ta có $|AC| \le |AB| + |BC|$. Dấu bằng xảy ra khi và chỉ khi $B$ nằm trên đoạn thẳng $AC$, tức là $B = A + t(C - A)$ với $0 \le t \le 1$. Điều này suy ra từ trường hợp dấu bằng của bất đẳng thức Cauchy-Schwarz, áp dụng cho $B - A$ và $C - B$.

::: lemma lem:ipl-lines-to-lines (Phép đẳng cự giữ đường thẳng)
Cho $f$ là một phép đẳng cự của mặt phẳng.

1. Nếu $B$ nằm trên đoạn thẳng $AC$ thì $f(B)$ nằm trên đoạn thẳng $f(A) f(C)$, và $f$ biến trung điểm của $AC$ thành trung điểm của $f(A) f(C)$.
2. Ba điểm nằm trên một đường thẳng khi và chỉ khi các ảnh của chúng nằm trên một đường thẳng.
3. $f$ biến mỗi đường thẳng vào một đường thẳng.
:::

::: proof
(1) Đẳng thức $|AB| + |BC| = |AC|$ nói rằng $B$ nằm trên đoạn thẳng $AC$, và $f$ giữ nguyên cả ba khoảng cách. Trung điểm $M$ là điểm của đoạn thẳng có $|AM| = |MC|$, và $f$ cũng giữ nguyên điều này.

(2) Ba điểm nằm trên một đường thẳng khi và chỉ khi một trong chúng nằm trên đoạn thẳng nối hai điểm kia. Theo (1) và cùng lập luận đó cho chiều đảo, điều này đúng với $A$, $B$, $C$ khi và chỉ khi nó đúng với các ảnh của chúng.

(3) Cho $\ell$ là đường thẳng đi qua $A$ và $B$, với $A \ne B$. Khi đó $f(A) \ne f(B)$, vì $|f(A) f(B)| = |AB| > 0$. Theo (2), mỗi điểm của $\ell$ đi tới đường thẳng qua $f(A)$ và $f(B)$.
:::

::: lean lem:ipl-lines-to-lines
:::

Công cụ thứ hai là đường trung trực.

::: lemma lem:ipl-bisector (Đường trung trực)
Cho $P \ne Q$. Các điểm $X$ với $|XP| = |XQ|$ tạo thành một đường thẳng: đường thẳng đi qua trung điểm của $PQ$ và vuông góc với $PQ$.
:::

::: proof
Phương trình $\lVert X - P \rVert^2 = \lVert X - Q \rVert^2$ khai triển thành $2 X \cdot (Q - P) = \lVert Q \rVert^2 - \lVert P \rVert^2$. Vì $Q - P \ne 0$, đây là phương trình của một đường thẳng có vectơ pháp tuyến $Q - P$. Trung điểm $(P + Q)/2$ thỏa mãn nó.
:::

::: lean lem:ipl-bisector
:::

Đường thẳng này là [đường trung trực]{.idx} của $PQ$. Bây giờ ta chứng tỏ rằng ảnh của ba điểm xác định một phép đẳng cự.

::: theorem thm:ipl-three-point (Ba điểm xác định một phép đẳng cự)
Cho $A$, $B$, $C$ là ba điểm không nằm trên một đường thẳng.

1. Một phép đẳng cự giữ nguyên $A$, $B$ và $C$ là ánh xạ đồng nhất.
2. Hai phép đẳng cự $f$ và $g$ với $f(A) = g(A)$, $f(B) = g(B)$ và $f(C) = g(C)$ thì bằng nhau.
:::

::: proof
Ta chứng minh (2); phần (1) là trường hợp $g = \mathrm{id}$. Cho $X$ là một điểm, và giả sử $f(X) \ne g(X)$. Các khoảng cách từ $f(X)$ đến $f(A)$, $f(B)$, $f(C)$ là $|XA|$, $|XB|$, $|XC|$, và các khoảng cách từ $g(X)$ đến $g(A) = f(A)$, $g(B) = f(B)$, $g(C) = f(C)$ cũng vậy. Vậy mỗi điểm $f(A)$, $f(B)$, $f(C)$ cách đều $f(X)$ và $g(X)$. Theo @lem:ipl-bisector, chúng đều nằm trên đường trung trực của $f(X)$ và $g(X)$. Điều này mâu thuẫn với @lem:ipl-lines-to-lines (2), vì $A$, $B$, $C$ không nằm trên một đường thẳng.
:::

::: lean thm:ipl-three-point
:::

@fig:ipl-three-point cho thấy lập luận này. Ảnh của một điểm thứ tư $X$ nằm trên ba đường tròn, có tâm $f(A)$, $f(B)$, $f(C)$. Hai đường tròn gặp nhau tại nhiều nhất hai điểm, đối xứng với nhau qua đường thẳng nối hai tâm, và đường tròn thứ ba chọn ra một trong hai điểm đó.

::: figure fig:ipl-three-point {fig=g2-ipl-three-point width=0.55}
Các ảnh $A'$, $B'$, $C'$ của ba điểm xác định ảnh $X'$ của một điểm thứ tư $X$. Các đường tròn có tâm $A'$ và $B'$ và bán kính $|AX|$ và $|BX|$ gặp nhau tại $X'$ và tại điểm đối xứng $X''$ của nó qua đường thẳng $A'B'$. Đường tròn có tâm $C'$ và bán kính $|CX|$ chỉ đi qua $X'$.
:::

Vậy một phép đẳng cự được biết khi ta biết ảnh của ba điểm không nằm trên một đường thẳng. Hai điểm là không đủ. Ánh xạ đồng nhất và phép phản xạ qua trục $x$ đều giữ nguyên $(0, 0)$ và $(1, 0)$, nhưng chúng khác nhau.

::: check chk:ipl-isometries
1. Ánh xạ $(x, y) \mapsto (x, 2y)$ có phải là một phép đẳng cự không? Nó thỏa mãn phần nào của @lem:ipl-lines-to-lines?
2. Một phép đẳng cự $f$ giữ nguyên các điểm $(0, 0)$, $(1, 0)$ và $(0, 1)$. $f(3, 5)$ bằng bao nhiêu?
3. Tìm đường trung trực của $P = (1, 1)$ và $Q = (3, 5)$ dưới dạng một phương trình $ax + by = c$.
:::
