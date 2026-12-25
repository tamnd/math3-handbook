---
title: "Khi nghiệm bị vỡ"
source: content/N9-partial-differential-equations/02-transport-characteristics/04-pfo-breaking.md
source_hash: "06b2dd18"
translator: agent
reviewed_by: ""
---

Xét phương trình
$$ u_t + a(u) \, u_x = 0 , \qquad u(x, 0) = g(x) , $$ {#eq:pfo-conservation}
trên đường thẳng, với $a$ và $g$ thuộc lớp $C^1$ trên $\mathbb{R}$. Theo @ex:pfo-implicit, giá trị $g(\xi)$ đi dọc theo đường thẳng $x = \xi + a(g(\xi))t$. Tốc độ của một giá trị phụ thuộc vào chính giá trị đó.

Nếu $a \circ g$ tăng, các đường thẳng tỏa ra xa nhau. Nếu $a \circ g$ giảm ở đâu đó, một giá trị nhanh hơn xuất phát phía sau một giá trị chậm hơn, và nó đuổi kịp giá trị kia. @fig:pfo-breaking cho thấy các đường thẳng với $a(u) = u$ và $g(x) = \frac{1}{1 + x^2}$.

::: figure fig:pfo-breaking {fig=n9-pfo-breaking width=0.8}
Các đường thẳng đặc trưng của $u_t + uu_x = 0$ với $g(x) = \frac{1}{1 + x^2}$. Không có hai đường nào gặp nhau trước thời điểm $T = 1.5396$. Sau thời điểm đó, các đường kề nhau cắt nhau trong vùng tô đậm, vùng này bắt đầu tại điểm $(\sqrt3, T)$.
:::

Khi nào các đường kề nhau gặp nhau? Điểm tại thời điểm $t$ trên đường thẳng xuất phát từ $\xi$ là
$$ \Phi_t(\xi) = \xi + t F(\xi) , \qquad F = a \circ g . $$ {#eq:pfo-phi}
Chừng nào $\Phi_t'(\xi) = 1 + tF'(\xi) > 0$, ánh xạ $\Phi_t$ còn giữ thứ tự của các điểm. Thời điểm đầu tiên mà điều này không còn đúng với một $\xi$ nào đó là $-1/F'(\xi)$, với $F'(\xi)$ âm nhất.

::: theorem thm:pfo-breaking (Thời điểm vỡ) {lean="none: Mathlib has no method of characteristics for a quasilinear first-order equation and no time of breaking"}
Cho $a, g \in C^1(\mathbb{R})$, cho $F = a \circ g$, và cho $m = \inf_{\xi \in \mathbb{R}} F'(\xi)$, ở đó cho phép $m = -\infty$. Đặt $T = \infty$ nếu $m \ge 0$, $T = -\frac1m$ nếu $-\infty < m < 0$, và $T = 0$ nếu $m = -\infty$.

1. Nếu $T > 0$ thì @eq:pfo-conservation có đúng một nghiệm $u$ lớp $C^1$ trên $\mathbb{R} \times [0, T)$. Nghiệm này thỏa mãn $u(\Phi_t(\xi), t) = g(\xi)$ với mọi $\xi \in \mathbb{R}$ và $0 \le t < T$.
2. Nếu $T < \infty$ và $T' > T$ thì @eq:pfo-conservation không có nghiệm lớp $C^1$ nào trên $\mathbb{R} \times [0, T')$.
3. Nếu $0 < T < \infty$ thì với $0 \le t < T$, nghiệm của phần 1 thỏa mãn
$$ \inf_{x \in \mathbb{R}} \frac{\partial}{\partial x} a\big( u(x, t) \big) = -\frac{1}{T - t} . $$ {#eq:pfo-slope}
:::

::: proof
Kế hoạch có ba bước.

1. Chứng tỏ rằng một nghiệm $C^1$ trên một dải bất kỳ là hằng dọc theo các đường thẳng @eq:pfo-lines. Điều này cho tính duy nhất.
2. Với $t < T$, chứng tỏ rằng $\Phi_t$ là một song ánh của $\mathbb{R}$, và định nghĩa $u$ bởi $u(\Phi_t(\xi), t) = g(\xi)$.
3. Lấy đạo hàm đồng nhất thức này theo $\xi$. Nó cho thấy không có nghiệm $C^1$ nào đi quá $T$, và nó cho độ dốc.

Bước 1. Cho $u$ là một nghiệm $C^1$ trên $\mathbb{R} \times [0, T_1)$ với $0 < T_1 \le \infty$. Cố định $\xi$, cho $\ell(t) = \xi + tF(\xi)$ là đường thẳng xuất phát từ $\xi$, và đặt $w(t) = u(\ell(t), t)$. Phương trình cho $u_t = -a(u)u_x$, nên
$$ w' = u_t + F(\xi) u_x = \big( F(\xi) - a(w) \big) \, u_x(\ell(t), t) . $$
Đây là một phương trình vi phân thường $w' = q(t) \big( F(\xi) - a(w) \big)$ với hàm liên tục $q(t) = u_x(\ell(t), t)$. Vế phải của nó thuộc lớp $C^1$ theo $w$. Hằng số $w = g(\xi)$ là một nghiệm, vì $F(\xi) = a(g(\xi))$, và nó có cùng giá trị $g(\xi)$ tại $t = 0$. Theo tính duy nhất (@lem:exu-uniqueness)
$$ u(\Phi_t(\xi), t) = g(\xi) \qquad (\xi \in \mathbb{R} , \; 0 \le t < T_1) . $$ {#eq:pfo-carried}

Bước 2. Cho $T > 0$ và $0 \le t < T$. Nếu $m \ge 0$ thì $\Phi_t' = 1 + tF' \ge 1$. Nếu $m < 0$ thì $\Phi_t' \ge 1 + tm = 1 - \frac tT > 0$. Trong cả hai trường hợp, $\Phi_t'$ có một cận dưới dương, nên $\Phi_t$ tăng ngặt và không bị chặn theo cả hai hướng. Nó là một song ánh của $\mathbb{R}$. Cùng với @eq:pfo-carried, điều này chứng minh rằng có nhiều nhất một nghiệm trên $\mathbb{R} \times [0, T)$.

Về sự tồn tại, xét $\Psi(\xi, t) = (\Phi_t(\xi), t)$. Ánh xạ này thuộc lớp $C^1$ trên $\mathbb{R}^2$, và nó ánh xạ $\mathbb{R} \times [0, T)$ một đối một lên chính nó. Định thức của đạo hàm của nó bằng $1 + tF'(\xi) > 0$ ở đó. Theo @thm:inverse-function, $\Psi$ có một ánh xạ ngược lớp $C^1$ gần mỗi điểm của dải này, và ánh xạ ngược địa phương này ánh xạ các điểm có $t \ge 0$ vào các điểm có $t \ge 0$. Vậy trên dải, nó trùng với ánh xạ ngược toàn cục. Ta viết ánh xạ ngược toàn cục là $(x, t) \mapsto (\xi(x, t), t)$; khi đó $\xi(x, t)$ thuộc lớp $C^1$ trên $\mathbb{R} \times [0, T)$. Đặt $u(x, t) = g(\xi(x, t))$. Khi đó $u$ thuộc lớp $C^1$, $u(x, 0) = g(x)$ và $u(\Phi_t(\xi), t) = g(\xi)$. Lấy đạo hàm đẳng thức này theo $t$ với $\xi$ cố định:
$$ u_t + F(\xi) u_x = 0 \quad \text{tại } (\Phi_t(\xi), t) , \qquad F(\xi) = a(g(\xi)) = a(u) . $$
Vậy @eq:pfo-conservation đúng tại mọi điểm của dải. Điều này chứng minh phần 1.

Bước 3. Cho $T < \infty$, và giả sử $u$ là một nghiệm $C^1$ trên $\mathbb{R} \times [0, T')$ với $T' > T$. Theo định nghĩa của $T$, có một $\xi$ với $F'(\xi) < 0$ và $t_1 = -1/F'(\xi) < T'$. Lấy đạo hàm @eq:pfo-carried theo $\xi$ tại $t = t_1$:
$$ u_x(\Phi_{t_1}(\xi), t_1) \, \big( 1 + t_1 F'(\xi) \big) = g'(\xi) . $$ {#eq:pfo-ux}
Biểu thức trong ngoặc bằng $0$, nên $g'(\xi) = 0$. Nhưng khi đó $F'(\xi) = a'(g(\xi)) g'(\xi) = 0$, mâu thuẫn. Điều này chứng minh phần 2.

Với phần 3, áp dụng $a$ vào @eq:pfo-carried: $a(u(\Phi_t(\xi), t)) = F(\xi)$. Lấy đạo hàm theo $\xi$, với $0 \le t < T$:
$$ \frac{\partial}{\partial x} a(u) \Big|_{(\Phi_t(\xi), t)} = \frac{F'(\xi)}{1 + tF'(\xi)} . $$ {#eq:pfo-slope-formula}
Hàm $p \mapsto \frac{p}{1 + tp}$ liên tục và tăng trên $[m, \infty)$, vì $1 + tm > 0$ và đạo hàm của nó là $(1 + tp)^{-2}$. Vậy cận dưới đúng theo $\xi$ là $\frac{m}{1 + tm} = \frac{-1/T}{1 - t/T} = -\frac{1}{T - t}$.
:::

Với $a(u) = u$, phần 3 nói rằng độ dốc âm nhất của $u$ là $-\frac{1}{T - t}$. Với $0 < T < \infty$, các giá trị của $u$ nằm giữa $\inf g$ và $\sup g$, nhưng cận dưới đúng của độ dốc dần tới $-\infty$ khi $t \to T$. Vậy nghiệm không bùng nổ như nghiệm của $y' = y^2$; đồ thị của nó dốc dần lên không bị chặn.

::: definition def:pfo-catastrophe (Thảm họa gradient)
Cho $u$ là một nghiệm $C^1$ trên $\mathbb{R} \times [0, T)$ với $T < \infty$. Nghiệm này có một **thảm họa gradient** tại thời điểm $T$ nếu $u$ bị chặn, và $u_x$ không bị chặn trên $\mathbb{R} \times [t_0, T)$ với mọi $t_0 < T$.
:::

::: lean def:pfo-catastrophe
:::

Nếu $T$ hữu hạn và dương và $g$ bị chặn, nghiệm của @thm:pfo-breaking có một thảm họa gradient tại $T$. Thật vậy, $\frac{\partial}{\partial x} a(u) = a'(u)u_x$, và $a'$ bị chặn trên miền giá trị bị chặn của $g$. Vậy $u_x$ không bị chặn, theo @eq:pfo-slope.

::: example ex:pfo-breaking-bump (Một cái bướu bị vỡ)
Cho $a(u) = u$ và $g(x) = \frac{1}{1 + x^2}$. Ở đây $F' = g' = -\frac{2x}{(1 + x^2)^2}$ và
$$ g''(x) = \frac{6x^2 - 2}{(1 + x^2)^3} , $$
nên $g'$ đạt cực tiểu tại $\xi_0 = \frac{1}{\sqrt3}$. Giá trị cực tiểu là $m = -\frac{2}{\sqrt3} \cdot \frac{9}{16} = -\frac{3\sqrt3}{8}$, và
$$ T = \frac{8}{3\sqrt3} = 1.5396 . $$
Giá trị $g(\xi_0) = \frac34$ bị vỡ tại vị trí $x = \xi_0 + \frac34 T = \frac{1}{\sqrt3} + \frac{2}{\sqrt3} = \sqrt3$. @fig:pfo-steepening cho thấy năm biên dạng cho đến thời điểm này.
:::

::: figure fig:pfo-steepening {fig=n9-pfo-steepening width=0.9}
Nghiệm của @ex:pfo-breaking-bump tại các thời điểm $0$, $0.4$, $0.8$, $1.2$ và $T = 1.5396$. Sườn trước của bướu dốc dần, và tại thời điểm $T$ tiếp tuyến của nó tại $x = \sqrt3$ thẳng đứng. Độ cao vẫn bằng $1$.
:::

::: example ex:pfo-breaking-sine (Một sóng sin bị vỡ)
Cho $a(u) = u$ và $g(x) = \sin x$. Khi đó $m = \min \cos \xi = -1$ và $T = 1$. Cực tiểu đạt tại $\xi_0 = \pi$, và tại các điểm cách đó $2\pi k$ với $k$ nguyên. Vì $g(\pi) = 0$, điểm vỡ $x = \pi$ không di chuyển. Theo @eq:pfo-slope-formula, độ dốc tại $x = \pi$ là $\frac{-1}{1 - t}$, bằng $-2$ tại $t = \frac12$ và bằng $-10$ tại $t = 0.9$.
:::

Điều gì xảy ra tại chính thời điểm $T$? Nếu cận dưới đúng $m$ đạt được tại một $\xi_0$ nào đó, thì theo @eq:pfo-slope-formula, độ dốc của $a(u)$ dọc theo đường thẳng xuất phát từ $\xi_0$ dần tới $-\infty$. Vậy $u$ không có mở rộng lớp $C^1$ đến $t = T$ tại điểm $\Phi_T(\xi_0)$. Cả hai ví dụ đều thuộc trường hợp này. Nếu $m$ không đạt được, độ dốc chỉ trở nên lớn ở rất xa, và nghiệm có thể thuộc lớp $C^1$ trên dải đóng $\mathbb{R} \times [0, T]$. Theo phần 2, nghiệm vẫn kết thúc ở đó.

::: pitfall pit:pfo-crossing (Vẽ biên dạng quá $T$)
Với $t > T$, các điểm $(\xi + tg(\xi), g(\xi))$ vẫn tạo thành một đường cong trơn trong mặt phẳng $(x, u)$. Đường cong này chồm ra phía trước, như một con sóng nước đang vỡ, và có ba độ cao phía trên một số điểm $x$. Đường cong này không phải đồ thị của một hàm, nên nó không phải là một nghiệm. Chương 10 thay phần chồm ra bằng một bước nhảy và tìm tốc độ của bước nhảy đó.
:::

::: check chk:pfo-breaking
1. Tìm $T$ cho $u_t + uu_x = 0$ với $g(x) = \arctan x$ và với $g(x) = -\arctan x$.
2. Cho $a(u) = u^2$ và $g(x) = \frac{1}{1 + x}$ gần $x = 0$. Các giá trị di chuyển theo hướng nào, và biên dạng có dốc dần ở đó không?
3. Cho $a(u) = u$ và $g(x) = -x^3$. Chứng tỏ rằng không có nghiệm $C^1$ nào trên $\mathbb{R} \times [0, T')$ với bất kỳ $T' > 0$ nào.
:::
