---
title: "Cấu xạ hữu hạn"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/03-vdim-finite.md
source_hash: "7ef6c0c3"
translator: agent
reviewed_by: ""
---

## Hai phép chiếu của một hypebol

Hypebol $X = V(xy - 1)$ có hàm $x$ và hàm $x + y$. Cả hai là các ánh xạ $X \to \mathbb{A}^1$ với các thớ hữu hạn, nhưng chúng cư xử khác nhau (@fig:vdim-finite).

- Trên $x = 0$ không có điểm nào. Khi $x$ dần đến $0$, điểm của $X$ đi ra vô cực.
- Đặt $t = x + y$. Các điểm trên $t$ là các nghiệm $x$ của $x^2 - tx + 1 = 0$, với $y = t - x$. Với mọi $t$ có hai điểm, hoặc một điểm kép.

::: figure fig:vdim-finite {fig=g7-vdim-finite width=0.95}
Hai ánh xạ từ hypebol $xy = 1$ đến một đường thẳng. Trái: dọc theo các đường thẳng $x + y = t$. Mỗi thớ là tập các nghiệm của $x^2 - tx + 1$. Trong một hình thực các thớ với $\lvert t \rvert < 2$ là rỗng, vì hai nghiệm không thực. Phải: dọc theo các đường thẳng $x = c$. Thớ trên $0$ là rỗng với mọi trường.
:::

Sự khác nhau nằm ở đại số. Hàm $x$ thỏa mãn phương trình $x^2 - tx + 1 = 0$ với hệ số cao nhất $1$ trên $k[t]$. Vậy $k[X] = k[x, 1/x]$ được sinh bởi $1$ và $x$ với tư cách một môđun trên $k[t]$. Với tư cách một môđun trên $k[x]$ nó cần mọi lũy thừa $1/x, 1/x^2, \dots$, và nó không hữu hạn sinh.

::: definition def:vdim-finite (Cấu xạ hữu hạn) {lean="none: Mathlib has no affine open neighbourhoods of points of quasi-projective varieties, so finite morphisms of varieties have no statement there"}
Một cấu xạ $\varphi : X \to Y$ của các đa tạp tựa xạ ảnh là một **cấu xạ hữu hạn** nếu mọi điểm của $Y$ có một lân cận mở afin $V$ với hai tính chất. Tập $\varphi^{-1}(V)$ là afin, và vành $k[\varphi^{-1}(V)]$ của nó là một [[finite-algebra|đại số hữu hạn]] trên $k[V]$ qua đồng cấu $\varphi^*$.
:::

Hãy nhớ lại rằng một đại số hữu hạn là một đại số hữu hạn sinh *với tư cách một môđun* (A7, @def:intx-finite-algebra). Nếu $V$ như trong định nghĩa và $g \in k[V]$ thì $D(g) \subseteq V$ là một lân cận khác như vậy. Ở đó $\varphi^{-1}(D(g)) = D(\varphi^*g)$, và các phần tử sinh của môđun trên $k[V]$ cũng sinh ra nó sau khi ta cho phép mẫu $g$. Các đẳng cấu và các phép nhúng của các tập con đóng là hữu hạn, vì một vành thương của $k[V]$ được sinh bởi $1$. Có thể hợp thành các đại số hữu hạn. Nếu hữu hạn phần tử $b_i$ sinh ra $B$ với tư cách một môđun trên $A$, và hữu hạn phần tử $c_j$ sinh ra $C$ với tư cách một môđun trên $B$, thì các tích $b_ic_j$ sinh ra $C$ trên $A$.

::: proposition prop:vdim-finite (Các tính chất của cấu xạ hữu hạn) {lean="none: Mathlib has finite algebras and going up, but no finite morphisms of quasi-projective varieties, so their fibres and images have no statement there"}
Cho $\varphi : X \to Y$ là một cấu xạ hữu hạn và $Z \subseteq X$ là một tập con đóng.

1. Mọi thớ của $\varphi$ là hữu hạn.
2. Ảnh $\varphi(Z)$ là đóng trong $Y$, và $\varphi : Z \to \varphi(Z)$ là hữu hạn.
3. $\dim \varphi(Z) = \dim Z$.
:::

::: proof
Có thể kiểm tra các phần 1 và 2 trên các tập $V$ của @def:vdim-finite, vì chúng phủ $Y$. Vậy cho $X$ và $Y$ là afin và $B = k[X]$ là một đại số hữu hạn trên $A = k[Y]$.

1. Cho $x_1, \dots, x_n$ là các phần tử sinh của $k$-đại số $B$. Mỗi $x_i$ thỏa mãn một phương trình $x_i^d + a_1x_i^{d - 1} + \dots + a_d = 0$ với $a_j \in A$ (A7, @prop:intx-tower, cho ảnh của $A$ trong $B$). Trên thớ trên $q$ các $a_j$ có các giá trị cố định $a_j(q)$. Vậy mỗi tọa độ $x_i$ nhận nhiều nhất $d$ giá trị ở đó.
2. Cho $I = I_X(Z)$, và cho $\mathfrak{a}$ là nghịch ảnh của nó trong $A$. Khi đó $V(\mathfrak{a})$ là bao đóng của $\varphi(Z)$, và $k[Z] = B/I$ là một đại số hữu hạn trên $A/\mathfrak{a} = k[V(\mathfrak{a})]$, là một vành con của nó. Lấy $q \in V(\mathfrak{a})$ và iđêan tối đại $\mathfrak{m}$ của nó trong $A/\mathfrak{a}$. Theo tính nằm trên (A7, @thm:intx-lying-over) có một iđêan nguyên tố $\mathfrak{n}$ của $B/I$ với $\mathfrak{n} \cap A/\mathfrak{a} = \mathfrak{m}$, và nó là tối đại theo A7, @prop:intx-field. Vậy $\mathfrak{n} = \mathfrak{m}_p$ với một điểm $p \in Z$, và $\varphi(p) = q$. Do đó $\varphi(Z) = V(\mathfrak{a})$.
3. Một phủ mở tính được số chiều: theo @eq:vdim-open-chains $\dim Z$ là số lớn nhất trong các số $\dim(Z \cap \varphi^{-1}(V))$, và điều này cũng đúng cho $\varphi(Z)$ và các tập $V$. Với $X$ và $Y$ afin và $Z$ khác rỗng, $A/\mathfrak{a} \subseteq B/I$ là một mở rộng [[integral-element|nguyên]], và các vành như vậy có cùng chiều Krull (A7, @cor:intx-dimension).
:::

::: pitfall pit:vdim-finite-fibres (Các thớ hữu hạn là không đủ)
Phép chiếu của hypebol đến trục $x$ có các thớ hữu hạn, nhưng ảnh $x \ne 0$ của nó không đóng. Đòi hỏi một ánh xạ toàn ánh cũng không giúp được gì. Thêm điểm $(0, 0)$ vào hypebol. Đa tạp $V(xy - 1) \cup \{ (0, 0) \}$ đi đến trục $x$ bằng một song ánh. Ánh xạ này không hữu hạn, vì ảnh của tập con đóng $V(xy - 1)$ không đóng.
:::

## Các phép chiếu

::: definition def:vdim-projection (Phép chiếu từ một điểm) {lean="none: Mathlib has no morphisms from open subsets of P^n to P^(n - 1), so the projection from a point has no statement there"}
Cho $p \in \mathbb{P}^n$, và chọn các dạng tuyến tính $L_0, \dots, L_{n - 1}$ là một cơ sở của không gian các dạng tuyến tính triệt tiêu tại $p$. Khi đó **phép chiếu từ một điểm** $p$ là cấu xạ $\pi_p : \mathbb{P}^n \setminus \{ p \} \to \mathbb{P}^{n - 1}$, $x \mapsto [L_0(x) : \dots : L_{n - 1}(x)]$.
:::

Với $p = [0 : \dots : 0 : 1]$ ánh xạ này quên tọa độ cuối cùng. Các điểm có cùng ảnh với $x$ là các điểm của đường thẳng đi qua $p$ và $x$, trừ $p$. Một cơ sở khác thay đổi $\pi_p$ bằng một phép biến đổi xạ ảnh của $\mathbb{P}^{n - 1}$.

::: theorem thm:vdim-projection (Các phép chiếu là hữu hạn) {lean="none: Mathlib has no projection from a point and no finite morphisms of varieties, so the projective Noether normalization has no statement there"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh.

1. Nếu $p \notin X$ thì $\pi_p : X \to \mathbb{P}^{n - 1}$ là một cấu xạ hữu hạn, và ảnh của nó là một đa tạp xạ ảnh có cùng số chiều với $X$.
2. Cho $X \ne \emptyset$ và $r = \dim X$. Có $r + 1$ dạng tuyến tính $L_0, \dots, L_r$ không có không điểm chung trong $X$. Với mọi dạng như vậy, ánh xạ $[L_0 : \dots : L_r] : X \to \mathbb{P}^r$ là hữu hạn và toàn ánh.
:::

::: proof
*Phần 1.* Chọn các tọa độ sao cho $p = [0 : \dots : 0 : 1]$. Ảnh $X' = \pi_p(X)$ là đóng trong $\mathbb{P}^{n - 1}$ (@cor:mrat-image). Vì $p \notin X$, một dạng nào đó trong $I(X)$ không triệt tiêu tại $p$. Sau khi chia cho một hằng số nó là
$$ F = x_n^d + a_1x_n^{d - 1} + \dots + a_d , \qquad a_i \in k[x_0, \dots, x_{n - 1}] \text{ là một dạng bậc } i , $$ {#eq:vdim-monic-form}
với $d \ge 1$, nếu không thì $X$ rỗng và không có gì phải chứng minh. Cho $j < n$ và $V = X' \setminus V(x_j)$. Tập $V$ là afin với $k[V] = k[x_0/x_j, \dots, x_{n - 1}/x_j]$, với tư cách các hàm trên $V$. Nghịch ảnh $X \setminus V(x_j)$ của nó cũng là afin, và vành của nó được sinh trên $k[V]$ bởi thêm một hàm $u = x_n/x_j$. Chia $F = 0$ cho $x_j^d$. Ta được
$$ u^d + \frac{a_1}{x_j}u^{d - 1} + \dots + \frac{a_d}{x_j^d} = 0 $$
với các hệ số trong $k[V]$. Vậy vành này được sinh bởi $1, u, \dots, u^{d - 1}$ với tư cách một môđun trên $k[V]$. Các tập $V$ với $j = 0, \dots, n - 1$ phủ $X'$. Vậy $X \to X'$ là hữu hạn. Phép nhúng của tập đóng $X'$ trong $\mathbb{P}^{n - 1}$ cũng hữu hạn, và $X \to \mathbb{P}^{n - 1}$ cũng vậy: hãy dùng các tập $\mathbb{P}^{n - 1} \setminus V(x_j)$ ở vị trí của $V$. Các số chiều bằng nhau theo @prop:vdim-finite.

*Phần 2, một bước tổng quát.* Cho $M_0, \dots, M_s$ là các dạng tuyến tính độc lập tuyến tính không có không điểm chung trong $X$. Ta chứng tỏ rằng $[M_0 : \dots : M_s] : X \to \mathbb{P}^s$ là hữu hạn, và rằng $r \le s$. Lấy các $M_j$ làm các tọa độ đầu tiên $x_0, \dots, x_s$. Nếu $s < n$ thì $[0 : \dots : 0 : 1] \notin X$, và ta chiếu từ điểm này. Ảnh $X' \subseteq \mathbb{P}^{n - 1}$ lại không có điểm nào với $x_0 = \dots = x_s = 0$, vì phép chiếu giữ các tọa độ này. Vậy ta có thể lặp lại điều này cho đến khi ta ở trong $\mathbb{P}^s$. Theo phần 1 vành của $X \setminus V(x_j)$ với $j \le s$ là một đại số hữu hạn trên vành của $X' \setminus V(x_j)$, và cứ thế. Có thể hợp thành các đại số hữu hạn, như ta đã thấy sau @def:vdim-finite, nên vành của $X \setminus V(x_j)$ là một đại số hữu hạn trên vành của $\mathbb{P}^s \setminus V(x_j)$. Do đó ánh xạ này hữu hạn. Theo @prop:vdim-finite ảnh của nó là đóng và có số chiều $r$, nên $r \le s$.

*Phần 2, các dạng.* Chọn các dạng tuyến tính $M_0, \dots, M_s$ không có không điểm chung trong $X$ và với $s$ nhỏ nhất có thể. Chúng độc lập tuyến tính. Giả sử ảnh của $X$ trong $\mathbb{P}^s$ không chứa một điểm $q$ nào đó. Khi đó $s$ tổ hợp tuyến tính độc lập của các $M_j$, là các tổ hợp triệt tiêu tại $q$, không có không điểm chung trong $X$. Điều này mâu thuẫn với cách chọn $s$. Vậy ánh xạ là toàn ánh và $s = r$.

*Phần 2, mọi dạng như vậy.* Cho $L_0, \dots, L_r$ không có không điểm chung trong $X$. Nếu chúng phụ thuộc tuyến tính thì ta có thể bỏ đi một số dạng, và bước tổng quát sẽ cho $r \le r - 1$. Vậy chúng độc lập và ánh xạ là hữu hạn. Ảnh của nó là đóng trong $\mathbb{P}^r$ và có số chiều $r$, nên nó là $\mathbb{P}^r$ (@exr:vdim-proper-subset).
:::

Dạng afin của định lý là [[noether-normalization|chuẩn hóa Noether]]: với một đa tạp afin $X \ne \emptyset$ có số chiều $r$ có các dạng tuyến tính theo các tọa độ cho một cấu xạ hữu hạn toàn ánh $X \to \mathbb{A}^r$ (A7, @thm:nlst-noether-normalization). Hypebol với $x + y$ là một ví dụ.

## Khi nào các thớ hữu hạn là đủ

Một đa tạp xạ ảnh không thiếu điểm nào ở vô cực. Ở đó các thớ hữu hạn là đủ, với mọi cấu xạ.

::: proposition prop:vdim-finite-fibres (Các thớ hữu hạn trên một đa tạp xạ ảnh) {lean="none: Mathlib has no finite morphisms of quasi-projective varieties, so a criterion by finite fibres has no statement there"}
Cho $X$ là một đa tạp xạ ảnh và $\varphi : X \to Y$ là một cấu xạ đến một đa tạp tựa xạ ảnh sao cho mọi thớ là hữu hạn. Khi đó $\varphi$ là một cấu xạ hữu hạn.
:::

::: proof
*Đồ thị.* Cho $X \subseteq \mathbb{P}^n$. Đồ thị $\Gamma = \{ (p, \varphi(p)) \}$ là đóng trong $\mathbb{P}^n \times Y$ và đẳng cấu với $X$, và $\varphi$ trở thành phép chiếu đến $Y$ (@prop:mrat-graph). Cố định $q \in Y$. Một siêu phẳng nào đó không gặp thớ hữu hạn trên $q$. Chọn các tọa độ sao cho nó là $x_0 = 0$. Tập $\Gamma \cap V(x_0)$ là đóng trong $\mathbb{P}^n \times Y$, nên ảnh của nó trong $Y$ là đóng (@thm:mrat-complete), và nó không chứa $q$. Thay $Y$ bằng một lân cận mở afin của $q$ nằm ngoài ảnh này, và thay $X$ bằng nghịch ảnh. Bây giờ $x_0$ không có không điểm nào trên $\Gamma$. Vậy $\Gamma$ là đóng trong $U_0 \times Y$, trong đó $U_0 \cong \mathbb{A}^n$ là tập $x_0 \ne 0$. Do đó $\Gamma$ là afin.

*Một vành phân bậc.* Cho $A = k[Y]$, cho $J \subseteq A[x_0, \dots, x_n]$ là iđêan sinh bởi các đa thức thuần nhất theo $x$ và triệt tiêu trên $\Gamma$, và cho $R = A[x_0, \dots, x_n]/J$. Đây là một vành phân bậc, và mỗi phần $R_d$ là một $A$-môđun hữu hạn sinh. Mục đích là thu nhỏ $Y$ và tìm một $d \ge 1$ với tính chất này: hữu hạn hàm $m/x_0^{d - 1}$, với $m$ là một đơn thức bậc $d - 1$, sinh ra $k[\Gamma]$ với tư cách một $A$-môđun. Cho $M = R/x_0R$. Tập $\Gamma$ là tập không điểm của $J$ trong $\mathbb{P}^n \times Y$ (@prop:mrat-product). Hãy tính giá trị các hệ số của các đa thức của nó tại $q$. Các dạng ta thu được không có không điểm chung với $x_0$ trong $\mathbb{P}^n$. Theo Nullstellensatz xạ ảnh (@thm:pvar-nullstellensatz) chúng cùng với $x_0$ sinh ra mọi dạng có một bậc $d \ge 1$ nào đó. Vậy theo môđun $J$ và $x_0$ mỗi dạng bậc $d$ bằng một dạng có các hệ số trong $\mathfrak{m}_q$, tức là
$$ M_d = \mathfrak{m}_q M_d . $$

*Thu nhỏ $Y$ lần nữa.* Theo bổ đề Nakayama (A6, @thm:jrad-nakayama), áp dụng cho địa phương hóa của $M_d$ tại $\mathfrak{m}_q$, địa phương hóa này bằng $0$. Vì $M_d$ hữu hạn sinh, có $f \in A$ với $f(q) \ne 0$ và $fM_d = 0$. Thay $Y$ bằng $D(f)$, tức là cho phép mẫu $f$ ở mọi nơi. Khi đó $M_d = 0$, nên $R_d = x_0R_{d - 1}$. Với $e \ge d$ môđun $R_e$ được sinh bởi các tích của $R_d$ với các đơn thức bậc $e - d$, nên cũng có $R_e = x_0R_{e - 1}$, và bằng quy nạp
$$ R_e = x_0^{e - d + 1}R_{d - 1} \qquad (e \ge d - 1) . $$ {#eq:vdim-graded-step}

*Vành của $\Gamma$.* Đại số $k[\Gamma]$ được sinh trên $A$ bởi các hàm $x_i/x_0$. Vậy mỗi phần tử của nó là $G/x_0^e$ với $G \in R_e$, và ta có thể lấy $e \ge d - 1$. Theo @eq:vdim-graded-step nó bằng $H/x_0^{d - 1}$ với $H \in R_{d - 1}$. Vì vậy hữu hạn hàm $x^\alpha/x_0^{d - 1}$ với $\lvert \alpha \rvert = d - 1$ sinh ra $k[\Gamma]$ với tư cách một $A$-môđun. Đây là điều kiện của @def:vdim-finite gần $q$.
:::

::: check chk:vdim-finite
1. Ánh xạ $\mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^3 - t$, có hữu hạn không? $t$ thỏa mãn phương trình monic nào?
2. Chiếu đường conic $V(xz - y^2) \subseteq \mathbb{P}^2$ từ điểm $[0 : 1 : 0]$. Bạn được ánh xạ $\mathbb{P}^1 \to \mathbb{P}^1$ nào với phép tham số hóa $[s^2 : st : t^2]$, và các thớ có bao nhiêu điểm?
3. Vì sao nói chung phép chiếu từ một điểm $p$ của $X$ không là một cấu xạ trên toàn bộ $X$, và chứng minh của @thm:vdim-projection dùng $p \notin X$ ở đâu?
:::
