---
title: "Siêu mặt thực"
source: content/N15-several-complex-variables/11-bergman-kernel/06-berg-hypersurface.md
source_hash: "53cd570b"
translator: agent
reviewed_by: ""
---

Mặt cầu $\lvert z \rvert^2 + \lvert w \rvert^2 = 1$ trong $\mathbb{C}^2$ có số chiều thực là 3. Một hàm chỉnh hình ở gần mặt cầu này thỏa mãn $\partial f / \partial \bar z = \partial f / \partial \bar w = 0$. Tổ hợp
$$ L f = w \, \frac{\partial f}{\partial \bar z} - z \, \frac{\partial f}{\partial \bar w} $$ {#eq:berg-sphere-field}
chỉ dùng các đạo hàm dọc theo mặt cầu, vì $L(\lvert z \rvert^2 + \lvert w \rvert^2) = w z - z w = 0$. Vậy $L f = 0$ là một phương trình đối với các hàm chỉ xác định trên mặt cầu. Trong mục này, $n \ge 2$, và ta viết $\rho_j = \partial \rho / \partial z_j$, $\rho_{\bar j} = \partial \rho / \partial \bar z_j$, $\rho_{j \bar k} = \partial^2 \rho / \partial z_j \partial \bar z_k$.

::: definition def:berg-hypersurface (Siêu mặt thực, không gian tiếp xúc phức) {lean="none: thư viện không có định nghĩa này"}
Một siêu mặt thực thuộc lớp $C^k$ trong $\mathbb{C}^n$ là một tập $M$ mà ở gần mỗi điểm của nó có dạng $\{ \rho = 0 \}$ với một hàm thực $\rho$ thuộc lớp $C^k$ có $d\rho \ne 0$. Không gian tiếp xúc phức của $M$ tại $p \in M$ là
$$ H_p = \Bigl\{ v \in \mathbb{C}^n : \sum_{j=1}^n \rho_j(p) \, v_j = 0 \Bigr\} . $$ {#eq:berg-complex-tangent}
Ta gọi $M$, cùng với tất cả các không gian $H_p$, là một **siêu mặt thực với cấu trúc CR**.
:::

Không gian tiếp xúc thực tại $p$ là $\{ v : \operatorname{Re} \sum_j \rho_j(p) v_j = 0 \}$. Vậy $H_p$ là tập tất cả các $v$ sao cho cả $v$ và $iv$ đều tiếp xúc với $M$. Không gian này có số chiều phức $n - 1$ và không phụ thuộc vào $\rho$.

::: definition def:berg-cr (Phương trình tiếp xúc, hàm CR) {lean="none: thư viện không có định nghĩa này"}
Cho $M$ là một siêu mặt thực thuộc lớp $C^2$. Một trường Cauchy-Riemann tiếp xúc trên một phần mở của $M$ là một toán tử
$$ L = \sum_{j=1}^n a_j \, \frac{\partial}{\partial \bar z_j} \qquad \text{với } a_j \text{ thuộc lớp } C^1 \text{ và } \sum_{j=1}^n a_j \, \rho_{\bar j} = 0 \text{ trên } M . $$ {#eq:berg-field}
Với $f \in C^1(M)$, đặt $L f = \sum_j a_j \, \partial \tilde f / \partial \bar z_j$ trên $M$, với một thác triển địa phương $\tilde f$ của $f$ thuộc lớp $C^1$. Các phương trình $L f = 0$ với mọi $L$ như vậy là các **phương trình Cauchy-Riemann tiếp xúc**. Một **hàm CR** trên $M$ là một hàm $f \in C^1(M)$ thỏa mãn các phương trình này.
:::

Giá trị $L f$ không phụ thuộc vào thác triển. Nếu $\tilde f = 0$ trên $M$ thì $d\tilde f = c \, d\rho$ tại mỗi điểm của $M$ với một số $c$, nên $\sum_j a_j \, \partial \tilde f / \partial \bar z_j = c \sum_j a_j \rho_{\bar j} = 0$. Điều kiện @eq:berg-field nói rằng vectơ $\bar a$ thuộc $H_p$. Mỗi vectơ $a$ tại $p$ có tính chất này là giá trị của một trường: ở gần $p$, ta lấy vectơ hằng $a$ trừ đi một bội của $(\rho_1, \ldots, \rho_n)$.

Hạn chế lên $M$ của một hàm chỉnh hình là một hàm CR. Tổng và tích của các hàm CR là các hàm CR.

::: proposition prop:berg-cr (Hàm CR và thác triển) {lean="none: thư viện không có mệnh đề này"}
Cho $M$ là một siêu mặt thực thuộc lớp $C^2$ và $f \in C^1(M)$, với một thác triển $\tilde f$ thuộc lớp $C^1$ lên một lân cận của $M$. Khi đó $f$ là một hàm CR khi và chỉ khi $\bar\partial \tilde f \wedge \bar\partial\rho = 0$ tại các điểm của $M$.

Cho $M$ và $f$ thuộc lớp $C^\infty$. Khi đó $f$ là một hàm CR khi và chỉ khi $f$ có một thác triển $f_1$ thuộc lớp $C^\infty$ lên một lân cận của $M$ với $\bar\partial f_1 = 0$ tại mọi điểm của $M$.
:::

::: proof
Phương trình $\bar\partial\tilde f \wedge \bar\partial\rho = 0$ tại một điểm nói rằng vectơ $(\partial\tilde f / \partial\bar z_j)_j$ là một bội của $(\rho_{\bar j})_j$. Điều này xảy ra khi và chỉ khi mỗi $a$ với $\sum_j a_j \rho_{\bar j} = 0$ thỏa mãn $\sum_j a_j \, \partial\tilde f / \partial\bar z_j = 0$.

Đối với phần thứ hai, trước hết cho $\tilde f$ là một thác triển địa phương thuộc lớp $C^\infty$ của một hàm CR $f$. Khi đó $\bar\partial\tilde f = h \, \bar\partial\rho$ trên $M$ với
$$ h = \Bigl( \sum_j \rho_j \frac{\partial \tilde f}{\partial \bar z_j} \Bigr) \Bigm/ \sum_j \lvert \rho_j \rvert^2 . $$ {#eq:berg-h}
Công thức này xác định một hàm thuộc lớp $C^\infty$ ở gần điểm đang xét. Đặt $f_1 = \tilde f - h \rho$. Trên $M$, ta có $\bar\partial f_1 = \bar\partial\tilde f - h \, \bar\partial\rho = 0$. Bây giờ cho $(\chi_i)$ là một phân hoạch đơn vị ở gần $M$, ứng với một phủ gồm các tập có các thác triển $f_{1,i}$ như vậy. Khi đó $\sum_i \chi_i f_{1,i}$ là một thác triển, và trên $M$, $\bar\partial$ của thác triển này là $f \, \bar\partial \sum_i \chi_i = 0$. Chiều ngược lại suy ra từ phần thứ nhất.
:::

Hàm $h$ chứa các đạo hàm cấp một của $\tilde f$. Vậy bước này làm mất một cấp đạo hàm. Với $f$ và $\rho$ thuộc lớp $C^k$, thác triển mới chỉ thuộc lớp $C^{k-1}$.

## Hoán tử và dạng Levi

Với một trường $L$ như trong @eq:berg-field, đặt $\bar L = \sum_j \bar a_j \, \partial / \partial z_j$. Cả $L$ và $\bar L$ đều tác động lên các hàm trên $M$, nên hoán tử $[L, \bar L] = L \bar L - \bar L L$ của chúng cũng vậy. Hoán tử này cũng là một trường, nhưng có thể rời khỏi các hướng tiếp xúc phức.

::: proposition prop:berg-commutator (Dạng Levi là một hoán tử) {lean="none: thư viện không có mệnh đề này"}
Cho $L$ là một trường Cauchy-Riemann tiếp xúc trên $M$ với các hệ số $a_j$, và $X_k = L(\bar a_k)$. Khi đó
$$ [L, \bar L] = \sum_{k=1}^n X_k \frac{\partial}{\partial z_k} - \sum_{k=1}^n \overline{X_k} \frac{\partial}{\partial \bar z_k} , \qquad \sum_{k=1}^n \rho_k(p) \, X_k(p) = - L_\rho(p; \bar a(p)) . $$ {#eq:berg-commutator}
Vậy vectơ $X(p)$ thuộc $H_p$ khi và chỉ khi dạng Levi bằng 0 trên $\bar a(p)$.
:::

::: proof
Trong $L \bar L - \bar L L$, các số hạng với đạo hàm cấp hai triệt tiêu nhau, và các số hạng $L(\bar a_k) \, \partial / \partial z_k$ và $-\bar L(a_k) \, \partial / \partial \bar z_k$ còn lại. Ở đây $\bar L(a_k) = \overline{L(\bar a_k)}$. Trên $M$, ta có $\sum_k \rho_k \bar a_k = 0$, là liên hợp phức của @eq:berg-field. Vì $L$ chỉ dùng các đạo hàm dọc theo $M$, ta có thể áp dụng $L$ cho phương trình này:
$$ \sum_{k} \rho_k \, L(\bar a_k) + \sum_{k, j} \rho_{k \bar j} \, a_j \bar a_k = 0 . $$
Tổng thứ hai là $L_\rho(p; \bar a)$.
:::

::: example ex:berg-heisenberg (Siêu mặt $\operatorname{Im} w = \lvert z \rvert^2$)
Cho $M = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w = \lvert z \rvert^2 \}$ và $\rho = \lvert z \rvert^2 - \operatorname{Im} w$. Khi đó $\rho_{\bar z} = z$ và $\rho_{\bar w} = -\frac i2$. Vậy, sai khác một thừa số, trường duy nhất là
$$ L = \frac{\partial}{\partial \bar z} - 2 i z \frac{\partial}{\partial \bar w} , \qquad \text{tức là} \qquad L = \frac{\partial}{\partial \bar z} - i z \frac{\partial}{\partial u} $$ {#eq:berg-heisenberg}
trong các tọa độ $(z, u)$ trên $M$ với $u = \operatorname{Re} w$. Ta tính được $[L, \bar L] = 2i \, \partial / \partial u$. Trong @eq:berg-commutator, đây là $X = (0, 2i)$ và $\rho_w X_w = \frac i2 \cdot 2i = -1$, và dạng Levi của $\rho$ trên $\bar a = (1, 2i \bar z)$ là $1$.

Các hàm $z$ và $w = u + i \lvert z \rvert^2$ là các hàm CR trên $M$, nhưng $L \bar z = 1$. Với $a \in \mathbb{C}$ và $\beta \in \mathbb{R}$, ánh xạ
$$ (z, w) \mapsto (z + a, \; w + \beta + 2 i z \bar a + i \lvert a \rvert^2) $$ {#eq:berg-translations}
song chỉnh hình trên $\mathbb{C}^2$ và ánh xạ $M$ lên $M$, vì $\lvert z + a \rvert^2 = \lvert z \rvert^2 + 2 \operatorname{Re}(z \bar a) + \lvert a \rvert^2$. Các ánh xạ này lập thành một nhóm, và nhóm này đưa được mỗi điểm của $M$ đến mỗi điểm khác. Với $a, b$ thỏa mãn $\operatorname{Im}(a \bar b) \ne 0$, hai ánh xạ như vậy không giao hoán.
:::

@fig:berg-tangent cho thấy các không gian $H_p$ quay như thế nào dọc theo $M$. Không có mặt thực nào trong $M$ nhận các không gian này làm mặt phẳng tiếp xúc, vì khi đó $L$, $\bar L$ và do đó cả $[L, \bar L]$ sẽ tiếp xúc với mặt ấy.

::: figure fig:berg-tangent {fig=n15-berg-tangent width=0.65}
Siêu mặt $\operatorname{Im} w = \lvert z \rvert^2$ trong các tọa độ $z = x + iy$ và $u = \operatorname{Re} w$. Tại năm điểm của trục $x$, một mảnh của mặt phẳng $H_p$ được vẽ. Theo hướng của $y$, mặt phẳng này có độ dốc $-2x$.
:::

::: example ex:berg-sphere (Mặt cầu)
Ánh xạ
$$ z = \frac{\zeta_1}{1 - \zeta_2} , \qquad w = i \, \frac{1 + \zeta_2}{1 - \zeta_2} , \qquad \operatorname{Im} w = \frac{1 - \lvert \zeta_2 \rvert^2}{\lvert 1 - \zeta_2 \rvert^2} , $$ {#eq:berg-cayley}
song chỉnh hình ở gần mỗi điểm với $\zeta_2 \ne 1$. Trên mặt cầu đơn vị, $\operatorname{Im} w = \lvert z \rvert^2$. Vậy mặt cầu bỏ đi điểm $(0, 1)$ là một bản sao của siêu mặt trong @ex:berg-heisenberg.

Hàm $f(\zeta) = \sum_{k \ge 0} e^{-\sqrt k} \, \zeta_1^k$ thuộc lớp $C^\infty$ trên mặt cầu, vì các chuỗi của mọi đạo hàm đều hội tụ đều với $\lvert \zeta_1 \rvert \le 1$. Đây là một hàm CR. Nhưng chuỗi lũy thừa có bán kính hội tụ bằng 1, nên $f$ không phải là hạn chế của một hàm chỉnh hình trên một lân cận của hình cầu đóng.
:::

Dạng Levi không phải là bất biến duy nhất của một siêu mặt đối với các ánh xạ song chỉnh hình địa phương. Chern và Moser [@chernmoser1974] đã tìm ra mọi bất biến địa phương của một siêu mặt giải tích thực có dạng Levi không suy biến.

::: check chk:berg-hypersurface
1. Tìm trường Cauchy-Riemann tiếp xúc của siêu mặt $\operatorname{Im} w = 0$ trong $\mathbb{C}^2$, và hoán tử của trường này với liên hợp của nó.
2. Trong các hàm $\bar z$, $w^2$, $\lvert z \rvert^2$, những hàm nào là hàm CR trên $\operatorname{Im} w = \lvert z \rvert^2$?
:::
