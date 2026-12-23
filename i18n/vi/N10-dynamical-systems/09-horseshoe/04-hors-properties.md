---
title: Các tính chất của tập hyperbolic
source: content/N10-dynamical-systems/09-horseshoe/04-hors-properties.md
source_hash: "23dce9fd"
translator: agent
reviewed_by: ""
---

Một điểm bất động hyperbolic có một đa tạp ổn định địa phương và một đa tạp không ổn định địa phương (@thm:stm-unstable-manifold). Một tập hyperbolic có chúng tại mỗi điểm của nó, và trong móng ngựa chúng ghép với nhau như các đường của một lưới. Mục này phát biểu kết quả tổng quát, tính cụ thể cho móng ngựa, và chứng minh rằng các quỹ đạo gần nhau trong một móng ngựa tách xa nhau.

## Đa tạp ổn định và không ổn định địa phương

Với $\varepsilon > 0$ và một điểm $p$, *tập ổn định địa phương* và *tập không ổn định địa phương* là
$$ \begin{gathered} W^s_\varepsilon(p) = \{ q : d(f^n(q), f^n(p)) \le \varepsilon \text{ với mọi } n \ge 0 \} , \\ W^u_\varepsilon(p) = \{ q : d(f^{-n}(q), f^{-n}(p)) \le \varepsilon \text{ với mọi } n \ge 0 \} . \end{gathered} $$ {#eq:hors-local-sets}

::: proposition prop:hors-local-manifolds (Đa tạp địa phương của một tập hyperbolic)
Cho $\Lambda$ là một tập hyperbolic của một vi phôi $C^1$ $f$. Có một $\varepsilon > 0$ sao cho với mỗi $p \in \Lambda$ tập $W^s_\varepsilon(p)$ là một đĩa nhúng $C^1$ đi qua $p$, tiếp xúc với $E^s_p$, và $d(f^n(q), f^n(p)) \to 0$ theo hàm mũ với mỗi $q$ trong nó. Điều tương tự đúng cho $W^u_\varepsilon(p)$, với $E^u_p$ và $f^{-1}$. Các đĩa phụ thuộc liên tục vào $p$.
:::

Kết quả này được phát biểu không có chứng minh; xem [@katok1995, Chapter 6]. Với một điểm bất động hyperbolic nó là @thm:stm-unstable-manifold, và chứng minh cho một tập chạy biến đổi đồ thị của Chương 3 dọc theo quỹ đạo của $p$, với một phép tách khác nhau tại mỗi điểm. Tính liên tục theo $p$ đến từ tính liên tục của phép tách trong @thm:hors-hyperbolic.

## Cấu trúc tích địa phương

::: definition def:hors-local-product (Cấu trúc tích địa phương)
Một tập hyperbolic $\Lambda$ có một **cấu trúc tích địa phương** nếu có $\delta, \varepsilon > 0$ sao cho với mọi $p, q \in \Lambda$ với $d(p, q) < \delta$ tập $W^s_\varepsilon(p) \cap W^u_\varepsilon(q)$ là một điểm duy nhất, viết là $[p, q]$, và điểm này nằm trong $\Lambda$.
:::

Điểm $[p, q]$ có tương lai của $p$ và quá khứ của $q$: quỹ đạo thuận của nó đi theo quỹ đạo thuận của $p$, và quỹ đạo ngược của nó đi theo quỹ đạo ngược của $q$. Với móng ngựa mọi điều này đều tường minh. Dùng chuẩn max, và vì $f$ chỉ được định nghĩa trên $S$, lấy các tập @eq:hors-local-sets trong số các điểm có quỹ đạo ở lại trong $S$ trong suốt thời gian chúng được theo dõi.

::: example ex:hors-local-product (Cấu trúc tích của móng ngựa)
Cho $0 < \varepsilon < \frac13$ và $p = (x_p, y_p) \in \Lambda$. Một điểm $q = (x_q, y_q)$ có quỹ đạo thuận ở lại trong $S$ thì có $x_q \in C$ theo @prop:hors-product-cantor. Nếu $x_q \ne x_p$, các tọa độ thứ nhất $T^n(x_q)$ và $T^n(x_p)$ rời xa nhau theo thừa số $3$ khi chúng còn nằm trong cùng một phần ba của $[0, 1]$. Sau đó chúng nằm trong các phần ba khác nhau, cách nhau ít nhất $\frac13$. Vậy $q \in W^s_\varepsilon(p)$ buộc $x_q = x_p$. Ngược lại, nếu $x_q = x_p$, hai điểm nằm trong cùng các dải tại mọi thời điểm, và khoảng cách giữa các tọa độ thứ hai co lại theo thừa số $3$ ở mỗi bước. Do đó
$$ W^s_\varepsilon(p) = \{ x_p \} \times \big( [y_p - \varepsilon, y_p + \varepsilon] \cap [0, 1] \big) , \qquad W^u_\varepsilon(q) = \big( [x_q - \varepsilon, x_q + \varepsilon] \cap [0, 1] \big) \times \{ y_q \} , $$
đẳng thức thứ hai theo cùng lập luận với $f^{-1}$. Nếu $\lVert p - q \rVert \le \varepsilon$, hai đoạn thẳng gặp nhau tại một điểm duy nhất
$$ [p, q] = (x_p, y_q) \in C \times C = \Lambda . $$
Vậy $\Lambda$ có một cấu trúc tích địa phương, với $\delta = \varepsilon$. Theo mã, nhờ @thm:hors-horseshoe-conjugacy, $[p, q]$ có mã $\ldots q_{-2} q_{-1} . p_0 p_1 \ldots$, là quá khứ của $q$ nối với tương lai của $p$.
:::

Trong $\Sigma_2^{\mathbb{Z}}$ luôn có thể nối quá khứ của một dãy với tương lai của một dãy khác, và đây là lý do móng ngựa có cấu trúc này. Không phải mọi tập hyperbolic đều có nó. Một điểm bất động hyperbolic cùng với quỹ đạo của một điểm đồng luân hoành là một tập hyperbolic. Tuy vậy, gần điểm bất động, móc của hai điểm thích hợp của quỹ đạo là một điểm đồng luân mới, không nằm trong tập. Các tập hyperbolic có một cấu trúc tích địa phương chính là các tập là tập bất biến lớn nhất trong một lân cận nào đó của chính chúng [@katok1995].

## Tính giãn cách

Các điểm của một móng ngựa không thể bám đuổi nhau mãi mãi: hai quỹ đạo khác nhau tách xa nhau, trong tương lai hoặc trong quá khứ, một khoảng cố định. Đây là tính giãn cách (@def:sst-expansive), mà Chương 4 đã chứng minh cho ánh xạ con mèo với hằng số $\frac14$ (@prop:sst-expansive).

::: proposition prop:hors-expansive (Móng ngựa có tính giãn cách)
1. Cho $g$ là một phép đồng phôi của một không gian mêtric compact $X$, liên hợp với phép dịch hai phía trên $\Sigma_N^{\mathbb{Z}}$. Khi đó $g$ có tính giãn cách.
2. Móng ngựa $f$ trên $\Lambda$ có tính giãn cách, với mọi hằng số $c < \frac13$ theo chuẩn max.
:::

::: proof
1. Nếu $s \ne t$ trong $\Sigma_N^{\mathbb{Z}}$ khác nhau tại vị trí $i$, thì $\sigma^i(s)$ và $\sigma^i(t)$ khác nhau tại vị trí $0$, nên $d(\sigma^i(s), \sigma^i(t)) \ge 1$. Cho $h \colon X \to \Sigma_N^{\mathbb{Z}}$ là một phép liên hợp, với $h \circ g = \sigma \circ h$. Vì $X$ compact, $h$ liên tục đều, và có một $c > 0$ với $d(h(x), h(y)) < 1$ khi $d(x, y) \le c$. Nếu $d(g^n(x), g^n(y)) \le c$ với mọi $n \in \mathbb{Z}$, thì $d(\sigma^n(h(x)), \sigma^n(h(y))) < 1$ với mọi $n$, nên $h(x) = h(y)$ và $x = y$.
2. Cho $p \ne q$ trong $\Lambda$. Nếu $x_p \ne x_q$, lập luận của @ex:hors-local-product tìm được một $n \ge 0$ với $\lVert f^n(p) - f^n(q) \rVert \ge \frac13$. Nếu $y_p \ne y_q$, cùng lập luận đó với $f^{-1}$ tìm được một $n \le 0$.
:::

Phần 1 cho một hằng số nào đó, và phần 2 tìm được một hằng số tốt. Mọi tập hyperbolic đều có tính giãn cách, theo một lập luận tương tự với các đa tạp địa phương của @prop:hors-local-manifolds thay cho các tọa độ [@katok1995, Chapter 6]. Hằng số gần với $\varepsilon$ của các đa tạp địa phương. Hai quỹ đạo ở trong phạm vi $\varepsilon$ của nhau trong tương lai thì nằm trên cùng một đa tạp ổn định địa phương, và nếu chúng cũng như vậy trong quá khứ thì chúng nằm trên cùng một đa tạp không ổn định địa phương. Hai đĩa chỉ gặp nhau tại một điểm.

Tính chất cuối cùng của các tập hyperbolic là chúng còn tồn tại. Nếu $g$ gần $f$ theo nghĩa $C^1$, thì $g$ có một tập hyperbolic gần $\Lambda$ mà trên đó nó liên hợp với $f$ trên $\Lambda$ [@katok1995, Chapter 18]. Mục 9.5 chứng minh điều này cho móng ngựa của ánh xạ Hénon, nơi nó không tốn công hơn việc chứng minh móng ngựa tồn tại.

::: check chk:hors-properties
1. Cho $p = (0, 0)$ và $q = (\frac{1}{27}, \frac{2}{27})$ trong $\Lambda$. Tìm $[p, q]$ và $[q, p]$, và kiểm tra rằng cả hai nằm trong $\Lambda$.
2. Hai điểm $p$ và $q$ của $\Lambda$ có cùng mã tại các vị trí $-5, \ldots, 5$ và các ký hiệu khác nhau tại vị trí $6$. Chặn $\lVert p - q \rVert$, và chứng minh rằng $\lVert f^6(p) - f^6(q) \rVert \ge \frac13$.
3. Chứng minh của phần 1 của @prop:hors-expansive cho các hằng số nào đối với chính phép dịch, với $h$ là ánh xạ đồng nhất?
:::
