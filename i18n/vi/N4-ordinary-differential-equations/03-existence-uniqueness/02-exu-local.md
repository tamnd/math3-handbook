---
title: Sự tồn tại và tính duy nhất địa phương
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/02-exu-local.md
source_hash: "c832b8cc"
translator: agent
reviewed_by: ""
---

Định lý địa phương của N3 cho một nghiệm trên một khoảng ngắn ở bên phải thời điểm ban đầu. Mục này thêm phía bên trái, và phát biểu định lý cho một hệ trên một tập mở. Nó cũng chứng minh rằng hai nghiệm trùng nhau tại một thời điểm thì trùng nhau trên toàn bộ khoảng mà cả hai cùng tồn tại. Hai khẳng định này cùng nhau là nền tảng cho phần còn lại của chương.

## Định lý

::: theorem thm:exu-picard-lindelof (Định lý Picard và Lindelöf cho các hệ)
Cho $\mathbf{f} \colon U \to \mathbb{R}^n$ liên tục và Lipschitz địa phương theo $\mathbf{x}$, và cho $(t_0, \mathbf{x}_0) \in U$. Cho $a, r > 0$ sao cho hộp
$$ R = [t_0 - a, t_0 + a] \times \bar B(\mathbf{x}_0, r) $$
nằm trong $U$, cho $M > 0$ là một cận của $\lVert \mathbf{f} \rVert$ trên $R$, và đặt $h = \min(a, r/M)$. Khi đó bài toán giá trị ban đầu @eq:exu-system, @eq:exu-initial có đúng một nghiệm trên $[t_0 - h, t_0 + h]$ với các giá trị trong $\bar B(\mathbf{x}_0, r)$. Các phép lặp Picard hội tụ đều tới nghiệm đó.
:::

::: proof
Hộp $R$ compact, nên @lem:exu-compact-lipschitz cho một hằng số Lipschitz $L$ của $\mathbf{f}$ trên $R$. Theo @thm:cmap-picard-local, có đúng một nghiệm $\mathbf{x}_+$ trên $[t_0, t_0 + h]$ với các giá trị trong hình cầu. N3 dùng chuẩn max; với một chuẩn khác, cùng chứng minh đó vẫn đúng, vì nó chỉ dùng bất đẳng thức tam giác và cận cho chuẩn của một tích phân.

Với phía bên trái, đặt $\mathbf{g}(s, \mathbf{y}) = -\mathbf{f}(2t_0 - s, \mathbf{y})$ trên hộp phản xạ. Nó có cùng cận $M$ và cùng hằng số $L$. Theo quy tắc dây chuyền, một ánh xạ $\mathbf{x}$ trên $[t_0 - h, t_0]$ giải bài toán cho $\mathbf{f}$ khi và chỉ khi $\mathbf{y}(s) = \mathbf{x}(2t_0 - s)$ giải $\mathbf{y}' = \mathbf{g}(s, \mathbf{y})$, $\mathbf{y}(t_0) = \mathbf{x}_0$ trên $[t_0, t_0 + h]$. Vậy có đúng một nghiệm $\mathbf{x}_-$ trên $[t_0 - h, t_0]$ với các giá trị trong hình cầu.

Cho $\mathbf{x}$ bằng $\mathbf{x}_-$ trên $[t_0 - h, t_0]$ và bằng $\mathbf{x}_+$ trên $[t_0, t_0 + h]$. Cả hai thỏa phương trình tích phân @eq:exu-integral trên các khoảng của chúng, nên $\mathbf{x}$ thỏa nó trên $[t_0 - h, t_0 + h]$. Nó liên tục, nên nó là một nghiệm theo @lem:ode-integral-equation. Một nghiệm trên toàn khoảng với các giá trị trong hình cầu thu hẹp thành các nghiệm trên hai nửa, và đó là $\mathbf{x}_-$ và $\mathbf{x}_+$. Các phép lặp hội tụ trên mỗi nửa theo N3, nên chúng hội tụ trên toàn khoảng.
:::

::: lean thm:exu-picard-lindelof
:::

Cận $h \le r/M$ có một hình ảnh. Một nghiệm xuất phát tại $\mathbf{x}_0$ và di chuyển với tốc độ $\lVert \mathbf{x}' \rVert \le M$ khi nó còn ở trong hộp. Trong thời gian $|t - t_0|$, nó di chuyển nhiều nhất một quãng $M|t - t_0|$, nên nó không thể rời hình cầu trước khi $|t - t_0| = r/M$. @fig:exu-picard-box cho thấy điều này với một phương trình: nghiệm nằm trong hình nón có các hệ số góc $\pm M$ quanh điểm ban đầu, và hình nón rời hộp qua các cạnh của nó khi $r/M < a$.

::: figure fig:exu-picard-box {fig=n4-exu-picard-box width=0.75}
Định lý cho $y' = y^2$, $y(0) = 1$ với $a = 1$ và $r = 1$. Hộp $R = [-1, 1] \times [0, 2]$ cho $M = 4$, nên $h = \tfrac14$. Các đường nét đứt là $y = 1 \pm 4t$, và nghiệm $y = 1/(1 - t)$ (màu nhấn) nằm trong hình nón tô bóng giữa chúng. Định lý hứa hẹn nghiệm trên $[-\tfrac14, \tfrac14]$. Nghiệm tồn tại trên $(-\infty, 1)$, và nó rời hộp tại $t = \tfrac12$.
:::

::: example ex:exu-box-quadratic (Khoảng cho $y' = y^2$)
Xét $y' = y^2$, $y(0) = 1$ trên $U = \mathbb{R}^2$. Một hộp với $a > 0$ và $r > 0$ cho $M = (1 + r)^2$ và $h = \min(a, r/(1 + r)^2)$. Hàm $r/(1 + r)^2$ đạt giá trị lớn nhất $\tfrac14$ tại $r = 1$, nên không cách chọn hộp nào cho giá trị lớn hơn $h = \tfrac14$. Nghiệm $1/(1 - t)$ tồn tại trên $(-\infty, 1)$. Định lý chỉ thấy một hộp, và nó không thể thấy rằng nghiệm còn tiếp tục. @sec:exu-maximal kéo dài nghiệm từ hộp này sang hộp khác.
:::

## Tính duy nhất trên mọi khoảng chung

Định lý cho tính duy nhất trong số các nghiệm có giá trị trong hình cầu. Một nghiệm trên một khoảng ngắn nằm trong hình cầu theo lập luận về tốc độ, nhưng một nghiệm trên một khoảng dài có thể rời khỏi nó, và khi đó định lý không nói gì. Bất đẳng thức Grönwall cho tính duy nhất mà không cần hình cầu.

::: lemma lem:exu-uniqueness (Tính duy nhất)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên $U$. Cho $\mathbf{x}$ và $\mathbf{y}$ là các nghiệm của @eq:exu-system trên các khoảng $J_1$ và $J_2$, và giả sử $\mathbf{x}(\tau) = \mathbf{y}(\tau)$ tại một $\tau \in J_1 \cap J_2$. Khi đó $\mathbf{x} = \mathbf{y}$ trên $J_1 \cap J_2$.
:::

::: proof
Tập $J = J_1 \cap J_2$ là một khoảng chứa $\tau$. Cho $t_1 > \tau$ là một điểm của $J$; ta chứng minh $\mathbf{x}(t_1) = \mathbf{y}(t_1)$. Các điểm ở bên trái $\tau$ được suy ra bằng phép phản xạ của chứng minh trước.

Tập $K = \{ (t, \mathbf{x}(t)) : \tau \le t \le t_1 \} \cup \{ (t, \mathbf{y}(t)) : \tau \le t \le t_1 \}$ là hợp các ảnh của hai ánh xạ liên tục trên $[\tau, t_1]$. Vậy nó là một tập con compact của $U$ (@thm:mcont-compact-image). Với mỗi $t$, các điểm $(t, \mathbf{x}(t))$ và $(t, \mathbf{y}(t))$ nằm trong $K$, nên @lem:exu-compact-lipschitz cho một số $L$ với
$$ \lVert \mathbf{f}(t, \mathbf{x}(t)) - \mathbf{f}(t, \mathbf{y}(t)) \rVert \le L \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \qquad (\tau \le t \le t_1) . $$
Đặt $u(t) = \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert$. Các phương trình tích phân cho $\mathbf{x}$ và $\mathbf{y}$ xuất phát từ cùng một giá trị tại $\tau$ cho
$$ u(t) = \Big\lVert \int_\tau^t \big( \mathbf{f}(s, \mathbf{x}(s)) - \mathbf{f}(s, \mathbf{y}(s)) \big) \, ds \Big\rVert \le L \int_\tau^t u(s) \, ds . $$
Hàm $u$ liên tục và $u \ge 0$, nên bất đẳng thức Grönwall với $C = 0$ (@thm:gronwall) cho $u = 0$ trên $[\tau, t_1]$.
:::

Bổ đề này là lý do khiến điều kiện Lipschitz quan trọng. Sự tồn tại chỉ cần tính liên tục, như @sec:exu-peano chỉ ra. Tính duy nhất cần nhiều hơn, và nếu thiếu nó thì các nghiệm có thể tách ra.

Có hai trường hợp của định lý không cần hộp. Nếu $\mathbf{f}$ liên tục trên $J \times \mathbb{R}^n$ với một khoảng $J$ và thỏa một điều kiện Lipschitz trên mỗi dải $[a, b] \times \mathbb{R}^n$ với $[a, b] \subseteq J$, thì @thm:cmap-picard-lindelof cho một nghiệm trên mỗi đoạn $[a, b]$ như vậy chứa $t_0$. Theo bổ đề, các nghiệm này trùng nhau ở nơi các khoảng của chúng giao nhau, nên chúng xác định một nghiệm trên toàn bộ $J$. Điều này áp dụng cho các hệ tuyến tính $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ với các hệ số liên tục trên $J$, mà Chương 5 nghiên cứu, và cho con lắc trên $\mathbb{R}$.

::: example ex:exu-picard-pendulum (Các phép lặp Picard cho con lắc)
Với con lắc @eq:exu-pendulum và $\mathbf{x}(0) = (0, 1)$, các phép lặp bắt đầu từ hằng $(0, 1)$. Phép lặp thứ nhất là $\varphi_1(t) = (t, 1)$, vì $x_2 = 1$ và $\sin 0 = 0$. Phép lặp thứ hai là $\varphi_2(t) = \big( t, 1 - \int_0^t \sin s \, ds \big) = (t, \cos t)$. Phép lặp thứ ba là $\varphi_3(t) = (\sin t, \cos t)$, vì $\int_0^t \cos s \, ds = \sin t$ và $\int_0^t \sin s \, ds = 1 - \cos t$. Đây là nghiệm của con lắc tuyến tính $\theta'' = -\theta$, và với $t$ nhỏ, nó gần nghiệm thật. Các phép lặp hội tụ trên mọi khoảng, nhờ hằng số Lipschitz toàn cục $L = 1$, nhưng hội tụ chậm khi khoảng dài: cận của N3 có thừa số $e^{2L(b - a)}$.
:::

::: check chk:exu-local
1. Với $y' = 1 + y^2$, $y(0) = 0$, tính khoảng $[-h, h]$ của @thm:exu-picard-lindelof cho hộp với $a = 2$ và $r = 1$. Giá trị $r$ nào cho $h$ lớn nhất?
2. Tại sao nghiệm của @thm:exu-picard-lindelof trên $[t_0 - h, t_0 + h]$ trùng với mọi nghiệm khác của cùng bài toán trên khoảng chung, kể cả một nghiệm rời khỏi hình cầu?
3. Các hàm $y = 0$ và $y = t^3$ đều giải $y' = 3y^{2/3}$, $y(0) = 0$. Giả thiết nào của @lem:exu-uniqueness không thỏa?
:::
