---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/solutions.md
source_hash: "0a3c01b6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:adrc-opening

1. Khi và chỉ khi $b = 0$. Khi đó $-az^{-1}$ là một tích phân.
2. Hàm $x^2y$. Dạng $y\,dx$ không đóng, vì $d(y\,dx) = dy \wedge dx \neq 0$, trong khi mọi $dg$ đều đóng.
3. Các số mũ với $m \equiv -1$ modulo $3$ là $-4$, $-1$, $2$, $5$ và $8$.
:::

::: answer chk:adrc-definition

1. Chỉ với $0 \leq m \leq n$. Nhóm này là đối đồng điều của phức các dạng toàn cục, và không có dạng nào có bậc lớn hơn $n$.
2. Với $c \in C^{p,q}$, ta được $\partial\partial c = ddc + (-1)^p d\check{d}c + (-1)^{p+1}\check{d}dc + \check{d}\check{d}c = 0$. Dấu đó làm cho hai số hạng hỗn hợp triệt tiêu nhau, vì $d$ và $\check{d}$ giao hoán.
3. Ở đây $q = 1$ và $p' = 1$, nên $c \cdot c' = -c \cup c'$.
:::

::: answer chk:adrc-computations

1. Theo @prop:adrc-homotopy, các nhóm này là các nhóm của $\mathbb{G}_m$: $k$ với $n = 0$, $k \cdot \bigl[\frac{dz}{z}\bigr]$ với $n = 1$, và $0$ với $n \geq 2$.
2. Quy tắc với $m = 0$ nói rằng $\frac{5}{2}x^4\,\omega = dy$, nên $x^4\,\omega \sim 0$. Với $m = 2$, ta được $\frac{9}{2}x^6\,\omega \sim -2x\,\omega$, nên $x^6\,\omega \sim -\frac{4}{9}x\,\omega$.
3. Chứng minh đó chỉ dùng số chiều của các $H^q(\mathbb{P}^n, \Omega^p)$ và các dãy khớp. Công thức Bott cho $\Omega^p$ không có phép xoắn là như nhau trên mọi trường. Không có phép lấy tích phân nào.
4. Đường cong này không trơn. Đạo hàm của $y^2 - f$ theo hướng $y$ là $2y = 0$, nên đường cong kỳ dị ở phía trên các nghiệm của $f'(x) = x^2 + a$. Trên một bao đóng đại số, có một nghiệm như vậy.
:::

::: answer chk:adrc-spectral-sequence

1. Chỉ có hàng $q = 0$ khác $0$, với các số hạng $\Omega^p_X(X)$ và $d_1 = d$. Vậy $E_2^{p,0}$ là đối đồng điều của phức các dạng toàn cục, và dãy phổ dừng lại ở đó. Đây là @prop:adrc-cech với $X$ afin.
2. Theo tính đối xứng, $h^{2,1} = 0$. Các mũi tên $d_1$ đi từ $E_1^{0,1}$ và đi vào $E_1^{2,1}$ là $0$, và cả hai $d_2$ cũng vậy. Các mũi tên còn lại là $E_1^{0,0} \to E_1^{1,0} \to E_1^{2,0}$ và $E_1^{0,2} \to E_1^{1,2} \to E_1^{2,2}$. (Mũi tên đầu tiên là $0$ trên các hằng số, và mũi tên cuối cùng là $0$ theo @lem:adrc-trace-exact.)
3. Các số chiều là $1, 0, 22, 0, 1$ với tổng là $24$. Cách kia là $\chi(\mathcal{O}_X) - \chi(\Omega^1_X) + \chi(\Omega^2_X) = 2 + 20 + 2 = 24$.
4. Đường cong này là một lược đồ trên $\mathbb{C}$, và ở đó nó có các số chiều $1, 2g', 1$, trong đó $g'$ là giống của nó trên $\mathbb{C}$. Vì $\mathbb{C}/\mathbb{R}$ tách được, các dạng trên $\mathbb{R}$ và trên $\mathbb{C}$ là như nhau. Vậy trên $\mathbb{R}$, các số chiều là $2, 4g', 2$, và với $g = h^1(X, \mathcal{O}_X) = 2g'$, chúng là $2, 2g, 2$.
:::

::: answer chk:adrc-duality

1. Đối chu trình của $\mathcal{L}^{\otimes \ell}$ có các thành phần $\frac{d(g_{ij}^\ell)}{g_{ij}^\ell} = \ell\,\frac{dg_{ij}}{g_{ij}} = 0$.
2. Theo @prop:adrc-kunneth, chỉ có các $h^{p,p}$ khác $0$, với $h^{0,0} = 1$, $h^{1,1} = 2$, $h^{2,2} = 2$, $h^{3,3} = 1$. Mọi nhóm bậc lẻ là $0$, và các nhóm bậc chẵn có số chiều $1, 2, 2, 1$.
3. Với $n = 1$, thiết diện $D$ gồm các điểm và nói chung không liên thông. Bước cuối cùng cũng cần $H^{n-1}(D, \omega_D(am)) = 0$ với $m$ lớn, mà điều này sai khi $n - 1 = 0$.
4. Ta có $H^0_{\mathrm{dR}} = k$ và $H^2_{\mathrm{dR}} = 0$. Vậy không có vết, và phần 1 sai. Lược đồ này không xạ ảnh.
:::

::: answer chk:adrc-comparison

1. Với $\mathbb{C}$ bỏ đi $r$ điểm, chúng là $1, r$, theo @eq:adrc-line. Với một đường cong giống $g$, chúng là $1, 2g, 1$ theo @prop:adrc-curves.
2. Trên $\mathbb{G}_m$, ánh xạ $H^0(X, \mathcal{O}_X) \to H^0(X^{\mathrm{an}}, \mathcal{O}_{X^{\mathrm{an}}})$ không toàn ánh: $e^z$ không thuộc ảnh. Vậy các ánh xạ trên các số hạng thứ ba không phải là đẳng cấu, và ta không có điểm bắt đầu để dùng bổ đề năm.
:::

## Bài tập

::: solution exr:adrc-three-points
Theo @eq:adrc-line, $\frac{dz}{z}$, $\frac{dz}{z-1}$ và $\frac{dz}{z+1}$ cho ta một cơ sở. Phép phân tích thành phân thức đơn giản cho ta
$$ \frac{dz}{z^3 - z} = -\frac{dz}{z} + \frac{1}{2}\,\frac{dz}{z-1} + \frac{1}{2}\,\frac{dz}{z+1} , $$
nên các tọa độ là $(-1, \frac{1}{2}, \frac{1}{2})$. Dạng thứ hai là $d\bigl(-\frac{1}{2(z^2-1)}\bigr)$, nên lớp của nó là $0$.
:::

::: solution exr:adrc-quadric
Các số Hodge của $\mathbb{P}^1$ là $h^{0,0} = h^{1,1} = 1$. Theo @prop:adrc-kunneth, $h^{0,0} = h^{2,2} = 1$ và $h^{1,1} = 2$, còn mọi số khác là $0$. Vậy hình thoi có các hàng $1$; $0, 0$; $0, 2, 0$; $0, 0$; $1$. Điều này phù hợp với mặt bậc $2$ trong @ex:adrc-surfaces.

Gọi $u$ và $v$ là các kéo lùi của $c_1(\mathcal{O}(1))$ từ hai nhân tử. Theo @eq:adrc-kunneth và @prop:adrc-chern-powers, các lớp $1, u, v, uv$ lập thành một cơ sở. Vành này là $k[u, v]/(u^2, v^2)$ với $u$, $v$ có bậc $2$. Vì $\mathcal{O}(a, b) = \operatorname{pr}_1^\ast\mathcal{O}(a) \otimes \operatorname{pr}_2^\ast\mathcal{O}(b)$, ta được $c_1(\mathcal{O}(a, b)) = au + bv$.
:::

::: solution exr:adrc-dlog
Ta có $d(u^{-1}) = -u^{-2}\,du$, nên $d(u^{-1}\,du) = -u^{-2}\,du \wedge du = 0$. Quy tắc $\frac{d(uv)}{uv} = \frac{du}{u} + \frac{dv}{v}$ cho ta đồng cấu cần tìm. Các phần tử khả nghịch của $k[z, z^{-1}]$ là $cz^m$ với $c \in k^\times$ và $m \in \mathbb{Z}$, và chúng được gửi đến $m\bigl[\frac{dz}{z}\bigr]$. Lớp $\bigl[\frac{dz}{z}\bigr]$ khác $0$ trên mọi trường. Vậy trong đặc số $0$, hạt nhân là $k^\times$. Trong đặc số $\ell$, hạt nhân gồm mọi $cz^m$ với $\ell \mid m$.
:::

::: solution exr:adrc-node

1. Vành $B$ có cơ sở $1, x^i, y^i$ với $i \geq 1$. Môđun $\Omega_{B/k}$ được sinh bởi $dx$, $dy$ với hệ thức $x\,dy + y\,dx = 0$. Nhân với $x$ và với $y$, ta được $x^2\,dy = 0$ và $y^2\,dx = 0$. Vậy các phần tử $x^i\,dx$, $y^i\,dy$ với $i \geq 0$ và $x\,dy = -y\,dx$ sinh ra không gian này. Chúng độc lập, vì các hệ thức được sinh tuyến tính bởi các bội $x^i(x\,dy + y\,dx)$ và $y^i(x\,dy + y\,dx)$ với $i \geq 0$. Vậy $x\,dy \neq 0$, còn $x \cdot x\,dy = 0$ và $y \cdot x\,dy = xy\,dy = 0$.
2. Môđun $\Omega^2_{B/k}$ được sinh bởi $dx \wedge dy$, với $x\,dx \wedge dy = 0$ và $y\,dx \wedge dy = 0$. Vậy nó là $k \cdot dx \wedge dy$. Ta có $d(x\,dy) = dx \wedge dy$, và $d$ bằng $0$ trên mọi $x^i\,dx$ và $y^i\,dy$. Các dạng này là các vi phân của $\frac{x^{i+1}}{i+1}$ và $\frac{y^{i+1}}{i+1}$. Vậy đối đồng điều là $k$ ở bậc $0$, và là $0$ ở các bậc $1$ và $2$. Đây là đối đồng điều của một điểm, và hai đường thẳng cắt nhau trên $\mathbb{C}$ có thể co về một điểm.
3. Không gian thương có cơ sở $x\,dy$ và có số chiều $1$. Trên một đường cong trơn, $\Omega^1$ là tự do địa phương, nên nó không có phần tử nào như $x\,dy$, tức là phần tử bị $x$ và $y$ triệt tiêu. Hơn nữa, trên một đường cong trơn, $\Omega^2 = 0$, nên $H^1$ là thương của $\Omega^1$ theo các dạng khớp. Ở đây, thương này quá lớn, và chỉ các dạng bậc $2$ mới hiệu chỉnh được nó.
:::

::: solution exr:adrc-punctured-plane
Đặt $U = \{x \neq 0\} \cong \mathbb{G}_m \times \mathbb{A}^1$ và $V = \{y \neq 0\}$. Theo @prop:adrc-homotopy, $U$ có đối đồng điều lần lượt là $k$ và $k \cdot \bigl[\frac{dx}{x}\bigr]$ ở các bậc $0$ và $1$, và với $V$ cũng tương tự. Theo @prop:adrc-kunneth, $U \cap V = \mathbb{G}_m^2$ có các số chiều $1, 2, 1$ với các cơ sở $1$; $\bigl[\frac{dx}{x}\bigr], \bigl[\frac{dy}{y}\bigr]$; $\bigl[\frac{dx}{x} \wedge \frac{dy}{y}\bigr]$. Trong dãy Mayer-Vietoris (@prop:adrc-rules), ánh xạ ở bậc $0$ là $k^2 \to k$, toàn ánh với hạt nhân $k$. Ánh xạ ở bậc $1$ là một đẳng cấu. Vậy $H^0_{\mathrm{dR}}(X/k) = k$, $H^1 = H^2 = 0$ và $H^3_{\mathrm{dR}}(X/k) \cong H^2_{\mathrm{dR}}(U \cap V/k) = k$.

Một cơ sở là dạng $\frac{dx \wedge dy}{xy}$ trên $U \cap V$, xem như một đối xích trong $C^{2,1}$. Nếu $X$ afin, mọi nhóm ở các bậc lớn hơn $2$ sẽ bằng $0$. Các số $1, 0, 0, 1$ là các số Betti của mặt cầu $S^3$.
:::

::: solution exr:adrc-residue-sequence

1. Gọi $\mathcal{A}_m$ là phức $\mathcal{O}_X(mD) \to \Omega^1_X((m+1)D)$, nên $\mathcal{A}_0$ là phức $\mathcal{O}_X \to \Omega^1_X(\log D)$. Với $m \geq 1$, thương $\mathcal{A}_m/\mathcal{A}_{m-1}$ tại mỗi $P_i$ là ánh xạ từ $k \cdot t^{-m}$ đến $k \cdot t^{-m-1}\,dt$ với $t^{-m} \mapsto -mt^{-m-1}\,dt$. Ánh xạ này là một đẳng cấu trong đặc số $0$. Vậy thương này acyclic, và $\mathcal{A}_{m-1} \to \mathcal{A}_m$ là một tựa đẳng cấu. Phức $j_\ast\mathcal{O}_U \to j_\ast\Omega^1_U$ là hợp của mọi $\mathcal{A}_m$, nên $\mathcal{A}_0$ tựa đẳng cấu với nó. Với một phủ afin hữu hạn $(U_i)$ của $X$, các tập $U_i \cap U$ là afin và phủ $U$. Phức Čech của $j_\ast\Omega^\bullet_U$ đối với $(U_i)$ là phức Čech của $\Omega^\bullet_U$ đối với $(U_i \cap U)$. Vậy siêu đối đồng điều là $H^n_{\mathrm{dR}}(U/k)$ theo @prop:adrc-cech và nhận xét sau đó.
2. Thặng dư cho ta $0 \to \Omega^\bullet_X \to \mathcal{A}_0 \to \bigoplus_i k_{P_i}[-1] \to 0$, trong đó $k_{P_i}$ là một bó chọc trời. Dãy khớp dài của nó là
   $$ 0 \to H^1_{\mathrm{dR}}(X/k) \to H^1_{\mathrm{dR}}(U/k) \to k^r \to H^2_{\mathrm{dR}}(X/k) \to H^2_{\mathrm{dR}}(U/k) \to 0 . $$
   Ánh xạ đầu tiên đơn ánh vì $H^0$ của số hạng thứ ba là $0$. Nhóm cuối cùng là một thương của $H^1(X, \Omega^1_X(D))$, vì $H^2(X, \mathcal{O}_X) = 0$. Theo @lem:adrc-cup-duality, $H^1(X, \Omega^1_X(D))$ đối ngẫu với $H^0(X, \mathcal{O}_X(-D)) = 0$. Theo @prop:adrc-curves, $H^2_{\mathrm{dR}}(X/k) \cong k$. Vậy $\dim_k H^1_{\mathrm{dR}}(U/k) = 2g + r - 1$. Với $\mathbb{A}^1$ bỏ đi $r - 1$ điểm, tức là $\mathbb{P}^1$ bỏ đi $r$ điểm, số này là $r - 1$ như trong @ex:adrc-line. Với đường cong $y^2 = x^5 + 1$, có $g = 2$ và $r = 1$, số này là $4$ như trong @ex:adrc-genus-two.
:::

::: solution exr:adrc-chern-line
Cơ sở của $\mathcal{O}(m)$ trên $U_i$ là $x_i^m$. Vậy $g_{01} = z^m$, và đối xích là $m\,\frac{dz}{z}$ trên $U_0 \cap U_1$. Với $\Omega^1$, ta có $dw = -z^{-2}\,dz$, nên $g_{01} = -z^{-2}$ và $\frac{dg_{01}}{g_{01}} = -2\,\frac{dz}{z}$. Đây là đối xích của $\mathcal{O}(-2)$, đúng như phải có, vì $\Omega^1_{\mathbb{P}^1} \cong \mathcal{O}(-2)$. Theo @ex:adrc-projective-line, lớp của $\frac{dz}{z}$ là một cơ sở của $H^2_{\mathrm{dR}}(\mathbb{P}^1/k)$. Vậy trong đặc số $0$, lớp $c_1$ cho biết bậc $m$, còn trong đặc số $\ell$, nó cho biết $m$ modulo $\ell$.
:::

::: solution exr:adrc-two-quadrics

1. Ta có $\chi(\Omega^1_X) = h^{1,0} - h^{1,1} + h^{1,2}$, và $h^{1,2} = h^{1,0}$ theo @cor:sdua-hodge-symmetry.
2. Theo @thm:cpsp-intersection, $H^1(X, \mathcal{O}_X(m)) = 0$ với mọi $m$, và $h^{0,0} = 1$. Giải thức $0 \to \mathcal{O}(m-4) \to \mathcal{O}(m-2)^2 \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0$ cho ta
   $$ \chi(\mathcal{O}_X(m)) = \binom{m+4}{4} - 2\binom{m+2}{4} + \binom{m}{4} , $$
   trong đó các hệ số nhị thức là các đa thức theo $m$. Vậy $\chi(\mathcal{O}_X) = 1$, $\chi(\mathcal{O}_X(-1)) = 1$ và $\chi(\mathcal{O}_X(-2)) = 5$. Từ $h^{0,1} = 0$, ta được $h^{0,2} = 0$. Bó đối pháp là $\mathcal{O}_X(-2)^2$, nên ta có
   $$ 0 \to \mathcal{O}_X(-2)^2 \to \Omega^1_{\mathbb{P}^4}|_X \to \Omega^1_X \to 0 , \qquad 0 \to \Omega^1_{\mathbb{P}^4}|_X \to \mathcal{O}_X(-1)^5 \to \mathcal{O}_X \to 0 . $$
   Giải thức đó cũng cho ta $H^0(X, \mathcal{O}_X(-1)) = 0$. Như trong @ex:adrc-surfaces, $h^{1,0} = 0$. Hơn nữa, $\chi(\Omega^1_X) = 5 \cdot 1 - 1 - 2 \cdot 5 = -6$. Vậy $h^{1,1} = 6$. Mọi số hạng có bậc toàn phần lẻ đều là $0$, nên dãy phổ suy biến tại $E_1$. Các số chiều là $1, 0, 6, 0, 1$.
:::

::: solution exr:adrc-gysin
Phần 1 của @exr:adrc-residue-sequence không dùng giả thiết $X$ xạ ảnh. Vậy dãy thặng dư $0 \to \Omega^\bullet_X \to \mathcal{A}_0 \to k_P[-1] \to 0$ cho ta một dãy khớp dài với $H^n(X, k_P[-1]) = H^{n-1}(P, k) = H^{n-1}_{\mathrm{dR}}(P/k)$, và $\gamma$ là ánh xạ nối.

Lấy một phủ afin hữu hạn của $X$ mà trong đó đúng một tập $V$ chứa $P$, và $P$ có một phương trình $t$ trên $V$. Gọi $c$ là đối xích bằng $\frac{dt}{t}$ trên $V$ và bằng $0$ trên các tập khác. Thặng dư của nó là $1$. Nó có bậc $p = 1$ và $dc = 0$, nên $\partial c = -\check{d}c$ theo @eq:adrc-total. Đối chu trình này đại diện cho $\gamma(1)$. Giá trị của nó trên $U_i \cap U_j$ là $-(c_j - c_i)$.

Bó $\mathcal{O}_X(P)$ có cơ sở $e = t^{-1}$ trên $V$ và $e = 1$ trên các tập khác. Vậy $\frac{de_i}{e_i} = -c_i$ với mọi $i$. Từ $g_{ij} = e_j/e_i$, ta được $\frac{dg_{ij}}{g_{ij}} = -(c_j - c_i)$. Hai đối chu trình này bằng nhau, nên $\gamma(1) = c_1(\mathcal{O}_X(P))$.

Giả sử $X$ xạ ảnh và liên thông hình học. Theo lời giải của @exr:adrc-residue-sequence với $r = 1$, ta có $H^2_{\mathrm{dR}}(U/k) = 0$. Vậy $\gamma$ ánh xạ $k$ lên toàn bộ $H^2_{\mathrm{dR}}(X/k) \cong k$, và $\gamma(1) \neq 0$.
:::

::: solution exr:adrc-abelian-surface
Cả hai đường cong đều có các số Hodge $h^{0,0} = h^{1,0} = h^{0,1} = h^{1,1} = 1$. Theo @prop:adrc-kunneth, hình thoi có các hàng $1$; $2, 2$; $1, 4, 1$; $2, 2$; $1$. Các số de Rham của một đường cong là $1, 2, 1$, và các tích cho ta $1, 4, 6, 4, 1$. Đây là các tổng của các hàng.

Gọi $V$ và $V'$ là các kéo lùi của $H^1_{\mathrm{dR}}(E/k)$ và $H^1_{\mathrm{dR}}(E'/k)$. Theo @eq:adrc-kunneth, $H^1_{\mathrm{dR}}(X/k) = V \oplus V'$. Tích của hai lớp bậc $1$ là phản đối xứng, và $2 \neq 0$, nên mọi bình phương đều là $0$ và tích được xác định trên $\Lambda^2(V \oplus V') = \Lambda^2V \oplus (V \otimes V') \oplus \Lambda^2V'$. Phần $V \otimes V'$ được ánh xạ đẳng cấu lên $H^1 \otimes H^1$ trong @eq:adrc-kunneth. Theo @ex:adrc-elliptic-pairing, tích $[\omega][\eta]$ là một cơ sở của $H^2_{\mathrm{dR}}(E/k)$. Vậy $\Lambda^2V$ được ánh xạ đẳng cấu lên $H^2 \otimes H^0$, và $\Lambda^2V'$ được ánh xạ đẳng cấu lên $H^0 \otimes H^2$. Ba ảnh này hợp lại là $H^2_{\mathrm{dR}}(X/k)$.
:::

::: solution exr:adrc-pole-order

1. Đặt $\omega = dx/y$. Như trong @ex:adrc-genus-two, $\omega$ sinh ra các dạng trên $U$, nên mọi dạng đều là $(P(x) + Q(x)y)\,\omega$, và $Q(x)y\,\omega = Q(x)\,dx$ là khớp. Ta có
   $$ d(x^my) = \Bigl(mx^{m-1}f + \frac{1}{2}x^mf'\Bigr)\omega . $$
   Nếu $f$ có hệ số cao nhất là $c$, thì biểu thức trong ngoặc có số hạng cao nhất là $c\bigl(m + g + \frac{1}{2}\bigr)x^{m+2g}$. Nhân tử này khác $0$. Vậy ta có thể khử mọi lũy thừa $x^n$ với $n \geq 2g$, và không có $P$ khác $0$ nào có bậc nhỏ hơn $2g$ cho ta một dạng khớp. Tại $O$, dạng $dx$ có một cực điểm cấp $3$. Vậy ở đó $\omega$ có cấp $2g - 2$, và $x^i\omega$ có cấp $2g - 2 - 2i$.
2. Các cấp của $x^j\omega$ là chẵn, các cấp của $x^jy\,\omega$ là lẻ, và tất cả đều khác nhau. Vậy một dạng có một cực điểm cấp nhiều nhất là $m$ khi và chỉ khi mỗi số hạng của nó đều như vậy. Với $x^j\omega$, điều này có nghĩa là $2j \leq m + 2g - 2$. Do đó $\dim_k P_m = \min(g + \lfloor m/2 \rfloor, 2g)$. Không gian $P_0$ có cơ sở gồm các $x^j\omega$ với $j < g$. Các dạng này chính quy trên $X$, nên $P_0$ là ảnh của $H^0(X, \Omega^1_X)$, tức là $F^1H^1_{\mathrm{dR}}(X/k)$.
3. Theo @eq:adrc-reduction, $x^{m+4}\omega \sim -\frac{2m}{2m+5}x^{m-1}\omega$. Với $m = 4$, ta được $x^8\omega \sim -\frac{8}{13}x^3\omega$. Với $m = 5$, ta được $x^9\omega \sim -\frac{2}{3}x^4\omega \sim 0$. Với $m = 9$, ta được $x^{13}\omega \sim -\frac{18}{23}x^8\omega \sim \frac{144}{299}x^3\omega$.
4. Đa thức $f$ bất khả quy modulo $2$, nên nó không có nghiệm bội. Ở đây $x^{m+6}\omega \sim \frac{1}{2m+7}\bigl((2m+1)x^m - 2mx^{m-1}\bigr)\omega$. Vậy mỗi bước từ $x^n$ chia cho $2n - 5$. Chương trình cho ta
   $$ x^6\omega \sim \tfrac{1}{7}\omega , \quad x^7\omega \sim \tfrac{1}{9}(3x - 2)\,\omega , \quad \dots , \quad x^{12}\omega \sim \tfrac{1}{19}\bigl(\tfrac{13}{7} - 12x^5\bigr)\omega . $$
   Các số nguyên tố đó là các ước của các số $2j - 5$ với $6 \leq j \leq n$. Số nguyên tố $2$ không bao giờ xuất hiện.
:::

::: solution exr:adrc-periods
Bài tập này do ta tự đặt ra. Các bước theo chứng minh thông thường của các hệ thức song tuyến tính của Riemann.

1. Dạng $\alpha - \alpha_1\,dt_1 - \alpha_2\,dt_2$ là đóng, và các tích phân của nó trên $\gamma_1$ và $\gamma_2$ là $0$. Vậy tích phân của nó dọc theo các đường đi từ một điểm cố định xác định một hàm, và dạng này là khớp. Theo định lý Stokes, một dạng khớp nhân với một dạng đóng có tích phân bằng $0$. Vậy ta có thể thay $\alpha$ bằng $\alpha_1\,dt_1 + \alpha_2\,dt_2$, và với $\beta$ cũng tương tự. Khi đó $\alpha \wedge \beta = (\alpha_1\beta_2 - \alpha_2\beta_1)\,dt_1 \wedge dt_2$, và tích phân của $dt_1 \wedge dt_2$ là $1$.
2. Đặt $h = -2x^2/y$, nên $\tilde{\eta} = x\omega + d(\rho h)$. Ở ngoài đĩa, dạng này là $x\omega$. Ở nơi $\rho = 1$, nó là $x\omega + dh = -(2aw^2 + 3bwv)\,\omega$, và dạng này chính quy tại $O$ theo @eq:adrc-second-kind. Ở phần giữa, nó trơn, vì $O$ là cực điểm duy nhất của $x\omega$ và của $h$ trong đĩa. Nó đóng, và trên $\gamma_1$, $\gamma_2$, nó bằng $x\omega$. Đối chu trình $[\eta]$ gồm hai dạng chỉnh hình và hàm $h$ ở giữa chúng. Hàm $\rho$ dán chúng thành một dạng trơn.
3. Theo phần 1, tích phân này là $\omega_1\eta_2 - \omega_2\eta_1$. Ở ngoài đĩa, $\omega \wedge x\omega = 0$. Gọi $\Delta'$ là một đĩa nhỏ quanh $O$ mà trên đó $\rho = 1$. Ở đó cũng có $\omega \wedge \tilde{\eta} = 0$, vì cả hai dạng đều là bội của $dw$. Trên hình vành khăn ở giữa, $\omega \wedge \tilde{\eta} = \omega \wedge d(\rho h) = -d(\rho h\omega)$. Trên đường tròn ngoài, $\rho = 0$. Vậy định lý Stokes cho ta
   $$ \int \omega \wedge \tilde{\eta} = \oint_{\partial\Delta'} h\omega = 2\pi i\,\operatorname{res}_O(h\omega) = 2\pi i \cdot 4 = 8\pi i , $$
   vì $h\omega = (-2w^{-1} + \cdots)(-2 + \cdots)\,dw$.
4. Trong @ex:adrc-elliptic-pairing, vết đại số là $\operatorname{tr}([\omega][\eta]) = \pm 4$, tức là cùng thặng dư đó, sai khác một dấu. Nhân tử $2\pi i$ đến từ tích phân trên đường tròn nhỏ, như trong @eq:adrc-period. Định thức của các tích phân của $\omega$ và $\tilde{\eta}$ trên $\gamma_1$, $\gamma_2$ khác $0$. Một lớp trong $H^1(E^{\mathrm{an}}, \mathbb{C})$ được xác định bởi hai tích phân của nó, nên $[\omega]$ và $[\eta]$ được gửi đến một cơ sở. Điều này phù hợp với @thm:adrc-grothendieck.
:::

::: solution exr:adrc-lean
Mệnh đề đầu tiên là quy tắc cho đạo hàm của một lũy thừa, đúng với mọi phép suy dẫn. Trong đặc số $\ell$, nhân tử $\ell$ là $0$.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.CharP.Defs

open Polynomial KaehlerDifferential

variable (k : Type*) [Field k]

theorem d_pow (m : ℕ) :
    D k k[X] (X ^ m) = ((m : k[X]) * X ^ (m - 1)) • D k k[X] X := by
  rw [Derivation.leibniz_pow, mul_smul, Nat.cast_smul_eq_nsmul]

theorem d_pow_char (l : ℕ) [CharP k l] : D k k[X] (X ^ l) = 0 := by
  rw [d_pow, CharP.cast_eq_zero, zero_mul, zero_smul]
```
:::
