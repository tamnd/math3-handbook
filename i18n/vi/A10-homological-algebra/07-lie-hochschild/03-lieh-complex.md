---
title: "Phức Chevalley-Eilenberg"
source: content/A10-homological-algebra/07-lie-hochschild/03-lieh-complex.md
source_hash: "98467883"
translator: agent
reviewed_by: ""
---

## Phần tử bất biến và các hàm tử dẫn xuất

Cho $\mathfrak{g}$ là một đại số Lie có số chiều hữu hạn $n$, và cho $M$ là một $\mathfrak{g}$-môđun. Các *phần tử bất biến* của $M$ lập thành
$$ M^{\mathfrak{g}} = \{m \in M : xm = 0 \text{ với mọi } x \in \mathfrak{g}\} = \operatorname{Hom}_{U(\mathfrak{g})}(k, M) . $$ {#eq:lieh-invariants}
Hàm tử $M \mapsto M^{\mathfrak{g}}$ là khớp trái.

::: definition def:lieh-cohomology (Đối đồng điều của đại số Lie) {lean="none: Mathlib có các đối xích Chevalley Eilenberg ở các bậc thấp, nhưng không có đối đồng điều đại số Lie ở mọi bậc như Ext"}
**Đối đồng điều của đại số Lie** $\mathfrak{g}$ với giá trị trong $M$ là $H^q(\mathfrak{g}, M) = \operatorname{Ext}^q_{U(\mathfrak{g})}(k, M)$ với $q \geq 0$, tức các hàm tử dẫn xuất phải của hàm tử lấy phần tử bất biến.
:::

Để tính nó, ta cần một giải thức xạ ảnh của $k$ trên $U = U(\mathfrak{g})$. Nếu $\mathfrak{g}$ là abel với cơ sở $x_1, \dots, x_n$, thì $U = k[x_1, \dots, x_n]$, và phức Koszul $U \otimes \Lambda^\bullet(\mathfrak{g})$ là một giải thức tự do (@thm:exto-koszul-regular). Với một $\mathfrak{g}$ tổng quát, chỉ cần một phần hiệu chỉnh. Đặt $V_q = U \otimes_k \Lambda^q(\mathfrak{g})$ và
$$ \begin{aligned} d(u \otimes x_1 \wedge \dots \wedge x_q) = {} & \sum_{i} (-1)^{i+1} ux_i \otimes x_1 \wedge \dots \widehat{x_i} \dots \wedge x_q \\ & + \sum_{i<j} (-1)^{i+j} u \otimes [x_i, x_j] \wedge x_1 \wedge \dots \widehat{x_i} \dots \widehat{x_j} \dots \wedge x_q . \end{aligned} $$ {#eq:lieh-ce-d}
Dấu mũ có nghĩa là nhân tử được bỏ đi. Nếu hai nhân tử kề nhau $x_i$ và $x_{i+1}$ bằng nhau, thì các số hạng bên phải là $0$ hoặc triệt tiêu theo từng cặp, nên $d$ được xác định đúng trên $\Lambda^q(\mathfrak{g})$. Nó là một đồng cấu của các $U$-môđun trái. @fig:lieh-complex cho thấy các số hạng với $n = 3$.

::: figure fig:lieh-complex {fig=a10-lieh-complex width=0.95}
Phức của một đại số Lie với cơ sở $x, y, z$. Mỗi mũi tên lấy một nhân tử ra khỏi tích ngoài và đặt nó vào $U$. Mũi tên nét đứt là phần hiệu chỉnh bởi móc $[x, y] = z$. Các móc khác là $0$.
:::

::: lemma lem:lieh-homotopy (Hai toán tử) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
Với $y \in \mathfrak{g}$, cho $e_y(u \otimes \omega) = u \otimes y \wedge \omega$ và $L_y(u \otimes \omega) = uy \otimes \omega - u \otimes \operatorname{ad}_y\omega$, trong đó $\operatorname{ad}_y(x_1 \wedge \dots \wedge x_q) = \sum_j x_1 \wedge \dots \wedge [y, x_j] \wedge \dots \wedge x_q$. Khi đó
$$ de_y + e_yd = L_y, \qquad dL_y = L_yd, \qquad d^2 = 0 . $$ {#eq:lieh-cartan}
:::

::: proof
Trong $d(u \otimes y \wedge \omega)$, nhân tử $y$ đứng đầu. Số hạng chuyển nó vào $U$ là $uy \otimes \omega$. Các số hạng với một móc $[y, x_j]$ có dấu $(-1)^{1 + (j+1)} = (-1)^j$, và tổng của chúng là $-u \otimes \operatorname{ad}_y\omega$. Trong mọi số hạng khác, $y$ ở lại, và mỗi chỉ số lớn hơn một đơn vị so với trong $d(u \otimes \omega)$. Dấu của tổng thứ nhất thay đổi, nhưng $(-1)^{i+j}$ không thay đổi. Trong các số hạng sau này, $[x_i, x_j]$ đứng trước $y$, và việc chuyển $y$ lên đầu lại cho $-1$. Vậy tổng của chúng là $-e_yd(u \otimes \omega)$. Đây là đẳng thức thứ nhất.

Một phép tính trực tiếp, với đồng nhất thức Jacobi cho đẳng thức thứ hai, cho
$$ L_ye_z - e_zL_y = -e_{[y,z]}, \qquad L_yL_z - L_zL_y = -L_{[y,z]} . $$ {#eq:lieh-operators}
Đặt $D = dL_y - L_yd$. Nó là $0$ trên $V_0$. Theo đẳng thức thứ nhất và @eq:lieh-operators,
$$ \begin{aligned} De_z &= d(e_zL_y - e_{[y,z]}) - L_y(L_z - e_zd) \\ &= (L_z - e_zd)L_y - L_{[y,z]} + e_{[y,z]}d - L_yL_z + (e_zL_y - e_{[y,z]})d \\ &= (L_zL_y - L_yL_z - L_{[y,z]}) - e_z(dL_y - L_yd) = -e_zD . \end{aligned} $$
Các phần tử $e_z(u \otimes \omega)$ sinh ra không gian $V_{q+1}$, nên $D = 0$ trên mọi $V_q$ bằng quy nạp theo $q$. Khi đó
$$ d^2e_y = d(L_y - e_yd) = L_yd - (L_y - e_yd)d = e_yd^2 , $$
và $d^2 = 0$ suy ra bằng cùng phép quy nạp, vì $d^2 = 0$ trên $V_0$.
:::

::: theorem thm:lieh-resolution (Giải thức Chevalley-Eilenberg) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
Phức $0 \to V_n \xrightarrow{d} \cdots \xrightarrow{d} V_1 \xrightarrow{d} V_0 \xrightarrow{\varepsilon} k \to 0$ là khớp. Vậy $V$ là một giải thức của $k$ gồm các $U(\mathfrak{g})$-môđun tự do có hạng hữu hạn.
:::

::: proof
Cho $F_pV$ là phức con với các số hạng $F_{p-q} \otimes \Lambda^q(\mathfrak{g})$ ở bậc $q$, trong đó $F_p \subseteq U$ như trong @eq:lieh-graded. Trong $F_pV/F_{p-1}V$, tổng thứ hai của @eq:lieh-ce-d là $0$, vì nó không nâng bậc trong $U$. Theo @eq:lieh-graded, tổng trực tiếp của các phức $F_pV/F_{p-1}V$ là $k[x_1, \dots, x_n] \otimes \Lambda^\bullet(\mathfrak{g})$ với vi phân của phức Koszul của $x_1, \dots, x_n$. Các biến lập thành một dãy chính quy, nên đồng điều là $k$ ở bậc $0$ (@thm:exto-koszul-regular), và $k$ này đến từ $p = 0$. Vậy $F_pV/F_{p-1}V$ là acyclic với $p \geq 1$, và $F_0V = k$. Theo dãy khớp dài, $F_{p-1}V \to F_pV$ là một tựa đẳng cấu với $p \geq 1$. Phức $V$ là hợp của các $F_pV$, nên $k = F_0V \to V$ là một tựa đẳng cấu theo @prop:lexh-filtered. Vậy $H_q(V) = 0$ với $q > 0$. Ánh xạ $k \to H_0(V) \xrightarrow{\varepsilon} k$ là đồng nhất, nên $\varepsilon$ là một đẳng cấu trên $H_0(V)$.
:::

## Công thức cho các đối xích

Một ánh xạ $U$-tuyến tính $V_q \to M$ là một ánh xạ tuyến tính $\Lambda^q(\mathfrak{g}) \to M$, tức là một ánh xạ thay phiên $f$ của $q$ biến trong $\mathfrak{g}$ với giá trị trong $M$. Cho $C^q(\mathfrak{g}, M)$ là không gian các ánh xạ này. Theo @eq:lieh-ce-d, vi phân trở thành
$$ \begin{aligned} (df)(x_1, \dots, x_{q+1}) = {} & \sum_{i} (-1)^{i+1} x_i f(\dots \widehat{x_i} \dots) \\ & + \sum_{i<j} (-1)^{i+j} f([x_i, x_j], \dots \widehat{x_i} \dots \widehat{x_j} \dots) . \end{aligned} $$ {#eq:lieh-ce}
Đây là **phức Chevalley-Eilenberg** $C^\bullet(\mathfrak{g}, M)$, và đối đồng điều của nó là $H^\bullet(\mathfrak{g}, M)$. Như với các nhóm, ta dùng các đối xích không có dấu. Ánh xạ $f \mapsto \varepsilon_qf$ của @eq:exto-epsilon so sánh chúng với các đối xích của Chương 5. Ở các bậc thấp, với $m \in M$ và các ánh xạ $f$ của một và hai biến:
$$ \begin{aligned} (dm)(x) &= xm, \\ (df)(x, y) &= x f(y) - y f(x) - f([x, y]), \\ (df)(x, y, z) &= x f(y, z) - y f(x, z) + z f(x, y) \\ &\quad - f([x, y], z) + f([x, z], y) - f([y, z], x) . \end{aligned} $$ {#eq:lieh-low}

::: corollary cor:lieh-vanishing (Triệt tiêu phía trên số chiều) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
$H^q(\mathfrak{g}, M) = 0$ với $q > \dim \mathfrak{g}$. Nếu $\dim M$ hữu hạn, thì $\dim C^q(\mathfrak{g}, M) = \binom{n}{q}\dim M$.
:::

Đây là @thm:talg-exterior-basis.

::: example ex:lieh-affine (Đại số có số chiều 2)
Lấy $\mathfrak{b}$ với $[x, y] = y$, và cho $k_\lambda$ là môđun có số chiều $1$ với $x$ tác động như $\lambda \in k$ và $y$ như $0$. Phức là $k \to k^2 \to k$. Với $m \in k_\lambda$, ta có $(dm)(x) = \lambda m$ và $(dm)(y) = 0$. Với $f \in C^1$, ta có $(df)(x, y) = \lambda f(y) - f(y) = (\lambda - 1)f(y)$. Vậy các số chiều của $H^0, H^1, H^2$ là $1, 1, 0$ với $\lambda = 0$, rồi $0, 1, 1$ với $\lambda = 1$, và $0, 0, 0$ với mọi $\lambda$ khác.
:::

::: algorithm alg:lieh-ce (Đối đồng điều của một đại số Lie)
Đầu vào: các số $c_{ij}^l$ với $[e_i, e_j] = \sum_l c_{ij}^le_l$, các ma trận của $e_1, \dots, e_n$ trên $M$, và trường $\mathbb{Q}$ hoặc $\mathbb{F}_p$. Đầu ra: $\dim H^q(\mathfrak{g}, M)$ với mọi $q$.

1. Với mỗi $q$, đánh số các tập con $S \subseteq \{1, \dots, n\}$ có $q$ phần tử. Một đối xích $f$ là danh sách các giá trị $f(e_S) \in M$ của nó.
2. Với mỗi $T$ có $q + 1$ phần tử, viết $(df)(e_T)$ theo @eq:lieh-ce. Trong tổng thứ hai, viết $[e_i, e_j]$ trong cơ sở và sắp xếp mỗi tích ngoài. Dấu là $(-1)^r$ nếu $r$ phần tử của phần còn lại nhỏ hơn chỉ số mới. Số hạng là $0$ nếu phần còn lại chứa chỉ số đó.
3. Cho $r_q$ là hạng của ma trận của $d$ trên $C^q$, với $r_{-1} = 0$. Trả về $\binom{n}{q}\dim M - r_q - r_{q-1}$.
:::

Hàm `Cochains` của gói `examples/A10/lieh` làm các bước 1 và 2, và `Betti` làm bước 3.

::: check chk:lieh-complex
1. Kiểm tra $d^2(1 \otimes x \wedge y) = 0$ trong $V_0$.
2. Chỉ ra rằng $df = 0$ với mọi $f \in C^2(\mathfrak{sl}_2, k)$.
3. Tìm $\dim H^n(\mathfrak{g}, k)$ với một $\mathfrak{g}$ abel có số chiều $n$.
:::
