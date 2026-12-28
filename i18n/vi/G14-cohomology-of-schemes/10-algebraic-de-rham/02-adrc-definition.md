---
title: "Đối đồng điều của phức các dạng"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/02-adrc-definition.md
source_hash: "90568e8b"
translator: agent
reviewed_by: ""
---

## Phức

Cho $k$ là một trường và $B$ là một $k$-đại số. Ta viết $\Omega^p_{B/k} = \Lambda^p\Omega_{B/k}$ cho môđun các dạng bậc $p$, với $\Omega^0_{B/k} = B$.

::: lemma lem:adrc-differential (Vi phân của các dạng) {lean="none: Mathlib có phép suy dẫn phổ dụng ở bậc 0, và ta không tìm thấy phức của mọi lũy thừa ngoài"}
Có đúng một họ các ánh xạ $k$-tuyến tính $d : \Omega^p_{B/k} \to \Omega^{p+1}_{B/k}$, $p \geq 0$, với
$$ d(b\,db_1 \wedge \dots \wedge db_p) = db \wedge db_1 \wedge \dots \wedge db_p \qquad \text{với mọi } b, b_1, \dots, b_p \in B . $$ {#eq:adrc-d}
Ta có $d \circ d = 0$, và $d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^p\alpha \wedge d\beta$ với $\alpha$ có bậc $p$. Với một đồng cấu $B \to B'$ của các $k$-đại số, các ánh xạ $\Omega^p_{B/k} \to \Omega^p_{B'/k}$ giao hoán với $d$.
:::

::: proof
Các phần tử $b\,db_1 \wedge \dots \wedge db_p$ sinh ra $\Omega^p_{B/k}$ như một nhóm. Vậy có nhiều nhất một họ như thế. Nếu họ này tồn tại với mọi $B$ thì nó giao hoán với các đồng cấu, và $d \circ d = 0$ được suy ra từ $d(1) = 0$.

*Vành đa thức.* Cho $B = k[x_i : i \in I]$ với một tập biến bất kỳ, xếp theo một thứ tự nào đó. Khi đó $\Omega^p_{B/k}$ là tự do với cơ sở gồm các tích $dx_S$ của $p$ dạng $dx_i$ khác nhau theo thứ tự này. Đặt $d(f\,dx_S) = df \wedge dx_S$. Quy tắc $d(fg) = g\,df + f\,dg$ cho ta quy tắc tích đối với $f\,dx_S$ và $g\,dx_T$: ta chuyển $dg$ qua $p$ nhân tử của $dx_S$. Ta có $ddf = \sum_{i,j} \frac{\partial^2 f}{\partial x_i\partial x_j}\,dx_i \wedge dx_j = 0$, vì các hạng tử ứng với $(i, j)$ và $(j, i)$ triệt tiêu nhau và $dx_i \wedge dx_i = 0$. Bây giờ @eq:adrc-d được suy ra từ quy tắc tích.

*Trường hợp tổng quát.* Viết $B = Q/I$ với một vành đa thức $Q$. Theo @prop:smo-jacobian, $\Omega_{B/k}$ là $\Omega_{Q/k}$ modulo $I\Omega_{Q/k}$ và các bội của mọi $df$ với $f \in I$. Vậy đại số ngoài của $\Omega_{B/k}$ là đại số ngoài của $\Omega_{Q/k}$ modulo iđêan sinh bởi $I$ và $dI$. Với $f \in I$, ta có $d(f\omega) = df \wedge \omega + f\,d\omega$ và $d(df \wedge \omega) = -df \wedge d\omega$. Vậy $d$ ánh xạ iđêan này vào chính nó, và nó cảm sinh các ánh xạ cho $B$ với cùng các quy tắc đó.
:::

Cho $X$ là một lược đồ trên $k$ và đặt $\Omega^p_X = \Lambda^p\Omega_{X/k}$. Trên một tập mở afin $\operatorname{Spec} B$, các lát cắt là $\Omega^p_{B/k}$ (@prop:smo-affine-sheaf). Theo bổ đề, các ánh xạ $d$ trên các tập mở afin trùng nhau trên các tập nhỏ hơn, nên chúng dán lại được. Ta được một phức các bó
$$ \Omega^\bullet_X : \quad 0 \to \mathcal{O}_X \xrightarrow{\ d\ } \Omega^1_X \xrightarrow{\ d\ } \Omega^2_X \to \cdots , $$ {#eq:adrc-complex}
gọi là *phức de Rham* của $X$ trên $k$. Các số hạng của nó là tựa mạch lạc, nhưng $d$ chỉ là $k$-tuyến tính, vì $d(f\alpha) = df \wedge \alpha + f\,d\alpha$. Vậy nó không phải là một phức các $\mathcal{O}_X$-môđun. Nếu $X$ trơn có số chiều tương đối $n$ thì $\Omega^p_X$ là tự do địa phương hạng $\binom{n}{p}$ (@prop:smo-locally-free), và nó bằng $0$ với $p > n$.

## Định nghĩa

Một phức các bó cũng có đối đồng điều. Cho $\mathcal{G}^\bullet$ là một phức các bó $k$-không gian vectơ trên $X$ với $\mathcal{G}^p = 0$ khi $p < 0$. Chọn một tựa đẳng cấu $\mathcal{G}^\bullet \to \mathcal{I}^\bullet$ đến một phức gồm các bó nội xạ cùng loại (@thm:grss-cartan-eilenberg). Các hàm tử siêu dẫn xuất của $\Gamma(X, -)$ (@def:grss-hyperderived) là
$$ H^n(X, \mathcal{G}^\bullet) = H^n\bigl(\Gamma(X, \mathcal{I}^\bullet)\bigr) . $$ {#eq:adrc-hyper}
Nếu $\mathcal{G}^\bullet$ chỉ là một bó $\mathcal{G}$ ở bậc $p$ thì đây là $H^{n-p}(X, \mathcal{G})$ (@thm:shfc-compare). Một dãy khớp ngắn các phức cho ta một dãy khớp dài các nhóm này.

::: definition def:adrc-de-rham (Đối đồng điều de Rham đại số) {lean="none: định nghĩa dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ là một lược đồ trơn trên một trường $k$. **Đối đồng điều de Rham đại số** của $X$ là
$$ H^n_{\mathrm{dR}}(X/k) = H^n(X, \Omega^\bullet_X) , \qquad n \geq 0 . $$ {#eq:adrc-de-rham}
:::

Công thức này cũng có nghĩa với $X$ kỳ dị, nhưng ở đó các bó $\Omega^p_X$ không tự do địa phương, và các hạng tử mới xuất hiện (@exr:adrc-node). Trong chương này, *$X$ trơn trên $k$* còn có nghĩa là $X$ tách và có kiểu hữu hạn trên $k$.

## Phức Čech

Cho $\mathfrak{U} = (U_i)_{i \in I}$ là một phủ hữu hạn của $X$ gồm các tập mở afin, với một thứ tự trên $I$. Mọi giao đều afin (@prop:vlc-affine-intersection). Các nhóm
$$ C^{p,q} = \check{C}^q(\mathfrak{U}, \Omega^p_X) $$ {#eq:adrc-double}
tạo thành một phức kép: $d$ tăng bậc $p$ của dạng, và vi phân Čech, mà bây giờ ta ký hiệu là $\check{d}$, tăng $q$ (@fig:adrc-double). Hai vi phân này giao hoán. Phức toàn phần có các số hạng $\bigoplus_{p+q=n} C^{p,q}$ và vi phân
$$ \partial c = dc + (-1)^p\,\check{d}c \qquad \text{với } c \in C^{p,q} $$ {#eq:adrc-total}
của @def:chcx-total. Quy tắc dấu này được dùng trong cả chương. Ta viết $\check{C}^\bullet(\mathfrak{U}, \Omega^\bullet_X)$ cho phức toàn phần, và $\check{C}^\bullet_{\mathrm{full}}(\mathfrak{U}, \Omega^\bullet_X)$ nếu ta dùng các đối xích Čech đầy đủ của Mục 2.2.

::: figure fig:adrc-double {fig=g14-adrc-double width=0.95}
Phức kép $C^{p,q}$ của một mặt với một phủ gồm ba tập afin. Bậc $p$ của dạng tăng về bên phải, và bậc Čech $q$ tăng lên phía trên. Các số hạng trên một đường chéo tạo thành một số hạng của phức toàn phần. Dấu $(-1)^p$ thuộc về các mũi tên thẳng đứng.
:::

Với hai tập mở $U_0$, $U_1$, một đối xích bậc $1$ là một bộ ba $(\alpha_0, \alpha_1; g)$ gồm các dạng $\alpha_i$ bậc $1$ trên $U_i$ và một hàm $g$ trên $U_0 \cap U_1$. Nó là một đối chu trình khi và chỉ khi
$$ d\alpha_0 = 0 , \qquad d\alpha_1 = 0 , \qquad dg = \alpha_1 - \alpha_0 \ \text{ trên } U_0 \cap U_1 . $$ {#eq:adrc-two-sets}
Các đối bờ là các bộ ba $(df_0, df_1; f_1 - f_0)$. Vậy một lớp là một cặp dạng đóng cùng với một lý do vì sao chúng trùng nhau sai khác một dạng khớp.

::: proposition prop:adrc-cech (Các đối xích Čech gồm các dạng) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn trên $k$, và $\mathfrak{U}$ là một phủ hữu hạn gồm các tập mở afin. Có một đẳng cấu
$$ H^n\bigl(\check{C}^\bullet(\mathfrak{U}, \Omega^\bullet_X)\bigr) \cong H^n_{\mathrm{dR}}(X/k) \qquad \text{với mọi } n . $$ {#eq:adrc-cech}
Các đối xích đầy đủ cho ta cùng các nhóm đó. Nếu một phủ $\mathfrak{V}$ làm mịn $\mathfrak{U}$ bởi một ánh xạ $\lambda$ thì các đẳng cấu này giao hoán với $\lambda^\ast$. Nói riêng, nếu $X = \operatorname{Spec} B$ là afin thì $H^n_{\mathrm{dR}}(X/k)$ là đối đồng điều của phức $B \to \Omega^1_{B/k} \to \Omega^2_{B/k} \to \cdots$ ở bậc $n$.
:::

::: proof
Cho $\Omega^\bullet_X \to \mathcal{I}^\bullet$ như trong @eq:adrc-hyper.

*Các tập mở afin.* Các bó nội xạ $\mathcal{I}^p$ là nhão (@lem:shfc-injective-flasque). Cho $V \subseteq X$ là mở và afin. Các bó $\Omega^p_X$ và $\mathcal{I}^p$ không có đối đồng điều bậc cao trên $V$ (@thm:cech-affine, @thm:drvf-flasque). Nón của $\Omega^\bullet_X|_V \to \mathcal{I}^\bullet|_V$ là một phức acyclic bị chặn dưới, và các số hạng của nó là các tổng của những bó như vậy. Theo @lem:drvf-acyclic-complex, các lát cắt của nón này trên $V$ tạo thành một phức acyclic. Vậy $\Omega^\bullet_X(V) \to \mathcal{I}^\bullet(V)$ là một tựa đẳng cấu.

*Ánh xạ thứ nhất.* Xét cấu xạ các phức kép $\check{C}^q(\mathfrak{U}, \Omega^p_X) \to \check{C}^q(\mathfrak{U}, \mathcal{I}^p)$. Với $q$ cố định, nó là một tích hữu hạn của các ánh xạ ở bước thứ nhất, ứng với các giao của $q + 1$ tập. Vậy nó là một tựa đẳng cấu trên các phức toàn phần (@cor:chcx-rows-qis).

*Ánh xạ thứ hai.* Vì $\mathcal{I}^p$ là nhão, với mỗi $p$, phức $\check{C}^\bullet(\mathfrak{U}, \mathcal{I}^p)$ là một giải thức của $\Gamma(X, \mathcal{I}^p)$ (phần 1 của @thm:grss-cech). Theo @prop:dbcx-resolution-each, ánh xạ từ $\Gamma(X, \mathcal{I}^\bullet)$ đến phức toàn phần là một tựa đẳng cấu. Kết hợp hai ánh xạ lại, ta được @eq:adrc-cech.

Với $p$ cố định, phép thu hẹp từ phức đầy đủ xuống phức có thứ tự là một tựa đẳng cấu (@prop:cech-alternating), nên nó cũng là một tựa đẳng cấu trên các phức toàn phần. Ánh xạ $\lambda^\ast$ giao hoán với mọi ánh xạ ở trên, và nó là ánh xạ đồng nhất trên $\Gamma(X, \mathcal{I}^\bullet)$. Với $X$ afin, hãy lấy phủ chỉ gồm một tập $X$.
:::

*Các phức khác.* Chứng minh chỉ dùng hai điều: các bó là tựa mạch lạc, và các vi phân là $k$-tuyến tính. Vậy @eq:adrc-cech đúng với mọi phức như thế mà bị chặn dưới, chẳng hạn với một phần hoặc một thương của $\Omega^\bullet_X$. Các đẳng cấu này giao hoán với các ánh xạ nối của một dãy khớp $0 \to \mathcal{A}^\bullet \to \mathcal{B}^\bullet \to \mathcal{C}^\bullet \to 0$ gồm các phức như vậy. Để thấy điều này, hãy thay $\mathcal{C}^\bullet$ bằng nón của $\mathcal{A}^\bullet \to \mathcal{B}^\bullet$. Hai phức này tựa đẳng cấu, cả trên các đối xích Čech, vì các lát cắt trên các tập mở afin tạo thành các dãy khớp. Sai khác một dấu cố định, ánh xạ nối bây giờ là phép chiếu từ nón đến $\mathcal{A}^\bullet[1]$. Theo phần 3 của @thm:grss-cartan-eilenberg, ánh xạ $\mathcal{A}^\bullet \to \mathcal{B}^\bullet$ mở rộng được đến các giải thức nội xạ, và nón của nó cũng vậy. Hai ánh xạ của chứng minh tương thích với các nón và các phép chiếu.

::: example ex:adrc-projective-line (Đường thẳng xạ ảnh)
Cho $U_0 = \operatorname{Spec} k[z]$ và $U_1 = \operatorname{Spec} k[w]$ với $w = z^{-1}$. Ở bậc $2$, phức toàn phần là $\Omega^1(U_0 \cap U_1)$, với cơ sở gồm các dạng $z^m\,dz$, $m \in \mathbb{Z}$. Các đối bờ là các dạng $dg - (\alpha_1 - \alpha_0)$. Các dạng $\alpha_0$ cho ta mọi $z^m\,dz$ với $m \geq 0$. Vì $w^j\,dw = -z^{-j-2}\,dz$, các dạng $\alpha_1$ cho ta mọi $m \leq -2$. Các dạng $dg$ không có hạng tử $z^{-1}\,dz$. Vậy trên mọi trường,
$$ H^2_{\mathrm{dR}}(\mathbb{P}^1/k) = k \cdot \Bigl[\frac{dz}{z}\Bigr] . $$
Dạng không có tích phân của Mục 10.1 bây giờ là lớp của mặt cầu. Ở bậc $1$, cho $(\alpha_0, \alpha_1; g)$ là một đối chu trình. Trừ đi một đối bờ sao cho $g = 0$. Khi đó $\alpha_0 = \alpha_1$ là một dạng toàn cục, nên nó bằng $0$. Do đó $H^1_{\mathrm{dR}}(\mathbb{P}^1/k) = 0$. Ở bậc $0$, một đối chu trình là một hàm toàn cục, và $H^0_{\mathrm{dR}}(\mathbb{P}^1/k) = k$.
:::

## Các quy tắc

::: proposition prop:adrc-rules (Kéo lùi, trường cơ sở, tích) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn trên $k$.

1. Một cấu xạ $f : X \to Y$ của các lược đồ trơn trên $k$ cảm sinh các ánh xạ tuyến tính $f^\ast : H^n_{\mathrm{dR}}(Y/k) \to H^n_{\mathrm{dR}}(X/k)$. Cấu xạ đồng nhất cho ta ánh xạ đồng nhất, và $(g \circ f)^\ast = f^\ast g^\ast$.
2. Với một mở rộng trường $K/k$, ta có $H^n_{\mathrm{dR}}(X_K/K) \cong K \otimes_k H^n_{\mathrm{dR}}(X/k)$.
3. Có một tích song tuyến tính $H^a_{\mathrm{dR}}(X/k) \times H^b_{\mathrm{dR}}(X/k) \to H^{a+b}_{\mathrm{dR}}(X/k)$. Tích này có tính kết hợp và có đơn vị $1$, nó thỏa mãn $\beta\alpha = (-1)^{ab}\alpha\beta$, và $f^\ast$ tương thích với nó.
4. Nếu $X = U \cup V$ với các tập mở $U$, $V$ thì có một dãy Mayer-Vietoris khớp dài
   $$ \cdots \to H^n_{\mathrm{dR}}(X/k) \to H^n_{\mathrm{dR}}(U/k) \oplus H^n_{\mathrm{dR}}(V/k) \to H^n_{\mathrm{dR}}(U \cap V/k) \to H^{n+1}_{\mathrm{dR}}(X/k) \to \cdots . $$
:::

Tích này đến từ tích cup của các đối xích trong Mục 2.8 và tích ngoài của các dạng. Với $c \in \check{C}^q_{\mathrm{full}}(\mathfrak{U}, \Omega^p_X)$ và $c' \in \check{C}^{q'}_{\mathrm{full}}(\mathfrak{U}, \Omega^{p'}_X)$, đặt
$$ (c \cdot c')_{i_0 \dots i_{q+q'}} = (-1)^{qp'}\,c_{i_0 \dots i_q} \wedge c'_{i_q \dots i_{q+q'}} . $$ {#eq:adrc-product}
Có dấu này vì $c'$ đưa $p'$ vi phân đi qua $q$ bước của $c$.

::: proof
*Phần 1.* Cho $\mathfrak{V} = (V_j)$ là một phủ afin hữu hạn của $Y$. Chọn một phủ afin hữu hạn $\mathfrak{U} = (U_i)$ của $X$ và một ánh xạ $\lambda$ với $f(U_i) \subseteq V_{\lambda(i)}$. Kéo lùi các dạng từ $Y$ về các tập $f^{-1}(V_j)$, rồi dùng $\lambda^\ast$. Trên các đối xích đầy đủ, phép này giao hoán với $d$ và $\check{d}$. Theo @lem:cech-carried, một cách chọn $\lambda$ khác cho ta, với mỗi $p$, một ánh xạ khác ánh xạ ban đầu một lượng $\check{d}h + h\check{d}$. Ở đây $h : C^{p,q} \to C^{p,q-1}$ là tự nhiên theo bó, nên $dh = hd$. Do đó $h' = (-1)^ph$ thỏa mãn $\partial h' + h'\partial = \check{d}h + h\check{d}$, và nó là một đồng luân đối với $\partial$. Vậy $f^\ast$ không phụ thuộc vào $\lambda$, và cũng không phụ thuộc vào các phủ, vì hai phủ có một phép làm mịn chung. Các quy tắc cho hợp thành đúng trên các đối xích.

*Phần 2.* Vì $\Omega^p_{B_K/K} = K \otimes_k \Omega^p_{B/k}$ (@prop:smo-sheaf-rules) và $I$ hữu hạn, phức Čech của $X_K$ là phức Čech của $X$ tensor với $K$. Phép tensor này giao hoán với việc lấy đối đồng điều.

*Phần 3.* Các quy tắc cho $d$ và $\check{d}$ trên các tích là $d(c \wedge c') = dc \wedge c' + (-1)^pc \wedge dc'$ và @eq:cech-leibniz. Ta thế chúng vào @eq:adrc-product và @eq:adrc-total. Bốn hạng tử có các dấu $(-1)^{qp'}$, $(-1)^{qp'+p}$, $(-1)^{qp'+p+p'}$ và $(-1)^{qp'+p+p'+q}$, và ta tìm được
$$ \partial(c \cdot c') = \partial c \cdot c' + (-1)^{p+q}\,c \cdot \partial c' . $$ {#eq:adrc-leibniz}
Vậy tích của các đối chu trình là một đối chu trình, và nó cảm sinh một tích của các lớp. Tích này có tính kết hợp trên các đối xích: cả hai cách đặt dấu ngoặc đều cho dấu $(-1)^{qp' + qp'' + q'p''}$. Với quy tắc cuối cùng, đặt $(\rho^\ast c)_{i_0 \dots i_q} = (-1)^{q(q+1)/2}c_{i_q \dots i_0}$. Theo @eq:cech-reverse và $\alpha \wedge \beta = (-1)^{pp'}\beta \wedge \alpha$, ta được $\rho^\ast(c \cdot c') = (-1)^e\rho^\ast c' \cdot \rho^\ast c$ với
$$ e \equiv qp' + qq' + pp' + q'p = (p + q)(p' + q') \pmod 2 . $$
Chứng minh của @prop:cech-cup chỉ ra rằng $\rho^\ast$ đồng luân với ánh xạ đồng nhất theo @lem:cech-carried. Như trong phần 1, điều này cho ta một đồng luân trên phức toàn phần. Vậy $\rho^\ast$ là ánh xạ đồng nhất trên các lớp, và từ đó suy ra quy tắc.

*Phần 4.* Với $\mathcal{I}^\bullet$ như trong @eq:adrc-hyper, các dãy $0 \to \mathcal{I}^p(X) \to \mathcal{I}^p(U) \oplus \mathcal{I}^p(V) \to \mathcal{I}^p(U \cap V) \to 0$ là khớp, vì $\mathcal{I}^p$ là nhão. Lấy dãy khớp dài của các phức này.
:::

::: check chk:adrc-definition

1. Cho $X$ là afin và trơn có số chiều tương đối $n$. Ở những bậc nào $H^m_{\mathrm{dR}}(X/k)$ có thể khác $0$?
2. Kiểm tra $\partial\partial = 0$ từ @eq:adrc-total. Ta cần dấu ở chỗ nào?
3. Cho $c$ và $c'$ là các đối xích trong $\check{C}^1(\mathfrak{U}, \Omega^1_X)$. Khi so với $c \cup c'$, $c \cdot c'$ có dấu nào?
:::
