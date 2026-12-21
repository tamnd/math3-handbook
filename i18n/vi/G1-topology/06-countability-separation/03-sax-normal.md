---
title: Không gian chuẩn tắc
source: content/G1-topology/06-countability-separation/03-sax-normal.md
source_hash: "3427a252"
translator: agent
reviewed_by: ""
---

Các không gian chuẩn tắc là nơi chứa các định lý của Chương 7. Bổ đề Urysohn dựng một hàm liên tục bằng $0$ trên một tập đóng và bằng $1$ trên một tập đóng khác, và định lý Tietze mở rộng các hàm liên tục từ các tập đóng. Vì vậy ta muốn có nhiều ví dụ về không gian chuẩn tắc. Mục này cho bốn lớp lớn.

::: theorem thm:sax-compact-normal (Không gian Hausdorff compact)
Một không gian Hausdorff compact là chuẩn tắc.
:::

::: proof
Một không gian Hausdorff là một không gian $T_1$. Cho $F$ và $G$ là hai tập đóng rời nhau. Cả hai đều compact theo @thm:tcpt-closed-subset. Với mỗi $y \in G$, @thm:tcpt-compact-closed cho các tập mở rời nhau $U_y \supseteq F$ và $V_y \ni y$. Hữu hạn tập $V_{y_1}, \dots, V_{y_k}$ phủ $G$. Đặt $U = U_{y_1} \cap \dots \cap U_{y_k}$ và $V = V_{y_1} \cup \dots \cup V_{y_k}$. Khi đó $U \supseteq F$ và $V \supseteq G$ là mở, và chúng không giao nhau, vì $V_{y_i}$ không giao $U_{y_i}$.
:::

::: lean thm:sax-compact-normal
:::

Chứng minh dùng tính compact hai lần: một lần bên trong @thm:tcpt-compact-closed cho các điểm của $F$, và một lần ở đây cho các điểm của $G$. Một không gian Lindelöf cho các phủ đếm được thay cho các phủ hữu hạn. Hợp đếm được các tập mở là mở, còn giao đếm được thì có thể không, nên chứng minh cần một bước mới.

::: theorem thm:sax-lindelof-normal (Không gian chính quy Lindelöf)
Một không gian chính quy Lindelöf là chuẩn tắc.
:::

::: proof
Cho $F$ và $G$ là hai tập đóng rời nhau của $X$. Với mỗi $x \in F$, @prop:sax-regular-nbhd cho một tập mở $U \ni x$ với $\overline{U}$ rời $G$. Các tập này cùng với $X \setminus F$ tạo thành một phủ mở của $X$, nên đếm được tập trong số đó, $U_1, U_2, \dots$, phủ $F$. Tương tự, các tập mở $V_1, V_2, \dots$ phủ $G$, và mỗi $\overline{V_n}$ không giao $F$. Đặt
$$U_n' = U_n \setminus (\overline{V_1} \cup \dots \cup \overline{V_n}), \qquad V_n' = V_n \setminus (\overline{U_1} \cup \dots \cup \overline{U_n}).$$
Các tập này là mở. Hợp $U'$ của các tập $U_n'$ chứa $F$, vì không $\overline{V_k}$ nào giao $F$, và tương tự hợp $V'$ của các tập $V_m'$ chứa $G$. Giả sử một điểm $z$ nằm trong $U_n'$ và trong $V_m'$, chẳng hạn với $n \le m$. Khi đó $z \in U_n \subseteq \overline{U_n}$, mà $\overline{U_n}$ đã bị bỏ khỏi $V_m'$, điều này không thể xảy ra. Trường hợp $m \le n$ cũng vậy. Vậy $U'$ và $V'$ rời nhau.
:::

::: lean thm:sax-lindelof-normal
:::

Theo @prop:sax-sorgenfrey và @thm:sax-second-countable, đường thẳng Sorgenfrey và mỗi không gian chính quy thỏa tiên đề đếm được thứ hai là các không gian Lindelöf. Đường thẳng Sorgenfrey là chính quy: một tập cơ sở $[a, b)$ là đóng, vì phần bù của nó là hợp của các tập mở $(-\infty, a)$ và $[b, \infty)$, nên @prop:sax-regular-nbhd đúng với $V = \overline{V} = [x, b)$. Vậy đường thẳng Sorgenfrey là chuẩn tắc.

::: theorem thm:sax-metric-normal (Không gian mêtric)
Một không gian mêtric là chuẩn tắc.
:::

::: proof
Một không gian mêtric là một không gian Hausdorff, nên nó là một không gian $T_1$. Theo phần 3 của @cor:mcont-closed-sets, các tập đóng rời nhau nằm trong các tập mở rời nhau.
:::

::: lean thm:sax-metric-normal
:::

Chứng minh trong N3 dùng các tập mở $\{ x : d(x, F) < d(x, G) \}$ và $\{ x : d(x, G) < d(x, F) \}$. Lớp cuối cùng không có mêtric. Một tập sắp thứ tự tốt có tôpô thứ tự của @def:tsp-order-topology, như $[0, \omega_1)$.

::: proposition prop:sax-well-ordered-normal (Tập sắp thứ tự tốt)
Một tập sắp thứ tự tốt với tôpô thứ tự của nó là chuẩn tắc.
:::

::: proof
Với $a < b$, ta viết $(a, b]$ cho tập các điểm $z$ với $a < z \le b$. Tập này mở: nó bằng $(a, b^+)$, với $b^+$ là điểm nhỏ nhất ở trên $b$, hoặc bằng tia mở các điểm ở trên $a$ khi $b$ là điểm lớn nhất. Một tôpô thứ tự là một không gian Hausdorff, nên $X$ là một không gian $T_1$.

Cho $F$ và $G$ là hai tập đóng rời nhau. Cho $a \in F$. Nếu $a$ là điểm nhỏ nhất của $X$, đặt $U_a = \{ a \}$, tập này mở. Nếu không, tập mở $X \setminus G$ chứa $a$, nên nó chứa một khoảng $(y_a, a]$ với $y_a < a$, và ta đặt $U_a = (y_a, a]$. Tương tự, với $b \in G$ đặt $V_b = \{ b \}$ hoặc $V_b = (z_b, b]$, một tập không giao $F$. Cho $U$ là hợp của các tập $U_a$ và $V$ là hợp của các tập $V_b$.

Giả sử một điểm $c$ nằm trong $U_a$ và trong $V_b$. Khi đó $a \ne b$; chẳng hạn $a < b$. Khi đó $c \le a < b$, nên $b$ không phải là điểm nhỏ nhất, và $z_b < c$. Vậy $a \in (z_b, b]$, nhưng tập này không giao $F$. Trường hợp $b < a$ cũng vậy, với $F$ và $G$ đổi cho nhau. Vậy $U$ và $V$ là hai tập mở rời nhau chứa $F$ và $G$.
:::

::: lean prop:sax-well-ordered-normal
:::

Vậy $[0, \omega_1)$ và $[0, \omega_1]$ là chuẩn tắc. Với $[0, \omega_1]$, điều này cũng suy ra từ @thm:sax-compact-normal, vì nó compact. Không gian $[0, \omega_1)$ không compact và không Lindelöf: các tập $[0, \alpha)$ với $\alpha < \omega_1$ phủ nó, và một họ đếm được các tập đó có cận trên đúng $\gamma$ đếm được, nên họ bỏ sót $\gamma$. Nó không có mêtric, vì theo @prop:tcpt-omega-one nó compact theo dãy nhưng không compact.

::: check chk:sax-normal
1. Chứng minh rằng một tập con đóng của một không gian Lindelöf là một không gian Lindelöf.
2. Cho hai tập đóng rời nhau của $\mathbb{R}$ có khoảng cách bằng $0$, và hai tập mở rời nhau chứa chúng.
3. Trong chứng minh của @thm:sax-lindelof-normal, vì sao ta bỏ $\overline{V_1} \cup \dots \cup \overline{V_n}$ khỏi $U_n$, mà không bỏ hợp của mọi tập $\overline{V_k}$?
:::
