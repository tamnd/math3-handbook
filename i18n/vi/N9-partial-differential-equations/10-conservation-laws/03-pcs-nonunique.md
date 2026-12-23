---
title: "Quá nhiều nghiệm"
source: content/N9-partial-differential-equations/10-conservation-laws/03-pcs-nonunique.md
source_hash: "04ca0091"
translator: agent
reviewed_by: ""
---

Xét phương trình Burgers với dữ kiện $0$ khi $x < 0$ và $1$ khi $x > 0$. Bước nhảy với tốc độ $\frac12$ là một nghiệm tích phân. Có một nghiệm tốt hơn. Các đường thẳng $x = \xi + tg(\xi)$ xuất phát từ các điểm $\xi < 0$ là thẳng đứng, còn các đường xuất phát từ $\xi > 0$ có tốc độ $1$. Chúng bỏ trống một hình nêm $0 < x < t$. Ta lấp đầy nó bằng các đường thẳng $x = ct$ với $0 < c < 1$ đi qua gốc tọa độ, và trên mỗi đường như vậy ta đặt giá trị có tốc độ $c$, tức là $u = c = \frac xt$. Đây là một nghiệm trong hình nêm, vì $-\frac{x}{t^2} + \frac xt \cdot \frac1t = 0$.

Ta làm điều này cho mọi thông lượng *lồi ngặt*. Ở đây điều đó có nghĩa là $f \in C^1(\mathbb{R})$ và $f'$ tăng ngặt. Khi đó mỗi tốc độ ứng với nhiều nhất một giá trị.

::: proposition prop:pcs-fan (Một quạt) {lean="none: needs the inverse of f' and integration by parts on a fan in the plane, which Mathlib does not have"}
Cho $f$ lồi ngặt và $u_- < u_+$. Cho $\varphi(\xi)$ bằng $u_-$ khi $\xi \le f'(u_-)$, bằng $u_+$ khi $\xi \ge f'(u_+)$, và bằng số $p$ với $f'(p) = \xi$ ở giữa hai khoảng đó. Khi đó $u(x, t) = \varphi\big( \frac xt \big)$ liên tục với $t > 0$, và nó là một nghiệm tích phân của @eq:pcs-law với dữ kiện $u_-$ khi $x < 0$ và $u_+$ khi $x > 0$.
:::

::: proof
Hàm ngược của hàm liên tục tăng $f'$ trên $[u_-, u_+]$ là liên tục và tăng, nên $\varphi$ liên tục và không giảm.

Đặt $m(\xi) = \xi\varphi(\xi) - f(\varphi(\xi))$. Ta chứng minh rằng $m$ khả vi với $m' = \varphi$. Với $\xi \ne \eta$, đặt $p = \varphi(\xi)$ và $r = \varphi(\eta)$. Nếu $p \ne r$ thì $f(r) - f(p) = c(r - p)$ với $c = f'(w)$ cho một $w$ nào đó nằm giữa $p$ và $r$, và
$$ m(\eta) - m(\xi) = \eta r - \xi p - c(r - p) = (\eta - \xi)p + (\eta - c)(r - p) . $$
Với $f'(u_-) \le \xi, \eta \le f'(u_+)$, số $c$ nằm giữa $\xi$ và $\eta$. Vậy số hạng cuối không vượt quá $|\eta - \xi||r - p|$, và $\frac{m(\eta) - m(\xi)}{\eta - \xi} \to p$ khi $\eta \to \xi$. Với $\xi \le f'(u_-)$, hàm này là $m = \xi u_- - f(u_-)$, có đạo hàm $u_-$, và tương tự với $\xi \ge f'(u_+)$. Các đạo hàm một phía khớp nhau tại hai biên.

Đặt $U(x, t) = t \, m\big( \frac xt \big)$ với $t > 0$. Hàm này thuộc lớp $C^1$ với
$$ U_x = \varphi\Big( \frac xt \Big) = u , \qquad U_t = m\Big( \frac xt \Big) - \frac xt \varphi\Big( \frac xt \Big) = -f(u) . $$
Với một hàm thử $\psi \in C^2$, ta lấy tích phân từng phần hai lần:
$$ \iint \big( u\psi_t + f(u)\psi_x \big) = \iint \big( U_x\psi_t - U_t\psi_x \big) = \iint U(-\psi_{tx} + \psi_{xt}) = 0 . $$
Một hàm thử $\psi \in C^1$ là giới hạn của các hàm đã làm trơn $\psi * \zeta_\varepsilon$, với các đạo hàm hội tụ đều, nên phương trình cũng đúng cho nó. Dữ kiện được nhận như trong @eq:pcs-data, vì $u = g$ khi $|x| \ge Ct$ với một hằng số $C$. Vậy @lem:pcs-start áp dụng được.
:::

Hàm này được gọi là một **sóng loãng**, hay một quạt. Trong một sóng như vậy, chất khí trở nên loãng hơn. @fig:pcs-fan so sánh nó với bước nhảy.

::: figure fig:pcs-fan {fig=n9-pcs-fan width=0.95}
Hai nghiệm tích phân của $u_t + uu_x = 0$ với dữ kiện $0$ khi $x < 0$ và $1$ khi $x > 0$, trong mặt phẳng $(x, t)$ với các đường đặc trưng mảnh. (a) Quạt: $u = \frac xt$ trong hình nêm tô bóng $0 < x < t$. (b) Bước nhảy dọc theo $x = \frac t2$ (nét đậm). Các đường thẳng bắt đầu tại bước nhảy. (c), (d) Đồ thị của hai nghiệm tại thời điểm $t = 2$.
:::

Còn nhiều nghiệm nữa. Với mỗi $0 < c < 1$, ta có thể lấy quạt từ $0$ đến $c$, rồi một bước nhảy từ $c$ đến $1$ với tốc độ $\frac{1 + c}{2}$, lớn hơn $c$. Ngay cả dữ kiện $g = 0$ cũng có vô số nghiệm tích phân (@exr:pcs-four-pieces). Một trong số đó là độ dốc $v_x$ của hàm $v = \min(0, |x| - \frac t2)$ trong @ex:phj-two-solutions.

## Những bước nhảy nào được phép

Hãy nhìn các đường đặc trưng. Qua một điểm $(x, t)$ bên cạnh bước nhảy của @ex:pcs-speeds, vốn đi xuống từ $1$ tới $0$, có một đường thẳng mà ta có thể lần ngược về $t = 0$. Vậy giá trị tại $(x, t)$ đến từ dữ kiện. Bên cạnh bước nhảy đi lên, đường thẳng dẫn ngược về chính bước nhảy tại một thời điểm $t > 0$. Giá trị ở đó không đến từ đâu cả. Trong @fig:pcs-entropy, cả hai trường hợp đều được vẽ.

::: figure fig:pcs-entropy {fig=n9-pcs-entropy width=0.95}
Các đường đặc trưng của phương trình Burgers tại một bước nhảy với tốc độ $\frac12$ (nét đậm). (a) Từ $u_- = 1$ xuống $u_+ = 0$: các đường đặc trưng đi vào bước nhảy từ cả hai phía. (b) Từ $u_- = 0$ lên $u_+ = 1$: chúng rời khỏi bước nhảy ở cả hai phía.
:::

Vậy ta đòi hỏi rằng các đường đặc trưng đi vào bước nhảy từ cả hai phía: các giá trị bên trái nhanh hơn bước nhảy, còn các giá trị bên phải chậm hơn,
$$ f'(u_-) \ge s \ge f'(u_+) . $$ {#eq:pcs-lax-condition}
Với $f$ lồi ngặt và $u_- \ne u_+$, số hạng đầu và số hạng cuối nói rằng $u_- > u_+$. Ngược lại, cho $u_- > u_+$. Khi đó $s = f'(w)$ với $u_- > w > u_+$, nên @eq:pcs-lax-condition đúng. Ta có **điều kiện entropy** cho $f$ lồi ngặt:
$$ u_- > u_+ \qquad \text{tại mỗi bước nhảy: bước nhảy phải đi xuống.} $$ {#eq:pcs-down}
Nếu $f$ lõm ngặt, tức là nếu $-f$ lồi ngặt, thì cùng lập luận đó cho $u_- < u_+$. Trong giao thông, một bước nhảy phải đi lên: người lái xe có thể gặp một hàng xe đột ngột, nhưng một hàng xe không tan ra ngay lập tức. Ở đèn xanh, bước nhảy từ $1$ xuống $0$ trở thành một quạt (@exr:pcs-green-light).

Một bước nhảy thỏa mãn điều kiện Rankine-Hugoniot và điều kiện entropy là một **sóng xung kích**.

Tên của điều kiện này đến từ động lực học chất khí. Một chất khí đi qua một sóng xung kích sẽ có entropy lớn hơn. Điều kiện này cho thời gian một chiều. Nếu $u(x, t)$ là nghiệm của phương trình Burgers thì $u(-x, T - t)$ cũng vậy, nhưng phép phản xạ này theo $x$ và $t$ biến một bước nhảy đi xuống thành một bước nhảy đi lên. Sau một sóng xung kích, quá khứ không thể khôi phục được: @ex:pcs-merge có hai dữ kiện khác nhau với cùng một nghiệm từ thời điểm $1$ trở đi.

::: check chk:pcs-nonunique
1. Viết ra quạt cho $f(u) = e^u$ với $u_- = 0$ và $u_+ = 1$.
2. Với một thông lượng tuyến tính $f(u) = bu$, @eq:pcs-lax-condition cho phép những bước nhảy nào?
3. Kiểm tra rằng quạt từ $0$ đến $c$ cùng với một bước nhảy từ $c$ đến $1$ là một nghiệm tích phân của phương trình Burgers.
:::
