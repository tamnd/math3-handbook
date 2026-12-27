---
title: Không gian mêtric Lawvere
source: content/F14-monoidal-categories/07-enriched-categories/03-enrc-lawvere.md
source_hash: "f11eb589"
translator: agent
reviewed_by: ""
---

Thị trấn của @sec:enrc-opening có một khoảng cách không đối xứng. Nếu một con đường bị đóng, có thể có một quảng trường không đến được nữa, tức là ở khoảng cách $\infty$. Một mêtric theo nghĩa của N3 (@def:ms-metric-space) cấm cả hai điều này. Những điều kiện nào trên một khoảng cách đến từ định nghĩa của một phạm trù, và những điều kiện nào là thêm vào?

## Cơ sở

Phạm trù $[0, \infty]$ có các vật là các số $u$ với $0 \le u \le \infty$, và có một cấu xạ $u \to v$ khi và chỉ khi $u \ge v$. Nó là phạm trù monoidal với $u \otimes v = u + v$ và $I = 0$, trong đó $u + \infty = \infty$. Mọi biểu đồ đều giao hoán, vì có nhiều nhất một cấu xạ giữa hai vật. Vậy phép cộng là một tích monoidal đối xứng, với $\sigma$ là đẳng thức $u + v = v + u$.

Thứ tự bị đảo ngược, nên hãy đọc các từ sau đây một cách cẩn thận. Tích của một họ là cận trên đúng của nó: $w \ge \sup u_i$ khi và chỉ khi $w \ge u_i$ với mọi $i$. Một đối tích là một cận dưới đúng. Mọi giới hạn và đối giới hạn đều tồn tại, vì trong một thứ tự chúng là các tích và các đối tích.

Cơ sở này cũng đóng (@def:mcc-closed). Ta tìm số $[u, v]$ sao cho $w + u \ge v$ khi và chỉ khi $w \ge [u, v]$. Đó là số $w$ nhỏ nhất thỏa $w + u \ge v$. Ta viết
$$ [u, v] = (v - u)^+ = \max(v - u, 0) \quad \text{với } u < \infty , \qquad [\infty, v] = 0 . $$ {#eq:enrc-hom}
Khi $u = \infty$, mỗi $w \ge 0$ đều thỏa $w + \infty \ge v$, nên $w$ nhỏ nhất là $0$. Vậy trong cả chương này, $(v - \infty)^+ = 0$ với mọi $v$, kể cả khi $v = \infty$, và $(\infty - u)^+ = \infty$ khi $u < \infty$.

## Các không gian

::: definition def:enrc-lawvere (Không gian mêtric Lawvere)
Một **không gian mêtric Lawvere** là một tập $X$ với một hàm $d \colon X \times X \to [0, \infty]$ sao cho $d(x, x) = 0$ và $d(x, z) \le d(x, y) + d(y, z)$ với mọi $x$, $y$, $z$ trong $X$.
:::

::: proposition prop:enrc-metric (Các không gian dưới dạng phạm trù làm giàu)
Đặt $X(x, y) = d(x, y)$, khoảng cách *từ* $x$ *đến* $y$.

1. Các phạm trù nhỏ làm giàu trên $([0, \infty], +, 0)$ là các không gian mêtric Lawvere.
2. Các hàm tử làm giàu $X \to Y$ là các ánh xạ $h$ thỏa $d(h(x), h(y)) \le d(x, y)$ với mọi $x$, $y$, tức là các ánh xạ không giãn.
3. Có một phép biến đổi tự nhiên làm giàu $h \Rightarrow k$ khi và chỉ khi $d(h(x), k(x)) = 0$ với mọi $x$, và khi đó chỉ có một phép như thế.
4. Một không gian mêtric Lawvere là một không gian mêtric khi và chỉ khi $d$ hữu hạn và đối xứng, và $d(x, y) = 0$ chỉ khi $x = y$.
:::

::: proof
Một đơn vị $j_x \colon 0 \to X(x, x)$ là bất đẳng thức $0 \ge d(x, x)$, nên $d(x, x) = 0$. Một phép hợp thành $X(y, z) \otimes X(x, y) \to X(x, z)$ là $d(y, z) + d(x, y) \ge d(x, z)$. Các đẳng thức @eq:enrc-axioms đúng, vì có nhiều nhất một cấu xạ giữa hai vật. Trong phần 2, các cấu xạ $h_{x, y}$ là các bất đẳng thức đã nêu, và trong phần 3, một cấu xạ $0 \to Y(h(x), k(x))$ là $0 \ge d(h(x), k(x))$. Mọi đẳng thức lại đúng. Phần 4 so sánh hai danh sách điều kiện.
:::

::: example ex:enrc-town (Thị trấn)
Viết sáu con đường thành một bảng $w$, với $w = \infty$ ở chỗ không có đường và $w(x, x) = 0$. Các thời gian $t(x, y)$ của các chuyến đi tốt nhất tạo thành một không gian mêtric Lawvere có bốn điểm (@fig:enrc-town). Hai con đường $7$ phút và $9$ phút không nằm trên chuyến đi tốt nhất nào. Nói chung, $t$ là hàm lớn nhất thỏa $t \le w$ và hai quy tắc của @def:enrc-lawvere (@exr:enrc-graph-distance). Gói Go `enriched` tính $t$ từ $w$.
:::

::: figure fig:enrc-town {fig=f14-enrc-town width=0.95}
Bên trái: sáu đường một chiều với thời gian tính bằng phút. Hai con đường nét đứt chậm hơn một đường vòng. Bên phải: thời gian của các chuyến đi tốt nhất, từ quảng trường của hàng đến quảng trường của cột. Hai ô được tô nhỏ hơn thời gian $7$ và $9$ của hai con đường.
:::

::: example ex:enrc-numbers (Các số có hướng)
Trên $\mathbb{R}$, đặt $d(x, y) = (y - x)^+$. Đi lên tốn đúng bằng độ cao, còn đi xuống thì miễn phí. Bất đẳng thức tam giác đúng vì $z - x = (y - x) + (z - y)$ và $(u + v)^+ \le u^+ + v^+$. Ta gọi không gian này là *đường thẳng một chiều*. Theo cùng cách đó, $[0, \infty]$ trở thành một không gian mêtric Lawvere với $d(u, v) = [u, v]$, và @thm:enrc-self sẽ giải thích điều này.
:::

## Số lớn nhất thay cho tổng

Thứ tự $[0, \infty]$ có một tích monoidal thứ hai, $u \otimes v = \max(u, v)$, cũng với vật đơn vị $0$. Một phạm trù làm giàu trên $([0, \infty], \max, 0)$ là một tập với $d(x, x) = 0$ và $d(x, z) \le \max(d(x, y), d(y, z))$. Cùng với ba điều kiện thêm, đây là một không gian [[ultrametric|siêu mêtric]] (@def:ms-ultrametric), ví dụ $\mathbb{Q}$ với khoảng cách $p$-adic. Hom trong của $\max$ thì khác: $[u, v] = v$ khi $u < v$ và $[u, v] = 0$ khi $u \ge v$.

::: check chk:enrc-lawvere
1. Trên $\mathbb{R}$, $d(x, y) = (y - x)^2$ có phải là một mêtric Lawvere không? Còn $d(x, y) = \sqrt{|x - y|}$ thì sao?
2. Tính $(3 - 5)^+$, $(5 - \infty)^+$ và $(\infty - \infty)^+$, mỗi số là số $w$ nhỏ nhất thỏa $w + u \ge v$.
3. Tìm tích và đối tích của các số $1/n$, $n \ge 1$, trong $[0, \infty]$.
:::
