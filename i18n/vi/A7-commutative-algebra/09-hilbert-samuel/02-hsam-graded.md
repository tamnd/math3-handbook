---
title: "Vành và môđun phân bậc"
source: content/A7-commutative-algebra/09-hilbert-samuel/02-hsam-graded.md
source_hash: "b3ba64bc"
translator: agent
reviewed_by: ""
---

Một đa thức là tổng các phần bậc $0, 1, 2, \dots$ của nó, và các bậc cộng lại khi ta nhân. Hai sự kiện này chính là định nghĩa của một phép phân bậc.

::: definition def:hsam-graded-ring (Vành phân bậc)
Một **vành phân bậc** là một vành $S$ cùng với các nhóm con cộng $S_0, S_1, S_2, \dots$ sao cho $S = \bigoplus_{n \ge 0} S_n$ và $S_m S_n \subseteq S_{m + n}$ với mọi $m, n \ge 0$. Các phần tử của $S_n$ là thuần nhất bậc $n$. Vành $S$ được sinh trong bậc $1$ khi mọi phần tử của $S$ là một đa thức theo các phần tử của $S_1$ với hệ số trong $S_0$.
:::

::: lean def:hsam-graded-ring
:::

Đơn vị $1$ nằm trong $S_0$. Thật vậy, viết $1 = \sum_i e_i$ với $e_i \in S_i$. Với $s \in S_n$, so sánh các phần bậc $n$ trong $s = \sum_i s e_i$ cho $s = se_0$. Vậy $e_0$ là một phần tử đơn vị của $S$, và $e_0 = 1$. Do đó $S_0$ là một vành, $S$ là một $S_0$-đại số, và mỗi $S_n$ là một $S_0$-môđun. Tập $S_+ = \bigoplus_{n \ge 1} S_n$ là một iđêan với $S/S_+ \cong S_0$.

Vành đa thức $A[x_1, \dots, x_r]$ trên một vành $A$ bất kỳ được phân bậc theo bậc, với $S_0 = A$, và nó được sinh trong bậc $1$. @fig:hsam-graded vẽ các thành phần khi có hai biến.

::: figure fig:hsam-graded {fig=a7-hsam-graded width=0.5}
Các đơn thức $x^a y^b$ của $k[x, y]$ vẽ thành các điểm $(a, b)$ của một lưới. Thành phần bậc $n$ là đường chéo $a + b = n$, với $n + 1$ điểm.
:::

::: definition def:hsam-graded-module (Môđun phân bậc)
Cho $S$ là một vành phân bậc. Một **môđun phân bậc** trên $S$ là một $S$-môđun $M$ cùng với các nhóm con cộng $M_0, M_1, \dots$ sao cho $M = \bigoplus_{n \ge 0} M_n$ và $S_m M_n \subseteq M_{m + n}$ với mọi $m, n \ge 0$. Một môđun con $N$ là phân bậc khi $N = \bigoplus_n (N \cap M_n)$.
:::

::: lean def:hsam-graded-module
:::

Mỗi $M_n$ là một $S_0$-môđun. Với một môđun con phân bậc $N$, thương $M/N$ là phân bậc, với các thành phần $M_n/(N \cap M_n)$. Một phần tử khác không $x \in S_1$ cho một ánh xạ $M \to M$ gửi $M_n$ vào $M_{n + 1}$, và hạt nhân cùng ảnh của nó là các môđun con phân bậc.

::: definition def:hsam-homogeneous (Iđêan thuần nhất)
Một **iđêan thuần nhất** của một vành phân bậc $S$ là một iđêan $I$ chứa các phần thuần nhất của mỗi phần tử của nó, tức là $I = \bigoplus_n (I \cap S_n)$.
:::

::: lean def:hsam-homogeneous
:::

Một iđêan là thuần nhất đúng khi nó được sinh bởi các phần tử thuần nhất. Nếu $I$ thuần nhất, thì các phần của những phần tử sinh bất kỳ sinh ra nó. Ngược lại, cho các phần tử thuần nhất $f_i$ sinh ra $I$, và cho $g = \sum_i h_i f_i$. Phần bậc $n$ của $g$ là $\sum_i h_i' f_i$, trong đó $h_i'$ là phần bậc $n - \deg f_i$ của $h_i$. Vậy nó nằm trong $I$.

Như vậy $(xz - y^2)$ và $(x^2, xy)$ là thuần nhất, còn $(y^2 - x^3)$ thì không. Thương $S/I$ theo một iđêan thuần nhất là một vành phân bậc, và vành của mặt nón ở @sec:hsam-opening là một vành như vậy.

::: proposition prop:hsam-graded-noetherian (Vành phân bậc Noether)
Cho $S$ là một vành phân bậc.

1. Vành $S$ là Noether khi và chỉ khi $S_0$ là Noether và $S$ được sinh như một $S_0$-đại số bởi hữu hạn phần tử.
2. Nếu $S$ là Noether và $M$ là một $S$-môđun phân bậc hữu hạn sinh, thì mỗi $M_n$ là một $S_0$-môđun hữu hạn sinh.
:::

::: proof
1. Nếu điều kiện đúng, thì $S$ là một thương của một vành đa thức $S_0[T_1, \dots, T_r]$, và vành này là Noether theo A4, @cor:noeth-polynomials. Ngược lại, cho $S$ là Noether. Khi đó $S_0 \cong S/S_+$ là Noether. Iđêan $S_+$ hữu hạn sinh, và được sinh bởi các phần tử thuần nhất $s_1, \dots, s_r$ có các bậc $c_1, \dots, c_r \ge 1$. Ta chứng minh bằng quy nạp theo $n$ rằng $S_n \subseteq S_0[s_1, \dots, s_r]$. Với $n = 0$, điều này đúng. Với $n \ge 1$, viết $s \in S_n$ thành $\sum_i h_i s_i$. Bằng cách lấy các phần bậc $n$, ta có thể giả sử $h_i \in S_{n - c_i}$, và $h_i = 0$ nếu $c_i > n$. Theo giả thiết quy nạp, mỗi $h_i$ nằm trong $S_0[s_1, \dots, s_r]$, và $s$ cũng vậy.
2. Lấy $s_1, \dots, s_r$ như trong phần 1, và các phần tử sinh thuần nhất $u_1, \dots, u_l$ của $M$. Khi đó $M_n$ được sinh trên $S_0$ bởi các tích $s_1^{a_1} \cdots s_r^{a_r} u_j$ có bậc toàn phần $n$. Chỉ có hữu hạn tích như vậy, vì mỗi $c_i \ge 1$.
:::

::: lean prop:hsam-graded-noetherian
:::

## Vành phân bậc liên kết

Một vành địa phương như $k[x, y]_{(x, y)}/(y^2 - x^3)$ không có phép phân bậc nào hữu ích, vì phương trình của nó không thuần nhất. Nhưng các lũy thừa của một iđêan lọc vành này, và các tầng của bộ lọc tạo thành một vành phân bậc.

::: definition def:hsam-associated-graded (Vành phân bậc liên kết)
Cho $I$ là một iđêan của một vành $A$. Khi đó **vành phân bậc liên kết** của $I$ là
$$ \operatorname{gr}_I(A) = \bigoplus_{n \ge 0} I^n/I^{n + 1}, \qquad (a + I^{m + 1})(b + I^{n + 1}) = ab + I^{m + n + 1} $$
với $a \in I^m$ và $b \in I^n$, trong đó $I^0 = A$. Với một $A$-môđun $M$, đặt $\operatorname{gr}_I(M) = \bigoplus_{n \ge 0} I^nM/I^{n + 1}M$, một môđun phân bậc trên $\operatorname{gr}_I(A)$ theo cùng quy tắc.
:::

::: lean def:hsam-associated-graded
:::

Tích này được xác định tốt. Nếu $a$ thay đổi một phần tử của $I^{m + 1}$, thì $ab$ thay đổi một phần tử của $I^{m + n + 1}$, và điều tương tự đúng với $b$.

::: lemma lem:hsam-associated-graded (Tính hữu hạn của vành phân bậc liên kết)
Cho $A$ là một vành Noether, $I = (a_1, \dots, a_r)$ là một iđêan và $M$ là một $A$-môđun hữu hạn sinh. Khi đó các lớp của $a_1, \dots, a_r$ trong $I/I^2$ sinh ra $\operatorname{gr}_I(A)$ như một đại số trên $A/I$. Vậy $\operatorname{gr}_I(A)$ là Noether và được sinh trong bậc $1$. Môđun $\operatorname{gr}_I(M)$ hữu hạn sinh trên nó.
:::

::: proof
Iđêan $I^n$ được sinh bởi các đơn thức bậc $n$ theo $a_1, \dots, a_r$, nên các lớp của chúng sinh ra $I^n/I^{n + 1}$ trên $A/I$. Các lớp này là tích của các lớp của những $a_i$ trong $I/I^2$. Bây giờ phần 1 của @prop:hsam-graded-noetherian áp dụng được, vì $A/I$ là Noether. Thành phần $I^nM/I^{n + 1}M$ là tích của $I^n/I^{n + 1}$ và $M/IM$. Vậy các lớp trong $M/IM$ của các phần tử sinh của $M$ sinh ra $\operatorname{gr}_I(M)$.
:::

::: lean lem:hsam-associated-graded
:::

## Nón tiếp xúc

Đặt $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$, với iđêan tối đại $\mathfrak{M}$. Cấp của một đa thức khác không là bậc nhỏ nhất của các hạng tử của nó, và dạng bậc thấp nhất của nó là tổng các hạng tử có bậc đó. Các dạng bậc thấp nhất nhân với nhau, vì $k[x_1, \dots, x_r]$ là một miền nguyên. Với một phân số $g = p/u$ có $u(0) \ne 0$, đặt $\operatorname{ord}(g) = \operatorname{ord}(p)$, và dạng bậc thấp nhất của nó là dạng bậc thấp nhất của $p$ chia cho $u(0)$. Điều này không phụ thuộc vào cách viết phân số. Thật vậy, nếu $p/u = p'/u'$, thì $pu' = p'u$, và các dạng bậc thấp nhất $p_0$ của $p$ và $p_0'$ của $p'$ thỏa mãn $u'(0)p_0 = u(0)p_0'$. Iđêan $\mathfrak{M}^n$ gồm $0$ và các phần tử có cấp ít nhất $n$. Ta gửi một phần tử của $\mathfrak{M}^n$ tới dạng bậc thấp nhất của nó nếu cấp của nó là $n$, và tới $0$ trong trường hợp còn lại. Ánh xạ này cộng tính, hạt nhân của nó là $\mathfrak{M}^{n + 1}$, và ảnh của nó là không gian các dạng bậc $n$. Các dạng bậc thấp nhất nhân với nhau, nên gộp lại các ánh xạ này tôn trọng tích, và
$$ \operatorname{gr}_{\mathfrak{M}}(R) \cong k[x_1, \dots, x_r] . $$ {#eq:hsam-gr-regular}

::: lemma lem:hsam-lowest-form (Dạng bậc thấp nhất của một siêu mặt)
Cho $f \in k[x_1, \dots, x_r]$ khác không với $f(0) = 0$. Cho $f_s$ là dạng bậc thấp nhất của nó, có bậc $s \ge 1$, và $A = R/(f)$ với iđêan tối đại $\mathfrak{m}$. Khi đó $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[x_1, \dots, x_r]/(f_s)$.
:::

::: proof
Ánh xạ $\mathfrak{M}^n/\mathfrak{M}^{n + 1} \to \mathfrak{m}^n/\mathfrak{m}^{n + 1}$ là toàn ánh. Hạt nhân của nó gồm các lớp của các phần tử thuộc $\mathfrak{M}^n \cap (fR + \mathfrak{M}^{n + 1})$, tức là các lớp của những tích $fh$ có cấp ít nhất $n$. Theo @eq:hsam-gr-regular, lớp của một tích $fh$ như vậy bằng không, hoặc là tích của $f_s$ và dạng bậc thấp nhất của $h$. Ngược lại, mọi $f_s p$ với $p$ là một dạng bậc $n - s$ là lớp của $fp$. Vậy hạt nhân là phần bậc $n$ của $(f_s)$.
:::

::: lean lem:hsam-lowest-form
:::

Đường cong nút $y^2 = x^2 + x^3$ có dạng bậc thấp nhất $y^2 - x^2$, và đường cong lùi $y^2 = x^3$ có dạng bậc thấp nhất $y^2$. Đường cong $f_s = 0$ là nón tiếp xúc tại gốc tọa độ, vẽ trong @fig:hsam-tangent-cone. Với đường cong nút trên một trường có $2 \ne 0$, nó gồm hai tiếp tuyến $y = \pm x$. Với đường cong lùi, nó là đường thẳng $y = 0$, được đếm hai lần, và $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[x, y]/(y^2)$ có các phần tử lũy linh dù $A$ là một miền nguyên. Với mặt nón $xz = y^2$, phương trình là dạng bậc thấp nhất của chính nó.

Điều tương tự đúng với mọi nón. Bổ đề tiếp theo nói rằng vành địa phương tại đỉnh nhớ được vành phân bậc.

::: lemma lem:hsam-vertex (Đỉnh của một nón)
Cho $S$ là một vành phân bậc với $S_0 = k$ là một trường, được sinh bởi hữu hạn phần tử của $S_1$. Khi đó $S_+$ là một iđêan tối đại. Với $A = S_{S_+}$ có iđêan tối đại $\mathfrak{m}$, ta có $A/\mathfrak{m}^n \cong S/S_+^n$ với mọi $n \ge 0$, và $\operatorname{gr}_{\mathfrak{m}}(A) \cong S$.
:::

::: proof
Iđêan $S_+$ là tối đại vì $S/S_+ \cong k$. Một phần tử $s \in S$ nằm ngoài $S_+$ có dạng $b + s'$ với $b \in k$ khác không và $s' \in S_+$. Lớp của $s'$ trong $S/S_+^n$ là lũy linh, nên lớp của $s$ khả nghịch ở đó. Do đó việc địa phương hóa tại $S_+$ không làm thay đổi $S/S_+^n$. Địa phương hóa giao hoán với phép lấy thương (@prop:lclz-operations), nên $A/\mathfrak{m}^n \cong S/S_+^n$, và cũng có $\mathfrak{m}^n/\mathfrak{m}^{n + 1} \cong S_+^n/S_+^{n + 1}$. Vì $S_1$ sinh ra $S$ trên $k$, ta có $S_+^n = \bigoplus_{i \ge n} S_i$. Vậy tầng thứ $n$ là $S_n$, với tích của $S$.
:::

::: lean lem:hsam-vertex
:::

::: figure fig:hsam-tangent-cone {fig=a7-hsam-tangent-cone width=0.85}
Bên trái, đường cong nút $y^2 = x^2 + x^3$ và nón tiếp xúc $y^2 = x^2$ của nó, gồm hai đường thẳng. Bên phải, đường cong lùi $y^2 = x^3$ và nón tiếp xúc $y^2 = 0$ của nó, một đường thẳng kép.
:::

Với một iđêan có nhiều phần tử sinh, các dạng bậc thấp nhất của chúng không đủ. Iđêan $(x, x + y^2)$ của $k[x, y]_{(x, y)}$ bằng $(x, y^2)$, và vành phân bậc liên kết của thương theo nó là $k[x, y]/(x, y^2)$. Nhưng cả hai phần tử sinh đã cho đều có dạng bậc thấp nhất là $x$.

::: check chk:hsam-graded
1. Iđêan $(x + y^2, y^2)$ có phải là một iđêan thuần nhất của $k[x, y]$ không? Còn $(x + y^2)$?
2. Mô tả $\operatorname{gr}_{(p)}(\mathbb{Z})$ với một số nguyên tố $p$.
3. Tìm nón tiếp xúc của $y = x^2$ tại gốc tọa độ, và của $x^2 y = x^4 + y^4$.
:::
