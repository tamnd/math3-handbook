---
title: "Lời giải"
source: content/G13-schemes/01-locally-ringed-spaces/solutions.md
source_hash: "6ca6352e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lrs-opening
1. Vành là $k[x]/(x^3)$, với cơ sở $1, x, x^2$, nên số chiều là $3$. Nó nhớ các hệ số của $1$, $x$ và $x^2$ trong $p$. Hai hệ số đầu là $p(0)$ và $p'(0)$, còn hệ số thứ ba là $p''(0)/2$ nếu $1 + 1 \ne 0$.
2. Lớp của $(1 + x)/2$.
3. Vành là $\mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt{2})$. Một đồng cấu đến $\mathbb{Q}$ sẽ gửi $x$ đến một số hữu tỉ có bình phương bằng $2$. Vậy không có đồng cấu nào.
:::

::: answer chk:lrs-basis
1. Trong chứng minh của điều kiện bó, $t_V$ và $t_{V'}$ được so sánh trên $V \cap V'$, và tập này phải thuộc $\mathcal{B}$. Trong cách dựng $\varphi_W$, các lát cắt $\alpha_U(s_U)$ được so sánh trên các giao của các phần tử của $\mathcal{B}$. Định nghĩa của một bó trên một cơ sở cũng dùng điều này, khi nó nói đến $s_i|_{U_i \cap U_j}$.
2. Tập $W$ là hợp của các khoảng rời nhau $(n, n + 1)$ với $n \in \mathbb{Z}$. Vậy $\mathcal{F}(W)$ là nhóm $\prod_{n \in \mathbb{Z}} \mathbb{Z}$ gồm mọi họ số nguyên, kể cả những họ có vô hạn thành phần khác $0$.
3. Với các đẳng cấu. Các tập $X$ và $\{\eta\}$ liên thông, nên $\underline{A}$ có giá trị $A$ trên cả hai, với ánh xạ đồng nhất làm phép thu hẹp. Nếu $R \to K$ là một đẳng cấu thì bó đẳng cấu với $\underline{R}$.
4. Có. Nếu $1 = 0$ trong $\mathcal{F}(X)$ thì $1 = 0$ trong $\mathcal{F}(U)$ với mọi $U$, vì phép thu hẹp gửi $1$ đến $1$ và $0$ đến $0$. Vậy $\mathcal{F}$ là bó không, và mọi thớ bằng $0$.
:::

::: answer chk:lrs-gluing
1. Không có điều kiện nào, vì phần giao của cả ba tập là rỗng. Cho các dấu là $\varepsilon_{12}$, $\varepsilon_{23}$ và $\varepsilon_{31}$. Một lát cắt toàn cục là một bộ ba số nguyên với $m_2 = \varepsilon_{12} m_1$, $m_3 = \varepsilon_{23} m_2$ và $m_1 = \varepsilon_{31} m_3$. Nếu tích của các dấu là $-1$ thì $m_1 = -m_1$, và chỉ có $0$ là một lát cắt toàn cục. Nếu tích là $1$ thì có một lát cắt toàn cục với các thành phần $\pm 1$, và phép nhân với nó là một đẳng cấu từ $\underline{\mathbb{Z}}$. Vậy bó đẳng cấu với $\underline{\mathbb{Z}}$ khi và chỉ khi tích của các dấu là $1$.
2. Các cặp $(m, n) \in k^2$ với $n = m$ và $n = -m$, nên $2m = 0$. Vì $1 + 1 \ne 0$ nên chỉ còn lại $0$.
3. Tập này là $\{0\}$. Mầm của $s$ tại $0$ là $1$, và các thớ tại các điểm khác là $0$.
:::

::: answer chk:lrs-images
1. Thớ của $j^{-1}\mathcal{F}$ tại $x \in U$ là $\mathcal{F}_x$. Với các khoảng nhỏ $V$ quanh $0$, tập $V \setminus \{0\}$ có hai thành phần, nên thớ của $j_\ast\underline{\mathbb{Z}}$ tại $0$ là $\mathbb{Z}^2$.
2. Nhóm $f_\ast\mathcal{F}(V)$ là $\Gamma(X, \mathcal{F})$ nếu $y \in V$, và là $\mathcal{F}(\varnothing) = 0$ trong trường hợp còn lại. Vậy $f_\ast\mathcal{F}$ là bó chọc trời tại $y$ với nhóm $\Gamma(X, \mathcal{F})$.
3. Với phép bao hàm $j$ của $\{\eta\}$, thớ của $j_\ast A$ tại $s$ là $A$, mặc dù $s$ không thuộc ảnh. Chứng minh đã dùng việc phần bù của ảnh là mở. Với phép bao hàm của $\mathbb{C} \setminus \{0\}$ trong $\mathbb{C}$, tính khớp cũng không còn: hàm $z$ không có lôgarit trên $V \setminus \{0\}$ với bất kỳ tập mở $V$ nào quanh $0$.
:::

::: answer chk:lrs-ringed
1. Các cấu xạ $(\{\ast\}, \mathbb{Z}) \to (\{\ast\}, \mathbb{Q})$ là các đồng cấu vành $\mathbb{Q} \to \mathbb{Z}$. Không có đồng cấu nào, vì $2$ khả nghịch trong $\mathbb{Q}$ mà không khả nghịch trong $\mathbb{Z}$. Theo chiều kia có đúng một, là phép bao hàm $\mathbb{Z} \to \mathbb{Q}$.
2. Tập $\{x\}$ là tập mở nhỏ nhất quanh $x$, nên thớ là $\mathcal{O}_X(\{x\}) = k$.
3. Cấu xạ đồng nhất và phép liên hợp phức trên $(\{\ast\}, \mathbb{C})$, như trong @rem:lrs-linear.
:::

::: answer chk:lrs-local
1. Các không gian với $\mathbb{Z}/8$ và $k[\varepsilon]$, với các iđêan tối đại $(2)$ và $(\varepsilon)$. Vành $\mathbb{Z}$ có vô hạn iđêan tối đại, $\mathbb{Z}/6$ có hai, còn vành không thì không có iđêan tối đại nào.
2. Cả hai đều là đồng cấu địa phương. Phần tử không khả nghịch duy nhất của $k$ là $0$, và nó được gửi đến $0$. Các phần tử không khả nghịch $b\varepsilon$ của $k[\varepsilon]$ được gửi đến $0$ trong $k$.
3. Có. Đồng cấu $R \to R/\mathfrak{m}_R$ gửi $\mathfrak{m}_R$ đến $0$, là iđêan tối đại của trường này.
:::

::: answer chk:lrs-open
1. Trong bước về tôpô. Tập $\varphi_{ij}(V \cap U_{ij})$ là mở trong $U_{ji}$, và ta cần nó là mở trong $X_j$. Nếu không có điều này thì $\psi_i(X_i)$ không nhất thiết là mở trong $X$.
2. Đó là hạt nhân của $\Gamma(X_1, \mathcal{O}_{X_1}) \times \Gamma(X_2, \mathcal{O}_{X_2}) \to \Gamma(U_{12}, \mathcal{O}_{X_1})$, $(a, b) \mapsto a|_{U_{12}} - \varphi_{12}^\flat(b|_{U_{21}})$.
3. Từ $\varphi_{13} = \varphi_{23} \circ \varphi_{12}$ ta được $\varphi_{13}^\flat = \varphi_{12}^\flat \circ \varphi_{23}^\flat$. Đây là phép liên hợp áp dụng hai lần, nên nó là ánh xạ đồng nhất.
:::

::: answer chk:lrs-values
1. Tại $\eta$, các giá trị là $7/4$ và $10$ trong $\mathbb{Q}$. Tại $s$ ta tính trong $\mathbb{F}_5$, ở đó $4 \cdot 4 = 16 = 1$. Vậy $f(s) = 7 \cdot 4 = 28 = 3$ và $g(s) = 0$. Do đó $X_f = X$ và $X_g = \{\eta\}$.
2. Không gian này có một vành địa phương $A$. Nếu $f$ là phần tử khả nghịch của $A$ thì $X_f = X$. Nếu $f \in \mathfrak{m}_A$ thì $X_f = \varnothing$.
3. Không gian này có ba thành phần, và mỗi tập con vừa mở vừa đóng là hợp của một số thành phần trong đó. Vậy có $2^3 = 8$ phần tử lũy đẳng.
4. Mỗi mầm $e_x$ là $0$ hoặc $1$, và $0 \ne 1$ trong thớ. Vậy $e_x \ne 0$ khi và chỉ khi $e_x = 1$, tức là khi và chỉ khi $x \in X_e$.
:::

::: answer chk:lrs-computing
1. Với $U_a$ có $3$ cột, ứng với $a$, $c$ và $d$, và $2$ hàng. Với $\{c, d\}$ có $2$ cột và không có hàng nào, nên hạt nhân là toàn bộ không gian và có số chiều $2$.
2. Cho các điểm là $x$, $y$ và $z$ với $U_x = \{x, y, z\}$, $U_y = \{y, z\}$ và $U_z = \{z\}$. Cho mọi $V$ là $\mathbb{F}_p$, với $r_{xy} = r_{yz} = 1$ và $r_{xz} = 0$. Các phương trình cho $U_x$ là $s_y = s_x$, $s_z = s_y$ và $s_z = 0$, nên hạt nhân là $0$ chứ không phải $V_x$. Không có bó nào có các giá trị $V_x$ này và các ánh xạ thu hẹp này.
3. Cho $V_s = \mathbb{F}_3$ và $V_\eta = 0$. Lát cắt $1$ có mầm $1$ tại $s$ và mầm $0$ tại $\eta$. Giá là một tập đóng (@prop:lrs-support), mà $\{\eta\}$ không đóng. Vậy câu trả lời cho câu hỏi cuối là không.
:::

## Bài tập

::: solution exr:lrs-skyscraper
Theo @ex:lrs-two-point, một bó như vậy là một đồng cấu từ các lát cắt trên $X$ đến các lát cắt trên $\{\eta\}$, và hai nhóm này là các thớ tại $s$ và tại $\eta$. Mọi lát cắt trên $\varnothing$ bằng $0$.

Tập $X$ chứa $s$, còn $\{\eta\}$ thì không. Vậy $s_\ast A$ là đồng cấu $A \to 0$. Cả hai tập đều chứa $\eta$, nên $\eta_\ast A$ là ánh xạ đồng nhất $A \to A$.

Bó hằng $\underline{A}$ có các hàm hằng địa phương làm các lát cắt. Cả $X$ và $\{\eta\}$ đều liên thông, nên các giá trị của nó là $A$ và $A$ với ánh xạ đồng nhất. Đây là $\eta_\ast A$. Bó $s_\ast A$ không phải là bó hằng, vì các thớ $A$ và $0$ của nó không đẳng cấu với nhau.
:::

::: solution exr:lrs-double-point
Cho $B = k[x]/(x^n)$, và viết $x$ cho lớp của $x$. Một iđêan nguyên tố của $B$ chứa $0 = x^n$, nên nó chứa $x$. Iđêan $(x)$ là tối đại, vì $B/(x) \cong k$. Vậy một iđêan nguyên tố chứa $(x)$, và nó bằng $(x)$. Ngược lại, $(x)$ là tối đại và do đó là nguyên tố.

*Các phần tử khả nghịch.* Cho $g = c + xh$ với $c \in k$. Nếu $c = 0$ thì $g \in (x)$ không khả nghịch. Nếu $c \ne 0$ thì $g = c(1 - u)$ với $u = -c^{-1}xh$ và $u^n = 0$. Vậy $1 - u$ có nghịch đảo $1 + u + \dots + u^{n - 1}$, và $g$ khả nghịch. Các phần tử khả nghịch là các phần tử có hạng tử tự do khác $0$.

*Các iđêan.* Mỗi $g \ne 0$ có dạng $x^m u$ với $0 \le m < n$ và một phần tử khả nghịch $u$: ta đưa lũy thừa thấp nhất của $x$ ra ngoài. Vậy nếu một iđêan khác không thì nó chứa $x^m$ với $m$ nhỏ nhất xuất hiện trong các phần tử của nó, và nó bằng $(x^m)$. Cùng với $0 = (x^n)$ ta có các iđêan $(x^m)$ với $0 \le m \le n$. Chúng khác nhau, vì $B/(x^m) = k[x]/(x^m)$ có số chiều $m$ trên $k$.
:::

::: solution exr:lrs-support
1. Một lát cắt toàn cục là một họ $(a_1, a_2, 0)$ với $a_1, a_2 \in k$, và điều kiện đối với các thu hẹp lên $\{\eta\}$ nói rằng $0 = 0$. Vậy $\Gamma(X, \mathcal{F}) = k^2$. Lát cắt $(1, 0)$ có các mầm $1$ tại $s_1$, $0$ tại $s_2$ và $0$ tại $\eta$. Giá của nó là $\{s_1\}$, một tập đóng.
2. Mỗi tập mở khác rỗng chứa $\eta$, nên hai tập mở khác rỗng không bao giờ rời nhau, và không gian $X$ liên thông. Vậy một lát cắt toàn cục là một hằng $a \in k$. Với $a = 0$, giá là $\varnothing$, và với $a \ne 0$, giá là $X$. Không có tập nào khác xuất hiện, mặc dù $\{s_1\}$ là đóng.
:::

::: solution exr:lrs-one-point
Theo @ex:lrs-ringed và @ex:lrs-map-from-point, các không gian vành có một điểm là các cặp $(\{\ast\}, A)$ với một vành $A$, và các cấu xạ $(\{\ast\}, A) \to (\{\ast\}, B)$ là các đồng cấu vành $B \to A$.

Thớ là $A$. Vậy không gian này là một không gian vành địa phương khi và chỉ khi $A$ là một vành địa phương. Một cấu xạ giữa hai không gian như vậy là một cấu xạ giữa các không gian vành địa phương khi và chỉ khi $B \to A$ là một đồng cấu địa phương.

Với một số nguyên tố $p$, cho $A = \mathbb{Q}$ và $B = \mathbb{Z}_{(p)}$. Cả hai vành đều là vành địa phương. Phép bao hàm $\mathbb{Z}_{(p)} \to \mathbb{Q}$ gửi phần tử không khả nghịch $p$ đến một phần tử khả nghịch. Vậy nó cho một cấu xạ giữa các không gian vành $(\{\ast\}, \mathbb{Q}) \to (\{\ast\}, \mathbb{Z}_{(p)})$ mà không phải là một cấu xạ giữa các không gian vành địa phương.
:::

::: solution exr:lrs-basis-morphisms
1. Cho $W$ là mở và $s \in \mathcal{F}(W)$. Với $U \in \mathcal{B}$ có $U \subseteq W$, đặt $t_U = \varphi_U(s|_U) \in \mathcal{G}(U)$. Nếu $U' \subseteq U$ là một phần tử khác của $\mathcal{B}$ thì $t_U|_{U'} = t_{U'}$. Với hai phần tử bất kỳ $U_1, U_2 \subseteq W$, tập $U_1 \cap U_2$ được phủ bởi các phần tử $U'$ của $\mathcal{B}$, và ở đó $t_{U_1}|_{U'} = t_{U'} = t_{U_2}|_{U'}$. Vì $\mathcal{G}$ là một bó nên $t_{U_1}$ và $t_{U_2}$ trùng nhau trên $U_1 \cap U_2$. Vậy các $t_U$ dán thành đúng một lát cắt $\varphi_W(s) \in \mathcal{G}(W)$. Với $W \in \mathcal{B}$, lát cắt này là $\varphi_W(s)$ cũ, vì lát cắt cũ thu hẹp thành mọi $t_U$. Một cấu xạ với các ánh xạ đã cho trên $\mathcal{B}$ phải gửi $s$ đến một lát cắt có các thu hẹp $t_U$, nên $\varphi$ là duy nhất. Các ánh xạ $\varphi_W$ là các đồng cấu và giao hoán với các phép thu hẹp, vì có thể kiểm tra các đẳng thức này trên các phần tử của $\mathcal{B}$.
2. Các ánh xạ ngược $\varphi_U^{-1}$ giao hoán với các phép thu hẹp. Theo phần 1, chúng cho một cấu xạ $\psi : \mathcal{G} \to \mathcal{F}$. Các cấu xạ hợp thành $\psi \circ \varphi$ và $\varphi \circ \psi$ là ánh xạ đồng nhất trên mỗi phần tử của $\mathcal{B}$, nên theo tính duy nhất trong phần 1, chúng là các cấu xạ đồng nhất.
3. Cho $\varphi$ là ánh xạ đồng nhất của $\mathbb{Z}$ trên $U_{s_1}$ và trên $U_{s_2}$, và cho nó là $(m, n) \mapsto m + n$ trên $\{\eta\}$. Nó giao hoán với các phép thu hẹp, vì $(m, 0)$ và $(0, m)$ đều được gửi đến $m$, và các ánh xạ thu hẹp của $\underline{\mathbb{Z}}$ là các ánh xạ đồng nhất. Cả ba ánh xạ đều là toàn ánh. Một lát cắt toàn cục của $\mathcal{F}$ là một cặp $(m_1, m_2)$ với $(m_1, 0) = (0, m_2)$, nên $\Gamma(X, \mathcal{F}) = 0$. Nhưng $\Gamma(X, \mathcal{G}) = \mathbb{Z}$, nên $\varphi_X$ không phải là toàn ánh.
:::

::: solution exr:lrs-basis-stalks
1. Theo cách dựng trong @thm:lrs-basis, một phần tử của $\mathcal{F}'(W)$ là một họ $(s_U)$ gồm các phần tử khớp với nhau $s_U \in P(U)$ với các $U \in \mathcal{B}$ nằm trong $W$. Đặt $\theta_W(s) = (s|_U)_U$ với $s \in P(W)$. Ánh xạ này giao hoán với các phép thu hẹp. Với $W \in \mathcal{B}$, nó là song ánh $\iota_W$. Thớ của $P$ tại $x$ là đối giới hạn của $P(W)$ trên mọi tập mở $W$ quanh $x$. Mỗi $W$ chứa một phần tử của $\mathcal{B}$ quanh $x$, nên các phần tử này có cùng đối giới hạn. Điều này cũng đúng với $\mathcal{F}'$. Vì $\theta$ là song ánh trên các phần tử của $\mathcal{B}$ nên nó là song ánh trên các thớ.
2. Cho $\varphi : P \to \mathcal{G}$ là một cấu xạ đến một bó. Các ánh xạ của nó trên các phần tử của $\mathcal{B}$ giao hoán với các phép thu hẹp. Theo phần 3 của @thm:lrs-basis, có đúng một $\psi : \mathcal{F}' \to \mathcal{G}$ sao cho $\psi_U \circ \theta_U = \varphi_U$ với mọi $U \in \mathcal{B}$. Với một tập mở $W$ tùy ý và $s \in P(W)$, các lát cắt $\psi_W(\theta_W(s))$ và $\varphi_W(s)$ của $\mathcal{G}$ có cùng các thu hẹp lên mọi $U \in \mathcal{B}$ nằm trong $W$. Vậy chúng bằng nhau, và $\psi \circ \theta = \varphi$. Đây là $\psi$ duy nhất, vì đẳng thức trên các phần tử của $\mathcal{B}$ xác định nó. Đó là tính chất trong @def:shv-sheafification.
3. Trên cơ sở gồm các khoảng mở bị chặn và $\varnothing$, tiền bó $P$ là bó của @ex:lrs-interval-basis. Bó hằng $\underline{A}$ có cùng các giá trị trên cơ sở này, vì các khoảng liên thông. Vậy theo tính duy nhất trong @thm:lrs-basis, bó hóa của $P$ là $\underline{A}$.
:::

::: solution exr:lrs-direct-products
1. Cho $U = \bigcup_a U_a$, và cho các lát cắt $s^a = (s^a_i)_i$ trên $U_a$ trùng nhau trên các phần giao. Khi đó với mỗi $i$, các thành phần $s^a_i$ trùng nhau trên các phần giao và dán thành đúng một $s_i \in \mathcal{F}_i(U)$. Vậy các $s^a$ dán thành đúng một lát cắt $(s_i)_i$. Với ảnh trực tiếp, cả hai vế đều có các lát cắt $\prod_i \mathcal{F}_i(f^{-1}(V))$ trên $V$, với cùng các ánh xạ thu hẹp.
2. Đồng cấu $\bigl( \prod_{i = 1}^{n} \mathcal{F}_i \bigr)_x \to \prod_{i = 1}^{n} (\mathcal{F}_i)_x$ gửi mầm của $(s_i)$ đến họ các mầm của các $s_i$. Nó là toàn ánh: cho trước các mầm của các lát cắt $s_i$ trên các tập $W_i$, ta thu hẹp tất cả chúng lên $W = W_1 \cap \dots \cap W_n$. Nó là đơn ánh: nếu mầm của $s_i$ bằng $0$ với mỗi $i$ thì $s_i = 0$ trên một tập mở $W_i$ nào đó quanh $x$, và mọi $s_i$ bằng $0$ trên tập mở $W_1 \cap \dots \cap W_n$.
3. Cho $s_i(x) = \max(0, \lvert x \rvert - 1/i)$. Khi đó $s_i = 0$ trên $(-1/i, 1/i)$, nên mầm của nó tại $0$ bằng $0$. Nếu mầm của $(s_i)_i$ bằng $0$ thì mọi $s_i$ sẽ bằng $0$ trên cùng một khoảng $(-r, r)$. Nhưng $s_i(r/2) \ne 0$ khi $1/i < r/2$.
:::

::: solution exr:lrs-smooth
1. Tiền bó $C^\infty$ là một bó vành, vì có đạo hàm mọi cấp là một tính chất địa phương. Nếu $h$ có đạo hàm mọi cấp và không có không điểm nào gần $a$ thì $1/h$ cũng vậy. Vậy lập luận của @ex:lrs-continuous dùng được mà không cần thay đổi gì. Các phần tử không khả nghịch của thớ tại $a$ tạo thành hạt nhân của $h_a \mapsto h(a)$, thớ này là một vành địa phương, và trường thặng dư là $\mathbb{R}$.
2. Các phép bao hàm là các đồng cấu vành và giao hoán với các phép thu hẹp. Giá trị của kéo lùi của $h$ tại $x$ là $h(x)$. Vậy kéo lùi của một hàm có giá trị $0$ là một hàm có giá trị $0$, và theo @prop:lrs-vanish, cấu xạ này là một cấu xạ giữa các không gian vành địa phương.
3. Một đẳng cấu, theo chiều nào cũng vậy, sẽ cho một đẳng cấu vành giữa một thớ $\mathcal{C}_{\mathbb{R}, x}$ và một thớ $C^\infty_a$. Trong $\mathcal{C}_{\mathbb{R}, x}$ mỗi mầm là một lập phương, vì căn bậc ba thực của một hàm liên tục là liên tục. Trong $C^\infty_a$, mầm của $t - a$ không phải là một lập phương. Thật vậy, cho $t - a = g(t)^3$ gần $a$, trong đó $g$ có đạo hàm. Khi đó $g(a) = 0$, và đạo hàm của $g^3$ tại $a$ là $3 g(a)^2 g'(a) = 0$. Nhưng đạo hàm của $t - a$ là $1$. Vậy hai vành này không đẳng cấu.
:::

::: solution exr:lrs-local-compose
1. Ta có $\psi(\varphi(\mathfrak{m}_A)) \subseteq \psi(\mathfrak{m}_B) \subseteq \mathfrak{m}_C$.
2. Cho $a \in A$ sao cho $\varphi(a)$ khả nghịch. Khi đó $\psi(\varphi(a))$ khả nghịch, và vì $\psi \circ \varphi$ là địa phương nên $a$ khả nghịch (@lem:lrs-local-hom). Vậy $\varphi$ là địa phương. Để có ví dụ, lấy các phép bao hàm $k \to k[t]_{(t)} \to k(t)$. Hợp thành là một đồng cấu trường, nên nó là địa phương. Phép bao hàm thứ hai không phải là đồng cấu địa phương, vì $t$ không khả nghịch trong $k[t]_{(t)}$ mà khả nghịch trong $k(t)$.
3. Cho $\varphi$ là toàn ánh, và cho $\varphi(a)$ khả nghịch. Có $c \in A$ với $\varphi(a)\varphi(c) = 1$, nên $1 - ac \in \ker \varphi$. Hạt nhân này khác $A$, vì $B \ne 0$, nên nó nằm trong $\mathfrak{m}_A$. Nếu $a \in \mathfrak{m}_A$ thì cũng có $ac \in \mathfrak{m}_A$ và $1 \in \mathfrak{m}_A$, mâu thuẫn. Vậy $a$ khả nghịch.
:::

::: solution exr:lrs-functions
*Phần 1.* Các ánh xạ thu hẹp là phép thu hẹp các hàm. Cho $U = \bigcup_i U_i$, và cho các $h_i \in \mathcal{O}_X(U_i)$ trùng nhau trên các phần giao. Có đúng một hàm $h : U \to k$ với $h|_{U_i} = h_i$, và nó là chính quy theo điều kiện thứ hai của @def:vspc-space. Trên $\varnothing$ có một hàm. Vậy $\mathcal{O}_X$ là một bó vành.

*Quy tắc được xác định.* Cho $\varphi : X \to Y$ là một cấu xạ giữa các không gian với các hàm. Với $h \in \mathcal{O}_Y(V)$, hàm $h \circ \varphi$ là chính quy trên $\varphi^{-1}(V)$. Ánh xạ $h \mapsto h \circ \varphi$ là một đồng cấu vành và là $k$-tuyến tính, và nó giao hoán với các phép thu hẹp. Vậy $(\varphi, \varphi^*)$ là một cấu xạ giữa các không gian vành thuộc loại cần có. Quy tắc là đơn ánh, vì cặp này chứa $\varphi$.

*Quy tắc là toàn ánh.* Cho $(f, f^\flat)$ là một cấu xạ giữa các không gian vành với các đồng cấu $k$-tuyến tính. Cho $h \in \mathcal{O}_Y(V)$ và $x \in f^{-1}(V)$, và đặt $c = f^\flat(h)(x) \in k$. Hàm $g = h - c$ thuộc $\mathcal{O}_Y(V)$. Theo tính tuyến tính, $f^\flat(c) = c \, f^\flat(1) = c$, nên $f^\flat(g) = f^\flat(h) - c$ có giá trị $0$ tại $x$.

Giả sử $g(f(x)) \ne 0$. Theo điều kiện thứ ba của @def:vspc-space, tập $V' = D(g)$ là mở, nó chứa $f(x)$, và $1/g \in \mathcal{O}_Y(V')$. Trên $f^{-1}(V')$ ta có $f^\flat(g) \cdot f^\flat(1/g) = f^\flat(1) = 1$. Tại điểm $x$, điều này nói rằng $0 = 1$ trong $k$, mâu thuẫn. Vậy $g(f(x)) = 0$, và $h(f(x)) = c = f^\flat(h)(x)$.

Điều này đúng với mọi $x \in f^{-1}(V)$, nên $f^\flat(h) = h \circ f$. Nói riêng, $h \circ f$ là chính quy với mỗi $h$ chính quy, nên $f$ là một cấu xạ giữa các không gian với các hàm, và $f^\flat = f^*$. Tính tuyến tính đã được dùng cho hằng $c$, và điều kiện thứ ba cho phần tử khả nghịch $g$.
:::

::: solution exr:lrs-monodromy
*Một nhận xét về các bó hằng.* Cho $I$ là một không gian liên thông và $V$, $V'$ là các không gian vectơ. Một cấu xạ $\underline{V} \to \underline{V'}$ trên $I$ được cho bởi một ánh xạ tuyến tính $V \to V'$. Thật vậy, nó được xác định bởi ánh xạ của nó trên $\Gamma(I, \underline{V}) = V$, vì mỗi lát cắt trên từng mảnh nhỏ là thu hẹp của một hằng.

1. *Hai mảnh.* Cho một khoảng $I$ là hợp của hai khoảng $I_1$ và $I_2$, cả hai mở trong $I$ và có giao là một khoảng khác rỗng. Cho $\mathcal{G}$ là hằng trên cả hai, với các đẳng cấu $\psi_i : \underline{V_i} \to \mathcal{G}|_{I_i}$. Trên $I_1 \cap I_2$, đẳng cấu $\psi_2^{-1} \circ \psi_1$ được cho bởi một song ánh tuyến tính $A : V_1 \to V_2$. Thay $\psi_2$ bằng $\psi_2 \circ A$. Khi đó $\psi_1$ và $\psi_2$ trùng nhau trên $I_1 \cap I_2$, và theo @lem:lrs-glue-maps chúng dán thành một đẳng cấu $\underline{V_1} \to \mathcal{G}$. Vậy $\mathcal{G}$ là hằng trên $I$.

   Bây giờ cho $S$ là tập các $t \in (0, 1]$ mà $\mathcal{G}$ là hằng trên $[0, t)$. Nó khác rỗng, vì $\mathcal{G}$ là hằng gần $0$. Cho $t_0 = \sup S$. Có một khoảng $J$ quanh $t_0$, mở trong $[0, 1]$, mà trên đó $\mathcal{G}$ là hằng. Có một $t \in S$ lớn hơn đầu mút trái của $J$ và thuộc $J$. Theo bước thứ nhất, $\mathcal{G}$ là hằng trên $[0, t) \cup J$. Nếu $t_0 < 1$ thì tập này chứa $[0, t')$ với một $t' > t_0$ nào đó, trái với cách chọn $t_0$. Vậy $t_0 = 1$, và $[0, t) \cup J = [0, 1]$. Với một bó hằng trên một không gian liên thông, một lát cắt toàn cục là một vectơ, và mầm của nó tại $t$ là chính vectơ đó.
2. Theo phần 1, ánh xạ từ $\Gamma([0, 1], \mathcal{G})$ đến mỗi thớ là song ánh, nên $T$ được xác định và là song ánh. Cho $\theta : \underline{V} \to \mathcal{G}$ là đẳng cấu gửi $v \in V$ đến lát cắt toàn cục có mầm $v$ tại $0$. Trên các thớ tại $0$ và $1$, nó là $\theta_0 = \mathrm{id}$ và $\theta_1 = T$.

   Một lát cắt $s \in \mathcal{F}(W)$ cho một lát cắt của $\mathcal{G}$ trên $p^{-1}(W)$ với mầm $s_{p(t)}$ tại $t$. Cho $v : p^{-1}(W) \to V$ là ánh xạ hằng địa phương ứng với nó qua $\theta$. Nếu $o \in W$ thì $s_o = \theta_0(v(0)) = v(0)$ và $s_o = \theta_1(v(1)) = T v(1)$. Vậy $v \in \mathcal{F}_T(W)$, và ta có một cấu xạ $\mathcal{F} \to \mathcal{F}_T$. Quy tắc $\mathcal{F}_T$ là một bó, vì có thể kiểm tra cả hai điều kiện đối với $v$ trên một phủ mở của $W$.

   Ta so sánh các thớ. Với $x = p(t) \ne o$, ánh xạ $p$ là một phép đồng phôi gần $t$. Vậy thớ của $\mathcal{F}_T$ là $V$, và ánh xạ trên các thớ là $\theta_t^{-1}$, một song ánh. Tại $o$, một mầm của $\mathcal{F}_T$ là một cặp $(v(0), v(1))$ với $v(0) = T v(1)$. Vậy $v \mapsto v(0)$ là một song ánh từ thớ đến $V$, và hợp thành $\mathcal{F}_o \to V$ là $s_o \mapsto v(0) = s_o$, ánh xạ đồng nhất. Theo @thm:shv-stalks-iso, cấu xạ này là một đẳng cấu.
3. Cho $\varphi : \mathcal{F}_T \to \mathcal{F}_{T'}$ là một đẳng cấu. Trên $S^1 \setminus \{o\}$, tập mà $p$ đồng nhất với $(0, 1)$, cả hai bó là hằng, nên ở đó $\varphi$ được cho bởi một ma trận khả nghịch $A$. Cho $w \in V$. Cặp $(Tw, w)$ là mầm tại $o$ của một lát cắt $v$ trên một tập nhỏ $W$ quanh $o$. Ảnh $v'$ của nó là $A v$ trên $W \setminus \{o\}$. Cả hai ánh xạ là hằng địa phương trên $p^{-1}(W)$, nên $v' = Av$ cũng đúng tại $0$ và tại $1$. Điều kiện $v'(0) = T' v'(1)$ nói rằng $A T w = T' A w$. Điều này đúng với mọi $w$, nên $T' = A T A^{-1}$. Ngược lại, với một $A$ như vậy, quy tắc $v \mapsto A v$ đưa $\mathcal{F}_T(W)$ đến $\mathcal{F}_{T'}(W)$, và nghịch đảo của nó là $v' \mapsto A^{-1}v'$.
4. Một ánh xạ hằng địa phương trên $[0, 1]$ là hằng. Vậy $\Gamma(S^1, \mathcal{F}_T)$ là không gian các $v \in V$ với $v = T v$, tức là hạt nhân của $T - 1$. Với $V = k$ và $T = 1$ ta được bó hằng và các lát cắt toàn cục $k$. Với $T = -1$ ta được bó xoắn với hệ số trong $k$. Nếu $1 + 1 \ne 0$ thì lát cắt toàn cục duy nhất của nó là $0$, như trong @ex:lrs-twisted.
:::

::: solution exr:lrs-germs-square
1. Cho $f$ liên tục gần $0$ với $f(0) = 0$. Hàm $g = \sqrt[3]{f}$ liên tục, và $g(0) = 0$. Vậy $g$ và $g^2$ có các mầm trong $\mathfrak{m}$, và $f = g \cdot g^2 \in \mathfrak{m}^2$. Bao hàm ngược lại cũng đúng, vì $\mathfrak{m}$ là một iđêan.
2. Giả sử $\mathfrak{m}$ hữu hạn sinh. Căn Jacobson của vành địa phương $\mathcal{C}_{\mathbb{R}, 0}$ là $\mathfrak{m}$, và $\mathfrak{m} \cdot \mathfrak{m} = \mathfrak{m}$ theo phần 1. Theo bổ đề Nakayama (@thm:jrad-nakayama), $\mathfrak{m} = 0$. Nhưng mầm của hàm $x$ thuộc $\mathfrak{m}$, và nó khác $0$.
3. Cho $f(0) = 0$. Với $x$ gần $0$ ta có
$$ f(x) = \int_0^1 \frac{d}{dt} f(tx) \, dt = x \int_0^1 f'(tx) \, dt . $$
Tích phân cuối có đạo hàm mọi cấp theo $x$, vì ta có thể lấy đạo hàm dưới dấu tích phân. Vậy $f \in (x)$, và $\mathfrak{n} = (x)$. Khi đó $\mathfrak{n}^2 = (x^2)$. Nếu $x = x^2 h$ gần $0$ thì $1 = xh(x)$ với mọi $x \ne 0$ đủ nhỏ, và khi $x \to 0$ vế phải tiến đến $0$. Vậy $x \notin \mathfrak{n}^2$. Không gian $\mathfrak{n}/\mathfrak{n}^2$ được sinh bởi lớp của $x$ trên $\mathbb{R}$, vì $xh - x h(0) = x (h - h(0)) \in \mathfrak{n}^2$. Lớp này khác $0$, nên số chiều là $1$.
:::

::: solution exr:lrs-flasque
1. Với $V' \subseteq V \subseteq Y$, ánh xạ $f_\ast\mathcal{F}(V) \to f_\ast\mathcal{F}(V')$ là ánh xạ thu hẹp $\mathcal{F}(f^{-1}(V)) \to \mathcal{F}(f^{-1}(V'))$, nên nó là toàn ánh.
2. Theo @prop:lrs-exact, ta chỉ phải chứng minh rằng $\mathcal{F}(X) \to \mathcal{F}''(X)$ là toàn ánh. Cho $t \in \mathcal{F}''(X)$. Xét các cặp $(U, s)$ với $U$ mở và $s \in \mathcal{F}(U)$ có ảnh $t|_U$. Đặt $(U, s) \le (U', s')$ nếu $U \subseteq U'$ và $s'|_U = s$. Cặp $(\varnothing, 0)$ tồn tại. Với một xích các cặp $(U_a, s_a)$, các lát cắt trùng nhau trên các phần giao, nên chúng dán thành một lát cắt trên $\bigcup_a U_a$ có ảnh $t|_{\bigcup U_a}$. Vậy xích này có một cận trên, và theo bổ đề Zorn (@thm:cho-zorn) có một cặp tối đại $(U, s)$.

   Giả sử $x \in X \setminus U$. Vì $\mathcal{F} \to \mathcal{F}''$ là toàn ánh trên các thớ tại $x$, có một tập mở $W$ quanh $x$ và $r \in \mathcal{F}(W)$ có ảnh $t|_W$. Trên $U \cap W$, lát cắt $s - r$ được gửi đến $0$ trong $\mathcal{F}''$, nên nó là một lát cắt của $\mathcal{F}'$ trên $U \cap W$. Vì $\mathcal{F}'$ là bó nhão nên lát cắt này là thu hẹp của một $q \in \mathcal{F}'(W)$ nào đó. Lát cắt $r + q$ trên $W$ có ảnh $t|_W$, và trên $U \cap W$ nó là $r + (s - r) = s$. Vậy $s$ và $r + q$ dán thành một lát cắt trên $U \cup W$ có ảnh $t|_{U \cup W}$, và $(U, s)$ không tối đại. Mâu thuẫn này chứng tỏ $U = X$.
3. Cho các tập mở $V \subseteq U$ và $t \in \mathcal{F}''(V)$. Thu hẹp của dãy lên $V$ là khớp, và $\mathcal{F}'|_V$ là bó nhão. Theo phần 2 cho không gian $V$, có $s \in \mathcal{F}(V)$ có ảnh $t$. Vì $\mathcal{F}$ là bó nhão nên $s$ là thu hẹp của một $s' \in \mathcal{F}(U)$ nào đó. Ảnh của $s'$ trong $\mathcal{F}''(U)$ thu hẹp thành $t$.
4. Ánh xạ $C(X, \mathbb{C}) \to C(X, \mathbb{C}^\times)$ không phải là toàn ánh với $X = \mathbb{C} \setminus \{0\}$. Vậy theo phần 2, bó $\underline{2 \pi i \mathbb{Z}}$ trên $X$ không phải là bó nhão. Trực tiếp: cho $V$ là hợp của hai đĩa rời nhau trong $X$. Lát cắt trên $V$ bằng $0$ trên một đĩa và bằng $2 \pi i$ trên đĩa kia không mở rộng được lên $X$, vì $X$ liên thông và một hàm hằng địa phương trên đó là hằng.
:::

::: solution exr:lrs-inverse-presheaf
1. Với mỗi $U \subseteq X$ khác rỗng, ảnh $f(U)$ là $Y$, nên $P(U) = \mathcal{G}(Y) = \mathbb{Z}$. Hai điểm của $X$ là hai tập mở rời nhau phủ $X$. Với một bó, $P(X)$ sẽ là tích $\mathbb{Z} \times \mathbb{Z}$ của các giá trị trên các điểm, với hai phép thu hẹp làm các phép chiếu. Nhưng $P(X) = \mathbb{Z}$, và phép thu hẹp lên cả hai điểm là ánh xạ đồng nhất. Vậy cặp $(0, 1)$ không đến từ $P(X)$.
2. Tập $X = Y \setminus \{\eta\}$ là đóng. Các tập mở của nó là $\varnothing$, $\{a\}$, $\{b\}$ và $X$, vì $\{a\} = \{a, \eta\} \cap X$. Các tập mở nhỏ nhất của $Y$ chứa $\{a\}$, $\{b\}$ và $X$ là $\{a, \eta\}$, $\{b, \eta\}$ và $Y$. Cả ba đều liên thông, vì hai tập mở khác rỗng của $Y$ giao nhau tại $\eta$. Vậy $P(\{a\}) = P(\{b\}) = P(X) = \mathbb{Z}$, và như trong phần 1, đây không phải là một bó. Các điểm $a$ và $b$ không có các lân cận mở rời nhau trong $Y$, và $P$ nhận ra điều này, nhưng bó $f^{-1}\mathcal{G} = \underline{\mathbb{Z}}$ trên $X$ thì không.
3. Bây giờ $f(U)$ là tập mở nhỏ nhất chứa $f(U)$, nên $P(U) = \mathcal{G}(f(U))$. Cho $U = \bigcup_i U_i$. Khi đó $f(U) = \bigcup_i f(U_i)$, và $f(U_i \cap U_j) = f(U_i) \cap f(U_j)$, vì $f$ là đơn ánh. Vậy điều kiện bó của $P$ cho phủ này là điều kiện bó của $\mathcal{G}$ cho phủ của $f(U)$ gồm các $f(U_i)$.
4. Các thớ của $P$ và của $f^{-1}\mathcal{G}$ là như nhau, và thớ tại $x$ là $\mathcal{G}_{f(x)}$. Giả sử một phần tử của $P(U)$ được gửi đến $0$ trong $f^{-1}\mathcal{G}(U)$. Nó đến từ một $t \in \mathcal{G}(V)$ nào đó với $V \supseteq f(U)$, và các mầm của nó là $t_{f(x)} = 0$ với mọi $x \in U$. Vậy tập mở $V' = V \setminus \operatorname{supp} t$ chứa $f(U)$, và $t|_{V'} = 0$ theo @prop:lrs-support. Do đó $t$ cho $0$ trong đối giới hạn $P(U)$.
:::

::: solution exr:lrs-tensor
1. Một tiền bó và bó hóa của nó có cùng các thớ (@thm:shv-sheafification). Vậy vế trái là đối giới hạn của các vành $\mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V)$ trên các tập mở $V$ quanh $y$. Cho $D$ là một vành. Theo @thm:tnsm-algebra, một đồng cấu $\mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V) \to D$ cũng chính là một cặp đồng cấu $\mathcal{B}(V) \to D$ và $\mathcal{C}(V) \to D$ trùng nhau trên $\mathcal{A}(V)$. Một đồng cấu từ đối giới hạn đến $D$ là một họ các cặp như vậy với mọi $V$, tương thích với các phép thu hẹp. Đó là một cặp đồng cấu $\mathcal{B}_y \to D$ và $\mathcal{C}_y \to D$ trùng nhau trên $\mathcal{A}_y$, và do đó là một đồng cấu $\mathcal{B}_y \otimes_{\mathcal{A}_y} \mathcal{C}_y \to D$. Vậy hai vành có cùng các đồng cấu đến mọi vành $D$, một cách tự nhiên, và chúng đẳng cấu. Đẳng cấu này gửi mầm của $b \otimes c$ đến $b_y \otimes c_y$.
2. Viết $\mathcal{E} = \mathcal{B} \otimes_{\mathcal{A}} \mathcal{C}$. Các quy tắc $b \mapsto b \otimes 1$ và $c \mapsto 1 \otimes c$ cho các cấu xạ giữa các bó vành $\mathcal{B} \to \mathcal{E}$ và $\mathcal{C} \to \mathcal{E}$ trùng nhau trên $\mathcal{A}$. Áp dụng $f^{-1}$. Ta được các cấu xạ $f^{-1}\mathcal{B} \to f^{-1}\mathcal{E}$ và $f^{-1}\mathcal{C} \to f^{-1}\mathcal{E}$ trùng nhau trên $f^{-1}\mathcal{A}$. Theo @thm:tnsm-algebra, chúng cho với mỗi tập mở $U \subseteq X$ một đồng cấu vành
$$ f^{-1}\mathcal{B}(U) \otimes_{f^{-1}\mathcal{A}(U)} f^{-1}\mathcal{C}(U) \to f^{-1}\mathcal{E}(U) , $$
và các đồng cấu này giao hoán với các phép thu hẹp. Đây là một cấu xạ từ một tiền bó đến một bó, nên nó cho một cấu xạ từ bó hóa $f^{-1}\mathcal{B} \otimes_{f^{-1}\mathcal{A}} f^{-1}\mathcal{C}$ đến $f^{-1}\mathcal{E}$. Theo phần 1 trên $X$ và theo @eq:lrs-pullback-stalk, ánh xạ của nó trên các thớ tại $x$ là
$$ \mathcal{B}_{f(x)} \otimes_{\mathcal{A}_{f(x)}} \mathcal{C}_{f(x)} \to \mathcal{E}_{f(x)} , \qquad b_{f(x)} \otimes c_{f(x)} \mapsto (b \otimes c)_{f(x)} . $$
Đây là nghịch đảo của đẳng cấu trong phần 1 trên $Y$ tại điểm $f(x)$. Vậy cấu xạ này là một đẳng cấu theo @thm:shv-stalks-iso.
:::

::: solution exr:lrs-gelfand
1. Ánh xạ $h \mapsto h(x)$ là một đồng cấu từ $C(X)$ lên trường $\mathbb{R}$ với hạt nhân $\mathfrak{n}_x$. Vậy $\mathfrak{n}_x$ là một iđêan tối đại (@thm:rquo-prime-maximal). Một không gian compact Hausdorff là chuẩn tắc (@thm:sax-compact-normal). Vậy với $x \ne y$ có một hàm liên tục $h$ với $h(x) = 0$ và $h(y) = 1$ (@thm:ury-urysohn), và $\mathfrak{n}_x \ne \mathfrak{n}_y$.

   Cho $I$ là một iđêan không nằm trong $\mathfrak{n}_x$ nào. Với mỗi $x \in X$ có $h_x \in I$ với $h_x(x) \ne 0$, và $h_x$ không có không điểm nào trên một tập mở $W_x$ quanh $x$. Hữu hạn tập $W_{x_1}, \dots, W_{x_n}$ phủ $X$. Hàm $h = h_{x_1}^2 + \dots + h_{x_n}^2$ thuộc $I$, và nó dương tại mỗi điểm. Vậy $1/h$ liên tục, $h$ khả nghịch, và $I = C(X)$. Do đó mỗi iđêan tối đại $M$ nằm trong một $\mathfrak{n}_x$ nào đó, và khi đó $M = \mathfrak{n}_x$.
2. Các tập $X_h$ là mở. Cho $W$ là mở và $x \in W$. Theo bổ đề Urysohn cho các tập đóng $X \setminus W$ và $\{x\}$, có một hàm liên tục $h$ với $h = 0$ trên $X \setminus W$ và $h(x) = 1$. Vậy $x \in X_h \subseteq W$. Do đó các $X_h$ là một cơ sở. Nói theo ngôn ngữ của vành, các điểm là các iđêan tối đại $M$, và $X_h$ là tập các $M$ với $h \notin M$. Vậy vành xác định tập này và tôpô của nó.
3. *Trường các số thực.* Đồng cấu vành duy nhất $\sigma : \mathbb{R} \to \mathbb{R}$ là ánh xạ đồng nhất. Nó là ánh xạ đồng nhất trên $\mathbb{Q}$. Một số $a > 0$ là một bình phương, và $\sigma(a) = \sigma(\sqrt{a})^2 > 0$, vì $\sigma$ là đơn ánh. Vậy $\sigma$ bảo toàn thứ tự. Nếu $\sigma(a) \ne a$ thì một số hữu tỉ nằm giữa chúng cho một mâu thuẫn.

   Cho $\varphi : C(Y) \to C(X)$ là một đồng cấu vành và $x \in X$. Khi đó $\chi(h) = \varphi(h)(x)$ là một đồng cấu vành $C(Y) \to \mathbb{R}$. Trên các hằng, nó là một đồng cấu vành $\mathbb{R} \to \mathbb{R}$, nên ở đó nó là ánh xạ đồng nhất, và $\chi$ là toàn ánh. Hạt nhân của nó là một iđêan tối đại, nên theo phần 1 đó là $\mathfrak{n}_y$ với đúng một $y \in Y$. Đặt $f(x) = y$. Với $h \in C(Y)$, hàm $h - h(y)$ thuộc $\mathfrak{n}_y$, nên $0 = \chi(h - h(y)) = \chi(h) - h(y)$. Điều này nói rằng $\varphi(h)(x) = h(f(x))$, nên $\varphi(h) = h \circ f$.

   Ánh xạ $f$ là liên tục. Thật vậy, với $h \in C(Y)$, tập $f^{-1}(Y_h)$ là tập các $x$ với $\varphi(h)(x) \ne 0$, một tập mở, và các $Y_h$ là một cơ sở theo phần 2. Ánh xạ này là duy nhất, vì các hàm trong $C(Y)$ tách các điểm của $Y$. Nếu $\varphi$ là một đẳng cấu thì $\varphi^{-1}$ đến từ một ánh xạ liên tục $g : Y \to X$. Các hợp thành $g \circ f$ và $f \circ g$ cho các ánh xạ đồng nhất của $C(X)$ và $C(Y)$. Vậy theo tính duy nhất, chúng là các ánh xạ đồng nhất, và $f$ là một phép đồng phôi.
4. Cho $I \subseteq C(\mathbb{R})$ là tập các hàm bằng $0$ bên ngoài một khoảng bị chặn nào đó. Đây là một iđêan, và $1 \notin I$. Theo bổ đề Zorn, nó nằm trong một iđêan tối đại $M$. Với mỗi $x$ có một hàm trong $I$ với $h(x) = 1$, chẳng hạn $h(t) = \max(0, 1 - \lvert t - x \rvert)$. Vậy $M \ne \mathfrak{n}_x$ với mọi $x$.
:::

::: solution exr:lrs-five-points
Có $11$ tập mở. Chương trình tìm được các số chiều sau:

| $W$ | số chiều của $\mathcal{F}(W)$ |
| --- | --- |
| $\varnothing$ | $0$ |
| $\{d\}$, $\{e\}$ | $1$ |
| $\{d, e\}$ | $2$ |
| $U_{a_1}$, $U_{a_2}$, $U_{a_3}$ | $1$ |
| $U_{a_1} \cup U_{a_2}$, $U_{a_1} \cup U_{a_3}$ | $0$ |
| $U_{a_2} \cup U_{a_3}$ | $1$ |
| $X$ | $0$ |

*Bằng tay.* Một tập $W$ không có điểm $a_i$ nào thì không cho phương trình nào, nên số chiều là số điểm của nó. Cho $W$ chứa một số điểm $a_i$. Khi đó $d, e \in W$. Với $a_i \in W$, các phương trình là $s_d = s_{a_i}$ và $s_e = q_i s_{a_i}$. Vậy mọi $s_{a_i}$ bằng $z = s_d$, và $s_e = q_i z$ với mỗi $i$ có $a_i \in W$. Nếu các $q_i$ này đều bằng nhau thì $z$ tự do, và số chiều là $1$. Nếu hai trong chúng khác nhau thì $(q_i - q_j) z = 0$ cho $z = 0$, và số chiều là $0$. Với các nhân tử $1, 2, 2$, đây chính là bảng trên.

Nếu $q_1 = q_2 = q_3 = q$ thì phép nhân với $q^{-1}$ tại $e$ và với $1$ tại các điểm khác là một đẳng cấu từ $\mathcal{F}$ đến $\underline{\mathbb{F}_5}$. Nếu các nhân tử không đều bằng nhau thì $\Gamma(X, \mathcal{F}) = 0$. Một bó hằng có các thớ $1$ chiều trên không gian liên thông $X$ có không gian các lát cắt toàn cục $1$ chiều. Vậy $\mathcal{F}$ đẳng cấu với một bó hằng khi và chỉ khi ba nhân tử bằng nhau.
:::

::: solution exr:lrs-lean-field
Cho $f : K \to R$ là một đồng cấu vành từ một trường đến một vành địa phương, và cho $f(a)$ khả nghịch. Vì $R \ne 0$ nên phần tử $0$ không khả nghịch, do đó $f(a) \ne 0$ và $a \ne 0$. Vậy $a$ là phần tử khả nghịch của trường $K$. Theo @lem:lrs-local-hom, $f$ là địa phương.

Cho $X$ là một không gian vành địa phương và cho $X \to (\{\ast\}, K)$ là một cấu xạ giữa các không gian vành. Trên thớ tại mỗi $x \in X$, nó cho một đồng cấu $K \to \mathcal{O}_{X,x}$ từ một trường đến một vành địa phương. Vậy nó luôn là một cấu xạ giữa các không gian vành địa phương.

```lean
import Mathlib.RingTheory.LocalRing.RingHom.Basic

theorem field_to_local {K R : Type*} [Field K] [CommRing R] [IsLocalRing R] (f : K →+* R) : IsLocalHom f where
  map_nonunit a ha := by
    rcases eq_or_ne a 0 with rfl | h
    · rw [map_zero] at ha
      exact absurd ha not_isUnit_zero
    · exact h.isUnit
```
:::
