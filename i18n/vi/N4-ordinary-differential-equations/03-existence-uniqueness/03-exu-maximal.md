---
title: Nghiệm cực đại
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/03-exu-maximal.md
source_hash: "d3173ab5"
translator: agent
reviewed_by: ""
---

Định lý địa phương cho một nghiệm trên một khoảng phụ thuộc vào một hộp. Một hộp lớn hơn, hoặc một hộp quanh một điểm muộn hơn của nghiệm, cho một khoảng dài hơn. Mục này ghép tất cả các mảnh đó thành một nghiệm trên khoảng lớn nhất có thể. Trong suốt mục, $\mathbf{f} \colon U \to \mathbb{R}^n$ liên tục và Lipschitz địa phương theo $\mathbf{x}$.

## Dán nghiệm

::: lemma lem:exu-gluing (Các nghiệm dán được với nhau)
Cho $\mathbf{x}$ và $\mathbf{y}$ là các nghiệm của @eq:exu-system trên các khoảng $J_1$ và $J_2$, và giả sử $\mathbf{x}(\tau) = \mathbf{y}(\tau)$ tại một $\tau \in J_1 \cap J_2$. Khi đó ánh xạ $\mathbf{z}$ trên $J_1 \cup J_2$ với $\mathbf{z} = \mathbf{x}$ trên $J_1$ và $\mathbf{z} = \mathbf{y}$ trên $J_2$ được định nghĩa tốt, và nó là một nghiệm.
:::

::: proof
Theo @lem:exu-uniqueness, $\mathbf{x} = \mathbf{y}$ trên $J_1 \cap J_2$, nên $\mathbf{z}$ được định nghĩa tốt. Hai khoảng giao nhau, nên $J_1 \cup J_2$ là một khoảng. Đặt $\mathbf{x}_0 = \mathbf{z}(\tau)$ và cho $t \in J_1 \cup J_2$. Nếu $t \in J_1$ thì khoảng giữa $\tau$ và $t$ nằm trong $J_1$, nơi $\mathbf{z} = \mathbf{x}$, và phương trình tích phân cho $\mathbf{x}$ cho
$$ \mathbf{z}(t) = \mathbf{x}_0 + \int_\tau^t \mathbf{f}(s, \mathbf{z}(s)) \, ds . $$
Nếu $t \in J_2$ thì điều tương tự đúng với $\mathbf{y}$. Vậy $\mathbf{z}$ thỏa phương trình tích phân trên $J_1 \cup J_2$. Trên mỗi khoảng giữa $\tau$ và một điểm $t$, ánh xạ $\mathbf{z}$ bằng $\mathbf{x}$ hoặc $\mathbf{y}$, nên nó liên tục ở đó, và do đó nó liên tục trên $J_1 \cup J_2$. Theo @lem:ode-integral-equation, $\mathbf{z}$ là một nghiệm.
:::

@fig:exu-gluing minh họa bổ đề cho $y' = y^2 - t$, ví dụ xuyên suốt của Chương 1. Hai nghiệm trên các khoảng chồng lên nhau nhận cùng một giá trị tại $t = 0$, và cùng nhau chúng cho một nghiệm trên hợp của các khoảng.

::: figure fig:exu-gluing {fig=n4-exu-gluing width=0.75}
Hai nghiệm của $y' = y^2 - t$ với $y(0) = 0.5$: một nghiệm trên $[-2, 0.5]$ (xanh lam, nét liền) và một nghiệm trên $[-0.5, 4]$ (cam, nét đứt). Các thanh dưới trục chỉ hai khoảng. Trên phần chung tô bóng $[-0.5, 0.5]$, các nghiệm trùng nhau, và cùng nhau chúng tạo thành một nghiệm trên $[-2, 4]$.
:::

## Nghiệm cực đại

::: definition def:exu-maximal (Nghiệm cực đại)
Một nghiệm $\mathbf{x} \colon J \to \mathbb{R}^n$ của @eq:exu-system là một **nghiệm cực đại** nếu không có nghiệm nào trên một khoảng $\tilde J \supsetneq J$ trùng với $\mathbf{x}$ trên $J$. Khi đó khoảng $J$ của nó là **khoảng cực đại** của nghiệm.
:::

::: lean def:exu-maximal
:::

Vậy một nghiệm cực đại không thể được kéo dài. Định lý tiếp theo nói rằng mỗi điểm của $U$ nằm trên đồ thị của đúng một nghiệm cực đại, và mọi nghiệm khác đi qua điểm đó là một phần của nó.

::: theorem thm:exu-maximal (Nghiệm cực đại)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên tập mở $U$, và cho $(t_0, \mathbf{x}_0) \in U$. Khi đó:

1. Có đúng một nghiệm cực đại $\mathbf{x}$ với $\mathbf{x}(t_0) = \mathbf{x}_0$.
2. Khoảng cực đại của nó là mở: $J = (\omega_-, \omega_+)$ với $-\infty \le \omega_- < t_0 < \omega_+ \le \infty$.
3. Mỗi nghiệm của bài toán @eq:exu-system, @eq:exu-initial là thu hẹp của $\mathbf{x}$ lên một khoảng con của $J$.
:::

::: proof
Cho $J$ là hợp các khoảng của mọi nghiệm của bài toán. Theo @thm:exu-picard-lindelof, có ít nhất một nghiệm, nên $J$ là một khoảng chứa $t_0$ và có nhiều hơn một điểm. Với $t \in J$, đặt $\mathbf{x}(t) = \mathbf{y}(t)$, với $\mathbf{y}$ là một nghiệm bất kỳ của bài toán xác định tại $t$. Hai nghiệm như vậy trùng nhau tại $t_0$, nên chúng trùng nhau tại $t$ theo @lem:exu-uniqueness, và $\mathbf{x}$ được định nghĩa tốt.

Với mỗi $t \in J$, lấy một nghiệm $\mathbf{y}$ của bài toán xác định tại $t$. Khoảng của nó chứa $t_0$ và $t$, và trên khoảng giữa chúng, $\mathbf{x} = \mathbf{y}$. Vậy $\mathbf{x}$ liên tục trên mỗi khoảng giữa $t_0$ và một điểm của $J$, do đó liên tục trên $J$, và nó thỏa phương trình tích phân @eq:exu-integral tại $t$. Theo @lem:ode-integral-equation, $\mathbf{x}$ là một nghiệm trên $J$. Mỗi nghiệm của bài toán có khoảng nằm trong $J$ và trùng với $\mathbf{x}$ ở đó, đây là phần 3.

Nghiệm $\mathbf{x}$ là cực đại: một nghiệm trên một khoảng lớn hơn trùng với $\mathbf{x}$ sẽ là một nghiệm của bài toán, và khoảng của nó sẽ nằm trong $J$. Một nghiệm cực đại thứ hai của bài toán là một thu hẹp của $\mathbf{x}$ theo phần 3, và vì nó cực đại nên nó chính là $\mathbf{x}$. Điều này chứng minh phần 1.

Với phần 2, giả sử $J$ chứa đầu mút phải $\omega_+$ của nó. Khi đó $(\omega_+, \mathbf{x}(\omega_+)) \in U$, và @thm:exu-picard-lindelof cho một nghiệm $\mathbf{y}$ trên $[\omega_+ - h, \omega_+ + h]$ với $\mathbf{y}(\omega_+) = \mathbf{x}(\omega_+)$. Theo @lem:exu-gluing, $\mathbf{x}$ và $\mathbf{y}$ dán thành một nghiệm của bài toán trên $J \cup [\omega_+, \omega_+ + h]$, khoảng này lớn hơn $J$. Điều này mâu thuẫn với định nghĩa của $J$. Đầu mút trái cũng vậy.
:::

Các đầu mút $\omega_-$ và $\omega_+$ phụ thuộc vào điểm ban đầu. Khi cần chỉ rõ điều này, ta viết $J(t_0, \mathbf{x}_0)$ cho khoảng cực đại. Định lý cho một hàm trên toàn bộ $U$: qua mỗi điểm có đúng một nghiệm cực đại. Đồ thị của hai nghiệm cực đại thì bằng nhau hoặc rời nhau, vì một điểm chung làm chúng thành các nghiệm của cùng một bài toán giá trị ban đầu. Vậy các đồ thị của các nghiệm cực đại lấp đầy $U$ mà không cắt nhau, như các nghiệm trong các trường hướng của Chương 1.

::: example ex:exu-quadratic-maximal (Các nghiệm cực đại của $y' = y^2$)
Với $y' = y^2$ trên $U = \mathbb{R}^2$ và $y(0) = c$, phép tách biến cho $y = c/(1 - ct)$ khi $c \ne 0$. Với $c > 0$, đây là một nghiệm trên $(-\infty, 1/c)$, và nó dần tới $\infty$ khi $t \to 1/c$, nên nó không thể được kéo dài qua $1/c$. Khoảng cực đại của nó là $(-\infty, 1/c)$. Với $c < 0$, khoảng cực đại là $(1/c, \infty)$, và với $c = 0$, nghiệm $y = 0$ sống trên $\mathbb{R}$. Công thức $c/(1 - ct)$ với $c > 0$ cũng xác định một hàm trên $(1/c, \infty)$. Hàm đó là một nghiệm cực đại khác, chẳng hạn đi qua điểm $(2/c, -c)$.
:::

Ví dụ này cho thấy hai cách mà công thức của một nghiệm có thể gây hiểu lầm. Nó chỉ cho khoảng sau khi ta tìm ra nơi nghiệm dừng lại, và nó có thể gộp hai nghiệm cực đại thành một biểu thức, như @pit:foe-general-solution đã cảnh báo.

::: check chk:exu-maximal
1. Tìm nghiệm cực đại của $y' = -y^2$, $y(0) = 1$, và khoảng cực đại của nó.
2. Cho $\mathbf{x}$ là một nghiệm cực đại trên $(\omega_-, \omega_+)$ và $t_1 \in (\omega_-, \omega_+)$. Tại sao $\mathbf{x}$ cũng là nghiệm cực đại đi qua $(t_1, \mathbf{x}(t_1))$?
3. Tại sao một khoảng cực đại không thể có dạng $(\omega_-, \omega_+]$?
:::
