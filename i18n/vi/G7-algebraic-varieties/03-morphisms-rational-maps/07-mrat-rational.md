---
title: "Ánh xạ hữu tỉ"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/07-mrat-rational.md
source_hash: "43879bd3"
translator: agent
reviewed_by: ""
---

## Các ánh xạ xác định gần như khắp nơi

Phép chiếu $[x : y : z] \mapsto [x : y]$ không xác định tại $[0 : 0 : 1]$, và ở đó không có công thức nào khác giúp được. Ta vẫn muốn làm việc với nó. Trên một đa tạp bất khả quy điều này không gây hại: hai tập mở khác rỗng luôn gặp nhau, và một cấu xạ được xác định bởi các giá trị của nó trên một tập mở khác rỗng.

::: definition def:mrat-rational-map (Ánh xạ hữu tỉ) {lean="none: Mathlib has no rational maps of quasi-projective varieties as classes of morphisms on open sets"}
Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy và $Y$ là một đa tạp tựa xạ ảnh bất kỳ. Xét các cặp $(U, \varphi)$ gồm một tập mở khác rỗng $U \subseteq X$ và một cấu xạ $\varphi : U \to Y$. Hai cặp $(U, \varphi)$ và $(V, \psi)$ là tương đương nếu $\varphi = \psi$ trên $U \cap V$. Một **ánh xạ hữu tỉ** $X \dashrightarrow Y$ là một lớp tương đương các cặp như vậy. Một *hàm hữu tỉ* trên $X$ là một ánh xạ hữu tỉ $X \dashrightarrow \mathbb{A}^1$.
:::

Quan hệ này có tính bắc cầu. Nếu $\varphi = \psi$ trên $U \cap V$ và $\psi = \chi$ trên $V \cap W$ thì $\varphi = \chi$ trên $U \cap V \cap W$. Tập này trù mật trong $U \cap W$, nên $\varphi = \chi$ trên $U \cap W$ theo @prop:mrat-graph.

::: definition def:mrat-domain (Miền xác định) {lean="none: Mathlib has no rational maps of quasi-projective varieties, so their domains of definition have no statement there"}
Cho $\varphi : X \dashrightarrow Y$ là một ánh xạ hữu tỉ. Khi đó **miền xác định của ánh xạ hữu tỉ** này là hợp của các tập mở $U$ của *mọi* cặp $(U, \varphi_U)$ trong lớp của nó. Ta viết $\operatorname{dom} \varphi$.
:::

Các cấu xạ $\varphi_U$ bằng nhau ở chỗ chúng chồng lên nhau, nên cùng nhau chúng lập thành một cấu xạ $\operatorname{dom} \varphi \to Y$. Đó là đại diện lớn nhất. Để tìm miền xác định, một công thức là không đủ. Mọi đại diện đều được tính, như ánh xạ của @sec:mrat-opening từ đường tròn đến $\mathbb{P}^1$ cho thấy. Miền xác định của nó là toàn bộ đường tròn.

::: example ex:mrat-domain (Miền xác định của x/y trên mặt nón xw = yz)
Cho $X = V(xw - yz) \subseteq \mathbb{A}^4$, là bất khả quy: đa thức $xw - yz$ là tuyến tính theo $x$ với các hệ số nguyên tố cùng nhau $w$ và $-yz$, nên nó bất khả quy. Cho $f$ là hàm hữu tỉ $x/y = z/w$ của @ex:mrat-two-formulas. Miền xác định của nó chứa $U = D(y) \cup D(w)$. Nó không chứa điểm nào khác. Trước hết cho $p = (a, 0, b, 0)$ với $a \ne 0$ hoặc $b \ne 0$. Hàm hữu tỉ $g = y/x = w/z$ là chính quy gần $p$ với $g(p) = 0$. Nếu $f$ là chính quy tại $p$ thì $fg = 1$ gần $p$, nhưng $f(p)g(p) = 0$. Các điểm $p$ loại này có gốc tọa độ trong bao đóng của chúng, và phần bù của miền xác định là đóng. Vậy gốc tọa độ cũng không nằm trong miền xác định, và $\operatorname{dom} f = U$.
:::

## Trường hàm

::: definition def:mrat-function-field (Trường hàm) {lean="none: Mathlib has no rational functions on a quasi-projective variety, so the function field as a set of classes of functions is not there"}
Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy. Khi đó **trường hàm của đa tạp** $X$ là tập $k(X)$ các hàm hữu tỉ trên $X$, với tổng và tích của các hàm.
:::

Nó là một trường: nếu $f \ne 0$ thì $1/f$ là chính quy trên tập mở khác rỗng nơi $f$ là chính quy và khác $0$. Theo phần 3 của mệnh đề tiếp theo ta có thể tính $k(X)$ trên một tập mở afin.

::: proposition prop:mrat-function-field (Tính trường hàm) {lean="none: Mathlib has no function field of a quasi-projective variety, so its identification with the field of fractions of k[X] has no statement there"}
1. Nếu $X$ là afin và bất khả quy thì $k(X)$ là trường các thương của $k[X]$.
2. Nếu $X \subseteq \mathbb{P}^n$ là bất khả quy và xạ ảnh thì $k(X)$ là tập các thương $G/H$ của các dạng cùng bậc với $H \notin I(X)$, trong đó $G/H = G'/H'$ nếu $GH' - G'H \in I(X)$.
3. Nếu $X$ là bất khả quy và tựa xạ ảnh và $U \subseteq X$ là mở và khác rỗng thì $k(U) = k(X)$.
:::

::: proof
1. Vì $X$ bất khả quy, $k[X]$ là một miền nguyên. Một phân thức $g/h$ với $h \ne 0$ là một hàm chính quy trên $D(h) \ne \emptyset$. Nó bằng $0$ với tư cách một hàm hữu tỉ chỉ khi $g = 0$, theo @lem:mrat-continuous. Mọi hàm hữu tỉ là một thương $g/h$ trên một tập mở khác rỗng nào đó, theo @def:mrat-regular.
2. Theo @def:mrat-regular mọi hàm hữu tỉ là một thương như vậy trên một tập mở khác rỗng. Hai thương bằng nhau trên một tập trù mật khi và chỉ khi $GH' - G'H$ triệt tiêu trên một tập con trù mật của $X$, và khi đó nó triệt tiêu trên $X$.
3. Theo @def:mrat-rational-map một hàm hữu tỉ không thay đổi khi ta hạn chế nó trên một tập mở khác rỗng nhỏ hơn. Một tập con mở khác rỗng của $U$ là một tập con như vậy của $X$, nên cả hai trường gồm cùng các lớp.
:::

Vậy $k(\mathbb{A}^n) = k(\mathbb{P}^n) = k(x_1, \dots, x_n)$, với $x_i/x_0$ ở vị trí của $x_i$ cho $\mathbb{P}^n$. Trong mọi trường hợp $k(X)$ là một mở rộng hữu hạn sinh của $k$. Các vành địa phương $\mathcal{O}_{X,p}$ là các vành con của $k(X)$: chúng chứa các hàm mà miền xác định chứa $p$.

## Ánh xạ trội và các mở rộng trường

Không phải lúc nào cũng hợp được các ánh xạ hữu tỉ, vì ảnh của ánh xạ thứ nhất có thể nằm ngoài miền xác định của ánh xạ thứ hai. Một ánh xạ có ảnh trù mật không gặp vấn đề này.

::: definition def:mrat-dominant (Ánh xạ hữu tỉ trội) {lean="none: Mathlib has no rational maps of quasi-projective varieties, so dominant rational maps have no statement there"}
Một ánh xạ hữu tỉ $\varphi : X \dashrightarrow Y$ là một **ánh xạ hữu tỉ trội** nếu ảnh của $\operatorname{dom} \varphi$ trù mật trong $Y$.
:::

Nếu $X$ bất khả quy và $\varphi$ trội thì $Y$ bất khả quy, vì nó là bao đóng của một tập bất khả quy. Với một ánh xạ hữu tỉ $\psi : Y \dashrightarrow Z$ ảnh của $\varphi$ gặp $\operatorname{dom} \psi$. Vậy hợp $\psi \circ \varphi$ xác định trên một tập con mở khác rỗng của $X$. Nếu $\psi$ cũng trội thì $\psi \circ \varphi$ cũng vậy. Lý do là ảnh của $\varphi$ gặp tập mở $\operatorname{dom} \psi$ trong một tập con trù mật, và ánh xạ liên tục $\psi$ chuyển nó thành một tập con trù mật của $Z$. Nói riêng một hàm hữu tỉ $g$ trên $Y$ có một kéo lùi $\varphi^*g = g \circ \varphi$ trong $k(X)$. Điều này cho một đồng cấu $k$-đại số $\varphi^* : k(Y) \to k(X)$. Nó là đơn ánh, vì $k(Y)$ là một trường.

::: theorem thm:mrat-function-fields (Ánh xạ hữu tỉ và trường hàm) {lean="none: Mathlib has no rational maps and no function fields of quasi-projective varieties, so the bijection with homomorphisms of fields has no statement there"}
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh bất khả quy. Ánh xạ $\varphi \mapsto \varphi^*$ là một song ánh từ các ánh xạ hữu tỉ trội $X \dashrightarrow Y$ đến các đồng cấu $k$-đại số $k(Y) \to k(X)$. Nó thỏa mãn $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$.
:::

::: proof
Công thức cuối cùng là $h \circ (\psi \circ \varphi) = (h \circ \psi) \circ \varphi$. Cả các trường hàm lẫn các ánh xạ hữu tỉ trội đều không thay đổi khi ta thay $Y$ bằng một tập con mở khác rỗng. Vậy ta có thể giả sử rằng $Y$ là một tập con đóng của một $\mathbb{A}^m$ nào đó (@prop:mrat-affine-basis). Cho $y_1, \dots, y_m \in k[Y]$ là các tọa độ.

*Đơn ánh.* Các tọa độ của $\varphi$ trên miền xác định của nó là các hàm hữu tỉ $\varphi^*y_1, \dots, \varphi^*y_m$. Vậy $\varphi^*$ xác định $\varphi$.

*Toàn ánh.* Cho $\alpha : k(Y) \to k(X)$ là một đồng cấu $k$-đại số. Mỗi hàm trong số hữu hạn hàm hữu tỉ $\alpha(y_1), \dots, \alpha(y_m)$ là chính quy trên một tập con mở khác rỗng của $X$. Cho $U$ là giao của các tập này. Nó khác rỗng, vì $X$ bất khả quy. Đại số $k[Y]$ được sinh bởi các $y_i$, nên $\alpha$ chuyển nó vào $\mathcal{O}_X(U)$. Theo @prop:mrat-to-affine có một cấu xạ $\varphi : U \to Y$ với $\varphi^*g = \alpha(g)$ với mọi $g \in k[Y]$.

Ta chứng tỏ rằng $\varphi$ trội. Nếu một hàm $g \in k[Y]$ triệt tiêu trên $\varphi(U)$ thì $\alpha(g) = \varphi^*g = 0$. Đồng cấu $\alpha$ là đơn ánh, vì $k(Y)$ là một trường. Vậy $g = 0$. Do đó không có tập đóng nào khác $Y$ chứa $\varphi(U)$. Cuối cùng $\varphi^*$ và $\alpha$ bằng nhau trên $k[Y]$, và khi đó cũng bằng nhau trên các phân thức.
:::

Chẳng hạn ánh xạ $t \mapsto t^2$ từ $\mathbb{A}^1$ đến chính nó là trội, và kéo lùi của nó chuyển $k(t)$ lên $k(t^2)$. Đây không phải là toàn bộ $k(t)$, nên ánh xạ không có nghịch đảo hữu tỉ.

Các mũi tên đổi chiều, như trong @thm:avar-pullback (@fig:mrat-triangle). Các đồng cấu vành $k[Y] \to k[X]$ ứng với các ánh xạ đa thức, và các đồng cấu trường $k(Y) \to k(X)$ ứng với các ánh xạ hữu tỉ trội.

::: figure fig:mrat-triangle {fig=g7-mrat-triangle width=0.8}
Các ánh xạ hữu tỉ trội $X \dashrightarrow Y \dashrightarrow Z$ và các đồng cấu của các trường hàm. Các ánh xạ ở trên và các kéo lùi của chúng ở dưới. Các mũi tên dài là các hợp.
:::

## Đa tạp song hữu tỉ

::: definition def:mrat-birational (Tương đương song hữu tỉ) {lean="none: Mathlib has no rational maps of quasi-projective varieties and no composition of them, so birational equivalences have no statement there"}
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh bất khả quy. Một **tương đương song hữu tỉ** là một ánh xạ hữu tỉ trội $\varphi : X \dashrightarrow Y$ sao cho có một ánh xạ hữu tỉ trội $\psi : Y \dashrightarrow X$ với $\psi \circ \varphi = \mathrm{id}_X$ và $\varphi \circ \psi = \mathrm{id}_Y$ với tư cách các ánh xạ hữu tỉ. Nếu có một ánh xạ như vậy thì $X$ và $Y$ là *song hữu tỉ*.
:::

::: corollary cor:mrat-birational (Ba cách để song hữu tỉ) {lean="none: Mathlib has no rational maps and no function fields of quasi-projective varieties, so the three conditions have no statement there"}
Với các đa tạp tựa xạ ảnh bất khả quy $X$ và $Y$ các điều sau là tương đương.

1. $X$ và $Y$ là song hữu tỉ.
2. Các trường $k(X)$ và $k(Y)$ là đẳng cấu với tư cách các $k$-đại số.
3. Có các tập mở khác rỗng $U \subseteq X$ và $V \subseteq Y$ đẳng cấu với nhau.
:::

::: proof
Theo @thm:mrat-function-fields, 1 và 2 là tương đương, và 3 suy ra 2 vì $k(U) = k(X)$ và $k(V) = k(Y)$ (@prop:mrat-function-field). Giả sử 1, và cho $\varphi : X_1 \to Y$ và $\psi : Y_1 \to X$ là các ánh xạ trên các miền xác định của chúng. Đặt
$$ U = \{ p \in X_1 : \varphi(p) \in Y_1 \} , \qquad V = \{ q \in Y_1 : \psi(q) \in X_1 \} . $$
Các tập này là mở và khác rỗng. Trên $U$ cấu xạ $\psi \circ \varphi$ trùng với ánh xạ đồng nhất trên một tập trù mật, nên $\psi(\varphi(p)) = p$ với mọi $p \in U$. Khi đó $\psi(\varphi(p)) \in X_1$, nên $\varphi(p) \in V$. Do đó $\varphi(U) \subseteq V$, và tương tự $\psi(V) \subseteq U$ và $\varphi \circ \psi = \mathrm{id}_V$. Vậy $\varphi : U \to V$ là một đẳng cấu.
:::

::: pitfall pit:mrat-open-sets (Song hữu tỉ không phải là đẳng cấu)
Các đa tạp song hữu tỉ có thể có các điểm khác nhau và các tôpô khác nhau. Chẳng hạn $\mathbb{A}^2$ và $\mathbb{P}^2$ là song hữu tỉ, và $\mathbb{A}^1$ và đường bậc ba có điểm lùi cũng vậy. Một tương đương song hữu tỉ cũng có thể chuyển cả một đường cong thành một điểm, như trong mục tiếp theo.
:::

::: check chk:mrat-rational
1. Miền xác định của hàm hữu tỉ $x/y$ trên $\mathbb{A}^2$ là gì? Miền xác định của $[x : y] : \mathbb{A}^2 \dashrightarrow \mathbb{P}^1$ là gì?
2. Ánh xạ hữu tỉ trội $\mathbb{A}^1 \dashrightarrow \mathbb{A}^1$ nào ứng với đồng cấu $k(x) \to k(t)$ với $x \mapsto t + 1/t$?
3. Phép nhúng $\mathbb{A}^1 \to \mathbb{A}^2$, $t \mapsto (t, 0)$, là một ánh xạ hữu tỉ. Vì sao hàm $x/y$ không có kéo lùi qua nó?
:::
