---
title: "Các đường cong với những điểm cho trước"
source: content/G7-algebraic-varieties/06-plane-curves/08-pcrv-systems.md
source_hash: "36fae99f"
translator: agent
reviewed_by: ""
---


## Đếm điều kiện

Một đường conic đi qua năm điểm, nếu không có bốn điểm nào trong số đó nằm trên một đường thẳng (@prop:pvar-five-points). Mỗi điểm cho một phương trình tuyến tính với sáu hệ số. Một điểm kép cho nhiều phương trình hơn, vì các đạo hàm cấp một cũng phải triệt tiêu.

Đặt $S_d$ là không gian các dạng bậc $d$ theo $x, y, z$, cùng với $0$. Theo @eq:pcrv-dimension số chiều của nó là $\frac{1}{2}(d + 1)(d + 2)$. Các đường cong bậc $d$ là các điểm của không gian xạ ảnh $\mathbb{P}(S_d)$.

::: definition def:pcrv-system (Hệ tuyến tính)
Cho $W \subseteq S_d$ là một không gian con tuyến tính với $W \ne 0$. Tập các đường cong cho bởi các phần tử khác không của $W$ là một **hệ tuyến tính các đường cong phẳng** bậc $d$. *Số chiều* của nó là $\dim W - 1$. Một hệ tuyến tính có số chiều $1$ là một *chùm*. Một *điểm cơ sở* là một điểm nằm trên mọi đường cong của hệ.
:::

::: lean def:pcrv-system
:::

Một chùm gồm các đường cong $sF + tG$ với $[s : t] \in \mathbb{P}^1$, trong đó $F$ và $G$ là hai đường cong khác nhau trong chùm. Các điểm cơ sở của nó là các điểm chung của $F$ và $G$. Qua bất kỳ điểm $p$ nào khác có đúng một đường cong của chùm đi qua, vì $sF(p) + tG(p) = 0$ có một nghiệm $[s : t]$.

::: proposition prop:pcrv-conditions (Các điều kiện từ những điểm bội) {lean="none: Mathlib has the homogeneous components of polynomials, but not the count of the linear conditions that a multiple point puts on forms of degree d"}
Cho $p_1, \dots, p_r$ là các điểm khác nhau của $\mathbb{P}^2$, và cho $m_1, \dots, m_r \ge 0$ và $d \ge 1$ là các số nguyên. Cho $W \subseteq S_d$ gồm $0$ và mọi dạng $F$ với $m_{p_i}(F) \ge m_i$ với mọi $i$.

1. $W$ là một không gian con tuyến tính của $S_d$, và đối chiều của nó nhiều nhất là $\sum_i \frac{1}{2}m_i(m_i + 1)$.
2. Với một điểm có $m_1 \le d + 1$ đối chiều đúng bằng $\frac{1}{2}m_1(m_1 + 1)$.
:::

::: proof
Trước hết lấy một điểm $p$ và đặt $m = m_1$. Theo @prop:pcrv-invariant ta có thể chọn tọa độ với $p = [0 : 0 : 1]$, vì một phép đổi tọa độ cho một đẳng cấu tuyến tính của $S_d$. Viết
$$ F = \sum_{i + j \le d} c_{ij}\,x^iy^jz^{d - i - j} . $$
Khi đó $m_p(F) \ge m$ nghĩa là $c_{ij} = 0$ với mọi $i + j < m$. Đây là các phương trình tuyến tính cho những hệ số khác nhau. Có $l + 1$ cặp với $i + j = l$. Nếu $m \le d + 1$ thì mọi cặp này ứng với các hệ số của $F$, vậy đối chiều là
$$ 1 + 2 + \cdots + m = \tfrac{1}{2}m(m + 1) . $$
Nếu $m > d + 1$ thì chỉ còn $F = 0$. Đối chiều khi đó là $\frac{1}{2}(d + 1)(d + 2)$, nhỏ hơn $\frac{1}{2}m(m + 1)$.

Với nhiều điểm $W$ là giao của các không gian ứng với từng điểm. Đối chiều của một giao nhiều nhất là tổng các đối chiều.
:::

Vậy $W \ne 0$ ngay khi $\frac{1}{2}(d + 1)(d + 2) > \sum_i \frac{1}{2}m_i(m_i + 1)$.

::: pitfall pit:pcrv-dependent (Các điều kiện có thể phụ thuộc lẫn nhau)
Với nhiều điểm bất đẳng thức có thể là ngặt. Lấy các đường conic có điểm kép tại hai điểm $p \ne q$. Phép đếm cho $6$ điều kiện, và $\dim S_2 = 6$. Nhưng $L^2$ là một đường conic như vậy, trong đó $L$ là đường thẳng đi qua $p$ và $q$. Không có đường nào khác: theo @prop:pcrv-lines $L$ là một thành phần, và đường thẳng còn lại cũng đi qua cả hai điểm. Vậy đối chiều là $5$.
:::

::: example ex:pcrv-grid (Các đường bậc ba đi qua chín điểm)
Cho $\operatorname{char} k \ne 2$, và lấy chín điểm $(a, b)$ với $a, b \in \{-1, 0, 1\}$. Không gian $S_3$ có số chiều $10$. Vậy ta chờ đợi một đường bậc ba đi qua chín điểm. Nhưng cả $x^3 - xz^2$ lẫn $y^3 - yz^2$ đều triệt tiêu tại cả chín điểm, và chúng không tỉ lệ với nhau.

Không có đường nào khác ngoài chùm của chúng. Cho $f$ có bậc nhiều nhất $3$ và triệt tiêu tại chín điểm. Trừ đi các bội của $x^3 - x$ và $y^3 - y$, sao cho không còn các số hạng $x^3$ và $y^3$. Với $b \in \{-1, 0, 1\}$ cố định đa thức $f(x, b)$ có bậc nhiều nhất $2$ và ba không điểm, vậy nó bằng $0$. Vậy mỗi hệ số của $f$, xem như một đa thức theo $x$, là một đa thức theo $y$ bậc nhiều nhất $2$ có ba không điểm. Do đó $f = 0$. Chín điểm chỉ cho $8$ điều kiện.
:::

@fig:pcrv-pencil cho thấy một vài đường bậc ba này.

::: figure fig:pcrv-pencil {fig=g7-pcrv-pencil width=0.62}
Sáu đường cong của chùm $s(x^3 - x) + t(y^3 - y)$, vẽ nét đứt khi $st < 0$. Tất cả đều đi qua chín điểm của lưới.
:::

Trong Chương 7 ta chứng minh nhiều hơn: mọi đường bậc ba đi qua tám trong số các điểm này cũng đi qua điểm thứ chín.

## Một điểm có bội kém bậc một đơn vị

Một đường cong bất khả quy bậc $d \ge 2$ không có điểm bội $d$, vì một dạng bậc $d$ theo hai biến là một tích các đường thẳng. Bội $d - 1$ thì có thể: với $d = 3$ ta được các đường bậc ba kỳ dị của @thm:pcrv-cubics.

::: proposition prop:pcrv-monoid (Một điểm có bội kém bậc một đơn vị) {lean="none: Mathlib has no rational curves in P^2 and no lines through a point of multiplicity d - 1 as a parametrization"}
Cho $F$ là một đường cong bất khả quy bậc $d \ge 2$ có một điểm $p$ bội $d - 1$. Khi đó $V(F)$ là một đường cong hữu tỉ.
:::

::: proof
Đặt $p$ tại $[0 : 0 : 1]$. Khi đó $F = z\,A(x, y) + B(x, y)$ với các dạng $A$ bậc $d - 1$ và $B$ bậc $d$. Cả hai khác không, vì $F$ bất khả quy, $d \ge 2$, và $m_p(F) = d - 1$. Chúng không có nhân tử chung. Bây giờ cho $[s : t] \in \mathbb{P}^1$. Đường thẳng đi qua $p$ theo hướng $(s, t)$ gồm $p$ và các điểm $[s : t : c]$. Một điểm như vậy nằm trên $F$ khi và chỉ khi $c\,A(s, t) + B(s, t) = 0$. Nếu $A(s, t) \ne 0$ thì có đúng một nghiệm $c$. Vậy ta định nghĩa
$$ \varphi : \mathbb{P}^1 \to V(F) , \qquad \varphi([s : t]) = [\,sA(s, t) : tA(s, t) : -B(s, t)\,] . $$ {#eq:pcrv-monoid}
Ba dạng này có cùng bậc $d$. Chúng không có không điểm chung, vì $A$ và $B$ không có. Vậy $\varphi$ là một cấu xạ, và ảnh của nó nằm trong $V(F)$ vì
$$ F(sA, tA, -B) = -B \cdot A(sA, tA) + B(sA, tA) = -BA^{d - 1}A + A^dB = 0 . $$
Ánh xạ hữu tỉ $[x : y : z] \mapsto [x : y]$ từ $V(F)$ đến $\mathbb{P}^1$ là một ánh xạ ngược ở nơi $A \ne 0$ và $(x, y) \ne (0, 0)$. Vậy $V(F)$ và $\mathbb{P}^1$ là song hữu tỉ.
:::

Vậy các đường thẳng đi qua $p$ tham số hóa đường cong (@fig:pcrv-monoid).

::: figure fig:pcrv-monoid {fig=g7-pcrv-monoid width=0.6}
Đường bậc bốn $x^4 + y^4 = xy(x + y)$ với điểm bội ba của nó. Mỗi đường thẳng đi qua điểm này gặp đường cong tại nhiều nhất một điểm nữa.
:::

::: example ex:pcrv-monoid (Một đường bậc bốn có một điểm bội ba)
Cho $\operatorname{char} k \ne 2$. Đường bậc bốn của @fig:pcrv-monoid là $zA + B$ với $A = -xy(x + y)$ và $B = x^4 + y^4$. Các dạng $A$ và $B$ không có nhân tử chung, vì $B$ khác $0$ tại $(1, 0)$, $(0, 1)$ và $(1, -1)$. Vậy đường bậc bốn này bất khả quy. Trong tọa độ afin, đường thẳng $y = tx$ cho
$$ x = \frac{t(1 + t)}{1 + t^4} , \qquad y = \frac{t^2(1 + t)}{1 + t^4} . $$
Ba tiếp tuyến tại điểm bội ba là các đường thẳng ứng với $t = 0$ và $t = -1$, và đường thẳng $x = 0$. Với $t^4 = -1$ điểm nằm ở vô cực, và nó không thực.
:::

Vậy mọi đường bậc ba kỳ dị bất khả quy đều hữu tỉ. Ngược lại, đường bậc ba trơn của @prop:mrat-cubic-not-rational thì không.

::: check chk:pcrv-systems
1. Ta có bao nhiêu đường bậc năm có một điểm bội ba tại một điểm $p$ cho trước? Cho biết số chiều của hệ tuyến tính.
2. Hai đường conic không có thành phần chung xác định một chùm. Có thể mọi đường cong của nó đều kỳ dị không? Hãy thử $x^2$ và $y^2$ với $\operatorname{char} k \ne 2$.
3. Dùng @eq:pcrv-monoid để tìm một tham số hóa của $y^2z = x^3$.
:::
