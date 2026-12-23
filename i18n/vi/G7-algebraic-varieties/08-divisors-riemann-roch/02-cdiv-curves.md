---
title: "Đường cong xạ ảnh trơn và trường hàm của chúng"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/02-cdiv-curves.md
source_hash: "44fbcb54"
translator: agent
reviewed_by: ""
---

## Các cấp trên một đường cong trơn

::: definition def:cdiv-curve (Đường cong xạ ảnh trơn)
Một **đường cong xạ ảnh trơn** là một [[projective-variety|đa tạp xạ ảnh]] bất khả quy, trơn và có số chiều $1$.
:::

::: lean def:cdiv-curve
:::

Trong chương này từ *đường cong* và chữ $C$ có nghĩa là một đường cong xạ ảnh trơn, trừ khi ta nói khác đi. Đường thẳng $\mathbb{P}^1$ là một đường cong. Theo @cor:bzt-smooth-irreducible, tập không điểm $V(F) \subseteq \mathbb{P}^2$ của một dạng trơn $F$ bậc $d \ge 1$ là một đường cong, và ta gọi nó là một *đường cong phẳng trơn* bậc $d$. Ta sẽ dùng đi dùng lại hai sự kiện. Một tập con đóng của $C$ khác $C$ là hữu hạn, theo định nghĩa của số chiều. Và hai tập con mở khác rỗng của $C$ luôn gặp nhau, vì $C$ bất khả quy.

Cho $p \in C$. Vành địa phương $\mathcal{O}_{C,p}$ gồm các hàm trong $k(C)$ chính quy tại $p$. Trường các thương của nó là $k(C)$, và số chiều Krull của nó là $1$. Vì $p$ là một điểm trơn, $\mathcal{O}_{C,p}$ là một [[regular-local-ring|vành địa phương chính quy]] (@thm:tspc-cotangent). Một vành địa phương chính quy có số chiều $1$ là một [[discrete-valuation-ring|vành định giá rời rạc]] (A7, @prop:rlr-dimension-one). Vậy có một hàm $t \in \mathcal{O}_{C,p}$ sinh ra iđêan tối đại $\mathfrak{m}_p$. Mỗi hàm khác không $f \in k(C)$ có dạng $f = t^n u$ với đúng một số nguyên $n$ và đúng một phần tử khả nghịch $u$ của $\mathcal{O}_{C,p}$. Với $f \in \mathcal{O}_{C,p}$ đây là A7, @lem:dede-powers, và trong trường hợp tổng quát $f$ là thương của hai hàm như thế.

::: definition def:cdiv-order (Cấp tại một điểm)
**Cấp tại một điểm** $p \in C$ của một hàm khác không $f \in k(C)$ là số $n$ này, viết là $\operatorname{ord}_p f$. Ta đặt $\operatorname{ord}_p 0 = \infty$. Một hàm $t$ với $\operatorname{ord}_p t = 1$ là một [[uniformizer|phần tử đơn trị hóa]] tại $p$. Nếu $n > 0$ thì $p$ là một *không điểm* cấp $n$ của $f$. Nếu $n < 0$ thì $p$ là một *cực điểm* cấp $-n$ của $f$.
:::

::: lean def:cdiv-order
:::

Cấp là một [[discrete-valuation|định giá rời rạc]], nên
$$ \operatorname{ord}_p(fg) = \operatorname{ord}_p f + \operatorname{ord}_p g , \qquad \operatorname{ord}_p(f + g) \ge \min(\operatorname{ord}_p f, \operatorname{ord}_p g) , $$ {#eq:cdiv-order-rules}
với dấu bằng ở vế phải nếu hai cấp khác nhau. Các hàm có cấp ít nhất $0$ là các hàm chính quy tại $p$, và chúng có một giá trị $f(p) \in k$. Các hàm có cấp ít nhất $1$ là các hàm với $f(p) = 0$.

Trên đường thẳng, $t - a$ là một phần tử đơn trị hóa tại $a$ và $1/t$ là một phần tử đơn trị hóa tại $\infty$, nên các cấp là các cấp của Mục 8.1. Tại một điểm $p$ của một đường cong phẳng trơn, cho $L$ và $M$ là các dạng tuyến tính với $L(p) = 0$ và $M(p) \ne 0$. Theo @thm:pcrv-dvr, hàm $L/M$ là một phần tử đơn trị hóa tại $p$ nếu $L = 0$ không phải là tiếp tuyến tại $p$.

::: example ex:cdiv-cubic-orders (Trở lại đường bậc ba)
Cho $\operatorname{char} k \ne 2$ và $C : y^2 = x^3 - x$, với điểm $O$ ở vô cực. Tiếp tuyến tại $O$ là $z = 0$, nên $w = x/y$ là một phần tử đơn trị hóa tại đó. Theo @eq:cdiv-cubic-infinity và @eq:cdiv-cubic-orders, $\operatorname{ord}_O x = -2$ và $\operatorname{ord}_O y = -3$. Tại điểm $(0, 0)$ tiếp tuyến là $x = 0$. Vậy $y$ là một phần tử đơn trị hóa, và $x = y^2/(x^2 - 1)$ có cấp $2$. Theo cùng cách đó, $x - 1$ và $x + 1$ có cấp $2$ tại $(1, 0)$ và $(-1, 0)$. Tại một điểm $(a, b)$ với $b \ne 0$ tiếp tuyến không thẳng đứng, và $x - a$ là một phần tử đơn trị hóa.
:::

::: lemma lem:cdiv-finite (Hữu hạn không điểm và cực điểm) {lean="none: Mathlib has no function field of a smooth projective curve with its orders at points, so the finiteness of zeros and poles has no statement there"}
Một hàm khác không $f \in k(C)$ chỉ có hữu hạn không điểm và cực điểm.
:::

::: proof
Miền xác định của $f$ là một tập mở khác rỗng, nên phần bù của nó hữu hạn. Phần bù này là tập các cực điểm. Các không điểm của $f$ là các cực điểm của $1/f$.
:::

## Ánh xạ hữu tỉ là cấu xạ

Ánh xạ $(x, y) \mapsto [x : y]$ của mặt phẳng không có giá trị tại $(0, 0)$, và không có cách chọn giá trị nào ở đó cho một cấu xạ. Trên một đường cong trơn điều này không thể xảy ra (@fig:cdiv-extend). Gọi $C$ là đường bậc ba ở trên và $p = (0, 0)$. Với một điểm $q \ne p$ của đường cong afin, ta lấy đường thẳng đi qua $p$ và $q$. Đó là ánh xạ hữu tỉ $q \mapsto [x : y]$. Cả hai tọa độ đều triệt tiêu tại $p$. Ta chia cả hai cho $y$, hàm có cấp nhỏ hơn. Vì $x/y = y/(x^2 - 1)$, ánh xạ là $[y/(x^2 - 1) : 1]$ gần $p$. Tại $p$ nó có giá trị $[0 : 1]$, và đó là tiếp tuyến.

::: figure fig:cdiv-extend {fig=g7-cdiv-extend width=0.72}
Các điểm thực của $y^2 = x^3 - x$ và một số đường thẳng đi qua $p = (0, 0)$ và một điểm thứ hai $q$ của đường cong. Ánh xạ hữu tỉ gửi $q$ tới đường thẳng của nó lúc đầu không có giá trị tại $p$. Khi $q$ tiến tới $p$, các đường thẳng quay về tiếp tuyến $x = 0$, và đó là giá trị tại $p$.
:::

::: proposition prop:cdiv-extend (Ánh xạ hữu tỉ từ một đường cong trơn) {lean="none: Mathlib has no rational maps from curves to projective varieties, so their extension at smooth points has no statement there"}
Cho $U$ là một đa tạp tựa xạ ảnh bất khả quy có số chiều $1$ mà mọi điểm đều trơn, và cho $Y$ là một đa tạp xạ ảnh. Mọi ánh xạ hữu tỉ $\varphi : U \dashrightarrow Y$ đều là một cấu xạ: miền xác định của nó là $U$.
:::

::: proof
Cho $Y \subseteq \mathbb{P}^n$ và $p \in U$. Trên một tập mở khác rỗng, ánh xạ là $q \mapsto [f_0(q) : \dots : f_n(q)]$ với các hàm $f_i \in k(U)$ không cùng bằng $0$. Các cấp tại $p$ của các hàm trong $k(U)$ được định nghĩa như trên $C$, vì chỉ vành địa phương tại $p$ có vai trò. Gọi $m$ là số nhỏ nhất trong các số $\operatorname{ord}_p f_i$, và cho $t$ là một phần tử đơn trị hóa tại $p$. Các hàm $g_i = t^{-m}f_i$ chính quy tại $p$, và một trong chúng, chẳng hạn $g_j$, khác $0$ tại $p$. Cho $V$ là một lân cận mở của $p$ mà trong đó mọi $g_i$ chính quy và $g_j$ không có không điểm. Khi đó $\psi : q \mapsto [g_0(q) : \dots : g_n(q)]$ là một cấu xạ $V \to \mathbb{P}^n$, và nó trùng với $\varphi$ trên một tập con mở trù mật của $V$. Tập $\psi^{-1}(Y)$ đóng trong $V$ và chứa tập trù mật này. Vậy $\psi$ đưa $V$ vào $Y$, và $p$ nằm trong miền xác định của $\varphi$.
:::

Mỗi giả thiết đều cần thiết. Mặt phẳng có số chiều $2$. Với $\operatorname{char} k \ne 2$ đường cong có điểm nút $y^2 = x^2 + x^3$ không trơn, và ánh xạ $[x : y]$ có hai giới hạn tại điểm kép của nó. Nếu $Y$ là $\mathbb{A}^1$ và không xạ ảnh thì $1/t$ không có giá trị tại $t = 0$. Với $Y = \mathbb{P}^1$ nó có giá trị $\infty$. Theo cách này mỗi hàm khác hằng $f \in k(C)$ là một cấu xạ $f : C \to \mathbb{P}^1$, và các cực điểm của nó là các điểm nằm trên $\infty$.

::: corollary cor:cdiv-fields (Đường cong và trường) {lean="none: Mathlib has no morphisms of smooth projective curves and no function fields of them, so the equivalence with fields has no statement there"}
Cho $C$ và $C'$ là các đường cong xạ ảnh trơn.

1. Một cấu xạ $\varphi : C \to C'$ là hằng hoặc toàn ánh.
2. Ánh xạ $\varphi \mapsto \varphi^*$ là một song ánh từ tập các cấu xạ toàn ánh $C \to C'$ đến tập các đồng cấu $k$-đại số $k(C') \to k(C)$.
3. Nếu $k(C) \cong k(C')$ như các $k$-đại số thì $C \cong C'$.
:::

::: proof
1. Ảnh $\varphi(C)$ là đóng (@cor:mrat-image). Nếu nó không phải là $C'$ thì nó hữu hạn. Nó cũng bất khả quy, nên nó là một điểm.
2. Theo @thm:mrat-function-fields các đồng cấu ứng với các ánh xạ hữu tỉ trội. Theo @prop:cdiv-extend chúng là các cấu xạ, và theo phần 1 một cấu xạ trội là toàn ánh.
3. Cho $\varphi$ và $\psi$ ứng với một đẳng cấu của các trường và với nghịch đảo của nó. Khi đó $\psi \circ \varphi$ và $\varphi \circ \psi$ ứng với các ánh xạ đồng nhất của các trường. Theo phần 2 chúng là các ánh xạ đồng nhất của $C$ và $C'$.
:::

Vậy một ánh xạ song hữu tỉ giữa các đường cong xạ ảnh trơn là một đẳng cấu. Với các mặt điều này sai, và Chương 9 nói về sự khác biệt đó.

## Điểm là vành định giá

::: proposition prop:cdiv-points (Điểm và vành định giá rời rạc) {lean="none: Mathlib has no local rings of a smooth projective curve at its points, so the bijection with discrete valuation rings of k(C) has no statement there"}
Ánh xạ $p \mapsto \mathcal{O}_{C,p}$ là một song ánh từ tập các điểm của $C$ đến tập các vành định giá rời rạc $V$ với $k \subseteq V$ và trường các thương $k(C)$.
:::

::: proof
*Đơn ánh.* Cho $p \ne q$ là các điểm của $C \subseteq \mathbb{P}^n$. Có các dạng tuyến tính $L$ và $M$ với $L(p) = 0$, $L(q) \ne 0$, và $M$ khác $0$ tại $p$ và $q$. Hàm $L/M$ nằm trong $\mathfrak{m}_p$, và nó là một phần tử khả nghịch của $\mathcal{O}_{C,q}$. Vậy hai vành có các iđêan tối đại khác nhau.

*Toàn ánh.* Cho $V$ là một vành như thế với định giá $v$, và cho $x_0, \dots, x_n$ là các tọa độ của $\mathbb{P}^n$. Ta có thể giả sử $x_0$ không triệt tiêu trên toàn bộ $C$, và đặt $f_i = x_i/x_0 \in k(C)$. Chọn $j$ sao cho $v(f_j)$ nhỏ nhất có thể. Khi đó $f_j \ne 0$, vì $f_0 = 1$, và $f_i/f_j \in V$ với mọi $i$. Các hàm này sinh ra vành tọa độ $A$ của mảnh afin $C \cap \{ x_j \ne 0 \}$, nên $A \subseteq V$. Gọi $\mathfrak{n}$ là iđêan tối đại của $V$. Iđêan nguyên tố $\mathfrak{n} \cap A$ khác $0$. Nếu không thì mọi phần tử khác không của $A$ sẽ là phần tử khả nghịch của $V$, và $V$ sẽ chứa trường các thương $k(C)$ của $A$. Một iđêan nguyên tố khác không của $A$ ứng với một tập con đóng bất khả quy của mảnh afin, khác toàn bộ mảnh này, tức là một điểm $p$. Các phần tử của $A$ nằm ngoài iđêan này là các phần tử khả nghịch của $V$, nên $\mathcal{O}_{C,p} \subseteq V$.

Giả sử $V$ chứa một phần tử $f \notin \mathcal{O}_{C,p}$. Khi đó $f = t^{-n}u$ với một phần tử đơn trị hóa $t$ tại $p$, một phần tử khả nghịch $u$ và $n \ge 1$. Vậy $t^{-1} = t^{n - 1}u^{-1}f \in V$, và $V$ chứa mọi $t^{m}u'$ với $m \in \mathbb{Z}$ và các phần tử khả nghịch $u'$ của $\mathcal{O}_{C,p}$. Khi đó $V = k(C)$, nhưng một vành định giá rời rạc không phải là một trường. Do đó $V = \mathcal{O}_{C,p}$.
:::

Với $k(t)$ điều này nói rằng các vành định giá rời rạc của nó trên $k$ là các vành của các điểm $a \in k$, và thêm một vành nữa, là vành của $\infty$.

## Mỗi trường có một đường cong

Cho $M$ là một trường mở rộng hữu hạn sinh của $k$ có bậc siêu việt $1$. Ta tìm một đường cong có trường hàm này. Theo @thm:vdim-hypersurface-model có một đường cong phẳng như thế, nhưng nó có thể có điểm kỳ dị. Bao đóng nguyên loại bỏ các điểm đó.

::: theorem thm:cdiv-model (Mô hình xạ ảnh trơn) {lean="none: Mathlib has no smooth projective model of a function field of transcendence degree 1, which needs the normalization of curves"}
Cho $M$ là một trường mở rộng hữu hạn sinh của $k$ với $\operatorname{trdeg}_k M = 1$. Có một đường cong xạ ảnh trơn $C$ với $k(C) \cong M$ như các $k$-đại số, và hai đường cong bất kỳ như thế đẳng cấu với nhau. Các điểm của $C$ tương ứng với các vành định giá rời rạc $V$ với $k \subseteq V$ và trường các thương $M$.
:::

::: proof
Tính duy nhất là phần 3 của @cor:cdiv-fields, và câu cuối là @prop:cdiv-points. Ta xây dựng $C$.

*Bước 1. Hai vành.* Trường $k$ là hoàn chỉnh, vì nó đóng đại số. Theo @lem:vdim-separating có $x \in M$ sao cho $M$ là một mở rộng hữu hạn tách được của $k(x)$, và $x$ siêu việt trên $k$. Gọi $B_1$ và $B_2$ là các [[integral-closure|bao đóng nguyên]] của $k[x]$ và của $k[1/x]$ trong $M$. Các vành $k[x]$ và $k[1/x]$ là các miền iđêan chính. Theo A7, @prop:dede-closure, $B_1$ và $B_2$ là các [[dedekind-domain|miền Dedekind]] có trường các thương $M$. Chúng hữu hạn sinh như các môđun trên $k[x]$ và $k[1/x]$, nên chúng là các $k$-đại số hữu hạn sinh. Ta nghịch đảo $x$ trong $B_1$ và $1/x$ trong $B_2$. Cả hai lần ta đều được bao đóng nguyên của $k[x, 1/x]$ trong $M$ (A7, @prop:intx-normal-local), nên
$$ B_1[1/x] = B_2[x] . $$ {#eq:cdiv-two-rings}

*Bước 2. Các tọa độ.* Cho $b_1, \dots, b_r$ là các phần tử cùng với $x$ sinh ra $k$-đại số $B_1$, và cho $c_1, \dots, c_s$ cùng với $1/x$ sinh ra $B_2$. Theo @eq:cdiv-two-rings có $N \ge 1$ sao cho $x^{-N}b_i \in B_2$ và $x^Nc_j \in B_1$ với mọi $i$ và $j$. Mỗi $b_i$ và mỗi $c_j$ thỏa mãn một phương trình
$$ b_i^e + a_1(x) \, b_i^{e - 1} + \dots + a_e(x) = 0 , \qquad c_j^e + a_1'(1/x) \, c_j^{e - 1} + \dots + a_e'(1/x) = 0 $$ {#eq:cdiv-integral-equations}
với các đa thức $a_l$ và $a_l'$ phụ thuộc vào $i$ và $j$, cũng như $e$. Ta tăng $N$ cho đến khi nó ít nhất bằng mọi bậc của các đa thức này. Xét danh sách
$$ 1, \ x, \ x^2, \ \dots, \ x^N, \ b_1, \ \dots, \ b_r, \ x^Nc_1, \ \dots, \ x^Nc_s $$ {#eq:cdiv-model-list}
gồm các phần tử $f_0, \dots, f_m$ của $M$. Gọi $J \subseteq k[X_0, \dots, X_m]$ là iđêan sinh bởi các dạng $G$ với $G(f_0, \dots, f_m) = 0$. Nó là hạt nhân của đồng cấu $X_i \mapsto f_iT$ vào vành đa thức $M[T]$. Vậy $J$ là một iđêan nguyên tố thuần nhất, và $C = V(J) \subseteq \mathbb{P}^m$ là một đa tạp xạ ảnh bất khả quy với $I(C) = J$ (@thm:pvar-nullstellensatz). Nó khác rỗng, vì không có lũy thừa nào của $X_0$ nằm trong $J$.

*Bước 3. Hai mảnh afin.* Vành tọa độ của mảnh $X_i \ne 0$ của $C$ là vành $k[f_0/f_i, \dots, f_m/f_i] \subseteq M$, nếu $f_i \ne 0$. Với $f_0 = 1$, mọi $f_j$ nằm trong $B_1$, và chúng gồm cả $x$ và các $b_i$. Vậy vành đó là $B_1$. Với $f_N = x^N$ các thương là $x^{-N}, \dots, x^{-1}, 1$, các $x^{-N}b_i$ và các $c_j$. Chúng nằm trong $B_2$ và sinh ra nó. Vậy vành đó là $B_2$. Do đó $k(C) = M$ và $\dim C = 1$ (@thm:vdim-trdeg). Các vành địa phương của $C$ tại các điểm của hai mảnh là các địa phương hóa của $B_1$ và $B_2$ tại các iđêan tối đại. Chúng là các vành định giá rời rạc (A7, @prop:dede-local), nên chúng chính quy, và các điểm này trơn.

*Bước 4. Không còn điểm nào khác.* Giả sử $q \in C$ có $X_0(q) = 0$ và $X_N(q) = 0$. Các dạng $X_i^N - X_0^{N - i}X_N^i$ với $0 < i < N$ nằm trong $J$, nên $X_i(q) = 0$ với cả các $i$ này. Gọi $X$ là tọa độ của $b_i$. Trong phương trình thứ nhất của @eq:cdiv-integral-equations ta có $\deg a_l \le N \le Nl$. Vậy mỗi lũy thừa của $x$ trong $a_l(x)$ là một tích của $l$ phần tử trong số $1, x, \dots, x^N$, và $a_l(x) = A_l(1, x, \dots, x^N)$ với một dạng $A_l$ bậc $l$. Dạng $X^e + A_1X^{e - 1} + \dots + A_e$ theo $X, X_0, \dots, X_N$ nằm trong $J$. Tại $q$ mọi $A_l$ bằng $0$, nên $X(q) = 0$. Bây giờ gọi $X$ là tọa độ của $x^Nc_j$. Ta nhân phương trình thứ hai với $x^{Ne}$. Khi đó các hệ số là $x^{Nl}a_l'(1/x)$. Đây là một đa thức theo $x$ có bậc nhiều nhất $Nl$, vì $\deg a_l' \le Nl$. Vậy nó lại là một dạng bậc $l$ theo $1, x, \dots, x^N$, và $X(q) = 0$ như trước. Mọi tọa độ của $q$ đều bằng $0$, điều này không thể xảy ra.

Vậy $C$ là hợp của hai mảnh, và nó là một đường cong xạ ảnh trơn.
:::

::: example ex:cdiv-hyperelliptic-model (Hai căn bậc hai của một đa thức)
Cho $\operatorname{char} k \ne 2$, cho $h \in k[x]$ có bậc $2m + 1$ hoặc $2m + 2$ với $m \ge 0$ và chỉ có nghiệm đơn, và cho $M = k(x, y)$ với $y^2 = h(x)$. Đường cong afin $y^2 = h(x)$ trơn: một điểm kỳ dị sẽ có $2y = 0$ và $h'(x) = 0$, nên $x$ sẽ là một nghiệm kép. Vậy $k[x, y]/(y^2 - h)$ đóng nguyên (A7, @prop:dede-local), và nó là $B_1$. Đặt $u = 1/x$ và $c = y/x^{m + 1}$. Khi đó
$$ c^2 = u^{2m + 2} \, h(1/u) = \tilde h(u) , $$ {#eq:cdiv-chart-infinity}
và $\tilde h$ là một đa thức chỉ có nghiệm đơn, với bậc $2m + 2$ hoặc $2m + 1$. Vậy $B_2 = k[u, c]$. Ta có thể lấy $N = m + 1$, và $b_1 = x^Nc_1 = y$. Mô hình xạ ảnh trơn là bao đóng của ảnh của
$$ (x, y) \mapsto [1 : x : x^2 : \dots : x^{m + 1} : y] \in \mathbb{P}^{m + 2} . $$ {#eq:cdiv-hyperelliptic-model}
Nó có một hoặc hai điểm nằm trên $x = \infty$, đó là các điểm với $u = 0$ và $c^2 = \tilde h(0)$. Nếu $\deg h = 2m + 1$ thì $\tilde h(0) = 0$. Khi đó có một điểm, ta gọi nó là $O$, và $c$ là một phần tử đơn trị hóa tại đó. Hàm $u$ có cấp $2$. Vậy
$$ \operatorname{ord}_O x = -2 , \qquad \operatorname{ord}_O y = \operatorname{ord}_O (c \, u^{-m - 1}) = -(2m + 1) . $$ {#eq:cdiv-hyperelliptic-orders}
:::

Ở đây $N = m + 1$ là đủ: phương trình $y^2 - h(x) = 0$ có hệ số $a_2 = -h$ với bậc nhiều nhất $2N$, và bước 4 chỉ cần $\deg a_l \le Nl$. Với $m \ge 2$ bao đóng xạ ảnh của $y^2 = h(x)$ trong $\mathbb{P}^2$ *không* phải là mô hình trơn. Nếu $\deg h = 2m + 1 \ge 5$ thì phương trình của nó là $y^2z^{2m - 1} = \dots$, và trong mảnh $y = 1$ mọi số hạng có bậc ít nhất $2$ theo $x$ và $z$. Vậy $[0 : 1 : 0]$ là một điểm kỳ dị. Điều tương tự đúng với $\deg h = 2m + 2 \ge 4$. Mục 8.8 cho thấy với $m = 2$ mô hình trơn không đẳng cấu với một đường cong phẳng trơn nào.

::: check chk:cdiv-curves
1. Tìm $\operatorname{ord}_p(y - x)$ với $p = (0, 0)$, $p = (1, 0)$ và $p = O$ trên $y^2 = x^3 - x$, $\operatorname{char} k \ne 2$.
2. Viết hàm $x/y$ trên đường cong này thành một cấu xạ vào $\mathbb{P}^1$ gần $p = (1, 0)$, và tìm giá trị của nó tại đó.
3. Trong ví dụ trên, cho $h = x^6 + 1$ với $\operatorname{char} k \ne 2, 3$. Những điểm nào của mô hình trơn nằm trên $x = \infty$?
:::
