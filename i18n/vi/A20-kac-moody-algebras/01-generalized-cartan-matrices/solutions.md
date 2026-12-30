---
title: "Lời giải"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/solutions.md
source_hash: "be405105"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gcmx-opening

1. $P_3 (2, 1) = (4 - 4, -2 + 2) = (0, 0)$, và $P_3 (1, 1) = (-2, 1)$.
2. $P_4 (-1, -1) = (-2 + 3, 3 - 2) = (1, 1) \ge 0$. Vậy $v$ thuộc nón, và nó có $x < 0$ và $y < 0$, đúng như văn bản nói.
3. Các điều kiện là $2x - y \ge 0$ và $-2x + 2y \ge 0$, nghĩa là $x \le y \le 2x$. Chúng buộc $x \ge 0$ và sau đó $y \ge 0$. Vậy nón là hình nêm giữa đường thẳng của $(1, 1)$ và đường thẳng của $(1, 2)$, và nó nằm trong góc phần tư dương. Đây là ma trận của $B_2$, có kiểu hữu hạn.
:::

::: answer chk:gcmx-matrices

1. Ma trận thứ nhất không phải: $a_{12} = -1$ nhưng $a_{21} = 0$. Ma trận thứ hai là một ma trận Cartan suy rộng, với cặp số $(5, 1)$ trên cạnh của nó. Ma trận thứ ba không phải, vì $a_{11} = 1$.
2. Ở đây $|a_{21}| = 3 \ge |a_{12}| = 1$. Vậy có ba nét với mũi tên ở đỉnh $2$, và $\alpha_2$ là nghiệm ngắn.
3. $C = A^T$ có các hàng $(2, -1, 0)$, $(-1, 2, -2)$, $(0, -1, 2)$. Bây giờ $|a_{23}| = 2$, nên mũi tên chỉ đến $2$: sơ đồ là $1 - 2 \Leftarrow 3$, đó là sơ đồ của $C_3$.
:::

::: answer chk:gcmx-symmetrizable

1. @eq:gcmx-sym cho $-d_2 = -4 d_1$, nên $D = \operatorname{diag}(1, 4)$ và $B = D^{-1} A$ có các hàng $(2, -1)$ và $(-1, \frac{1}{2})$.
2. Cạnh $\{1, 2\}$ cho $d_2 = d_1 = 1$. Cạnh $\{2, 3\}$ cho $a_{23} d_3 = a_{32} d_2$, nghĩa là $-d_3 = -2$. Vậy $D = \operatorname{diag}(1, 1, 2)$. Nghiệm ngắn có số $d_i = 2/(\alpha_i, \alpha_i)$ lớn nhất.
3. Các tích dọc theo tam giác là $a_{12} a_{23} a_{31} = -a$ và $a_{21} a_{32} a_{13} = -b$. Theo @prop:gcmx-cycles, ma trận đối xứng hóa được khi và chỉ khi $a = b$.
:::

::: answer chk:gcmx-trichotomy

1. Với ma trận thứ nhất, $v = (1, 2)$ cho $Av = (0, -1)$, nên nó có kiểu bất định theo @cor:gcmx-vector-test; ngoài ra $ab = 5$. Với ma trận thứ hai, $v = (1, 2)$ cho $Av = (0, 0)$, nên nó có kiểu afin.
2. Mỗi hàng của $A$ có số $2$ và hai phần tử $-1$, nên $Av = 0$, và phần 2 của @cor:gcmx-vector-test áp dụng được. Đây là $A_2^{(1)}$.
3. $A(5, 3) = (1, 1) > 0$, và $A^T (5, 3) = (10 - 3, -15 + 6) = (7, -9)$. Phần 2 của định lý so sánh các kiểu, không so sánh các vectơ. Vectơ $(3, 5)$ cho $A^T (3, 5) = (1, 1) > 0$.
:::

::: answer chk:gcmx-forms

1. $P_4$ đối xứng, nên $D = I$ và $B = P_4$. Với $v = (1, 1)$ ta được $v^T B v = 2 - 3 - 3 + 2 = -2$.
2. Ma trận mới $N'$ có cùng các phần tử bằng $0$ như $N$, nên nó bất khả quy, và $N \le N'$ với $N \ne N'$. Phần 1 của @lem:gcmx-monotone cho $\rho(N) < \rho(N')$. Từ $P_1$, phần tử $a_{12} = -2$ cho $B_2$, có kiểu hữu hạn, và $a_{12} = -4$ cho $A_2^{(2)}$, có kiểu afin.
3. Tam giác có kiểu afin, vì $(1, 1, 1)$ thuộc hạt nhân của nó. Trên hai đỉnh nó có ma trận con $A_2$, có kiểu hữu hạn theo @prop:gcmx-affine-submatrix. Nếu nó chứa ở đó một ma trận $B'$ kiểu afin, @lem:gcmx-monotone sẽ cho $2 = \rho(2I - B') \le \rho(2I - A_2) < 2$.
:::

::: answer chk:gcmx-classification

1. $E_6^{(2)}$ là $0 - 1 - 2 \Leftarrow 3 - 4$ với các nhãn $1, 2, 3, 2, 1$. Quy tắc là $2 = 2$ tại $0$, $4 = 1 + 3$ tại $1$, $6 = 2 + 2 \cdot 2$ tại $2$, nơi mũi tên chỉ đến, $4 = 3 + 1$ tại $3$, và $2 = 2$ tại $4$. $D_4^{(3)}$ là $0 - 1 \Lleftarrow 2$ với các nhãn $1, 2, 1$. Quy tắc là $2 = 2$ tại $0$, $4 = 1 + 3 \cdot 1$ tại $1$, và $2 = 2$ tại $2$.
2. Trong bước (g), $p = 2$, $q = 3$ và $r = 7 \ge 6$, nên nó chứa $T_{2,3,6} = E_8^{(1)}$. Nó lớn hơn, nên nó có kiểu bất định theo @cor:gcmx-contains. Nó là $E_{10}$ của @sec:gcmx-hyperbolic.
3. Bước (e), với $m = 3$: đường đi $p_0, \dots, p_3$ mang $C_3^{(1)}$. Ở đây đường đi chính là $C_3^{(1)}$, nên nó có kiểu afin và không nằm trong danh sách hữu hạn.
:::

::: answer chk:gcmx-marks

1. Vectơ $(1, 2, 1)$ thuộc hạt nhân của $A$, và $(1, 1, 1)$ thuộc hạt nhân của $A^T$, ma trận có các hàng $(2, -2, 0)$, $(-1, 2, -1)$ và $(0, -2, 2)$. Vậy $h = 4$ và $h^\vee = 3$, như trong hàng $C_\ell^{(1)}$ với $\ell = 2$.
2. $c = A\theta = (6 - 6, -3 + 4) = (0, 1)$, nên $\hat a_{10} = 0$ và $\hat a_{20} = -1$. Vì $c_2 = 1$ và $\theta_2 = 2$, $(\theta, \theta) = (\alpha_2, \alpha_2)$, nên $\hat a_{02} = -1$ và $\hat a_{01} = 0$. Theo thứ tự $0, 1, 2$, các hàng của $\hat A$ là $(2, 0, -1)$, $(0, 2, -3)$ và $(-1, -1, 2)$. Đây là $0 - 2 \Rrightarrow 1$, tức là $G_2^{(1)}$, với các nhãn $1, 3, 2$.
3. Theo @eq:gcmx-transposes, các nhãn của $(B_\ell^{(1)})^T$ là các nhãn $1, 1, 2, \dots, 2, 1$ của $A_{2\ell-1}^{(2)}$, với $\ell + 1$ số. Tổng của chúng là $3 + 2(\ell - 2) = 2\ell - 1$. Các nhãn của $(A_{2\ell-1}^{(2)})^T$ là các nhãn của $B_\ell^{(1)}$, với tổng $2 + 2(\ell - 1) = 2\ell$.
:::

::: answer chk:gcmx-hyperbolic

1. Có, vì $ab = 6 \ge 5$, và nó là hyperbolic compact, vì các ma trận con thực sự của nó là $(2)$.
2. $E_4$ là đường đi $1, 3, 4, 2$, tức là $A_4$, với $\det = 5$. Với $E_5$, khai triển theo hàng của đỉnh cuối $5$: $\det E_5 = 2 \det E_4 - \det(A_2 \times A_1) = 10 - 6 = 4$. Cả hai đều khớp với $9 - n$. $E_5$ là $D_5$, với $\det D_5 = 4$.
3. Với $a_{12} = -2$, $v = (1, 1, 1)$ cho $Av = (-1, 0, 0)$, nên kiểu là bất định (@cor:gcmx-vector-test). Các sơ đồ con thực sự liên thông của nó là $B_2$, $A_2$ và $A_1$, tất cả đều có kiểu hữu hạn. Vậy nó là hyperbolic compact. Nó là ma trận của @ex:gcmx-not-symmetrizable.
:::

::: answer chk:gcmx-next

1. Hệ thức $[h_i, e_j] = a_{ij} e_j$: chỉ số hàng thuộc về $h_i$ và chỉ số cột thuộc về $e_j$, như trong @eq:gcmx-entry.
2. Chẳng hạn $P_1$ có kiểu hữu hạn, $P_2$ có kiểu afin và $P_4$ có kiểu bất định.
3. Với $A_1^{(1)}$: $\delta = \alpha_0 + \alpha_1$ và $K = h_0 + h_1$. Với $A_2^{(2)}$: $\delta = 2\alpha_0 + \alpha_1$ và $K = h_0 + 2h_1$.
:::

## Bài tập

::: solution exr:gcmx-size-two
Với một ma trận không phân tích được có $a_{12} = -a$ và $a_{21} = -b$, nghiệm Perron là $\sqrt{ab}$ (@sec:gcmx-trichotomy), nên nó có kiểu hữu hạn khi và chỉ khi $ab \le 3$. Điều này cho $(a, b) = (1, 1)$, đó là $A_2$; $(1, 2)$ và $(2, 1)$, đó là $B_2$ với hai cách đánh số của nó; và $(1, 3)$ và $(3, 1)$, đó là $G_2$ với hai cách đánh số của nó. Ma trận phân tích được $2I$ có hai khối $(2)$ kiểu hữu hạn; nó là $A_1 \times A_1$. Vậy có sáu ma trận thuộc bốn kiểu.
:::

::: solution exr:gcmx-transpose-type

1. $2I - A$ có các hàng $(0, -a_{12})$ và $(-a_{21}, 0)$, nên đa thức đặc trưng của nó là $t^2 - a_{12} a_{21}$. Ma trận chuyển vị cho cùng đa thức ấy. Nếu $A$ không phân tích được, các nghiệm Perron bằng nhau, và phần 1 của @thm:gcmx-trichotomy cho cùng một kiểu. Nếu không, $A = A^T = 2I$.
2. $G_2^T$ có các hàng $(2, -1)$ và $(-3, 2)$, và $w = (3, 5)$ cho $G_2^T w = (1, 1)$.
:::

::: solution exr:gcmx-marks-p3
Hạt nhân của $A$ được cho bởi $2x - 4y = 0$, nên các nhãn là $(2, 1)$. $A^T$ có các hàng $(2, -1)$ và $(-4, 2)$, hạt nhân của nó được cho bởi $2x - y = 0$, và các đối nhãn là $(1, 2)$. Vậy $h = h^\vee = 3$. @eq:gcmx-sym cho $-4 d_2 = -d_1$, nên $d = (1, \frac{1}{4})$ và $a_i / d_i = (2, 4)$, tỉ lệ với $(1, 2)$. Hàng $A_2^{(2)}$ của bảng, với $a_{01} = -4$, có cùng các số này.
:::

::: solution exr:gcmx-zero-entry

1. Điều kiện 3 không đúng. @eq:gcmx-sym với $i = 1$, $j = 2$ là $0 \cdot d_2 = -d_1$, nên $d_1 = 0$.
2. Vì $a_{12} = 0$, hệ thức Serre nói rằng $[e_1, e_2] = 0$. Áp dụng $\operatorname{ad} f_2$ và đồng nhất thức Jacobi: $0 = [f_2, [e_1, e_2]] = [[f_2, e_1], e_2] + [e_1, [f_2, e_2]]$. Số hạng thứ nhất là $0$, vì $[e_1, f_2] = 0$. Số hạng thứ hai là $[e_1, -h_2] = [h_2, e_1] = a_{21} e_1 = -e_1$. Vậy $e_1 = 0$, và phần tử sinh $e_1$ bị mất.
:::

::: solution exr:gcmx-trees

1. Với $n = 1$ lấy $D = (1)$. Cho $n \ge 2$, cho $\ell$ là một lá với đỉnh kề $p$, và cho $A'$ là $A$ bỏ đi hàng và cột $\ell$. Sơ đồ của $A'$ là một cây, nên theo giả thiết quy nạp có các $d_i > 0$, $i \ne \ell$, thỏa mãn @eq:gcmx-sym cho $A'$. Đặt $d_\ell = d_p a_{\ell p} / a_{p \ell} > 0$. Khi đó @eq:gcmx-sym đúng với cặp $(\ell, p)$, và với $(\ell, j)$ khi $j \ne p$ thì cả hai vế là $0$.
2. Ở đây $a_{10} = -2$, $a_{01} = -1$, $a_{\ell-1, \ell} = -2$ và $a_{\ell, \ell-1} = -1$. @eq:gcmx-sym cho $d_1 = 2 d_0$, rồi các $d_i$ bằng nhau dọc theo các cạnh đơn, và $d_\ell = d_{\ell-1}/2$. Vậy $d = (1, 2, \dots, 2, 1)$. Các nhãn là $(1, 2, \dots, 2, 1)$, nên $a_i / d_i = (1, 1, \dots, 1)$, đúng là các đối nhãn trong bảng.
:::

::: solution exr:gcmx-minors
Cho $J$ là một tập chỉ số khác rỗng. Sau một phép đánh số lại, $A_J$ là ma trận chéo khối, với các khối không phân tích được $A_{J_1}, \dots, A_{J_s}$ (@sec:gcmx-matrices), nên $\det A_J$ là tích các định thức của chúng. Nếu $A$ có kiểu hữu hạn, mỗi khối có kiểu hữu hạn theo phần 3 của @cor:gcmx-contains, kể cả khi $J$ là tập tất cả các chỉ số. Nếu $A$ có kiểu afin và $J$ là tập con thực sự, mỗi khối có kiểu hữu hạn theo @prop:gcmx-affine-submatrix. Một khối kiểu hữu hạn có định thức dương theo phần 3 của @thm:gcmx-trichotomy. Cuối cùng, $\det A = 0$ với kiểu afin, vì $A$ có hạng $n - 1$.
:::

::: solution exr:gcmx-path
Đặt $\theta = k\pi/(n+1)$ và $v_j = \sin(j\theta)$, với $v_0 = \sin 0 = 0$ và $v_{n+1} = \sin(k\pi) = 0$. Khi đó $(Nv)_j = v_{j-1} + v_{j+1} = 2 \sin(j\theta) \cos\theta$, theo công thức cho $\sin(x - y) + \sin(x + y)$. Ngoài ra $v_1 = \sin\theta \ne 0$, nên $v$ là một vectơ riêng ứng với $2\cos\theta$. $n$ trị riêng này khác nhau, nên chúng là tất cả các trị riêng của $N$. Số lớn nhất là $2\cos(\pi/(n+1))$, với vectơ riêng $\sin(j\pi/(n+1)) > 0$. Vậy nghiệm Perron là $2\cos(\pi/(n+1)) < 2$, và $A_n$ có kiểu hữu hạn. Khi $n$ tăng, nó dần đến $2$, nghiệm Perron của chu trình $A_n^{(1)}$, là chu trình chứa đường đi ấy.
:::

::: solution exr:gcmx-det-tree
Cố định $p$ và $q$ và đặt $f(r) = \det T_{p,q,r}$. Khai triển theo đỉnh cuối của một đường đi, như trong chứng minh của @prop:gcmx-e10, cho $\det A_k = 2 \det A_{k-1} - \det A_{k-2}$, nên $\det A_k = k + 1$, kể cả với ma trận rỗng $A_0$ có $\det = 1$. Bây giờ $T_{p,q,1}$ là một đường đi gồm $p + q - 1$ đỉnh, nên $f(1) = p + q$. Với $r \ge 2$, khai triển theo đỉnh cuối của nhánh gồm $r$ đỉnh:
$$ f(r) = 2 f(r - 1) - f(r - 2) , $$
trong đó $f(0)$ nghĩa là định thức sau khi bỏ cả nhánh cùng với đỉnh trung tâm của nó. Những gì còn lại là hai đường đi gồm $p - 1$ và $q - 1$ đỉnh, nên $f(0) = pq$. Các hiệu $f(r) - f(r-1)$ không đổi, nên $f(r) = pq + r(p + q - pq)$, đó là công thức cần tìm. Bây giờ $E_n = T_{2,3,n-3}$ cho $6 + 5(n - 3) - 6(n - 3) = 9 - n$, và $D_n = T_{2,2,n-2}$ cho $4 + 4(n - 2) - 4(n - 2) = 4$.
:::

::: solution exr:gcmx-star
Sắp thứ tự $p \le q \le r$; cây liên thông, nên ma trận không phân tích được. Nếu $p \ge 3$, thì $s \le 1$, và dấu bằng chỉ xảy ra khi $(p, q, r) = (3, 3, 3)$. Nếu $p = 2$ và $q \ge 4$, thì $s \le 1$, và dấu bằng chỉ xảy ra khi $(p, q, r) = (2, 4, 4)$. Nếu $p = 2$ và $q = 3$, thì $s > 1$ khi và chỉ khi $r \le 5$, và $s = 1$ khi $r = 6$. Nếu $p = q = 2$, thì $s > 1$. Vậy $s > 1$ cho $D_{r+2}$, $E_6$, $E_7$ và $E_8$, có kiểu hữu hạn theo @thm:gcmx-classification. Trường hợp $s = 1$ cho $E_6^{(1)}$, $E_7^{(1)}$ và $E_8^{(1)}$, có kiểu afin. Nếu $s < 1$, @exr:gcmx-det-tree cho $\det T_{p,q,r} < 0$. Một ma trận kiểu hữu hạn có định thức dương và một ma trận kiểu afin có định thức $0$, nên kiểu là bất định.
:::

::: solution exr:gcmx-dl-marks
Các đỉnh $0$ và $1$ được nối với $2$, các đỉnh $\ell - 1$ và $\ell$ được nối với $\ell - 2$, và $2, \dots, \ell - 2$ tạo thành một đường đi. Mọi cạnh đều đơn. Tại bốn lá, quy tắc là $2 \cdot 1 = 2$. Tại một đỉnh trong của đường đi, quy tắc là $2 \cdot 2 = 2 + 2$. Tại đỉnh $2$ nó là $4 = 1 + 1 + 2$, và tương tự tại $\ell - 2$. Với $\ell = 4$, đỉnh $2$ có bốn lá là các đỉnh kề, và $4 = 1 + 1 + 1 + 1$. Tổng là $4 + 2(\ell - 3) = 2\ell - 2$, số Coxeter của $D_\ell$, đúng như phần 3 của @prop:gcmx-highest-root nói.
:::

::: solution exr:gcmx-ade

1. Với $n = 1$, $M = (0)$ có một trị riêng là $0 < 2$, và $G = A_1$. Cho $n \ge 2$. Khi đó $A = 2I - M$ là một ma trận Cartan suy rộng đối xứng với các phần tử $0$ và $-1$ ngoài đường chéo, và nó không phân tích được vì $G$ liên thông. Ma trận $N$ của nó là $M$. Theo @thm:gcmx-trichotomy, nghiệm Perron của $M$ nhỏ hơn $2$ khi và chỉ khi $A$ có kiểu hữu hạn. Theo @thm:gcmx-classification, khi đó sơ đồ của nó nằm trong danh sách hữu hạn, và sơ đồ này chỉ có các cạnh đơn. Chỉ còn lại $A_n$, $D_n$, $E_6$, $E_7$ và $E_8$.
2. Tương tự, nghiệm Perron bằng $2$ khi và chỉ khi sơ đồ là một sơ đồ afin chỉ có các cạnh đơn: các chu trình $A_\ell^{(1)}$ với $\ell \ge 2$, $D_\ell^{(1)}$, $E_6^{(1)}$, $E_7^{(1)}$ và $E_8^{(1)}$.
:::

::: solution exr:gcmx-count-three
Cho $A$ là hyperbolic cỡ $3$ và $a_{ij} \ne 0$. Ma trận con trên $\{i, j\}$ không phân tích được và là ma trận con thực sự, nên nó có kiểu hữu hạn hoặc kiểu afin, và $a_{ij} a_{ji} \le 4$. Vậy $|a_{ij}| \le 4$. Chương trình chạy qua mọi ma trận cỡ $3$ với các phần tử $0, -1, \dots, -4$ ngoài đường chéo và với điều kiện 3. Nó giữ lại các ma trận liên thông kiểu bất định mà các ma trận con cỡ $2$ không có kiểu bất định. Sau đó nó giữ lại một ma trận của mỗi lớp dưới sáu phép đánh số lại. Phép kiểm thử `TestHyperbolicThree` trong `examples/A20/cartan` làm điều này. Nó tìm được $123$ lớp, trong đó $31$ lớp là compact, đúng là các con số của [@carbone2010] cho hạng $3$. Nó cũng tìm được rằng $44$ trong số $123$ lớp đối xứng hóa được.
:::

::: solution exr:gcmx-signature
Cỡ $n$ ít nhất bằng $2$, vì $(2)$ có kiểu hữu hạn. $B = D^{-1} A$ đối xứng. Cố định $i$, và cho $V_i$ là siêu phẳng $x_i = 0$. Trên $V_i$ dạng $x^T B x$ được cho bởi ma trận con $B'$ bỏ đi hàng và cột $i$. Sau một phép đánh số lại, $B'$ là ma trận chéo khối, và mỗi khối ứng với một ma trận con chính thực sự không phân tích được của $A$, có kiểu hữu hạn hoặc kiểu afin. Theo phần 2 của @thm:gcmx-form, mỗi khối nửa xác định dương. Vậy $x^T B x \ge 0$ trên $V_i$.

Chọn một cơ sở trực chuẩn gồm các vectơ riêng của $B$. Các vectơ riêng ứng với các trị riêng âm sinh ra một không gian $W$ mà trên đó dạng xác định âm. Nếu $\dim W \ge 2$, thì $W \cap V_i$ có số chiều ít nhất $2 + (n - 1) - n = 1$, và một vectơ $x \ne 0$ trong đó có $x^T B x < 0$ và $x^T B x \ge 0$. Vậy $B$ có nhiều nhất một trị riêng âm. Theo phần 2 của @thm:gcmx-form, $B$ không nửa xác định dương, nên nó có đúng một trị riêng âm.

Cho $Bv = 0$ với $v \ne 0$, và chọn $i$ với $v_i \ne 0$. Khi đó $\mathbb{R}^n = V_i \oplus \mathbb{R} v$. Với $x = y + tv$ trong đó $y \in V_i$ ta được $x^T B x = y^T B y + 2t v^T B y + t^2 v^T B v = y^T B y \ge 0$. Vậy $B$ sẽ nửa xác định dương, và điều này sai. Vậy $0$ không phải là một trị riêng.
:::

::: solution exr:gcmx-e10-lattice

1. $E_{10}$ đối xứng với số $2$ trên đường chéo, nên $(x, x) = 2 \sum_i x_i^2 + 2 \sum_{i < j} a_{ij} x_i x_j$ là số chẵn. Một ánh xạ tuyến tính $\varphi$ là $x \mapsto c^T x$ với $c_i = \varphi(\alpha_i) \in \mathbb{Z}$. Chúng ta cần $E_{10} y = c$. Vì $\det E_{10} = -1$, ma trận nghịch đảo $E_{10}^{-1}$ là ma trận phụ hợp đổi dấu, với các phần tử nguyên. Vậy $y = E_{10}^{-1} c \in L$, và nó là duy nhất.
2. Đỉnh $9$ là đầu mút của nhánh dài của $E_9$, như đỉnh $0$ là đầu mút của nhánh ấy trong $E_8^{(1)}$ (@ex:gcmx-e8-marks). Vậy $\delta = (2, 3, 4, 6, 5, 4, 3, 2, 1, 0)$. Với $i \le 9$, $(\delta, \alpha_i)$ là hàng $i$ của $E_9 \delta'$, trong đó $\delta'$ là $\delta$ bỏ đi tọa độ cuối, nên nó bằng $0$. Tiếp theo $(\delta, \alpha_{10}) = -\delta_9 = -1$, và $(\delta, \delta) = \sum_i \delta_i (\delta, \alpha_i) = 0$.
3. Với $i \le 8$, $(\alpha_i, \alpha_{10}) = 0$, vì đỉnh $10$ chỉ được nối với $9$, và $(\alpha_i, \delta) = 0$ theo phần 2. Vậy hai phần sinh ấy trực giao với nhau, và các ma trận của chúng là ma trận con $E_8$ và $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. Chúng sinh ra $L$, vì $\alpha_9 = \delta - \sum_{i \le 8} \delta_i \alpha_i$. Mười vectơ ấy là một cơ sở, vì định thức của ma trận của chúng là $1 \cdot (-1) \ne 0$.
:::

::: solution exr:gcmx-rank-bound
Cho $A$ là hyperbolic với $n \ge 11$ đỉnh. Chúng ta tìm một mâu thuẫn. Một sơ đồ con là sơ đồ của một ma trận con chính.

*Bước 1.* Nếu $A$ chứa một ma trận $B'$ kiểu afin trên một tập $J$, thì $|J| \ge n - 1$, và khi $|J| = n - 1$ thì ma trận con $A_J$ là $B'$. Thật vậy, nếu $|J| \le n - 2$, hãy thêm một đỉnh $k$ được nối với $J$. Khi đó $A_{J \cup \{k\}}$ không phân tích được và là ma trận con thực sự, và nó chứa $B'$ trên một tập ít đỉnh hơn. Theo phần 1 của @cor:gcmx-contains, nó có kiểu bất định, và điều này không được phép. Khi $|J| = n - 1$, cùng phần ấy nói rằng $A_J$ là $B'$ hoặc có kiểu bất định.

*Bước 2.* Vì $n - 1 \ge 10$, $A$ không chứa sơ đồ afin nào có nhiều nhất $9$ đỉnh. Các bước (a), (c) và (d) của @lem:gcmx-exclusion dùng các sơ đồ có nhiều nhất $5$ đỉnh. Vậy mỗi cạnh có một hoặc hai nét, với phần tử kia bằng $-1$, và mỗi đỉnh có nhiều nhất ba đỉnh kề. Bước (e) với $m = 1$ chỉ ra rằng không đầu nào của một cạnh kép có ba đỉnh kề.

*Bước 3: không có chu trình.* Lấy một chu trình ngắn nhất, trên một tập $Z$ gồm $k$ đỉnh. Nó không có dây cung, nên $A_Z$ chứa $A_{k-1}^{(1)}$, và $k \ge n - 1 \ge 10$ theo Bước 1. Nếu $k = n$, thì $A$ là một chu trình. Nó không phải là $A_{n-1}^{(1)}$, nên nó có một cạnh kép $pq$. Với hai đỉnh tiếp theo $p', p''$ sau $p$ và đỉnh tiếp theo $q'$ sau $q$, ta được đường đi $p'' - p' - p = q - q'$, đường đi này chứa $F_4^{(1)}$ hoặc $E_6^{(2)}$ theo bước (f). Nếu $k = n - 1$, đỉnh cuối cùng $x$ có một đỉnh kề $c$ trong $Z$, vì hai đỉnh kề sẽ cho một chu trình có nhiều nhất $k/2 + 2 < k$ đỉnh. Khi đó $x$, $c$ và ba đỉnh gần nhất của $Z$ ở mỗi phía của $c$ chứa $T_{2,4,4} = E_7^{(1)}$. Cả hai trường hợp đều mâu thuẫn với Bước 2.

*Bước 4.* Vậy $A$ là một cây. Ta gọi mỗi đỉnh có ba đỉnh kề, và mỗi cạnh kép, là một *đặc điểm*. Không có đặc điểm nào thì $A$ là $A_n$. Với một đặc điểm, nó là một đường đi với một cạnh kép hoặc một $T_{p,q,r}$ nào đó. Các bước (f) và (g) chỉ ra rằng khi đó nó có kiểu hữu hạn hoặc chứa một trong các sơ đồ $F_4^{(1)}$, $E_6^{(2)}$, $E_6^{(1)}$, $E_7^{(1)}$, $E_8^{(1)}$. Các sơ đồ này có nhiều nhất $9$ đỉnh. Vậy $A$ có ít nhất hai đặc điểm.

*Bước 5.* Cho $f$ và $g$ là hai đặc điểm mà trên đường đi giữa chúng không có đặc điểm nào. Bước (c) hoặc (e) cho một sơ đồ afin trên một tập $J(f, g)$: đường đi từ $f$ đến $g$, cùng với hai đỉnh kề còn lại của $f$ nếu $f$ là một đỉnh, và của $g$ nếu $g$ là một đỉnh. Theo Bước 1, $|J(f, g)| \ge n - 1$.

Giả sử có ba đặc điểm. Khi đó có một đặc điểm có hai bạn ghép như thế. Để thấy điều này, lấy một đặc điểm $f$ và một bạn ghép $g$ của $f$, và đi từ $g$ đến một đặc điểm thứ ba. Đặc điểm đầu tiên sau $g$ trên đường đi này là một bạn ghép của $g$. Nếu đặc điểm này là $f$, thì đặc điểm tiếp theo trên đường đi là bạn ghép thứ hai của $f$. Gọi đặc điểm có hai bạn ghép là $g$, và gọi các bạn ghép của nó là $f$ và $h$. Trong một cây, các đường đi từ $g$ đến $f$ và đến $h$ rời $g$ theo hai hướng khác nhau, vì đỉnh nơi chúng tách ra sẽ là một đặc điểm ở giữa. Cùng với Bước 2, điều này chỉ ra rằng $J(f, g)$ và $J(g, h)$ chỉ có chung $g$ và các đỉnh kề của nó, nhiều nhất $4$ đỉnh. Vậy $n \ge 2(n - 1) - 4$, và $n \le 6$.

*Bước 6.* Vậy có đúng hai đặc điểm $f, g$. Đặt $J = J(f, g)$, với sơ đồ afin $B'$ trên đó. Nếu $J$ có đủ $n$ đỉnh, thì $A$ và $B'$ là hai cây trên cùng các đỉnh, nên chúng có cùng các cạnh. Một cạnh có nhiều nét hơn trong $A$ sẽ là một đặc điểm thứ ba hoặc sẽ có các phần tử $-2, -2$. Vậy $A = B'$, có kiểu afin. Do đó $|J| = n - 1$ và $A_J = B'$. Đỉnh cuối cùng $x$ được nối với một đỉnh $c$ của $J$. Không có đặc điểm thứ ba, nên cạnh $xc$ là cạnh đơn và $c$ là một lá của $B'$. Còn lại hai trường hợp.

- $c$ là đầu $p_0$ của một cạnh kép $p_0 p_1$ của $B'$. Hai cạnh tiếp theo $p_1 p_2$ và $p_2 p_3$ của đường đi là cạnh đơn, vì $|J| \ge 10$. Vậy $x - p_0 = p_1 - p_2 - p_3$ chứa $F_4^{(1)}$ hoặc $E_6^{(2)}$ theo bước (f).
- $c$ là một đỉnh kề phía ngoài của một đỉnh rẽ nhánh $b$. Cho $c'$ là đỉnh kề phía ngoài kia, và $b, s_1, \dots, s_5$ là đoạn đầu của đường đi về phía đặc điểm còn lại. Đoạn này có các cạnh đơn, vì $|J| \ge 10$. Khi đó $x, c, c', b, s_1, \dots, s_5$ mang cây $T_{2,3,6} = E_8^{(1)}$.

Cả hai trường hợp đều mâu thuẫn với Bước 2. Vậy không sơ đồ hyperbolic nào có nhiều hơn $10$ đỉnh.
:::

::: solution exr:gcmx-lean
Bổ đề `CartanMatrix.E_det` viết lại định thức của `CartanMatrix.E n` thành một biểu thức theo `n`, dưới một điều kiện phụ về `n` mà `norm_num` chứng minh được. Sau đó `norm_num` tính giá trị của nó. Chứng minh này đã được kiểm tra với Mathlib tại commit `fc4f59e`.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Tactic

example : (CartanMatrix.E 8).det = 1 ∧ (CartanMatrix.E 10).det = -1 := by
  constructor
  · rw [CartanMatrix.E_det (by norm_num)]
    norm_num
  · rw [CartanMatrix.E_det (by norm_num)]
    norm_num
```
:::
