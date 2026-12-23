---
title: Các tập ổn định của một điểm bất động
source: content/N10-dynamical-systems/03-stable-manifolds/01-stm-stable-sets.md
source_hash: "83a82fc2"
translator: agent
reviewed_by: ""
---

Một điểm yên ngựa của một ánh xạ hút một số điểm và đẩy các điểm khác. Định lý Hartman-Grobman cho biết những điểm nào: gần điểm yên ngựa, một phép đồng phôi biến các điểm có quỹ đạo dần tới nó lên không gian con ổn định của đạo hàm. Mục này đặt tên cho các tập này đối với ánh xạ, chỉ ra cách tập toàn cục được ghép từ một mảnh địa phương, và giải chi tiết một ví dụ trong đó tập ổn định là một parabol.

## Tập ổn định và tập không ổn định

Trong suốt chương, $f$ là một vi phôi $C^1$ từ một tập mở $W \subseteq \mathbb{R}^n$ lên một tập mở, và $p \in W$ là một điểm bất động của $f$. Như với dòng (@def:lzn-stable-set), *tập ổn định* của $p$ là
$$ W^s(p) = \{ x : f^k(x) \text{ xác định với mọi } k \ge 0 \text{ và } f^k(x) \to p \} , $$
và *tập không ổn định* $W^u(p)$ là tập ổn định của $p$ đối với $f^{-1}$. Với một lân cận $U$ của $p$, *tập ổn định địa phương* $W^s_U(p)$ là tập các điểm $x \in U$ với $f^k(x) \in U$ với mọi $k \ge 0$. *Tập không ổn định địa phương* $W^u_U(p)$ là tập ổn định địa phương của $f^{-1}$.

Cả hai tập đều bất biến: nếu $x \in W^s(p)$, thì $f(x)$ và, khi nó xác định, $f^{-1}(x)$ nằm trong $W^s(p)$. Với một ánh xạ tuyến tính hyperbolic $A$, @prop:hgr-splitting nói rằng $W^s(0) = E^s$ và $W^u(0) = E^u$. Với một điểm hút, $W^s(p)$ là miền hút và chứa một lân cận của $p$ (@prop:hgr-sink), và $W^u(p) = \{ p \}$.

Tập địa phương là phần có thể nghiên cứu gần $p$, và tập toàn cục được ghép từ nó. Viết $f^{-k}(S)$ cho tập các điểm $x$ sao cho $f(x), \dots, f^k(x)$ xác định và $f^k(x) \in S$.

::: proposition prop:stm-global (Toàn cục từ địa phương)
Cho $U$ là một lân cận của $p$ sao cho $f^k(x) \to p$ với mọi $x \in W^s_U(p)$. Khi đó
$$ W^s(p) = \bigcup_{k \ge 0} f^{-k}\big( W^s_U(p) \big) , $$ {#eq:stm-global}
và hợp này tăng. Điều tương tự đúng cho $W^u(p)$, với $f^k$ thay cho $f^{-k}$, khi $f^{-k}(x) \to p$ với mọi $x \in W^u_U(p)$.
:::

::: proof
Cho $x \in W^s(p)$. Vì $f^k(x) \to p$ và $U$ là một lân cận của $p$, có một $N$ với $f^k(x) \in U$ với mọi $k \ge N$, nên $f^N(x) \in W^s_U(p)$. Ngược lại, nếu $f^N(x) \in W^s_U(p)$, thì $f^{N + k}(x) \to p$ theo giả thiết về $U$, nên $x \in W^s(p)$. Hợp này tăng vì $f$ biến $W^s_U(p)$ vào chính nó, nên $f^{-k}(W^s_U(p)) \subseteq f^{-(k+1)}(W^s_U(p))$. Khẳng định cho $W^u(p)$ là khẳng định cho $f^{-1}$.
:::

Không thể bỏ giả thiết về $U$: nếu $U$ chứa một điểm bất động thứ hai $q$, thì $q \in W^s_U(p)$ nhưng $q \notin W^s(p)$. Với một điểm bất động hyperbolic, @thm:stm-unstable-manifold cho các lân cận nhỏ $U$ thỏa giả thiết này, trên đó các tập địa phương là các đồ thị. Khi đó các tập toàn cục là các hợp tăng của các ảnh của một đồ thị. Chúng có thể uốn cong, gấp nếp và quay lại gần $p$, như trong @fig:stm-opening, nên tập toàn cục không nhất thiết là một đồ thị trên bất cứ thứ gì.

## Một tập ổn định là một parabol

::: proposition prop:stm-parabola (Một parabol làm tập ổn định)
Ánh xạ
$$ f(x, y) = \Big( \frac{x}{2}, \ 2y - \frac74 x^2 \Big) $$ {#eq:stm-parabola-map}
có một điểm yên ngựa tại $0$, với tập ổn định $W^s(0) = \{ (x, y) : y = x^2 \}$ và tập không ổn định $W^u(0) = \{ (0, y) : y \in \mathbb{R} \}$.
:::

::: proof
Đạo hàm tại $0$ là $\operatorname{diag}(\frac12, 2)$, nên $0$ là một điểm yên ngựa với $E^s$ là trục $x$ và $E^u$ là trục $y$. Cho $w(x, y) = y - x^2$. Khi đó
$$ w(f(x, y)) = 2y - \frac74 x^2 - \frac14 x^2 = 2 (y - x^2) = 2 \, w(x, y) . $$ {#eq:stm-parabola-doubling}
Nếu $w(x, y) \ne 0$, thì $w(f^k(x, y)) = 2^k w(x, y)$ không bị chặn, nên $f^k(x, y)$ không dần tới $0$. Nếu $w(x, y) = 0$, thì $f^k(x, y) = (x/2^k, x^2/4^k) \to 0$. Vậy $W^s(0)$ là parabol. Ánh xạ ngược là $f^{-1}(x, y) = (2x, \, \frac12 y + \frac72 x^2)$. Tọa độ thứ nhất của nó nhân đôi, nên một quỹ đạo lùi chỉ có thể dần tới $0$ nếu $x = 0$, và trên trục $y$, $f^{-1}(0, y) = (0, y/2)$ dần tới $0$.
:::

Hàm $w$ còn làm được nhiều hơn. Ánh xạ $h(x, y) = (x, \, y - x^2)$ là một vi phôi của mặt phẳng, và @eq:stm-parabola-doubling nói rằng $h \circ f = A \circ h$ với $A = \operatorname{diag}(\frac12, 2)$. Vậy $f$ liên hợp với phần tuyến tính của nó trên toàn mặt phẳng, bởi một ánh xạ trơn biến parabol lên $E^s$. Parabol tiếp xúc với $E^s$ tại $0$, như định lý đa tạp ổn định sẽ dự đoán, nhưng nó không phải là $E^s$ (@fig:stm-parabola).

::: figure fig:stm-parabola {fig=n10-stm-parabola width=0.62}
Các quỹ đạo của $f(x, y) = (x/2, \, 2y - \frac74 x^2)$. Các điểm trên parabol $y = x^2$ (màu nhấn) di chuyển dọc theo nó vào điểm yên ngựa tại $0$. Các điểm ở trên và ở dưới parabol tiến lại gần trục $y$, tập không ổn định, và khoảng cách $y - x^2$ nhân đôi sau mỗi bước.
:::

Trong ví dụ này, tập ổn định là một đường cong trơn toàn cục, cho bởi một công thức. Nói chung, cả hai điều đó đều không đúng. Ba mục tiếp theo chứng minh rằng tập ổn định địa phương của một điểm bất động hyperbolic là một đĩa trơn tiếp xúc với $E^s$. Tập toàn cục là hợp các nghịch ảnh của nó, và @sec:stm-homoclinic cho thấy hợp đó có thể hỗn loạn đến mức nào.

::: check chk:stm-stable-sets
1. Với ánh xạ của @eq:stm-parabola-map, tính ba bước của các quỹ đạo của $(2, 4)$ và của $(2, 3)$, và các giá trị của $y - x^2$ dọc theo chúng.
2. Chứng minh rằng tập ổn định của một điểm hút là tập mở.
3. Cho $f(x) = \frac12 x + \frac12 x^3$ trên $\mathbb{R}$, một vi phôi. Tìm các điểm bất động của nó và $W^s(0)$, $W^u(1)$ và $W^u(-1)$.
:::
