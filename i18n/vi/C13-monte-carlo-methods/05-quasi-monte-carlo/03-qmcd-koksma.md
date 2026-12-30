---
title: "Các bất đẳng thức của Koksma và Hlawka"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/03-qmcd-koksma.md
source_hash: "fdd14ef7"
translator: agent
reviewed_by: ""
---

Một quy tắc có các điểm với độ lệch nhỏ thì tính tốt tích phân của các hàm chỉ thị của hộp. Các bất đẳng thức của mục này mở rộng điều đó cho mọi hàm có biến phân bị chặn: sai số không quá tích của biến phân và độ lệch sao. Cận này tách sai số thành một thừa số của hàm và một thừa số của các điểm, nên ta có thể chọn các điểm mà không cần biết hàm.

## Một chiều

::: theorem thm:qmcd-koksma (Bất đẳng thức Koksma) {lean="none: not in Mathlib; BoundedVariationOn and eVariationOn are there, but no discrepancy"}
Cho $f : [0, 1] \to \mathbb{R}$ có biến phân bị chặn $V(f)$ trên $[0, 1]$ (@def:bv-bounded-variation), và cho $x_0, \dots, x_{n-1} \in [0, 1)$. Khi đó

$$ \Big\lvert \frac{1}{n} \sum_{i < n} f(x_i) - \int_0^1 f(x) \, dx \Big\rvert \le V(f) \, D^*_n . $$
:::

::: proof
Theo phân tích Jordan (@thm:bv-jordan), $f = f(0) + p - q$, trong đó $p$ và $q$ tăng, $p(0) = q(0) = 0$ và $p(1) + q(1) = V(f)$. Quy tắc cho kết quả đúng với các hằng số, nên sai số của $f$ bằng sai số của $p$ trừ sai số của $q$. Chỉ cần chỉ ra rằng một hàm tăng $g$ với $g(0) = 0$ có sai số không quá $g(1) D^*_n$.

Đặt $G = g(1)$, khi đó $0 \le g \le G$. Với mọi $x$, $g(x) = \int_0^G \mathbb{1}\{g(x) > t\} \, dt$. Nếu tập $U_t = \{x : g(x) > t\}$ chứa $x$ thì nó chứa mọi $y \ge x$, nên nó là $(c, 1]$ hoặc $[c, 1]$ với một số $c$ nào đó, hoặc là tập rỗng. Hàm $(x, t) \mapsto \mathbb{1}\{g(x) > t\}$ là hàm Borel trên $[0, 1] \times [0, G]$, vì $g$ đơn điệu, và nó bị chặn. Theo định lý Tonelli (@thm:fub-tonelli) cho tích phân, và theo tính tuyến tính cho tổng hữu hạn,

$$ Q_n(g) - \int_0^1 g = \int_0^G \Big( Q_n(\mathbb{1}_{U_t}) - \lambda(U_t) \Big) \, dt . $$

Nếu $U_t = (c, 1]$ thì $\mathbb{1}_{U_t} = 1 - \mathbb{1}_{[0, c]}$ trên $[0,1]$. Các hàm chỉ thị của $[0, a)$ giảm về hàm chỉ thị của $[0, c]$ khi $a$ giảm về $c$. (Khi $c = 1$, mọi điểm và toàn bộ $[0,1)$ đều nằm trong $[0, c]$, và sai số bằng $0$.) Vậy sai số của $\mathbb{1}_{[0, c]}$ là giới hạn của các độ lệch địa phương, và giá trị tuyệt đối của nó không quá $D^*_n$. Nếu $U_t = [c, 1]$ thì sai số của $\mathbb{1}_{U_t}$ là $-\delta(c)$. Trong mỗi trường hợp, giá trị tuyệt đối của hàm dưới dấu tích phân ở trên không quá $D^*_n$, nên $\lvert Q_n(g) - \int g \rvert \le G D^*_n$.
:::

Bất đẳng thức này không thể làm tốt hơn. Với $0 < a < 1$, hàm chỉ thị của $[0, a)$ có biến phân $1$ và sai số $\delta(a)$, nên cận trên đúng của sai số trên các hàm có $V(f) \le 1$ đúng bằng $D^*_n$.

## Đồng nhất thức của Hlawka và Zaremba

Trong $d$ chiều, biến phân Jordan có nhiều cách mở rộng. Cách mở rộng hợp với độ lệch sao đo mỗi đạo hàm riêng hỗn hợp trên mặt của hình lập phương mà tại đó các tọa độ còn lại bằng $1$. Với $u \subseteq \{1, \dots, d\}$, ta viết $(x_u; 1)$ cho điểm có tọa độ $x_j$ với $j \in u$ và tọa độ $1$ với $j \notin u$. Đạo hàm $\partial^u f$ lấy một lần theo mỗi tọa độ của $u$, theo thứ tự chỉ số giảm dần.

::: definition def:qmcd-hardy-krause (Biến phân theo nghĩa Hardy và Krause) {lean="none: a definition of this chapter; not in Mathlib"}
Cho $f$ có các đạo hàm $\partial^u f$ liên tục trên $[0, 1]^d$ với mọi $u \subseteq \{1, \dots, d\}$. Ta gọi đại lượng sau là **biến phân theo nghĩa Hardy và Krause** của $f$, gọi tắt là biến phân Hardy-Krause:

$$ V_{\mathrm{HK}}(f) = \sum_{\emptyset \ne u \subseteq \{1, \dots, d\}} \int_{[0, 1]^{\lvert u \rvert}} \lvert \partial^u f(x_u; 1) \rvert \, dx_u . $$
:::

Với $f$ tổng quát, định nghĩa dùng biến phân Vitali trên mỗi mặt, với neo $1$. Đó là cận trên đúng, theo mọi cách chia thành ô, của tổng các tổng đan dấu của $f$ tại các đỉnh của các ô. Với $f$ như trên, hai định nghĩa trùng nhau [@dick2013, Section 3.5]. Dưới đây, **bất đẳng thức Koksma-Hlawka** viết sai số thành tổng các tích phân của độ lệch địa phương nhân với các đạo hàm đó, trên các mặt của hình lập phương.

::: theorem thm:qmcd-koksma-hlawka (Bất đẳng thức Koksma-Hlawka) {lean="none: not in Mathlib"}
Cho $f$ có các đạo hàm $\partial^u f$ liên tục trên $[0, 1]^d$ với mọi $u \subseteq \{1, \dots, d\}$, và cho $x_0, \dots, x_{n-1} \in [0, 1)^d$. Khi đó sai số là

$$ Q_n(f) - \pi(f) = \sum_{\emptyset \ne u \subseteq \{1, \dots, d\}} (-1)^{\lvert u \rvert} \int_{[0, 1]^{\lvert u \rvert}} \delta(x_u; 1) \, \partial^u f(x_u; 1) \, dx_u , $$

và do đó $\lvert Q_n(f) - \pi(f) \rvert \le V_{\mathrm{HK}}(f) \, D^*_n$.
:::

::: proof
*Kế hoạch.* Viết $f(y) = \sum_u (-1)^{\lvert u \rvert} \int_{[y_u, 1]} \partial^u f(x_u; 1) \, dx_u$ bằng định lý cơ bản của giải tích theo từng tọa độ. Lấy trung bình trên các điểm và trừ đi tích phân. Đổi thứ tự của tổng theo $u$ và tích phân bằng định lý Fubini. Sai số trở thành tổng các tích phân của độ lệch địa phương nhân với $\partial^u f$ trên các mặt, và $\lvert \delta \rvert \le D^*_n$.

*Bước 1.* Với mọi $y \in [0, 1]^d$,

$$ f(y) = \sum_{u \subseteq \{1, \dots, d\}} (-1)^{\lvert u \rvert} \int_{[y_u, 1]} \partial^u f(x_u; 1) \, dx_u , \tag{1} $$

trong đó $[y_u, 1] = \prod_{j \in u} [y_j, 1]$ và số hạng của $u = \emptyset$ là $f(1, \dots, 1)$. Khi $d = 1$, đây là $f(y) = f(1) - \int_y^1 f'(x) \, dx$. Khi $d > 1$, trước hết $f(y) = f(y', 1) - \int_{y_d}^1 \partial_d f(y', x_d) \, dx_d$ với $y' = (y_1, \dots, y_{d-1})$. Áp dụng (1) trong $d - 1$ biến cho $y' \mapsto f(y', 1)$ và, với mỗi $x_d$ cố định, cho $y' \mapsto \partial_d f(y', x_d)$. Các đạo hàm $\partial^v$ của chúng, với $v \subseteq \{1, \dots, d-1\}$, là $\partial^v f$ và $\partial^{v \cup \{d\}} f$, và các đạo hàm này liên tục, vì $\partial^{v \cup \{d\}}$ lấy $\partial_d$ trước. Họ thứ hai được lấy tích phân theo $x_d \in [y_d, 1]$, và định lý Fubini (@thm:fub-fubini) cho một hàm liên tục trên một hộp gộp các tích phân lại. Các tập $v$ và $v \cup \{d\}$ chạy qua mọi $u$, với dấu đúng.

*Bước 2.* Viết $\int_{[y_u, 1]} g(x_u) \, dx_u = \int_{[0,1]^{\lvert u \rvert}} \mathbb{1}\{y_u \le x_u\} g(x_u) \, dx_u$, trong đó $y_u \le x_u$ đúng theo từng tọa độ của $u$. Đặt $y = x_i$ trong (1) và lấy trung bình theo $i$. Sau đó lấy tích phân (1) theo $y \in [0, 1]^d$, và đổi thứ tự các tích phân bằng định lý Fubini; hàm dưới dấu tích phân bị chặn và đo được trên một tích của các hình lập phương. Vì $\int \mathbb{1}\{y_u \le x_u\} \, dy = \prod_{j \in u} x_j$, các số hạng của $u = \emptyset$ triệt tiêu nhau và

$$ Q_n(f) - \pi(f) = \sum_{u \ne \emptyset} (-1)^{\lvert u \rvert} \int_{[0,1]^{\lvert u \rvert}} \Big( \frac{1}{n} \sum_i \mathbb{1}\{x_{i,u} \le x_u\} - \prod_{j \in u} x_j \Big) \partial^u f(x_u; 1) \, dx_u . $$

*Bước 3.* Biểu thức trong ngoặc là $\delta(x_u; 1)$, chỉ khác ở chỗ nó dùng $\le$ ở nơi $\delta$ dùng $<$; với $j \notin u$, điều kiện $x_{ij} < 1$ luôn đúng. Hai biểu thức chỉ khác nhau tại nơi $x_j = x_{ij}$ với một $i$ nào đó và một $j \in u$ nào đó. Đó là hợp của hữu hạn siêu phẳng, có độ đo bằng không. Điều này chứng minh đồng nhất thức. Cuối cùng, $\lvert \delta(x_u; 1) \rvert \le D^*_n$, nên giá trị tuyệt đối của số hạng của $u$ không quá $D^*_n \int \lvert \partial^u f(x_u; 1) \rvert \, dx_u$, và tổng theo $u$ cho $V_{\mathrm{HK}}(f) D^*_n$.
:::

Bất đẳng thức đúng với mọi $f$ có biến phân bị chặn theo nghĩa Hardy và Krause, với định nghĩa tổng quát. Kết quả này là của Hlawka [@hlawka1961], và cuốn sách này không chứng minh nó [@dick2013, Section 3.5, (3.15)].

::: check chk:qmcd-koksma

1. $V(f)$ bằng bao nhiêu với $f(x) = e^x$ trên $[0, 1]$, và bất đẳng thức Koksma cho gì với các trung điểm $(2i - 1)/(2n)$?
2. Tính $V_{\mathrm{HK}}$ của $f(x) = x_1 + x_2$ trên $[0, 1]^2$.
3. Trong đồng nhất thức, vì sao số hạng của $u = \emptyset$ biến mất?
:::
