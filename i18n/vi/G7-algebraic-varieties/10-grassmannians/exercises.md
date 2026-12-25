---
title: "Bài tập"
source: content/G7-algebraic-varieties/10-grassmannians/exercises.md
source_hash: "2aab75b3"
translator: agent
reviewed_by: ""
---

Như mọi khi trong sách này, $k$ là một trường đóng đại số có đặc số bất kỳ, trừ khi bài tập nói khác.

::: exercise exr:grsm-two-lines {level=1}
Tìm các tọa độ Plücker của đường thẳng $x_0 = x_2$, $x_1 + x_3 = 0$ và của đường thẳng $x_0 = 0$, $x_1 + x_2 + x_3 = 0$ trong $\mathbb{P}^3$. Dùng dạng $B$ để quyết định xem hai đường thẳng có cắt nhau không.
:::

::: exercise exr:grsm-dimension {level=1}
Số chiều của $\mathrm{Gr}(3, 7)$ và số các tọa độ Plücker của nó là bao nhiêu? Với $r$ nào khác thì $\mathrm{Gr}(r, 7)$ có cùng số chiều?
:::

::: exercise exr:grsm-point-plane {level=1}
Cho $a = [1 : 0 : 2 : 0]$. Tìm ba phương trình tuyến tính theo các $p_{ij}$ cho mặt phẳng $\Pi_a$ trong $\mathbb{P}^5$, và kiểm tra rằng $Q$ bằng $0$ trên nó. Tập con nào của $\Pi_a$ ứng với các đường thẳng đi qua $a$ trong mặt phẳng $x_1 = 0$?
:::

::: exercise exr:grsm-f7 {level=1}
Tính số các đường thẳng của $\mathbb{P}^3$ trên $\mathbb{F}_7$ bằng các ô Schubert. Tính lại số đó bằng cách đếm các cặp gồm một điểm và một đường thẳng đi qua nó.
:::

::: exercise exr:grsm-dual {level=2}
Cho $0 < r < n$. Với $W \in \mathrm{Gr}(r, n)$ gọi $W^\perp$ là không gian các vectơ $y \in k^n$ có $\sum_j x_jy_j = 0$ với mọi $x \in W$. Chứng minh rằng $W \mapsto W^\perp$ là một đẳng cấu của các đa tạp $\mathrm{Gr}(r, n) \to \mathrm{Gr}(n - r, n)$. Nó làm gì với các mặt phẳng $\Pi_a$ và $\Pi_h$ khi $r = 2$ và $n = 4$?
:::

::: exercise exr:grsm-cone {level=2}
Cho $L$ là một đường thẳng trong $\mathbb{P}^3$ với các tọa độ Plücker $p$, và gọi $Y \subset \mathrm{Gr}(2, 4)$ là tập các đường thẳng cắt $L$ hoặc bằng $L$. Chứng minh rằng $Y$ bất khả quy, có số chiều $3$, và điểm $p$ là điểm kỳ dị duy nhất của nó.
:::

::: exercise exr:grsm-incidence {level=2}
Chứng minh phần 2 của @prop:grsm-incidence.
:::

::: exercise exr:grsm-quadric-line {level=2}
Cho $F \ne 0$ là một dạng bậc $2$ theo $x_0, \dots, x_3$. Không dùng cách đếm số chiều, hãy chứng minh rằng $V(F) \subset \mathbb{P}^3$ chứa một đường thẳng. Bắt đầu với một điểm $[p]$ của $V(F)$, và dùng $\beta(x, y) = F(x + y) - F(x) - F(y)$.
:::

::: exercise exr:grsm-full-flags {level=2}
Cho $n \ge 2$, và gọi $\mathrm{Fl}_n = \mathrm{Fl}(1, 2, \dots, n - 1; n)$ là đa tạp các cờ đầy đủ trong $k^n$.

1. Chứng minh rằng $\mathrm{Fl}_n$ bất khả quy và có số chiều $n(n - 1)/2$.
2. Chứng minh rằng $\mathbb{F}_q^n$ có $\prod_{j = 1}^n (q^j - 1)/(q - 1)$ cờ đầy đủ.
:::

::: exercise exr:grsm-ideal {level=3}
1. Chứng minh rằng dạng $Q$ bất khả quy trong $R = k[p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}]$, và $I(\mathrm{Gr}(2, 4)) = (Q)$.
2. Cho $u_0, \dots, u_3, v_0, \dots, v_3$ là các biến, và cho $\varphi : R \to k[u_0, \dots, v_3]$ là đồng cấu với $\varphi(p_{ij}) = u_iv_j - u_jv_i$. Chứng minh rằng $\ker \varphi = (Q)$. Vậy mọi hệ thức đa thức giữa sáu định thức con đều được suy ra từ hệ thức Plücker.
3. Tìm số chiều của không gian các dạng bậc $d$ trong $R$ modulo những dạng bằng $0$ trên $\mathrm{Gr}(2, 4)$.
:::

::: exercise exr:grsm-quadric-conics {level=3}
Cho $X = V(F) \subset \mathbb{P}^3$ với một dạng trơn $F$ bậc $2$.

1. Chứng minh rằng trong các tọa độ $(u, v)$ thích hợp phương trình của $X$ là $u_0v_1 = u_1v_0$. Đặc số có thể là $2$.
2. Chứng minh rằng $\mathcal{L}(X)$ là hợp của hai đường conic rời nhau, mỗi đường nằm trong mặt phẳng riêng của nó trong $\mathbb{P}^5$.
:::

::: exercise exr:grsm-chow {level=3}
Cho $C \subset \mathbb{P}^3$ là một đường cong đóng bất khả quy, và gọi $Z \subset \mathrm{Gr}(2, 4)$ là tập các đường thẳng cắt $C$. Gọi $R$ là vành của @exr:grsm-ideal.

1. Chứng minh rằng $Z$ là tập các không điểm trên $\mathrm{Gr}(2, 4)$ của một dạng $G \in R$, và mọi dạng trong $R$ bằng $0$ trên $Z$ là một bội của $G$ modulo $Q$.
2. Gọi $e$ là bậc của $G$. Chứng minh rằng mọi mặt phẳng $h$ trong một tập mở khác rỗng các mặt phẳng cắt $C$ tại đúng $e$ điểm. Để làm điều này, hãy so sánh $G$ trên một chùm tổng quát $(a, h)$ với các điểm của $C \cap h$.
:::

::: exercise exr:grsm-f2-cubic {level=3}
Tìm một dạng $F$ bậc $3$ theo bốn biến trên $\mathbb{F}_2$ sao cho $V(F)$ là một mặt trơn trên bao đóng đại số, nhưng không chứa đường thẳng nào sinh bởi hai điểm trên $\mathbb{F}_2$. Bắt đầu với một dạng bậc $3$ theo $x, y, z$ không có không điểm nào trong $\mathbb{P}^2(\mathbb{F}_2)$.
:::

::: exercise exr:grsm-closure {level=3}
Chứng minh phần 2 của @prop:grsm-closure: trong $\mathrm{Gr}(2, 4)$ bao đóng $X_I$ của ô $C_I$ là hợp của các ô $C_J$ với $J \ge I$.
:::

::: exercise exr:grsm-catalan {level=4 source=kleimanlaksov1972}
Cho $\operatorname{char} k = 0$ và $n \ge 2$. Với $n - 1 \ge a \ge b \ge 0$ gọi $\sigma_{a, b}$ là lớp của các đường thẳng $L$ trong $\mathbb{P}^n$ cắt $A$ và nằm trong $B$. Ở đây $A \subset B$ là các không gian con tuyến tính của $\mathbb{P}^n$ với $\dim A = n - 1 - a$ và $\dim B = n - b$. Dùng @thm:grsm-schubert.

1. Chứng minh rằng đây là các lớp của mọi đa tạp Schubert của $\mathrm{Gr}(2, n + 1)$, và đối chiều là $a + b$.
2. Chứng minh quy tắc $\sigma_{1, 0} \, \sigma_{a, b} = \sigma_{a + 1, b} + \sigma_{a, b + 1}$, trong đó một ký hiệu bằng $0$ nếu các chỉ số của nó không thỏa mãn $n - 1 \ge a \ge b \ge 0$.
3. Chứng minh rằng số các đường thẳng cắt $2(n - 1)$ không gian con tuyến tính tổng quát có đối chiều $2$ trong $\mathbb{P}^n$ là số Catalan $\frac{1}{n} \binom{2n - 2}{n - 1}$. Các số ứng với $n = 3$ và $n = 4$ là gì?
:::

::: exercise exr:grsm-quintic {level=4 source=eisenbudharris2016}
Cho $\operatorname{char} k = 0$, $n \ge 3$ và $d = 2n - 3$. Trong vành của @thm:grsm-schubert cho $\mathrm{Gr}(2, n + 1)$, viết $s = \sigma_{1, 0}$ và $p = \sigma_{1, 1}$ như trong @exr:grsm-catalan. Ta lấy điều sau đây từ lý thuyết mà không chứng minh. Số các đường thẳng trong một siêu mặt tổng quát bậc $d$ trong $\mathbb{P}^n$ là hệ số của lớp của một điểm trong
$$ \prod_{i = 0}^d \big( (d - i)\alpha + i\beta \big) , $$
trong đó đa thức đối xứng này theo $\alpha$ và $\beta$ được viết thành một đa thức theo $s = \alpha + \beta$ và $p = \alpha\beta$.

1. Chứng minh rằng số nhân tử của tích bằng số chiều của $\mathrm{Gr}(2, n + 1)$.
2. Chứng minh rằng phép nhân với $p$ có nghĩa là “nằm trong một siêu phẳng”. Nói cách khác, hệ số của lớp của một điểm trong $p \cdot f(s, p)$ đối với $\mathbb{P}^n$ bằng hệ số ấy trong $f(s, p)$ đối với $\mathbb{P}^{n - 1}$, nếu $f$ có bậc đúng.
3. Tìm số các đường thẳng trong một mặt bậc ba tổng quát trong $\mathbb{P}^3$.
4. Tìm số các đường thẳng trong một siêu mặt tổng quát bậc $5$ trong $\mathbb{P}^4$.
:::

::: exercise exr:grsm-random {level=2 compute=true}
1. Chọn nhiều lần bốn đường thẳng ngẫu nhiên của $\mathbb{P}^3$ trên $\mathbb{F}_p$, với $p = 2, 3, 11, 101$. Dùng @alg:grsm-transversals để tìm tỉ lệ của các trường hợp không có, có một, có hai và có vô hạn đường cắt chung. “Vô hạn” được hiểu là trên một bao đóng đại số của $\mathbb{F}_p$.
2. Bây giờ lấy bốn đường thẳng @eq:grsm-model, trong đó ma trận $A$ chạy qua tất cả $p^4$ ma trận trên $\mathbb{F}_p$. Tìm bằng tay số chính xác của mỗi trường hợp, và dùng chương trình để kiểm tra các số này với $p$ nhỏ.
:::

::: exercise exr:grsm-lean {level=1 lean=true}
Ánh xạ đưa một cặp $(u, v)$ các vectơ trong $K^4$ đến sáu định thức con của nó có ảnh nằm trong mặt bậc hai Klein, trên mọi vành giao hoán $K$. Hãy chứng minh điều này trong Lean. Các định thức con được viết bằng một hàm `m`.

```lean
import Mathlib.Tactic.Ring

example {K : Type*} [CommRing K] (u v : Fin 4 → K) :
    let m := fun i j => u i * v j - u j * v i
    m 0 1 * m 2 3 - m 0 2 * m 1 3 + m 0 3 * m 1 2 = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao bốn đường thẳng trong không gian thường có hai đường cắt chung, mặc dù một hình vẽ thực có thể không cho thấy đường nào.
- Thảo luận với nhóm của bạn: trên mặt bậc hai Klein, những câu hỏi nào về các điểm và các đường thẳng trong không gian trở nên dễ hơn, và những câu hỏi nào trở nên khó hơn?
- Dạy lại ý chính bằng lời của bạn: làm sao một mặt bậc ba với ba đường thẳng có thể chứng minh một điều về mọi mặt bậc ba?
- Dự án: lấy một bài toán như “có bao nhiêu đường thẳng cắt bốn đường thẳng cho trước” cho các mặt phẳng trong $\mathbb{P}^4$ hoặc các đường thẳng trong $\mathbb{P}^4$. Viết một chương trình giải nó trên một trường nhỏ, và so sánh các kết quả của chương trình với phép tính Schubert.
