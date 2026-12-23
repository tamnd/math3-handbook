---
title: "Ánh xạ liên tục trở thành ánh xạ trơn"
source: content/G9-differential-topology/02-transversality/03-trnv-approximation.md
source_hash: "666c13e4"
translator: agent
reviewed_by: ""
---

Một hàm liên tục trên đường thẳng có thể được thay bằng một hàm trơn ở gần nó: hãy lấy trung bình. Trong một đa tạp cong $N$ không có phép lấy trung bình, vì tổng của hai điểm của $N$ không có nghĩa gì. Lối ra là đặt $N$ vào một không gian Euclid, lấy trung bình ở đó, rồi đẩy kết quả trở lại $N$. Phép đẩy trở lại này là một phép co rút, và mục này dựng nó trước tiên.

## Các hàm nhỏ

Chứng minh của @thm:pou-partition-exists cũng dùng được cho một đa tạp $X$ có biên: trong một bản đồ vào nửa không gian, hãy dùng hạn chế của các hàm bướu trên $\mathbb{R}^m$. Vậy $X$ có các phân hoạch đơn vị trơn, và có các hàm cắt cho các tập đóng như trong @prop:pou-cutoff. Bổ đề sau biến các cận địa phương thành một cận trơn duy nhất.

::: lemma lem:trnv-small-function (Một cận từ các cận địa phương) {lean="none: Mathlib có các phân hoạch đơn vị mà chứng minh dùng, nhưng không có phát biểu nào ở dạng này"}
Cho $(V_i)$ là một phủ mở của $X$ và với mỗi $i$ cho một số $c_i > 0$. Khi đó có một hàm trơn $\eta \colon X \to (0, \infty)$ sao cho mỗi $x \in X$ có một chỉ số $i$ với $x \in V_i$ và $\eta(x) \leq c_i$.
:::

::: proof
Cho $(\psi_i)$ là một phân hoạch đơn vị trơn phụ thuộc phủ $(V_i)$, và đặt $\eta = \sum_i c_i \psi_i$. Tại $x$ chỉ có hữu hạn $\psi_i(x)$ khác $0$, và $\eta(x)$ là một trung bình của các số $c_i$ tương ứng. Vậy $\eta(x)$ không vượt quá số lớn nhất trong các $c_i$ này, và với $i$ ứng với số lớn nhất đó ta có $x \in V_i$.
:::

## Một lân cận có phép co rút

Theo @thm:msrd-whitney, ta có thể xem $N$ là một đa tạp con của một $\mathbb{R}^K$ nào đó, và là một tập con đóng. Trong chương này $|y - y'|$ là khoảng cách trong $\mathbb{R}^K$. @fig:trnv-retraction cho thấy lân cận mà ta muốn có.

::: figure fig:trnv-retraction {fig=g9-trnv-retraction width=0.95}
Đa tạp con $N$ của mặt phẳng có hai thành phần, trục $x$ và đường cong $y = 2/x$ với $x > 0$, vẽ ở gần gốc tọa độ và về phía bên phải. Lân cận tô đậm $U$ gồm các đoạn pháp tuyến ngắn. Phép co rút $\rho$ đưa mỗi đoạn tới điểm của $N$ nằm trên đoạn đó, ở đây nó đưa điểm $u$ tới $\rho(u)$. Hai thành phần tiến lại gần nhau ở vô cực, nên ở đó các đoạn phải ngắn dần.
:::

::: lemma lem:trnv-retraction (Một phép co rút trơn) {lean="none: Mathlib không có lân cận ống"}
Cho $N \subseteq \mathbb{R}^K$ là một đa tạp con nhúng không có biên. Khi đó có một tập mở $U \subseteq \mathbb{R}^K$ chứa $N$ và có một ánh xạ trơn $\rho \colon U \to N$ sao cho $\rho(y) = y$ với mỗi $y \in N$, và $\rho$ là một phép ngập.
:::

::: proof
*Kế hoạch.* Ánh xạ $E(y, v) = y + v$ trên phân thớ pháp $NN$ là một vi phôi địa phương dọc theo lát cắt không. Ta tìm một bán kính thay đổi theo $y$ và làm cho $E$ đơn ánh. Khi đó $\rho$ là ánh xạ ngược của $E$, tiếp theo là phép chiếu lên $N$. Với $N$ compact, đây là @thm:vbd-tubular.

Phân thớ pháp $NN = \{ (y, v) : y \in N, \ v \perp T_yN \}$ là một đa tạp có số chiều $K$ (@prop:vbd-normal-subbundle). Tại $(y, \mathbf{0})$, vi phân của $E$ là ánh xạ đồng nhất trên $T_yN$ và trên không gian pháp, nên nó là một đẳng cấu. Với $y \in N$ và $c > 0$, gọi $V_c(y)$ là tập các cặp $(y', v') \in NN$ với $|y' - y| < c$ và $|v'| < c$. Theo @thm:tgt-inverse-function, khi $c$ đủ nhỏ, $E$ biến $V_c(y)$ vi phôi lên một tập mở. Gọi $R(y)$ là cận trên đúng của tất cả các số $c \leq 1$ như vậy. Khi đó $E$ cũng là một vi phôi trên $V_{R(y)}(y)$, vì tập này là hợp của các tập nhỏ hơn.

Nếu $|y - y'| < R(y)$ thì $V_c(y') \subseteq V_{R(y)}(y)$ với $c = R(y) - |y - y'|$. Vậy $R(y') \geq R(y) - |y - y'|$. Bất đẳng thức này cũng đúng nếu $|y - y'| \geq R(y)$. Do đó $|R(y) - R(y')| \leq |y - y'|$, và $R$ liên tục.

Đặt $D = \{ (y, v) \in NN : |v| < R(y)/2 \}$, một tập mở chứa lát cắt không. Ta chứng tỏ $E$ đơn ánh trên $D$. Cho $y + v = y' + v'$ với cả hai cặp thuộc $D$, và giả sử $R(y') \leq R(y)$. Khi đó $|y - y'| = |v' - v| < R(y)$, nên cả hai cặp nằm trong $V_{R(y)}(y)$, nơi $E$ đơn ánh. Vậy $(y, v) = (y', v')$. Do đó $E$ biến $D$ vi phôi lên một tập mở $U \supseteq N$. Đặt $\rho = \pi \circ (E|_D)^{-1}$ với $\pi(y, v) = y$. Ánh xạ này trơn, nó là một phép ngập vì $\pi$ là một phép ngập, và $\rho(y) = \pi(y, \mathbf{0}) = y$.
:::

Nếu $N$ compact thì một bán kính dùng được cho mọi điểm. Trong trường hợp tổng quát, không có bán kính hằng nào dùng được, như @fig:trnv-retraction cho thấy.

## Định lý xấp xỉ

::: lemma lem:trnv-euclidean (Xấp xỉ trong một không gian Euclid) {lean="none: Mathlib có kết quả này dưới tên Continuous.exists_contMDiff_approx_and_eqOn"}
Cho $A \subseteq X$ là một tập đóng, và cho $f \colon X \to \mathbb{R}^K$ là một ánh xạ liên tục, và trơn trên một tập mở $O \supseteq A$. Cho $\delta \colon X \to (0, \infty)$ là một hàm liên tục. Khi đó có một ánh xạ trơn $g \colon X \to \mathbb{R}^K$ với $|g(x) - f(x)| < \delta(x)$ với mọi $x$, và $g = f$ trên một lân cận của $A$.
:::

::: proof
Chọn một tập mở $O'$ với $A \subseteq O' \subseteq \overline{O'} \subseteq O$. Mỗi điểm $x_0 \in X \setminus \overline{O'}$ có một lân cận mở $V_{x_0} \subseteq X \setminus \overline{O'}$ mà trên đó $|f(x_0) - f(x)| < \delta(x)$, vì cả hai vế liên tục theo $x$. Các tập $O$ và $V_{x_0}$ phủ $X$. Cho $\psi_O$ và $\psi_{x_0}$ tạo thành một phân hoạch đơn vị trơn phụ thuộc phủ này và đặt
$$ g = \psi_O \, f + \sum_{x_0} \psi_{x_0} \, f(x_0) . $$
Ánh xạ này trơn, vì giá của $\psi_O$ nằm trong $O$, nơi $f$ trơn. Trên $O'$ mọi $\psi_{x_0}$ bằng $0$, nên ở đó $g = f$. Tại mỗi $x$ ta có $|g(x) - f(x)| \leq \sum \psi_{x_0}(x) \, |f(x_0) - f(x)|$. Tổng này nhỏ hơn $\delta(x)$, vì mỗi số hạng với $\psi_{x_0}(x) \neq 0$ có $x \in V_{x_0}$.
:::

Cùng với phép co rút, bổ đề này cho **định lý xấp xỉ Whitney** cho các ánh xạ vào một đa tạp.

::: theorem thm:trnv-whitney-approximation (Định lý xấp xỉ Whitney) {lean="none: Mathlib có định lý này cho các ánh xạ vào một không gian vectơ, tức là bổ đề ở trên, nhưng không có cho trường hợp đích là một đa tạp"}
Cho $X$ là một đa tạp có biên hoặc không có biên, cho $N \subseteq \mathbb{R}^K$ là một đa tạp con không có biên và là một tập con đóng, và cho $A \subseteq X$ là một tập đóng, có thể rỗng. Cho $f \colon X \to N$ là một ánh xạ liên tục, và trơn trên một lân cận của $A$, và cho $\delta \colon X \to (0, \infty)$ là một hàm liên tục. Khi đó có một ánh xạ trơn $g \colon X \to N$ và một đồng luân $H \colon X \times [0, 1] \to N$ từ $f$ đến $g$ sao cho

1. $|H(x, t) - f(x)| < \delta(x)$ với mọi $x$ và $t$;
2. $H(x, t) = f(x)$ với mọi $t$ và mọi $x$ trong một lân cận của $A$, nên ở đó cũng có $g = f$.
:::

::: proof
Cho $\rho \colon U \to N$ là phép co rút của @lem:trnv-retraction. Tập
$$ O = \{ (x, u) \in X \times U : |\rho(u) - f(x)| < \delta(x) \} $$ {#eq:trnv-good-pairs}
mở trong $X \times \mathbb{R}^K$ và chứa $(x, f(x))$ với mỗi $x$. Vậy mỗi $x_0$ có một lân cận mở $V$ và một số $c > 0$ sao cho $(x, u) \in O$ mỗi khi $x \in V$ và $|u - f(x)| \leq c$. Theo @lem:trnv-small-function, có một hàm trơn $\eta \colon X \to (0, \infty)$ sao cho
$$ (x, u) \in O \qquad \text{mỗi khi } |u - f(x)| \leq \eta(x) . $$ {#eq:trnv-eta}
Theo @lem:trnv-euclidean, có một ánh xạ trơn $g_0 \colon X \to \mathbb{R}^K$ với $|g_0 - f| < \eta$ và $g_0 = f$ ở gần $A$. Điểm $(1 - t) f(x) + t g_0(x)$ cách $f(x)$ một khoảng nhỏ hơn $\eta(x)$, nên ta có thể định nghĩa
$$ H(x, t) = \rho\bigl( (1 - t) f(x) + t \, g_0(x) \bigr) , \qquad g = \rho \circ g_0 . $$ {#eq:trnv-straight-homotopy}
Ánh xạ $H$ này liên tục, $H(x, 0) = \rho(f(x)) = f(x)$, và $g$ trơn. Khẳng định 1 chính là định nghĩa của $O$. Ở gần $A$ ta có $g_0 = f$, nên $H(x, t) = \rho(f(x)) = f(x)$.
:::

Tập $A$ là phần của $X$ mà ta không muốn có thay đổi. Giả thiết rằng $f$ trơn khi xem như một ánh xạ trên $A$ là chưa đủ: hàm $f(x) = |x|$ trên $\mathbb{R}$ là hằng trên $A = \{0\}$, và không có hàm trơn $g$ nào trùng với $f$ ở gần $0$.

Với các đa tạp có biên, một đồng luân trơn của các ánh xạ $X \to N$ là một ánh xạ trơn $H \colon X \times \mathbb{R} \to N$, như trong @def:pou-smooth-homotopy. Tích $X \times [0, 1]$ có các góc trên $\partial X \times \{0, 1\}$, còn $X \times \mathbb{R}$ thì không có góc nào: nó là một đa tạp có biên $\partial X \times \mathbb{R}$.

::: corollary cor:trnv-smooth-homotopy (Các ánh xạ trơn đồng luân với nhau thì đồng luân trơn với nhau) {lean="none: Mathlib không có đồng luân trơn giữa các ánh xạ của đa tạp"}
Cho $f_0, f_1 \colon X \to N$ là các ánh xạ trơn và đồng luân với nhau. Khi đó có một ánh xạ trơn $G \colon X \times \mathbb{R} \to N$ với $G(x, t) = f_0(x)$ khi $t \leq 0$ và $G(x, t) = f_1(x)$ khi $t \geq 1$. Nếu tại mỗi điểm của một lân cận của một tập đóng $A \subseteq X$ đồng luân đã cho là hằng theo $t$, thì có thể chọn $G$ là hằng theo $t$ ở gần $A$.
:::

::: proof
Cho $H \colon X \times [0, 1] \to N$ là một đồng luân từ $f_0$ đến $f_1$, và cho $h$ là hàm bậc thang trơn của @lem:pou-step. Ánh xạ $H'(x, t) = H(x, h(3t - 1))$ trên $X \times \mathbb{R}$ liên tục. Nó bằng $f_0(x)$ khi $t \leq 1/3$ và bằng $f_1(x)$ khi $t \geq 2/3$. Vậy nó trơn trên một tập mở chứa tập đóng $X \times \bigl( (-\infty, 0] \cup [1, \infty) \bigr)$. Nếu $H$ là hằng theo $t$ trên một tập mở $V \supseteq A$, hãy chọn một lân cận đóng $A'$ của $A$ với $A' \subseteq V$. Khi đó $H'(x, t) = f_0(x)$ trên $V \times \mathbb{R}$, nên $H'$ cũng trơn ở gần $A' \times \mathbb{R}$. Áp dụng @thm:trnv-whitney-approximation cho đa tạp $X \times \mathbb{R}$, ánh xạ $H'$ và hợp của các tập đóng trên. Ánh xạ mới là $G$. Nó bằng $H'$ trên $A' \times \mathbb{R}$, nên nó là hằng theo $t$ ở đó.
:::

Vậy các lớp đồng luân trơn của các ánh xạ trơn $X \to N$ cũng chính là các lớp đồng luân của các ánh xạ liên tục. Điều này và @thm:trnv-homotopy dưới đây chứng minh những gì G4 đã phát biểu trong @prop:pou-approximation.

## Một ống quanh một đa tạp con compact

Phép co rút cũng cho ta các lân cận bên trong một đa tạp. Cho $Z$ là một đa tạp con của $M \subseteq \mathbb{R}^K$. Phân thớ pháp của nó trong $M$ là
$$ \nu_Z = \{ (z, v) : z \in Z, \ v \in T_zM, \ v \perp T_zZ \} . $$ {#eq:trnv-normal}
Đây là một phân thớ vectơ trên $Z$ có hạng bằng đối chiều của $Z$ trong $M$, và nó đẳng cấu với thương của $TM|_Z$ theo $TZ$. Với $c > 0$, gọi $D_c\nu_Z$ là tập các cặp với $|v| < c$.

::: lemma lem:trnv-injective-near (Đơn ánh ở gần một tập compact) {lean="none: một tổ hợp các kết quả về tính compact của Mathlib, không phải một phát biểu đơn lẻ"}
Cho $E \colon P \to M$ là một ánh xạ liên tục giữa các đa tạp và đơn ánh trên một tập compact $C \subseteq P$. Nếu mỗi điểm của $C$ có một lân cận mà trên đó $E$ đơn ánh thì $E$ đơn ánh trên một lân cận của $C$.
:::

::: proof
Cho $C_1 \supseteq C_2 \supseteq \dots$ là các lân cận compact của $C$ có giao là $C$. Nếu khẳng định sai thì với mỗi $j$ có $p_j \neq q_j$ trong $C_j$ với $E(p_j) = E(q_j)$. Sau khi chuyển sang một dãy con, $p_j \to p$ và $q_j \to q$, và cả hai giới hạn nằm trong $C$. Theo tính liên tục, $E(p) = E(q)$, nên $p = q$. Khi $j$ đủ lớn, các điểm $p_j$ và $q_j$ nằm trong lân cận của $p$ mà trên đó $E$ đơn ánh, và đây là một mâu thuẫn.
:::

::: lemma lem:trnv-compact-tube (Ống của một đa tạp con compact) {lean="none: Mathlib không có lân cận ống"}
Cho $Z$ là một đa tạp con compact của $M$, cả hai không có biên. Khi $c > 0$ đủ nhỏ, có một vi phôi $e$ từ $D_c\nu_Z$ lên một lân cận mở của $Z$ trong $M$ với $e(z, \mathbf{0}) = z$ với mọi $z \in Z$. Với $v \in \nu_Z$ nằm trên $z$, đạo hàm của $t \mapsto e(z, tv)$ tại $t = 0$ là $v$.
:::

::: proof
Cho $M \subseteq \mathbb{R}^K$ là một tập con đóng, với phép co rút $\rho \colon U \to M$ của @lem:trnv-retraction. Vì $Z$ compact, ta có $z + v \in U$ với mọi $(z, v) \in \nu_Z$ có $|v|$ đủ nhỏ, và ta đặt $e(z, v) = \rho(z + v)$. Vì $\rho$ là ánh xạ đồng nhất trên $M$, ánh xạ $d\rho_z$ là đồng nhất trên $T_zM$. Vậy $de$ tại $(z, \mathbf{0})$ là đồng nhất trên $T_zZ$ và trên các vectơ pháp tuyến. Các vectơ này sinh ra $T_zM$, và các số chiều bằng nhau, nên $de$ là một đẳng cấu ở đó. Theo định lý hàm ngược, $e$ là một vi phôi địa phương tại mỗi điểm của lát cắt không. Lát cắt không là tập compact, và $e$ đơn ánh trên đó. Theo @lem:trnv-injective-near, $e$ đơn ánh trên một lân cận của lát cắt không, và trên một lân cận nhỏ hơn nó cũng là một vi phôi địa phương. Do tính compact, lân cận này chứa $D_c\nu_Z$ với một $c > 0$ nào đó. Một vi phôi địa phương đơn ánh là một vi phôi lên một tập mở.
:::

Chương 5 chứng minh điều này cho mỗi đa tạp con là tập con đóng, và chứng minh rằng ống là duy nhất sai khác một phép đẳng luân (isotopy).

::: check chk:trnv-approximation
1. Với $N = S^{n-1} \subset \mathbb{R}^n$, các đoạn pháp tuyến, tập $U$ lớn nhất có thể và ánh xạ $\rho$ là gì?
2. Chứng minh của @cor:trnv-smooth-homotopy dùng hàm bậc thang trơn $h$ ở chỗ nào?
3. Ánh xạ $E \colon \mathbb{R} \to S^1$, $E(t) = (\cos t, \sin t)$, đơn ánh ở gần mỗi điểm. Với những khoảng compact $C$ nào thì @lem:trnv-injective-near áp dụng được?
:::
