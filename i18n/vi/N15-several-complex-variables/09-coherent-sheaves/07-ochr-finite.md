---
title: "Ánh xạ hữu hạn"
source: content/N15-several-complex-variables/09-coherent-sheaves/07-ochr-finite.md
source_hash: "faf1d4f5"
translator: agent
reviewed_by: ""
---

Cho $F : X \to Y$ là một ánh xạ chỉnh hình giữa các không gian phức và $\mathcal{F}$ là một bó các $\mathcal{O}_X$-môđun. [[direct-image-sheaf|Ảnh trực tiếp]] $F_\ast\mathcal{F}$ có các lát cắt $\mathcal{F}(F^{-1}(V))$ trên $V \subseteq Y$ (@def:shv-images). Đây là một bó các $\mathcal{O}_Y$-môđun: một hàm $g$ trên $V$ tác động qua $F^{\#}(g)$. Với $X = \mathbb{C}$ và $Y$ là một điểm, $F_\ast\mathcal{O}_X$ là không gian vectơ $\mathcal{O}(\mathbb{C})$ có số chiều vô hạn, nên nó không mạch lạc. Đối với các ánh xạ hữu hạn, điều này không thể xảy ra.

Như trong @def:aset-finite, một ánh xạ chỉnh hình giữa các không gian phức là *hữu hạn* nếu nó là [[proper-map|ánh xạ riêng]] và có các thớ hữu hạn.

::: theorem thm:ochr-finite (Ánh xạ hữu hạn) {lean="none: dựa trên lem:ochr-projection"}
Cho $F : X \to Y$ là một ánh xạ chỉnh hình hữu hạn giữa các không gian phức.

1. Với mỗi bó $\mathcal{F}$ các $\mathcal{O}_X$-môđun và mỗi $y \in Y$, các mầm cho một đẳng cấu
$$ (F_\ast\mathcal{F})_y \cong \prod_{x \in F^{-1}(y)} \mathcal{F}_x . $$ {#eq:ochr-finite-stalk}
Vậy $F_\ast$ biến các dãy khớp thành các dãy khớp.
2. Nếu $\mathcal{F}$ là một bó mạch lạc trên $X$, thì $F_\ast\mathcal{F}$ là một bó mạch lạc trên $Y$.
:::

Trường hợp chính là phép chiếu dọc theo một biến, trong đó $\mathcal{F}$ tập trung trên các không điểm của một đa thức. Trước hết ta chứng minh phần 1, rồi trường hợp này, và sau đó đưa phần 2 về nó.

::: proof
*Phần 1.* Cho $F^{-1}(y) = \{x_1, \dots, x_s\}$, và cho $U_1, \dots, U_s$ là các lân cận mở rời nhau của các điểm này. Cho $K$ là một lân cận compact của $y$. Khi đó $F^{-1}(K)$ compact, và $L = F^{-1}(K) \setminus \bigcup_i U_i$ cũng compact. Tập compact $F(L)$ không chứa $y$. Vậy có một lân cận mở $V$ của $y$ với

$$ F^{-1}(V) \subseteq U_1 \cup \dots \cup U_s . $$ {#eq:ochr-tube}

Do đó với $V$ nhỏ, một lát cắt của $\mathcal{F}$ trên $F^{-1}(V)$ là một bộ các lát cắt trên các tập rời nhau $F^{-1}(V) \cap U_i$. Theo @eq:ochr-tube, khi $V$ và $U_i$ thay đổi, các tập này tạo thành một cơ sở lân cận của $x_i$. Vậy các mầm tại $y$ là các bộ gồm các mầm tại các $x_i$. Một dãy các bó là khớp nếu nó khớp trên các thớ, và tích của các dãy khớp là một dãy khớp.
:::

Để chứng minh phần 2, ta cần hai kết quả về các phép chiếu. Ta viết $(y, t) \in E \times D$ với một tập mở $E \subseteq \mathbb{C}^m$ và đặt $p(y, t) = y$.

::: lemma lem:ochr-projection (Phép chiếu) {lean="none: dựa trên prop:wprp-free và phần 1 của thm:ochr-finite"}
1. Cho $D$ là một đĩa trong $\mathbb{C}$ hoặc $D = \mathbb{C}$. Cho $W \in \mathcal{O}(E)[t]$ là một đa thức monic bậc $k$ sao cho với mọi $y \in E$, tất cả các không điểm của $W(y, \cdot)$ đều thuộc $D$. Đặt $\mathcal{Q} = \mathcal{O}/(W)$ trên $E \times D$. Khi đó tập không điểm của $W$ hữu hạn trên $E$, và $p_\ast\mathcal{Q}$ là một bó tự do các $\mathcal{O}_E$-môđun với cơ sở $1, t, \dots, t^{k - 1}$.
2. Cho $\mathcal{G}$ là một bó mạch lạc ở gần $0$ trong $\mathbb{C}^m \times \mathbb{C}^n$, với các tọa độ $(y, x)$. Giả sử trong các điểm $(0, x)$ gần $0$, chỉ có $(0, 0)$ thuộc giá của $\mathcal{G}$, hoặc không có điểm nào thuộc giá đó. Khi đó có các đa đĩa $E \subseteq \mathbb{C}^m$ và $B \subseteq \mathbb{C}^n$ có tâm $0$, nhỏ tùy ý, sao cho $p_\ast(\mathcal{G}|_{E \times B})$ mạch lạc trên $E$, trong đó $p(y, x) = y$.
:::

::: proof
*1.* Cho $K \subseteq E$ là một tập compact. Các không điểm của $W(y, \cdot)$ với $y \in K$ bị chặn, vì các hệ số của $W$ bị chặn trên $K$. Vậy tập $\{(y, t) : y \in K, \; W(y, t) = 0\}$ compact, và nó là tập con của $K \times D$. Do đó $\{W = 0\} \to E$ là ánh xạ riêng, với nhiều nhất $k$ điểm trong mỗi thớ.

Các tổng $\sum_{j < k} b_jt^j$ cho một đồng cấu $\theta : \mathcal{O}_E^k \to p_\ast\mathcal{Q}$. Cho $c \in E$, và cho $t_1, \dots, t_l$ là các không điểm khác nhau của $W(c, \cdot)$, có các cấp $k_1, \dots, k_l$. Khi đó $k_1 + \dots + k_l = k$. Theo @eq:ochr-finite-stalk, $(p_\ast\mathcal{Q})_c$ là tích của các vành $\mathcal{O}_{(c, t_i)}/(W)$.

Theo @prop:wprp-free, nhân tử thứ $i$ là một môđun tự do có hạng $k_i$ trên $R = \mathcal{O}_{E, c}$. Vậy $\theta_c$ là một đồng cấu giữa hai môđun tự do có cùng hạng $k$. Nó là một đẳng cấu khi và chỉ khi định thức của nó là một phần tử khả nghịch trong $R$, tức là khi và chỉ khi $\theta_c$ là một đẳng cấu modulo $\mathfrak{m}_c$. Modulo $\mathfrak{m}_c$, nó là ánh xạ

$$ \{\text{các đa thức theo } t \text{ có bậc} < k\} \to \prod_{i = 1}^{l} \mathbb{C}\{t - t_i\}/(t - t_i)^{k_i} . $$ {#eq:ochr-chinese}

Một đa thức thuộc hạt nhân thì chia hết cho $\prod_i (t - t_i)^{k_i}$, là đa thức có bậc $k$. Vậy nó bằng $0$. Hai vế đều có số chiều $k$, nên ánh xạ là song ánh.

*2. Một biến.* Cho $n = 1$ và viết $t$ thay cho $x$. Theo @prop:ochr-support, giá là tập các không điểm chung của các hàm thuộc $\operatorname{Ann}(\mathcal{G})$. Nếu mọi mầm $h \in (\operatorname{Ann}(\mathcal{G}))_0$ đều có $h(0, t) = 0$ với mọi $t$ nhỏ, thì hữu hạn phần tử sinh của $\operatorname{Ann}(\mathcal{G})$ ở gần $0$ sẽ bằng $0$ tại $(0, t)$ với mọi $t$ nhỏ. Khi đó các điểm này thuộc giá, trái với giả thiết. Vậy có một mầm $h \in (\operatorname{Ann}(\mathcal{G}))_0$ chính quy theo $t$. Gọi $W$ là đa thức Weierstrass của $h$, có bậc $k \ge 0$. Khi đó ta cũng có $W \in (\operatorname{Ann}(\mathcal{G}))_0$.

Ta chọn một đa đĩa nhỏ $E \times B$, tốt đối với $W$, mà trên đó $W \cdot \mathcal{G} = 0$. Đặt $\mathcal{Q} = \mathcal{O}/(W)$ trên đa đĩa này. Khi đó $\mathcal{G}$ là một bó các $\mathcal{Q}$-môđun. Theo @lem:ochr-quotient, nó mạch lạc trên $\mathcal{Q}$. Vậy với $E \times B$ nhỏ, có một dãy khớp $\mathcal{Q}^r \to \mathcal{Q}^s \to \mathcal{G} \to 0$ như trong @eq:ochr-presentation.

Cả ba bó đều tập trung trên tập $\{W = 0\}$, là tập hữu hạn trên $E$. Theo phần 1 của @thm:ochr-finite, các ảnh trực tiếp tạo thành một dãy khớp $p_\ast\mathcal{Q}^r \to p_\ast\mathcal{Q}^s \to p_\ast\mathcal{G} \to 0$. Theo phần 1 của bổ đề, hai bó đầu là $\mathcal{O}_E^{kr}$ và $\mathcal{O}_E^{ks}$. Vậy $p_\ast\mathcal{G}$ mạch lạc theo @cor:ochr-calculus.

*Nhiều biến hơn.* Cho $n > 1$, và giả sử khẳng định đúng với $n - 1$ và mọi $m$. Ta viết $x = (x', t)$ với $t = x_n$, và trước hết chiếu dọc theo $t$, với các tham số $(y, x')$. Theo trường hợp một biến, có các đa đĩa nhỏ $E_1 \subseteq \mathbb{C}^{m + n - 1}$ và $D$ sao cho $\mathcal{G}_1 = p_{1\ast}(\mathcal{G}|_{E_1 \times D})$ mạch lạc trên $E_1$. Nếu $(0, x')$ thuộc giá của $\mathcal{G}_1$, thì có một điểm $(0, x', t)$ thuộc giá của $\mathcal{G}$, theo phần đầu của chứng minh @thm:ochr-finite. Vậy $x' = 0$. Theo giả thiết quy nạp, có các đa đĩa $E \times B' \subseteq E_1$ sao cho ảnh trực tiếp của $\mathcal{G}_1|_{E \times B'}$ qua $p_2(y, x') = y$ mạch lạc. Với $B = B' \times D$, ảnh trực tiếp này là $p_\ast(\mathcal{G}|_{E \times B})$, vì $p = p_2 \circ p_1$.
:::

::: proof
*Phần 2 của @thm:ochr-finite.* Khẳng định có tính địa phương trên $Y$. Vậy cho $y \in Y$ và cho $Y$ là một mô hình địa phương trong một tập mở $U' \subseteq \mathbb{C}^m$ với $y = 0$. Theo @lem:ochr-quotient, một bó các $\mathcal{O}_Y$-môđun là mạch lạc khi và chỉ khi mở rộng bằng không của nó mạch lạc trên $\mathcal{O}_{U'}$. Vậy ta thay $Y$ bằng $U'$, và thay $F$ bằng hợp của nó với $Y \to U'$. Ánh xạ này vẫn hữu hạn.

*Một điểm.* Cho $F^{-1}(0) = \{x_1, \dots, x_s\}$, và lấy các lân cận mở rời nhau $U_i$ của $x_i$ đẳng cấu với các mô hình địa phương. Theo @lem:ochr-ambient, ta có thể chọn chúng nhỏ đến mức $F|_{U_i}$ đến từ một ánh xạ chỉnh hình $\tilde F_i$ vào $\mathbb{C}^m$ trên tập mở của mô hình. Với $V$ nhỏ trong @eq:ochr-tube, trên $V$, bó $F_\ast\mathcal{F}$ là tổng trực tiếp của các ảnh trực tiếp của $\mathcal{F}|_{X_i}$ với $X_i = F^{-1}(V) \cap U_i$. Tập $X_i$ đóng trong $F^{-1}(V)$, nên $X_i \to V$ cũng hữu hạn. Đây là một mô hình địa phương trong $\tilde F_i^{-1}(V)$. Với $s = 0$, ta có $F_\ast\mathcal{F} = 0$ trên $V$. Vậy chỉ cần xét trường hợp sau: $X$ là một mô hình địa phương trong một tập mở $U \subseteq \mathbb{C}^n$, ánh xạ hữu hạn $F : X \to V$ đến từ một ánh xạ chỉnh hình $\tilde F : U \to V$, và $F^{-1}(0)$ là điểm $0 \in U$.

*Đồ thị.* Ta xem $\mathcal{F}$ là một bó mạch lạc trên $U$ có giá là tập con của $X$. Cho $\gamma : U \to V \times U$, $\gamma(x) = (\tilde F(x), x)$, và đặt $\mathcal{G} = \gamma_\ast\mathcal{F}$. Một hàm $h(y, x)$ tác động lên $\mathcal{G}$ qua $h(\tilde F(x), x)$. Ánh xạ song chỉnh hình $(y, x) \mapsto (y - \tilde F(x), x)$ biến đồ thị của $\tilde F$ thành tập $y = 0$. Ở đó $\mathcal{O}/(y_1, \dots, y_m)$ là bó $\mathcal{O}_U$. Vậy $\mathcal{G}$ là một bó mạch lạc trên $\mathcal{O}_{V \times U}$, theo @lem:ochr-quotient. Đối với phép chiếu $p(y, x) = y$, ta có $p_\ast\mathcal{G} = F_\ast\mathcal{F}$: một hàm $g(y)$ tác động lên cả hai vế qua $g \circ \tilde F$.

*Phép chiếu.* Một điểm $(0, x)$ thuộc giá của $\mathcal{G}$ có $x \in X$ và $F(x) = 0$, nên $x = 0$. Cho $E \times B$ như trong phần 2 của @lem:ochr-projection. Theo @eq:ochr-tube, có một lân cận mở $E' \subseteq E$ của $0$ với $F^{-1}(E') \subseteq B$. Trên $E'$, ảnh trực tiếp của $\mathcal{G}$ là ảnh trực tiếp của $\mathcal{G}|_{E' \times B}$, và bó này mạch lạc. Vậy $F_\ast\mathcal{F}$ mạch lạc ở gần $0$.
:::

Vì $1 \ne 0$ trong $\mathcal{O}_{X, x}$, thớ $(F_\ast\mathcal{O}_X)_y$ bằng $0$ khi và chỉ khi thớ của $F$ trên $y$ là tập rỗng. Vậy với một đa tạp phức $Y$, ảnh $F(X)$ là giá của một bó mạch lạc, và nó là một tập giải tích theo @prop:ochr-support. Đây là chứng minh thứ hai cho việc ảnh là một tập giải tích (@thm:aset-finite).

## Số điểm của các thớ

::: proposition prop:ochr-count (Số điểm của một thớ) {lean="none: dựa trên thm:ochr-finite"}
Cho $F : X \to Y$ là một ánh xạ chỉnh hình hữu hạn từ một không gian phức vào một đa tạp phức liên thông. Với $y \in Y$, đặt
$$ \nu(y) = \sum_{x \in F^{-1}(y)} \dim_{\mathbb{C}} \mathcal{O}_{X, x}/\mathfrak{m}_y\mathcal{O}_{X, x} . $$ {#eq:ochr-count}

1. Ta có $\nu(y) = \dim (F_\ast\mathcal{O}_X)(y) < \infty$, và các tập $\{y : \nu(y) \ge s\}$ là các tập giải tích trong $Y$.
2. Gọi $r$ là giá trị nhỏ nhất của $\nu$. Khi đó $\nu = r$ ở ngoài một tập giải tích không có điểm trong.
3. Hàm $\nu$ là hằng khi và chỉ khi $F_\ast\mathcal{O}_X$ tự do địa phương.
:::

::: proof
Theo @eq:ochr-finite-stalk, thớ của $F_\ast\mathcal{O}_X$ tại $y$ là tích của các vành $\mathcal{O}_{X, x}$ với $x \in F^{-1}(y)$. Ta chia cho $\mathfrak{m}_y$ và được $\nu(y) = \dim (F_\ast\mathcal{O}_X)(y)$. Bó này mạch lạc theo @thm:ochr-finite. Phần còn lại là @prop:ochr-support và @prop:ochr-free.
:::

::: example ex:ochr-fibers (Ba ánh xạ hữu hạn)
*Hàm bình phương.* Với $F(z) = z^2$, đồ thị là tập $W = t^2 - y = 0$. Theo phần 1 của @lem:ochr-projection với $D = \mathbb{C}$, ta có $F_\ast\mathcal{O} = \mathcal{O} \oplus z\mathcal{O}$. Trên các đĩa có tâm $0$, đẳng thức này là $f(z) = g(z^2) + z \, h(z^2)$, tức là phần bậc chẵn và phần bậc lẻ của $f$. Với $F(z, w) = (z^2, w^2)$, ta dùng điều này hai lần, trước hết cho $z$ rồi cho $w$. Ảnh trực tiếp là tự do với cơ sở $1, z, w, zw$. Vậy $\nu = 4$ tại mỗi điểm. Trên $(0, 0)$ có một điểm với vành $\mathbb{C}\{z, w\}/(z^2, w^2)$ có số chiều 4.

*Một ánh xạ bậc 4.* Cho $F(z, w) = (z^2 - w, w^2 - z) = (a, b)$. Ta khử $w = z^2 - a$ và được

$$ W(a, b, z) = z^4 - 2az^2 - z + a^2 - b = 0 . $$ {#eq:ochr-quartic}

Ánh xạ $(z, w) \mapsto (a, b, z)$ là một đẳng cấu từ $\mathbb{C}^2$ lên không gian phức $W = 0$ trong $\mathbb{C}^3$. Vậy $F$ hữu hạn, $F_\ast\mathcal{O}$ tự do với cơ sở $1, z, z^2, z^3$, và $\nu = 4$ tại mọi điểm. Trên $(0, 0)$, ta có $z^4 - z = 0$, với bốn không điểm đơn $0, 1$ và $\frac12(-1 \pm i\sqrt{3})$. Trên $(-\frac14, -\frac14)$, đa thức là

$$ z^4 + \tfrac12 z^2 - z + \tfrac{5}{16} = (z - \tfrac12)^2 (z^2 + z + \tfrac54) . $$ {#eq:ochr-double-fiber}

Vậy có ba điểm: $z = \frac12$ được tính hai lần, còn mỗi điểm $z = -\frac12 \pm i$ được tính một lần. @fig:ochr-fiber vẽ hai thớ này.

*Một ánh xạ có bước nhảy.* Cho $X \subseteq \mathbb{C}^4$ là hợp của các mặt phẳng $z = w = 0$ và $u = v = 0$, với cấu trúc rút gọn, và $F(z, w, u, v) = (z + u, w + v)$. Ánh xạ này biến mỗi mặt phẳng thành $\mathbb{C}^2$ một cách song ánh. Vậy $F$ hữu hạn, và $\nu(y) = 2$ với $y \ne 0$. Tại $0$, iđêan của $X$ là $(zu, zv, wu, wv)$: một chuỗi lũy thừa bằng $0$ trên cả hai mặt phẳng khi và chỉ khi mỗi đơn thức của nó chứa một trong hai biến $z, w$ và một trong hai biến $u, v$. Trong thớ, ta có $u = -z$ và $v = -w$, nên vành của thớ là $\mathbb{C}\{z, w\}/(z^2, zw, w^2)$ và $\nu(0) = 3$. Một hàm trên $X$ ở gần $0$ là một cặp hàm $f, g$ trên hai mặt phẳng với $f(0) = g(0)$. Vậy $F_\ast\mathcal{O}_X$ không tự do tại $0$, và nó cần ba phần tử sinh $(1, 1)$, $(y_1, 0)$ và $(y_2, 0)$.
:::

::: figure fig:ochr-fiber {fig=n15-ochr-fiber width=1.0 panels=2}
Các thớ của $(z, w) \mapsto (z^2 - w, w^2 - z)$, vẽ trong mặt phẳng $z$. Bên trái: trên $(0, 0)$ có bốn điểm đơn. Bên phải: trên $(-\frac14, -\frac14)$, một trong ba điểm được tính hai lần.
:::

::: check chk:ochr-finite
1. Vì sao phép nhúng của đĩa $\Delta = \{|z| < 1\}$ vào $\mathbb{C}$ không hữu hạn? Tìm thớ của ảnh trực tiếp của $\mathcal{O}_\Delta$ tại $1$ và chỉ ra rằng nó không hữu hạn sinh.
2. Tìm $\nu(y)$ đối với $F : X \to \mathbb{C}$, $F(z, w) = z$, trên $X = \{w^2 = z^3\}$ và trên $X = \{zw = 0, \; w^2 = 0\}$.
:::
