---
title: "Không điểm và cực điểm"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/01-divl-examples.md
source_hash: "d4ab4a3a"
translator: agent
reviewed_by: ""
---

Các ví dụ của mục này là những hàm và vi phân từ Chương 1 đến Chương 3. Với mỗi đối tượng, ta liệt kê các điểm mà tại đó cấp khác $0$, với các cấp làm hệ số. Khi một điểm của $\mathbb{P}^1$ hay của một xuyến được cho bởi một số $a$, ta viết nó là $[a]$ trong một danh sách như vậy. Nhờ đó $[1] - [0]$ là một hiệu hình thức của hai điểm chứ không phải một số. Điểm $\infty$ không cần dấu ngoặc.

## Hàm hữu tỉ

Trên $\mathbb{P}^1$, hàm $z$ có một không điểm đơn tại $0$ và một cực điểm đơn tại $\infty$. Ta viết
$$ \operatorname{div} z = [0] - \infty . $$
Xét một hàm hữu tỉ tối giản $f = c \, (z - a_1) \cdots (z - a_m)/((z - b_1) \cdots (z - b_n))$ với $c \neq 0$. Nó có các không điểm $a_j$, các cực điểm $b_k$ và cấp $n - m$ tại $\infty$ (@prop:rsurf-sphere-functions). Vậy
$$ \operatorname{div} f = [a_1] + \dots + [a_m] - [b_1] - \dots - [b_n] + (n - m) \, \infty . $$ {#eq:divl-rational-divisor}
Tổng các hệ số bằng $0$. Danh sách này xác định $f$ sai khác thừa số $c$. Ngược lại, mỗi danh sách các điểm với hệ số nguyên có tổng $0$ đều đến từ một hàm hữu tỉ. Ta nhân các lũy thừa của $z - a$ với các điểm hữu hạn $a$ của danh sách, và khi đó hệ số tại $\infty$ cũng tự động đúng.

## Hàm eliptic

Trên một xuyến $\mathbb{C}/\Lambda$, hàm $\wp$ có một cực điểm kép tại $[0]$ và không có cực điểm nào khác. Với $c \in \mathbb{C}$, hàm $\wp - c$ có hai không điểm theo @thm:ell-zeros-poles, và vì $\wp$ là hàm chẵn, chúng là $[a]$ và $[-a]$ với một $a$ nào đó. Vậy
$$ \operatorname{div}(\wp - \wp(a)) = [a] + [-a] - 2 [0] , \qquad a \notin \Lambda . $$ {#eq:divl-wp}
Nếu $2a \in \Lambda$ thì hai không điểm là cùng một điểm, một không điểm kép (@fig:divl-wp-divisor). Có ba điểm như vậy, đó là các nửa chu kỳ. Chúng là các không điểm của $\wp'$, nên $\operatorname{div} \wp' = [\frac{\omega_1}{2}] + [\frac{\omega_2}{2}] + [\frac{\omega_1 + \omega_2}{2}] - 3 [0]$.

::: figure fig:divl-wp-divisor {fig=g6-divl-wp-divisor width=0.9}
Ước của $\wp - e$ trong một hình bình hành của $\Lambda$ có tâm tại $0$. Cực điểm tại $0$ là một hình vuông, ghi $-2$, còn các không điểm là các chấm. (a) Với hầu hết các giá trị $e$, có hai không điểm đơn $a$ và $-a$. (b) Với $e = \wp(\frac{\omega_1}{2})$, nửa chu kỳ $\frac{\omega_1}{2}$ là một không điểm kép. Hai điểm $\frac{\omega_1}{2}$ và $-\frac{\omega_1}{2}$ trên hai cạnh đối diện là cùng một điểm của xuyến.
:::

Ở đây tổng các hệ số lại bằng $0$, nhưng điều này chưa đủ để có một hàm. Không có hàm eliptic nào có đúng một không điểm đơn và một cực điểm đơn (@cor:ell-no-order-one). Trong @eq:divl-wp, các không điểm $a$ và $-a$ còn có tổng bằng $0$ trong $\mathbb{C}/\Lambda$. Theo hệ thức Abel (@thm:ell-abel), điều này đúng với mọi hàm eliptic khác hằng: tổng các không điểm trừ tổng các cực điểm bằng $0$ trong $\mathbb{C}/\Lambda$.

## Một mặt giống 2

Cho $X$ là mặt compact $y^2 = x^5 - 1$, với một điểm $\infty$ duy nhất nằm trên $x = \infty$. Đặt $P_\pm = (0, \pm i)$ và $Q_k = (\zeta^k, 0)$ với $k = 0, \dots, 4$, trong đó $\zeta = e^{2 \pi i/5}$. Tại $P_\pm$, hàm $x$ là một bản đồ. Tại $Q_k$, hàm $y$ là một bản đồ, và $x - \zeta^k$ có một không điểm kép ở đó. Tại $\infty$, hàm $v$ của @eq:rsurf-second-chart là một bản đồ, và $u = 1/x$ có một không điểm kép vì $v^2 = u - u^6$. Vậy $x = 1/u$ có cấp $-2$ và $y = v/u^3$ có cấp $1 - 6 = -5$. Từ đó ta được các ước trong @fig:divl-opening:
$$ \operatorname{div} x = P_+ + P_- - 2 \infty , \qquad \operatorname{div} y = Q_0 + Q_1 + Q_2 + Q_3 + Q_4 - 5 \infty . $$ {#eq:divl-xy}
Trong cả hai ước, tổng các hệ số bằng $0$, đúng như @thm:brc-degree đòi hỏi: một hàm khác hằng nhận giá trị $0$ và giá trị $\infty$ số lần như nhau.

Vi phân cũng có ước. Gần $Q_k$, vi phân $dx$ bằng $2y \, dy/(5 x^4)$, với một không điểm đơn. Theo @eq:sdf-order-df, nó có cấp $-3$ tại $\infty$, và nó không có không điểm hay cực điểm nào khác. Vậy
$$ \operatorname{div}(dx) = Q_0 + Q_1 + Q_2 + Q_3 + Q_4 - 3 \infty , \qquad \operatorname{div} \Big( \frac{dx}{y} \Big) = 2 \infty . $$ {#eq:divl-dx}
Cả hai đều có bậc $2 = 2g - 2$ như trong @thm:sdf-degree, và hiệu của chúng là $\operatorname{div} y$.

## Hai câu hỏi

Trên $\mathbb{P}^1$, một danh sách các điểm với hệ số có tổng $0$ luôn đến từ một hàm. Trên một xuyến, xuất hiện thêm một điều kiện. Trên $X$, danh sách $P_+ - \infty$ không đến từ hàm nào, vì một hàm có đúng một cực điểm đơn sẽ làm $X$ song chỉnh hình với $\mathbb{P}^1$ (@cor:brc-simple-pole). Vậy câu hỏi thứ nhất là những danh sách nào là ước của các hàm. Câu hỏi thứ hai là không gian các hàm có cực điểm không tệ hơn các cực điểm cho trước lớn đến đâu. Chẳng hạn, trên $\mathbb{P}^1$ các hàm có nhiều nhất một cực điểm cấp $2$ tại $\infty$ là các đa thức bậc không quá $2$, một không gian có số chiều $3$. Trên $X$, chúng là các hàm $a + b x$, một không gian có số chiều $2$, như Mục 5.3 sẽ chứng tỏ. Chương này dựng ngôn ngữ cho cả hai câu hỏi và trả lời chúng cho mặt cầu và xuyến. Với mọi mặt compact, Chương 6 trả lời câu hỏi thứ hai sai khác một số hạng thứ hai, và Chương 7 trả lời câu hỏi thứ nhất.

::: check chk:divl-examples
1. Viết ước của $z^2/(z - 1)$ trên $\mathbb{P}^1$, và tìm một hàm có ước $2 [i] - [0] - \infty$.
2. Tìm ước của $1/x$ và của $x^2/y$ trên $y^2 = x^5 - 1$.
3. Tìm ước của $x \, dx/y$ trên $y^2 = x^5 - 1$.
:::
