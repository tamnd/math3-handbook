---
title: Các toán tử compact
source: content/N3-real-analysis/10-arzela-ascoli/05-asc-compact-operators.md
source_hash: "d850e83a"
translator: agent
reviewed_by: ""
---

Toán tử tích phân của @sec:nsp-operators biến mỗi hàm $f$ của hình cầu đơn vị của $C[a, b]$ thành một hàm $Tf$ với một môđun liên tục chung. Vậy các ảnh tạo thành một họ đồng liên tục, và định lý Arzelà-Ascoli làm cho tập các ảnh compact tương đối. Mục này đặt tên cho các ánh xạ tuyến tính như thế và chứng minh rằng các toán tử tích phân có tính chất đó.

::: definition def:asc-compact-operator (Toán tử compact)
Cho $V$ và $W$ là các không gian định chuẩn, và cho $B = \{ x \in V : \lVert x \rVert \le 1 \}$ là hình cầu đơn vị đóng của $V$. Một ánh xạ tuyến tính $T \colon V \to W$ là một **toán tử compact** khi tập $T(B)$ compact tương đối trong $W$.
:::

::: lean def:asc-compact-operator
:::

Ba sự kiện suy ra ngay từ định nghĩa. Thứ nhất, một toán tử compact thì bị chặn, vì một tập compact tương đối thì bị chặn và $\lVert Tx \rVert \le \sup T(B)$ với $\lVert x \rVert \le 1$. Thứ hai, một tập bị chặn $A \subseteq V$ nằm trong một hình cầu $rB$ nào đó, nên $T(A) \subseteq r T(B)$ cũng compact tương đối. Thứ ba, theo @prop:asc-relatively-compact, $T$ compact khi và chỉ khi với mỗi dãy bị chặn $(x_n)$ trong $V$, dãy $(T x_n)$ có một dãy con hội tụ trong $W$. Giới hạn không nhất thiết có dạng $Tx$.

::: example ex:asc-compact-operators (Compact và không compact)
1. Một ánh xạ tuyến tính bị chặn $T$ có tập giá trị $T(V)$ hữu hạn chiều là một [toán tử hạng hữu hạn]{.idx}. Nó compact. Tập $T(B)$ bị chặn trong không gian hữu hạn chiều $T(V)$, và bao đóng của nó trong đó đóng và bị chặn, nên compact theo @cor:nsp-finite-dim.
2. Ánh xạ đồng nhất của một không gian định chuẩn vô hạn chiều $V$ không compact, vì hình cầu đơn vị đóng của $V$ không compact (@cor:nsp-compact-ball).
3. Trên $\ell^2$, đặt $D(x_1, x_2, x_3, \dots) = (x_1, x_2/2, x_3/3, \dots)$. Với $\lVert x \rVert_2 \le 1$, ảnh $y = Dx$ có $|y_n| \le 1/n$. Tập các $y \in \ell^2$ với $|y_n| \le 1/n$ với mỗi $n$ là compact theo @exr:cpt-l2-tails, vì $\sum 1/n^2$ hội tụ. Vậy $D$ compact. Ánh xạ $x \mapsto (x_1, x_2, x_3, \dots)$ không có trọng số là ánh xạ đồng nhất, và ánh xạ này không compact.
:::

## Các toán tử tích phân

Cho $k$ là một hàm liên tục trên hình vuông $[a, b]^2$, và cho $T$ là toán tử tích phân
$$ (Tf)(x) = \int_a^b k(x, y) f(y) \, dy . $$ {#eq:asc-integral-operator}

::: theorem thm:asc-integral-operator (Các toán tử tích phân là compact)
Toán tử tích phân @eq:asc-integral-operator là một toán tử compact trên $C[a, b]$ với chuẩn sup, và $\lVert T \rVert \le (b - a) \max |k|$.
:::

::: proof
Cho $B$ là hình cầu đơn vị đóng của $C[a, b]$, và đặt $M = \max |k|$. Với $f \in B$ và mỗi $x$, ta có $|Tf(x)| \le (b - a) M$. Vậy $T(B)$ là một tập bị chặn, và suy ra cận cho $\lVert T \rVert$. Hình vuông compact, nên $k$ liên tục đều theo @thm:mcont-heine-cantor. Cho $\varepsilon > 0$, và lấy $\delta > 0$ sao cho $|k(x, y) - k(x', y)| < \varepsilon$ với mọi $y$ khi $|x - x'| < \delta$. Với $f \in B$ và $|x - x'| < \delta$,
$$ |Tf(x) - Tf(x')| \le \int_a^b |k(x, y) - k(x', y)| \, |f(y)| \, dy \le (b - a) \varepsilon . $$
Số $\delta$ không phụ thuộc vào $f$, nên $T(B)$ đồng liên tục đều. Theo @thm:asc-arzela-ascoli, $T(B)$ compact tương đối trong $C[a, b]$.
:::

Chứng minh chỉ dùng $|f| \le 1$ và các tích phân của $k(x, \cdot) f$. Vậy cùng chứng minh đó áp dụng được cho các hàm bị chặn $f$ khả tích theo nghĩa của N1. Nó cho thấy $T$ biến các hàm khả tích bị chặn với $|f| \le 1$ thành một tập compact tương đối của $C[a, b]$. Các hàm gồ ghề có ảnh trơn, và @fig:asc-integral-operator cho thấy điều này với nhân
$$ k(x, y) = \min(x, y) - xy \qquad (0 \le x, y \le 1) . $$
Với nhân này, hàm $u = Tf$ là nghiệm của $-u'' = f$ với $u(0) = u(1) = 0$. Cho $s_n(y)$ là dấu của $\sin(n \pi y)$, một sóng vuông gồm $n$ mảnh. Hai hàm $s_n$ bất kỳ sai khác nhau $2$ tại một điểm nào đó, nên không có dãy con nào của $(s_n)$ hội tụ đều. Các ảnh $T s_n$ trơn, với giá trị lớn nhất $1/(8n^2)$, và chúng hội tụ đều tới $0$.

::: figure fig:asc-integral-operator {fig=n3-asc-integral-operator width=1}
Toán tử tích phân với nhân $\min(x, y) - xy$ trên $[0, 1]^2$. (a) Các sóng vuông $s_2$ và $s_5$, trong đó $s_n(y)$ là dấu của $\sin(n \pi y)$. Hai sóng vuông bất kỳ sai khác nhau $2$ ở đâu đó, nên không có dãy con nào hội tụ đều. Làm tròn các góc tại các bước nhảy sẽ cho các hàm liên tục với cùng hình vẽ. (b) Các ảnh $T s_1$, $T s_2$ và $T s_5$, trong đó $s_1 = 1$ và $T s_1(x) = x(1 - x)/2$. Các ảnh trơn, và các giá trị lớn nhất $\tfrac18$, $\tfrac1{32}$ và $\tfrac1{200}$ của chúng dần tới $0$.
:::

## Giới hạn của các toán tử compact

Các toán tử compact từ $V$ vào $W$ tạo thành một tập con của không gian $L(V, W)$ của @def:nsp-operator-norm. Tổng của hai toán tử compact là compact. Khi $W$ đầy đủ, một giới hạn theo chuẩn toán tử của các toán tử compact cũng compact.

::: proposition prop:asc-compact-limit (Giới hạn của các toán tử compact)
Cho $V$ là một không gian định chuẩn, và cho $W$ là một không gian Banach. Cho $T_n \colon V \to W$ là các toán tử compact, và cho $T \in L(V, W)$ với $\lVert T_n - T \rVert \to 0$. Khi đó $T$ compact.
:::

::: proof
Theo phần 2 của @prop:asc-relatively-compact, chỉ cần chứng minh $T(B)$ hoàn toàn bị chặn. Cho $\varepsilon > 0$, và lấy $n$ với $\lVert T_n - T \rVert < \varepsilon/2$. Tập $T_n(B)$ compact tương đối, nên nó hoàn toàn bị chặn, và nó có một $\varepsilon/2$-lưới hữu hạn $\{ w_1, \dots, w_m \}$. Cho $x \in B$. Có một $w_j$ với $\lVert T_n x - w_j \rVert < \varepsilon/2$, và $\lVert Tx - T_n x \rVert < \varepsilon/2$. Vậy $\lVert Tx - w_j \rVert < \varepsilon$, và các điểm $w_j$ tạo thành một $\varepsilon$-lưới hữu hạn của $T(B)$.
:::

::: lean prop:asc-compact-limit
:::

Điều này cho một chứng minh thứ hai của @thm:asc-integral-operator. Chia $[a, b]$ bởi các điểm $x_i = a + i(b - a)/m$ với $i = 0, \dots, m$, và cho $\varphi_i$ là hàm mũ với $\varphi_i(x_i) = 1$, tuyến tính trên mỗi mảnh và triệt tiêu tại các điểm còn lại. Khi đó $\sum_i \varphi_i = 1$ trên $[a, b]$, và $\varphi_i(x) \ne 0$ chỉ khi $|x - x_i| < (b - a)/m$. Nhân
$$ k_m(x, y) = \sum_{i = 0}^{m} k(x_i, y) \varphi_i(x) $$
cho một toán tử $T_m$ có giá trị là tổng của $m + 1$ hàm $\varphi_i$, nên $T_m$ có hạng hữu hạn. Với mỗi $(x, y)$, số $k_m(x, y) - k(x, y) = \sum_i (k(x_i, y) - k(x, y)) \varphi_i(x)$ có giá trị tuyệt đối nhiều nhất là $\omega_k((b - a)/m)$, trong đó $\omega_k$ là môđun liên tục của $k$ (@def:mcont-modulus). Cận của định lý cho $\lVert T_m - T \rVert \le (b - a) \, \omega_k((b - a)/m) \to 0$. Vậy $T$ compact theo @prop:asc-compact-limit.

Một toán tử compact trên một không gian vô hạn chiều không có nghịch đảo bị chặn. Giả sử $T \colon V \to W$ compact và song ánh với một nghịch đảo bị chặn $S$. Khi đó $B = S(T(B))$ nằm trong tập $S(\overline{T(B)})$, tập này compact vì là ảnh liên tục của một tập compact. Vậy $B$ là một tập con đóng của một tập compact, nên nó compact, trái với @cor:nsp-compact-ball. Vì lý do này, phương trình tích phân $Tf = g$, phương trình loại một, không thể giải được bằng một ánh xạ bị chặn $g \mapsto f$. Những thay đổi nhỏ của $g$ có thể gây ra những thay đổi lớn của $f$, như @exr:asc-no-inverse cho thấy. Các phương trình loại hai, $f - \lambda Tf = g$, hành xử tốt hơn nhiều. Với $\lambda$ nhỏ, Chương 8 đã giải chúng bằng các ánh xạ co. Định lý thay phiên Fredholm trong N7 xử lý mỗi $\lambda$ nhờ tính compact của $T$.

::: check chk:asc-compact-operators
1. Ánh xạ $(x_1, x_2, \dots) \mapsto (x_1, 0, 0, \dots)$ trên $\ell^2$ có compact không? Hạng của nó là bao nhiêu?
2. Cho $k(x, y) = xy$ trên $[0, 1]^2$. Mô tả tập giá trị của toán tử tích phân $T$, và giải thích vì sao $T$ compact mà không cần định lý Arzelà-Ascoli.
3. Trên $\ell^2$, ánh xạ $(x_1, x_2, x_3, \dots) \mapsto (0, x_1, x_2, \dots)$ có compact không?
:::
