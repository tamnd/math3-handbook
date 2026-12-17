---
title: Lời giải
source: content/G2-classical-geometry/02-plane-isometries/solutions.md
source_hash: "527ecbc6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ipl-isometries
1. Không. Các điểm $(0, 0)$ và $(0, 1)$ cách nhau $1$, còn các ảnh $(0, 0)$ và $(0, 2)$ của chúng cách nhau $2$. Ánh xạ này là một song ánh tuyến tính, nên nó thỏa mãn cả ba phần của @lem:ipl-lines-to-lines. Bổ đề không đặc trưng cho các phép đẳng cự.
2. $f(3, 5) = (3, 5)$. Ba điểm không nằm trên một đường thẳng, nên $f$ là ánh xạ đồng nhất theo @thm:ipl-three-point.
3. $Q - P = (2, 4)$ và $\lVert Q \rVert^2 - \lVert P \rVert^2 = 34 - 2 = 32$. Phương trình $2X \cdot (2, 4) = 32$ là $x + 2y = 8$. Trung điểm $(2, 3)$ thỏa mãn nó.
:::

::: answer chk:ipl-reflections
1. $(x, y) \mapsto (x, 2 - y)$. Lấy $P = (0, 1)$ và $\mathbf{n} = (0, 1)$ trong @def:ipl-reflection.
2. Đường trung trực của $(0, 0)$ và $(2, 2)$, tức là đường thẳng $x + y = 2$.
3. Ánh xạ $g_1$ giữ nguyên $A$ và giữ nguyên khoảng cách, nên $|A\, g_1(B)| = |g_1(A)\, g_1(B)| = |AB|$. Vậy $A$ cách đều $g_1(B)$ và $B$, và nó nằm trên đường trung trực của chúng theo @lem:ipl-bisector.
:::

::: answer chk:ipl-affine
1. $\rho_{P, \pi/2}(x) = R_{\pi/2} x + (P - R_{\pi/2} P)$. Ở đây $R_{\pi/2} P = (-2, 1)$, nên $A = R_{\pi/2}$ và $b = (3, 1)$.
2. Không. Định thức của nó là $-9/25 - 16/25 = -1$. Nó là $S_\varphi$ với $\cos 2\varphi = 3/5$ và $\sin 2\varphi = 4/5$. Các vectơ bất động là nghiệm của $-\frac{2}{5} u_1 + \frac{4}{5} u_2 = 0$, nên gương là đường thẳng đi qua $O$ có phương $(2, 1)$, tức là $y = x/2$.
3. Theo quy tắc nhân, nó là $(R_{\pi/2}, R_{\pi/2}(0, 1) + (1, 0)) = (R_{\pi/2}, (0, 0))$, phép quay quanh $O$ một góc $\pi/2$.
:::

::: answer chk:ipl-classification
1. Vectơ từ $\ell$ đến $m$ là $(3, 0)$. Vậy $\sigma_m \sigma_\ell = \tau_{(6, 0)}$ và $\sigma_\ell \sigma_m = \tau_{(-6, 0)}$.
2. Ma trận là $\mathrm{diag}(-1, 1)$ có định thức $-1$, và $b = (2, 3)$. Vì $Ab + b = (0, 6) \ne 0$, nó là một phép đối xứng trượt. Vectơ của nó là $(0, 3)$, và $f - (0, 3)$ là $(x, y) \mapsto (-x + 2, y)$, phép phản xạ qua đường thẳng $x = 1$. Vậy trục là $x = 1$.
3. Không, một tích của bốn phép phản xạ là thuận theo @cor:ipl-orientation, còn một phép đối xứng trượt là nghịch. Có: $\sigma_\ell \sigma_\ell \sigma_n \sigma_m$ là phép quay $\sigma_n \sigma_m$ khi $m$ và $n$ gặp nhau.
:::

::: answer chk:ipl-composition
1. Phép tịnh tiến $\tau_{2(P - Q)}$. Thật vậy, $\rho_{P, \pi}(x) = 2P - x$, nên tích biến $x$ thành $2P - (2Q - x) = x + 2(P - Q)$.
2. Ánh xạ $g$ là nghịch và $g(0, 1) = (0, -1)$, nên theo @prop:ipl-conjugation, liên hợp là $\rho_{(0, -1), -\pi/2}$.
3. Không. Các lũy thừa $\tau_{\mathbf{v}}^n = \tau_{n\mathbf{v}}$ đôi một khác nhau, nên một nhóm chứa $\tau_{\mathbf{v}}$ là vô hạn.
:::

::: answer chk:ipl-similarities
1. Tỉ số là $|2| = 2$, và điểm bất động là $3/(1 - 2) = -3$.
2. $\delta_{C, 3}(z) = C + 3(z - C) = 3z - 2C = 3z - 2 - 2i$.
3. Không. Nó là nghịch, theo @prop:ipl-complex-form, còn một phép đồng dạng xoắn là thuận.
:::

::: answer chk:ipl-compute
1. Ma trận hoán đổi hai tọa độ và có định thức $-1$, và $b = (1, 1)$. Khi đó $Ab + b = (2, 2) \ne 0$, nên $f$ là một phép đối xứng trượt. Vectơ của nó là $(1, 1)$ và trục của nó là đường thẳng $y = x$.
2. Trước hết $g(O) = (2, 0)$, và $r_1$ là phép phản xạ qua $x = 1$. Khi đó $r_1 \tau_{(2, 0)}$ là $(x, y) \mapsto (-x, y)$, ánh xạ này dời $\mathbf{e}_1$ đến $(-1, 0)$, và $r_2$ là phép phản xạ qua $x = 0$. Bây giờ $g$ là ánh xạ đồng nhất, và danh sách là $\sigma_{x = 1}, \sigma_{x = 0}$.
3. Nếu $\det A = -1$ thì $A \ne I$. Hai loại nghịch, phép phản xạ và phép đối xứng trượt, chỉ khác nhau ở bình phương của $f$.
:::

## Bài tập

::: solution exr:ipl-reflection-matrix
Lấy $P = (0, 1)$ trên đường thẳng và vectơ pháp tuyến đơn vị $\mathbf{n} = (2, -1)/\sqrt{5}$. Khi đó $(x - P) \cdot \mathbf{n} = (2x - y + 1)/\sqrt{5}$, và
$$\sigma(x, y) = (x, y) - \tfrac{2}{5}(2x - y + 1)(2, -1) = \Big( \frac{-3x + 4y - 4}{5}, \frac{4x + 3y + 2}{5} \Big).$$
Tại $(0, 1)$, công thức cho $(0, 5/5) = (0, 1)$, và tại $(1, 3)$ nó cho $(5/5, 15/5) = (1, 3)$.
:::

::: solution exr:ipl-two-meeting
Ánh xạ $\sigma_\ell$ là $(x, y) \mapsto (x, -y)$, và $\sigma_m$ hoán đổi hai tọa độ. Vậy $\sigma_m \sigma_\ell(x, y) = (-y, x)$, phép quay quanh $O$ một góc $\pi/2$, và $\sigma_\ell \sigma_m(x, y) = (y, -x)$, phép quay một góc $-\pi/2$. Điều này khớp với @prop:ipl-two-reflections, vì góc từ $\ell$ đến $m$ là $\pi/4$.
:::

::: solution exr:ipl-type
1. Phép phản xạ qua đường thẳng $y = x$, theo @prop:ipl-o2 với $\varphi = \pi/4$.
2. Ma trận là $-I = R_\pi$, nên đây là một phép quay nửa vòng. Điểm bất động của nó là nghiệm của $x = -x + 4$ và $y = -y + 2$, nên nó là $\rho_{(2, 1), \pi}$.
3. Ma trận hoán đổi hai tọa độ, và $b = (2, 0)$. Khi đó $Ab + b = (2, 2) \ne 0$, nên nó là một phép đối xứng trượt với vectơ $(1, 1)$. Ánh xạ $f - (1, 1)$ là $(x, y) \mapsto (y + 1, x - 1)$, với đường thẳng bất động $y = x - 1$. Đây là trục.
4. Phép tịnh tiến $\tau_{(1, -3)}$.
:::

::: solution exr:ipl-glide-three
Ánh xạ là $\tau_{(2, 0)} \sigma_\ell$, ở đó ta gọi trục $x$ là $\ell$, và $\tau_{(2, 0)} = \sigma_{x = 1} \sigma_{x = 0}$ theo @prop:ipl-two-reflections. Vậy $f = \sigma_{x = 1} \sigma_{x = 0} \sigma_{y = 0}$. Ánh xạ là nghịch, nên theo @cor:ipl-orientation nó không phải là tích của hai phép phản xạ hay của không phép phản xạ nào. Nó không có điểm bất động, nên nó không phải là một phép phản xạ.

Có, các gương có thể tránh trục $x$. Tích $\sigma_{x = 0} \sigma_{y = 0}$ là phép quay nửa vòng quanh $O$, và $\sigma_{y = x} \sigma_{y = -x}$ cũng vậy. Vậy $f = \sigma_{x = 1} \sigma_{y = x} \sigma_{y = -x}$. Kiểm tra: $(x, y) \mapsto (-y, -x) \mapsto (-x, -y) \mapsto (x + 2, -y)$.
:::

::: solution exr:ipl-conj-translation
Phép tịnh tiến $\tau_{\mathbf{v}}$ là thuận và biến $O$ thành $\mathbf{v}$, nên $\tau_{\mathbf{v}} \rho_{O, \theta} \tau_{\mathbf{v}}^{-1} = \rho_{\mathbf{v}, \theta}$ theo @prop:ipl-conjugation. Nếu $\mathbf{v} \ne 0$ và $\theta$ không phải là bội của $2\pi$ thì phép quay này dời $O$ đến $\mathbf{v} - R_\theta \mathbf{v} \ne O$, nên nó không phải là một phép quay quanh $O$. Vậy nhóm con các phép quay quanh $O$ không chuẩn tắc.
:::

::: solution exr:ipl-rotation-centre
Phép quay $\rho_{O, \pi/2}$ là $(x, y) \mapsto (-y, x)$, và $\rho_{(1, 0), \pi/2}(x, y) = (1, 0) + R_{\pi/2}(x - 1, y) = (1 - y, x - 1)$. Tích biến $(x, y)$ thành $(-y, x)$ rồi thành $(1 - x, -y - 1)$. Ma trận của nó là $-I$, và điểm bất động của nó là $(1/2, -1/2)$. Vậy nó là phép quay nửa vòng quanh $(1/2, -1/2)$.

Trong @prop:ipl-rotation-product, $\alpha = \beta = \pi/2$ và $\alpha + \beta = \pi$. Đường thẳng $m$ qua $O$ tạo góc $\pi/4$ với trục $x$, đo từ $m$, nên $m$ là $y = -x$. Đường thẳng $n$ qua $(1, 0)$ là $y = x - 1$. Chúng gặp nhau tại $(1/2, -1/2)$, và tam giác có các đỉnh $O$, $(1, 0)$, $(1/2, -1/2)$ có các góc $\pi/4$ tại $O$ và tại $(1, 0)$.
:::

::: solution exr:ipl-similarity-fixed
Viết $1 + i = \sqrt{2}\, e^{i\pi/4}$. Tỉ số là $\sqrt{2}$ và góc là $\pi/4$. Tâm là $2/(1 - (1 + i)) = 2/(-i) = 2i$. Vậy ánh xạ là $\delta_{2i, \sqrt{2}}\, \rho_{2i, \pi/4}$. Kiểm tra: $2i + (1 + i)(z - 2i) = (1 + i)z + 2i - 2i + 2 = (1 + i)z + 2$.
:::

::: solution exr:ipl-segment-isometries
Hai đầu mút là cặp điểm duy nhất của $s$ cách nhau $2$, nên $f$ biến chúng thành hai đầu mút. Theo @lem:ipl-lines-to-lines, $f$ giữ nguyên trung điểm $O$. Nếu $f$ giữ nguyên cả hai đầu mút thì $f$ giữ nguyên $O$ và $(1, 0)$, và theo @exr:ipl-two-fixed nó là ánh xạ đồng nhất hoặc phép phản xạ qua trục $x$. Nếu $f$ hoán đổi chúng thì $\sigma f$ giữ nguyên chúng, trong đó $\sigma$ là phép phản xạ qua trục $y$, nên $f$ là $\sigma$ hoặc phép quay nửa vòng quanh $O$. Cả bốn ánh xạ này đều biến $s$ lên $s$.

Các phép đẳng cự biến $s$ lên $s$ tạo thành một nhóm, vì tích và nghịch đảo giữ nguyên tính chất này. Mỗi phần tử trong bốn phần tử là nghịch đảo của chính nó, nên đây là nhóm nhị diện $D_2$ có $4$ phần tử.
:::

::: solution exr:ipl-two-fixed
Lấy một điểm $C$ nằm ngoài đường thẳng $PQ$. Nếu $f(C) = C$ thì $f$ là ánh xạ đồng nhất theo @thm:ipl-three-point. Nếu không, $P$ và $Q$ đều cách đều $C$ và $f(C)$, vì $f$ giữ nguyên chúng. Theo @lem:ipl-bisector, cả hai nằm trên đường trung trực của $C$ và $f(C)$, nên đường trung trực này là đường thẳng $PQ$. Khi đó $\sigma_{PQ}$ biến $C$ thành $f(C)$ theo @prop:ipl-reflection-facts, và nó trùng với $f$ tại $P$, $Q$ và $C$. Vậy $f = \sigma_{PQ}$ theo @thm:ipl-three-point.
:::

::: solution exr:ipl-three-concurrent
Theo @prop:ipl-two-reflections, $\sigma_n \sigma_m$ là phép quay quanh $P$ một góc bằng hai lần góc $\theta$ từ $m$ đến $n$. Cho $k$ là đường thẳng qua $P$ lập góc $\theta$ tính từ $\ell$. Khi đó $\sigma_k \sigma_\ell$ là cùng phép quay đó, nên
$$\sigma_n \sigma_m \sigma_\ell = \sigma_k \sigma_\ell \sigma_\ell = \sigma_k.$$
Với ba đường thẳng song song, $\sigma_n \sigma_m = \tau_{2\mathbf{w}}$, trong đó $\mathbf{w}$ là vectơ từ $m$ đến $n$. Cho $k = \ell + \mathbf{w}$. Khi đó $\sigma_k \sigma_\ell = \tau_{2\mathbf{w}}$, và một lần nữa tích là $\sigma_k$.
:::

::: solution exr:ipl-chasles-synthetic
Cho $f = \sigma_n \sigma_m \sigma_\ell$. Trước hết cho $m$ và $n$ gặp nhau tại một điểm $Q$. Quay cặp đường thẳng quanh $Q$: $\sigma_n \sigma_m = \sigma_{n'} \sigma_{m'}$, trong đó $m'$ là đường thẳng qua $Q$ vuông góc với $\ell$. Cho $R$ là điểm mà $m'$ gặp $\ell$. Tích $\sigma_{m'} \sigma_\ell$ là phép quay nửa vòng quanh $R$, nên nó bằng $\sigma_p \sigma_q$ với mỗi cặp đường thẳng vuông góc $p$ và $q$ qua $R$. Chọn $p$ vuông góc với $n'$ và $q$ song song với $n'$. Khi đó
$$f = \sigma_{n'} \sigma_p \sigma_q = \sigma_p \sigma_{n'} \sigma_q,$$
vì các phép phản xạ qua hai đường thẳng vuông góc giao hoán với nhau. Tích $\sigma_{n'} \sigma_q$ là một phép tịnh tiến vuông góc với $n'$, nên song song với $p$, và $f$ là một phép đối xứng trượt có trục $p$.

Phép tịnh tiến này không phải là ánh xạ đồng nhất. Nếu $q = n'$ thì $n'$ đi qua $R$ và $Q$. Với $R \ne Q$, điều này cho $n' = m'$, nên $\sigma_n \sigma_m = \mathrm{id}$ và $m = n$, và khi đó $\ell$, $m$, $n$ đi qua một điểm hoặc cùng song song. Với $R = Q$, đường thẳng $\ell$ đi qua $Q$, và cả ba đường thẳng đều đi qua $Q$. Cả hai trường hợp đều bị loại trừ.

Nếu $m$ và $n$ song song thì $\ell$ và $m$ gặp nhau, vì ba đường thẳng không cùng song song. Áp dụng trường hợp thứ nhất cho $f^{-1} = \sigma_\ell \sigma_m \sigma_n$. Nghịch đảo của một phép đối xứng trượt $\tau_{\mathbf{v}} \sigma_k$ là phép đối xứng trượt $\tau_{-\mathbf{v}} \sigma_k$.
:::

::: solution exr:ipl-dihedral-mirrors
Chọn hướng sao cho góc từ $\ell$ đến $m$ là $\pi/k$. Khi đó $\rho = \sigma_m \sigma_\ell$ là phép quay quanh $O$ một góc $2\pi/k$, và các lũy thừa của nó tạo thành một nhóm cyclic $H$ có $k$ phần tử. Vì $\sigma_m = \rho \sigma_\ell$, nhóm $G$ sinh bởi $\sigma_\ell$ và $\sigma_m$ được sinh bởi $\rho$ và $\sigma_\ell$. Theo @prop:ipl-conjugation, $\sigma_\ell \rho \sigma_\ell = \rho^{-1}$, nên $\sigma_\ell H = H \sigma_\ell$, và $H \cup \sigma_\ell H$ đóng với phép nhân. Vậy $G = H \cup \sigma_\ell H$. Các phần tử của $\sigma_\ell H$ là nghịch và giữ nguyên $O$, nên chúng là $k$ phép phản xạ qua các đường thẳng đi qua $O$. Vậy $G$ có $2k$ phần tử, như trong trường hợp 2 của @thm:ipl-leonardo.
:::

::: solution exr:ipl-finite-order
Xét lần lượt các loại của @thm:ipl-chasles. Một phép tịnh tiến $\tau_{\mathbf{v}}$ với $\mathbf{v} \ne 0$ có $\tau_{\mathbf{v}}^n = \tau_{n\mathbf{v}} \ne \mathrm{id}$. Một phép đối xứng trượt $g$ với vectơ $\mathbf{v}$ có $g^{2n} = \tau_{2n\mathbf{v}} \ne \mathrm{id}$ và $g^{2n + 1}$ là nghịch, nên không lũy thừa nào là ánh xạ đồng nhất. Một phép phản xạ có cấp $2$. Một phép quay có $\rho_{P, \theta}^n = \rho_{P, n\theta}$, và đây là ánh xạ đồng nhất khi và chỉ khi $n\theta$ là bội của $2\pi$, tức là khi $\theta = 2\pi j/n$ với một số nguyên $j$.
:::

::: hint exr:ipl-decompose-random
Dựng các tích ngẫu nhiên bằng `Product` với các điểm và vectơ pháp tuyến có tọa độ nguyên nhỏ, như trong `TestRandomProducts`. So sánh `len(Decompose(f))` với một bảng đánh chỉ số theo `Classify(f)`. Với dữ liệu ngẫu nhiên, một phép phản xạ luôn cho một phép phản xạ, hai phép phản xạ cho một phép quay trừ khi các gương song song, và ba phép phản xạ cho một phép đối xứng trượt trừ khi các gương gặp nhau tại một điểm hoặc song song. Với dữ liệu nguyên nhỏ, các trường hợp đặc biệt này xuất hiện đủ thường để đếm được.
:::

::: hint exr:ipl-chasles-motion
Trước hết chứng tỏ rằng $\det(A - I) = 0$: từ $A^{\mathsf{T}} A = I$, ta có $\det(A - I) = \det(I - A^{\mathsf{T}}) = \det(I - A) = -\det(A - I)$ trong số chiều $3$. Vậy $A$ giữ nguyên một vectơ đơn vị $\mathbf{u}$, và nó tác động lên mặt phẳng vuông góc với $\mathbf{u}$ như một phần tử của $SO(2)$. Viết $b = s\mathbf{u} + b'$ với $b'$ vuông góc với $\mathbf{u}$. Nếu $A \ne I$, trường hợp thuận trong chứng minh của @thm:ipl-chasles cho một điểm $c$ với $c = Ac + b'$.
:::

::: hint exr:ipl-bounded-orbit
Quỹ đạo $X$ bị chặn, và mỗi $g$ thuộc $G$ biến $X$ lên $X$. Nếu hai hình tròn đóng có bán kính nhỏ nhất $r$ chứa $X$ và có các tâm khác nhau thì $X$ nằm trong giao của chúng. Giao này nằm trong một hình tròn có bán kính nhỏ hơn $r$ với tâm là trung điểm của hai tâm. Vậy hình tròn nhỏ nhất là duy nhất. Mỗi $g$ biến nó thành một hình tròn bán kính $r$ chứa $X$, nên $g$ giữ nguyên tâm của nó.
:::

::: hint exr:ipl-napoleon
Cho $P$, $Q$, $R$ là tâm của các tam giác dựng trên $AB$, $BC$, $CA$, và định hướng $ABC$ sao cho các phép quay $\rho_P$, $\rho_Q$, $\rho_R$ một góc $2\pi/3$ biến $A \mapsto B$, $B \mapsto C$ và $C \mapsto A$. Tích $\rho_R \rho_Q \rho_P$ có góc $2\pi$ và giữ nguyên $A$, nên nó là ánh xạ đồng nhất. Khi đó $\rho_Q \rho_P = \rho_R^{-1} = \rho_{R, 4\pi/3}$. Bây giờ @prop:ipl-rotation-product nói rằng tam giác $PQR$ có các góc $\pi/3$ tại $P$ và tại $Q$.
:::
