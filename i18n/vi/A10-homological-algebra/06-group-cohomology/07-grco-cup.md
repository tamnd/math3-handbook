---
title: "Tích và giới hạn"
source: content/A10-homological-algebra/06-group-cohomology/07-grco-cup.md
source_hash: "bbd0e02c"
translator: agent
reviewed_by: ""
---

## Tích cup

Cho $A$ và $B$ là các $G$-môđun. Trong mục này $A \otimes B$ là tích tensor trên $\mathbb{Z}$, với tác động $g(a \otimes b) = ga \otimes gb$. Tích của một phần tử bất biến của $A$ và một phần tử bất biến của $B$ là một phần tử bất biến của $A \otimes B$. **Tích cup trong đối đồng điều của nhóm** mở rộng tích này đến mọi bậc.

::: definition def:grco-cup (Tích cup) {lean="none: Mathlib không có tích cup trên đối đồng điều nhóm"}
Cho $x \in C^p(G, A)$ và $y \in C^q(G, B)$. *Tích cup* $x \cup y \in C^{p+q}(G, A \otimes B)$ của chúng là
$$ (x \cup y)(g_1, \dots, g_{p+q}) = x(g_1, \dots, g_p) \otimes g_1 \cdots g_p \, y(g_{p+1}, \dots, g_{p+q}) . $$ {#eq:grco-cup}
:::

Công thức này dễ dùng hơn trên các bộ của @eq:grco-bar-homogeneous. Cho $X\colon F_p \to A$ là đồng cấu của các $G$-môđun với $X([g_1 | \cdots | g_p]) = x(g_1, \dots, g_p)$, và cho $Y\colon F_q \to B$ ứng với $y$. Khi đó $x \cup y$ ứng với
$$ (X \cup Y)(g_0, \dots, g_{p+q}) = X(g_0, \dots, g_p) \otimes Y(g_p, \dots, g_{p+q}) . $$ {#eq:grco-cup-homogeneous}
Vậy một đường đi được cắt tại đỉnh $g_p$ của nó. Mảnh thứ nhất đi đến $X$, và mảnh thứ hai đi đến $Y$.

::: proposition prop:grco-cup-rules (Các quy tắc của tích cup) {lean="none: phát biểu dùng tích cup trên đối đồng điều nhóm, mà Mathlib không có"}
1. $d(x \cup y) = dx \cup y + (-1)^p x \cup dy$. Vậy có một tích song tuyến tính $H^p(G, A) \times H^q(G, B) \to H^{p+q}(G, A \otimes B)$.
2. Tích là kết hợp, và $1 \in H^0(G, \mathbb{Z})$ là phần tử đơn vị của nó.
3. Cho $0 \to A' \to A \to A'' \to 0$ là khớp, và giả sử nó vẫn khớp sau $\otimes B$. Khi đó $\delta(x \cup y) = \delta(x) \cup y$ với $x \in H^p(G, A'')$. Nếu dãy vẫn khớp sau $B \otimes$, thì $\delta(y \cup x) = (-1)^q y \cup \delta(x)$ với $y \in H^q(G, B)$.
4. Cho $t\colon B \otimes A \to A \otimes B$ đổi chỗ các nhân tử. Khi đó $t(y \cup x) = (-1)^{pq} x \cup y$.
5. Với một nhóm con $H$ của $G$, $\operatorname{res}(x \cup y) = \operatorname{res}(x) \cup \operatorname{res}(y)$. Nếu chỉ số hữu hạn, thì $\operatorname{cor}(z \cup \operatorname{res}(y)) = \operatorname{cor}(z) \cup y$ với $z \in H^p(H, A)$.
:::

::: proof
*Phần 1.* Bỏ đi mỗi lần một thành phần trong @eq:grco-cup-homogeneous. Trong $dX \cup Y$, tính tại $(g_0, \dots, g_{p+q+1})$, các thành phần $g_0, \dots, g_{p+1}$ bị bỏ đi. Các số hạng với $i \leq p$ xuất hiện trong $d(X \cup Y)$. Số hạng $i = p+1$ là $(-1)^{p+1} X(g_0, \dots, g_p) \otimes Y(g_{p+1}, \dots)$. Trong $(-1)^pX \cup dY$ các thành phần $g_p, \dots, g_{p+q+1}$ bị bỏ đi. Số hạng đầu là $(-1)^pX(g_0, \dots, g_p) \otimes Y(g_{p+1}, \dots)$, và các số hạng khác xuất hiện trong $d(X \cup Y)$ với cùng dấu. Hai số hạng thừa triệt tiêu nhau. Vậy tích của các đối chu trình là một đối chu trình, và tích của một đối chu trình với một đối bờ là một đối bờ.

*Phần 2.* Nó suy ra từ @eq:grco-cup-homogeneous: ba nhân tử cắt một đường đi tại hai đỉnh.

*Phần 3.* Nâng đối chu trình $X$ lên một đối xích $\tilde X$ với giá trị trong $A$. Theo quy tắc cho $\delta$ trong Chương 1, $d\tilde X$ là một đối chu trình của $\delta(x)$. Đối xích $\tilde X \cup Y$ nâng $X \cup Y$, và $d(\tilde X \cup Y) = d\tilde X \cup Y$ theo phần 1. Với thứ tự kia, $d(Y \cup \tilde X) = (-1)^qY \cup d\tilde X$.

*Phần 4.* Cho $F$ là giải thức bar. Phức $F \otimes F$ trên $\mathbb{Z}$, với tác động chéo của $G$, gồm các $G$-môđun tự do: $G$ tác động tự do lên tập $G^{p+1} \times G^{q+1}$, tập này là một cơ sở của $F_p \otimes F_q$. Cấu xạ $F \to \mathbb{Z}$ là một tương đương đồng luân của các phức nhóm abel, và $F \otimes F \to \mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$ cũng vậy. Vậy $F \otimes F$ là một giải thức tự do của $\mathbb{Z}$. Ánh xạ
$$ \Delta(g_0, \dots, g_n) = \sum_{p=0}^{n} (g_0, \dots, g_p) \otimes (g_p, \dots, g_n) $$
là một cấu xạ phức $F \to F \otimes F$, theo phép tính của phần 1. Phép đổi chỗ $\tau(a \otimes b) = (-1)^{pq} b \otimes a$ với $a \in F_p$ và $b \in F_q$ cũng vậy. Các cấu xạ $\Delta$ và $\tau\Delta$ nâng ánh xạ đồng nhất của $\mathbb{Z}$, nên chúng đồng luân (@thm:resl-comparison). Cho $X$ và $Y$ là các đối chu trình. Khi đó $Y \otimes X$, bằng $0$ ngoài $F_q \otimes F_p$, là một đối chu trình trên $F \otimes F$, và $Y \cup X = (Y \otimes X)\Delta$. Vậy $t(Y \cup X)$ có cùng lớp với
$$ t(Y \otimes X)\tau\Delta = (-1)^{pq}(X \otimes Y)\Delta = (-1)^{pq} X \cup Y . $$

*Phần 5.* Quy tắc thứ nhất đúng với các đối xích. Với quy tắc thứ hai, cho $Z$ là $H$-tuyến tính và $Y$ là $G$-tuyến tính. Khi đó $g(Z \otimes Y)(g^{-1}c' \otimes g^{-1}c'') = gZ(g^{-1}c') \otimes Y(c'')$ với mỗi số hạng $c' \otimes c''$ của $\Delta(c)$ với $c \in F_{p+q}$. Tổng trên $g$ cho $\operatorname{Tr}(Z \cup Y) = \operatorname{Tr}(Z) \cup Y$.
:::

Cho $R$ là một vành giao hoán mà $G$ tác động lên bằng các tự đẳng cấu vành. Khi đó phép nhân $R \otimes R \to R$ làm cho $H^\ast(G, R) = \bigoplus_n H^n(G, R)$ thành một vành phân bậc, và trong đó $yx = (-1)^{pq}xy$.

::: proposition prop:grco-cyclic-ring (Vành đối đồng điều của một nhóm cyclic) {lean="none: phát biểu dùng tích cup trên đối đồng điều nhóm, mà Mathlib không có"}
$H^\ast(C_n, \mathbb{Z}) = \mathbb{Z}[t]/(nt)$ với một phần tử sinh $t$ bậc $2$. Với mọi $C_n$-môđun $A$ và $i \geq 1$, $x \mapsto t \cup x$ là một đẳng cấu $H^i(C_n, A) \to H^{i+2}(C_n, A)$.
:::

::: proof
Cho $G = C_n$. Dãy khớp $0 \to \mathbb{Z} \xrightarrow{N} \mathbb{Z}[G] \xrightarrow{s-1} \mathbb{Z}[G] \xrightarrow{\varepsilon} \mathbb{Z} \to 0$ từ @thm:grco-cyclic gồm các nhóm abel tự do. Nó được ghép từ hai dãy khớp ngắn có số hạng giữa là $\mathbb{Z}[G]$, và chúng vẫn khớp sau $\otimes A$. Ánh xạ $g \otimes a \mapsto g \otimes g^{-1}a$ là một đẳng cấu từ $\mathbb{Z}[G] \otimes A$ đến cùng nhóm đó với tác động chỉ trên nhân tử thứ nhất. Vì $G$ hữu hạn, môđun này là $\operatorname{Coind}_1^GA$, và đối đồng điều của nó bằng $0$ ở các bậc dương. Vậy hai đồng cấu nối
$$ H^i(G, A) \xrightarrow{\ \delta\ } H^{i+1}(G, I_G \otimes A) \xrightarrow{\ \delta\ } H^{i+2}(G, A) $$
là các đẳng cấu với $i \geq 1$, và chúng là toàn ánh với $i = 0$. Cho $t = \delta\delta(1) \in H^2(G, \mathbb{Z})$. Theo phần 3 của @prop:grco-cup-rules, $\delta\delta(x) = \delta\delta(1 \cup x) = t \cup x$. Với $A = \mathbb{Z}$, ánh xạ $\mathbb{Z} = H^0 \to H^2 \cong \mathbb{Z}/n$ là toàn ánh, nên $t$ sinh ra $H^2$. Khi đó $t^i$ sinh ra $H^{2i} \cong \mathbb{Z}/n$ với mọi $i \geq 1$, và các bậc lẻ bằng $0$.
:::

## Nhóm profinite

Một *nhóm profinite* là một giới hạn $G = \varprojlim G_i$ của các nhóm hữu hạn. Nó có tôpô trong đó các hạt nhân của các ánh xạ $G \to G_i$ và các giao hữu hạn của chúng là một cơ sở lân cận của $1$. Vậy các nhóm con chuẩn tắc mở $U$ tạo thành một cơ sở như vậy, và mỗi $G/U$ là hữu hạn. Nhóm này compact, vì nó là một tập con đóng của một tích các tập hữu hạn. Ngoài ra $G = \varprojlim G/U$: ánh xạ từ $G$ đến giới hạn này là đơn ánh, vì giao của mọi $U$ là $1$. Nó là toàn ánh, vì ảnh của nó compact và trù mật. Hai ví dụ là $\widehat{\mathbb{Z}} = \varprojlim \mathbb{Z}/n$ (@fig:grco-profinite) và nhóm Galois của một mở rộng Galois vô hạn.

::: definition def:grco-discrete (Môđun rời rạc) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $G$ là một nhóm profinite. Một **$G$-môđun rời rạc** là một $G$-môđun $A$ trong đó nhóm con ổn định của mỗi phần tử là mở. Cho $C^n_c(G, A)$ là nhóm các hàm *liên tục* $G^n \to A$, trong đó $A$ có tôpô rời rạc. Đối đồng điều của phức $C^\bullet_c(G, A)$ với vi phân @eq:grco-cochain là $H^n(G, A)$. Tác động $G \times A \to A$ là liên tục, vì các nhóm con ổn định là mở. Vậy vi phân của một hàm liên tục là liên tục.
:::

Một môđun là rời rạc đúng khi $A = \bigcup_U A^U$ trên các $U$ chuẩn tắc mở. Với một nhóm profinite, ký hiệu $H^n(G, A)$ luôn có nghĩa này. Nếu $G$ hữu hạn, nó là ký hiệu cũ.

::: theorem thm:grco-profinite (Đối đồng điều của một nhóm profinite) {lean="none: phát biểu dùng đối đồng điều của các nhóm profinite với các môđun rời rạc, mà Mathlib không có"}
Cho $G$ là một nhóm profinite và $A$ là một $G$-môđun rời rạc.

1. $H^n(G, A) = \varinjlim_U H^n(G/U, A^U)$ trên các nhóm con chuẩn tắc mở $U$, với các ánh xạ hợp thành một đối xích với $G/V \to G/U$ khi $V \subseteq U$.
2. Các hàm tử $A \mapsto H^n(G, A)$ là các hàm tử dẫn xuất của $A \mapsto A^G$ trên phạm trù các $G$-môđun rời rạc.
:::

::: proof
*Phần 1.* Một đối xích của $G/U$ với giá trị trong $A^U$ cho một hàm liên tục trên $G^n$. Ta chỉ ra rằng mỗi hàm liên tục $f\colon G^n \to A$ đều có được theo cách này. Quanh mỗi điểm $x \in G^n$ có một nhóm con chuẩn tắc mở $V$ sao cho $f$ là hằng trên $xV^n$. Theo tính compact, hữu hạn tập $x_iV_i^n$ phủ $G^n$. Vậy $f$ có hữu hạn giá trị. Cho $U$ là một nhóm con chuẩn tắc mở nằm trong mọi $V_i$ và trong các nhóm con ổn định của các giá trị này. Nếu $x \in x_iV_i^n$, thì $xU^n \subseteq x_iV_i^n$, nên $f$ là hằng trên $xU^n$, và các giá trị của nó nằm trong $A^U$. Vậy $C^n_c(G, A)$ là hợp của các nhóm $C^n(G/U, A^U)$, và nó là một đối giới hạn lọc. Đối đồng điều giao hoán với các đối giới hạn lọc (@prop:lexh-filtered).

*Phần 2.* Cho $0 \to A \to B \to C \to 0$ là một dãy khớp các môđun rời rạc. Dãy $0 \to C^n_c(G, A) \to C^n_c(G, B) \to C^n_c(G, C) \to 0$ là khớp: hợp thành một hàm liên tục đến $C$ với một ánh xạ tập hợp bất kỳ $C \to B$ chọn các nghịch ảnh. Vậy các $H^n(G, -)$ tạo thành một $\delta$-hàm tử, và $H^0(G, A) = A^G$.

Cho $C(G, A)$ là môđun các hàm liên tục $\varphi\colon G \to A$ với $(g\varphi)(x) = \varphi(xg)$. Theo phần 1 với $n = 1$, mỗi $\varphi$ là hằng trên các lớp kề của một nhóm con chuẩn tắc mở $U$ nào đó, nên $U$ cố định nó, và môđun là rời rạc. Ánh xạ $a \mapsto (x \mapsto xa)$ nhúng $A$ vào $C(G, A)$. Với $f \in C^n_c(G, C(G, A))$ có $n \geq 1$, đặt
$$ (\sigma f)(g_1, \dots, g_{n-1})(x) = f(x, g_1, \dots, g_{n-1})(1) . $$
Theo phần 1 có một nhóm con chuẩn tắc mở $U$ sao cho $f$ là hằng trên các lớp kề của $U^n$. Vậy $\sigma f$ là một hàm liên tục với giá trị trong $C(G, A)$. Trong $\sigma(df)(g_1, \dots, g_n)(x) = (df)(x, g_1, \dots, g_n)(1)$ số hạng đầu là $(xf(g_1, \dots, g_n))(1) = f(g_1, \dots, g_n)(x)$. Các số hạng khác là các số hạng của $-d(\sigma f)(g_1, \dots, g_n)(x)$. Vậy $d\sigma + \sigma d = 1$ ở các bậc dương, và $H^n(G, C(G, A)) = 0$ với $n \geq 1$. Vậy $\delta$-hàm tử này xóa được ở các bậc dương.

Nếu $I$ là một $G$-môđun nội xạ, thì $\bigcup_U I^U$ là nội xạ trong phạm trù các môđun rời rạc, vì $I \mapsto \bigcup_U I^U$ là liên hợp phải của phép nhúng (@prop:resl-adjoint). Vậy phạm trù này có đủ vật nội xạ, và @cor:drvf-universal cho khẳng định.
:::

::: figure fig:grco-profinite {fig=a10-grco-profinite width=0.95}
Các nhóm thương hữu hạn của $\widehat{\mathbb{Z}}$: các nhóm $\mathbb{Z}/2$, $\mathbb{Z}/4$, $\mathbb{Z}/8$ là các vòng có $2$, $4$ và $8$ điểm. Một hàm liên tục trên giới hạn đã nhận các giá trị của nó ngay trên một vòng. Các điểm có màu cho thấy một hàm như vậy trên $\mathbb{Z}/4$ và ảnh kéo lùi của nó đến $\mathbb{Z}/8$.
:::

Theo @cor:grco-annihilate, các nhóm $H^n(G, A)$ với $n \geq 1$ gồm các phần tử cấp hữu hạn. Vậy $H^n(G, \mathbb{Q}) = 0$ với môđun tầm thường $\mathbb{Q}$, và $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ cho
$$ H^2(G, \mathbb{Z}) \cong H^1(G, \mathbb{Q}/\mathbb{Z}) = \operatorname{Hom}_c(G, \mathbb{Q}/\mathbb{Z}) , $$ {#eq:grco-characters}
nhóm các đồng cấu liên tục. Với $G = \widehat{\mathbb{Z}}$ đây là $\mathbb{Q}/\mathbb{Z}$, vì một đồng cấu như vậy được cho bởi giá trị của nó tại $1$. Nhóm vô hạn $\mathbb{Z}$ có $H^2(\mathbb{Z}, \mathbb{Z}) = 0$. Vậy đối đồng điều của $\widehat{\mathbb{Z}}$ và của nhóm con trù mật $\mathbb{Z}$ của nó khác nhau.

::: check chk:grco-cup
1. Cho $x \in H^1(G, \mathbb{Z})$. Vì sao $2(x \cup x) = 0$?
2. $x \mapsto t \cup x$ có phải cũng là một đẳng cấu $H^0(C_n, A) \to H^2(C_n, A)$ không?
3. Tìm $H^1(\widehat{\mathbb{Z}}, \mathbb{Z}/n)$ với tác động tầm thường.
:::
