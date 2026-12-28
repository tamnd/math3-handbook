---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/solutions.md
source_hash: "3405dbd4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shfc-opening

1. Dạng này là $y$, và bó ở bên trái là $\mathcal{O}(-1)$. Ánh xạ $k \to k$ giữa các lát cắt toàn cục là ánh xạ đồng nhất, nên không thiếu gì cả: mọi giá trị tại một điểm đều là giá trị của một hằng số.
2. Đối với $\mathcal{O}$ và $\mathcal{O}(-1)$, mọi đơn thức $x^ay^b$ trên phần giao đều có $a \geq 0$ hoặc $b \geq 0$, vì hai số mũ âm có tổng nhiều nhất là $-2$. Vậy thương bằng $0$. Đối với $\mathcal{O}(-5)$, các đơn thức với $a, b \leq -1$ và $a + b = -5$ có $a = -1, -2, -3, -4$. Số chiều là $4$.
3. Trên $x \neq 0$, dạng $y^2$ là $t^2$, và $Z$ nằm trong tập mở này. Vậy $\Gamma(Z, \mathcal{O}_Z) = k[t]/(t^2)$, có số chiều $2$. Các hàm trên $X$ là các hằng số, nên các lát cắt $a + bt$ với $b = 0$ đến từ các hàm.
:::

::: answer chk:shfc-modules

1. Bó $\mathcal{O}_X$ là $R \to K$, bó $j_!\mathcal{O}_U$ là $0 \to K$, và bó $j_\ast\mathcal{O}_U$ là $K \to K$, ánh xạ đồng nhất. Chỉ bó cuối cùng là nhão.
2. Theo phần 3 của @prop:shfc-extension-zero, nhóm này là $(i_!\mathcal{O}_V)(U)$. Một lát cắt trên $U$ là một lát cắt của $\mathcal{O}_V$ trên $U \cap V = \varnothing$. Vậy nhóm này bằng $0$.
3. Thứ nhất, phép nhân với $n$ trên $\mathcal{F}$ bằng $0$, và phép nhân này cảm sinh phép nhân với $n$ trên $H^i(X, \mathcal{F})$. Thứ hai, $\mathcal{F}$ là một môđun trên bó vành hằng $\underline{\mathbb{Z}/n}$. Vậy $H^i(X, \mathcal{F})$ là một môđun trên vành các lát cắt toàn cục của bó này theo @thm:shfc-compare, và vành ấy chứa $\mathbb{Z}/n$.
4. Trong chứng minh, ta thác triển một cấu xạ từ môđun con $j_!\mathcal{O}_U$ lên $\mathcal{O}_X$. Ở đây ta dùng việc $\mathcal{I}$ là nội xạ đối với mọi $\mathcal{O}_X$-môđun. Nếu $\mathcal{I}$ chỉ nội xạ trong các bó tựa mạch lạc thì chứng minh không áp dụng được, vì $j_!\mathcal{O}_U$ không nhất thiết là tựa mạch lạc (@exr:shfc-stalks).
:::

::: answer chk:shfc-sequences

1. Với $i > 0$, ánh xạ này là một đẳng cấu, vì hai nhóm $H^i(X, \mathcal{F})$ và $H^{i+1}(X, \mathcal{F})$ ở hai bên đều bằng $0$. Với $i = 0$, ánh xạ này là toàn ánh, vì $H^1(X, \mathcal{F}) = 0$, và hạt nhân của nó là $H^0(X, \mathcal{F})$.
2. Các giá trị là $(\alpha, \alpha + \beta, \alpha - \beta, \beta)$. Với $(0, 0, 0, 1)$, ta phải có $\alpha = 0$, $\beta = 1$ và $\alpha + \beta = 0$. Vậy vectơ này không phải là vectơ giá trị.
3. Bộ lọc là $0 \subset (t^2) \subset (t) \subset \mathcal{O}_X$. Mỗi tầng có số chiều $1$ trên $k$, với các cơ sở $t^2$, $t$ và $1$. Trên $X_0 = \operatorname{Spec} k$, mỗi tầng là bó $\mathcal{O}_{X_0}$.
:::

::: answer chk:shfc-noetherian

1. Gọi $r : A_s \to A_\eta$ là ánh xạ thu hẹp. Bó $\mathcal{C}^0(\mathcal{F})$ là phép chiếu $A_s \times A_\eta \to A_\eta$. Đối hạt nhân của $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$ bằng $0$ tại $\eta$. Tại $s$, đối hạt nhân này là $(A_s \times A_\eta)/\{(a, r(a))\} \cong A_\eta$ qua $(a, b) \mapsto b - r(a)$. Vậy $\mathcal{Z}^1 = (A_\eta \to 0)$ và cả $\mathcal{C}^1(\mathcal{F}) = (A_\eta \to 0)$, và mọi số hạng sau đó bằng $0$. Giải thức dừng ở $\mathcal{C}^0(\mathcal{F})$ khi và chỉ khi $A_\eta = 0$.
2. Phủ của $\mathbb{N}$ bằng các điểm của nó không có phủ con hữu hạn nào. Chứng minh cho mọi phủ bắt đầu với một tập hữu hạn $A_0$, và ở đây không có tập nào như vậy. Tích trên vô hạn tập không giao hoán với đối giới hạn.
3. Các bó con sinh bởi hữu hạn lát cắt tạo thành một hệ lọc với đối giới hạn $\mathcal{F}$. Theo @thm:shfc-colimit, nhóm $H^i(X, \mathcal{F})$ là đối giới hạn của các nhóm $H^i(X, \mathcal{F}') = 0$.
:::

::: answer chk:shfc-vanishing

1. Cho $Z$ là một thành phần bất khả quy. Nếu $Z$ có một tập con đóng khác $\varnothing$ và khác $Z$ thì một thành phần của tập con này cho ta một xích có độ dài $1$. Vậy $\varnothing$ và $Z$ là các tập con đóng duy nhất của $Z$. Hai thành phần khác nhau thì rời nhau, vì giao của chúng đóng trong cả hai. Vậy $X$ là hợp rời của hữu hạn tập mở $Z$, trong đó mỗi điểm chỉ có một lân cận bên trong $Z$ là chính $Z$. Trên mỗi tập đó, $\Gamma$ là hàm tử lấy thớ, và hàm tử này là khớp (@ex:drvf-one-point). Một tổng hữu hạn các hàm tử khớp là khớp.
2. Thớ tại điểm tổng quát là $\mathbb{Z}$, nên $d = 1$. Tập $V$ lớn nhất với $1 \in \mathcal{R}(V)$ là $X \setminus \{0, 1\}$, và $Y = \{0, 1\}$. Tập này không thể lớn hơn, vì các thớ tại $0$ và $1$ là $2\mathbb{Z}$ và $3\mathbb{Z}$. Chứng minh cũng đúng với một $V$ nhỏ hơn.
3. Hạt nhân $\mathcal{R}$ đứng ở bên trái của dãy, nên theo sau $H^i(X, \mathcal{F})$ là $H^{i+1}(X, \mathcal{R})$. Khẳng định là cho mọi bậc lớn hơn $n$, và $i + 1 > n$ nếu $i > n$.
4. Các lát cắt toàn cục của giải thức là $\mathbb{Z} \to \mathbb{Z}^r$, $n \mapsto (n, \dots, n)$. Vậy $H^1 = \mathbb{Z}^r/\mathbb{Z} \cong \mathbb{Z}^{r-1}$.
:::

::: answer chk:shfc-torsors

1. Lấy cùng bó $\mathcal{T}$ với tác động mới $t * f = t - f$. Khi đó $t_j = t_i * (-c_{ij})$.
2. Trên mỗi tập mở khác rỗng, nhóm các lát cắt của $\underline{A}$ là $A$. Cho $U_i$ là các tập khác rỗng của phủ với $t_i \in \mathcal{T}(U_i)$, và cố định một chỉ số $0$. Trên $U_0 \cap U_i \neq \varnothing$, ta có $t_i - t_0 = a_i \in A$. Thay $t_i$ bằng $t_i - a_i$. Bây giờ $t_i = t_0$ trên $U_0 \cap U_i$. Trên $U_i \cap U_j$, hiệu $t_j - t_i$ là một hằng số, và hiệu này bằng $0$ trên $U_0 \cap U_i \cap U_j$, một tập khác rỗng. Vậy các $t_i$ dán lại thành một lát cắt toàn cục.
3. Cho $X = \operatorname{Spec} A$. Các phần tử nâng $u$ và $v$ của một phần tử khả nghịch của $A/I$ và của nghịch đảo của nó thỏa mãn $uv \in 1 + I$, và các phần tử của $1 + I$ đều khả nghịch. Vậy mỗi phần tử khả nghịch đều nâng được, và $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$ là đơn ánh.
4. Kéo lùi dãy này dọc theo $\mathcal{O} \to \mathcal{O}_Z$, $1 \mapsto (1, 0)$. Bó $\mathcal{E}$ có các lát cắt là $(g, a) \in \mathcal{O}(V)^2$ với $g(0) = a(0)$ nếu $0 \in V$ và $g(\infty) = 0$ nếu $\infty \in V$. Ánh xạ đến $\mathcal{O}$ là $(g, a) \mapsto a$, và $h \in \mathcal{O}(-2)(V)$ được biến thành $(xyh, 0)$. Cấu xạ $(g, a) \mapsto g$ đến số hạng ở giữa của @eq:shfc-two-points nằm trên $1 \mapsto (1, 0)$. Vậy lớp là $\delta((1, 0))$.
:::

::: answer chk:shfc-direct-images

1. Bó $\mathcal{F}$ là một nhóm $A$. Khi đó $j_\ast\mathcal{F}$ là ánh xạ đồng nhất $A \to A$. Thớ của $R^ij_\ast\mathcal{F}$ tại $s$ là $H^i(\{\eta\}, A) = 0$ với $i > 0$, và thớ tại $\eta$ là cùng nhóm này. Vậy $R^ij_\ast\mathcal{F} = 0$ với $i > 0$.
2. Cho $\mathcal{F} \to \mathcal{G}^\bullet$ là một giải thức gồm các môđun nhão. Phức $f_\ast\mathcal{G}^\bullet$ là một giải thức của $f_\ast\mathcal{F}$, vì các bó đối đồng điều khác của nó là các $R^if_\ast\mathcal{F} = 0$. Các số hạng của nó là nhão. Vậy $R^ig_\ast(f_\ast\mathcal{F})$ là đối đồng điều của $g_\ast f_\ast\mathcal{G}^\bullet = (gf)_\ast\mathcal{G}^\bullet$, và đó là $R^i(gf)_\ast\mathcal{F}$.
3. Một tập mở khác rỗng $W$ của $X$ chứa nhiều nhất một điểm không thuộc $U$. Vậy $H^1(W, j_!\underline{\mathbb{Z}}_U)$ là đối hạt nhân của $\mathbb{Z} \to \mathbb{Z}$ hoặc của $\mathbb{Z} \to 0$, và bằng $0$. Do đó cả hai nhóm đều bằng $0$.
:::

## Bài tập

::: solution exr:shfc-double-points
Trên $x \neq 0$ với $t = y/x$, phương trình là $t^2 = 0$, và trên $y \neq 0$ với $u = x/y$, phương trình là $u^2 = 0$. Vậy $\Gamma(Z, \mathcal{O}_Z) = k[t]/(t^2) \times k[u]/(u^2)$ có số chiều $4$. Một dạng bậc $d < 4$ bằng $0$ trên $Z$ thì chia hết cho $x^2y^2$, nên bằng $0$. Các dạng bậc $d$ có số chiều $d + 1$, và chúng thiếu $3 - d$ chiều: $3$, $2$, $1$ và $0$.

Viết một lát cắt dưới dạng $(a + bt, a' + b'u)$. Một hằng số $c$ cho ta $(c, c)$, nên với $d = 0$, các điều kiện là $b = 0$, $b' = 0$ và $a = a'$. Với $d = 1$, các cơ sở là $x$ và $y$. Một dạng $\alpha x + \beta y$ là $\alpha + \beta t$ trong cơ sở $x$ trên tập mở thứ nhất, và là $\alpha u + \beta$ trong cơ sở $y$ trên tập mở thứ hai. Vậy với $d = 1$, các điều kiện là $a = b'$ và $b = a'$. Có $3$ và $2$ điều kiện, đúng như phép đếm.
:::

::: solution exr:shfc-stalks
Các thớ tại gốc tọa độ là $0$, $k[t]_{(t)}$ và $K = k(t)$. Đối với thớ cuối cùng, cho $V$ là một tập mở quanh gốc tọa độ. Khi đó $(j_\ast\mathcal{O}_U)(V) = \mathcal{O}(V \setminus \{0\})$, và mỗi hàm hữu tỉ đều chính quy trên $V \setminus \{0\}$ với một $V$ nhỏ.

Các lát cắt toàn cục là $0$, $k[t]$ và $k[t, t^{-1}]$. Đối với bó thứ nhất: một lát cắt là một hàm $f \in k[t, t^{-1}]$ có giá trong $U$ là tập đóng trong $X$. Nếu $f \neq 0$ thì mầm của nó khác không tại mọi điểm của $U$, vì $U$ là nguyên. Vậy giá của nó là $U$, một tập không đóng trong $X$.

Bó $\mathcal{O}_X$ là tựa mạch lạc, và $j_\ast\mathcal{O}_U$ cũng vậy theo @thm:qcoh-direct-image, vì $U$ và $X$ là afin. Bó $j_!\mathcal{O}_U$ khác $0$ nhưng không có lát cắt toàn cục nào ngoài $0$. Trên một lược đồ afin, một bó tựa mạch lạc có tính chất này thì bằng $0$ (@thm:qcoh-affine). Vậy bó này không tựa mạch lạc.
:::

::: solution exr:shfc-flasque
Các bó $\underline{\mathbb{Z}}$ và $\underline{K}$ là các bó hằng trên một không gian bất khả quy, nên chúng là nhão. Bó $\mathcal{O}_X$ không nhão, vì $t^{-1} \in \mathcal{O}_X(U)$ không phải là thu hẹp của một đa thức. Bó $j_!\underline{\mathbb{Z}}_U$ cũng không nhão. Nhóm các lát cắt của nó trên $U$ là $\mathbb{Z}$, còn các lát cắt toàn cục của nó là các số nguyên $n$ có giá trị $0$ tại gốc tọa độ, nên chúng bằng $0$.

Dãy $0 \to j_!\underline{\mathbb{Z}}_U \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_{\{0\}} \to 0$ là một giải thức nhão. Các lát cắt toàn cục của nó là ánh xạ đồng nhất $\mathbb{Z} \to \mathbb{Z}$. Vậy $H^i(X, j_!\underline{\mathbb{Z}}_U) = 0$ với mọi $i \geq 0$.
:::

::: solution exr:shfc-skyscraper
Nhóm các lát cắt của $x_\ast A$ trên $V$ là $A$ hoặc $0$. Ánh xạ thu hẹp từ $X$ lên $V$ là ánh xạ đồng nhất của $A$ hoặc ánh xạ $A \to 0$. Vậy $x_\ast A$ là nhão, $H^0(X, x_\ast A) = A$, và $H^i(X, x_\ast A) = 0$ với $i > 0$. Điểm tổng quát nằm trong mọi tập mở khác rỗng của $\mathbb{P}^1_k$. Vậy $x_\ast A$ có nhóm các lát cắt là $A$ trên mỗi tập đó, và nó là bó hằng $\underline{A}$.
:::

::: solution exr:shfc-restriction
Theo phần 2 của @exr:shfc-adjoint, hàm tử $\mathcal{F} \mapsto \operatorname{Hom}_{\mathcal{O}_U}(\mathcal{F}, \mathcal{I}|_U)$ đẳng cấu với $\mathcal{F} \mapsto \operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{F}, \mathcal{I})$. Đây là hợp thành của hàm tử khớp $j_!$ và hàm tử khớp $\operatorname{Hom}_{\mathcal{O}_X}(-, \mathcal{I})$. Vậy nó là khớp, và $\mathcal{I}|_U$ là nội xạ.
:::

::: solution exr:shfc-connecting
Đặt $\mathcal{L}_1 = j_!(\mathbb{F}_2)_U$ và $\mathcal{L}_2 = i_\ast(\mathbb{F}_2)_Y$. Như trong @ex:shfc-sharp, với $\mathbb{F}_2$ thay cho $\mathbb{Z}$, số chiều của $H^0$ và của $H^1$ là $0$ và $1$ đối với $\mathcal{L}_1$. Chúng là $2$ và $0$ đối với $\mathcal{L}_2$. Cận của bổ đề là $2$ cho $H^0$ và $1$ cho $H^1$.

Tổng $\mathcal{L}_1 \oplus \mathcal{L}_2$ có cấu xạ nối bằng $0$, và các số chiều $2$ và $1$ của nó đạt đến cận. Bó hằng $\underline{\mathbb{F}_2}$ có cùng các tầng này. Cấu xạ nối của nó, $\mathbb{F}_2^2 \to H^1(X, \mathcal{L}_1) = \mathbb{F}_2^2/\mathbb{F}_2$, là ánh xạ thương, và khác $0$. Các số chiều của $\underline{\mathbb{F}_2}$ là $1$ và $0$. Cấu xạ nối có hạng $1$ đã khử một chiều ở mỗi bậc trong hai bậc này.
:::

::: solution exr:shfc-adjoint

1. Các thớ của $j_!\mathcal{F}$ là các thớ của $\mathcal{F}$ trên $U$ và là $0$ bên ngoài $U$. Một dãy các bó là khớp khi các thớ của nó tạo thành các dãy khớp. Vậy $j_!$ là khớp.
2. Một cấu xạ từ bó hóa của $P$ đến bó $\mathcal{G}$ là một cấu xạ tiền bó $P \to \mathcal{G}$. Với $V \not\subseteq U$, đó là $0 \to \mathcal{G}(V)$, và không có gì để chọn và cũng không có điều kiện nào. Với $V \subseteq U$, đó là một họ các ánh xạ tuyến tính $\mathcal{F}(V) \to \mathcal{G}(V)$ giao hoán với các ánh xạ thu hẹp. Đây là một cấu xạ $\mathcal{F} \to \mathcal{G}|_U$. Song ánh này là phép thu hẹp các cấu xạ lên $U$, nên có tính tự nhiên.
3. Các nhóm $\operatorname{Ext}^i_{\mathcal{O}_X}(j_!\mathcal{O}_U, -)$ là các hàm tử dẫn xuất của $\mathcal{G} \mapsto \operatorname{Hom}(j_!\mathcal{O}_U, \mathcal{G}) = \Gamma(U, \mathcal{G}|_U)$. Phép thu hẹp lên $U$ là khớp, và biến các môđun nội xạ thành các môđun nội xạ (@exr:shfc-restriction). Theo @prop:drvf-exact-composite, các hàm tử dẫn xuất là $H^i(U, \mathcal{G}|_U)$.
:::

::: solution exr:shfc-disjoint
Cho $\mathcal{F} \to \mathcal{G}^\bullet$ là một giải thức nhão. Các thu hẹp $\mathcal{G}^n|_{X_a}$ là nhão, và chúng tạo thành một giải thức của $\mathcal{F}|_{X_a}$. Điều kiện bó đối với phủ gồm các tập rời nhau $X_a$ cho ta $\mathcal{G}^n(X) = \prod_a \mathcal{G}^n(X_a)$. Một tích các dãy khớp của các nhóm là khớp, nên việc lấy đối đồng điều giao hoán với tích. Do đó $H^i(X, \mathcal{F}) = \prod_a H^i(\mathcal{G}^\bullet(X_a)) = \prod_a H^i(X_a, \mathcal{F})$.
:::

::: solution exr:shfc-direct-sum
Cho $X$ là hợp rời của các bản sao $X_n$ của không gian gồm bốn điểm, với $n \in \mathbb{N}$. Mỗi $X_n$ vừa mở vừa đóng. Cho $\mathcal{F}_n$ là $\underline{\mathbb{Z}}$ trên $X_n$ và là $0$ trên các bản sao khác. Theo @exr:shfc-disjoint, ta có $H^1(X, \mathcal{F}_n) = H^1(X_n, \mathbb{Z}) = \mathbb{Z}$.

Bó $\bigoplus_n \mathcal{F}_n$ là $\underline{\mathbb{Z}}$ trên mỗi $X_n$. Vậy nó là bó hằng trên $X$, và $H^1(X, \bigoplus_n \mathcal{F}_n) = \prod_n \mathbb{Z}$. Ánh xạ này là phép bao hàm của $\bigoplus_n \mathbb{Z}$ trong $\prod_n \mathbb{Z}$. Họ $(1, 1, 1, \dots)$ không thuộc ảnh của nó. Không gian $X$ không tựa compact, nên không phải là Noether, và @thm:shfc-colimit không áp dụng được.
:::

::: solution exr:shfc-constant

1. Cho các thành phần $Z_1, \dots, Z_r$ đôi một rời nhau. Chỉ có hữu hạn thành phần, nên mỗi $Z_a$ là mở. Với $U \subseteq X$ là mở, $\underline{\mathbb{Z}}(U)$ là tích của các nhóm $\underline{\mathbb{Z}}(U \cap Z_a)$, mỗi nhóm là $\mathbb{Z}$ hoặc $0$. Ánh xạ thu hẹp từ $X$ là toàn ánh trong mỗi nhân tử, nên $\underline{\mathbb{Z}}$ là nhão.

   Bây giờ cho $P \in Z_1 \cap Z_2$. Các tập $U_1 = X \setminus \bigcup_{a \neq 1} Z_a$ và $U_2 = X \setminus \bigcup_{a \neq 2} Z_a$ là mở và khác rỗng. Chúng lần lượt nằm trong $Z_1$ và trong $Z_2$, và $U_1 \cap U_2 = \varnothing$. Cho $s$ bằng $0$ trên $U_1$ và bằng $1$ trên $U_2$. Một thác triển của $s$ lên $X$ sẽ là hằng trên các tập liên thông $Z_1$ và $Z_2$, với các giá trị $0$ và $1$. Tại $P$, điều này không thể xảy ra. Vậy $\underline{\mathbb{Z}}$ không nhão.
2. Cho $X = Z_1 \cup Z_2$ và $Z_1 \cap Z_2 = \{P\}$. Các nhóm $H^i$ của $Z_1$, $Z_2$ và $\{P\}$ bằng $0$ với $i > 0$. Dãy của @prop:drvf-mayer-vietoris-closed cho ta $H^i(X, \mathbb{Z}) = 0$ với $i \geq 2$, và $H^1(X, \mathbb{Z})$ là đối hạt nhân của $\mathbb{Z}^2 \to \mathbb{Z}$, $(a, b) \mapsto a - b$. Ánh xạ này là toàn ánh, nên $H^1(X, \mathbb{Z}) = 0$. Theo phần 1, bó này không nhão nếu $Z_1$ và $Z_2$ là hai thành phần khác nhau.
:::

::: solution exr:shfc-baer

1. Viết $[t, t']$ cho lớp của một cặp và đặt $[t, t'] + f = [t + f, t'] = [t, t' + f]$. Cho $V$ là một tập mở mà trên đó $\mathcal{T}$ và $\mathcal{T}'$ có các lát cắt $t$ và $t'$. Mọi lát cắt trên $V$ đều có dạng $[t + g, t' + g'] = [t, t'] + (g + g')$ một cách địa phương. Nếu $[t, t'] + f = [t, t']$ thì $(t + f, t') = (t + h, t' - h)$ với một $h$ nào đó. Vậy $h = 0$ và $f = 0$. Do đó, một cách địa phương, hiệu của hai lát cắt tồn tại và là duy nhất, và nhờ phép dán, điều này đúng trên mọi tập mở. Điều kiện 2 được thỏa mãn trên một phủ chung.

   Cho $t_i$ và $t'_i$ là các lát cắt trên một phủ chung $(U_i)$ với các đối chu trình $c$ và $c'$. Khi đó $[t_j, t'_j] = [t_i + c_{ij}, t'_i + c'_{ij}] = [t_i, t'_i] + c_{ij} + c'_{ij}$. Theo phần 2 của @thm:shfc-torsors, lớp này là tổng của hai lớp.
2. Gọi $\mathcal{E}$ và $\mathcal{E}'$ là các số hạng ở giữa, với các torsor $\mathcal{T}$ và $\mathcal{T}'$ gồm các lát cắt của chúng nằm trên $1$. Trong tổng Baer, các lát cắt nằm trên $1$ là, một cách địa phương, các lớp của những cặp $(e, e') \in \mathcal{T} \times \mathcal{T}'$ modulo $(e, e') \sim (e + f, e' - f)$. Đây là $\mathcal{T} + \mathcal{T}'$. Bó các lát cắt nằm trên $1$ của một mở rộng $\xi$ là torsor các lát cắt nâng của $1$, nên lớp của nó là $\delta_\xi(1)$ theo @thm:shfc-torsors. Bây giờ phần 1 cho ta công thức.
:::

::: solution exr:shfc-two-components

1. Theo @exr:shfc-disjoint, ta có $H^i(C, \mathbb{Z}) = H^i(C_1, \mathbb{Z}) \oplus H^i(C_2, \mathbb{Z})$. Nhóm này là $\mathbb{Z}^2$ với $i = 0$ và là $0$ với $i > 0$, vì $C_1$ và $C_2$ là bất khả quy. Đối với một ánh xạ đến một điểm, $R^q$ là $H^q(C, -)$, và một điểm không có đối đồng điều bậc cao. Vậy cả năm nhóm của góc thấp đều bằng $0$.
2. Ánh xạ $f$ là một phép nhúng đóng của các không gian trên mỗi $C_a$. Một tập $f^{-1}(V)$ là hợp rời của các tập $C_a \cap V$, nên $R^qf_\ast$ là tổng của các ảnh trực tiếp bậc cao của hai phép bao hàm. Theo @prop:shfc-direct-image, chúng bằng $0$ với $q > 0$. Theo @cor:shfc-leray, ta có $H^1(X, f_\ast\underline{\mathbb{Z}}) = H^1(C, \mathbb{Z}) = 0$, và cả năm nhóm lại bằng $0$.

   Thớ của $f_\ast\underline{\mathbb{Z}}$ là $\mathbb{Z}^2$ tại $P$ và $Q$ và là $\mathbb{Z}$ tại các điểm khác. Vậy $\mathcal{Q}$ là tổng của hai bó chọc trời $\mathbb{Z}$ tại $P$ và $Q$, trong đó ta dùng hiệu $b - a$ của hai giá trị. Các lát cắt toàn cục và các nhóm thứ nhất là
$$ 0 \to \mathbb{Z} \to \mathbb{Z}^2 \xrightarrow{\ (a, b) \mapsto (b - a,\ b - a)\ } \mathbb{Z}^2 \to H^1(X, \mathbb{Z}) \to 0 . $$
   Vậy $H^1(X, \mathbb{Z}) = \mathbb{Z}$.
:::

::: solution exr:shfc-affine-picard

1. Trên một lược đồ afin, một bó khả nghịch là $\widetilde{P}$ với một môđun khả nghịch $P$, tức là một môđun tự do địa phương hạng $1$ (@thm:qcoh-affine, @prop:lbd-inverse).

   *Đơn ánh.* Cho $P/IP \cong A/I$, và cho $e \in P$ là một phần tử nâng của một phần tử sinh. Khi đó $P = Ae + IP$. Ta thay đẳng thức này vào chính nó và được $P = Ae + I(Ae + IP) = Ae$, vì $I^2 = 0$. Vậy $A \to P$, $a \mapsto ae$, là toàn ánh. Trong địa phương hóa tại một iđêan nguyên tố, $P$ là tự do hạng $1$, và ánh xạ này là phép nhân với một phần tử sinh ra $A_{\mathfrak{p}}$, tức là với một phần tử khả nghịch. Do đó $A \cong P$. Ánh xạ giữa các nhóm Picard là một đồng cấu, nên nó là đơn ánh.

   *Toàn ánh.* Cho $\bar{P}$ là một môđun khả nghịch trên $\bar{A} = A/I$. Môđun này trình bày hữu hạn và tự do địa phương, nên là xạ ảnh (@prop:flt-projective). Theo @thm:proj-idempotent, đó là ảnh $\bar{A}^n\bar{e}$ của một ma trận lũy đẳng $\bar{e} \in M_n(\bar{A})$. Các ma trận có các phần tử thuộc $I$ tạo thành một iđêan của $M_n(A)$ có bình phương bằng $0$. Theo @thm:jrad-lifting-idempotents, có một lũy đẳng $e \in M_n(A)$ nằm trên $\bar{e}$. Đặt $P = A^ne$. Môđun này hữu hạn sinh và xạ ảnh, và $P/IP = \bar{P}$. Mỗi iđêan nguyên tố $\mathfrak{p}$ của $A$ đều chứa $I$. Môđun $P_{\mathfrak{p}}$ là tự do có hạng $r$ nào đó (@prop:jrad-local-free), và modulo $I$, môđun này có hạng $1$ trên một vành khác không. Vậy $r = 1$. Theo @prop:flt-projective, $P$ là tự do địa phương, và hạng của nó bằng $1$ ở mọi nơi. Vậy $\widetilde{P}$ là khả nghịch, và thu hẹp của nó là bó đã cho.
2. Đặt $B = R \oplus M$ với $(r, m)(r', m') = (rr', rm' + r'm)$, và đặt $I = M$. Khi đó $I^2 = 0$ và $B/I = R$. Trong @eq:shfc-thickening-picard cho $X = \operatorname{Spec} B$, bó iđêan $\mathcal{I}$ là $\widetilde{M}$ trên không gian $\operatorname{Spec} R$. Một phần tử khả nghịch $r$ của $R$ nâng được thành phần tử khả nghịch $(r, 0)$, nên $H^1(X, \mathcal{I}) \to \operatorname{Pic} B$ là đơn ánh. Ảnh của ánh xạ này là hạt nhân của $\operatorname{Pic} B \to \operatorname{Pic} R$, và hạt nhân ấy bằng $0$ theo phần 1. Vậy $H^1(\operatorname{Spec} R, \widetilde{M}) = 0$.
:::

::: solution exr:shfc-four-points

1. Thớ tại một điểm $x$ là nhóm các lát cắt trên tập mở nhỏ nhất quanh $x$. Các tập mở của $a$ và $b$ là các tập một điểm, còn các tập mở của $c$ và $d$ chứa $a$ và $b$. Vậy các ánh xạ thu hẹp là bốn ma trận này, và không có điều kiện nào đối với chúng vì không có ba điểm nào tạo thành một xích. Các tập $U_c$ và $U_d$ phủ $X$, chúng không có đối đồng điều ở các bậc dương, và $U_c \cap U_d = \{a, b\}$ là rời rạc. Theo @thm:drvf-mayer-vietoris, $H^0$ và $H^1$ là hạt nhân và đối hạt nhân của
$$ F_c \oplus F_d \to F_a \oplus F_b , \qquad (u, v) \mapsto (r_{ca}u - r_{da}v,\ r_{cb}u - r_{db}v) , $$
   và $H^i = 0$ với $i \geq 2$. Hiệu số chiều giữa hạt nhân và đối hạt nhân của một ma trận chính là hiệu trong phát biểu.
2. Cho $m$ không gian trong các không gian $F_c$, $F_d$ và $l$ không gian trong các không gian $F_a$, $F_b$ là $\mathbb{F}_2$. Có $\binom{2}{m}\binom{2}{l}$ cách chọn và $2^{ml}$ họ ánh xạ. Tổng là $4 + 18 + 25 = 47$, ứng với $m = 0$, $1$, $2$. Chương trình không dùng dãy Mayer-Vietoris. Nó lấy bước thứ nhất $0 \to \mathcal{F} \to \mathcal{C}^0(\mathcal{F}) \to \mathcal{Z}^1 \to 0$ của giải thức Godement. Khi đó $H^i(X, \mathcal{F}) = H^{i-1}(X, \mathcal{Z}^1)$ với $i \geq 2$, và $H^1(X, \mathcal{F})$ là đối hạt nhân của ánh xạ giữa các lát cắt toàn cục.

```go file=examples/G14/finitespace/finitespace.go region=cohomology
h := make([]int, top+1)
h[0] = s.Sections()
if top == 0 {
    return h
}
next := s.Next()
stalks := 0 // the dimension of the sections of C^0(F), the product of all stalks
for _, d := range s.Dim {
    stalks += d
}
shifted := next.Cohomology(top - 1)
h[1] = h[0] - stalks + shifted[0]
copy(h[2:], shifted[1:])
return h
```

   Thớ của $\mathcal{Z}^1$ tại $x$ là tích của các $F_y$ trên các điểm $y \neq x$ trong $U_x$, qua $(v_y) \mapsto (v_y - r_{xy}v_x)$. Kết quả đếm là:

| $\dim H^0$ | $\dim H^1 = 0$ | $\dim H^1 = 1$ | $\dim H^1 = 2$ |
| --- | --- | --- | --- |
| $0$ | $11$ | $8$ | $1$ |
| $1$ | $8$ | $13$ | $2$ |
| $2$ | $1$ | $2$ | $1$ |

   Tổng các số trong bảng là $47$. Tính bằng tay: để $\dim H^1 = 2$, phải có $F_a = F_b = \mathbb{F}_2$ và mọi ánh xạ bằng $0$. Khi đó các không gian $F_c$ và $F_d$ là tùy ý, và ta được $1$, $2$ và $1$ bó với $\dim H^0 = 0$, $1$ và $2$. Đây là cột cuối cùng.
:::

::: solution exr:shfc-products

1. Ánh xạ thu hẹp $\prod_a \mathcal{F}_a(X) \to \prod_a \mathcal{F}_a(U)$ là một tích các toàn ánh, nên là toàn ánh.
2. Nhúng mỗi $\mathcal{F}_a$ vào một bó nhão $\mathcal{I}_a$ với thương $\mathcal{Q}_a$. Theo phần 1, $\mathcal{I} = \prod_a \mathcal{I}_a$ là nhão. Đặt $\mathcal{Q} = \mathcal{I}/\mathcal{F}$. Cho $\mathcal{T} = \mathcal{T}_q$ là một $\mathcal{F}$-torsor với các lát cắt nâng $g_i = (g_{i,a})_a$ của $q \in \mathcal{Q}(X)$ trên một phủ $(U_i)$, và gọi $q_a$ là ảnh của $q$ trong $\mathcal{Q}_a(X)$. Do tính tự nhiên, ảnh của $c(\mathcal{T})$ trong $H^1(X, \mathcal{F}_a)$ là $\delta(q_a)$. Đây là lớp của torsor $\mathcal{T}_{q_a}$, và torsor này có đối chu trình $(g_{j,a} - g_{i,a})$. Vậy ánh xạ này biến một đối chu trình thành họ các thành phần của nó.

   *Đơn ánh.* Cho mọi $\mathcal{T}_{q_a}$ đều có lát cắt toàn cục $y_a \in \mathcal{I}_a(X)$ nằm trên $q_a$. Khi đó $g_i - (y_a)_a$ là một lát cắt của $\mathcal{I}$ trên $U_i$ có mọi thành phần thuộc $\mathcal{F}_a$, nên thuộc $\mathcal{F}(U_i)$. Do đó $(y_a)_a$ là một lát cắt nâng của $q$, và $\mathcal{T}$ là tầm thường.

   *Ảnh.* Các cấu xạ nối giao hoán với phép thu hẹp lên một tập mở $U$, nên $c(\mathcal{T}|_U) = c(\mathcal{T})|_U$. Nếu các lớp đến từ $\mathcal{T}$ thì chúng bằng $0$ trên mỗi $U_i$ của một phủ ứng với $\mathcal{T}$. Ngược lại, cho các lớp $\alpha_a$ bằng $0$ trên mỗi tập của một phủ. Theo @thm:shfc-torsors, chúng là các lớp của những đối chu trình $c_a$ trên phủ này. Họ $(c_a)_a$ là một đối chu trình của $\mathcal{F}$, và torsor của nó có ảnh $(\alpha_a)_a$.
3. Cho $X$ là hợp của một điểm $\infty$ và các bản sao $X_n$ của không gian gồm bốn điểm, với $n \in \mathbb{N}$. Một tập con $U$ là mở nếu mọi $U \cap X_n$ đều mở và, trong trường hợp $\infty \in U$, tập này chứa $X_n$ với mọi $n$ đủ lớn. Mỗi $X_n$ vừa mở vừa đóng. Cho $\mathcal{F}_n$ là $\underline{\mathbb{Z}}$ trên $X_n$ và là $0$ ở những chỗ khác, và cho $\alpha_n$ là một phần tử sinh của $H^1(X, \mathcal{F}_n) = H^1(X_n, \mathbb{Z}) = \mathbb{Z}$. Một tập mở quanh $\infty$ chứa một $X_n$ nào đó, và ở đó $\alpha_n$ khác $0$. Vậy không có phủ nào làm triệt tiêu mọi $\alpha_n$, và $(\alpha_n)$ không thuộc ảnh.

   Đặt $\mathcal{I}_n = \mathcal{C}^0(\mathcal{F}_n)$ và $\mathcal{Q}_n = \mathcal{I}_n/\mathcal{F}_n$. Tích $\prod_n \mathcal{I}_n$ là nhão theo phần 1. Nếu tích của các dãy $0 \to \mathcal{F}_n \to \mathcal{I}_n \to \mathcal{Q}_n \to 0$ là khớp, nó sẽ cho ta $H^1(X, \prod_n \mathcal{F}_n)$ là tích của các nhóm $H^1(X, \mathcal{F}_n)$, và ánh xạ sẽ là toàn ánh. Vậy tích các dãy này không khớp. Trên mỗi $X_m$ chỉ có một nhân tử khác không, nên khiếm khuyết nằm ở thớ tại $\infty$, nơi $\prod_n \mathcal{I}_n \to \prod_n \mathcal{Q}_n$ không là toàn cấu.
:::

::: solution exr:shfc-chain
*Số chiều.* Trong một không gian hữu hạn, một tập đóng là hợp hữu hạn của các bao đóng của các điểm của nó. Vậy một tập đóng bất khả quy là bao đóng của một điểm. Một điểm $y$ nằm trong bao đóng của $x$ khi $x$ thuộc tập mở nhỏ nhất quanh $y$. Vậy bao đóng của $a_m$ gồm $a_m$ cùng với mọi $a_l$, $b_l$ với $l > m$, và điều tương tự đúng với $b_m$. Trong một xích ngặt các bao đóng, chỉ số $m$ thay đổi ở mỗi bước. Vậy một xích có nhiều nhất $n + 1$ phần tử, và các bao đóng của $a_n, a_{n-1}, \dots, a_0$ là một xích như vậy. Số chiều là $n$.

*Đối đồng điều.* Các tập mở $U$ của $a_n$ và $V$ của $b_n$ phủ $S_n$, và $U \cap V = S_{n-1}$. Trong $U$, điểm $a_n$ chỉ có một lân cận là $U$, nên $U$ và $V$ không có đối đồng điều ở các bậc dương, và $H^0 = \mathbb{Z}$. Không gian $S_1$ là đường tròn gồm bốn điểm của @ex:drvf-finite-circle, ở đó $H^0$ và $H^1$ là $\mathbb{Z}$ và các nhóm khác bằng $0$. Cho $n \geq 2$, và giả sử khẳng định đúng với $S_{n-1}$. Dãy Mayer-Vietoris bắt đầu với
$$ 0 \to H^0(S_n, \mathbb{Z}) \to \mathbb{Z}^2 \xrightarrow{\ (a, b) \mapsto a - b\ } \mathbb{Z} \to H^1(S_n, \mathbb{Z}) \to 0 . $$
Vậy $H^0(S_n, \mathbb{Z}) = \mathbb{Z}$ và $H^1(S_n, \mathbb{Z}) = 0$. Với $i \geq 2$, dãy này cho ta $H^i(S_n, \mathbb{Z}) \cong H^{i-1}(S_{n-1}, \mathbb{Z})$. Nhóm này là $\mathbb{Z}$ với $i = n$ và là $0$ với các $i \geq 2$ khác. Vậy với mỗi $n \geq 1$, có một bó hằng trên một không gian gồm $2n + 2$ điểm đạt đến cận của @thm:shfc-vanishing.
:::

::: solution exr:shfc-injective-dimension
Bài tập này do cuốn sách này đặt ra. Một tập con đóng của $X$ là $X$ hoặc là một tập hữu hạn các điểm đóng. Vậy một tập mở khác rỗng $W$ cùng với một điểm đóng $x$ lại là một tập mở. Ta dùng phép dán sau: một mầm $\mu \in \mathcal{M}_x$ và một lát cắt $m \in \mathcal{M}(W)$ với $x \notin W$ và có cùng mầm tại $\eta$ cho ta một lát cắt trên $W \cup \{x\}$. Thật vậy, một lát cắt $\tilde{\mu}$ gần $x$ đại diện cho $\mu$, và nó trùng với $m$ trên một tập mở khác rỗng $W'' \subseteq W$ nào đó. Khi đó $\tilde{\mu}$ trên $W'' \cup \{x\}$ và $m$ trên $W$ trùng nhau trên phần giao $W''$.

1. *Một phần tử sinh.* Cho $V$ là mở và khác rỗng, $\mathcal{J} \subseteq j_!\mathcal{O}_V$ là một môđun con và $\varphi : \mathcal{J} \to \mathcal{M}$. Mọi bó ở đây đều có thớ $0$ bên ngoài $V$ hoặc chỉ cần đến trên $V$ (@exr:shfc-adjoint). Vậy ta có thể lấy $V = X$ và $\mathcal{J} \subseteq \mathcal{O}_X$. Ở đây $X$ mới gồm $\eta$ và một số điểm đóng cũ. Có thể nó không có điểm đóng nào, và khi đó $W = X$ ở dưới đây. Ta tìm $\mu \in \mathcal{M}(X)$ sao cho $\varphi(a) = a\mu$ với mọi lát cắt $a$ của $\mathcal{J}$.

   Thớ $\mathcal{J}_\eta$ là một không gian con của $K$. Nếu thớ này bằng $0$ thì $\mathcal{J} = 0$, vì $\mathcal{O}_x \to K$ là đơn ánh. Khi đó $\mu = 0$ thỏa mãn yêu cầu. Cho $\mathcal{J}_\eta = K$. Khi đó $\mathcal{J}$ có một lát cắt khác không trên một tập mở nào đó, và lát cắt này khả nghịch trên một tập mở khác rỗng $W$ nhỏ hơn. Vậy $\mathcal{J}|_W = \mathcal{O}_W$, và ta đặt $m = \varphi(1) \in \mathcal{M}(W)$. Cho $x$ là một trong hữu hạn điểm nằm ngoài $W$. Thớ $\mathcal{J}_x$ là $0$ hoặc là $(t_x^n)$ với một $n \geq 0$ nào đó. Chọn $\mu' \in \mathcal{M}_x$ có ảnh $m_\eta$ trong $\mathcal{M}_\eta$. Nếu $\mathcal{J}_x = 0$, đặt $\mu_x = \mu'$. Nếu $\mathcal{J}_x = (t_x^n)$ thì $t_x^n\mu' - \varphi_x(t_x^n)$ có ảnh $t_x^nm_\eta - \varphi_\eta(t_x^n) = 0$. Vậy phần tử này thuộc hạt nhân chia được, và bằng $t_x^n\nu$ với $\nu$ thuộc hạt nhân. Đặt $\mu_x = \mu' - \nu$. Khi đó $t_x^n\mu_x = \varphi_x(t_x^n)$. Theo phép dán ở trên, $m$ và các $\mu_x$ cho ta một lát cắt $\mu \in \mathcal{M}(X)$, và $a\mu = \varphi(a)$ đúng trong mọi thớ.

   *Mọi môđun.* Cho $\mathcal{A} \subseteq \mathcal{B}$ và $\psi : \mathcal{A} \to \mathcal{M}$. Theo bổ đề Zorn, có một thác triển tối đại $\psi' : \mathcal{A}' \to \mathcal{M}$ với $\mathcal{A} \subseteq \mathcal{A}' \subseteq \mathcal{B}$. Nếu $\mathcal{A}' \neq \mathcal{B}$ thì có một lát cắt $s \in \mathcal{B}(V)$ không thuộc $\mathcal{A}'(V)$. Lát cắt này cho ta $\sigma : j_!\mathcal{O}_V \to \mathcal{B}$. Đặt $\mathcal{J} = \sigma^{-1}(\mathcal{A}')$. Thác triển $\psi'\sigma : \mathcal{J} \to \mathcal{M}$ thành $\rho$ trên $j_!\mathcal{O}_V$. Khi đó $\sigma(v) + a \mapsto \rho(v) + \psi'(a)$ được xác định tốt trên $\sigma(j_!\mathcal{O}_V) + \mathcal{A}'$, và là một thác triển của $\psi'$. Điều này mâu thuẫn với cách chọn $\psi'$. Vậy $\mathcal{M}$ là nội xạ.
2. Cho $\mathcal{M}$ là nội xạ. Môđun này là nhão (@lem:shfc-injective-flasque). Một mầm tại $\eta$ đến từ một lát cắt trên một tập mở, lát cắt này thác triển được lên $X$, và do đó mầm này đến từ $\mathcal{M}_x$. Bây giờ đặt $U = X \setminus \{x\}$ với phép bao hàm $j$. Theo @eq:shfc-open-closed, thương $\mathcal{O}_X/j_!\mathcal{O}_U$ là bó chọc trời $x_\ast\mathcal{O}_x$. Một cấu xạ từ bó này đến $\mathcal{M}$ là một lát cắt $\mu \in \mathcal{M}(X)$ với $\mu|_U = 0$. Theo phép dán với $m = 0$, các lát cắt này tương ứng với các mầm $\mu_x$ trong hạt nhân $\mathcal{N}_x$ của $\mathcal{M}_x \to \mathcal{M}_\eta$. Phép nhân với $t_x$ là một đơn cấu $x_\ast\mathcal{O}_x \to x_\ast\mathcal{O}_x$. Vì $\mathcal{M}$ là nội xạ, phép nhân với $t_x$ trên $\mathcal{N}_x$ là toàn ánh. Mọi phần tử khác không của $\mathcal{O}_x$ đều là tích của một phần tử khả nghịch và một lũy thừa của $t_x$. Vậy $\mathcal{N}_x$ là chia được.
3. Cho $\mathcal{M}$ là nội xạ, $\mathcal{M}' \subseteq \mathcal{M}$ và $\mathcal{Q} = \mathcal{M}/\mathcal{M}'$. Ánh xạ $\mathcal{Q}_x \to \mathcal{Q}_\eta$ là toàn ánh vì $\mathcal{M}_x \to \mathcal{M}_\eta \to \mathcal{Q}_\eta$ là toàn ánh. Hạt nhân của nó gồm các lớp của những $m \in \mathcal{M}_x$ với $m_\eta \in \mathcal{M}'_\eta$.

   Trước hết, $\mathcal{M}_x$ là chia được. Với $m \in \mathcal{M}_x$, chọn $m'' \in \mathcal{M}_x$ có ảnh $m_\eta/t_x$ trong $K$-không gian vectơ $\mathcal{M}_\eta$. Khi đó $t_xm'' - m$ thuộc hạt nhân $\mathcal{N}_x$, và bằng $t_x\nu$ với $\nu \in \mathcal{N}_x$. Vậy $m = t_x(m'' - \nu)$. Bây giờ cho $m_\eta \in \mathcal{M}'_\eta$ và $m = t_xm'$. Khi đó $m'_\eta = m_\eta/t_x$ thuộc $\mathcal{M}'_\eta$, vì đây là một $K$-không gian vectơ. Vậy lớp của $m'$ thuộc hạt nhân của $\mathcal{Q}_x \to \mathcal{Q}_\eta$, và hạt nhân này là chia được. Theo phần 1, $\mathcal{Q}$ là nội xạ. Với một môđun $\mathcal{F}$, nhúng $\mathcal{F}$ vào một môđun nội xạ $\mathcal{M}$. Giải thức $0 \to \mathcal{F} \to \mathcal{M} \to \mathcal{M}/\mathcal{F} \to 0$ có độ dài $1$.
4. Gọi $R_o$ là vành địa phương tại $o$, và $\mathcal{G}$ là bó của $R/xR$. Ta tính $\operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{G}, o_\ast k)$. Cho $k \to E^\bullet$ là một giải thức nội xạ gồm các $R_o$-môđun. Hàm tử $o_\ast$ là khớp, vì $o$ là một điểm đóng, và biến các môđun nội xạ thành các bó môđun nội xạ (xem chứng minh của @thm:shfc-injectives). Vậy $o_\ast E^\bullet$ là một giải thức nội xạ của $o_\ast k$. Theo @eq:shfc-skyscraper-adjoint, ta có $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{G}, o_\ast E^n) = \operatorname{Hom}_{R_o}(\mathcal{G}_o, E^n)$. Do đó
$$ \operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{G}, o_\ast k) = \operatorname{Ext}^i_{R_o}(R_o/xR_o, k) . $$
   Trong $R = k[x, y]/(xy)$, các phần tử bị $x$ triệt tiêu là các bội của $y$, và các phần tử bị $y$ triệt tiêu là các bội của $x$. Vậy $\cdots \xrightarrow{x} R_o \xrightarrow{y} R_o \xrightarrow{x} R_o$ là một giải thức tự do của $R_o/xR_o$. Trên $\operatorname{Hom}(R_o, k) = k$, cả $x$ và $y$ đều tác động bằng $0$. Vậy mọi nhóm này đều là $k$, với mọi $i \geq 0$. Nếu $o_\ast k$ có một giải thức nội xạ có độ dài $n$ thì các nhóm này sẽ bằng $0$ với $i > n$. Vậy không có giải thức nào như thế.
:::

::: solution exr:shfc-lean
```lean
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.PUnit
import Mathlib.Logic.Equiv.Defs

/-- A sheaf of abelian groups on the space with the points `η` and `s`. -/
structure TwoSheaf where
  S : Type
  E : Type
  [groupS : AddCommGroup S]
  [groupE : AddCommGroup E]
  res : S →+ E

attribute [instance] TwoSheaf.groupS TwoSheaf.groupE

/-- A morphism: two homomorphisms that commute with the restriction. -/
structure TwoSheaf.Hom (F G : TwoSheaf) where
  onS : F.S →+ G.S
  onE : F.E →+ G.E
  comm : ∀ x, onE (F.res x) = G.res (onS x)

/-- The extension by zero of a group `A` at the open point. -/
def extendByZero (A : Type) [AddCommGroup A] : TwoSheaf where
  S := PUnit
  E := A
  res := 0

theorem extendByZero_sections (A : Type) [AddCommGroup A] (x : (extendByZero A).S) :
    x = 0 := rfl

/-- Morphisms from the extension by zero are homomorphisms at the open point. -/
def extendByZeroEquiv (A : Type) [AddCommGroup A] (G : TwoSheaf) :
    TwoSheaf.Hom (extendByZero A) G ≃ (A →+ G.E) where
  toFun φ := φ.onE
  invFun u := ⟨0, u, fun _ => by
    change u 0 = G.res 0
    rw [map_zero, map_zero]⟩
  left_inv φ := by
    obtain ⟨a, b, h⟩ := φ
    have ha : a = 0 := by
      ext x
      exact map_zero a
    subst ha
    rfl
  right_inv _ := rfl
```

Trên giấy: tập mở duy nhất chứa $s$ là toàn bộ không gian, nên bó thác triển bởi 0 có nhóm các lát cắt là $0$ trên toàn bộ không gian và là $A$ trên $\{\eta\}$. Một cấu xạ $\varphi$ đến $\mathcal{G}$ là một cặp đồng cấu $0 \to \mathcal{G}(X)$ và $u : A \to \mathcal{G}(\{\eta\})$. Đồng cấu thứ nhất bằng không. Hình vuông với các ánh xạ thu hẹp giao hoán với mọi $u$, vì cả hai đường đều biến $0$ thành $0$. Vậy $\varphi \mapsto u$ là một song ánh. Trong chương trình, `left_inv` nói rằng $\varphi$ được xác định bởi $u$, và trường `comm` của ánh xạ ngược là hình vuông giao hoán này.
:::
