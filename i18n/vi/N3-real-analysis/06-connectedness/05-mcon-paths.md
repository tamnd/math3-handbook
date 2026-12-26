---
title: Tập liên thông đường
source: content/N3-real-analysis/06-connectedness/05-mcon-paths.md
source_hash: "d6dee96e"
translator: agent
reviewed_by: ""
---

Một tập trông có vẻ liên thông khi ta có thể đi từ mỗi điểm của nó tới mỗi điểm khác mà không rời khỏi nó. Mục này biến bước đi đó thành một ánh xạ liên tục, và so sánh kết quả với tính liên thông.

## Đường đi

::: definition def:mcon-path (Đường đi)
Một **đường đi** trong một không gian mêtric $X$ là một ánh xạ liên tục $\gamma \colon [0, 1] \to X$. Nó nối điểm đầu $\gamma(0)$ của nó với điểm cuối $\gamma(1)$ của nó.
:::

::: lean def:mcon-path
:::

::: definition def:mcon-path-connected (Không gian liên thông đường)
Một không gian mêtric $X$ là **liên thông đường** khi hai điểm bất kỳ của nó được nối bởi một đường đi trong $X$. Một tập con là liên thông đường khi nó có tính chất đó với mêtric cảm sinh.
:::

::: lean def:mcon-path-connected
:::

Ta có thể đảo ngược các đường đi và nối chúng tiếp nhau. Nếu $\gamma$ nối $x$ với $y$, thì $t \mapsto \gamma(1 - t)$ nối $y$ với $x$. Nếu $\delta$ nối $y$ với $z$, thì ánh xạ
$$ (\gamma \ast \delta)(t) = \begin{cases} \gamma(2t) , & 0 \le t \le \tfrac12 , \\ \delta(2t - 1) , & \tfrac12 \le t \le 1 , \end{cases} $$
nối $x$ với $z$. Nó liên tục trên hai nửa đóng, và hai công thức trùng nhau tại $t = \tfrac12$, nên nó liên tục theo @exr:mcont-pasting. Vậy “một đường đi nối $x$ với $y$” là một quan hệ tương đương, và các lớp của nó là các [thành phần liên thông đường]{.idx} của $X$.

Mỗi đoạn thẳng của $\mathbb{R}^n$ là một đường đi, nên mỗi hình cầu của $\mathbb{R}^n$ là liên thông đường, và $\mathbb{R}^n$ cũng vậy. Đường tròn là liên thông đường: hai điểm $(\cos s, \sin s)$ và $(\cos t, \sin t)$ được nối bởi $u \mapsto (\cos((1-u)s + ut), \sin((1-u)s + ut))$. Một ảnh liên tục của một không gian liên thông đường là liên thông đường, vì $f \circ \gamma$ là một đường đi khi $\gamma$ là một đường đi.

::: theorem thm:mcon-path-connected (Các không gian liên thông đường là liên thông)
Mỗi không gian mêtric liên thông đường là liên thông.
:::

::: proof
Cho $X$ liên thông đường và khác rỗng, và cố định $p \in X$. Với mỗi $x \in X$, chọn một đường đi $\gamma_x$ từ $p$ tới $x$. Ảnh $\gamma_x([0, 1])$ của nó liên thông theo @thm:mcon-intervals và @thm:mcon-image, và nó chứa $p$ và $x$. Vậy $X$ là hợp của các ảnh này, các ảnh có điểm chung $p$, và nó liên thông theo @prop:mcon-unions.
:::

::: lean thm:mcon-path-connected
:::

## Đường cong sin của nhà tôpô

Chiều đảo của @thm:mcon-path-connected không đúng. Ví dụ chuẩn dùng đồ thị của $\sin(1/x)$, đồ thị này dao động giữa $-1$ và $1$ ngày càng nhanh khi $x \to 0$ (@fig:mcon-sine-curve).

::: proposition prop:mcon-sine-curve (Đường cong sin của nhà tôpô)
Cho $G = \{ (x, \sin(1/x)) : 0 < x \le 1 \}$ và $J = \{ 0 \} \times [-1, 1]$ trong $\mathbb{R}^2$. **Đường cong sin của nhà tôpô** $S = G \cup J$ là liên thông và không liên thông đường. Không đường đi nào trong $S$ nối một điểm của $J$ với một điểm của $G$.
:::

::: proof
*Liên thông.* Đồ thị $G$ liên thông theo @ex:mcon-images. Mỗi điểm $(0, y)$ của $J$ là một giới hạn của các điểm của $G$. Lấy $\theta \in [-\pi/2, \pi/2]$ với $\sin \theta = y$, và $x_k = 1/(\theta + 2\pi k)$ với $k \ge 1$. Khi đó $(x_k, \sin(1/x_k)) = (x_k, y) \to (0, y)$. Vậy $G \subseteq S \subseteq \overline{G}$, và $S$ liên thông theo @prop:mcon-closure.

*Không liên thông đường.* Giả sử $\gamma = (x, y) \colon [0, 1] \to S$ là một đường đi với $\gamma(0) \in J$ và $\gamma(1) \in G$. Tập $\gamma^{-1}(J)$ là đóng, vì $J$ đóng và $\gamma$ liên tục. Vậy nó chứa cận trên đúng $t_0$ của nó, và $t_0 < 1$. Với $t > t_0$, điểm $\gamma(t)$ nằm trong $G$, nên $x(t) > 0$, trong khi $x(t_0) = 0$.

Vì $\gamma$ liên tục tại $t_0$, có một $\delta > 0$ sao cho $\lVert \gamma(t) - \gamma(t_0) \rVert < 1$ với $t \in [t_0, t_1]$, ở đây $t_1 = \min(t_0 + \delta, 1)$. Khi đó $x(t_1) > 0$. Với $k$ đủ lớn, hai số
$$ a = \frac{1}{\pi/2 + 2\pi k} , \qquad b = \frac{1}{3\pi/2 + 2\pi k} $$
nằm trong $(0, x(t_1))$. Theo @thm:intermediate-value cho $x$ trên $[t_0, t_1]$, có các thời điểm $s, s'$ trong khoảng này với $x(s) = a$ và $x(s') = b$. Các điểm $\gamma(s)$ và $\gamma(s')$ nằm trong $G$, nên $y(s) = \sin(1/a) = 1$ và $y(s') = \sin(1/b) = -1$. Khi đó
$$ 2 = \lvert y(s) - y(s') \rvert \le \lvert y(s) - y(t_0) \rvert + \lvert y(t_0) - y(s') \rvert < 1 + 1 , $$
điều này sai. Vậy không có đường đi nào như vậy.
:::

::: figure fig:mcon-sine-curve {fig=n3-mcon-sine-curve width=0.8}
Đường cong sin của nhà tôpô. Đồ thị của $\sin(1/x)$ với $0 < x \le 1$ dao động giữa $-1$ và $1$ ngày càng nhanh gần trục $y$. Đoạn $J$ trên trục nằm trong bao đóng của đồ thị. Tập này liên thông, nhưng không đường đi nào đi từ đoạn tới đồ thị.
:::

Chứng minh cho thấy nhiều hơn. Các thành phần liên thông đường của $S$ là $G$ và $J$, vì mỗi tập đó là liên thông đường. Vậy một tập liên thông có thể có hai thành phần liên thông đường, và các thành phần liên thông đường không nhất thiết đóng: $G$ không đóng.

## Các tập mở của $\mathbb{R}^n$

Với các tập mở của $\mathbb{R}^n$, hai khái niệm trùng nhau, và các đường đi có một dạng đơn giản, như trong @fig:mcon-open-path. Một [đường gấp khúc]{.idx} là một đường đi gồm hữu hạn đoạn thẳng nối tiếp nhau.

::: theorem thm:mcon-open-path-connected (Các tập mở liên thông của $\mathbb{R}^n$) {lean="none: thư viện này chỉ có việc U liên thông đường, chưa có đường gấp khúc"}
Cho $U \subseteq \mathbb{R}^n$ mở và liên thông. Khi đó hai điểm bất kỳ của $U$ được nối bởi một đường gấp khúc trong $U$. Nói riêng, $U$ liên thông đường.
:::

::: proof
Giả sử $U$ khác rỗng, và cố định $p \in U$. Cho $W$ là tập các điểm của $U$ được nối với $p$ bởi một đường gấp khúc trong $U$. Khi đó $p \in W$. Cho $q \in U$, và lấy $r > 0$ với $B(q, r) \subseteq U$. Với mỗi $z \in B(q, r)$, đoạn thẳng từ $q$ tới $z$ nằm trong $B(q, r)$, như @sec:mcon-images đã chỉ ra.

*$W$ là mở.* Nếu $q \in W$, thì mỗi $z \in B(q, r)$ được nối với $p$ bởi một đường gấp khúc tới $q$, nối tiếp bởi đoạn thẳng từ $q$ tới $z$. Vậy $B(q, r) \subseteq W$.

*$U \setminus W$ là mở.* Nếu $q \notin W$ và một $z \in B(q, r)$ nào đó nằm trong $W$, thì một đường gấp khúc từ $p$ tới $z$, nối tiếp bởi đoạn thẳng từ $z$ tới $q$, sẽ đặt $q$ vào $W$. Vậy $B(q, r) \subseteq U \setminus W$.

Vậy $W$ vừa mở vừa đóng trong $U$, và khác rỗng. Vì $U$ liên thông, $W = U$ theo @prop:mcon-two-values.
:::

::: figure fig:mcon-open-path {fig=n3-mcon-open-path width=0.5}
Một tập mở liên thông $U$ có hình chữ C, và một đường gấp khúc trong nó từ $a$ tới $b$. Mỗi đỉnh gấp có một hình tròn nhỏ quanh nó nằm trong $U$, như trong chứng minh của @thm:mcon-open-path-connected.
:::

Định lý cần $U$ mở. Đường cong sin của nhà tôpô liên thông và đóng, và nó không liên thông đường. Theo chiều ngược lại, định lý là một công cụ: để chỉ ra rằng một tập mở của $\mathbb{R}^n$ liên thông, chỉ cần nối các điểm của nó bằng các đường đi.

Giải tích phức gọi một tập mở liên thông là một [miền]{.idx}. N5 lấy tích phân dọc theo các đường gấp khúc trong các miền của mặt phẳng phức.

::: check chk:mcon-paths
1. Chứng minh rằng mặt phẳng bỏ đi tia đóng $\{ (x, 0) : x \ge 0 \}$ là liên thông đường.
2. Tập $\mathbb{Q}^2$ có liên thông đường không? Tập $(\mathbb{Q} \times \mathbb{R}) \cup (\mathbb{R} \times \mathbb{Q})$ có liên thông đường không?
3. Trong chứng minh của @prop:mcon-sine-curve, tại sao $\gamma(t_0)$ là một điểm của $J$?
:::

## Tập liên thông đường trong R^n {#sec:mcon-link-n2 link=N2}

N2, Chương 2 đi theo thứ tự ngược lại. Nó định nghĩa đường đi và các tập [[path-connected]] của $\mathbb{R}^n$ trước (@def:path-connected), và chứng minh định lý giá trị trung gian trên chúng (@prop:path-connected-ivt) bằng cách hợp thành với một đường đi và dùng N1. Các tập liên thông chỉ xuất hiện trong một nhận xét (@rem:top-connected). @exr:top-open-connected là chứng minh của @thm:mcon-open-path-connected, và @exr:top-sine-curve là đường cong sin của nhà tôpô.

Thứ tự của chương này phù hợp hơn với các không gian mêtric. Tính liên thông chỉ dùng các tập mở, nên nó là một tính chất tôpô và nó áp dụng được trong các không gian không có đoạn thẳng, chẳng hạn $\mathbb{Q}_p$. Khi đó định lý giá trị trung gian không cần đường đi (@cor:mcon-ivt). Một [[convex-set]] của N2 chứa đoạn thẳng giữa hai điểm bất kỳ của nó, nên nó liên thông đường, và do đó nó liên thông. Mỗi hình cầu của $\mathbb{R}^n$ là một tập như vậy, và đây là bước của @thm:mcon-open-path-connected đã dùng đoạn thẳng từ tâm.
