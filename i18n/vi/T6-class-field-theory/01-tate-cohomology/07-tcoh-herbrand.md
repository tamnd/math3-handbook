---
title: "Thương Herbrand"
source: content/T6-class-field-theory/01-tate-cohomology/07-tcoh-herbrand.md
source_hash: "cd8dfef7"
translator: agent
reviewed_by: ""
---

Với một nhóm cyclic, các nhóm Tate của một môđun là hai nhóm, $\widehat{H}^0$ và $\widehat{H}^1$. Cấp của chúng thường khó tìm riêng từng cái. Thương của hai cấp dễ tìm hơn. Nó có tính nhân đối với dãy khớp, nó bằng $1$ với các môđun hữu hạn, và với một dàn, nó chỉ phụ thuộc vào biểu diễn thực. Lý thuyết trường lớp dùng nó cho các phần tử khả nghịch và cho các idele, trong Chương 7.

Trong mục này $G$ là nhóm cyclic cấp $n$ với phần tử sinh $\sigma$, và $N = N_G$. Chữ $h$ chỉ thương Herbrand, không chỉ một phần tử của một nhóm con.

::: definition def:tcoh-herbrand (Thương Herbrand) {lean="none: Mathlib không có thương Herbrand"}
Cho $M$ là một $G$-môđun sao cho $\widehat{H}^0(G, M)$ và $\widehat{H}^1(G, M)$ là hữu hạn. **Thương Herbrand** của $M$ là
$$ h(M) = \frac{\lvert \widehat{H}^0(G, M) \rvert}{\lvert \widehat{H}^1(G, M) \rvert} = \frac{\lvert M^G/NM \rvert}{\lvert \ker(N)/(\sigma - 1)M \rvert} . $$ {#eq:tcoh-herbrand}
:::

Dạng thứ hai đến từ @thm:tcoh-periodic. Nó không phụ thuộc vào $\sigma$, vì $(\sigma - 1)M = I_GM$ theo @eq:tcoh-cyclic-ig. Theo tính tuần hoàn, $h(M)$ cũng là thương của cấp của $\widehat{H}^{2q}$ và cấp của $\widehat{H}^{2q+1}$ với mọi $q$.

::: example ex:tcoh-herbrand-first (Các giá trị đầu tiên)
Với $\mathbb{Z}$ có tác động tầm thường, $\widehat{H}^0 = \mathbb{Z}/n$ và $\widehat{H}^1 = 0$ theo @ex:tcoh-cyclic-integers, nên $h(\mathbb{Z}) = n$. Với $\mathbb{Z}[G]$, cả hai nhóm đều bằng $0$ theo @prop:tcoh-induced-trivial, nên $h(\mathbb{Z}[G]) = 1$. Với $n = 2$ và môđun $\mathbb{Z}^-$ của Mục 1, nhóm bất biến bằng $0$, nên $\widehat{H}^0 = 0$. Chuẩn $1 + \sigma$ tác động như $0$, nên $\ker N = \mathbb{Z}$, và $(\sigma - 1)\mathbb{Z}^- = 2\mathbb{Z}$. Vậy $\widehat{H}^1 = \mathbb{Z}/2$ và $h(\mathbb{Z}^-) = 1/2$.
:::

## Dãy khớp và môđun hữu hạn

::: proposition prop:tcoh-herbrand-exact (Thương Herbrand có tính nhân) {lean="none: Mathlib không có thương Herbrand"}
Cho $0 \to A \to B \to C \to 0$ là một dãy khớp các $G$-môđun. Nếu hai trong ba thương $h(A)$, $h(B)$ và $h(C)$ được xác định, thì thương thứ ba được xác định, và
$$ h(B) = h(A)\, h(C) . $$ {#eq:tcoh-herbrand-exact}
:::

::: proof
Đánh số sáu nhóm của lục giác @eq:tcoh-hexagon là $G_1, \dots, G_6$, theo thứ tự của nó, nên $G_1 = \widehat{H}^0(G, A)$ và $G_6 = \widehat{H}^1(G, C)$. Các chỉ số được lấy theo môđun $6$. Mỗi $G_k$ nằm trong một dãy khớp $G_{k-1} \to G_k \to G_{k+1}$ với hai nhóm kề nó.

Nếu các nhóm của hai trong ba môđun là hữu hạn, thì mỗi nhóm của môđun thứ ba nằm giữa hai nhóm hữu hạn trong một dãy như vậy. Một nhóm $G_k$ nằm giữa hai nhóm hữu hạn là hữu hạn: ảnh của nó trong $G_{k+1}$ là hữu hạn, và hạt nhân là ảnh của $G_{k-1}$, nên cũng hữu hạn. Vậy cả sáu nhóm đều hữu hạn.

Cho $I_k$ là ảnh của $G_k \to G_{k+1}$. Theo tính khớp, hạt nhân của $G_k \to G_{k+1}$ là $I_{k-1}$, nên $\lvert G_k \rvert = \lvert I_{k-1} \rvert\, \lvert I_k \rvert$. Do đó
$$ \lvert G_1 \rvert\, \lvert G_3 \rvert\, \lvert G_5 \rvert = \prod_{k=1}^{6} \lvert I_k \rvert = \lvert G_2 \rvert\, \lvert G_4 \rvert\, \lvert G_6 \rvert . $$
Đây là $\lvert \widehat{H}^0(A) \rvert\, \lvert \widehat{H}^0(C) \rvert\, \lvert \widehat{H}^1(B) \rvert = \lvert \widehat{H}^0(B) \rvert\, \lvert \widehat{H}^1(A) \rvert\, \lvert \widehat{H}^1(C) \rvert$, tức là @eq:tcoh-herbrand-exact.
:::

::: proposition prop:tcoh-herbrand-finite (Môđun hữu hạn) {lean="none: Mathlib không có thương Herbrand"}
Nếu $M$ hữu hạn, thì $h(M) = 1$.
:::

::: proof
Ánh xạ $\sigma - 1\colon M \to M$ có hạt nhân $M^G$ và ảnh $(\sigma - 1)M$. Vậy $\lvert M \rvert = \lvert M^G \rvert\, \lvert (\sigma - 1)M \rvert$. Cũng vậy, $N\colon M \to M$ cho $\lvert M \rvert = \lvert \ker N \rvert\, \lvert NM \rvert$. Vậy
$$ \lvert \widehat{H}^1(G, M) \rvert = \frac{\lvert \ker N \rvert}{\lvert (\sigma - 1)M \rvert} = \frac{\lvert M \rvert / \lvert NM \rvert}{\lvert M \rvert / \lvert M^G \rvert} = \frac{\lvert M^G \rvert}{\lvert NM \rvert} = \lvert \widehat{H}^0(G, M) \rvert . $$
:::

::: corollary cor:tcoh-herbrand-finite-index (Hạt nhân và đối hạt nhân hữu hạn) {lean="none: Mathlib không có thương Herbrand"}
Cho $\varphi\colon M \to M'$ là một đồng cấu các $G$-môđun với hạt nhân hữu hạn và đối hạt nhân hữu hạn. Nếu $h(M)$ hoặc $h(M')$ được xác định, thì cả hai đều được xác định, và $h(M) = h(M')$.
:::

::: proof
Áp dụng @prop:tcoh-herbrand-exact cho $0 \to \ker\varphi \to M \to \varphi(M) \to 0$ và cho $0 \to \varphi(M) \to M' \to \operatorname{coker}\varphi \to 0$. Các môđun ở hai đầu của các dãy này là hữu hạn, nên thương của chúng bằng $1$ theo @prop:tcoh-herbrand-finite. Vậy $h(M) = h(\varphi(M)) = h(M')$, và mỗi thương trong số này được xác định khi một trong chúng được xác định.
:::

Nếu $M$ là hữu hạn sinh như một nhóm abel, thì $h(M)$ được xác định. Thật vậy, $\widehat{H}^0$ và $\widehat{H}^1$ là các thương con của $M$, nên chúng hữu hạn sinh, và $n$ triệt tiêu chúng theo @cor:tcoh-killed. Một nhóm abel hữu hạn sinh bị $n$ triệt tiêu là hữu hạn.

## Dàn

Một *dàn* đối với $G$ là một $G$-môđun tự do có hạng hữu hạn như một nhóm abel. Với một dàn $M$, ta viết $M_{\mathbb{Q}} = M \otimes \mathbb{Q}$ và $M_{\mathbb{R}} = M \otimes \mathbb{R}$. Sau khi chọn một cơ sở, $M = \mathbb{Z}^r$, và $\sigma$ tác động bằng một ma trận nguyên khả nghịch $A$.

::: theorem thm:tcoh-herbrand-lattice (Thương Herbrand của một dàn) {lean="none: Mathlib không có thương Herbrand"}
Cho $M$ và $M'$ là các dàn đối với $G$ sao cho $M_{\mathbb{R}} \cong M'_{\mathbb{R}}$ như các $\mathbb{R}[G]$-môđun. Khi đó $h(M) = h(M')$.
:::

::: proof
Kế hoạch trong bốn dòng:

1. Các ánh xạ $G$-tuyến tính $M_{\mathbb{Q}} \to M'_{\mathbb{Q}}$ tạo thành một $\mathbb{Q}$-không gian $V$, và một $\mathbb{Q}$-cơ sở của $V$ cũng là một $\mathbb{R}$-cơ sở của các ánh xạ $G$-tuyến tính thực.
2. Định thức là một đa thức theo các tọa độ đối với cơ sở này, và nó khác $0$ tại một điểm thực.
3. Vậy nó khác $0$ tại một điểm hữu tỉ, và điểm này cho một đẳng cấu $G$-tuyến tính $\varphi\colon M_{\mathbb{Q}} \to M'_{\mathbb{Q}}$.
4. Một bội nguyên của $\varphi$ ánh xạ $M$ vào $M'$ với đối hạt nhân hữu hạn, và @cor:tcoh-herbrand-finite-index hoàn tất chứng minh.

*Bước 1.* Chọn các cơ sở, nên $M = \mathbb{Z}^r$ và $M' = \mathbb{Z}^{s}$, với các ma trận nguyên $A$ và $B$ của $\sigma$. Vì $M_{\mathbb{R}} \cong M'_{\mathbb{R}}$, ta có $r = s$. Một ánh xạ tuyến tính cho bởi một ma trận $Y$ cỡ $r \times r$ là $G$-tuyến tính khi và chỉ khi $YA = BY$, vì $\sigma$ sinh ra $G$. Đây là một hệ $r^2$ phương trình tuyến tính thuần nhất theo các phần tử của $Y$, với hệ số nguyên. Đưa nó về dạng bậc thang rút gọn theo hàng bằng phép khử Gauss trên $\mathbb{Q}$. Cùng dạng đó đúng trên $\mathbb{R}$, vì các phép biến đổi là như nhau. Đặt một biến tự do bằng $1$ và các biến tự do khác bằng $0$ cho một nghiệm với mỗi biến tự do. Các nghiệm $Y_1, \dots, Y_d$ này có các phần tử hữu tỉ, và chúng tạo thành một cơ sở của tập nghiệm trên $\mathbb{Q}$ và cũng trên $\mathbb{R}$.

*Bước 2.* Cho $D(t_1, \dots, t_d) = \det(t_1Y_1 + \dots + t_dY_d)$, một đa thức với hệ số hữu tỉ. Theo Bước 1, một đẳng cấu $M_{\mathbb{R}} \to M'_{\mathbb{R}}$ các $\mathbb{R}[G]$-môđun có ma trận $\sum_i a_iY_i$ với $a \in \mathbb{R}^d$, và $D(a) \neq 0$. Vậy $D$ không phải là đa thức không.

*Bước 3.* Theo @lem:tcoh-nonzero-value với trường vô hạn $\mathbb{Q}$, có $b \in \mathbb{Q}^d$ với $D(b) \neq 0$. Vậy $Y = \sum_i b_iY_i$ là một ma trận hữu tỉ khả nghịch với $YA = BY$.

*Bước 4.* Chọn một số nguyên $m \geq 1$ sao cho $mY$ có các phần tử nguyên. Khi đó $\varphi = mY$ ánh xạ $\mathbb{Z}^r$ vào $\mathbb{Z}^r$, nó là $G$-tuyến tính, và $\det\varphi \neq 0$. Vậy $\varphi\colon M \to M'$ là đơn ánh. Theo @thm:fab-smith, đối hạt nhân của nó là một tổng các nhóm $\mathbb{Z}/d_i$ với $d_1 \cdots d_r = \lvert \det\varphi \rvert \neq 0$, nên nó hữu hạn. Theo @cor:tcoh-herbrand-finite-index, $h(M) = h(M')$.
:::

Chứng minh không dùng đặc trưng nào của $G$. Nó chỉ dùng hai điều: một hệ tuyến tính hữu tỉ có một cơ sở hữu tỉ của tập nghiệm thực, và một đa thức khác $0$ có một giá trị hữu tỉ khác $0$.

::: pitfall pit:tcoh-herbrand-real (Biểu diễn thực phải trùng nhau)
Riêng các hạng không quyết định $h$. Với $n = 2$, các dàn $\mathbb{Z}$ và $\mathbb{Z}^-$ đều có hạng $1$, nhưng $h(\mathbb{Z}) = 2$ và $h(\mathbb{Z}^-) = 1/2$. Ở đây $\sigma$ tác động trên $\mathbb{R}$ như $1$ và trên $\mathbb{R}^-$ như $-1$, nên các môđun thực không đẳng cấu.
:::

## Phần tử khả nghịch của các vành bậc hai

Cho $K$ là một trường bậc hai, $G = \{1, \sigma\}$ là nhóm Galois của nó trên $\mathbb{Q}$, và $E$ là nhóm các phần tử khả nghịch của vành các số nguyên $\mathcal{O}_K$ của $K$, viết theo lối nhân. Khi đó $E^G = \{\pm 1\}$, chuẩn là $N(u) = u\,\sigma(u)$, và $(\sigma - 1)E$ là nhóm các thương $\sigma(u)/u$.

::: example ex:tcoh-units-gaussian (Các phần tử khả nghịch của vành các số nguyên Gauss)
Cho $E = \mathbb{Z}[i]^\times = \{\pm 1, \pm i\}$ với phép liên hợp phức. Mọi phần tử khả nghịch có $N(u) = u\bar u = 1$, nên $NE = \{1\}$ và $\ker N = E$. Các thương $\bar u/u$ bằng $1$ với $u = \pm 1$ và bằng $-1$ với $u = \pm i$. Vậy
$$ \widehat{H}^0(G, E) = \{\pm 1\}/\{1\} \cong \mathbb{Z}/2 , \qquad \widehat{H}^1(G, E) = E/\{\pm 1\} \cong \mathbb{Z}/2 , $$
và $h(E) = 1$, như @prop:tcoh-herbrand-finite nói cho một môđun hữu hạn.
:::

::: example ex:tcoh-units-sqrt2 (Các phần tử khả nghịch của vành của căn bậc hai của hai)
Cho $E = \mathbb{Z}[\sqrt 2]^\times$, với $\sigma(\sqrt 2) = -\sqrt 2$. Theo @prop:qfld-units với biệt thức $8$, mọi phần tử khả nghịch là $\pm\varepsilon^k$ với $\varepsilon = 1 + \sqrt 2$. Vì $N(\varepsilon) = (1 + \sqrt 2)(1 - \sqrt 2) = -1$, ta có $\sigma(\varepsilon) = -\varepsilon^{-1}$.

1. $NE$ gồm các chuẩn $(-1)^k$, nên $NE = \{\pm 1\} = E^G$, và $\widehat{H}^0(G, E) = 0$.
2. $\ker N$ gồm các phần tử khả nghịch $\pm\varepsilon^{2k}$. Thương $\sigma(u)/u$ với $u = \pm\varepsilon^k$ là $(-1)^k\varepsilon^{-2k}$, nên $(\sigma - 1)E$ được sinh bởi $-\varepsilon^{-2}$. Nó có chỉ số $2$ trong $\ker N$, nên $\widehat{H}^1(G, E) \cong \mathbb{Z}/2$.

Vậy $h(E) = 1/2$. Tính nhân cho cùng giá trị mà không cần các phép tính này: $E/\{\pm 1\}$ là tự do có hạng $1$, với $\sigma$ tác động như $-1$, nên $h(E) = h(\{\pm 1\})\, h(\mathbb{Z}^-) = 1 \cdot 1/2$ theo @prop:tcoh-herbrand-exact.
:::

Chương trình của Mục 9 xác nhận cả hai giá trị, và nó cũng cho $h = 1/2$ với $\mathbb{Z}[\sqrt 3]^\times$. @exr:tcoh-real-quadratic-units xét mọi trường bậc hai thực.

::: check chk:tcoh-herbrand
1. Cho $n = p$ là số nguyên tố. Dùng @prop:tcoh-herbrand-exact với $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ để tìm $h(I_G)$.
2. Cho $M$ là một dàn có hạng $r$, trên đó $G$ tác động bằng tác động tầm thường. Tìm $h(M)$.
3. Dùng @thm:tcoh-herbrand-lattice để chỉ ra rằng $h(\mathbb{Z} \oplus I_G) = h(\mathbb{Z}[G])$ với $G$ cấp $2$, và kiểm tra điều này bằng các giá trị của @ex:tcoh-herbrand-first.
:::
