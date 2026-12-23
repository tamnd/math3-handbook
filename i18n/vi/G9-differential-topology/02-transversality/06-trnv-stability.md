---
title: "Các ánh xạ vẫn tốt sau một thay đổi nhỏ"
source: content/G9-differential-topology/02-transversality/06-trnv-stability.md
source_hash: "8fc692c0"
translator: agent
reviewed_by: ""
---

Có phải mỗi ánh xạ ở gần một ánh xạ tốt cũng tốt? Câu trả lời phụ thuộc vào nghĩa của từ "gần".

## Khoảng cách giữa các ánh xạ

Lấy ánh xạ đồng nhất của đường tròn $S^1 = \mathbb{R}/2\pi\mathbb{Z}$, viết là $f(x) = x$, và $g_n(x) = x + \tfrac2n \sin nx$. Các giá trị của $f$ và $g_n$ khác nhau không quá $2/n$. Nhưng $g_n'(x) = 1 + 2 \cos nx$ có không điểm, nên $g_n$ không phải là một phép dìm, dù $n$ lớn đến đâu. Trong @fig:trnv-stability đây là hình (b). Vì vậy ta so sánh cả các đạo hàm cấp một.

::: figure fig:trnv-stability {fig=g9-trnv-stability width=1.0}
Ba ánh xạ từ một khoảng vào một đường thẳng, vẽ dưới dạng đồ thị. (a) Ánh xạ $f(x) = x$ với một dải quanh đồ thị của nó. (b) Một ánh xạ có đồ thị nằm trong dải nhưng quay ngược lại nhiều lần. (c) Một ánh xạ mà hệ số góc của đồ thị cũng gần $1$. Ánh xạ này vẫn là hàm tăng.
:::

::: definition def:trnv-c1-topology (Khoảng cách có tính đến đạo hàm) {lean="none: một định nghĩa của chương này; Mathlib không có khoảng cách như vậy cho các ánh xạ giữa các đa tạp"}
Cho $M$ compact, và cho $N \subseteq \mathbb{R}^K$ là một tập con đóng. Chọn hữu hạn bản đồ $\varphi_i \colon V_i \to \mathbb{R}^m$ của $M$ và các tập compact $K_i \subseteq V_i$ phủ $M$. Với các ánh xạ trơn $f, g \colon M \to N$ và $r \geq 0$, gọi $d_r(f, g)$ là giá trị lớn nhất của
$$ \bigl| \partial^\alpha \bigl( f \circ \varphi_i^{-1} - g \circ \varphi_i^{-1} \bigr)(u) \bigr| \qquad \text{với mọi } i , \ u \in \varphi_i(K_i) , \ |\alpha| \leq r . $$ {#eq:trnv-distance}
Một tập $\mathcal{O}$ các ánh xạ trơn $M \to N$ là mở trong tôpô $C^r$ nếu với mỗi $f \in \mathcal{O}$ có một $\delta > 0$ sao cho $d_r(f, g) < \delta$ kéo theo $g \in \mathcal{O}$. Nó là mở trong tôpô $C^\infty$ nếu với mỗi $f \in \mathcal{O}$ có một $r$ và một $\delta$ như vậy. Một lớp ánh xạ mở trong tôpô $C^1$ là một **lớp ánh xạ ổn định**.
:::

Các tập mở không phụ thuộc vào những lựa chọn trên. Với các bản đồ khác, quy tắc dây chuyền viết các đạo hàm mới thành tổ hợp của các đạo hàm cũ có cùng cấp hoặc cấp thấp hơn, với các hệ số bị chặn. Cho $e \colon N \to \mathbb{R}^{K'}$ là một phép nhúng đóng khác. Với phép co rút $\rho$ của @lem:trnv-retraction, ánh xạ $\Psi = e \circ \rho$ trơn trên tập mở $U \supseteq N$. Các đạo hàm của $\Psi$ liên tục đều trên một lân cận compact của $f(M)$ trong $U$. Vậy nếu $d_r(f, g)$ nhỏ thì các đạo hàm của $\Psi \circ f - \Psi \circ g$ đến cấp $r$ cũng nhỏ.

Cho $F \colon M \times \mathbb{R} \to N$ là một ánh xạ trơn. Mọi đạo hàm của $F$ liên tục đều trên các tập compact, nên $d_r(F_t, F_0) \to 0$ khi $t \to 0$ với mọi $r$. Do đó, nếu $F_0$ thuộc một lớp ổn định thì $F_t$ thuộc lớp đó với mọi $|t|$ đủ nhỏ.

## Định lý ổn định

::: theorem thm:trnv-stability (Các lớp ánh xạ ổn định) {lean="none: Mathlib không có tôpô nào trên các ánh xạ trơn giữa các đa tạp mà tính đến đạo hàm"}
Cho $M$ là một đa tạp compact không có biên, và cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng. Trong tập các ánh xạ trơn $M \to N$, các lớp sau đây mở trong tôpô $C^1$: các phép dìm, các phép ngập, các ánh xạ hoành với $Z$, các phép nhúng và các vi phôi.
:::

::: proof
*Ánh xạ hoành.* Cho $f \pitchfork Z$ và $x \in M$. Ta tìm một lân cận compact $K$ của $x$ và một $\delta > 0$ sao cho $d_1(f, g) < \delta$ kéo theo $g$ hoành với $Z$ tại các điểm của $K$. Nếu $f(x) \notin Z$, lấy $K$ với $f(K) \cap Z = \emptyset$. Tập compact $f(K)$ cách tập đóng $Z$ một khoảng dương. Nếu $f(x) \in Z$, lấy một phép ngập $\Phi \colon V \to \mathbb{R}^k$ trên một lân cận $V$ của $f(x)$ với $Z \cap V = \Phi^{-1}(\mathbf{0})$. Hạng của $d(\Phi \circ f)$ tại $x$ là $k$. Vậy bên trong một bản đồ có một $K$ với $f(K) \subseteq V$ mà trên đó hạng này bằng $k$ ở mọi nơi. Nếu $d_1(f, g)$ nhỏ thì $g(K) \subseteq V$, và $d(\Phi \circ g)$ gần $d(\Phi \circ f)$ một cách đều trên $K$. Vậy nó vẫn có hạng $k$ trên $K$, và $g$ hoành với $Z$ ở đó. Hữu hạn tập $K$ phủ $M$, và số $\delta$ nhỏ nhất dùng được cho cả $M$.

*Phép dìm và phép ngập.* Một ánh xạ tuyến tính đơn ánh vẫn là đơn ánh sau một thay đổi nhỏ, và một ánh xạ tuyến tính toàn ánh vẫn là toàn ánh. Lập luận tương tự với các lân cận compact áp dụng được.

*Phép nhúng.* Cho $f$ là một phép nhúng. Nếu khẳng định sai thì có các ánh xạ $g_j$ với $d_1(f, g_j) \to 0$ mà không phải là phép nhúng. Khi $j$ đủ lớn, chúng là các phép dìm. Vì $M$ compact, một phép dìm đơn ánh là một phép nhúng, nên có $x_j \neq y_j$ với $g_j(x_j) = g_j(y_j)$. Sau khi chuyển sang một dãy con, $x_j \to x$ và $y_j \to y$. Khi đó $f(x) = f(y)$, nên $x = y$. Trong một bản đồ quanh $x$ có ảnh là một quả cầu, đặt $u_j = (x_j - y_j)/|x_j - y_j|$. Sau khi lại chuyển sang một dãy con, $u_j \to u$. Khi đó
$$ \mathbf{0} = \frac{g_j(x_j) - g_j(y_j)}{|x_j - y_j|} = \int_0^1 d(g_j)_{y_j + t(x_j - y_j)}(u_j) \, dt \longrightarrow df_x(u) . $$ {#eq:trnv-difference-quotient}
Vì $|u| = 1$ và $df_x$ đơn ánh, đây là một mâu thuẫn.

*Vi phôi.* Cho $f$ là một vi phôi. Khi đó $N$ compact, và khoảng cách giữa hai thành phần bất kỳ trong số hữu hạn thành phần của nó là dương. Cho $N_0$ là một thành phần và $M_0 = f^{-1}(N_0)$. Nếu $d_1(f, g)$ nhỏ thì $g$ là một phép nhúng và $g(M_0) \subseteq N_0$. Vì $\dim M = \dim N$, tập $g(M_0)$ mở trong $N_0$. Tập này cũng compact và khác rỗng, nên $g(M_0) = N_0$. Điều này đúng với mỗi $N_0$, nên $g$ là toàn ánh.
:::

::: corollary cor:trnv-open-dense (Các ánh xạ hoành tạo thành một tập mở và trù mật) {lean="none: Mathlib không có tôpô nào trên các ánh xạ trơn giữa các đa tạp mà tính đến đạo hàm"}
Cho $M$ compact không có biên và cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng. Tập các ánh xạ hoành với $Z$ mở trong tôpô $C^1$. Với mỗi ánh xạ trơn $f \colon M \to N$, mỗi $r$ và mỗi $\delta > 0$, có các ánh xạ $g$ như vậy với $d_r(f, g) < \delta$.
:::

::: proof
Phần thứ nhất là @thm:trnv-stability. Trong chứng minh của @thm:trnv-homotopy, $g = F(\cdot, \mathbf{s})$ với hầu hết mọi $\mathbf{s}$, và $d_r(F(\cdot, \mathbf{s}), f) \to 0$ khi $\mathbf{s} \to \mathbf{0}$.
:::

Nếu nghịch ảnh của $Z$ gồm các điểm thì số điểm của nó cũng giữ nguyên, chừng nào mọi ánh xạ trung gian đều hoành.

::: corollary cor:trnv-constant-count (Số điểm không đổi) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $M$ compact không có biên, cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng, và cho $\dim M = \operatorname{codim} Z$. Cho $H \colon M \times \mathbb{R} \to N$ là một ánh xạ trơn, và giả sử $H_t = H(\cdot, t)$ hoành với $Z$ với mỗi $t \in [0, 1]$. Khi đó $H_t^{-1}(Z)$ là một tập hữu hạn với mỗi $t \in [0, 1]$, và số điểm của nó không phụ thuộc vào $t$.
:::

::: proof
Cho $t_0 \in [0, 1]$. Theo @thm:trnv-preimage-boundary, tập $H_{t_0}^{-1}(Z)$ là một đa tạp compact có số chiều $0$, nên nó gồm hữu hạn điểm $x_1, \dots, x_l$.

*Ở gần $x_i$.* Lấy một phép ngập $\Phi$ vào $\mathbb{R}^k$ ở gần $H(x_i, t_0)$, có các không điểm là các điểm của $Z$, với $k = \dim M$. Theo tính hoành, đạo hàm của $x \mapsto \Phi(H(x, t_0))$ tại $x_i$ là toàn ánh, nên nó khả nghịch. Theo định lý hàm ẩn, $x_i$ có một lân cận mở $V_i$, nhỏ tùy ý, sao cho $H_t^{-1}(Z)$ có đúng một điểm trong $V_i$ với mỗi $t$ gần $t_0$. Vậy ta có thể lấy các tập $V_i$ rời nhau.

*Ở xa mọi $x_i$.* Tập $L = M \setminus \bigcup V_i$ compact. Giả sử có $t_j \to t_0$ và $y_j \in L$ với $H(y_j, t_j) \in Z$. Sau khi chuyển sang một dãy con, $y_j \to y \in L$. Khi đó $H(y, t_0) \in Z$, vì $Z$ đóng. Nhưng $H_{t_0}^{-1}(Z)$ không có điểm nào trong $L$, mâu thuẫn.

Vậy số điểm là $l$ với mọi $t \in [0, 1]$ gần $t_0$. Một hàm hằng địa phương trên $[0, 1]$ là hàm hằng.
:::

Nói riêng, cho $M$ và $Z$ như trong hệ quả, cho $f \colon M \to N$ hoành với $Z$, và cho $d_1(f, g)$ nhỏ. Lấy phép co rút $\rho$ của @lem:trnv-retraction và hàm bậc thang trơn $h$ của @lem:pou-step. Mọi ánh xạ $\rho \circ (f + h(t)(g - f))$ đều gần $f$, nên chúng hoành với $Z$. Do đó nghịch ảnh của $Z$ qua $f$ và nghịch ảnh của $Z$ qua $g$ có cùng số điểm.

Nếu $Z$ không đóng thì tập các ánh xạ hoành không nhất thiết mở. Một đường tròn trong $\mathbb{R}^2$ tiếp xúc với trục $x$ tại $(0, 0)$ không gặp $Z = \{ (t, 0) : t > 0 \}$. Nhưng một phép tịnh tiến nhỏ sang phải làm cho nó tiếp xúc với $Z$.

## Khi M không compact

Khi $M$ không compact, có hai tôpô thường dùng. Trong tôpô yếu, $g$ gần $f$ nếu các đạo hàm gần nhau trên một tập compact. Một ánh xạ bằng ánh xạ đồng nhất của $\mathbb{R}$ trên $[-n, n]$ có thể quay ngược lại ở bên ngoài. Vậy trong tôpô này tập các phép dìm không mở. Một cận đều trên $\mathbb{R}$ cũng chưa đủ. Ánh xạ $f(x) = e^x$ là một phép nhúng, và $g(x) = e^x + \delta \sin x$ thỏa mãn $|g - f| \leq \delta$ và $|g' - f'| \leq \delta$. Nhưng $g'(x) = e^x + \delta \cos x$ có các không điểm ở xa về bên trái.

Trong **tôpô $C^1$ mạnh**, cận được phép thay đổi. Lấy một phủ hữu hạn địa phương của $M$ gồm các tập compact $K_i$ nằm trong các bản đồ, và các số $\varepsilon_i > 0$. Các ánh xạ $g$ mà với mọi $i$, trên $K_i$ chỉ khác $f$ một lượng nhỏ hơn $\varepsilon_i$, cả về giá trị lẫn đạo hàm cấp một, tạo thành một lân cận cơ sở của $f$. Trong tôpô này, cả năm lớp của @thm:trnv-stability đều mở với mỗi $M$ không có biên [@hirsch1976, Chương 2 và 3]. Khi $M$ compact, cả ba khái niệm trùng nhau.

::: check chk:trnv-stability
1. Cho $f \colon M \to N$ là một phép dìm của một đa tạp compact. Có phải mỗi ánh xạ $g$ với $d_0(f, g)$ nhỏ là một phép dìm không?
2. Chứng minh cho các vi phôi dùng giả thiết $M$ không có biên ở chỗ nào? Hãy cho một phản ví dụ với đĩa đóng.
3. Cho $M$ compact và cho $f \colon M \to \mathbb{R}$ là một hàm có giá trị chính quy $0$. Có phải mọi $g$ với $d_1(f, g)$ nhỏ đều có $0$ là một giá trị chính quy không?
:::
