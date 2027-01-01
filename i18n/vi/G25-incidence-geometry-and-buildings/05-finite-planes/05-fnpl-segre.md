---
title: "Định lý Segre"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/05-fnpl-segre.md
source_hash: "2da75580"
translator: agent
reviewed_by: ""
---

Theo @prop:fnpl-conic-oval, một cônic của $\mathbf{P}^2(\mathbb{F}_q)$ là một oval. Định nghĩa của một oval chỉ dùng các điểm và các đường thẳng, còn một cônic được cho bởi một phương trình bậc $2$. Năm 1955, Beniamino Segre đã chứng minh rằng khi $q$ lẻ, hai khái niệm này trùng nhau [@segre1955]. Chứng minh dưới đây dùng bổ đề của ông về các tiếp tuyến tại ba điểm của một oval, và sau đó dùng một phép tính theo tọa độ. Trong mục này, $q$ là một lũy thừa của số nguyên tố, và $O$ là một oval của $\mathbf{P}^2(\mathbb{F}_q)$.

## Bổ đề về các tiếp tuyến

Ta cần một sự kiện về tích của mọi phần tử khác $0$ của một trường.

::: lemma lem:fnpl-wilson (Tích các phần tử khả nghịch) {lean="none: Mathlib has the statement for the integers modulo a prime as ZMod.wilsons_lemma; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Tích của mọi phần tử của $\mathbb{F}_q^\times$ là $-1$.
:::

::: proof
Nhóm $\mathbb{F}_q^\times$ có $q - 1$ phần tử, nên $\lambda^{q - 1} = 1$ với mỗi $\lambda \in \mathbb{F}_q^\times$. Vậy đa thức $x^{q - 1} - 1$ có $q - 1$ nghiệm đôi một khác nhau $\lambda \in \mathbb{F}_q^\times$, và $x^{q - 1} - 1 = \prod_{\lambda} (x - \lambda)$. So sánh các hệ số tự do: $-1 = (-1)^{q - 1} \prod_\lambda \lambda$. Nếu $q$ lẻ, thì $(-1)^{q - 1} = 1$. Nếu $q$ chẵn, thì $-1 = 1$. Trong cả hai trường hợp, $\prod_\lambda \lambda = -1$.
:::

Ta viết một đường thẳng của $\mathbf{P}^2(\mathbb{F}_q)$ là tập các không điểm của một dạng tuyến tính $u(x) = u_1 x_1 + u_2 x_2 + u_3 x_3$ khác $0$. Đường thẳng xác định dạng này sai khác một thừa số khác $0$. Với một điểm $X$ của $O$, ta viết $x$ cho một vectơ của $X$ và $t_X$ cho một dạng tuyến tính có tập các không điểm là tiếp tuyến tại $X$.

::: lemma lem:fnpl-tangents (Bổ đề của Segre về các tiếp tuyến) {lean="none: this library has not stated it yet"}
Cho $X_1, X_2, X_3$ là ba điểm đôi một khác nhau của một oval $O$ của $\mathbf{P}^2(\mathbb{F}_q)$, với các vectơ $x_1, x_2, x_3$ và các dạng tiếp tuyến $t_1, t_2, t_3$. Khi đó
$$ t_1(x_2) \, t_2(x_3) \, t_3(x_1) = t_1(x_3) \, t_2(x_1) \, t_3(x_2) , $$ {#eq:fnpl-tangents}
và sáu số này đều khác $0$.
:::

::: proof
Tiếp tuyến tại $X_i$ cắt $O$ chỉ tại $X_i$, nên $t_i(x_j) \ne 0$ với $j \ne i$. Mỗi vế của @eq:fnpl-tangents chứa mỗi vectơ $x_j$ và mỗi dạng $t_i$ đúng một lần. Vậy một thừa số khác $0$ trên một vectơ hay trên một dạng nhân cả hai vế với cùng một số, và khẳng định không phụ thuộc vào các cách chọn này.

Các điểm $X_1, X_2, X_3$ không cùng nằm trên một đường thẳng, nên $x_1, x_2, x_3$ là một cơ sở của $\mathbb{F}_q^3$. Cho $M$ là ma trận khả nghịch có các cột $x_1, x_2, x_3$. Phép biến đổi xạ ảnh của $M^{-1}$ biến $O$ lên một oval $O'$ và biến $X_i$ thành điểm $E_i$ của vectơ $e_i$. Tiếp tuyến của $O'$ tại $E_i$ là tập các không điểm của $t_i \circ M$, và $(t_i \circ M)(e_j) = t_i(x_j)$. Vậy @eq:fnpl-tangents cho $O$ là cùng một phương trình như cho $O'$. Do đó ta có thể giả sử $x_i = e_i$, và ta viết các tọa độ là $x, y, z$.

Tiếp tuyến tại $E_1 = [1 : 0 : 0]$ đi qua $E_1$, nên tiếp tuyến đó là $y = k_1 z$ với $k_1 = -t_1(e_3)/t_1(e_2) \ne 0$. Tương tự, tiếp tuyến tại $E_2$ là $z = k_2 x$ với $k_2 = -t_2(e_1)/t_2(e_3)$, và tiếp tuyến tại $E_3$ là $x = k_3 y$ với $k_3 = -t_3(e_2)/t_3(e_1)$. Khi đó
$$ k_1 k_2 k_3 = - \frac{t_1(e_3) \, t_2(e_1) \, t_3(e_2)}{t_1(e_2) \, t_2(e_3) \, t_3(e_1)} , $$
và @eq:fnpl-tangents tương đương với $k_1 k_2 k_3 = -1$.

Các đường thẳng đi qua $E_1$ là $z = 0$, tức là $E_1 E_2$, và các đường thẳng $y = \lambda z$ với $\lambda \in \mathbb{F}_q$. Đường thẳng $y = 0$ là $E_1 E_3$. Vậy các đường thẳng $y = \lambda z$ với $\lambda \ne 0$ và $\lambda \ne k_1$ là $q - 2$ đường thẳng đi qua $E_1$, không phải là tiếp tuyến và không chứa $E_2$ hay $E_3$. Mỗi đường thẳng trong số đó chứa đúng một điểm của $O \setminus \{E_1, E_2, E_3\}$.

Cho $P = [p_1 : p_2 : p_3]$ là một điểm của $O \setminus \{E_1, E_2, E_3\}$. Khi đó $p_3 \ne 0$, vì nếu không thì $P$ nằm trên đường thẳng $E_1 E_2$ và ba điểm của $O$ cùng nằm trên một đường thẳng. Tương tự, $p_1 \ne 0$ và $p_2 \ne 0$. Điểm $P$ nằm trên đường thẳng $y = (p_2/p_3) z$ đi qua $E_1$. $q - 2$ điểm của $O \setminus \{E_1, E_2, E_3\}$ và $q - 2$ đường thẳng ở trên tương ứng với nhau theo cách này. Vậy $p_2/p_3$ chạy qua $\mathbb{F}_q^\times \setminus \{k_1\}$ đúng một lần, và theo @lem:fnpl-wilson,
$$ \prod_P \frac{p_2}{p_3} = \frac{-1}{k_1} . $$
Cùng lập luận đó tại $E_2$, với các đường thẳng $z = \mu x$, và tại $E_3$, với các đường thẳng $x = \nu y$, cho
$$ \prod_P \frac{p_3}{p_1} = \frac{-1}{k_2} , \qquad \prod_P \frac{p_1}{p_2} = \frac{-1}{k_3} . $$
Nhân ba phương trình này với nhau. Ở vế trái, mỗi thừa số là $(p_2/p_3)(p_3/p_1)(p_1/p_2) = 1$. Vậy $1 = -1/(k_1 k_2 k_3)$, và $k_1 k_2 k_3 = -1$.
:::

Chứng minh dùng được cho mỗi $q$, lẻ hay chẵn. Với $q = 2$ và $q = 3$, tập $O \setminus \{E_1, E_2, E_3\}$ rỗng hoặc có một điểm, và lập luận vẫn đúng.

::: example ex:fnpl-tangents-conic (Bổ đề trên cônic $C_0$)
Lấy $X_1 = [1 : 0 : 0]$, $X_2 = [0 : 0 : 1]$ và $X_3 = [1 : t : t^2]$ với $t \ne 0$ trên $C_0$. Theo @prop:fnpl-conic-oval, các dạng tiếp tuyến là $t_1 = z$, $t_2 = x$ và $t_3 = t^2 x - 2 t y + z$. Khi đó $t_1(x_2) t_2(x_3) t_3(x_1) = 1 \cdot 1 \cdot t^2$ và $t_1(x_3) t_2(x_1) t_3(x_2) = t^2 \cdot 1 \cdot 1$. Hai vế bằng nhau.
:::

## Định lý

Đây là kế hoạch của chứng minh.

1. Chọn tọa độ trong đó ba điểm của $O$ là $E_1, E_2, E_3$, và đổi tỉ lệ các tọa độ sao cho các tiếp tuyến tại đó là $y + z = 0$, $z + x = 0$ và $x + y = 0$.
2. Với một điểm thứ tư $P$ của $O$, áp dụng bổ đề về các tiếp tuyến cho các tam giác $E_1 E_2 P$ và $E_2 E_3 P$. Điều này cho tiếp tuyến tại $P$.
3. Điểm $P$ nằm trên tiếp tuyến của chính nó. Vì $2 \ne 0$, điều này cho thấy $P$ nằm trên cônic $y z + z x + x y = 0$.
4. Cả $O$ và cônic đều có $q + 1$ điểm, nên chúng bằng nhau.

::: theorem thm:fnpl-segre (Segre) {lean="none: Mathlib has no ovals; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Giả sử $q$ lẻ. Khi đó mỗi oval của $\mathbf{P}^2(\mathbb{F}_q)$ là một cônic.
:::

::: proof
*Bước 1.* Cho $O$ là một oval, và chọn ba điểm của $O$. Như trong chứng minh của @lem:fnpl-tangents, một phép biến đổi xạ ảnh chuyển ba điểm này tới $E_1, E_2, E_3$. Ảnh của một cônic là một cônic, nên chỉ cần chỉ ra rằng oval mới, vẫn gọi là $O$, là một cônic. Các dạng tiếp tuyến tại $E_1, E_2, E_3$ có dạng
$$ t_1 = a y + b z, \qquad t_2 = c x + d z, \qquad t_3 = e x + f y , $$
với $a, b, c, d, e, f$ khác $0$. Theo @lem:fnpl-tangents, $t_1(e_2) t_2(e_3) t_3(e_1) = t_1(e_3) t_2(e_1) t_3(e_2)$, tức là $a d e = b c f$. Bây giờ đổi tọa độ bởi $w = \Delta w'$, trong đó $\Delta = \mathrm{diag}(\delta_1, \delta_2, \delta_3)$ với $\delta_1 = d/c$, $\delta_2 = b/a$ và $\delta_3 = 1$. Đây là phép biến đổi xạ ảnh của $\Delta^{-1}$. Phép biến đổi này cố định $E_1, E_2, E_3$, và một dạng $t$ trở thành $t \circ \Delta$. Vậy các dạng trở thành
$$ t_1 = b (y + z), \qquad t_2 = d (x + z), \qquad t_3 = \frac{e d}{c} x + \frac{f b}{a} y = \frac{e d}{c} (x + y) , $$
trong đó bước cuối dùng $a d e = b c f$. Vậy ta có thể giả sử rằng các tiếp tuyến tại $E_1, E_2, E_3$ là $y + z = 0$, $z + x = 0$ và $x + y = 0$.

*Bước 2.* Cho $P = [p_1 : p_2 : p_3]$ là một điểm của $O \setminus \{E_1, E_2, E_3\}$, và cho $u = u_1 x + u_2 y + u_3 z$ là một dạng của tiếp tuyến tại $P$. Điểm $P$ không nằm trên tiếp tuyến tại $E_2$, nên $p_1 + p_3 \ne 0$. Tương tự, $p_2 + p_3 \ne 0$ và $p_1 + p_2 \ne 0$. Bổ đề cho các điểm $E_1, E_2, P$, với các dạng $t_1, t_2, u$, cho
$$ t_1(e_2) \, t_2(p) \, u(e_1) = t_1(p) \, t_2(e_1) \, u(e_2), \quad \text{tức là} \quad (p_1 + p_3) u_1 = (p_2 + p_3) u_2 . $$
Bổ đề cho các điểm $E_2, E_3, P$, với các dạng $t_2, t_3, u$, cho
$$ t_2(e_3) \, t_3(p) \, u(e_2) = t_2(p) \, t_3(e_2) \, u(e_3), \quad \text{tức là} \quad (p_1 + p_2) u_2 = (p_1 + p_3) u_3 . $$
Vậy $u_1 : u_2 : u_3 = (p_2 + p_3) : (p_1 + p_3) : (p_1 + p_2)$.

*Bước 3.* Điểm $P$ nằm trên tiếp tuyến của nó, nên $u(p) = 0$:
$$ p_1 (p_2 + p_3) + p_2 (p_1 + p_3) + p_3 (p_1 + p_2) = 2 (p_2 p_3 + p_3 p_1 + p_1 p_2) = 0 . $$
Vì $q$ lẻ, $2 \ne 0$ trong $\mathbb{F}_q$, và do đó $p_2 p_3 + p_3 p_1 + p_1 p_2 = 0$. Các điểm $E_1, E_2, E_3$ cũng thỏa phương trình này. Vậy $O$ nằm trong
$$ C = \{ [x : y : z] : y z + z x + x y = 0 \} . $$

*Bước 4.* Tập $C$ là tập các không điểm của $x^{\mathsf T} S x$, trong đó $S$ có các phần tử $0$ trên đường chéo và $1/2$ ở ngoài đường chéo. Khi đó $\det S = 2 \cdot (1/2)^3 = 1/4 \ne 0$, và $C$ khác rỗng. Vậy $C$ là một cônic xạ ảnh theo nghĩa của @def:pmap-projective-conic. Theo @thm:pmap-conic-normal-form, $C$ là ảnh của $C_0$ qua một phép biến đổi xạ ảnh, nên $C$ là một cônic theo nghĩa của chương này và có $q + 1$ điểm. Bây giờ $O \subseteq C$ và cả hai tập đều có $q + 1$ điểm. Vậy $O = C$.
:::

Định lý được gọi là **định lý Segre về oval**. Chứng minh cho thấy điều kiện $q$ lẻ được dùng ở đâu: chỉ ở Bước 3. Khi $q$ chẵn, thừa số $2$ bằng $0$, và Bước 3 không nói gì. Thật vậy, khi đó tiếp tuyến $(p_2 + p_3) x + (p_1 + p_3) y + (p_1 + p_2) z = 0$ đi qua $[1 : 1 : 1]$, vì tổng các hệ số là $2(p_1 + p_2 + p_3) = 0$. Các đường thẳng $y + z = 0$, $z + x = 0$ và $x + y = 0$ cũng đi qua $[1 : 1 : 1]$. Vậy khi $q$ chẵn, Bước 2 chỉ tìm lại được rằng mọi tiếp tuyến đều đi qua hạch.

::: example ex:fnpl-segre-three (Trường hợp $q = 3$)
Với $q = 3$, một oval có bốn điểm, không có ba điểm nào cùng nằm trên một đường thẳng. Theo @thm:pmap-frame, một phép biến đổi xạ ảnh chuyển bốn điểm này tới $E_1, E_2, E_3$ và $[1 : 1 : 1]$. Các đường thẳng đi qua $E_1$ là $z = 0$ và $y = \lambda z$ với $\lambda = 0, 1, 2$. Ba đường thẳng trong số đó nối $E_1$ với $E_2$, với $E_3$ và với $[1 : 1 : 1]$, cụ thể là $z = 0$, $y = 0$ và $y = z$. Vậy tiếp tuyến tại $E_1$ là $y = 2 z$, tức là $y + z = 0$. Tương tự, các tiếp tuyến tại $E_2$ và $E_3$ là $z + x = 0$ và $x + y = 0$. Điểm $[1 : 1 : 1]$ cho $1 + 1 + 1 = 0$ trong $y z + z x + x y$. Vậy oval là cônic $y z + z x + x y = 0$. Chương trình xác nhận rằng $\mathbf{P}^2(\mathbb{F}_3)$ có $234$ oval và tất cả các oval đó đều là cônic.
:::

## Trường có cấp chẵn

Khi $q$ chẵn, câu trả lời phụ thuộc vào $q$. Trước hết là một sự kiện đúng với mỗi $q$.

::: lemma lem:fnpl-five-points (Năm điểm xác định một cônic) {lean="none: this library has not stated it yet"}
Hai cônic khác nhau của $\mathbf{P}^2(\mathbb{F}_q)$ có nhiều nhất bốn điểm chung.
:::

::: proof
Cho $C = g(C_0)$ và $C' = g'(C_0)$ là hai cônic có năm điểm chung, trong đó $g$ và $g'$ là các phép biến đổi xạ ảnh. Áp dụng $g^{-1}$. Khi đó $C_0$ và $g^{-1} g'(C_0)$ có năm điểm chung, và chỉ cần chỉ ra rằng $g^{-1} g' (C_0) = C_0$.

Cho $h = g^{-1} g'$ là phép biến đổi của ma trận $H$. Một điểm $[w]$ nằm trên $h(C_0)$ khi và chỉ khi $H^{-1} w$ thỏa $y^2 - x z = 0$. Viết ra $Q(w) = (y^2 - x z)(H^{-1} w)$. Đây là một dạng toàn phương khác $0$
$$ Q = a x^2 + b y^2 + c z^2 + d x y + e x z + f y z , $$
và $h(C_0)$ là tập các không điểm của nó. Thay một điểm của $C_0$ vào $Q$: $Q(0, 0, 1) = c$, và
$$ Q(1, t, t^2) = a + d t + (b + e) t^2 + f t^3 + c t^4 . $$
Nếu $[0 : 0 : 1]$ không phải là một trong năm điểm chung, thì đa thức bậc nhiều nhất $4$ này có năm nghiệm, nên nó bằng $0$. Nếu $[0 : 0 : 1]$ là một trong năm điểm đó, thì $c = 0$, và một đa thức bậc nhiều nhất $3$ có bốn nghiệm, nên nó lại bằng $0$. Trong cả hai trường hợp, $a = d = f = c = 0$ và $e = -b$. Vậy $Q = b (y^2 - x z)$ với $b \ne 0$, và $h(C_0) = C_0$.
:::

::: proposition prop:fnpl-pointed-conic (Oval khi $q$ chẵn) {lean="none: this library has not stated it yet"}
Giả sử $q$ chẵn, và cho $N = [0 : 1 : 0]$ là hạch của $C_0$.

1. Nếu $q = 2$ hoặc $q = 4$, thì mỗi oval của $\mathbf{P}^2(\mathbb{F}_q)$ là một cônic.
2. Nếu $q \ge 8$ và $R \in C_0$, thì $(C_0 \setminus \{R\}) \cup \{N\}$ là một oval không phải là một cônic.
:::

::: proof
Trước hết, ta tìm các phép cộng tuyến cố định $C_0$ và $N$. Với $s \in \mathbb{F}_q$, cho $h_s$ là phép biến đổi của ma trận
$$ \begin{pmatrix} 1 & 0 & 0 \\ s & 1 & 0 \\ s^2 & 2 s & 1 \end{pmatrix} , $$
phép biến đổi này biến $[x : y : z]$ thành $[x : y + s x : z + 2 s y + s^2 x]$. Phép biến đổi này biến $[1 : t : t^2]$ thành $[1 : t + s : (t + s)^2]$ và cố định $[0 : 0 : 1]$, nên nó biến $C_0$ lên $C_0$. Vì $2 s = 0$, nó cố định $N$. Cho $\tau$ biến $[x : y : z]$ thành $[z : y : x]$. Ánh xạ $\tau$ biến $[1 : t : t^2]$ thành $[t^2 : t : 1] = [1 : t^{-1} : t^{-2}]$ với $t \ne 0$, và đổi chỗ $[1 : 0 : 0]$ và $[0 : 0 : 1]$. Vậy $\tau$ biến $C_0$ lên $C_0$, và $\tau$ cố định $N$. Với mỗi $R \in C_0$, có một tích $g$ của các ánh xạ này biến $[0 : 0 : 1]$ thành $R$: lấy $g = h_s \tau$ với $R = [1 : s : s^2]$, và lấy ánh xạ đồng nhất với $R = [0 : 0 : 1]$.

*Phần 2.* Theo @thm:fnpl-nucleus, $C_0 \cup \{N\}$ là một siêu oval. Một tập con của một cung là một cung, nên $O = (C_0 \setminus \{R\}) \cup \{N\}$ là một $(q + 1)$-cung, tức là một oval. Oval này có $q \ge 8$ điểm chung với $C_0$. Nếu $O$ là một cônic, thì theo @lem:fnpl-five-points, $O = C_0$. Nhưng $N \in O$ và $N \notin C_0$. Vậy $O$ không phải là một cônic.

*Phần 1.* Với $q = 2$, một oval là một tập gồm ba điểm không cùng nằm trên một đường thẳng. Các vectơ của ba điểm như vậy là một cơ sở. Một ma trận biến các vectơ của ba điểm của $C_0$ thành các vectơ này thì biến $C_0$ lên oval. Vậy mỗi oval là một cônic.

Cho $q = 4$, và cho $O$ là một oval. Oval này có năm điểm. Lấy bốn điểm trong số đó. Bốn điểm này là một mục tiêu, và bốn điểm của $C_0$ cũng vậy. Theo @thm:pmap-frame, một phép biến đổi xạ ảnh $g$ biến bốn điểm của $C_0$ thành bốn điểm của $O$. Bây giờ $O' = g^{-1}(O)$ là một oval chứa bốn điểm $R_1, \dots, R_4$ của $C_0$. Đếm các điểm trên sáu cát tuyến của $K = \{R_1, \dots, R_4\}$. Mỗi cát tuyến có $5$ điểm, trong đó $3$ điểm không thuộc $K$. Một điểm không thuộc $K$ nằm trên nhiều nhất hai cát tuyến trong số này, vì ba cát tuyến trong số đó đi qua một điểm cần sáu điểm của $K$. Có đúng ba điểm nằm trên hai cát tuyến: $R_1 R_2 \cap R_3 R_4$, $R_1 R_3 \cap R_2 R_4$ và $R_1 R_4 \cap R_2 R_3$. Vậy các cát tuyến phủ $4 + 6 \cdot 3 - 3 = 19$ điểm trong $21$ điểm. Hai điểm còn lại là điểm thứ năm $R_5$ của $C_0$ và $N$. Không điểm nào trong hai điểm đó nằm trên một cát tuyến của $K$, vì $C_0 \cup \{N\}$ là một siêu oval.

Điểm thứ năm của $O'$ không nằm trên cát tuyến nào của $K$, vì $O'$ là một cung. Vậy điểm đó là $R_5$ hoặc $N$. Nếu điểm đó là $R_5$, thì $O' = C_0$. Nếu điểm đó là $N$, thì $O' = (C_0 \setminus \{R_5\}) \cup \{N\}$. Ta chỉ ra rằng tập này là một cônic. Cho $\sigma$ biến $[x : y : z]$ thành $[x : z : y]$. Ánh xạ $\sigma$ biến $(C_0 \setminus \{[0 : 0 : 1]\}) \cup \{N\}$ lên
$$ \{ [1 : t^2 : t] : t \in \mathbb{F}_4 \} \cup \{ [0 : 0 : 1] \} . $$
Trong $\mathbb{F}_4$, ta có $t^4 = t$. Vậy với $r = t^2$, ta được $t = r^2$, và $[1 : t^2 : t] = [1 : r : r^2]$. Khi $t$ chạy qua $\mathbb{F}_4$, $r$ cũng chạy qua $\mathbb{F}_4$, và ảnh là $C_0$. Vậy $(C_0 \setminus \{[0 : 0 : 1]\}) \cup \{N\} = \sigma(C_0)$ là một cônic. Lấy $h$ như trong đoạn đầu tiên với $h([0 : 0 : 1]) = R_5$. Ánh xạ $h$ cố định $N$ và biến $C_0$ lên $C_0$, nên $h$ biến $\sigma(C_0)$ lên $(C_0 \setminus \{R_5\}) \cup \{N\}$. Tập này là $h \sigma (C_0)$, một cônic. Trong cả hai trường hợp, $O = g(O')$ là một cônic.
:::

Vậy với $q = 2, 4$, câu trả lời giống như khi $q$ lẻ, và từ $q = 8$ trở đi, có các oval không phải là cônic. Chương trình đếm các oval của $\mathbf{P}^2(\mathbb{F}_q)$ với $q \le 5$ và tìm được $28, 234, 1008, 3100$. Chương trình cũng đếm các cônic: $28, 234, 1008, 3100$ với cùng các $q$ đó, và $16758$ và $32704$ với $q = 7$ và $q = 8$. Các số này là $q^5 - q^2$. Ở đây ta không nghiên cứu các oval của các mặt phẳng lớn hơn $\mathbf{P}^2(\mathbb{F}_{2^e})$.

::: check chk:fnpl-segre
1. Tính tích của mọi phần tử của $\mathbb{F}_7^\times$ và so sánh với @lem:fnpl-wilson.
2. Bước nào của chứng minh của @thm:fnpl-segre không đúng với $q = 8$, và vì sao?
3. Năm điểm của $\mathbf{P}^2(\mathbb{F}_q)$, không có ba điểm nào cùng nằm trên một đường thẳng, nằm trên nhiều nhất bao nhiêu cônic?
:::
