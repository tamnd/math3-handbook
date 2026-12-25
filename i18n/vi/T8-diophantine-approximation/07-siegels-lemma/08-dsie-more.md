---
title: "Bậc cao hơn và nhiều biến hơn"
source: content/T8-diophantine-approximation/07-siegels-lemma/08-dsie-more.md
source_hash: "5acb6b8b"
translator: agent
reviewed_by: ""
---

Số mũ của Thue đến từ các đa thức có bậc $1$ theo $y$. Các phép đếm trong mục này cho thấy những đa thức khác có thể cho điều gì. Chúng không phải là chứng minh, vì chúng bỏ qua bước khó, tức là giá trị khác không.

## Bậc cao hơn theo biến thứ hai

*Siegel.* Cho phép bậc $s$ theo $y$. Đa thức có khoảng $(s + 1)k$ hệ số, và một không điểm cấp $m$ của $P(x, \alpha)$ tốn $nm$ hệ số trong đó. Vậy $k$ gần $\frac{nm}{s+1}$. Mẫu số của một giá trị là $q_1^kq_2^s$. Với $q_2$ gần $q_1^m$, đó là $q_1^{k+sm}$, và giá trị có cỡ $q_1^{-\tau m}$. Vậy ta cần
$$ \tau > \frac n{s+1} + s . $$ {#eq:dsie-siegel-count}

*Dyson và Gelfond.* Bây giờ ta đòi hỏi một chỉ số lớn chứ không phải một không điểm của $P(x, \alpha)$. Cho $P$ có bậc không quá $d_1$ và $d_2$, với $q_1^{d_1}$ gần $q_2^{d_2}$. Theo @sec:dsie-index, một chỉ số ít nhất $t \leq 1$ tại $(\alpha, \alpha)$ tốn một phần $\frac{t^2}2$ của các hệ số cho mỗi tọa độ trong $n$ tọa độ. Vậy ta có thể có mỗi $t$ với
$$ n\,\frac{t^2}2 < 1 . $$ {#eq:dsie-dyson-count}
Một hạng tử Taylor với $\frac i{d_1} + \frac j{d_2} \geq t$ không quá khoảng $q_1^{-\tau i}q_2^{-\tau j} \leq q_1^{-\tau td_1}$. Mẫu số là $q_1^{d_1}q_2^{d_2}$, gần $q_1^{2d_1}$. Vậy ta cần $\tau t > 2$, và với $t$ gần $\sqrt{2/n}$, đó là $\tau > \sqrt{2n}$.

::: theorem thm:dsie-dyson (Dyson, Gelfond) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 2$ và cho $\tau > \sqrt{2n}$. Khi đó chỉ có hữu hạn phân số thỏa mãn $\lvert\alpha - p/q\rvert < q^{-\tau}$.
:::

Đây là **định lý Dyson** [@dyson1947; @gelfond1960]. Ta không chứng minh nó, vì định lý Roth trong Chương 8 bao hàm nó.

## Nhiều biến hơn

Với hai biến, phép đếm không thể cho $2$ khi $n \geq 3$: diện tích $\frac{t^2}2$ không cho phép $t$ lớn hơn. Vì vậy, lấy $m$ biến, $m$ phân số tốt, và các bậc $d_i$ sao cho mọi $q_i^{d_i}$ có cỡ gần như nhau. Gọi $V_m(t)$ là thể tích của phần hình lập phương $[0, 1]^m$ trong đó $x_1 + \dots + x_m \leq t$. Hai điều kiện trở thành
$$ n\,V_m(t) < 1, \qquad \tau t > m . $$ {#eq:dsie-many}
Nếu không có thừa số $n$, ta có thể lấy $t$ gần $\frac m2$ và được $\tau > 2$. Mà thể tích của một hình lập phương nhiều chiều tập trung gần phần giữa của nó. Nếu $x$ là một điểm ngẫu nhiên của hình lập phương, thì tổng các tọa độ của nó có kỳ vọng $\frac m2$ và phương sai $\frac m{12}$. Theo bất đẳng thức Chebyshev,
$$ V_m\bigl(\tfrac m2 - \eta m\bigr) \leq \frac{m/12}{\eta^2m^2} = \frac1{12\eta^2m} . $$ {#eq:dsie-chebyshev}
Với mỗi $\eta > 0$ cố định, số này tiến đến $0$. Vậy với $m$ lớn, ta có thể lấy $t = (\frac12 - \eta)m$ dù $n$ là số nào, và @eq:dsie-many đòi hỏi $\tau > 1/(\frac12 - \eta)$. Số này gần $2$ tùy ý. @fig:dsie-slice cho thấy bước đầu tiên từ hình vuông đến hình lập phương.

::: figure fig:dsie-slice {fig=t8-dsie-slice width=0.9}
Phần của hình vuông và của hình lập phương trong đó trung bình của các tọa độ chênh lệch với $\frac12$ không quá $\frac1{20}$. Trong hình vuông, nó có diện tích $0.19$, và trong hình lập phương, nó có thể tích $0.223$. Với số chiều $20$, thể tích là $0.56$.
:::

Với $n = 3$, phép đếm cho các số mũ $2.449$, $2.357$ và $2.296$ với $m = 2$, $3$ và $4$, và vẫn còn $2.119$ với $m = 20$. Cái giá của nhiều biến là bước 3. Một đa thức $m$ biến có thể triệt tiêu đến cấp cao tại $(p_1/q_1, \dots, p_m/q_m)$, và định thức của @sec:dsie-wronskian không đủ để loại trừ điều đó. Bổ đề Roth trong Chương 8 làm được việc này.

::: check chk:dsie-more
1. Cho $n = 9$ và $s = 2$. @eq:dsie-siegel-count cho phép những $\tau$ nào?
2. Tính $V_2(t)$ với $0 \leq t \leq 1$ và $V_3(t)$ với $0 \leq t \leq 1$.
3. Với $\eta = \frac1{20}$, số $m$ nào làm cho vế phải của @eq:dsie-chebyshev nhỏ hơn $\frac13$?
:::
