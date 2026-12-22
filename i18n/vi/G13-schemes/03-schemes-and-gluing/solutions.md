---
title: "Lời giải"
source: content/G13-schemes/03-schemes-and-gluing/solutions.md
source_hash: "545fa842"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:schm-opening
1. Lát cắt là $(9 : 4)$. Trên $2$ nó là $(1 : 0)$, điểm $0$. Trên $3$ nó là $(0 : 1) = \infty$. Trên $5$ nó là $(4 : 4)$, điểm $1$. Trên $7$ nó là $(2 : 4)$, điểm $2$.
2. Các vectơ là $(2, 1)$ và $(3, 5)$, với định thức $2 \cdot 5 - 1 \cdot 3 = 7$. Chúng chỉ gặp nhau trên $7$.
3. Một hàm toàn cục là một cặp với $f(t) = g(-t^{-1})$, nên nó lại là một số nguyên. Thay tọa độ $u$ của đường thẳng thứ hai bằng $-u$. Đây là một tự đẳng cấu của $\mathbb{Z}[u]$, và nó biến quy tắc thành $u = 1/t$. Vậy kết quả đẳng cấu với $\mathbb{P}^1_{\mathbb{Z}}$.
4. Không, nếu dán dọc theo $D(t)$ và $D(u)$. Đồng cấu $u \mapsto 2/t$ từ $\mathbb{Z}[u]$ đến $\mathbb{Z}[t, t^{-1}]$ không gửi $u$ đến một phần tử khả nghịch. Cách dán này làm được trên $\mathbb{Z}[1/2]$. Trên $\mathbb{Z}$ ta có thể dùng các tập nhỏ hơn $D(2t)$ và $D(2u)$, và khi đó thớ trên $2$ là hai đường thẳng rời nhau.
:::

::: answer chk:schm-schemes
1. Nó là $D(6)$, nên nó là afin với vành $\mathbb{Z}[1/6]$.
2. Điểm đó có một lân cận mở afin, và lân cận này là $X$. Các vành là những vành có đúng một iđêan nguyên tố, chẳng hạn các trường và $\mathbb{Z}/p^e$.
3. Theo @thm:aff-adjunction chúng lần lượt là các phần tử của $\Gamma(X, \mathcal{O}_X)$ và các phần tử khả nghịch của $\Gamma(X, \mathcal{O}_X)$.
4. Nó là tập các điểm của $U$ mà tại đó $f|_U$ khác $0$. Vậy nó là tập mở cơ bản của $f|_U$ trong $U$.
:::

::: answer chk:schm-points
1. Trường thặng dư là $\mathbb{F}_3(t)$, và bao đóng là $V(3)$, đường thẳng trên $\mathbb{F}_3$. Các điểm $y$ là các iđêan nguyên tố nằm trong $(3, t)$: điểm $(3, t)$, các điểm $(3)$ và $(0)$, và các điểm $(f)$. Ở đây $f \in \mathbb{Z}[t]$ là bất khả quy, có bậc dương và có $f(0)$ chia hết cho $3$.
2. Có hai điểm với giá trị trong $\mathbb{F}_4$, vì $t^2 + t + 1$ có hai nghiệm trong $\mathbb{F}_4$. Lược đồ có một điểm với trường thặng dư $\mathbb{F}_4$.
3. Ảnh gồm $x = h(s)$ và $y = h(\eta)$. Vì $s \in \overline{\{\eta\}}$ và $h$ liên tục, ta có $x \in \overline{\{y\}}$. Hai điểm có thể bằng nhau.
4. Trong tôpô này mỗi điểm có bao đóng là cả không gian. Theo @prop:schm-generic hai điểm khác nhau của một lược đồ có các bao đóng khác nhau.
:::

::: answer chk:schm-gluing
1. Hợp rời của hai đường thẳng. Nó là afin với vành $k[t] \times k[t]$ (@exr:aff-product).
2. Vành $A_{12}$ được sinh như một môđun bởi các đơn thức $x^e$ có bậc toàn phần $0$ với $e_0 \ge 0$, và tương tự với các chỉ số khác ngoài $1$ và $2$. Vậy $x_1/x_0$ không nằm trong đó. Thương $x_0/x_1$ nằm trong đó và không khả nghịch. Thương $x_2/x_1$ là một phần tử khả nghịch.
3. Nó là $\mathbb{Z}/6 \cong \mathbb{F}_2 \times \mathbb{F}_3$. Nó có một phần tử lũy đẳng khác $0$ và $1$, nên không gian không liên thông (@prop:lrs-idempotents).
4. Đẳng cấu $\varphi_{13} = \varphi_{23} \circ \varphi_{12}$ được cho bởi $t \mapsto (t^{-1})^{-1} = t$. Vậy nó là cấu xạ đồng nhất.
:::

::: answer chk:schm-projective-points
1. Có bốn điểm, mỗi điểm trên $\mathbb{F}_3$ cho một điểm: $(0 : 1)$, $(4 : 3)$, $(4 : 1)$ và $(4 : 5)$. Chúng là $(0 : 1)$ modulo $2$, và lần lượt là $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ và $(1 : 2)$ modulo $3$.
2. Các vectơ $(6, 10, 15)$ và $(0, -1)$ là unimodular. Vectơ $(2, 4)$ sinh ra iđêan $(2)$.
3. Ảnh nằm trong $U_0$ với $t = 3/5$. Nó là hạt nhân của $\mathbb{Z}[t] \to \mathbb{Q}$, $t \mapsto 3/5$, tức là $(5t - 3)$. Điểm này không đóng. Bao đóng của nó là lát cắt của $3/5$, và bao đóng này có một điểm trên mỗi số nguyên tố.
4. Theo @eq:schm-count có $4 \cdot 7 = 28$ điểm, và $4$ điểm trong số đó thu gọn thành mỗi điểm trong $7$ điểm trên $\mathbb{F}_2$. Để thấy điều này, hãy nhân một vectơ với một phần tử khả nghịch sao cho một thành phần là $1$. Mỗi thành phần trong hai thành phần còn lại có hai cách nâng.
:::

::: answer chk:schm-local-properties
1. Cả hai. Địa phương hóa $A_0 = 0$ tại phần tử $0$ không phải là một miền nguyên. Với $A = k \times k$, các phần tử $(1, 0)$ và $(0, 1)$ sinh ra $A$ và cả hai đều cho miền nguyên $k$, nhưng $A$ không phải là một miền nguyên.
2. Điều kiện đi xuống đúng, vì các iđêan nguyên tố của $A_f$ là một số trong các iđêan nguyên tố của $A$. Điều kiện đi lên sai với $A = k^{11}$ và $11$ vectơ đơn vị.
3. Có. Nó là rút gọn, và nó là bất khả quy, vì mọi tập mở khác rỗng đều chứa điểm tổng quát. Trường hàm là $k(t)$.
4. Lược đồ $\operatorname{Spec}\mathbb{Z}/12$ không rút gọn, vì $6^2 = 0$, và nó có hai điểm đều mở, nên nó không bất khả quy. Lược đồ $\operatorname{Spec}\mathbb{Z}/8$ có một điểm, nên nó là bất khả quy, và nó không rút gọn. Không lược đồ nào trong hai lược đồ là nguyên.
:::

::: answer chk:schm-qcqs
1. Ở đây $f = a \in A$, và $X_a$ là nghịch ảnh của $D(a) \subseteq \operatorname{Spec} A$. Nó được dán từ các đường thẳng trên $A_a$, nên nó là $\mathbb{P}^1_{A_a}$.
2. Vế trái là $k[t]_t = k[t, t^{-1}]$. Tập $X_t$ là $X$ bỏ đi cả hai gốc, tức là $D(t)$ trong mỗi đường thẳng, và vành của nó cũng là $k[t, t^{-1}]$.
3. Ở chỗ áp dụng phần 1 cho lược đồ $U_i \cap U_j$, vì phần 1 cần một lược đồ tựa compact.
4. Hợp là mặt phẳng bỏ đi điểm $(0, 1)$. Phép tịnh tiến $y \mapsto y + 1$ biến nó thành mặt phẳng bỏ đi gốc tọa độ, nên nó không phải là afin (@prop:aff-punctured).
:::

::: answer chk:schm-varieties
1. Các điểm không đóng: điểm tổng quát $(0)$ và một điểm $(f)$ với mỗi đa thức bất khả quy $f$ sai khác một nhân tử hằng số.
2. Các điểm đóng là $\infty$ và các điểm $c \in k$. Có thêm một điểm nữa, điểm tổng quát, với trường thặng dư $k(t)$.
3. Ta đã dùng việc một hàm lũy linh là $0$. Trong $Y = \operatorname{Spec} k[x]/(x^2)$ hàm $x$ có giá trị $0$ tại điểm duy nhất, nhưng $x \ne 0$.
4. Hợp của hai trục trong $\mathbb{A}^2$. Lược đồ của nó là rút gọn và khả quy, nên nó không phải là nguyên.
:::

::: answer chk:schm-computing
1. Đó là $(0, 1)$, $(1, 0)$, $(1, 1)$ và $(1, 2)$. Vectơ $(0, 2)$ được đánh dấu bởi $(0, 1)$, và các vectơ bắt đầu bằng $2$ được đánh dấu bởi ba vectơ cuối.
2. Điều kiện $v \ne 0$.
3. Các vectơ là $(3, 1)$ và $(1, 3)$ với $\delta = 8$. Chúng gặp nhau trên $2$ với cấp $3$.
4. Các số $8$ và $9$ chia hết $\delta$, nên $72$ chia hết $\delta$. Trường hợp $\delta = 0$, khi hai lát cắt bằng nhau, cũng được bao gồm.
:::

## Bài tập

::: solution exr:schm-closed-points-p1
Các điểm đóng là $\infty$ và các điểm đóng của $\operatorname{Spec}\mathbb{F}_2[t]$, vốn là các đa thức bất khả quy. Bậc của điểm là bậc của đa thức. Bậc $1$: các điểm $t$, $t + 1$ và $\infty$. Bậc $2$: đa thức $t^2 + t + 1$. Bậc $3$: các đa thức $t^3 + t + 1$ và $t^3 + t^2 + 1$. Tất cả là $6$ điểm.

Theo @prop:schm-points một cấu xạ từ $\operatorname{Spec}\mathbb{F}_8$ là một điểm $x$ cùng với một đồng cấu $\kappa(x) \to \mathbb{F}_8$. Đồng cấu này chỉ tồn tại nếu bậc của $x$ chia hết $3$. Mỗi điểm trong $3$ điểm bậc $1$ có một đồng cấu, và mỗi điểm trong $2$ điểm bậc $3$ có ba. Vậy có $3 + 6 = 9$ cấu xạ. Đây là số điểm của $\mathbb{P}^1$ trên trường $\mathbb{F}_8$.
:::

::: solution exr:schm-z9
Nếu $a$ khả nghịch trong $(a : b)$, ta làm cho nó thành $1$. Điều này cho $(1 : b)$ với $9$ phần tử $b$. Nếu $a$ không khả nghịch thì $b$ khả nghịch, và ta được $(0 : 1)$, $(3 : 1)$ và $(6 : 1)$. Vậy có $12$ điểm, như trong @eq:schm-count.

Có ba điểm thu gọn thành mỗi điểm trong $4$ điểm trên $\mathbb{F}_3$: các điểm $(1 : b)$, $(1 : b + 3)$ và $(1 : b + 6)$ thu gọn thành $(1 : b)$ với $b = 0, 1, 2$, và ba điểm cuối thu gọn thành $(0 : 1)$.
:::

::: solution exr:schm-disjoint
1. Đây là @thm:schm-glue với phần giao rỗng. Các họ không có điều kiện nào, nên $\Gamma(X \sqcup Y, \mathcal{O}) = \Gamma(X, \mathcal{O}_X) \times \Gamma(Y, \mathcal{O}_Y)$.
2. Nếu $X = \operatorname{Spec} A$ và $Y = \operatorname{Spec} B$ thì $X \sqcup Y \cong \operatorname{Spec}(A \times B)$ (@exr:aff-product). Ngược lại, cho $Z = X \sqcup Y$ là afin. Hàm $e = (1, 0)$ có giá trị $1$ trên $X$ và $0$ trên $Y$. Vậy $X = Z_e$ là một tập mở cơ bản của một lược đồ afin, và nó là afin. Điều tương tự đúng với $Y = Z_{1 - e}$.
:::

::: solution exr:schm-axes
Các iđêan nguyên tố tối tiểu của $A = k[x, y]/(xy)$ là $(x)$ và $(y)$. Thật vậy, một iđêan nguyên tố chứa $xy = 0$ nên nó chứa $x$ hoặc $y$, và các thương $A/(x) = k[y]$ và $A/(y) = k[x]$ là các miền nguyên. Chúng là các điểm tổng quát của các trục $x = 0$ và $y = 0$ (@cor:prsp-minimal-components). Trong vành địa phương tại $(x)$ phần tử $y$ khả nghịch, nên $x = 0$ ở đó, và vành là $k[y]_{(0)} = k(y)$. Tại $(y)$ vành là $k(x)$.

Với $B = \mathbb{Z}[x]/(6x)$, một iđêan nguyên tố chứa $2$, $3$ hoặc $x$. Các thương là $\mathbb{F}_2[x]$, $\mathbb{F}_3[x]$ và $\mathbb{Z}$, vốn là các miền nguyên, và trong ba iđêan đó không iđêan nào chứa một iđêan khác. Vậy có ba thành phần: các đường thẳng trên $2$ và trên $3$, và lát cắt $x = 0$. Tại $(2)$ các phần tử $3$ và $x$ khả nghịch, nên $2 = 0$, và vành địa phương là $\mathbb{F}_2(x)$. Tương tự, tại $(3)$ nó là $\mathbb{F}_3(x)$. Tại $(x)$ số $6$ khả nghịch, nên $x = 0$, và vành địa phương là $\mathbb{Q}$.
:::

::: solution exr:schm-sections-meet
1. Các vectơ là $(1, 1)$ và $(1, 7)$ với định thức $6$. Chúng gặp nhau trên $2$ và trên $3$, tại điểm $1$ trong cả hai thớ.
2. Theo @ex:schm-integer-points một lát cắt là $(a : b)$ với các số nguyên nguyên tố cùng nhau. Trên $2$ nó đi qua một trong ba điểm của $\mathbb{P}^1$ trên $\mathbb{F}_2$. Ba điểm này là $0$, $1$ và $\infty$. Vậy nó gặp một trong ba lát cắt trên $2$, hoặc nó bằng lát cắt đó.
3. Cho $t = b/a$ với các số nguyên nguyên tố cùng nhau. Các định thức của $(a, b)$ với $(1, 0)$, $(1, 1)$ và $(0, 1)$ là $-b$, $a - b$ và $a$. Nếu một trong chúng là $0$ thì $t$ là một trong ba lát cắt, và nó gặp chính nó trên mọi số nguyên tố. Vậy $a$, $b$ và $a - b$ phải là các lũy thừa của $2$, sai khác một dấu. Nếu $a$ và $b$ đều lẻ thì chúng là $\pm 1$ với $a \ne b$, nên $t = -1$. Nếu $a$ lẻ và $b$ chẵn thì $a$ và $a - b$ lẻ, nên cả hai là $\pm 1$, và $b \ne 0$ cho $a - b = -a$ và $t = 2$. Nếu $b$ lẻ và $a$ chẵn thì tương tự $t = 1/2$. Ba số $-1$, $2$ và $1/2$ có tính chất này.
:::

::: solution exr:schm-open-noetherian
Cho $X = U_1 \cup \dots \cup U_r$ với các tập mở afin và các vành Noether, và cho $U \subseteq X$ là mở. Mỗi $U_i$ là một không gian Noether (@prop:prsp-noetherian-space). Vậy tập mở $U \cap U_i$ là tựa compact, và nó là hợp của hữu hạn tập mở cơ bản của $U_i$. Các vành của chúng là các địa phương hóa của một vành Noether, nên chúng là Noether. Do đó $U$ là một hợp hữu hạn của các tập mở afin có các vành Noether.

Cho $S = k[x_1, x_2, \dots]$ và cho $U = \operatorname{Spec} S \setminus \{o\}$ với điểm $o$ của iđêan $(x_1, x_2, \dots)$. Các tập $D(x_i)$ phủ $U$. Hữu hạn tập trong số đó, $D(x_1), \dots, D(x_N)$, không chứa điểm ứng với iđêan nguyên tố $(x_1, \dots, x_N)$, một điểm thuộc $U$. Vậy $U$ không tựa compact, còn $\operatorname{Spec} S$ thì có.
:::

::: solution exr:schm-quasi-compact
Cho $X$ là tựa compact. Các tập mở afin phủ $X$, nên hữu hạn tập trong số đó là đủ. Ngược lại, cho $X = U_1 \cup \dots \cup U_r$ với các tập mở afin, và cho một phủ mở của $X$. Mỗi $U_i$ là tựa compact (@prop:prsp-quasi-compact), nên có hữu hạn tập của phủ mà hợp của chúng chứa $U_i$. Gộp lại, đây là hữu hạn tập phủ $X$.

Với $f \in \Gamma(X, \mathcal{O}_X)$, tập $X_f \cap U_i$ là tập mở cơ bản của $f|_{U_i}$, nên nó là afin. Do đó $X_f$ là hợp của $r$ tập mở afin.
:::

::: solution exr:schm-local-maps
1. Với một cặp $(x, \varphi)$, lấy hợp thành $\operatorname{Spec} R \to \operatorname{Spec}\mathcal{O}_{X,x} \to X$ của cấu xạ ứng với $\varphi$ và cấu xạ $j_x$ của @prop:schm-points. Vì $\varphi$ là địa phương, điểm đóng được gửi đến điểm đóng của $\operatorname{Spec}\mathcal{O}_{X,x}$, và điểm này được gửi đến $x$.

   Ngược lại, cho $h : \operatorname{Spec} R \to X$ là một cấu xạ với $h(s) = x$, trong đó $s$ là điểm đóng. Đồng cấu của $h$ trên các thớ tại $s$ là một đồng cấu địa phương $\varphi : \mathcal{O}_{X,x} \to R$. Lấy một tập mở afin $U = \operatorname{Spec} A$ với $x \in U$. Theo @eq:schm-local-in-affine, $h$ là một cấu xạ đến $U$, và nó được cho bởi một đồng cấu $\alpha : A \to R$. Trên các thớ tại $s$, điều này cho thấy $\alpha$ là hợp thành của $A \to A_{\mathfrak{p}} = \mathcal{O}_{X,x}$ và $\varphi$. Vậy $h$ là cấu xạ của cặp $(x, \varphi)$. Nếu ta bắt đầu với một cặp thì đồng cấu trên các thớ của cấu xạ của nó là $\varphi$, vì $j_x$ là một đẳng cấu trên các thớ. Vậy hai ánh xạ là nghịch đảo của nhau.
2. Lược đồ $\operatorname{Spec}(k \times k)$ là hợp rời của hai điểm với trường thặng dư $k$. Ta gửi mỗi điểm đến một gốc. Giả sử cả hai gốc nằm trong một tập mở afin $U$. Một hàm trên $U$ là một cặp hàm hữu tỉ $a(t)$ và $b(t)$ bằng nhau trong $k(t)$. Vậy nó có cùng giá trị tại hai gốc. Nhưng hai điểm đóng của một lược đồ afin là hai iđêan tối đại $\mathfrak{m} \ne \mathfrak{m}'$, và một phần tử của $\mathfrak{m}$ nằm ngoài $\mathfrak{m}'$ chỉ có giá trị $0$ tại một trong hai điểm.
:::

::: solution exr:schm-noetherian-qs
Cho $U$ và $V$ là các tập con mở tựa compact của một lược đồ Noether địa phương. Khi đó $U$ là một hợp hữu hạn của các tập mở afin, và các vành của chúng là Noether. Vậy $U$ là một lược đồ Noether. Tập con mở $U \cap V$ của nó là một lược đồ Noether theo @exr:schm-open-noetherian, nên nó là tựa compact.

Không. Mặt phẳng có hai gốc (@ex:schm-two-origins) là hợp của hai mặt phẳng afin, nên nó là Noether. Hai mặt phẳng giao nhau theo mặt phẳng bỏ đi gốc tọa độ, và giao này không phải là afin.
:::

::: solution exr:schm-two-origins-plane
Đặt $P = \operatorname{Spec} S$ và $W = P \setminus \{o\}$. Hai bản sao $P_1$ và $P_2$ của $P$ là các tập mở afin của $X$, và $P_1 \cap P_2 = W$.

1. Vành $S$ là Noether, nên $X$ là Noether. Dùng @exr:schm-noetherian-qs.
2. Các tập $P_1$ và $P_2$ là tựa compact, còn $W$ thì không, theo lời giải của @exr:schm-open-noetherian.
3. Trước hết ta chứng tỏ rằng $\mathcal{O}(W_f) = S_f$ với mỗi $f \in S$. Đặt $W' = D(x_1) \cup D(x_2) \subseteq W$. Theo @exr:aff-punctured-ring, với vành hệ số chứa các biến còn lại, phép thu hẹp $S \to \mathcal{O}(W')$ là một đẳng cấu. Tập $W'$ là hợp của hai tập mở afin có giao là một tập mở afin. Vậy @lem:schm-qcqs cho $\mathcal{O}(W'_f) = S_f$. Vành $S$ là một miền nguyên, nên phép thu hẹp từ $W_f$ lên $W'_f$ là đơn ánh. Hợp thành $S_f \to \mathcal{O}(W_f) \to \mathcal{O}(W'_f) = S_f$ là ánh xạ đồng nhất, nên $\mathcal{O}(W_f) = S_f$.

   Một hàm trên $X$ là một cặp hàm $a, b \in S$ trên $P_1$ và $P_2$ trùng nhau trên $W$, nên $a = b$ và $\Gamma(X, \mathcal{O}_X) = S$. Tập $X_f$ là hợp của $D(f)$ trong $P_1$ và trong $P_2$, và hai tập này giao nhau theo $W_f$. Vậy một hàm trên $X_f$ là một cặp phần tử của $S_f$ trùng nhau trong $\mathcal{O}(W_f) = S_f$. Do đó $\mathcal{O}_X(X_f) = S_f = \Gamma(X, \mathcal{O}_X)_f$. Ta không dùng việc số biến là hữu hạn.
:::

::: solution exr:schm-stalks
1. Một địa phương hóa của một vành rút gọn là rút gọn. Chứng minh giống như trong @lem:schm-examples. Vậy các thớ của một lược đồ rút gọn là rút gọn. Ngược lại, cho mọi thớ là rút gọn, và cho $a \in \mathcal{O}_X(U)$ là lũy linh. Mầm của nó tại mỗi điểm là $0$, nên $a = 0$.
2. Lược đồ $\operatorname{Spec}(k \times k)$ có hai điểm với thớ $k$, và $k \times k$ không phải là một miền nguyên.
3. Theo phần 1, $X$ là rút gọn. Không gian của nó là Noether và khác rỗng, nên nó có hữu hạn thành phần bất khả quy $Z_1, \dots, Z_r$ với $r \ge 1$. Gọi $\eta_i$ là điểm tổng quát của $Z_i$. Giả sử có $x \in Z_1 \cap Z_2$. Khi đó $\eta_1$ và $\eta_2$ là các điểm của $\operatorname{Spec}\mathcal{O}_{X,x}$ (@prop:schm-points). Mỗi điểm là một iđêan nguyên tố tối tiểu ở đó, vì một thành phần là tối đại trong các tập bất khả quy. Một miền nguyên chỉ có một iđêan nguyên tố tối tiểu, nên $\eta_1 = \eta_2$ và $Z_1 = Z_2$. Vậy các thành phần đôi một rời nhau. Mỗi thành phần là đóng, và phần bù của nó là một hợp hữu hạn của các tập đóng, nên mỗi thành phần cũng là mở. Vì $X$ liên thông, ta có $r = 1$. Vậy $X$ là bất khả quy và rút gọn, và nó là nguyên theo @prop:schm-integral.
:::

::: solution exr:schm-no-qc
1. Trong $k[t]/(t^n)$ phần tử $t$ là lũy linh. Vậy $X_f = \varnothing$, và $a = 1$ có thu hẹp $0$ lên $X_f$. Nhưng $f^m \cdot 1 = f^m$ khác $0$, vì $t^m \ne 0$ trong thành phần với $n = m + 1$.
2. Tập $X_f$ là hợp rời của các tập $D(t)$. Lấy $b = (1/t^n)_n$. Nếu $f^mb$ mở rộng được thành $c \in \Gamma(X, \mathcal{O}_X)$ thì $t^m/t^n \in k[t]$ với mọi $n$. Điều này sai với $n = m + 1$. Với phần 1, cho $a = (a_n)$ với $a|_{X_f} = 0$. Khi đó $a_n = 0$ trong $k[t, t^{-1}]$, nên $a_n = 0$ với mọi $n$, và $a = 0$.
:::

::: solution exr:schm-class-group
1. Các tập $D(2)$ và $D(3)$ phủ $\operatorname{Spec} B$, vì $3 - 2 = 1$. Trên $B_2$ vectơ $(2, w)$ là unimodular, vì $2$ khả nghịch. Trên $B_3$ vectơ $(\bar{w}, 3)$ là unimodular. Trong $B_6$ phần tử $\bar{w}$ khả nghịch, vì $w\bar{w} = 6$. Vậy $v = \bar{w}/2$ là một phần tử khả nghịch của $B_6$, và $v \cdot (2, w) = (\bar{w}, w\bar{w}/2) = (\bar{w}, 3)$. Theo @lem:schm-vector-map hai cấu xạ trùng nhau trên $D(6)$, và chúng dán thành $h$.
2. Giả sử $h = [(a, b)]$ với một vectơ unimodular $(a, b) \in B^2$. Trên $B_2$ các vectơ $(a, b)$ và $(2, w)$ sai khác nhau một phần tử khả nghịch. Vậy $aw = 2b$ trong $B_2$, và điều này cũng đúng trong miền nguyên $B$. Với iđêan $I = (2, w)$ ta được
$$ aI = (2a, aw) = (2a, 2b) = 2 \, (a, b) = 2B . $$
   Vậy $a \ne 0$, và $2 = ac$ với một $c \in I$ nào đó. Khi đó $aI = acB$, và $I = cB$ là một iđêan chính. Điều này mâu thuẫn với @prop:dede-class-z-sqrt-5, theo đó lớp của $I$ không tầm thường.
:::

::: solution exr:schm-finite-not-affine
Gọi $s_1$ và $s_2$ là các điểm đóng, $\eta$ là điểm mở, và $v_1$, $v_2$ là các định giá của $R_1$, $R_2$ trên $K$. Theo @thm:schm-glue ta có $\Gamma(X, \mathcal{O}_X) = R_1 \cap R_2$, như một vành con của $K$.

Nếu $R_1 = R_2$ thì một hàm là một phần tử $a \in R_1$, và nó có giá trị $0$ tại $s_1$ khi và chỉ khi nó có giá trị $0$ tại $s_2$. Vậy $u_X$ gửi $s_1$ và $s_2$ đến cùng một điểm, và $X$ không phải là afin.

Cho $R_1 \ne R_2$. Trước hết, $R_1 \not\subseteq R_2$. Giả sử $R_1 \subseteq R_2$, và lấy $c \in R_2 \setminus R_1$. Khi đó $v_1(c) < 0$. Mỗi phần tử của $K$ có dạng $dc^m$ với $d \in R_1$ và một số $m$ đủ lớn. Vậy $K \subseteq R_2$, mâu thuẫn. Tương tự, $R_2 \not\subseteq R_1$.

Lấy $a \in R_1 \setminus R_2$ và $b \in R_2 \setminus R_1$, và đặt $c = b/a$. Khi đó $v_1(c) < 0$ và $v_2(c) > 0$. Đặt
$$ e = \frac{1}{1 + c} , \qquad 1 - e = \frac{c}{1 + c} . $$
Ta có $v_1(1 + c) = v_1(c)$ và $v_2(1 + c) = 0$. Vậy $v_1(e) > 0$, $v_2(e) = 0$, $v_1(1 - e) = 0$ và $v_2(1 - e) > 0$. Do đó $e \in R_1 \cap R_2$. Hàm $e$ là $0$ tại $s_1$ và khác không tại $s_2$, còn $1 - e$ là $0$ tại $s_2$ và khác không tại $s_1$. Cả hai đều khác không trong $K$. Vậy $X_e = \{s_2, \eta\} = \operatorname{Spec} R_2$ và $X_{1 - e} = \operatorname{Spec} R_1$. Hai tập này là afin, và $e + (1 - e) = 1$. Theo @thm:schm-affine-criterion, $X$ là afin.
:::

::: solution exr:schm-origins-automorphisms
Gọi $X_1$ và $X_2$ là hai đường thẳng trong $X$, và đặt $u = u_X : X \to \operatorname{Spec} k[t]$. Với $a \in k^\times$, tự đẳng cấu $t \mapsto at$ của cả hai đường thẳng tương thích với quy tắc dán $u = t$. Vậy nó cho một tự đẳng cấu $\sigma_a$ của $X$ cố định cả hai gốc. Phép đổi chỗ hai đường thẳng là một tự đẳng cấu $\tau$ cấp $2$. Ta có $\sigma_a\tau = \tau\sigma_a$, và $\tau$ không phải là một $\sigma_a$ nào. Vậy các tự đẳng cấu này lập thành một nhóm đẳng cấu với $k^\times \times \mathbb{Z}/2$.

Cho $\sigma$ là một tự đẳng cấu $k$-tuyến tính bất kỳ. Nó cho một tự đẳng cấu $k$-tuyến tính của $\Gamma(X, \mathcal{O}_X) = k[t]$, tức là $t \mapsto at + b$ với $a \in k^\times$ và $b \in k$. Tự đẳng cấu này của đường thẳng bảo toàn tập các điểm mà trên đó $u$ không phải là đơn ánh. Điểm duy nhất như vậy là $t = 0$, nên $b = 0$. Ta thay $\sigma$ bằng hợp thành của nó với $\sigma_a^{-1}$, và được $u \circ \sigma = u$. Khi đó $\sigma$ hoán vị hai gốc. Sau khi hợp thành với $\tau$, nếu cần, nó cố định cả hai. Bên ngoài hai gốc $u$ là đơn ánh, nên $\sigma$ cố định mọi điểm và gửi $X_1$ và $X_2$ vào chính chúng. Thu hẹp của $u$ lên $X_i$ là một đẳng cấu, nên $u \circ \sigma = u$ cho $\sigma|_{X_i} = \mathrm{id}$. Do đó $\sigma = \mathrm{id}$.
:::

::: solution exr:schm-no-closed-point
1. Cho $X \ne \varnothing$ là tựa compact. Viết $X = U_1 \cup \dots \cup U_r$ với các tập mở afin, và chọn $r$ nhỏ nhất có thể. Khi đó $r \ge 1$, và tập đóng $Z = X \setminus (U_2 \cup \dots \cup U_r)$ khác rỗng. Nó nằm trong $U_1$, và nó là một tập đóng khác rỗng của lược đồ afin $U_1$. Vậy nó là $V(J)$ với một iđêan $J \ne \mathcal{O}_X(U_1)$, và nó chứa một iđêan tối đại, tức là một điểm $x$ đóng trong $U_1$. Khi đó $x$ đóng trong $Z$, và $Z$ đóng trong $X$. Vậy $x$ đóng trong $X$.
2. Thứ tự trên $G$ là một thứ tự toàn phần tương thích với phép cộng. Mỗi đơn thức $x^\alpha$ theo các $x_i$ có một số mũ $\alpha \in G$. Với một đa thức $f \ne 0$, gọi $v(f)$ là số mũ nhỏ nhất của một đơn thức xuất hiện trong $f$. Cho $x^\alpha$ và $x^\beta$ là các đơn thức nhỏ nhất trong $f$ và $g$. Với mọi cặp đơn thức khác $x^{\alpha'}$, $x^{\beta'}$ trong $f$ và $g$ ta có $\alpha' + \beta' > \alpha + \beta$. Vậy $x^{\alpha + \beta}$ xuất hiện trong $fg$ và nó là đơn thức nhỏ nhất. Điều này cho $v(fg) = v(f) + v(g)$. Một đơn thức của $f + g$ xuất hiện trong $f$ hoặc trong $g$, nên $v(f + g) \ge \min(v(f), v(g))$. Bây giờ đặt $v(f/g) = v(f) - v(g)$. Nó được xác định tốt theo quy tắc thứ nhất. Quy tắc thứ hai cho các phân thức suy ra được khi ta lấy một mẫu số chung. Vậy $v$ là một định giá, và $v(x_i)$ là vectơ đơn vị thứ $i$.
3. Vành $V$ gồm $0$ và các phần tử có $v \ge 0$. Nó là một vành định giá, và $\mathfrak{m}$ gồm $0$ và các phần tử có $v > 0$. Với $n \ge 0$, gọi $\tau_n : G \to \mathbb{Z}^n$ là ánh xạ lấy $n$ thành phần đầu tiên, và sắp $\mathbb{Z}^n$ theo thứ tự từ điển. Nếu $\alpha \ge 0$ thì $\tau_n(\alpha) \ge 0$. Đặt
$$ \mathfrak{p}_n = \{0\} \cup \{ c \in V : c \ne 0, \ \tau_n(v(c)) > 0 \} . $$
   Đây là một iđêan: với $c, d \in \mathfrak{p}_n$ và $e \in V$, bộ $n$ thành phần đầu tiên của $v(ce)$ và của $v(c + d)$ là dương trong $\mathbb{Z}^n$, hoặc phần tử đó là $0$. Nó là một iđêan nguyên tố: nếu $c$ và $d$ không thuộc nó thì $\tau_n(v(c)) = \tau_n(v(d)) = 0$, nên $\tau_n(v(cd)) = 0$, và $1$ không thuộc nó. Phần tử $x_{n+1}$ thuộc $\mathfrak{p}_{n+1}$ và không thuộc $\mathfrak{p}_n$. Vậy
$$ 0 = \mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \mathfrak{p}_2 \subsetneq \cdots , \qquad \bigcup_n \mathfrak{p}_n = \mathfrak{m} . $$
   Đẳng thức cuối đúng vì một $\alpha \in G$ dương có thành phần khác không đầu tiên ở một vị trí $n$ nào đó, và khi đó $\tau_n(\alpha) > 0$. Không $\mathfrak{p}_n$ nào là $\mathfrak{m}$, vì xích không dừng lại.

   Đặt $U = \operatorname{Spec} V \setminus \{\mathfrak{m}\}$. Nó là mở, vì $\mathfrak{m}$ là một điểm đóng, nên nó là một lược đồ, và nó chứa điểm $(0)$. Cho $\mathfrak{q}$ là một điểm của $U$. Khi đó $\mathfrak{q} \subsetneq \mathfrak{m}$, nên có một phần tử $c \in \mathfrak{m} \setminus \mathfrak{q}$, và $c \in \mathfrak{p}_n$ với một $n$ nào đó. Vậy $\mathfrak{p}_n \not\subseteq \mathfrak{q}$. Các iđêan của một vành định giá lập thành một xích (@prop:dede-valuation-local), nên $\mathfrak{q} \subsetneq \mathfrak{p}_n$. Điểm $\mathfrak{p}_n$ nằm trong $U$ và trong bao đóng của $\mathfrak{q}$, và nó khác $\mathfrak{q}$. Vậy $\mathfrak{q}$ không đóng trong $U$. Theo phần 1, $U$ không tựa compact.
:::

::: solution exr:schm-count
1. Hàm `Points` trong `examples/G13/gluing/gluing.go` là @alg:schm-points. Phép kiểm thử của nó so sánh số vectơ với công thức tích với mọi $m \le 100$ và $n = 1, 2$, và tất cả đều bằng nhau. Tổng trên mọi $m \le 100$ là $7664$ với $\mathbb{P}^1$ và $592151$ với $\mathbb{P}^2$.
2. Với $m = 90 = 2 \cdot 9 \cdot 5$ có $3 \cdot 12 \cdot 6 = 216$ điểm, và đây là số lớn nhất. Số điểm là $m \prod_{p \mid m}(1 + 1/p)$, nên nó lớn khi $m$ lớn và có nhiều ước nguyên tố nhỏ.
3. Với $m \ge 2$ các vectơ $(1, b)$ và $(0, 1)$ cho $m + 1$ điểm khác nhau. Vậy để có $12$ điểm thì cần $m \le 11$. Chương trình tìm được $m = 6, 8, 9, 11$. Công thức lần lượt cho $3 \cdot 4$, $4 \cdot 3$, $3 \cdot 4$ và $12$.
:::

::: solution exr:schm-lean
Trong Mathlib, một tập mở afin có kiểu `IsAffineOpen U`, nói rằng lược đồ `U` là afin. Nếu $U$ là cả không gian thì lược đồ này đẳng cấu với $X$ qua `Scheme.topIso`, và một lược đồ đẳng cấu với một lược đồ afin là afin.

```lean
import Mathlib.AlgebraicGeometry.AffineScheme

open AlgebraicGeometry in
example (X : Scheme) (U : X.Opens) (hU : IsAffineOpen U) (h : U = ⊤) :
    IsAffine X := by
  subst h
  have : IsAffine (⊤ : X.Opens) := hU
  exact .of_isIso X.topIso.inv
```
:::
