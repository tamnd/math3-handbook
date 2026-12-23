---
title: "Các tích"
source: content/G7-algebraic-varieties/01-affine-varieties/06-avar-products.md
source_hash: "931fae87"
translator: agent
reviewed_by: ""
---

Mặt phẳng là tích của hai đường thẳng. Với các đa tạp $X \subseteq \mathbb{A}^n$ và $Y \subseteq \mathbb{A}^m$, tập các cặp $X \times Y$ nằm trong $\mathbb{A}^{n + m}$, và nó lại là một đa tạp.

## Tích và vành của nó

::: definition def:avar-product (Tích của các đa tạp)
Cho $X \subseteq \mathbb{A}^n$ và $Y \subseteq \mathbb{A}^m$ là các đa tạp afin. Đa tạp $X \times Y$, **tích của các đa tạp** này, là tập các điểm $(p, q) \in \mathbb{A}^{n + m}$ với $p \in X$ và $q \in Y$, với tôpô Zariski của $\mathbb{A}^{n + m}$.
:::

::: lean def:avar-product
:::

Cho $x_1, \dots, x_n$ là các tọa độ của $\mathbb{A}^n$ và $y_1, \dots, y_m$ là các tọa độ của $\mathbb{A}^m$. Tập $X \times Y$ là đóng trong $\mathbb{A}^{n + m}$: nó là tập không điểm của các đa thức thuộc $I(X)$ theo các $x_i$ và các đa thức thuộc $I(Y)$ theo các $y_j$. Các phép chiếu xuống $X$ và xuống $Y$ là các ánh xạ đa thức. Một ánh xạ đa thức từ một đa tạp $Z$ đến $X \times Y$ cũng là một cặp ánh xạ đa thức $Z \to X$ và $Z \to Y$, vì các tọa độ của nó là các tọa độ của hai ánh xạ đó.

Những hàm nào sống trên $X \times Y$? Từ $f \in k[X]$ và $g \in k[Y]$ ta được hàm $(p, q) \mapsto f(p)g(q)$. Các tổng của những hàm như vậy cho mọi hàm đa thức, vì một đơn thức theo các $x_i$ và $y_j$ là một đơn thức theo các $x_i$ nhân với một đơn thức theo các $y_j$. Các tổng này tạo thành tích tensor.

::: proposition prop:avar-product-ring (Vành tọa độ của một tích) {lean="none: Mathlib has no coordinate ring of a product of affine varieties as sets of points, so the isomorphism with the tensor product has no statement there"}
Cho $X$ và $Y$ là các đa tạp afin. Có một đẳng cấu $k$-đại số
$$ \tau : k[X] \otimes_k k[Y] \to k[X \times Y] , \qquad \tau(f \otimes g)(p, q) = f(p)\,g(q) . $$ {#eq:avar-product-ring}
:::

::: proof
Hai phép chiếu cho các đồng cấu $k[X] \to k[X \times Y]$ và $k[Y] \to k[X \times Y]$ của các $k$-đại số. Theo A6, @thm:tnsm-algebra, có đúng một đồng cấu $k$-đại số $\tau$ đưa $f \otimes g$ đến tích của các ảnh của $f$ và $g$. Nó là toàn ánh, vì $k[X \times Y]$ được sinh bởi các hàm tọa độ $x_i = \tau(x_i \otimes 1)$ và $y_j = \tau(1 \otimes y_j)$. Việc $\tau$ là đơn ánh là @exr:avar-product-ring.
:::

Vì thế $k[X] \otimes_k k[Y]$ là một vành các hàm, và nó không có phần tử lũy linh nào ngoài $0$.

## Các tích bất khả quy

::: theorem thm:avar-product (Tích của các đa tạp bất khả quy) {lean="none: Mathlib has no irreducibility of a product of affine varieties in the Zariski topology of k^(n + m), which is not the product topology"}
Cho $X$ và $Y$ là các đa tạp afin bất khả quy. Khi đó $X \times Y$ là bất khả quy.
:::

::: proof
Tích này khác rỗng. Cho $X \times Y = Z_1 \cup Z_2$ với các tập con đóng $Z_1$ và $Z_2$.

1. *Mỗi bản sao của $X$ nằm trong một trong hai tập.* Cho $q \in Y$. Ánh xạ $X \to X \times Y$, $p \mapsto (p, q)$, là một ánh xạ đa thức, nên nó liên tục. Do đó $X$ là hợp của các tập đóng $\{p : (p, q) \in Z_1\}$ và $\{p : (p, q) \in Z_2\}$. Vì $X$ là bất khả quy, một trong hai tập đó là $X$. Vậy $X \times \{q\} \subseteq Z_1$ hoặc $X \times \{q\} \subseteq Z_2$.
2. *Các điểm $q$ thuộc mỗi loại tạo thành một tập đóng.* Với $i = 1, 2$ cho $Y_i = \{ q \in Y : X \times \{q\} \subseteq Z_i \}$. Khi đó
$$ Y_i = \bigcap_{p \in X} \{ q \in Y : (p, q) \in Z_i \} . $$
Với $p$ cố định ánh xạ $Y \to X \times Y$, $q \mapsto (p, q)$, là liên tục. Vậy mỗi tập trong giao này là đóng, và $Y_i$ là đóng.
3. *Một loại là đủ.* Theo bước 1, $Y = Y_1 \cup Y_2$. Vì $Y$ là bất khả quy, $Y = Y_i$ với một $i$ nào đó. Khi đó $X \times Y \subseteq Z_i$.
:::

::: corollary cor:avar-tensor-domain (Tích tensor của các miền nguyên) {lean="none: Mathlib does not have that the tensor product of two finitely generated domains over an algebraically closed field is a domain"}
Cho $A$ và $B$ là các $k$-đại số hữu hạn sinh và là các miền nguyên, với $k$ đóng đại số. Khi đó $A \otimes_k B$ là một miền nguyên.
:::

::: proof
Như trong @sec:avar-maps, $A \cong k[X]$ và $B \cong k[Y]$ với các đa tạp afin $X$ và $Y$, là bất khả quy theo @thm:avar-dictionary. Theo @prop:avar-product-ring và @thm:avar-product, $A \otimes_k B \cong k[X \times Y]$ là một miền nguyên.
:::

Hệ quả này không còn đúng trên $\mathbb{R}$: vành $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ đẳng cấu với $\mathbb{C} \times \mathbb{C}$ (A6, @prop:tnsm-cc), nên nó có các ước của không.

Nếu $X$ và $Y$ là khả quy với các thành phần $X_i$ và $Y_j$ thì $X \times Y$ là hợp của các tập đóng $X_i \times Y_j$. Chúng là bất khả quy theo định lý, và không tập nào chứa một tập khác. Vậy chúng là các thành phần của $X \times Y$.

## Tôpô của một tích

Trên tích của hai không gian tôpô có tôpô tích, trong đó các tập $U \times W$ với $U$ và $W$ mở tạo thành một cơ sở (G1, @def:spq-product). Tôpô Zariski trên $X \times Y$ chứa các tập này, vì $U \times W$ là giao của các nghịch ảnh của $U$ và $W$ qua các phép chiếu. Vậy nó mịn hơn tôpô tích. Với $\mathbb{A}^2 = \mathbb{A}^1 \times \mathbb{A}^1$ nó mịn hơn thực sự.

Một tập con mở khác rỗng của $\mathbb{A}^1$ là đường thẳng bỏ đi hữu hạn điểm. Vậy một tập mở cơ sở $U \times W$ của tôpô tích là mặt phẳng bỏ đi hữu hạn đường thẳng đứng và nằm ngang. Đường chéo $\Delta = V(x - y) \subseteq \mathbb{A}^2$ là đóng trong tôpô Zariski. Nếu nó đóng trong tôpô tích thì quanh mỗi điểm ngoài $\Delta$ sẽ có một tập $U \times W$ không gặp $\Delta$. @fig:avar-product cho thấy điều gì xảy ra, và @exr:avar-diagonal tìm mọi tập đóng của tôpô tích.

::: figure fig:avar-product {fig=g7-avar-product width=0.95}
Trái: đường chéo $x = y$ và một điểm $p$ ngoài nó. Phải: một tập mở cơ sở của tôpô tích chứa $p$ là mặt phẳng bỏ đi các đường nét đứt. Nó chỉ thiếu hữu hạn điểm của đường chéo (các chấm rỗng).
:::

Đường chéo có ích cho mọi đa tạp $X \subseteq \mathbb{A}^n$. Tập $\Delta_X = \{(p, p)\} \subseteq X \times X$ là đóng, với các phương trình $x_i = y_i$. Một không gian tôpô là Hausdorff khi và chỉ khi đường chéo của nó đóng trong tôpô tích (G1, @exr:spq-hausdorff-product). Ở đây $X$ hiếm khi là Hausdorff, nhưng đường chéo của nó đóng trong tôpô mịn hơn.

::: proposition prop:avar-agree (Các ánh xạ trùng nhau trên một tập trù mật) {lean="none: Mathlib has no polynomial maps between affine varieties as sets of points with the Zariski topology, so the closed set where two maps agree has no statement there"}
Cho $\varphi, \psi : X \to Y$ là các ánh xạ đa thức. Tập các điểm $p \in X$ với $\varphi(p) = \psi(p)$ là đóng trong $X$. Vậy nếu $\varphi$ và $\psi$ trùng nhau trên một tập con trù mật của $X$ thì $\varphi = \psi$.
:::

::: proof
Ánh xạ $p \mapsto (\varphi(p), \psi(p))$ từ $X$ đến $Y \times Y$ là một ánh xạ đa thức, và tập đang xét là nghịch ảnh của tập đóng $\Delta_Y$. Một tập con trù mật có bao đóng là $X$.
:::

::: check chk:avar-products
1. Tìm vành tọa độ và các thành phần của $V(xy) \times \mathbb{A}^1$.
2. Cho $Z \subseteq X$ và $W \subseteq Y$ là các tập con đóng. $Z \times W$ có đóng trong tôpô tích của $X \times Y$ không?
3. Đa thức $x^2 - y^3$ là bất khả quy trong $k[x, y]$. Vì sao điều này chứng tỏ rằng $k[x, y]/(x^2 - y^3) \otimes_k k[z, w]/(z^2 - w^3)$ là một miền nguyên?
:::
