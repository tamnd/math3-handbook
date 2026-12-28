---
title: "Tính bó đối ngẫu hóa"
source: content/G14-cohomology-of-schemes/05-serre-duality/07-sdua-computed.md
source_hash: "69980fb2"
translator: agent
reviewed_by: ""
---

## Phức Koszul và đối ngẫu của nó

Công thức $\omega^\circ_X = \mathcal{E}xt^r(\mathcal{O}_X, \omega_P)$ trở nên tường minh khi $X$ được cắt ra bởi một dãy chính quy. Cho $f_1, \dots, f_r$ là các phần tử của một vành $A$ và $B = A/(f_1, \dots, f_r)$. Với $r = 2$, phức Koszul và đối ngẫu của nó với giá trị trong $N$ là
$$ A \xrightarrow{(-f_2, f_1)} A^2 \xrightarrow{(f_1, f_2)} A , \qquad N \xrightarrow{(f_1, f_2)} N^2 \xrightarrow{(-f_2, f_1)} N . $$ {#eq:sdua-koszul-two}
Đối hạt nhân cuối cùng ở bên trái là $B$, và đối hạt nhân cuối cùng ở bên phải là $N/(f_1, f_2)N$ (@fig:sdua-koszul). Vậy $\operatorname{Ext}^2_A(B, N)$ là $N/IN$. Nhưng đẳng cấu này phụ thuộc vào cách chọn $f_1, f_2$. Bổ đề tiếp theo nói rõ sự phụ thuộc đó.

::: figure fig:sdua-koszul {fig=g14-sdua-koszul width=0.95}
Phức Koszul của $f_1, f_2$ với cơ sở $e_1, e_2$ ở giữa, và đối ngẫu của nó với giá trị trong $N$. Hai phức có cùng hình dạng, đọc theo hai chiều ngược nhau. Mỗi đường đi qua phần giữa có một đường ghép đôi với dấu ngược lại.
:::

::: lemma lem:sdua-conormal (Ext và môđun đối pháp) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $A$ là một vành Noether, cho $f_1, \dots, f_r \in A$ có phức Koszul $K(f)$ khớp ở các bậc dương, và cho $I = (f_1, \dots, f_r)$ và $B = A/I$.

1. Môđun $I/I^2$ trên $B$ là tự do với cơ sở $\bar f_1, \dots, \bar f_r$.
2. Với mỗi $A$-môđun $N$ có một đẳng cấu
$$ \operatorname{Ext}^r_A(B, N) \cong \operatorname{Hom}_B\bigl(\Lambda^r(I/I^2), N/IN\bigr) . $$ {#eq:sdua-conormal}
Đẳng cấu này biến lớp của $u : K_r(f) = Ae_{1 \cdots r} \to N$ thành đồng cấu với $\bar f_1 \wedge \cdots \wedge \bar f_r \mapsto u(e_{1 \cdots r})$ modulo $IN$. Nó chỉ phụ thuộc vào $I$, không phụ thuộc vào các phần tử sinh $f_1, \dots, f_r$. Với $i > r$ ta có $\operatorname{Ext}^i_A(B, N) = 0$.
:::

::: proof

1. Các $\bar f_i$ sinh ra $I/I^2$. Giả sử $\sum_i a_if_i \in I^2$. Khi đó $\sum_i a_if_i = \sum_i b_if_i$ với $b_i \in I$. Vậy $(a_i - b_i)_i$ là một chu trình trong $K_1(f)$, và nó là ảnh của một phần tử của $K_2(f)$. Các phần tử của ma trận của $K_2(f) \to K_1(f)$ là $0$ hoặc $\pm f_j$, nên $a_i - b_i \in I$, và $a_i \in I$.
2. Phức $K(f)$ là một giải thức tự do của $B$ có độ dài $r$, nên $\operatorname{Ext}^i_A(B, N)$ là đối đồng điều của $\operatorname{Hom}_A(K(f), N)$. Đối đồng điều này bằng $0$ với $i > r$. Theo @eq:exto-koszul-d, vi phân biến $e_{1 \cdots r}$ thành một tổng các phần tử cơ sở với các hệ số $\pm f_j$. Vậy ảnh của $\operatorname{Hom}(K_{r-1}(f), N)$ trong $\operatorname{Hom}(K_r(f), N) = N$ là $IN$. Cùng với phần 1, điều này cho ta đẳng cấu cần tìm. Bây giờ cho $g_1, \dots, g_r$ là các phần tử sinh khác của $I$ có cùng tính chất, và $g_j = \sum_l c_{jl}f_l$. Ánh xạ $K_1(g) \to K_1(f)$, $e'_j \mapsto \sum_l c_{jl}e_l$, và các lũy thừa ngoài của nó lập thành một cấu xạ giữa các phức $K(g) \to K(f)$ nằm trên ánh xạ đồng nhất của $B$. Ở bậc $r$, cấu xạ này biến $e'_{1 \cdots r}$ thành $\det(c)e_{1 \cdots r}$ (@prop:talg-det-top). Vậy đối với $g$, lớp của $u$ được cho bởi $u'$ với $u'(e'_{1 \cdots r}) = \det(c)u(e_{1 \cdots r})$. Trong $\Lambda^r(I/I^2)$ ta có $\bar g_1 \wedge \cdots \wedge \bar g_r = \det(\bar c)\bar f_1 \wedge \cdots \wedge \bar f_r$. Vậy $u$ và $u'$ xác định cùng một đồng cấu. $\square$
:::

## Giao đầy đủ địa phương

Một lược đồ con đóng $X$ của $P = \mathbb{P}^N_k$ với bó iđêan $\mathcal{I}$ là một **giao đầy đủ địa phương** có đối chiều $r$ nếu với mỗi $x \in X$, iđêan $\mathcal{I}_x \subset \mathcal{O}_{P, x}$ được sinh bởi một dãy chính quy có độ dài $r$.

::: theorem thm:sdua-local-complete-intersection (Bó đối ngẫu hóa của một giao đầy đủ địa phương) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $k$ là một trường, và cho $X$ là một lược đồ con đóng khác rỗng của $P = \mathbb{P}^N_k$, là một giao đầy đủ địa phương có đối chiều $r$, với bó iđêan $\mathcal{I}$. Khi đó $X$ là Cohen-Macaulay, mọi thành phần của nó có số chiều $N - r$, bó $\mathcal{I}/\mathcal{I}^2$ là tự do địa phương hạng $r$ trên $X$, và
$$ \omega^\circ_X \cong \det(\mathcal{I}/\mathcal{I}^2)^\vee \otimes \omega_P|_X . $$ {#eq:sdua-lci}
Nói riêng, $\omega^\circ_X$ là khả nghịch, và tính đối ngẫu đúng trên $X$ ở mọi bậc.
:::

::: proof
Tại một điểm đóng $x$ của $X$, vành $\mathcal{O}_{X, x}$ là thương của một vành địa phương chính quy có số chiều $N$ theo một dãy chính quy có độ dài $r$. Vậy nó là Cohen-Macaulay có số chiều $N - r$ theo @prop:sdua-cm-rules. Như trong chứng minh của @thm:sdua-duality, điều này cho ta hai khẳng định đầu, và do đó cho ta $\omega^\circ_X = \mathcal{E}xt^r(\mathcal{O}_X, \omega_P)$ và tính đối ngẫu ở mọi bậc.

Cho $x \in X$. Có một lân cận mở afin $U = \operatorname{Spec} A$ của $x$ trong $P$ và các phần tử $f_1, \dots, f_r \in \mathcal{I}(U)$ có các mầm lập thành một dãy chính quy sinh ra $\mathcal{I}_x$. Các môđun đồng điều của $K(f)$ là hữu hạn sinh, và ở các bậc dương, các thớ của chúng tại $x$ bằng $0$ theo @thm:exto-koszul-regular. Vậy sau khi thu nhỏ $U$, phức $K(f)$ khớp ở các bậc dương, và $f_1, \dots, f_r$ sinh ra $I = \mathcal{I}(U)$. Đặt $N = \omega_P(U)$. Trên $X \cap U$, bó $\omega^\circ_X$ ứng với $\operatorname{Ext}^r_A(A/I, N)$ theo @prop:sdua-ext-affine. Theo @lem:sdua-conormal, môđun này là $\operatorname{Hom}(\Lambda^r(I/I^2), N/IN)$, và $I/I^2$ là tự do hạng $r$. Đẳng cấu không phụ thuộc vào các $f_i$ và tương thích với các tập mở nhỏ hơn. Vậy các đẳng cấu địa phương dán lại thành @eq:sdua-lci. $\square$
:::

::: example ex:sdua-complete-intersection (Các giao đầy đủ)
Cho $X \subset \mathbb{P}^N_k$ là một giao đầy đủ kiểu $(d_1, \dots, d_r)$, cho bởi các dạng $f_1, \dots, f_r$. Tại mỗi điểm của $X$, các phương trình địa phương lập thành một dãy chính quy, vì số chiều giảm đi $r$. Các lớp của các $f_j$ cho ta $\mathcal{I}/\mathcal{I}^2 \cong \bigoplus_j \mathcal{O}_X(-d_j)$. Vậy
$$ \omega^\circ_X \cong \mathcal{O}_X(d_1 + \cdots + d_r - N - 1) . $$ {#eq:sdua-complete-intersection}
Với $r = 1$, đây là @eq:sdua-hypersurface. Với hai mặt bậc hai trong $\mathbb{P}^3$, công thức cho ta $\omega^\circ_X \cong \mathcal{O}_X$, và tính đối ngẫu cho ta $h^1(\mathcal{O}_X) = h^0(\mathcal{O}_X) = 1$.

Ta tìm lại được kết quả rằng một đường bậc ba xoắn $C$ không là giao đầy đủ (@ex:cpsp-twisted-cubic), lần này không dùng đến bậc. Ở đây $C \cong \mathbb{P}^1$, và trên đó $\mathcal{O}_C(1) = \mathcal{O}(3)$. Nếu $C$ là một giao đầy đủ thì $\omega_C = \mathcal{O}(-2)$ sẽ là một bó $\mathcal{O}(3e)$ nào đó. Nhưng $3$ không là ước của $-2$. Ta đã dùng đẳng thức $\omega^\circ_C = \omega_C$, và đây là kết quả tiếp theo của ta.
:::

::: corollary cor:sdua-smooth (Các lược đồ trơn) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $X$ là một lược đồ con đóng khác rỗng của $P = \mathbb{P}^N_k$, trơn trên $k$ với số chiều tương đối $n$, với bó iđêan $\mathcal{I}$. Khi đó $X$ là một giao đầy đủ địa phương có đối chiều $r = N - n$, dãy
$$ 0 \to \mathcal{I}/\mathcal{I}^2 \to \Omega_P|_X \to \Omega_X \to 0 $$ {#eq:sdua-conormal-sequence}
là khớp, và $\omega^\circ_X \cong \omega_X$. Vậy với mỗi bó tự do địa phương $\mathcal{E}$ hạng hữu hạn và mọi $i$ có một đẳng cấu $H^i(X, \mathcal{E}^\vee \otimes \omega_X) \cong H^{n-i}(X, \mathcal{E})^\vee$.
:::

::: proof
Theo @prop:smo-sheaf-rules, dãy này là khớp, có thể trừ ở đầu bên trái. Các bó $\Omega_P|_X$ và $\Omega_X$ là tự do địa phương với hạng lần lượt là $N$ và $n$ (@prop:smo-locally-free). Vậy hạt nhân $\mathcal{M}$ của $\Omega_P|_X \to \Omega_X$ là tự do địa phương hạng $r$, và $\mathcal{I}/\mathcal{I}^2 \to \mathcal{M}$ là toàn ánh.

Cho $x$ là một điểm đóng của $X$. Chọn $f_1, \dots, f_r \in \mathcal{I}_x$ sao cho $df_1, \dots, df_r$ là một cơ sở của $\mathcal{M}_x$. Gọi $Z$ là lược đồ con đóng $f_1 = \cdots = f_r = 0$ của một lân cận nhỏ của $x$ trong $P$. Vậy $X \subseteq Z$ ở gần $x$. Các $df_i$ độc lập tuyến tính trong thớ thặng dư của $\Omega_P$ tại $x$, vì $\mathcal{M}$ là một hạng tử trực tiếp địa phương. Vậy thớ thặng dư của $\Omega_Z$ tại $x$ có số chiều $N - r = n$. Theo @prop:hsam-parameters-exist, ta có $\dim\mathcal{O}_{Z, x} \geq N - r = n$. Do đó đẳng thức xảy ra trong @thm:smo-regular, và $Z$ trơn tại $x$ với số chiều tương đối $n$. Vậy $\mathcal{O}_{Z, x}$ là một vành chính quy có số chiều $n$, và do đó là một miền nguyên. Vành $\mathcal{O}_{X, x}$ là một vành thương của nó và cũng có số chiều $n$, theo @thm:smo-regular cho $X$. Thương của một miền nguyên theo một iđêan khác $0$ có số chiều nhỏ hơn. Vậy $\mathcal{O}_{X, x} = \mathcal{O}_{Z, x}$ và $\mathcal{I}_x = (f_1, \dots, f_r)$. Theo phần 3 của @prop:sdua-cm-rules, dãy $f_1, \dots, f_r$ là một dãy chính quy. Các vành địa phương tại các điểm khác của $X$ là các địa phương hóa của các vành địa phương tại các điểm đóng, và một dãy chính quy vẫn chính quy sau khi địa phương hóa, miễn là thương khác $0$. Vậy $X$ là một giao đầy đủ địa phương.

Ánh xạ $\mathcal{I}/\mathcal{I}^2 \to \mathcal{M}$ biến cơ sở $\bar f_i$ tại $x$ thành cơ sở $df_i$. Vậy nó là một đẳng cấu, và dãy là khớp. Theo @lem:smo-det, $\omega_P|_X \cong \det(\mathcal{I}/\mathcal{I}^2) \otimes \omega_X$. Cùng với @eq:sdua-lci, điều này cho ta $\omega_X \cong \omega^\circ_X$. Khẳng định cuối cùng là @eq:sdua-serre. $\square$
:::

::: corollary cor:sdua-hodge-symmetry (Tính đối xứng của các số Hodge) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $X$ là một lược đồ xạ ảnh, trơn trên một trường $k$ với số chiều tương đối $n$, và $\Omega^p_X = \Lambda^p\Omega_X$. Với mọi $p, q \in \{0, \dots, n\}$, các không gian $H^q(X, \Omega^p_X)$ và $H^{n-q}(X, \Omega^{n-p}_X)$ đối ngẫu với nhau. Nói riêng, $h^q(\Omega^p_X) = h^{n-q}(\Omega^{n-p}_X)$.
:::

::: proof
Tích $\Omega^p_X \otimes \Omega^{n-p}_X \to \Omega^n_X = \omega_X$ là hoàn hảo. Thật vậy, cho $\eta_1, \dots, \eta_n$ là một cơ sở địa phương của $\Omega_X$, và cho $S$, $T$ là các tập chỉ số với $|S| = p$ và $|T| = n - p$. Khi đó tích $\eta_S \wedge \eta_T$ là $\pm\eta_1 \wedge \cdots \wedge \eta_n$ nếu $T$ là phần bù của $S$, và nó bằng $0$ trong trường hợp ngược lại. Vậy $\Omega^{n-p}_X \cong (\Omega^p_X)^\vee \otimes \omega_X$. Bây giờ ta áp dụng @cor:sdua-smooth cho $\mathcal{E} = \Omega^p_X$. $\square$
:::

Với $\mathbb{P}^n$, đây là một tính đối xứng của bảng trong @thm:cpsp-bott. Với một đường cong trơn $C$, hệ quả này nói rằng $h^1(\mathcal{O}_C) = h^0(\omega_C)$ và $h^1(\omega_C) = h^0(\mathcal{O}_C)$.

## Các cấu xạ hữu hạn

Ta cũng có thể chuyển bó đối ngẫu hóa lên trên theo một cấu xạ hữu hạn. Cách này không cần đến phép nhúng.

::: proposition prop:sdua-finite (Các cấu xạ hữu hạn) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $f : X \to Y$ là một cấu xạ hữu hạn trên $k$ giữa các lược đồ xạ ảnh khác rỗng có cùng số chiều $n$. Gọi $\omega^\circ_X$ là bó mạch lạc trên $X$ với
$$ f_\ast\omega^\circ_X = \mathcal{H}om_Y(f_\ast\mathcal{O}_X, \omega^\circ_Y) $$ {#eq:sdua-finite}
như các môđun trên $f_\ast\mathcal{O}_X$, gọi $e : f_\ast\omega^\circ_X \to \omega^\circ_Y$ là ánh xạ lấy giá trị $\varphi \mapsto \varphi(1)$, và đặt $\operatorname{tr}_X = \operatorname{tr}_Y \circ e_\ast$ trên $H^n(X, \omega^\circ_X) = H^n(Y, f_\ast\omega^\circ_X)$. Khi đó $(\omega^\circ_X, \operatorname{tr}_X)$ là một bó đối ngẫu hóa của $X$.
:::

::: proof
Cho $\operatorname{Spec} A \subseteq Y$ là một tập mở afin và $\operatorname{Spec} B$ là nghịch ảnh của nó, với $B$ hữu hạn trên $A$. Gọi $N$ là $A$-môđun của $\omega^\circ_Y$. Khi đó $B$-môđun $\operatorname{Hom}_A(B, N)$ là hữu hạn sinh trên $A$. Các môđun này tương thích với phép địa phương hóa, nên chúng cho ta bó mạch lạc $\omega^\circ_X$. Với một $B$-môđun $M$, ánh xạ $\operatorname{Hom}_B(M, \operatorname{Hom}_A(B, N)) \to \operatorname{Hom}_A(M, N)$, $\varphi \mapsto (m \mapsto \varphi(m)(1))$, là song ánh: ánh xạ ngược biến $\psi$ thành $m \mapsto (b \mapsto \psi(bm))$. Các song ánh này dán lại với nhau. Vậy với mỗi bó mạch lạc $\mathcal{F}$ trên $X$, ánh xạ
$$ \operatorname{Hom}_X(\mathcal{F}, \omega^\circ_X) \to \operatorname{Hom}_Y(f_\ast\mathcal{F}, \omega^\circ_Y) , \qquad \varphi \mapsto e \circ f_\ast\varphi , $$
là song ánh. Theo @cor:cech-affine-morphism, $H^n(X, \mathcal{F}) = H^n(Y, f_\ast\mathcal{F})$. Phép ghép cặp cho $Y$ và $f_\ast\mathcal{F}$ là $(\varphi, \beta) \mapsto \operatorname{tr}_Y(e_\ast(\varphi_\ast\beta)) = \operatorname{tr}_X(\varphi_\ast\beta)$. Phép ghép cặp này hoàn hảo, nên $(\omega^\circ_X, \operatorname{tr}_X)$ là một bó đối ngẫu hóa. $\square$
:::

::: example ex:sdua-node-cusp (Các dạng trên một đường cong có điểm nút và trên một đường cong có điểm lùi)
Cho $C \subset \mathbb{P}^2_k$ là một trong hai đường bậc ba $y^2 + xy = x^3$ (có điểm nút tại gốc tọa độ $Q$) và $y^2 = x^3$ (có điểm lùi tại $Q$), viết trong mảnh $x_2 = 1$. Theo @eq:sdua-hypersurface, $\omega^\circ_C \cong \mathcal{O}_C$. Vậy có một lát cắt $s$ sinh ra $\omega^\circ_C$ ở khắp nơi. Ta chỉ ra rằng $s$ là một dạng hữu tỉ trên chuẩn hóa, với cực điểm nằm trên $Q$.

Đặt $t = y/x$. Đây là một tọa độ của $\mathbb{P}^1$, và nó cho ta một cấu xạ hữu hạn $\pi : \mathbb{P}^1 \to C$, là một đẳng cấu ở ngoài $Q$: với điểm nút, $x = t^2 + t$, và với điểm lùi, $x = t^2$. Các vành là
$$ k[x, y] = k + (t^2 + t)k[t] = \{a \in k[t] : a(0) = a(-1)\} \qquad \text{và} \qquad k + t^2k[t] = \{a : a'(0) = 0\} . $$
Đặt $c = t^2 + t$ hoặc $c = t^2$. Trong cả hai trường hợp, $\{a \in k[t] : ak[t] \subseteq k[x, y]\} = ck[t]$.

Theo @prop:sdua-finite và tính duy nhất, $\pi_\ast\Omega_{\mathbb{P}^1} = \mathcal{H}om_C(\pi_\ast\mathcal{O}, \omega^\circ_C)$, với ánh xạ lấy giá trị $e$ đến $\omega^\circ_C$. Một đồng cấu $\varphi$ từ $\pi_\ast\mathcal{O}$ đến $\omega^\circ_C \cong \mathcal{O}_C$ là phép nhân với một phần tử của trường hàm $K$, nên $e$ là đơn ánh, và nó là một đẳng cấu ở ngoài $Q$. Tại điểm tổng quát, $e$ đồng nhất $\omega^\circ_C$ với không gian $\Omega_K$ các dạng hữu tỉ trên $\mathbb{P}^1$. Vậy $s$ là một dạng hữu tỉ. Ở ngoài $Q$, dạng này không có không điểm nào và không có cực điểm nào. Ở gần $Q$, ảnh của $e$ gồm các $as$ với $a k[t] \subseteq k[x, y]$, nên $\Omega_{\mathbb{P}^1}$ được sinh bởi $cs$ ở gần các điểm nằm trên $Q$. Sai khác một hằng số, một dạng trên $\mathbb{P}^1$ có đúng các cực điểm này và không có không điểm là
$$ s = \frac{dt}{t(t + 1)} \quad \text{với điểm nút,} \qquad s = \frac{dt}{t^2} \quad \text{với điểm lùi.} $$ {#eq:sdua-node-cusp}
Bây giờ cho $a$ là chính quy tại các điểm nằm trên $Q$. Dạng $as$ có, trong trường hợp điểm nút, các thặng dư $a(0)$ và $-a(-1)$ tại $t = 0$ và $t = -1$, và trong trường hợp điểm lùi, thặng dư $a'(0)$ tại $t = 0$. Vậy thớ của $\omega^\circ_C$ tại $Q$ như sau:

- với điểm nút, đó là các dạng chỉ có thể có cực điểm đơn tại hai điểm nằm trên $Q$ và có các thặng dư đối nhau;
- với điểm lùi, đó là các dạng có cực điểm cấp không quá $2$ tại điểm nằm trên $Q$ và có thặng dư bằng $0$.
:::

Trong cả hai trường hợp, tổng các thặng dư tại các điểm nằm trên $Q$ bằng $0$. Mục tiếp theo giải thích vì sao các thặng dư xuất hiện.

::: check chk:sdua-computed

1. Với những kiểu $(d_1, \dots, d_r)$ nào thì một đường cong giao đầy đủ trong $\mathbb{P}^4_k$ có $\omega^\circ \cong \mathcal{O}$?
2. Cho $X$ là một mặt trơn bậc $4$ trong $\mathbb{P}^3_k$. Tìm $\omega_X$, $h^2(\mathcal{O}_X)$ và $h^1(\mathcal{O}_X)$.
3. Cho $f : \mathbb{P}^1_k \to \mathbb{P}^1_k$, $z \mapsto z^2$. Ta có $f_\ast\mathcal{O} \cong \mathcal{O} \oplus \mathcal{O}(-1)$. Kiểm tra @eq:sdua-finite qua bậc của các hạng tử của $f_\ast\mathcal{O}(-2)$.
:::
