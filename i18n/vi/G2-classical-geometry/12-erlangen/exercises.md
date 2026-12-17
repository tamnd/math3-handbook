---
title: Bài tập
source: content/G2-classical-geometry/12-erlangen/exercises.md
source_hash: "b06eb8a6"
translator: agent
reviewed_by: ""
---

::: exercise exr:erl-stabilizer-euclidean {level=1}
Viết nhóm con ổn định của điểm $p = (3, 0)$ trong $\mathrm{E}(2)$ dưới dạng một tập các ánh xạ $u \mapsto Q u + t$. Sau đó tìm mọi phần tử của $\mathrm{E}(2)$ biến tập $\{(1, 0), (-1, 0)\}$ thành chính nó.
:::

::: exercise exr:erl-affine-triangles {level=1}
Tìm ánh xạ afin biến $(0, 0)$, $(1, 0)$ và $(0, 1)$ thành $(1, 1)$, $(3, 2)$ và $(2, 4)$. Dùng nó để chứng tỏ rằng "góc tại $A$ là góc vuông" không phải là một tính chất bất biến của hình học afin.
:::

::: exercise exr:erl-klein-half {level=1}
Tính $d_K((0, 0), (\tfrac12, 0))$ và $d_K((-\tfrac12, 0), (\tfrac12, 0))$ từ @def:erl-cayley-klein-distance, và so sánh hai giá trị.
:::

::: exercise exr:erl-klein-to-poincare {level=2}
Cho $\sigma(x) = (x_1, x_2) / (1 + x_3)$ là ánh xạ của @exr:hyb-stereographic từ $\mathbf{H}^2$ đến đĩa Poincaré. Chứng tỏ rằng $\sigma \circ \kappa^{-1}$ là ánh xạ $u \mapsto u / (1 + \sqrt{1 - |u|^2})$ từ mô hình Klein đến đĩa Poincaré. Tìm ảnh của $(\tfrac12, 0)$, và chứng tỏ rằng ánh xạ này dời mỗi điểm về phía tâm và giữ cố định tâm.
:::

::: exercise exr:erl-elliptic-distance {level=2}
Cho $P = [1 : 0 : 1]$ và $Q = [0 : 1 : 1]$. Tìm khoảng cách elliptic của chúng. Tìm hai điểm phức $A$ và $B$ nơi đường thẳng $PQ$ cắt cônic $x_1^2 + x_2^2 + x_3^2 = 0$, và kiểm tra @prop:erl-elliptic-cayley-klein cho cặp điểm này.
:::

::: exercise exr:erl-affine-from-euclidean {level=2}
Dùng @prop:erl-transfer với nhóm afin để chứng minh hai sự kiện. Thứ nhất, hai đường chéo của một hình bình hành cắt nhau tại trung điểm của mỗi đường. Thứ hai, tam giác có các đỉnh là trung điểm các cạnh của một tam giác có diện tích bằng một phần tư diện tích tam giác đó.
:::

::: exercise exr:erl-sphere-quotient {level=2}
Chứng tỏ rằng $\mathrm{SO}(3)$ tác động bắc cầu lên $S^2$, rằng nhóm con ổn định của $e_3$ là nhóm các ma trận $\operatorname{diag}(R_\theta, 1)$, và do đó $S^2 = \mathrm{SO}(3) / \mathrm{SO}(2)$. Tìm một $g$ thuộc $\mathrm{SO}(3)$ với $g e_3 = (1, 0, 0)$, và viết nhóm con ổn định của $(1, 0, 0)$ dưới dạng $g\,\mathrm{SO}(2)\,g^{-1}$.
:::

::: exercise exr:erl-form-reflection-example {level=2}
Cho $B(x, y) = x_1 y_1 - x_2 y_2$ trên $\mathbb{R}^2$, và $v = (2, 1)$. Viết ma trận của $r_v$ bằng @alg:erl-form-reflection. Kiểm tra rằng $r_v$ giữ cố định $(1, 2)$ và biến $v$ thành $-v$. Ánh xạ $r_v$ có biến nhánh $x_1^2 - x_2^2 = 1$, $x_1 > 0$ của hypebol thành chính nó không?
:::

::: exercise exr:erl-compute-decompose {level=2 compute=true}
Dùng hàm Decompose của gói erlangen với $\varepsilon = 0$ cho phép đối xứng trượt $u \mapsto (u_1 + 2, -u_2)$, và với $\varepsilon = -1$ cho $B_1 R_{\pi/2}$. Gọi tên các đường thẳng của các phép phản xạ, giải thích số phép phản xạ trong mỗi trường hợp, và nhân các phép phản xạ lại.
:::

::: exercise exr:erl-three-reflections-axis {level=3}
Hãy cho một chứng minh thứ hai của @thm:erl-three-reflections cho $\mathrm{O}(3)$. Chứng tỏ rằng mỗi $A$ thuộc $\mathrm{O}(3)$ có một vectơ riêng $u$ với giá trị riêng $\det A$, bằng cách tính $\det(A - \det A \cdot I)$. Sau đó dùng $u$ thay cho $e_3$.
:::

::: exercise exr:erl-cd-sharp {level=3}
Chứng tỏ rằng phép quay $\operatorname{diag}(R_\theta, R_\varphi)$ của $\mathbb{R}^4$, trong đó cả $\theta$ lẫn $\varphi$ đều không phải là bội của $2\pi$, là tích của đúng bốn phép phản xạ và không thể là tích của ít hơn.
:::

::: exercise exr:erl-klein-perpendicular {level=3}
Cho $L_m$ và $L_n$ là hai đường thẳng của $\mathbf{H}^2$ cắt nhau, và cho $[m]$ là cực của đường thẳng của $\kappa(L_m)$ đối với $C$ (@def:pmap-polar). Dùng @prop:hyb-two-reflections để chứng tỏ rằng hai đường thẳng cắt nhau theo góc vuông khi và chỉ khi đường thẳng của $\mathbb{RP}^2$ chứa dây cung $\kappa(L_n)$ đi qua $[m]$. Tìm cực của dây cung $u_1 = \tfrac12$, và chứng tỏ rằng nó là giao điểm của các tiếp tuyến của $C$ tại hai đầu của dây cung.
:::

::: exercise exr:erl-degenerate {level=3}
Cho $B(x, y) = x_1 y_1 + x_2 y_2$ trên $\mathbb{R}^3$, một dạng suy biến. Chứng tỏ rằng mỗi phép phản xạ $r_v$ của $B$ giữ cố định $e_3$ và có dạng $(x', x_3) \mapsto (H x', x_3 + c \cdot x')$, trong đó $x' = (x_1, x_2)$, $H$ thuộc $\mathrm{O}(2)$ và $c$ thuộc $\mathbb{R}^2$. Tìm một phần tử của $\mathrm{O}(B)$ không phải là tích của các phép phản xạ.
:::

::: exercise exr:erl-principal-group {level=4 source=klein1872}
Klein gọi nhóm các chuyển động, các phép đồng dạng và các phép phản xạ của không gian là nhóm chính, và ông gọi các tính chất mà nó giữ nguyên là các tính chất hình học. Chứng tỏ rằng trong mặt phẳng nhóm này là $\mathrm{Sim}(2)$, và nhóm con ổn định của $0$ là nhóm các ánh xạ $u \mapsto k Q u$ với $k > 0$ và $Q$ thuộc $\mathrm{O}(2)$. Trong các tính chất "tam giác $ABC$ có một góc vuông" và "đoạn thẳng $AB$ có độ dài $1$", tính chất nào là hình học theo nghĩa của Klein?
:::

::: exercise exr:erl-laguerre {level=4 source=cayley1859}
Cách dựng của Cayley cũng cho góc Euclid. Cho $I = [1 : i : 0]$ và $\bar I = [1 : -i : 0]$, hai điểm phức của đường thẳng $z = 0$ nằm trên mỗi đường tròn $x^2 + y^2 = r^2 z^2$. Cho hai đường thẳng qua $0$ có các phương $(\cos \alpha, \sin \alpha)$ và $(\cos \beta, \sin \beta)$, và cho $L_\alpha = [\cos \alpha : \sin \alpha : 0]$ và $L_\beta$ là các điểm của chúng trên $z = 0$. Chứng tỏ rằng $(I, \bar I; L_\alpha, L_\beta) = e^{2 i (\alpha - \beta)}$, nên góc giữa hai đường thẳng bằng $\tfrac{1}{2i} \log$ của một tỉ số kép, sai khác dấu và bội của $\pi$.
:::

::: exercise exr:erl-transfer-conic {level=4 source=hawkins1984}
Chương trình của Klein so sánh hai hình học qua một song ánh chuyển tác động nhóm này thành tác động nhóm kia. Cho $\nu(t) = [1 : t : t^2]$ với $t$ thuộc $\mathbb{R}$, và $\nu(\infty) = [0 : 0 : 1]$. Chứng tỏ rằng $\nu$ là một song ánh từ $\mathbb{RP}^1$ lên cônic $y^2 = x z$. Với $g(t) = (a t + b) / (c t + d)$ và $a d - b c \ne 0$, tìm một ma trận $3 \times 3$ $M$ với $\nu(g(t)) = [M (1, t, t^2)^{\mathsf T}]$. Vậy đường thẳng xạ ảnh với $\mathrm{PGL}_2(\mathbb{R})$ là một cônic với các ánh xạ xạ ảnh giữ nguyên nó.
:::

::: exercise exr:erl-product-geometry {level=4 source=thurston1982}
Cho $X = S^2 \times \mathbb{R}$, và cho $G = \mathrm{O}(3) \times \mathrm{E}(1)$ tác động theo $(A, h) \cdot (x, s) = (A x, h(s))$, trong đó $\mathrm{E}(1)$ là nhóm các ánh xạ $s \mapsto \pm s + c$. Chứng tỏ rằng tác động này bắc cầu, tìm nhóm con ổn định của $(e_3, 0)$, và viết $X$ dưới dạng $G / H$. Chứng tỏ rằng không phần tử nào của nhóm con ổn định biến một hướng dọc theo $\mathbb{R}$ tại $(e_3, 0)$ thành một hướng dọc theo $S^2$.
:::

## Cùng trao đổi

- Chương trình của Klein đặt nhóm lên trước và không gian xuống sau. Có định lý nào của tập sách này mà bạn thấy dễ phát biểu theo nhóm hơn là theo các điểm không?
- Ba mặt phẳng mêtric có cùng nhóm con ổn định $\mathrm{O}(2)$, và @thm:erl-three-reflections có một chứng minh chung cho cả ba. Ở đâu trong các chứng minh của tập sách này dấu của độ cong có vai trò, và ở đâu thì không?
