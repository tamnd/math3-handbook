---
title: Mã hóa móng ngựa
source: content/N10-dynamical-systems/09-horseshoe/02-hors-coding.md
source_hash: "fa188063"
translator: agent
reviewed_by: ""
---

Mỗi điểm của $\Lambda$ đi qua các dải $V_0$ và $V_1$ theo một thứ tự nào đó, tới và lùi theo thời gian. Mục này chứng minh rằng thứ tự của các lần đi qua, một dãy hai phía gồm các số không và số một, đặt tên cho điểm, và rằng $f$ tác động lên các tên như phép dịch.

## Hành trình

::: definition def:hors-itinerary (Mã của một điểm)
*Mã* của một điểm $p \in \Lambda$ là dãy $h(p) = (s_k)_{k \in \mathbb{Z}}$ trong $\Sigma_2^{\mathbb{Z}}$ với $f^k(p) \in V_{s_k}$ với mọi $k \in \mathbb{Z}$.
:::

Mã được định nghĩa tốt, vì $f$ là đơn ánh trên $\Lambda$, mọi điểm của $\Lambda$ nằm trong $V_0 \cup V_1$, và $V_0$ và $V_1$ rời nhau. Hai nửa của mã đến từ hai tọa độ. Với $t \in C$, đặt $\tau(t) = 0$ khi $t \le \frac13$ và $\tau(t) = 1$ khi $t \ge \frac23$, và gọi $\tau(t)\,\tau(T(t))\,\tau(T^2(t)) \ldots$ là $T$-hành trình của $t$.

::: lemma lem:hors-tent-itinerary (Hành trình của ánh xạ lều)
Với mỗi từ $w_0 \ldots w_{n-1}$ gồm các số không và số một, các điểm $t \in C$ có $T$-hành trình bắt đầu bằng $w_0 \ldots w_{n-1}$ tạo thành $C \cap I$, với $I$ là một trong $2^n$ khoảng của $C_n$. Các từ khác nhau cho các khoảng khác nhau. Ánh xạ gửi $t \in C$ tới $T$-hành trình của nó là một phép đồng phôi từ $C$ lên $\Sigma_2$.
:::

::: proof
Quy nạp theo $n$, với $n = 0$ là hiển nhiên. Các điểm của $C$ có hành trình $w_0 w_1 \ldots w_n$ là các điểm $t$ trong phần ba $J_{w_0}$ của $[0, 1]$, với $J_0 = [0, \frac13]$ và $J_1 = [\frac23, 1]$, sao cho $T(t)$ có hành trình $w_1 \ldots w_n$. Theo giả thiết quy nạp $T(t) \in C \cap I'$ với một khoảng $I'$ của $C_n$. Nhánh của $T$ trên $J_{w_0}$ là một song ánh afin lên $[0, 1]$, biến $C \cap J_{w_0}$ lên $C$ và $C_{n+1} \cap J_{w_0}$ lên $C_n$, theo công thức cho $K_{n+1}$ ở mục trước. Ánh xạ ngược của nó biến $I'$ lên một khoảng $I$ của $C_{n+1}$ có độ dài $3^{-n-1}$. Các từ khác nhau thì hoặc khác nhau ở $w_0$, cho các phần ba khác nhau, hoặc khác nhau ở sau đó, cho các khoảng $I'$ khác nhau và do đó các $I$ khác nhau.

Vậy ánh xạ hành trình là đơn ánh: hai điểm có cùng hành trình nằm trong một khoảng chung của mỗi $C_n$, có độ dài $3^{-n}$. Nó là toàn ánh, vì với mỗi dãy, các tập đóng $C \cap I$ ứng với $n$ ký hiệu đầu tiên của nó khác rỗng và lồng nhau, và giao của chúng khác rỗng nhờ tính compact. Nó liên tục, vì các điểm của $C$ có $n$ ký hiệu đầu tiên cho trước tạo thành $C \cap I$, là tập mở trong $C$ vì các khoảng của $C_n$ cách nhau bởi các khe hở. Một song ánh liên tục từ một không gian compact lên một không gian mêtric là một phép đồng phôi.
:::

Hành trình không phải là chuỗi các chữ số trong cơ số ba. Nhánh trên $[\frac23, 1]$ đảo ngược thứ tự, nên các khoảng của $C_2$ mang, từ trái sang phải, các từ $00$, $01$, $11$ và $10$.

Với $p = (x, y) \in \Lambda$ tọa độ thứ nhất của $f^k(p)$ là $T^k(x)$ với $k \ge 0$, nên $s_0 s_1 s_2 \ldots$ là $T$-hành trình của $x$. Quá khứ cũng làm việc theo cùng cách. Điểm $p$ nằm trong $f(V_{s_{-1}}) \cap S = H_{s_{-1}}$, và tọa độ thứ hai của $f^{-1}(p)$ là $T(y)$ theo @eq:hors-inverse. Vậy $s_{-1} s_{-2} s_{-3} \ldots$ là $T$-hành trình của $y$, đọc từ $s_{-1}$ ngược về sau. @fig:hors-nested cho thấy kết quả: cố định các ký hiệu $s_{-n}, \ldots, s_{n-1}$ chọn ra các điểm của $\Lambda$ trong một hình vuông có cạnh $3^{-n}$.

::: figure fig:hors-nested {fig=n10-hors-nested panels=2 width=1.0}
Các hình vuông của $\Lambda$ theo mã của chúng. (a) Bốn hình vuông $V_i \cap H_j$, ghi nhãn $s_{-1} s_0$, với $s_{-1} = j$ và $s_0 = i$. (b) Mười sáu hình vuông của bước tiếp theo. Các cột mang $s_0 s_1$, từ trái sang phải là $00$, $01$, $11$ và $10$, và các hàng mang $s_{-2} s_{-1}$, từ dưới lên trên là $00$, $10$, $11$ và $01$.
:::

## Phép liên hợp

::: theorem thm:hors-horseshoe-conjugacy (Móng ngựa là phép dịch hai phía)
Mã $h \colon \Lambda \to \Sigma_2^{\mathbb{Z}}$ là một phép đồng phôi, và $h \circ f = \sigma \circ h$ trên $\Lambda$. Vậy $f$ trên $\Lambda$ liên hợp với phép dịch hai phía trên hai ký hiệu.
:::

::: proof
Điểm $f^k(f(p)) = f^{k+1}(p)$ nằm trong $V_{s_{k+1}}$, nên mã của $f(p)$ là $\sigma(h(p))$.

Cho $\iota \colon C \to \Sigma_2$ là ánh xạ hành trình của @lem:hors-tent-itinerary, và với $s \in \Sigma_2^{\mathbb{Z}}$ đặt $s^+ = (s_0, s_1, \ldots)$ và $s^- = (s_{-1}, s_{-2}, \ldots)$. Thảo luận ở trên cho thấy $h(x, y)^+ = \iota(x)$ và $h(x, y)^- = \iota(y)$. Ánh xạ $s \mapsto (s^+, s^-)$ là một phép đồng phôi từ $\Sigma_2^{\mathbb{Z}}$ lên $\Sigma_2 \times \Sigma_2$, vì một dãy ở gần $s$ đúng khi nó trùng với $s$ trên một khối dài các vị trí quanh $0$. Vậy $h$ là hợp của phép đồng phôi $\iota \times \iota$ từ $\Lambda = C \times C$ lên $\Sigma_2 \times \Sigma_2$ và ánh xạ ngược của phép đồng phôi này, và $h$ là một phép đồng phôi.
:::

Vậy mọi điều @prop:symb-two-sided nói về phép dịch đều đúng cho móng ngựa.

::: proposition prop:hors-periodic (Các điểm tuần hoàn của móng ngựa)
Với mỗi $n \ge 1$ móng ngựa có đúng $2^n$ điểm với $f^n(p) = p$, và tất cả chúng nằm trong $\Lambda$. Các điểm tuần hoàn trù mật trong $\Lambda$, và $\Lambda$ chứa một quỹ đạo trù mật.
:::

::: proof
Ánh xạ $f$ được định nghĩa trên $S$, nên một điểm với $f^n(p) = p$ có cả quỹ đạo của nó trong $S$ và nằm trong $\Lambda$. Phần còn lại là @prop:symb-two-sided, chuyển sang qua phép liên hợp $h$.
:::

Một điểm tuần hoàn được tìm từ mã của nó. Nếu mã lặp lại khối $s_0 \ldots s_{n-1}$, thì $x$ là điểm bất động của ánh xạ afin $T_{s_{n-1}} \circ \cdots \circ T_{s_0}$, với $T_0(t) = 3t$ và $T_1(t) = 3 - 3t$ là hai nhánh. Quá khứ lặp lại khối đảo ngược, nên $y$ là điểm bất động của $T_{s_0} \circ \cdots \circ T_{s_{n-1}}$.

::: example ex:hors-period-three (Một điểm có chu kỳ ba)
Lấy khối $001$. Khi đó $x$ là nghiệm của $T_1(T_0(T_0(x))) = 3 - 27x = x$, nên $x = \frac{3}{28}$. Khối đảo ngược là $100$, và $y$ là nghiệm của $T_0(T_0(T_1(y))) = 27 - 27y = y$, nên $y = \frac{27}{28}$. Quỹ đạo là
$$ \big( \tfrac{3}{28}, \tfrac{27}{28} \big) \mapsto \big( \tfrac{9}{28}, \tfrac{9}{28} \big) \mapsto \big( \tfrac{27}{28}, \tfrac{3}{28} \big) \mapsto \big( \tfrac{3}{28}, \tfrac{27}{28} \big) , $$
và ba điểm nằm trong $V_0$, $V_0$ và $V_1$, như mã nói. Khối $011$ cho $(\frac{3}{13}, \frac{9}{13})$ theo cùng cách. Hai quỹ đạo này và hai điểm bất động tạo nên $2^3 = 8$ điểm với $f^3(p) = p$.
:::

Hàm `Point` của gói Go tìm điểm có một mã tuần hoàn cho trước bằng cách lặp các nhánh ngược, là các nhánh co theo thừa số $3$. Nó trả về $(0.10714, 0.96429)$ với $001$ và $(0.23077, 0.69231)$ với $011$.

::: check chk:hors-coding
1. Tìm mã của điểm bất động $(\frac34, \frac34)$ và của điểm $(\frac{3}{10}, \frac{9}{10})$.
2. Hình vuông nào của @fig:hors-nested (b) chứa $(\frac{3}{28}, \frac{27}{28})$? Cho các nhãn $s_0 s_1$ và $s_{-2} s_{-1}$ của nó.
3. Tại sao $\Lambda$ chứa không đếm được điểm không tuần hoàn?
:::
