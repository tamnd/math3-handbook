---
title: "Ước Weil"
source: content/G13-schemes/09-line-bundles-and-divisors/04-lbd-weil.md
source_hash: "c35c1e28"
translator: agent
reviewed_by: ""
---

## Cấp và ước

Trong mục này, $X$ là một lược đồ Noether nguyên chuẩn tắc với trường hàm $K = K(X)$.

::: definition def:lbd-weil (Ước nguyên tố, ước Weil)
Một **ước nguyên tố trên một lược đồ** $X$ là một lược đồ con đóng nguyên $Y$ có đối chiều $1$. Một **ước Weil** trên $X$ là một phần tử $D = \sum_Y n_Y Y$ của nhóm abel tự do $\operatorname{Div}(X)$ trên các ước nguyên tố: $n_Y \in \mathbb{Z}$, và chỉ có hữu hạn $n_Y$ khác $0$. Ước $D$ là *hữu hiệu*, viết là $D \geq 0$, nếu mọi $n_Y \geq 0$.
:::

::: lean def:lbd-weil
:::

Một lược đồ con đóng nguyên được xác định bởi điểm tổng quát của nó. Vậy các ước nguyên tố ứng với các điểm $y$ có $\dim\mathcal{O}_{X, y} = 1$. Một vành địa phương như vậy là Noether và đóng nguyên. Vậy nó là một vành định giá rời rạc (@thm:dede-dvr), với một định giá $v_Y : K^\times \to \mathbb{Z}$. Ta gọi $v_Y(f)$ là *cấp* của $f$ dọc theo $Y$. Nếu nó dương thì $f$ có một không điểm dọc theo $Y$, và nếu nó âm thì hàm có một cực điểm.

::: lemma lem:lbd-finite (Hữu hạn không điểm và cực điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với $f \in K^\times$, chỉ có hữu hạn ước nguyên tố $Y$ có $v_Y(f) \neq 0$.
:::

::: proof
Lược đồ $X$ là một hợp hữu hạn của các tập mở afin $U = \operatorname{Spec} A$. Các ước nguyên tố cắt $U$ ứng với các iđêan nguyên tố có độ cao $1$ của $A$. Cho $f = a/b$ với $a, b \in A$ khác không. Nếu $v_{\mathfrak{p}}(f) \neq 0$ thì $a \in \mathfrak{p}$ hoặc $b \in \mathfrak{p}$. Một iđêan nguyên tố có độ cao $1$ chứa $a \neq 0$ là tối tiểu trên $(a)$, và trong một vành Noether chỉ có hữu hạn iđêan như thế (@cor:prsp-minimal-components, @thm:prsp-components).
:::

Vậy *ước của hàm* $f$ được xác định:
$$ \operatorname{div} f = \sum_Y v_Y(f)\,Y . $$ {#eq:lbd-div}
Vì $v_Y(fg) = v_Y(f) + v_Y(g)$, các ước của các hàm lập thành một nhóm con. Chúng được gọi là các ước *chính*.

::: definition def:lbd-class-group (Nhóm lớp) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
**Nhóm lớp ước Weil** của $X$ là thương $\operatorname{Cl}(X)$ của $\operatorname{Div}(X)$ theo các ước chính. Hai ước là *tương đương tuyến tính*, viết là $D \sim E$, nếu $D - E$ là ước chính.
:::

Với $X = \operatorname{Spec} A$, trong đó $A$ là một miền Dedekind, các ước nguyên tố là các iđêan nguyên tố khác không. Theo @thm:dede-factorization, $\operatorname{Div}(X)$ là nhóm các iđêan phân, và $\operatorname{Cl}(X) = \operatorname{Cl}(A)$. Chẳng hạn, $\operatorname{div}(12) = 2(2) + (3)$ trên $\operatorname{Spec}\mathbb{Z}$.

::: example ex:lbd-plane-function (Một hàm trên mặt phẳng)
Cho $k$ là một trường và $f = (x^2 - y^2)/z^2$ trên $\mathbb{P}^2_k$. Ước nguyên tố duy nhất không cắt $D_+(z)$ là $V_+(z)$. Trên $D_+(z)$, hàm này là $(x/z - y/z)(x/z + y/z)$. Nếu đặc số khác $2$ thì hai nhân tử không tỉ lệ với nhau, và
$$ \operatorname{div} f = V_+(x - y) + V_+(x + y) - 2V_+(z) . $$ {#eq:lbd-plane-function}
Hệ số tại $V_+(z)$ được tính trên $D_+(x)$: ở đó $f = (1 - (y/x)^2)/(z/x)^2$, và tử số không chia hết cho $z/x$. Trong đặc số $2$, hai đường thẳng trùng nhau, và $\operatorname{div} f = 2V_+(x - y) - 2V_+(z)$. Thương của hai dạng bậc ba trong @fig:lbd-divisor được xét theo cùng cách này.
:::

::: figure fig:lbd-divisor {fig=g13-lbd-divisor width=0.9}
Hàm $f = z(xy - z^2)/(x + y)^3$ trên mặt phẳng, vẽ theo các tọa độ $x/z$ và $y/z$. Đường hypebol $xy = z^2$ là một không điểm cấp $1$. Đường thẳng $x + y = 0$ là một cực điểm cấp $3$. Đường thẳng $z = 0$ ở vô cực không có trong hình, và ở đó $f$ có một không điểm cấp $1$. Các dấu cho biết nơi $f$ dương và nơi nó âm.
:::

::: proposition prop:lbd-factorial-ring (Nhóm lớp bằng không) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $A$ là một miền nguyên Noether đóng nguyên. Khi đó $\operatorname{Cl}(\operatorname{Spec} A) = 0$ khi và chỉ khi $A$ là một miền phân tích duy nhất. Trong trường hợp này, các ước nguyên tố là các $V(f)$ với $f$ là các phần tử nguyên tố, và $\operatorname{div} f = V(f)$.
:::

::: proof
Theo @prop:kpit-ufd, vành $A$ là một miền phân tích duy nhất khi và chỉ khi mỗi iđêan nguyên tố có độ cao $1$ là iđêan chính. Nếu $\mathfrak{p} = (f)$ có độ cao $1$ thì $v_{\mathfrak{p}}(f) = 1$. Với một iđêan nguyên tố khác $\mathfrak{q}$ có độ cao $1$, ta có $f \notin \mathfrak{q}$, nên $v_{\mathfrak{q}}(f) = 0$. Do đó $\operatorname{div} f = V(\mathfrak{p})$. Ngược lại, cho $V(\mathfrak{p}) = \operatorname{div} f$. Theo @thm:lbd-intersection, $f \in A$, nên $f \in \mathfrak{p}A_{\mathfrak{p}} \cap A = \mathfrak{p}$. Với $g \in \mathfrak{p}$, $g \neq 0$, mọi cấp của $g/f$ đều ít nhất là $0$. Vậy $g/f \in A$ theo cùng định lý ấy, và $\mathfrak{p} = (f)$.
:::

Vậy $\operatorname{Cl}(\mathbb{A}^n_k) = 0$ với mỗi trường $k$, và $\operatorname{Cl}(\mathbb{A}^n_{\mathbb{Z}}) = 0$, vì các vành đa thức trên $k$ và trên $\mathbb{Z}$ có tính phân tích duy nhất.

## Bỏ đi một tập con đóng

::: proposition prop:lbd-open (Nhóm lớp của một tập con mở) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $Z$ là một tập con đóng của $X$ với $Z \neq X$, và $U = X \setminus Z$. Gọi $Z_1, \dots, Z_r$ là các thành phần bất khả quy của $Z$ có đối chiều $1$ trong $X$. Khi đó dãy
$$ \mathbb{Z}^r \xrightarrow{\ (n_i) \mapsto \sum n_i[Z_i]\ } \operatorname{Cl}(X) \xrightarrow{\ Y \mapsto Y \cap U\ } \operatorname{Cl}(U) \to 0 $$ {#eq:lbd-open}
là khớp. Ở đây $Y \cap U$ được tính là $0$ nếu nó rỗng. Nói riêng, $\operatorname{Cl}(X) \cong \operatorname{Cl}(U)$ nếu mỗi thành phần của $Z$ có đối chiều ít nhất là $2$.
:::

::: proof
Các điểm có đối chiều một của $U$ là các điểm như vậy của $X$ nằm trong $U$, với cùng các vành địa phương. Vậy $Y \mapsto Y \cap U$ là một song ánh từ các ước nguyên tố của $X$ cắt $U$ đến các ước nguyên tố của $U$, và nó bảo toàn các cấp. Do đó $\operatorname{div}_X f$ thu hẹp thành $\operatorname{div}_U f$. Ánh xạ thứ hai được xác định và là toàn ánh. Hợp thành của hai ánh xạ là $0$.

Cho $D \in \operatorname{Div}(X)$ thu hẹp thành $\operatorname{div}_U f$. Khi đó chỉ các ước nguyên tố $Y \subseteq Z$ xuất hiện trong $D - \operatorname{div}_X f$. Một $Y$ như vậy nằm trong một thành phần bất khả quy $Z'$ của $Z$, và $Z' \neq X$. Vì đối chiều của $Y$ là $1$, ta được $Y = Z'$. Vậy $Y$ là một trong các $Z_i$.
:::

::: theorem thm:lbd-class-pn (Nhóm lớp của không gian xạ ảnh) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường và $n \geq 1$. Các ước nguyên tố của $\mathbb{P}^n_k$ là các $V_+(F)$ với $F$ là các dạng bất khả quy, và $F$ là duy nhất sai khác một nhân tử trong $k^\times$. Quy tắc $V_+(F) \mapsto \deg F$ cho một đẳng cấu
$$ \deg : \operatorname{Cl}(\mathbb{P}^n_k) \to \mathbb{Z} . $$ {#eq:lbd-class-pn}
:::

::: proof
Đặt $S = k[x_0, \dots, x_n]$. Cho $F$ là một dạng bất khả quy bậc $d$. Khi đó $(F)$ là một iđêan nguyên tố thuần nhất của $S$. Nó là một điểm $y$ của $\operatorname{Proj} S = \mathbb{P}^n_k$, vì $n \ge 1$ (@prop:prj-projective-space), và bao đóng của điểm này là $V_+(F)$. Nếu $x_i \notin (F)$ thì iđêan nguyên tố của $y$ trong $A_i = S_{(x_i)}$ gồm các phần tử $FG/x_i^{d + e}$ với $G \in S_e$. Vậy nó được sinh bởi $F/x_i^d$. Nó có độ cao $1$ theo @thm:kpit-principal. Do đó $V_+(F)$ là một ước nguyên tố, và $F/x_i^d$ có cấp $1$ dọc theo nó. Dọc theo các ước nguyên tố khác cắt $U_i$, cấp của hàm này là $0$.

Đặt $H = V_+(x_0)$. Theo hai câu trên, với $F \ne cx_0$,
$$ \operatorname{div}(F/x_0^d) = V_+(F) - dH . $$ {#eq:lbd-form-divisor}
Để tính hệ số tại $H$, lấy một $i \neq 0$. Trên $U_i$, hàm này là $(F/x_i^d)/(x_0/x_i)^d$, và $F/x_i^d$ có cấp $0$ dọc theo $H$.

Ngược lại, cho $Y \neq H$ là một ước nguyên tố. Nó cắt $U_0$, vì một ước nguyên tố nằm trong $H$ thì bằng $H$. Khi đó $Y \cap U_0 = V(g)$ với một phần tử nguyên tố $g$ của $A_0$ theo @prop:lbd-factorial-ring. Với $d$ nhỏ nhất sao cho $F = x_0^dg \in S$, dạng $F$ không chia hết cho $x_0$. Dạng này bất khả quy, vì một phân tích của $F$ cho một phân tích của $g$. Tập $V_+(F)$ bất khả quy, và nó trùng với $Y$ trên $U_0$. Vậy $V_+(F) = Y$.

Theo @eq:lbd-form-divisor, mỗi lớp là một bội của $[H]$. Giả sử $mH = \operatorname{div} f$. Trên $U_0 = \mathbb{A}^n_k$, ước này là $0$. Vậy $f$ là phần tử khả nghịch của $A_0$ theo @cor:lbd-codim-one, tức là một hằng số, và $m = 0$. Vậy $m \mapsto m[H]$ là một đẳng cấu $\mathbb{Z} \to \operatorname{Cl}(\mathbb{P}^n_k)$. Lớp của $V_+(F)$ là $\deg(F)[H]$.
:::

Cùng với mệnh đề trước, điều này cho nhóm lớp của mặt phẳng bỏ đi một đường cong (@fig:lbd-complement).

::: corollary cor:lbd-complement (Mặt phẳng bỏ đi một đường cong) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $F$ là một dạng bất khả quy bậc $d$ ba biến trên $k$. Nhóm lớp của $\mathbb{P}^2_k \setminus V_+(F)$ là $\mathbb{Z}/d$.
:::

::: proof
Trong @eq:lbd-open, ảnh của $\mathbb{Z}$ trong $\operatorname{Cl}(\mathbb{P}^2_k) = \mathbb{Z}$ là $d\mathbb{Z}$.
:::

::: figure fig:lbd-complement {fig=g13-lbd-complement width=0.95}
Mặt phẳng bỏ đi một đường conic $C$. Một đường thẳng $L$ là một ước trên phần bù $U$ và có lớp $1$. Hai lần nó tương đương tuyến tính với $C$ trên mặt phẳng, qua hàm $\ell^2/F$. Trên $U$ không có đường cong $C$, nên $2L$ là ước chính ở đó. Nhóm lớp của $U$ có hai phần tử, là lớp của $L$ và $0$.
:::

::: example ex:lbd-real-conic (Trường có ảnh hưởng)
Trên $\mathbb{R}$, dạng $F = x^2 + y^2$ bất khả quy. Vậy mặt phẳng trên $\mathbb{R}$ bỏ đi $V_+(F)$ có nhóm lớp $\mathbb{Z}/2$. Trên $\mathbb{C}$, dạng này có các nhân tử $x \pm iy$, và phần bù của hai đường thẳng có nhóm lớp $0$, vì lớp của một đường thẳng là $1$. Ở đây không có mâu thuẫn. Nhóm lớp trên $k$ được tạo từ các dạng có hệ số trong $k$. Nhưng $x + iy$ không phải là một dạng như vậy, và một lũy thừa của nó nhân với một hằng số cũng không.
:::

::: check chk:lbd-weil
1. Tìm ước của $y^2/(x(x - z))$ trên $\mathbb{P}^2_k$. Kiểm tra rằng bậc của nó là $0$.
2. Cho $X = \operatorname{Spec}\mathbb{Z}[x]$. Tìm ước của $(x^2 - 4)/6$.
3. Tìm $\operatorname{Cl}(U)$ với $U = \mathbb{P}^3_k \setminus Z$, khi $Z$ là một đường thẳng, và khi $Z$ là hợp của một mặt phẳng và một nón bậc hai.
4. Cho $U$ như trong @cor:lbd-complement với $d = 2$, và cho $\ell$ là một dạng tuyến tính. Tìm một hàm trên $U$ có ước là $2(V_+(\ell) \cap U)$.
:::
