---
title: "Nhóm phủ phổ dụng"
source: content/G12-lie-groups/04-lie-correspondence/03-lcor-universal-cover.md
source_hash: "e87e040a"
translator: agent
reviewed_by: ""
---

Ánh xạ $\rho \colon SU(2) \to SO(3)$ là một [[covering-map|ánh xạ phủ]] và là một đồng cấu, và $SU(2)$ đơn liên. Ta chứng minh rằng mỗi nhóm Lie liên thông $G$ có một phép phủ như vậy. [[universal-cover|Phủ phổ dụng]] của G5 là một không gian; ở đây nó trở thành một nhóm.

## Các đồng cấu là phép phủ

::: lemma lem:lcor-covering-hom (Các đồng cấu có vi phân song ánh) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $G$ và $H$ là các nhóm Lie liên thông, và cho $F \colon G \to H$ là một đồng cấu giữa các nhóm Lie sao cho $dF_e \colon \mathfrak{g} \to \mathfrak{h}$ là song ánh.

1. $F$ là toàn ánh, và $\ker F$ là một nhóm con rời rạc của tâm của $G$.
2. $F$ là một ánh xạ phủ.
3. Nếu $H$ đơn liên thì $F$ là một đẳng cấu.
:::

::: proof
1\. Hạng của $F$ như nhau tại mỗi điểm (@prop:gliea-constant-rank), nên $F$ là một vi phôi địa phương. Ảnh của nó là một nhóm con mở của nhóm liên thông $H$, nên ảnh đó là $H$ (@prop:gliea-components). Cho $N = \ker F$. Vì $F$ là đơn ánh ở gần $e$, có một lân cận của $e$ chỉ giao $N$ tại $e$, nên $N$ rời rạc. Một nhóm con chuẩn tắc rời rạc của một nhóm liên thông nằm trong tâm, cũng theo @prop:gliea-components.

2\. Cho $W$ là một lân cận mở của $e$ sao cho $F$ là một vi phôi từ $W$ lên một tập mở, và sao cho $w^{-1}w' \in N$ với $w, w' \in W$ chỉ xảy ra khi $w = w'$. Cho $y = F(x)$. Nếu $F(z) \in yF(W)$ thì $F(z) = F(xw)$ với một $w \in W$ nào đó, nên $z = xwn$ với $n \in N$. Vì $n$ nằm trong tâm,
$$ F^{-1}(yF(W)) = \bigcup_{n \in N} nxW . $$
Các tập mở này rời nhau: nếu $nxw = n'xw'$ thì $w^{-1}w' = n(n')^{-1} \in N$, nên $w = w'$ và $n = n'$. Và $F$ biến mỗi tập trong số đó vi phôi lên $yF(W)$. Vậy $yF(W)$ được phủ đều.

3\. Cho $n \in N$, và cho $\gamma$ là một đường trong $G$ từ $e$ đến $n$. Khi đó $F \circ \gamma$ là một vòng tại $e$. Vì $H$ đơn liên, nó đồng luân với vòng hằng khi giữ cố định các đầu mút. Vậy phép nâng $\gamma$ của nó kết thúc tại cùng điểm với đường hằng tại $e$ (@cor:covr-path-homotopy). Do đó $n = e$. Vậy $F$ là đơn ánh, toàn ánh và là một vi phôi địa phương, nên nó là một đẳng cấu.
:::

## Phủ xem như một nhóm

Cho $G$ là một nhóm Lie liên thông. Là một đa tạp, nó liên thông đường, liên thông đường địa phương và [[semilocally-simply-connected|nửa địa phương đơn liên]]. Vậy nó có một phủ phổ dụng $p \colon \widetilde G \to G$ theo @thm:covr-universal: một ánh xạ phủ với $\widetilde G$ đơn liên.

::: theorem thm:lcor-universal-cover-group (Nhóm phủ phổ dụng) {lean="none: Mathlib không có phủ phổ dụng của một không gian"}
Cho $G$ là một nhóm Lie liên thông, $p \colon \widetilde G \to G$ là phủ phổ dụng của nó, và $\tilde e$ là một điểm của $\widetilde G$ với $p(\tilde e) = e$.

1. Không gian tôpô $\widetilde G$ có đúng một cấu trúc nhóm Lie với phần tử đơn vị $\tilde e$ mà với nó $p$ là một đồng cấu và là một vi phôi địa phương. Vậy $dp_{\tilde e}$ là một đẳng cấu giữa các đại số Lie.
2. Hạt nhân của $p$ là một nhóm con rời rạc của tâm của $\widetilde G$.
3. Với một vòng $\gamma$ trong $G$ tại $e$, cho $\tilde\gamma$ là phép nâng của nó bắt đầu tại $\tilde e$. Khi đó $[\gamma] \mapsto \tilde\gamma(1)$ là một đẳng cấu từ $\pi_1(G, e)$ đến $\ker p$.
4. Nếu $p' \colon G' \to G$ là một đồng cấu giữa các nhóm Lie với $G'$ đơn liên và $dp'$ là song ánh thì có đúng một đẳng cấu $f \colon \widetilde G \to G'$ với $p' \circ f = p$.
:::

Ta gọi $\widetilde G$ với cấu trúc này là **nhóm phủ phổ dụng** của $G$. Kế hoạch của chứng minh là nâng phép nhân và phép nghịch đảo của $G$. Các luật của nhóm đúng vì một phép nâng được xác định bởi giá trị của nó tại một điểm.

::: proof
*Bước 1: phép nhân.* Các không gian $\widetilde G \times \widetilde G$ và $\widetilde G \times \widetilde G \times \widetilde G$ đơn liên (@prop:fgrp-product) và liên thông đường địa phương. Theo @cor:covr-simply-connected-lift, ánh xạ liên tục $(x, y) \mapsto p(x)p(y)$ có đúng một phép nâng $\tilde m \colon \widetilde G \times \widetilde G \to \widetilde G$ với $\tilde m(\tilde e, \tilde e) = \tilde e$. Vậy $p(\tilde m(x, y)) = p(x)p(y)$. Theo cùng cách, $x \mapsto p(x)^{-1}$ có một phép nâng $\tilde\iota$ với $\tilde\iota(\tilde e) = \tilde e$.

*Bước 2: các luật của nhóm.* Các ánh xạ $(x, y, z) \mapsto \tilde m(\tilde m(x, y), z)$ và $(x, y, z) \mapsto \tilde m(x, \tilde m(y, z))$ là các phép nâng của cùng ánh xạ $(x, y, z) \mapsto p(x)p(y)p(z)$, và chúng trùng nhau tại $(\tilde e, \tilde e, \tilde e)$. Hai phép nâng trên một không gian liên thông mà trùng nhau tại một điểm thì bằng nhau (@prop:covr-unique-lift). Vậy $\tilde m$ kết hợp. Các ánh xạ $x \mapsto \tilde m(x, \tilde e)$, $x \mapsto \tilde m(\tilde e, x)$ và $x \mapsto x$ là các phép nâng của $p$ giữ $\tilde e$ cố định, nên chúng bằng nhau. Các ánh xạ $x \mapsto \tilde m(x, \tilde\iota(x))$ và $x \mapsto \tilde m(\tilde\iota(x), x)$ là các phép nâng của ánh xạ hằng $e$ có giá trị $\tilde e$ tại $\tilde e$, nên chúng là hằng. Do đó $\widetilde G$ là một nhóm với phép nhân và phép nghịch đảo liên tục, và $p$ là một đồng cấu.

*Bước 3: cấu trúc trơn.* Là một phủ của một không gian Hausdorff, $\widetilde G$ là Hausdorff. Mỗi điểm có một lân cận mở mà $p$ biến đồng phôi lên miền của một bản đồ của $G$. Các ánh xạ này, tiếp theo là các bản đồ của $G$, là các bản đồ của $\widetilde G$. Các ánh xạ chuyển của chúng là các ánh xạ chuyển của $G$, nên chúng trơn.

Ta cần một cơ sở đếm được. Cho $K$ là một lân cận compact của $\tilde e$ với $K = K^{-1}$. Hợp của các tập $K^j$ gồm các tích của $j$ phần tử của $K$ là một nhóm con mở, nên nó cũng đóng, và nó là $\widetilde G$ vì $\widetilde G$ liên thông. Mỗi $K^j$ compact, nên hữu hạn miền của các bản đồ phủ nó. Vậy đếm được miền phủ $\widetilde G$, và mỗi miền có một cơ sở đếm được.

Với cấu trúc này, $p$ là một vi phôi địa phương. Ở gần mỗi điểm, $\tilde m$ là $(x, y) \mapsto p(x)p(y)$ tiếp theo là một nghịch đảo địa phương của $p$. Vậy $\tilde m$ trơn, và theo cùng cách $\tilde\iota$ cũng vậy.

*Bước 4: tính duy nhất.* Trong mọi cấu trúc như ở phần 1, phép nhân và phép nghịch đảo là các phép nâng có giá trị $\tilde e$ tại $\tilde e$, nên chúng là $\tilde m$ và $\tilde\iota$. Các bản đồ được cố định vì $p$ là một vi phôi địa phương. Điều này chứng minh phần 1. Phần 2 là @lem:lcor-covering-hom.

*Bước 5: phần 3.* Ánh xạ được định nghĩa tốt, vì các vòng đồng luân có các phép nâng với cùng điểm cuối (@cor:covr-path-homotopy). Nó là toàn ánh: với $x \in \ker p$, lấy một đường từ $\tilde e$ đến $x$ và chiếu nó xuống. Nó là đơn ánh: nếu $\tilde\gamma(1) = \tilde e$ thì $\tilde\gamma$ là một vòng trong một không gian đơn liên, nên nó có thể co lại được, và $p$ mang đồng luân ấy xuống $G$. Bây giờ cho $\gamma$ và $\delta$ là hai vòng và $a = \tilde\gamma(1) \in \ker p$. Phép nâng của đường chạy trước hết dọc theo $\gamma$ rồi dọc theo $\delta$ là $\tilde\gamma$ tiếp theo là $a\tilde\delta$, vì $p(a\tilde\delta(t)) = \delta(t)$. Nó kết thúc tại $a\tilde\delta(1) = \tilde\gamma(1)\tilde\delta(1)$. Vậy ánh xạ là một đồng cấu.

*Bước 6: phần 4.* Theo @lem:lcor-covering-hom, ánh xạ $p'$ là một phép phủ, nên $p$ có đúng một phép nâng $f \colon \widetilde G \to G'$ với $p' \circ f = p$ và $f(\tilde e) = e'$, ở đó $e'$ là phần tử đơn vị của $G'$. Các ánh xạ $(x, y) \mapsto f(xy)$ và $(x, y) \mapsto f(x)f(y)$ là các phép nâng của cùng một ánh xạ và trùng nhau tại $(\tilde e, \tilde e)$, nên $f$ là một đồng cấu. Ở gần $\tilde e$, nó là $p$ tiếp theo là một nghịch đảo địa phương của $p'$. Vậy nó trơn và $df$ là song ánh, và $f$ là một đẳng cấu theo phần 3 của @lem:lcor-covering-hom.
:::

@fig:lcor-cover cho thấy ví dụ đầu tiên, nhóm đường tròn và nhóm phủ phổ dụng $\mathbb{R}$ của nó.

::: figure fig:lcor-cover {fig=g12-lcor-cover width=1.0}
(a) Phép phủ phổ dụng $p(t) = e^{it}$ của đường tròn, với $\mathbb{R}$ được vẽ thành một đường xoắn ốc nằm trên đường tròn. Các điểm nằm trên $1$ là hạt nhân $2\pi\mathbb{Z}$. (b) Cũng hạt nhân ấy trên đường thẳng. Một vòng chạy $k$ lần quanh đường tròn được nâng thành một đường từ $0$ đến $2\pi k$. Sau vòng $\gamma$ với $k = 2$ và vòng $\delta$ với $k = -1$, phép nâng ở tại $4\pi - 2\pi = 2\pi$.
:::

::: proposition prop:lcor-pi1-abelian (Các nhóm cơ bản của các nhóm Lie) {lean="none: Mathlib có nhóm cơ bản của một không gian, nhưng không có kết quả rằng nhóm này là abel khi không gian là một nhóm tôpô"}
Cho $G$ là một nhóm Lie liên thông. Khi đó $\pi_1(G, e)$ giao hoán. Với hai vòng $\gamma$ và $\delta$ tại $e$, vòng $t \mapsto \gamma(t)\delta(t)$ thuộc lớp $[\gamma][\delta]$.
:::

::: proof
Theo @thm:lcor-universal-cover-group, nhóm $\pi_1(G, e)$ đẳng cấu với một nhóm con của tâm của $\widetilde G$. Phép nâng của $t \mapsto \gamma(t)\delta(t)$ từ $\tilde e$ là $t \mapsto \tilde\gamma(t)\tilde\delta(t)$, vì $p$ là một đồng cấu. Điểm cuối của nó là $\tilde\gamma(1)\tilde\delta(1)$, tức là ảnh của $[\gamma][\delta]$.
:::

Vậy một mặt có giống $2$ hay một hình số tám, với các nhóm cơ bản không giao hoán, không thể là một nhóm Lie. Mệnh đề cũng cho cách tính: để nhân các lớp, hãy nhân các vòng.

::: example ex:lcor-un-cover (Nhóm phủ phổ dụng của $U(n)$)
Cho $n \ge 1$ và cho $p \colon SU(n) \times \mathbb{R} \to U(n)$, $p(A, t) = e^{it}A$. Đây là một đồng cấu, vì các vô hướng giao hoán với các ma trận. Vi phân $(X, s) \mapsto X + isI$ của nó là song ánh, vì $Y \in \mathfrak{u}(n)$ là $\big(Y - \frac1n(\operatorname{tr} Y)I\big) + \frac1n(\operatorname{tr} Y)I$ và $\operatorname{tr} Y \in i\mathbb{R}$. Nhóm $SU(n)$ đơn liên (@thm:gsub-pi1-classical), nên $SU(n) \times \mathbb{R}$ đơn liên. Theo @thm:lcor-universal-cover-group, nó là nhóm phủ phổ dụng của $U(n)$.

Hạt nhân gồm các cặp $(e^{-it}I, t)$ với $\det(e^{-it}I) = e^{-int} = 1$, tức là $t = 2\pi k/n$ với $k \in \mathbb{Z}$. Vậy
$$ \ker p = \{ (e^{-2\pi ik/n}I, 2\pi k/n) : k \in \mathbb{Z} \} \cong \mathbb{Z} , $$
và $\pi_1(U(n)) \cong \mathbb{Z}$, như trong @thm:gsub-pi1-classical. Với $n \ge 2$, phần tử sinh không nằm trong nhân tử $\mathbb{R}$.
:::

::: check chk:lcor-universal-cover
1. Tìm nhóm phủ phổ dụng của xuyến $\mathbb{R}^n/\mathbb{Z}^n$ và hạt nhân.
2. Nhóm $O(3)$ không liên thông. Giả thiết nào của @thm:lcor-universal-cover-group không đúng, và chứng minh dùng nó ở đâu?
3. Không gian $\mathbb{R}^2$ bỏ đi hai điểm có thể là một nhóm Lie không?
:::
