---
title: "Bậc trong không gian xạ ảnh"
source: content/G7-algebraic-varieties/07-bezout-theorem/07-bzt-degree.md
source_hash: "6df15bdb"
translator: agent
reviewed_by: ""
---


## Đa thức Hilbert

Một mặt phẳng tổng quát gặp đường bậc ba xoắn tại $3$ điểm. Đường bậc ba xoắn $C$ là tập các điểm $[s^3 : s^2t : st^2 : t^3]$. Phép thế đưa các dạng bậc $m$ lên toàn bộ các dạng hai biến bậc $3m$, và hạt nhân là $I(C)_m$. Vậy các phần của vành tọa độ thuần nhất của nó có số chiều $1, 4, 7, 10, \dots$, tức là $3m + 1$. Hệ số của $m$ là số điểm trong một mặt phẳng tổng quát. Theo cách này ta định nghĩa bậc của mọi đa tạp xạ ảnh, và chứng minh một phép đếm như @thm:bzt-bezout.

Cho $S = k[x_0, \dots, x_n]$, và cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh khác rỗng, có thể khả quy. Vành tọa độ thuần nhất $S(X) = S/I(X)$ của nó là một vành phân bậc. Số $\dim_k S(X)_m$ đếm các dạng bậc $m$ sai khác những dạng triệt tiêu trên $X$. Theo @thm:hsam-hilbert có đúng một đa thức $P_X \in \mathbb{Q}[m]$ với $\dim_k S(X)_m = P_X(m)$ với mọi $m$ đủ lớn.

::: definition def:bzt-hilbert-polynomial (Đa thức Hilbert)
Đa thức $P_X$ là **đa thức Hilbert của đa tạp xạ ảnh** $X \subseteq \mathbb{P}^n$.
:::

::: lean def:bzt-hilbert-polynomial
:::

::: proposition prop:bzt-hilbert-dimension (Số chiều và hệ số cao nhất) {lean="none: the Lean files define the Hilbert polynomial, but Mathlib has no relation between its degree and the dimension of a projective variety"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh khác rỗng có số chiều $r$. Khi đó $P_X$ có bậc $r$, và hệ số cao nhất của nó là $\delta/r!$ với một số nguyên $\delta \ge 1$.
:::

::: proof
Ta so sánh $S(X)$ với một vành đa thức. Theo @thm:vdim-projection có các dạng tuyến tính $L_0, \dots, L_r$ không có không điểm chung trên $X$, và ánh xạ $[L_0 : \dots : L_r] : X \to \mathbb{P}^r$ là toàn ánh. Cho $T = k[t_0, \dots, t_r]$ tác động lên $S(X)$ qua $t_i \mapsto L_i$.

*Một môđun hữu hạn sinh.* Iđêan $I(X) + (L_0, \dots, L_r)$ không có không điểm trong $\mathbb{P}^n$, vậy nó chứa $S_c$ với một $c$ nào đó (@thm:pvar-nullstellensatz). Do đó $S(X)_m = \sum_i L_iS(X)_{m - 1}$ với $m \ge c$, và các phần có bậc nhỏ hơn $c$ sinh ra $S(X)$ trên $T$. Nếu một dạng $P \in T$ tác động như $0$ thì $P(L_0, \dots, L_r)$ triệt tiêu trên $X$. Vì ánh xạ là toàn ánh, $P$ triệt tiêu trên $\mathbb{P}^r$, vậy $P = 0$. Do đó $T \to S(X)$ là đơn ánh.

*Phép đếm.* Cho $\delta$ là số lớn nhất các phần tử thuần nhất của $S(X)$ độc lập tuyến tính trên $T$. Nó ít nhất là $1$, vì $1$ độc lập tuyến tính. Nó nhiều nhất bằng số phần tử sinh. Cho $u_1, \dots, u_\delta$ là các phần tử như thế, có bậc $a_1, \dots, a_\delta$, và cho $N$ là môđun con tự do với cơ sở này. Với mỗi phần tử thuần nhất $v \in S(X)$ có một dạng $q \ne 0$ trong $T$ với $qv \in N$. Ta áp dụng điều này cho hữu hạn phần tử sinh. Vậy một dạng $q \ne 0$ linh hóa $S(X)/N$, và môđun này hữu hạn sinh trên $T/(q)$. Bây giờ $\dim T_m = \binom{m + r}{r}$, và $\dim (T/(q))_m$ với $m$ đủ lớn là một đa thức bậc nhỏ hơn $r$, hoặc là $0$. Do đó
$$ \dim_k S(X)_m = \sum_{j = 1}^{\delta} \binom{m - a_j + r}{r} + (\text{nhiều nhất một hằng số nhân với } m^{r - 1}) , $$
và hạng tử cao nhất là $\delta m^r/r!$. Với $r = 0$ số hạng cuối là $0$ khi $m$ đủ lớn.
:::

::: definition def:bzt-degree (Bậc)
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh khác rỗng có số chiều $r$. Khi đó **bậc của đa tạp xạ ảnh** $X$ là $\deg X = r!$ nhân với hệ số cao nhất của $P_X$.
:::

::: lean def:bzt-degree
:::

::: example ex:bzt-degrees (Một vài bậc)
1. $\mathbb{P}^n$ có $P(m) = \binom{m + n}{n}$ và bậc $1$.
2. Cho $F$ là một dạng bậc $d$ không có nhân tử bội, $n \ge 1$, và $X = V(F)$. Theo tính phân tích duy nhất $(F)$ là một iđêan căn, vậy $I(X) = (F)$ (@thm:pvar-nullstellensatz), và $P_X(m) = \binom{m + n}{n} - \binom{m - d + n}{n}$ có hạng tử cao nhất $dm^{n - 1}/(n - 1)!$. Vậy $\deg X = d$. Với một đường cong phẳng $P_X(m) = dm - \frac{1}{2}d(d - 3)$.
3. Với $s$ điểm và $m$ đủ lớn có một dạng bậc $m$ khác $0$ tại một điểm và bằng $0$ tại các điểm còn lại: lấy một tích của các dạng tuyến tính. Vậy $P_X = s$, và bậc là số các điểm.
4. Đường bậc ba xoắn $C$ có $P_C(m) = 3m + 1$ và bậc $3$ (@fig:bzt-hilbert).
:::

::: figure fig:bzt-hilbert {fig=g7-bzt-hilbert width=0.6}
Số chiều của các phần bậc $m$ của các vành tọa độ thuần nhất của đường bậc ba xoắn (điểm tô đặc) và của một đường bậc ba phẳng (điểm vẽ rỗng). Các đa thức Hilbert $3m + 1$ và $3m$ có cùng hệ số cao nhất $3$, chính là bậc. Với đường bậc ba phẳng giá trị tại $m = 0$ là $1$ chứ không phải $0$.
:::

## Độ dài

Nếu ta cắt $X$ bằng một siêu mặt thì một thành phần $Z$ của thiết diện có thể được đếm nhiều lần. Số lần đếm là một độ dài, tức là số các thương trong một xích các môđun con với các thương đơn (A6, @def:flen-length). Để tìm nó, ta tách một môđun phân bậc thành các mảnh $S/P$ với các iđêan nguyên tố $P$. Với một môđun phân bậc $M$ cho $M(-a)$ là môđun có các bậc bị dời: $M(-a)_m = M_{m - a}$.

Đây là một trường hợp nhỏ. Trong $\mathbb{P}^3$ với các tọa độ $x, y, z, w$ ta cắt mặt nón $xy = z^2$ bằng mặt phẳng $x = 0$. Vành của thiết diện là $S/(x, z^2)$, và tập không điểm của nó là đường thẳng với iđêan $P = (x, z)$. Lớp của $z$ sinh ra một môđun con đẳng cấu với $(S/P)(-1)$, và thương theo nó là $S/P$. Vậy có hai mảnh, và đường thẳng được đếm hai lần.

::: lemma lem:bzt-filtration (Một xích các môđun con phân bậc) {lean="none: Mathlib has no filtrations of graded modules with quotients (S/P)(-a) by homogeneous prime ideals"}
Cho $I \subset S$ là một iđêan thuần nhất với $Y = V(I) \ne \emptyset$ trong $\mathbb{P}^n$ và $r = \dim Y$. Với một thành phần $Z$ của $Y$ cho $\mu_Z$ là độ dài của địa phương hóa $(S/I)_{I(Z)}$ trên $S_{I(Z)}$.

1. Có các môđun con phân bậc $0 = M_0 \subset M_1 \subset \dots \subset M_l = S/I$ với $M_i/M_{i - 1} \cong (S/P_i)(-a_i)$, trong đó $P_i \supseteq I$ là một iđêan nguyên tố thuần nhất.
2. $I(Z)$ xuất hiện đúng $\mu_Z$ lần trong $P_1, \dots, P_l$, và $1 \le \mu_Z < \infty$.
3. Với $m$ đủ lớn số $\dim_k (S/I)_m$ là một đa thức theo $m$ có bậc $r$ với hệ số cao nhất $\frac{1}{r!}\sum_{\dim Z = r} \mu_Z \deg Z$.
:::

::: proof
*Phần 1.* Cho $M \ne 0$ là một $S$-môđun phân bậc hữu hạn sinh. Trong các linh hóa tử của các phần tử thuần nhất khác không của $M$ chọn một linh hóa tử tối đại, $P = \operatorname{Ann}(u)$. Nó là một iđêan thuần nhất. Nếu $a, b \notin P$ là thuần nhất thì $bu \ne 0$. Ta có $P \subseteq \operatorname{Ann}(bu)$, và theo cách chọn $P$ hai iđêan này bằng nhau. Vậy $abu \ne 0$, và $ab \notin P$. Do đó $P$ là nguyên tố: với $a, b \notin P$ bất kỳ, hãy xét các phần có bậc cao nhất không nằm trong $P$. Môđun con $Su$ là $(S/P)(-a)$, trong đó $a$ là bậc của $u$. Tiếp tục với $M/Su$. Quá trình dừng lại vì $M$ là Noether.

*Phần 2.* Địa phương hóa xích tại $Q = I(Z)$. Cho $P_i \subseteq Q$. Theo @thm:pvar-nullstellensatz $P_i = I(W)$ với $W = V(P_i)$ bất khả quy, và $Z \subseteq W \subseteq Y$. Vì $Z$ là một thành phần, $W = Z$ và $P_i = Q$. Khi đó $(S/P_i)_Q$ là một trường, có độ dài $1$. Nếu $P_i \not\subseteq Q$ thì $(S/P_i)_Q = 0$. Độ dài có tính cộng (A6, @thm:flen-length-additive), vậy $Q$ xuất hiện $\mu_Z$ lần. Vì $I \subseteq Q$, môđun $(S/I)_Q$ khác $0$.

*Phần 3.* $\dim_k(S/I)_m$ là tổng của các số $\dim_k(S/P_i)_{m - a_i}$. Nếu $V(P_i) = \emptyset$ thì số này là $0$ với $m$ đủ lớn. Nếu không thì $P_i = I(W)$ với một $W \subseteq Y$ bất khả quy, và số này là $P_W(m - a_i)$. Theo @prop:bzt-hilbert-dimension nó có bậc $\dim W$. Số chiều $r$ chỉ xuất hiện nếu $W$ là một thành phần $Z$ có số chiều $r$. Khi đó hệ số cao nhất là $\deg Z/r!$, và theo phần 2 điều này xảy ra $\mu_Z$ lần.
:::

Với $I = I(X)$ mọi $\mu_Z$ là $1$, vì trong địa phương hóa tại một iđêan nguyên tố tối tiểu một iđêan căn trở thành iđêan tối đại. Vậy $\deg X$ là tổng các bậc của các thành phần có số chiều cao nhất.

::: definition def:bzt-component-multiplicity (Bội của một thành phần)
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy với $\dim X \ge 1$, và $F$ là một dạng bậc ít nhất $1$ không bằng $0$ trên $X$. Với một thành phần $Z$ của $X \cap V(F)$ cho $i_Z(X, F)$ là độ dài của địa phương hóa của $S/(I(X) + (F))$ tại $I(Z)$.
:::

::: lean def:bzt-component-multiplicity
:::

Theo bổ đề nó là một số hữu hạn $\ge 1$. Để tính nó, chọn một điểm $p \in Z$ và một dạng tuyến tính $L$ với $L(p) \ne 0$. Một dạng $H$ bậc $h$ là $(H/L^h)L^h$, và $H/L^h$ là một hàm ở gần $p$. Vậy
$$ S_{I(p)} \ \text{ là địa phương hóa của } \ \mathcal{O}_{\mathbb{P}^n, p}[L] \ \text{ tại iđêan nguyên tố } \ \mathfrak{m}\mathcal{O}_{\mathbb{P}^n, p}[L] , $$ {#eq:bzt-cone-ring}
trong đó $\mathfrak{m}$ là iđêan tối đại của $\mathcal{O}_{\mathbb{P}^n, p}$. Iđêan này là nguyên tố vì thương theo nó là $k[L]$. Nó không chứa $L$, vậy $L$ trở thành khả nghịch.

Trong mặt phẳng cho $X = V(F_1)$ với $F_1$ bất khả quy, và $Z = \{ p \}$. Trong $S_{I(p)}$ các dạng $F_1$ và $G$ chỉ sai khác các lũy thừa của phần tử khả nghịch $L$ so với các hàm ở gần $p$, và các hàm này sinh ra $(F_1, G)_p$. Vành $\mathcal{O}_p/(F_1, G)_p$ có một xích các iđêan với $i_p(F_1, G)$ thương đẳng cấu với $k$. Vì $\mathcal{O}_p[L]$ tự do trên $\mathcal{O}_p$, mỗi thương đó trở thành $k[L]$ trong $\mathcal{O}_p[L]/(F_1, G)_p$. Không đa thức khác không nào với hệ số trong $k$ nằm trong iđêan nguyên tố. Vậy tất cả chúng trở thành khả nghịch, và mỗi thương trở thành trường $k(L)$, có độ dài $1$. Do đó $i_Z(X, G) = i_p(F_1, G)$, và số mới mở rộng số cũ.

::: theorem thm:bzt-hypersurface (Cắt bằng một siêu mặt) {lean="none: Mathlib has no Hilbert polynomial of a projective variety with its degree, so the degree of a hypersurface section has no statement there"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy có số chiều $r \ge 1$, và cho $F$ là một dạng bậc $e \ge 1$ không bằng $0$ trên $X$. Khi đó mọi thành phần $Z$ của $X \cap V(F)$ có số chiều $r - 1$, và
$$ \sum_Z i_Z(X, F) \deg Z = e \cdot \deg X . $$
:::

::: proof
Theo @thm:vdim-hypersurface thiết diện khác rỗng và mọi thành phần của nó có số chiều $r - 1$. Đặt $I = I(X) + (F)$. Vành $S(X)$ là một miền nguyên, và $F$ khác $0$ trong nó. Vậy với mỗi $m$ dãy
$$ 0 \longrightarrow S(X)_{m - e} \xrightarrow{\ F\ } S(X)_m \longrightarrow (S/I)_m \longrightarrow 0 $$
là khớp, và $\dim_k(S/I)_m = P_X(m) - P_X(m - e)$ với $m$ đủ lớn. Với $P_X = \frac{\deg X}{r!}m^r + \cdots$ hạng tử cao nhất của hiệu là
$$ \frac{\deg X}{r!} \cdot re \cdot m^{r - 1} = \frac{e \deg X}{(r - 1)!}\,m^{r - 1} . $$
Theo phần 3 của @lem:bzt-filtration, cho $I$ và số chiều $r - 1$, hệ số cao nhất là $\frac{1}{(r - 1)!}\sum_Z i_Z(X, F)\deg Z$.
:::

Với một đường cong bất khả quy $X$ trong $\mathbb{P}^2$ đây là @thm:bzt-bezout một lần nữa.

## Cắt xuống còn các điểm

Một tính chất đúng với các dạng tuyến tính *tổng quát* $L_1, \dots, L_r$ nếu nó đúng với mọi điểm $(L_1, \dots, L_r)$ của một tập con mở khác rỗng của không gian afin $W = (k^{n + 1})^r$.

::: proposition prop:bzt-linear-section (Các thiết diện tuyến tính tổng quát) {lean="none: Mathlib has no degree of a projective variety and no general linear sections, so this statement is not there"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy có số chiều $r \ge 1$. Với các dạng tuyến tính tổng quát $L_1, \dots, L_r$ tập $X \cap V(L_1, \dots, L_r)$ gồm đúng $\deg X$ điểm. Điều này đúng trong mọi đặc số.
:::

::: proof
Với $p \in X$ các dạng tuyến tính triệt tiêu tại $p$ tạo thành một không gian $p^\perp$ có số chiều $n$. Cho $p$ trơn trên $X$, và cho $\mathbb{T}_pX$ là không gian tiếp xúc xạ ảnh của @def:tspc-projective, có số chiều $r$. Các dạng tuyến tính triệt tiêu trên $\mathbb{T}_pX$ có đối chiều $r$ trong $p^\perp$.

*Các bộ xấu.* Cho $L_1, \dots, L_r \in p^\perp$. Ta gọi bộ này là xấu tại $p$ nếu $p$ kỳ dị trên $X$, hoặc nếu $p$ trơn và một tổ hợp $\sum c_iL_i$ nào đó với $c \ne 0$ triệt tiêu trên $\mathbb{T}_pX$. Ta chứng tỏ rằng các bộ xấu nằm trong một tập con đóng thực sự của $W$, trong đó $\dim W = (n + 1)r$. Các cặp gồm một điểm kỳ dị $p$ và một bộ trong $(p^\perp)^r$ tạo thành một tập có số chiều nhiều nhất $(r - 1) + nr$. Các bộ ba gồm một điểm trơn $p$, một điểm $[c] \in \mathbb{P}^{r - 1}$ và một bộ trong $(p^\perp)^r$ với $\sum c_iL_i = 0$ trên $\mathbb{T}_pX$ tạo thành một tập có số chiều $r + (r - 1) + (nr - r)$, vì điều kiện cuối là $r$ phương trình tuyến tính độc lập. Với cả hai phép đếm, áp dụng @thm:vdim-fibres cho mỗi thành phần của tập và bao đóng của ảnh của nó dưới phép chiếu lược bỏ bộ các dạng tuyến tính. Thớ tổng quát có số chiều bằng số chiều của thành phần trừ đi số chiều của ảnh. Vậy số chiều của thành phần nhiều nhất bằng số chiều của đáy cộng với số chiều lớn nhất của một thớ. Cả hai số đều nhỏ hơn $(n + 1)r$. Vậy các bao đóng của hai ảnh trong $W$ không phải là toàn bộ $W$.

*Vành địa phương.* Cho bộ nằm ngoài các bao đóng này, và cho $p \in X$ với $L_i(p) = 0$ với mọi $i$. Khi đó $p$ trơn trên $X$. Chọn $M$ với $M(p) \ne 0$ và đặt $l_i = L_i/M$. Một tổ hợp của các $L_i$ triệt tiêu trên không gian tiếp xúc của $X$ tại $p$ trong phần afin $M \ne 0$ cũng triệt tiêu trên bao đóng $\mathbb{T}_pX$ của nó (@lem:tspc-chart). Vậy các vi phân của các $l_i$ tại $p$ độc lập tuyến tính trên không gian tiếp xúc. Do đó $l_1, \dots, l_r$ là các tham số địa phương tại $p$ (@def:tspc-parameters), và với mỗi $i$ vành $\mathcal{O}_{X, p}/(l_1, \dots, l_i)$ là một vành địa phương chính quy có số chiều $r - i$ (A7, @prop:rlr-quotient). Vậy nó là một miền nguyên (A7, @thm:rlr-domain).

*Quy nạp.* Cho $X_i = X \cap V(L_1, \dots, L_i)$. Ta khẳng định rằng $X_i$ có số chiều thuần $r - i$ và các bậc của các thành phần của nó có tổng bằng $\deg X$. Với $i = 0$ không có gì phải chứng minh. Giả sử điều này đúng với $i - 1$, và cho $Z'$ là một thành phần của $X_{i - 1}$. Nó có số chiều $r - i + 1 \ge 1$. Theo @cor:vdim-many-equations mỗi thành phần của $Z' \cap V(L_i, \dots, L_r)$ có số chiều ít nhất $0$, và tập này chứa một điểm $p$. Iđêan $(l_1, \dots, l_{i - 1})$ của $\mathcal{O}_{X, p}$ là nguyên tố, và ở gần $p$ tập không điểm của nó là $X_{i - 1}$. Vậy nó là iđêan của $X_{i - 1}$ tại $p$, và $Z'$ là thành phần duy nhất đi qua $p$. Trong vành thương $\mathcal{O}_{Z', p}$ hàm $l_i$ khác $0$, vì số chiều giảm $1$ khi ta chia theo nó. Vậy $L_i$ không bằng $0$ trên $Z'$, và ta có thể dùng @thm:bzt-hypersurface cho $Z'$ và $L_i$.

Cho $Z$ là một thành phần của $Z' \cap V(L_i)$. Như trước, $Z$ chứa một điểm $p$ của $V(L_1, \dots, L_r)$. Vành $\mathcal{O}_{Z', p}/(l_i) = \mathcal{O}_{X, p}/(l_1, \dots, l_i)$ là một miền nguyên. Theo @eq:bzt-cone-ring địa phương hóa của $S/(I(Z') + (L_i))$ tại $I(p)$ cũng là một miền nguyên. Vậy địa phương hóa của nó tại $I(Z)$ là một trường, và $i_Z(Z', L_i) = 1$. Ngoài ra $Z$ không nằm trong thành phần nào khác của $X_{i - 1}$, vì $p$ chỉ nằm trong $Z'$. Vậy các thành phần của $X_i$ là các thành phần của các tập $Z' \cap V(L_i)$, mỗi thành phần đúng một lần, và các bậc của chúng có tổng bằng $\sum_{Z'} \deg Z' = \deg X$.

Với $i = r$ các thành phần là các điểm, có bậc $1$. Vậy có $\deg X$ điểm.
:::

Đường bậc ba xoắn gặp mặt phẳng $\sum a_ix_i = 0$ tại các điểm với $a_0s^3 + a_1s^2t + a_2st^2 + a_3t^3 = 0$. Đó là ba điểm, trừ khi dạng bậc ba hai biến này có một nhân tử bội.

::: check chk:bzt-degree
1. Một đường cong bất khả quy $X \subset \mathbb{P}^3$ có $P_X(m) = 4m$. Số chiều và bậc của nó là bao nhiêu? Nó có bao nhiêu điểm chung với một mặt phẳng tổng quát?
2. Cho $X \subset \mathbb{P}^3$ là một mặt bậc hai trơn và $H$ là một mặt phẳng cắt nó theo hai đường thẳng. Kiểm tra @thm:bzt-hypersurface với $X$ và $H$.
3. Mặt phẳng $x_0 = x_3$ gặp đường bậc ba xoắn tại bao nhiêu điểm? Vì sao câu trả lời trong đặc số $3$ không mâu thuẫn với @prop:bzt-linear-section?
:::
