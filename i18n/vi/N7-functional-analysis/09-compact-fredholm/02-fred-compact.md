---
title: Toán tử compact
source: content/N7-functional-analysis/09-compact-fredholm/02-fred-compact.md
source_hash: "95b04ec0"
translator: agent
reviewed_by: ""
---

N3 đã định nghĩa một toán tử compact $T \colon X \to Y$ giữa các không gian định chuẩn: ảnh của hình cầu đơn vị đóng là compact tương đối (@def:asc-compact-operator). Một cách tương đương, với mỗi dãy bị chặn $(x_n)$ trong $X$, dãy $(T x_n)$ có một dãy con hội tụ. N3 cũng đã chứng minh rằng các toán tử tích phân với nhân liên tục là compact trên $C[a, b]$ (@thm:asc-integral-operator). N3 cũng chứng minh rằng một giới hạn theo chuẩn toán tử của các toán tử compact vào một không gian Banach là compact (@prop:asc-compact-limit). Mục này bổ sung đại số của các toán tử compact, cùng các ví dụ và phản ví dụ chính.

## Hạng hữu hạn

Trong $\mathbb{R}^3$, mỗi ánh xạ tuyến tính là compact, vì các tập đóng bị chặn là compact. @fig:fred-ellipsoid cho thấy một ánh xạ đường chéo làm gì với hình cầu đơn vị. Toán tử đường chéo $D(x_1, x_2, x_3, \ldots) = (x_1, x_2/2, x_3/3, \ldots)$ trên $\ell^2$, compact theo @ex:asc-compact-operators, tác động theo cùng cách trên vô hạn trục. Ảnh của hình cầu qua nó ngày càng mỏng đi dọc theo các trục về sau.

::: figure fig:fred-ellipsoid {fig=n7-fred-ellipsoid width=0.95}
Trái: hình cầu đơn vị của $\mathbb{R}^3$. Phải: ảnh của nó qua ánh xạ đường chéo với các phần tử $1$, $\frac12$ và $\frac14$, một ellipsoid với các bán trục $1$, $\frac12$ và $\frac14$. Một toán tử compact trên một không gian vô hạn chiều biến hình cầu thành một tập có các bán trục, hay các bề rộng, dần về $0$.
:::

::: definition def:fred-finite-rank (Toán tử hạng hữu hạn)
Cho $X$ và $Y$ là các không gian định chuẩn. Một toán tử bị chặn $F \in B(X, Y)$ là một **toán tử hạng hữu hạn** nếu ảnh của nó hữu hạn chiều. Số chiều này là hạng của $F$.
:::

::: lean def:fred-finite-rank
:::

Một toán tử hạng hữu hạn là compact (@ex:asc-compact-operators). Cho $y_1, \dots, y_m$ là một cơ sở của ảnh của $F$, và viết $F x = \sum_i f_i(x) \, y_i$. Các tọa độ của một vectơ theo cơ sở là liên tục trên ảnh, vì mọi chuẩn trên một không gian hữu hạn chiều đều tương đương. Vậy mỗi $f_i$ là một phiếm hàm bị chặn. Ngược lại, mỗi ánh xạ $x \mapsto \sum_i f_i(x) \, y_i$ với $f_i \in X^*$ và $y_i \in Y$ là một toán tử hạng hữu hạn. Toán tử $A$ của Mục 9.1 là $f \mapsto \langle x, f \rangle \, x$, có hạng $1$.

::: proposition prop:fred-ideal (Các toán tử compact tạo thành một iđêan đóng)
Cho $X$, $Y$ và $Z$ là các không gian Banach.

1. Các toán tử compact từ $X$ vào $Y$ tạo thành một không gian con đóng của $B(X, Y)$.
2. Cho $T \in B(X, Y)$ compact, và cho $R \in B(W, X)$ và $Q \in B(Y, Z)$, trong đó $W$ là một không gian định chuẩn. Khi đó $T R$ và $Q T$ là compact.

Nói riêng, các toán tử compact trên $X$ tạo thành một iđêan hai phía đóng của $B(X)$.
:::

::: proof
1. Cho $T_1$ và $T_2$ compact, cho $c \in \mathbb{K}$, và cho $(x_n)$ bị chặn. Lấy một dãy con dọc theo đó $T_1 x_n$ hội tụ, rồi một dãy con nữa dọc theo đó $T_2 x_n$ hội tụ. Dọc theo dãy con này, $(T_1 + c T_2) x_n$ hội tụ. Tập này đóng theo @prop:asc-compact-limit.
2. Cho $(w_n)$ bị chặn trong $W$. Khi đó $(R w_n)$ bị chặn trong $X$, nên $(T R w_n)$ có một dãy con hội tụ. Cho $(x_n)$ bị chặn trong $X$, và cho $T x_{n_k} \to y$. Khi đó $Q T x_{n_k} \to Q y$, vì $Q$ liên tục.
:::

::: lean prop:fred-ideal
:::

## Toán tử tích phân trên L2

::: example ex:fred-l2-kernels (Nhân trong $L^2$ cho toán tử compact)
Cho $k \in L^2([0, 1]^2)$, và cho $T_k$ là toán tử tích phân của nó trên $L^2[0, 1]$ (@prop:bop-kernel-bound). Theo @thm:lsp-dense, áp dụng cho $k$ thác triển bằng $0$ lên $\mathbb{R}^2$, có các hàm bậc thang $s$ với $\lVert k - s \rVert_2$ nhỏ tùy ý. Một hàm bậc thang là một tổng hữu hạn $s(x, y) = \sum_i c_i \mathbf{1}_{I_i}(x) \mathbf{1}_{J_i}(y)$ trên các hình chữ nhật $I_i \times J_i$. Toán tử $T_s f = \sum_i c_i \big( \int_{J_i} f \big) \mathbf{1}_{I_i}$ của nó có hạng hữu hạn. Theo @prop:bop-kernel-bound, $\lVert T_k - T_s \rVert \le \lVert k - s \rVert_2$. Vậy $T_k$ là một giới hạn của các toán tử hạng hữu hạn, và nó compact theo @prop:asc-compact-limit.

Các nhân của $V$, $K$ và $A$ bị chặn, nên chúng nằm trong $L^2([0, 1]^2)$. Vậy $V$, $K$ và $A$ compact trên $L^2[0, 1]$. Trên $C[0, 1]$, các toán tử $K$ và $A$ compact theo @thm:asc-integral-operator, và $V$ compact theo @exr:asc-volterra-compact.
:::

## Hội tụ yếu

Một toán tử compact cải thiện sự hội tụ của các dãy. @fig:fred-weak-norm cho thấy điều đó với $D$ và các vectơ đơn vị.

::: figure fig:fred-weak-norm {fig=n7-fred-weak-norm width=0.95}
Trái: các vectơ đơn vị $e_n$ của $\ell^2$ dần yếu tới $0$, và $\lVert e_n \rVert = 1$ với mỗi $n$. Phải: các ảnh $D e_n = e_n / n$ của chúng qua toán tử đường chéo $D$ với các phần tử $1/n$. Các chuẩn $1/n$ dần về $0$.
:::

::: proposition prop:fred-weak-to-norm (Toán tử compact biến giới hạn yếu thành giới hạn)
Cho $X$ và $Y$ là các không gian định chuẩn, và cho $T \colon X \to Y$ compact. Nếu $x_n \rightharpoonup x$ trong $X$, thì $\lVert T x_n - T x \rVert \to 0$.
:::

::: proof
Với $g \in Y^*$, phiếm hàm $g \circ T$ bị chặn trên $X$, nên $g(T x_n) \to g(T x)$. Vậy $T x_n \rightharpoonup T x$. Giả sử $\lVert T x_n - T x \rVert$ không dần về $0$. Khi đó có một $\varepsilon > 0$ và một dãy con với $\lVert T x_{n_k} - T x \rVert \ge \varepsilon$ với mỗi $k$. Dãy $(x_n)$ bị chặn theo @prop:wtop-bounded, nên một dãy con nữa có $T x_{n_{k_j}} \to y$ theo chuẩn. Một giới hạn theo chuẩn cũng là một giới hạn yếu, và giới hạn yếu là duy nhất theo @cor:hahn-separates-points. Vậy $y = T x$, mâu thuẫn với $\lVert T x_{n_k} - T x \rVert \ge \varepsilon$.
:::

::: lean prop:fred-weak-to-norm
:::

Phép dịch phải $S$ trên $\ell^p$ không compact, vì $S e_n = e_{n+1}$ và $\lVert e_{n+1} - e_{m+1} \rVert_p = 2^{1/p}$ với $n \ne m$, nên $(S e_n)$ không có dãy con hội tụ nào. Điều này cũng đúng với $p = \infty$, với khoảng cách $1$. Toán tử nhân $M$ cũng không compact, và @prop:fred-weak-to-norm chứng minh điều đó. Các hàm $u_n(x) = \sqrt2 \sin(n \pi x)$ tạo thành một dãy trực chuẩn trong $L^2[0, 1]$, nên $u_n \rightharpoonup 0$ theo @prop:wtop-orthonormal. Một phép lấy tích phân từng phần cho
$$ \lVert M u_n \rVert^2 = \int_0^1 x^2 \big( 1 - \cos(2 n \pi x) \big) \, dx = \frac13 - \frac{1}{2 n^2 \pi^2} , $$
dần về $\frac13$ chứ không dần về $0$.

## Giới hạn của các toán tử hạng hữu hạn

Trong một không gian Hilbert, mỗi toán tử compact là một giới hạn của các toán tử hạng hữu hạn. Chứng minh chiếu lên bao tuyến tính của một lưới hữu hạn.

::: proposition prop:fred-finite-rank-limit (Xấp xỉ hạng hữu hạn trong không gian Hilbert)
Cho $X$ là một không gian định chuẩn, cho $H$ là một không gian Hilbert, và cho $T \colon X \to H$ compact. Với mỗi $\varepsilon > 0$ có một toán tử hạng hữu hạn $F$ với $\lVert T - F \rVert \le \varepsilon$.
:::

::: proof
Cho $B$ là hình cầu đơn vị đóng của $X$. Tập $T(B)$ là compact tương đối, nên nó hoàn toàn bị chặn. Lấy $x_1, \dots, x_m \in B$ sao cho mỗi điểm của $T(B)$ có khoảng cách nhỏ hơn $\varepsilon$ tới một $T x_i$ nào đó. Cho $P$ là phép chiếu trực giao lên bao tuyến tính $E$ của $T x_1, \dots, T x_m$, một không gian con đóng vì nó hữu hạn chiều. Đặt $F = P T$, có hạng hữu hạn. Với $x \in B$, điểm $P T x$ là điểm của $E$ gần $T x$ nhất (@thm:lsp-projection). Chọn $i$ với $\lVert T x - T x_i \rVert < \varepsilon$. Vì $T x_i \in E$, ta có $\lVert T x - P T x \rVert \le \lVert T x - T x_i \rVert < \varepsilon$. Vậy $\lVert T - F \rVert \le \varepsilon$.
:::

::: lean prop:fred-finite-rank-limit
:::

Chứng minh chỉ cần các phép chiếu có chuẩn $1$ lên các không gian con hữu hạn chiều ở gần tập compact $T(B)$. Trong nhiều không gian Banach, như $\ell^p$ và $c_0$, các phép chiếu tọa độ làm được cùng việc đó. Điều này sai trong trường hợp tổng quát. Năm 1973, Enflo dựng một không gian Banach khả li $Y$ và một toán tử compact vào $Y$ không là giới hạn của các toán tử hạng hữu hạn [@enflo1973]. Không gian $Y$ chính là không gian không có tính chất xấp xỉ của Mục 1.6.

Một không gian con đóng $E$ là bất biến đối với $T$ nếu $T(E) \subseteq E$. Xét một không gian Banach phức vô hạn chiều. Năm 1954, Aronszajn và Smith chứng minh rằng mỗi toán tử compact trên không gian đó có một không gian con đóng bất biến khác $\{0\}$ và khác toàn không gian [@aronszajnsmith1954]. Câu hỏi liệu mỗi toán tử bị chặn trên một không gian như vậy có một không gian con như thế hay không là bài toán không gian con bất biến. Năm 1973, Lomonosov xét một toán tử compact $T \ne 0$ trên một không gian như vậy. Ông chứng minh rằng có một không gian con đóng kiểu này bất biến đối với mọi toán tử bị chặn giao hoán với $T$ [@lomonosov1973]. Ta phát biểu hai kết quả này mà không chứng minh.

::: check chk:fred-compact
1. Toán tử $x \mapsto (x_1, x_1, 0, 0, \ldots)$ trên $\ell^2$ có hạng hữu hạn không? Hãy viết nó dưới dạng $\sum_i f_i(x) y_i$.
2. Cho $T$ compact trên $X$, và cho $Q \in B(X)$ khả nghịch. Toán tử $Q^{-1} T Q$ có compact không?
3. Toán tử $S^* S$ có compact trên $\ell^2$ không? Còn $I - S S^*$ thì sao?
:::
