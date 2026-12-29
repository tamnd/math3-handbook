---
title: "Hộp, zonotope và phương trình"
source: content/G26-convex-geometry/06-mixed-volumes/05-mixv-examples.md
source_hash: "71252cd2"
translator: agent
reviewed_by: ""
---

## Các hộp

Vĩnh thức của một ma trận $a = (a_{ij})$ cỡ $n \times n$ là $\operatorname{per}(a) = \sum_\sigma a_{1\sigma(1)} \cdots a_{n\sigma(n)}$, tổng lấy trên mọi hoán vị $\sigma$ của $\{1, \dots, n\}$. Đó là định thức khi bỏ các dấu.

::: proposition prop:mixv-boxes (Thể tích hỗn hợp của các hộp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $a_{ij} \ge 0$, và đặt $B_i = [0, a_{i1}] \times \dots \times [0, a_{in}]$ với $i = 1, \dots, n$. Khi đó $V(B_1, \dots, B_n) = \operatorname{per}(a)/n!$.
:::

::: proof
Tổng $\sum \lambda_i B_i$ là hộp có các cạnh $\sum_i \lambda_i a_{ij}$, $j = 1, \dots, n$. Thể tích $\prod_j (\sum_i \lambda_i a_{ij})$ của nó có hệ số của $\lambda_1 \cdots \lambda_n$ bằng $\sum_\sigma \prod_j a_{\sigma(j) j} = \operatorname{per}(a)$, và theo @eq:mixv-polynomial hệ số này bằng $n! \, V(B_1, \dots, B_n)$.
:::

Với các hình chữ nhật của @ex:mixv-rectangles, ma trận có các hàng $(1, 4)$ và $(4, 1)$, vĩnh thức của nó là $1 + 16 = 17$, và ta lại có $V(R, S) = 17/2$. Với $n$ bản sao của hình lập phương đơn vị, vĩnh thức của ma trận toàn số một là $n!$, và $V = 1$.

## Các zonotope

Một tổng các đoạn thẳng là một zonotope (@def:pltp-zonotope). Thể tích của nó là một tổng các định thức.

::: theorem thm:mixv-zonotope (Thể tích của một zonotope) {lean="none: Mathlib không có zonotope"}
Cho $v_1, \dots, v_m \in \mathbb{R}^n$ và $Z = [0, v_1] + \dots + [0, v_m]$. Khi đó
$$ \operatorname{vol}(Z) = \sum_{1 \le i_1 < \dots < i_n \le m} |\det(v_{i_1}, \dots, v_{i_n})| . $$ {#eq:mixv-zonotope}
:::

::: proof
Đặt $S_i = [0, v_i]$. Theo @eq:mixv-polynomial tại $\lambda = (1, \dots, 1)$, $\operatorname{vol}(Z) = \sum V(S_{i_1}, \dots, S_{i_n})$, tổng lấy trên mọi dãy chỉ số. Nếu một chỉ số xuất hiện hai lần, thì hai trong các vật thể là cùng một đoạn thẳng, và mọi đoạn thẳng trong nó đều có hướng của $v_i$; vậy số hạng bằng $0$ theo @prop:mixv-positive. Một dãy gồm $n$ chỉ số phân biệt cho $|\det(v_{i_1}, \dots, v_{i_n})|/n!$, như trong chứng minh @prop:mixv-positive, và mỗi tập $n$ chỉ số xuất hiện theo $n!$ thứ tự.
:::

Zonotope của $(1, 0)$, $(0, 1)$ và $(1, 1)$ là một lục giác. Diện tích của nó là $1 + 1 + 1 = 3$, và @fig:mixv-zonotope cắt nó thành ba hình bình hành, mỗi cặp vectơ một hình.

::: figure fig:mixv-zonotope {fig=g26-mixv-zonotope width=0.55}
Zonotope $[0, v_1] + [0, v_2] + [0, v_3]$ với $v_1 = (1, 0)$, $v_2 = (0, 1)$ và $v_3 = (1, 1)$, một lục giác diện tích $3$. Nhãn $[v_i, v_j]$ đánh dấu một ảnh tịnh tiến của hình bình hành $[0, v_i] + [0, v_j]$. Mỗi hình bình hành có diện tích $1$.
:::

## Các ô hỗn hợp của hai đa giác

Cho $P$ và $Q$ là các đa giác lồi trong mặt phẳng. Một trong hai có thể là một đoạn thẳng, và một đoạn thẳng có một cạnh, là chính đoạn thẳng đó. Một **phân hoạch hỗn hợp** của $P + Q$ là một cách phủ $P + Q$ bằng một ảnh tịnh tiến của $P$, một ảnh tịnh tiến của $Q$ và các hình bình hành $e + f$, với $e$ là một cạnh của $P$ và $f$ là một cạnh của $Q$. Hai mảnh chỉ được gặp nhau tại các điểm biên. Các hình bình hành là các ô hỗn hợp. Các biên là các tập có độ đo không, nên @eq:mixv-binomial cho
$$ \operatorname{vol}(P) + 2V(P, Q) + \operatorname{vol}(Q) = \operatorname{vol}(P + Q) = \operatorname{vol}(P) + \operatorname{vol}(Q) + \sum \operatorname{vol}(e + f) , $$
và $2V(P, Q)$ là tổng diện tích các ô hỗn hợp. Lập luận này không cần điểm trong. Khi $P$ là một đoạn thẳng, ảnh tịnh tiến của nó là một mảnh có diện tích $0$, và công thức vẫn đúng.

::: example ex:mixv-two-triangles (Một tam giác và ảnh đối xứng của nó)
Cho $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, có diện tích $1$. Tổng $T + (-T)$ là lục giác có các đỉnh $(2, 0)$, $(0, 1)$, $(-2, 1)$, $(-2, 0)$, $(0, -1)$ và $(2, -1)$, có diện tích $6$. Nó được phủ bởi $T$, bởi $-T$ và bởi hai ô hỗn hợp
$$ [0, (0, 1)] + [0, (-2, 0)] = [-2, 0] \times [0, 1], \qquad [0, (2, 0)] + [0, (0, -1)] = [0, 2] \times [-1, 0] , $$
như trong @fig:mixv-cells. Vậy $6 = 1 + 2 \cdot 2 + 1$, và $V(T, -T) = 2 = 2\operatorname{vol}(T)$.
:::

::: figure fig:mixv-cells {fig=g26-mixv-cells width=0.6}
Tổng của tam giác $T$ và ảnh đối xứng $-T$ của nó, được cắt thành $T$, $-T$ và hai ô hỗn hợp, là các hình chữ nhật diện tích $2$.
:::

## Đếm nghiệm

Một đa thức Laurent theo $x_1, \dots, x_n$ là một tổng hữu hạn $f = \sum_\alpha c_\alpha x^\alpha$ với $\alpha \in \mathbb{Z}^n$, $c_\alpha \in \mathbb{C}$ và $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$. Giá của nó là tập các $\alpha$ có $c_\alpha \ne 0$, và đa diện Newton của nó là bao lồi của giá. Các đa thức Laurent xác định trên xuyến $(\mathbb{C} \setminus \{0\})^n$. Ta phát biểu định lý của Bernstein, Khovanskii và Kushnirenko theo dạng của Mondal [@mondal2021, Theorem VII.5]. Bội giao được định nghĩa ở đó; mỗi không điểm chung có bội ít nhất bằng $1$.

::: theorem thm:mixv-bernstein (Định lý Bernstein) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $A_1, \dots, A_n \subseteq \mathbb{Z}^n$ là các tập hữu hạn, $P_j = \operatorname{conv} A_j$, và cho $f_1, \dots, f_n$ là các đa thức Laurent có hệ số phức và có giá nằm trong $A_1, \dots, A_n$.

1. Số không điểm chung cô lập của $f_1, \dots, f_n$ trong $(\mathbb{C} \setminus \{0\})^n$, đếm cả bội giao, không quá $n! \, V(P_1, \dots, P_n)$.
2. Với các hệ số tổng quát, cận này đạt được: có một tập mở Zariski khác rỗng gồm các vectơ hệ số sao cho mọi không điểm chung trong xuyến đều cô lập và số không điểm, đếm cả bội, bằng $n! \, V(P_1, \dots, P_n)$.
:::

Mondal viết $\operatorname{MV}$ cho thể tích hỗn hợp với $\operatorname{MV}(P, \dots, P) = n! \operatorname{vol}(P)$ [@mondal2021, Theorem VII.2], nên $\operatorname{MV} = n! \, V$. Ta không chứng minh định lý này; chứng minh của nó dùng các đa tạp toric.

::: example ex:mixv-bernstein (Hai phương trình trong mặt phẳng)
Cho $f_1 = xy - 6$ và $f_2 = xy + x + y - 11$. Các đa giác Newton là đoạn thẳng $P_1 = [0, (1, 1)]$ và hình vuông $P_2 = [0, 1]^2$. Tổng của chúng là lục giác có các đỉnh $(0, 0)$, $(1, 0)$, $(2, 1)$, $(2, 2)$, $(1, 2)$ và $(0, 1)$, có diện tích $3$, nên $2V(P_1, P_2) = 3 - 0 - 1 = 2$. Trong @fig:mixv-newton, mỗi ô hỗn hợp trong hai ô có diện tích $1$.

Bây giờ ta tìm mọi không điểm. Hiệu $f_2 - f_1 = x + y - 5$ cho $y = 5 - x$, và khi đó $x(5 - x) = 6$, nên $x \in \{2, 3\}$. Các không điểm là $(2, 3)$ và $(3, 2)$, và cả hai đều nằm trong xuyến. Chỉ có hữu hạn không điểm, nên mỗi không điểm cô lập, và theo phần 1 của @thm:mixv-bernstein mỗi không điểm có bội $1$. Vậy cận $2$ đạt được. Hàm `Zeros` trong `examples/G26/mixed` chạy phương pháp Newton từ nhiều điểm xuất phát trong $(\mathbb{C}^*)^2$, và nó cũng tìm được đúng hai không điểm này.

Số Bézout cho hai đường cong bậc $2$ là $2 \cdot 2 = 4$. Phần chênh lệch đến từ vô cùng: các dạng thuần nhất $xy - 6z^2$ và $xy + xz + yz - 11z^2$ cũng bằng $0$ tại các điểm $(1 : 0 : 0)$ và $(0 : 1 : 0)$ của mặt phẳng xạ ảnh.
:::

::: figure fig:mixv-newton {fig=g26-mixv-newton width=0.85}
(a) Các đa giác Newton của $f_1 = xy - 6$ (một đoạn thẳng) và $f_2 = xy + x + y - 11$ (một hình vuông), với các số mũ vẽ thành các chấm. (b) Tổng của chúng, được cắt thành hình vuông và hai ô hỗn hợp diện tích $1$; thể tích hỗn hợp cho $2$ không điểm.
:::

::: check chk:mixv-examples

1. Tìm $V(B_1, B_2)$ với $B_1 = [0, 1] \times [0, 2]$ và $B_2 = [0, 3] \times [0, 1]$ bằng vĩnh thức và bằng @eq:mixv-alternating.
2. Tìm diện tích của zonotope của $(1, 0)$, $(1, 1)$ và $(1, 2)$.
3. Thay $f_2$ trong @ex:mixv-bernstein bằng $xy + x - 7$. Tìm đa giác Newton, cận của @thm:mixv-bernstein và mọi không điểm trong xuyến.
:::
