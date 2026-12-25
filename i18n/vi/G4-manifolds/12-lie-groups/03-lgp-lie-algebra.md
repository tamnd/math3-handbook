---
title: Đại số Lie
source: content/G4-manifolds/12-lie-groups/03-lgp-lie-algebra.md
source_hash: "1ca81017"
translator: agent
reviewed_by: ""
---

Trên nhóm afin của @eq:lgp-affine, @sec:lgp-lie-groups đã tìm ra các trường $E_1 = a \, \partial/\partial a$ và $E_2 = a \, \partial/\partial b$ bằng cách tịnh tiến một cơ sở tại $(1, 0)$. Theo @eq:vff-bracket-coordinates với $E_1 = (a, 0)$ và $E_2 = (0, a)$, móc Lie của chúng là
$$ [E_1, E_2] = DE_2 \cdot E_1 - DE_1 \cdot E_2 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} a \\ 0 \end{pmatrix} - \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0 \\ a \end{pmatrix} = \begin{pmatrix} 0 \\ a \end{pmatrix} = E_2 . $$
Móc Lie của hai trường tịnh tiến lại là một trường tịnh tiến. Mục này chỉ ra rằng điều này luôn xảy ra, và nó biến không gian tiếp xúc tại $e$ thành một đại số.

## Các trường bất biến trái

::: definition def:lgp-left-invariant (Trường vectơ bất biến trái)
Một trường vectơ $X$ trên một nhóm Lie $G$ là một **trường vectơ bất biến trái** nếu $d(L_g)_h X(h) = X(gh)$ với mọi $g, h \in G$. Nói cách khác, $X$ liên hệ $L_g$ với chính nó với mỗi $g$.
:::

::: lean def:lgp-left-invariant
:::

Trên $S^1$, các trường bất biến trái là các bội hằng của $\partial_\theta$, vì một phép quay mang $\partial_\theta$ tại một điểm tới $\partial_\theta$ tại một điểm khác. Trên nhóm afin, ma trận Jacobi của $L_{(c, d)}$ là $cI$, nên một trường bất biến trái thỏa mãn $X(ca, cb + d) = c X(a, b)$. Với $(a, b) = (1, 0)$, điều này nói rằng $X(c, d) = c X(1, 0)$, nên các trường bất biến trái là các tổ hợp $u E_1 + v E_2$ với $u$ và $v$ là hằng số. @fig:lgp-left-invariant vẽ một trường trên mỗi nhóm.

::: figure fig:lgp-left-invariant {fig=g4-lgp-left-invariant width=1.0}
Các trường bất biến trái. (a) Trường $\partial_\theta$ trên $S^1$, có cùng độ dài tại mọi điểm. (b) Trường $E_1 + E_2 = a(\partial/\partial a + \partial/\partial b)$ trên nhóm afin, tức nửa mặt phẳng $a > 0$. Các mũi tên dài ra theo $a$, vì các phép tịnh tiến kéo giãn chúng. Đường cong qua $(1, 0)$ là đường cong tích phân $t \mapsto (e^t, e^t - 1)$.
:::

Với $v \in T_eG$, ta viết $v^L$ cho trường $v^L(g) = d(L_g)_e v$. Đây là các trường $E_k$ của @prop:lgp-orientable, và định lý sau chỉ ra rằng chúng là tất cả các trường bất biến trái.

::: definition def:lgp-lie-algebra (Đại số Lie)
Một **đại số Lie** là một không gian vectơ thực $\mathfrak{g}$ cùng với một ánh xạ song tuyến tính $[\cdot, \cdot] \colon \mathfrak{g} \times \mathfrak{g} \to \mathfrak{g}$, gọi là móc, phản đối xứng, $[y, x] = -[x, y]$, và thỏa mãn đồng nhất thức Jacobi
$$ [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 . $$
:::

::: lean def:lgp-lie-algebra
:::

Theo @thm:vff-bracket-jacobi, các trường vectơ trơn $\mathfrak{X}(M)$ trên một đa tạp tạo thành một đại số Lie vô hạn chiều. Không gian $\mathbb{R}^3$ với tích có hướng là một đại số Lie, theo đồng nhất thức Jacobi của tích có hướng trong chứng minh của @prop:vff-rotation-brackets. Mỗi không gian vectơ với móc $0$ là một đại số Lie abel. Không gian $M(n, \mathbb{R})$ với hoán tử $[A, B] = AB - BA$ là một đại số Lie: hãy khai triển mười hai tích của đồng nhất thức Jacobi, chúng triệt tiêu nhau theo sáu cặp.

::: theorem thm:lgp-lie-algebra (Đại số Lie của một nhóm Lie)
Cho $G$ là một nhóm Lie.

1. Với mỗi $v \in T_eG$, trường $v^L$ trơn và bất biến trái. Mỗi trường bất biến trái $X$ bằng $X(e)^L$, nên $v \mapsto v^L$ là một đẳng cấu tuyến tính từ $T_eG$ lên không gian các trường bất biến trái.
2. Móc Lie của hai trường bất biến trái là bất biến trái.
3. Vậy $[v, w] = [v^L, w^L](e)$ xác định một cấu trúc đại số Lie trên $T_eG$, với $[v, w]^L = [v^L, w^L]$.
:::

::: proof
1. Trường $v^L$ là trường $E_k$ của @prop:lgp-orientable với $v_k = v$, nên nó trơn. Với $g, h \in G$, quy tắc dây chuyền và $L_g \circ L_h = L_{gh}$ cho
$$ d(L_g)_h \, v^L(h) = d(L_g)_h \, d(L_h)_e \, v = d(L_{gh})_e \, v = v^L(gh) , $$
nên $v^L$ bất biến trái. Nếu $X$ bất biến trái thì $X(g) = X(g e) = d(L_g)_e X(e) = X(e)^L(g)$. Ánh xạ $v \mapsto v^L$ tuyến tính, nó là đơn ánh vì $v^L(e) = v$, và theo điều vừa chứng minh, nó là toàn ánh lên các trường bất biến trái.
2. Cho $X$ và $Y$ bất biến trái. Với mỗi $g$, cả hai đều liên hệ $L_g$ với chính chúng. Theo mục 4 của @thm:vff-bracket-jacobi, $[X, Y]$ liên hệ $L_g$ với chính nó, nên nó bất biến trái.
3. Theo 1 và 2, $[v^L, w^L] = u^L$ với $u = [v^L, w^L](e) = [v, w]$. Vậy đẳng cấu ở 1 mang móc của $T_eG$ tới móc Lie của các trường. Móc Lie của các trường song tuyến tính, phản đối xứng và thỏa mãn đồng nhất thức Jacobi (@thm:vff-bracket-jacobi), nên móc của $T_eG$ cũng vậy.
:::

::: lean thm:lgp-lie-algebra
:::

Không gian $T_eG$ với móc này là **đại số Lie của một nhóm Lie** $G$, ký hiệu $\mathfrak{g}$ hoặc $\operatorname{Lie}(G)$. Số chiều của nó bằng số chiều của $G$. Với nhóm afin, phép tính ở đầu mục cho $[v_1, v_2] = v_2$ với $v_1 = \partial/\partial a$ và $v_2 = \partial/\partial b$ tại $(1, 0)$. Với một nhóm abel như $T^n$, các trường bất biến trái là các tổ hợp hằng của các trường góc, mà móc Lie của chúng triệt tiêu, nên móc của $\mathfrak{t}^n = \mathbb{R}^n$ bằng $0$.

## Các nhóm ma trận và hoán tử

Với các nhóm ma trận, móc có một công thức.

::: proposition prop:lgp-commutator (Móc của một nhóm ma trận là hoán tử) {lean="none: thư viện này chưa phát biểu kết quả này"}
Đại số Lie của $\mathrm{GL}_n(\mathbb{R})$ là $\mathfrak{gl}(n, \mathbb{R}) = M(n, \mathbb{R})$ với móc $[A, B] = AB - BA$. Cho $H$ là một nhóm Lie ma trận. Khi đó $\mathfrak{h} = T_I H$ đóng với hoán tử, và móc của $\mathfrak{h}$ là hoán tử.
:::

::: proof
Nhóm $\mathrm{GL}_n(\mathbb{R})$ mở trong $M(n, \mathbb{R})$, nên không gian tiếp xúc của nó tại mỗi điểm là $M(n, \mathbb{R})$. Theo @sec:lgp-lie-groups, $d(L_g)(A) = gA$, nên $A^L(g) = gA$. Đây là thu hẹp của một ánh xạ tuyến tính của $M(n, \mathbb{R})$, mà đạo hàm của nó tại $g$ gửi $K$ tới $KA$. Theo @eq:vff-bracket-coordinates,
$$ [A^L, B^L](g) = DB^L(g) \, A^L(g) - DA^L(g) \, B^L(g) = (gA)B - (gB)A = g(AB - BA) . $$
Tại $g = I$, biểu thức này bằng $AB - BA$.

Cho $\iota \colon H \to \mathrm{GL}_n(\mathbb{R})$ là phép bao hàm, và cho $A \in T_I H$. Với $h \in H$, phép tịnh tiến trái của $H$ là thu hẹp của phép tịnh tiến trái của $\mathrm{GL}_n(\mathbb{R})$. Vậy trường bất biến trái của $A$ trên $H$ là $h \mapsto hA$, và nó liên hệ $\iota$ với $A^L$ trên $\mathrm{GL}_n(\mathbb{R})$. Theo mục 4 của @thm:vff-bracket-jacobi, móc Lie của hai trường như vậy trên $H$ liên hệ $\iota$ với $[A^L, B^L]$. Tại $I$, điều này nói rằng móc của $A$ và $B$ trong $\mathfrak{h}$ là $AB - BA$, do đó nó nằm trong $T_I H$.
:::

Bảng của @prop:lgp-dimensions bây giờ cho các đại số Lie $\mathfrak{so}(n)$ của các ma trận phản đối xứng, $\mathfrak{sl}(n, \mathbb{R})$ của các ma trận có vết $0$, $\mathfrak{u}(n)$ và $\mathfrak{su}(n)$, mỗi đại số với hoán tử. Kiểm tra trực tiếp cũng cho kết quả như vậy: nếu $A^{\mathsf{T}} = -A$ và $B^{\mathsf{T}} = -B$ thì $(AB - BA)^{\mathsf{T}} = BA - AB$, và $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ cho $\operatorname{tr}[A, B] = 0$ với mọi $A$ và $B$. Trong dạng ma trận của nhóm afin, $v_1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ và $v_2 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ có $v_1 v_2 - v_2 v_1 = v_2$, đúng như phép tính đầu tiên của mục đã tìm ra.

## Ba đại số Lie ba chiều

Với $\mathbf{w} \in \mathbb{R}^3$, gọi $\hat{\mathbf{w}}$ là ma trận phản đối xứng với $\hat{\mathbf{w}} \mathbf{x} = \mathbf{w} \times \mathbf{x}$ (@sec:smf-rotations).

::: proposition prop:lgp-so3-cross (Đại số của các phép quay là tích có hướng)
Ánh xạ $\mathbf{w} \mapsto \hat{\mathbf{w}}$ là một đẳng cấu tuyến tính từ $\mathbb{R}^3$ lên $\mathfrak{so}(3)$, và $[\hat{\mathbf{a}}, \hat{\mathbf{b}}] = (\mathbf{a} \times \mathbf{b})^\wedge$. Vậy $\mathfrak{so}(3)$ là $\mathbb{R}^3$ với tích có hướng.
:::

::: proof
Một ma trận phản đối xứng $3 \times 3$ có ba phần tử tự do ở trên đường chéo, chúng là các thành phần của $\mathbf{w}$ sai khác dấu, nên ánh xạ là một đẳng cấu. Với $\mathbf{x} \in \mathbb{R}^3$, đồng nhất thức Jacobi của tích có hướng cho
$$ [\hat{\mathbf{a}}, \hat{\mathbf{b}}] \mathbf{x} = \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) - \mathbf{b} \times (\mathbf{a} \times \mathbf{x}) = (\mathbf{a} \times \mathbf{b}) \times \mathbf{x} . $$
:::

::: lean prop:lgp-so3-cross
:::

Với $A_1 = \hat{\mathbf{e}}_1$, $A_2 = \hat{\mathbf{e}}_2$, $A_3 = \hat{\mathbf{e}}_3$, điều này trở thành
$$ [A_1, A_2] = A_3 , \qquad [A_2, A_3] = A_1 , \qquad [A_3, A_1] = A_2 . $$ {#eq:lgp-so3-brackets}
Các trường quay $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$ của Chương 5 là các trường tuyến tính $\mathbf{x} \mapsto \hat{\mathbf{a}} \mathbf{x}$, nhưng @prop:vff-rotation-brackets cho chúng móc Lie $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$, với một dấu trừ. Các trường $V_{\mathbf{a}}$ sống trên $\mathbb{R}^3$, không phải trên nhóm, và @sec:lgp-actions giải thích dấu này.

Nhóm $SU(2)$ có đại số Lie $\mathfrak{su}(2)$ gồm các ma trận phản Hermite có vết $0$, mà @eq:lgp-quaternion-matrix đồng nhất với các quaternion $bi + cj + dk$ có phần thực $0$. Trên các quaternion này, $ij - ji = 2k$, và tương tự theo vòng. Vậy $X_1 = \frac{1}{2}\varphi(i)$, $X_2 = \frac{1}{2}\varphi(j)$, $X_3 = \frac{1}{2}\varphi(k)$ thỏa mãn $[X_1, X_2] = X_3$, $[X_2, X_3] = X_1$, $[X_3, X_1] = X_2$, tức các móc @eq:lgp-so3-brackets. Ánh xạ $X_k \mapsto A_k$ là một đẳng cấu đại số Lie $\mathfrak{su}(2) \cong \mathfrak{so}(3)$, mặc dù $SU(2) = S^3$ và $SO(3)$ là những đa tạp khác nhau. @sec:lgp-su2-so3 tìm ánh xạ giữa các nhóm đứng sau nó.

Đại số $\mathfrak{sl}(2, \mathbb{R})$ có cơ sở
$$ H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \quad E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \quad F = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} , \qquad [H, E] = 2E , \quad [H, F] = -2F , \quad [E, F] = H . $$ {#eq:lgp-sl2-brackets}
Nó không đẳng cấu với $\mathfrak{so}(3)$. Trong $\mathfrak{sl}(2, \mathbb{R})$, ánh xạ $Y \mapsto [H, Y]$ có vectơ riêng $E$ với trị riêng $2$. Trong $\mathfrak{so}(3)$, ánh xạ $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$ không có trị riêng thực nào ngoài $0$, vì $\mathbf{a} \times \mathbf{y}$ trực giao với $\mathbf{y}$. Một đẳng cấu sẽ mang ánh xạ này tới ánh xạ kia với cùng các trị riêng.

## Các dạng bất biến

Một $k$-dạng $\omega$ trên $G$ là bất biến trái nếu $L_g^* \omega = \omega$ với mọi $g$. Một dạng như vậy được xác định bởi giá trị của nó tại $e$, một $k$-dạng thay phiên trên $\mathfrak{g}$, giống như với các trường. Vì $d$ giao hoán với kéo lùi, $d\omega$ cũng bất biến trái. Vậy các dạng bất biến trái tạo thành một phức hữu hạn chiều nằm trong phức de Rham. Lấy một cơ sở $v_1, \dots, v_n$ của $\mathfrak{g}$ với $[v_i, v_j] = \sum_k c^k_{ij} v_k$, và các $1$-dạng bất biến trái đối ngẫu $\theta^1, \dots, \theta^n$. Các hàm $\theta^k(v_j^L)$ là hằng, nên @eq:dfm-invariant-formula cho $d\theta^k(v_i^L, v_j^L) = -c^k_{ij}$, tức là
$$ d\theta^k = -\sum_{i < j} c^k_{ij} \, \theta^i \wedge \theta^j . $$ {#eq:lgp-maurer-cartan}
Với một nhóm Lie compact liên thông, phức nhỏ này tính được các nhóm de Rham của Chương 10: $H^k(G)$ là đối đồng điều của các dạng bất biến trái. Ý tưởng này bắt nguồn từ Cartan [@cartan1929], và ta phát biểu nó mà không chứng minh. Nó đưa một câu hỏi tôpô về đại số tuyến tính trên $\mathfrak{g}$, như hai ví dụ sau cho thấy.

Với xuyến $T^n$, mọi $c^k_{ij}$ đều triệt tiêu, nên $d = 0$ trên các dạng bất biến, và $H^k(T^n)$ có số chiều $\binom{n}{k}$ của các $k$-dạng thay phiên trên $\mathbb{R}^n$. Với $n = 2$, đây là @prop:drc-torus. Với $S^3 = SU(2)$ và cơ sở $X_1, X_2, X_3$ ở trên, @eq:lgp-maurer-cartan cho $d\theta^1 = -\theta^2 \wedge \theta^3$, $d\theta^2 = -\theta^3 \wedge \theta^1$ và $d\theta^3 = -\theta^1 \wedge \theta^2$. Vậy $d$ là đơn ánh trên các $1$-dạng bất biến và là toàn ánh lên các $2$-dạng bất biến. Khi đó $H^1 = H^2 = 0$ và $H^3 \cong \mathbb{R}$, sinh bởi lớp của $\theta^1 \wedge \theta^2 \wedge \theta^3$, như @thm:drc-spheres đã tìm ra bằng Mayer-Vietoris.

::: check chk:lgp-lie-algebra
1. Tìm các trường bất biến trái trên nhóm $\mathbb{R}_{>0}$ với phép nhân, và đường cong tích phân qua $1$ của trường có giá trị $1$ tại $1$.
2. Tính $[\hat{\mathbf{a}}, \hat{\mathbf{b}}]$ với $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (0, 1, 1)$, vừa như một hoán tử của các ma trận vừa bằng tích có hướng.
3. Kiểm tra $[E, F] = H$ trong @eq:lgp-sl2-brackets.
:::
