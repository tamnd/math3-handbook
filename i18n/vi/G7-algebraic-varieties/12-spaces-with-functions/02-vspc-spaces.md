---
title: "Không gian với các hàm"
source: content/G7-algebraic-varieties/12-spaces-with-functions/02-vspc-spaces.md
source_hash: "996584f4"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Trên một đa tạp tựa xạ ảnh, tính chính quy là một tính chất địa phương. Một thu hẹp của một hàm chính quy là chính quy. Các hàm chính quy trên các tập mở nhỏ mà trùng nhau thì dán được với nhau, và $1/f$ chính quy ở nơi $f$ không có không điểm. Bây giờ ta lấy ba điều này làm định nghĩa.

::: definition def:vspc-space (Không gian với các hàm)
Một **không gian với các hàm** là một không gian tôpô $X$ cùng với một tập $\mathcal{O}_X(U)$ gồm các hàm $U \to k$ cho mỗi tập mở $U \subseteq X$. Mỗi $\mathcal{O}_X(U)$ là một $k$-đại số với tổng và tích của các hàm, nó chứa các hằng, và ba điều kiện sau đúng.

1. *Thu hẹp.* Nếu $f \in \mathcal{O}_X(U)$ và $V \subseteq U$ là mở thì $f|_V \in \mathcal{O}_X(V)$.
2. *Các mảnh địa phương.* Cho $U = \bigcup_i U_i$ với các tập mở $U_i$, và cho $f : U \to k$ là một hàm với $f|_{U_i} \in \mathcal{O}_X(U_i)$ với mọi $i$. Khi đó $f \in \mathcal{O}_X(U)$.
3. *Nghịch đảo.* Nếu $f \in \mathcal{O}_X(U)$ thì $D(f) = \{ p \in U : f(p) \ne 0 \}$ là mở, và $1/f \in \mathcal{O}_X(D(f))$.

Các phần tử của $\mathcal{O}_X(U)$ là các *hàm chính quy* trên $U$.
:::

::: lean def:vspc-space
:::

Một *cấu xạ giữa các không gian với các hàm* $\varphi : X \to Y$ là một ánh xạ liên tục với $f \circ \varphi \in \mathcal{O}_X(\varphi^{-1}(V))$ với mọi tập mở $V \subseteq Y$ và mọi $f \in \mathcal{O}_Y(V)$. Như trước, ta viết $\varphi^*f = f \circ \varphi$. Ánh xạ đồng nhất là cấu xạ, và hợp thành của các cấu xạ cũng là cấu xạ. Một đẳng cấu là một cấu xạ song ánh mà ánh xạ ngược cũng là một cấu xạ. Theo điều kiện 2, một ánh xạ là một cấu xạ nếu các thu hẹp của nó lên các tập của một phủ mở của $X$ là các cấu xạ.

Trong @fig:vspc-restriction ta thấy hai điều kiện đầu.

::: figure fig:vspc-restriction {fig=g7-vspc-restriction width=0.8}
Các hàm chính quy trên đường thẳng bỏ đi $a$, trên đường thẳng bỏ đi $b$ và trên hợp của hai tập mở đó. Thu hẹp của $f$ lên $U_i$ là $f_i$. Ngược lại, $f_1$ và $f_2$ trùng nhau trên $U_1 \cap U_2$, nên chúng là các mảnh của một hàm $f$.
:::

Ta cần hai loại ví dụ.

- *Các đa tạp tựa xạ ảnh.* Cho $X$ là tựa xạ ảnh với các hàm chính quy của nó (@def:mrat-regular). Các điều kiện 1 và 2 đúng vì định nghĩa nói về các lân cận của các điểm. Nếu $f = G/H$ trên một tập mở thì $1/f = H/G$ ở nơi $G \ne 0$, và cùng với @lem:mrat-continuous điều này cho điều kiện 3.
- *Các tập con.* Cho $X$ là một không gian với các hàm và $Z \subseteq X$ là một tập con bất kỳ, với tôpô con. Gọi $\mathcal{O}_Z(W)$ là tập các hàm trên $W$ mà gần mỗi điểm của $W$ là thu hẹp của các hàm chính quy trên các tập mở của $X$. Khi đó $Z$ là một không gian với các hàm. Một ánh xạ $T \to Z$ là một cấu xạ đúng khi nó là một cấu xạ vào $X$, vì các hàm trên $Z$ là các thu hẹp một cách địa phương. Với $Z$ mở ta có $\mathcal{O}_Z(W) = \mathcal{O}_X(W)$. Đây là cấu trúc mà ta dùng trên mọi tập con mở và mọi tập con đóng.

::: proposition prop:vspc-same-morphisms (Các cấu xạ cũ) {lean="none: the Lean files define spaces with functions, but Mathlib has no structure of one on a quasi-projective variety to compare the two kinds of morphisms"}
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh và $\varphi : X \to Y$ là một ánh xạ. Các điều sau tương đương.

1. Ánh xạ $\varphi$ là một cấu xạ của các đa tạp theo nghĩa của @def:mrat-morphism.
2. Ánh xạ $\varphi$ là một cấu xạ của các không gian với các hàm $X$ và $Y$.
3. Mỗi $p \in X$ có một lân cận mở $U$ mà $\varphi$ gửi vào một tập con mở afin $V \subseteq Y$, và các tọa độ của $\varphi : U \to V \subseteq \mathbb{A}^m$ là các hàm chính quy trên $U$.
:::

Chứng minh là @exr:vspc-same-morphisms. Nói riêng, một đa tạp tựa xạ ảnh được xác định bởi các hàm chính quy của nó, sai khác một đẳng cấu.

## Cấu xạ vào một đa tạp afin

Trong mục này, một đa tạp afin $Y$ là một tập con đóng của một $\mathbb{A}^n$ nào đó với các hàm chính quy của nó. Mệnh đề tiếp theo mở rộng @prop:mrat-to-affine cho mọi không gian với các hàm. Nó là lý do của điều kiện 3.

::: proposition prop:vspc-to-affine (Ánh xạ vào một đa tạp afin) {lean="none: the Lean files define spaces with functions, but Mathlib has no morphisms of them to affine varieties as sets of points, so this bijection has no statement there"}
Cho $X$ là một không gian với các hàm và $Y \subseteq \mathbb{A}^n$ là một đa tạp afin.

1. Một ánh xạ $\varphi = (\varphi_1, \dots, \varphi_n) : X \to Y$ là một cấu xạ khi và chỉ khi $\varphi_1, \dots, \varphi_n \in \mathcal{O}_X(X)$.
2. Ánh xạ $\varphi \mapsto \varphi^*$ là một song ánh từ các cấu xạ $X \to Y$ đến các đồng cấu của các $k$-đại số $k[Y] \to \mathcal{O}_X(X)$.
:::

::: proof
1. Các hàm $\varphi_i$ là các kéo lùi của các tọa độ $y_i$. Vậy chúng chính quy nếu $\varphi$ là một cấu xạ. Ngược lại, cho mọi $\varphi_i$ chính quy. Với $g \in k[Y]$, hàm $g \circ \varphi$ là một đa thức theo các $\varphi_i$, nên nó thuộc $\mathcal{O}_X(X)$. Tập $\varphi^{-1}(D(g)) = D(g \circ \varphi)$ là mở theo điều kiện 3. Các tập $D(g)$ là một cơ sở của tôpô của $Y$, nên $\varphi$ liên tục. Bây giờ cho $f \in \mathcal{O}_Y(V)$. Theo @thm:mrat-affine-regular, $V$ được phủ bởi các tập $D(h)$ với $h \in k[Y]$ mà trên đó $f = g/h^m$ với một $g \in k[Y]$ nào đó. Trên $\varphi^{-1}(D(h)) = D(h \circ \varphi)$, hàm $f \circ \varphi$ là tích của $g \circ \varphi$ và một lũy thừa của $1/(h \circ \varphi)$. Theo điều kiện 3 nó chính quy tại đó, và theo điều kiện 2 nó chính quy trên $\varphi^{-1}(V)$.
2. Các tọa độ của $\varphi$ là $\varphi^*(y_i)$, nên $\varphi$ được xác định bởi $\varphi^*$. Cho $\alpha : k[Y] \to \mathcal{O}_X(X)$ là một đồng cấu, và đặt $\varphi = (\alpha(y_1), \dots, \alpha(y_n))$. Với một đa thức $g$ của $n$ biến, ta được $g \circ \varphi = \alpha(g|_Y)$. Nếu $g$ triệt tiêu trên $Y$ thì $g \circ \varphi = 0$. Vậy $\varphi$ gửi $X$ vào $Y$. Theo phần 1 nó là một cấu xạ, và $\varphi^* = \alpha$.
:::

::: pitfall pit:vspc-inverses (Điều kiện thứ ba là cần thiết)
Cho $X$ là đường thẳng với tôpô Zariski, và chỉ gọi các đa thức là chính quy, trên mọi tập mở khác rỗng. Các điều kiện 1 và 2 đúng, vì hai đa thức trùng nhau trên một tập mở khác rỗng thì bằng nhau. Ánh xạ đồng nhất của $k[t]$ là một đồng cấu $k[\mathbb{A}^1] \to \mathcal{O}_X(X)$. Nhưng ánh xạ đồng nhất $X \to \mathbb{A}^1$ không phải là một cấu xạ, vì hàm $1/t$ trên $D(t)$ không chính quy trên $X$. Điều kiện 3 loại trừ không gian $X$ này.
:::

::: check chk:vspc-spaces
1. Cho $X$ là một tập với tôpô rời rạc, và cho mọi hàm đều chính quy. Ba điều kiện có đúng không? Những ánh xạ nào giữa hai không gian như thế là các cấu xạ?
2. Cho $X$ là một không gian với các hàm. Chứng tỏ rằng một hàm chính quy trên $X$ cũng chính là một cấu xạ $X \to \mathbb{A}^1$.
3. Trong đường tròn $S = V(x^2 + y^2 - 1) \subseteq \mathbb{A}^2$, cho $Z$ là một tập ba điểm. Các hàm chính quy trên $Z$ là gì?
:::
