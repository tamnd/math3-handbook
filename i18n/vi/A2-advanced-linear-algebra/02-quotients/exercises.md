---
title: Bài tập
source: content/A2-advanced-linear-algebra/02-quotients/exercises.md
source_hash: "e7829af2"
translator: agent
reviewed_by: ""
---

::: exercise exr:quo-cosets-r3 {level=1}
Trong $\mathbb{R}^3$ cho $W$ là bao tuyến tính của $(1, 0, -1)$.

1. Có phải $(1, 2, 3) + W = (3, 2, 1) + W$ không?
2. Có phải $(1, 1, 1) + W = (0, 1, 0) + W$ không?
3. Mô tả lớp kề $(0, 1, 0) + W$ như một tập điểm, và cho biết nó có phải là một không gian con không.
:::

::: exercise exr:quo-equal-cosets {level=1}
Cho $W$ là một không gian con của $V$, và cho $u$, $v$ là các vectơ của $V$.

1. Chứng minh rằng $u + W = v + W$ khi và chỉ khi $u \in v + W$.
2. Chứng minh rằng nếu các lớp kề $u + W$ và $v + W$ có một vectơ chung, thì chúng bằng nhau.
3. Chứng minh rằng $v + W$ là một không gian con của $V$ chỉ khi $v$ thuộc $W$.
:::

::: exercise exr:quo-basis-r3 {level=1}
Trong $\mathbb{R}^3$ cho $W$ là bao tuyến tính của $(1, 1, 0)$ và $(0, 1, 1)$.

1. Đưa hai vectơ về dạng bậc thang rút gọn, và tìm các cột trụ.
2. Dùng @alg:quo-normal-form để tìm dạng chuẩn của $(1, 2, 3)$.
3. Cho một cơ sở của $\mathbb{R}^3/W$, và tọa độ của $(1, 2, 3) + W$ trong cơ sở đó.
:::

::: exercise exr:quo-affine {level=1}
1. Chứng minh rằng các nghiệm của $x + 2y + z = 4$ trong $\mathbb{R}^3$ tạo thành một lớp kề $v + W$. Cho $W$ và một $v$.
2. Cho $A$ là một ma trận cỡ $m$ × $n$ và $b$ là một vectơ sao cho $Ax = b$ có nghiệm. Chứng minh rằng tập nghiệm là một lớp kề của $\ker A$, và hai vế phải $b$ cho cùng một lớp kề chỉ khi chúng bằng nhau.
:::

::: exercise exr:quo-polynomials-mod-p {level=2}
1. Trong $\mathbb{Q}[x]/(x^3 - 2)$, viết $x^4 + x^3 + 1 + (x^3 - 2)$ trong cơ sở của @prop:quo-polys-mod-p.
2. Trên $\mathbb{F}_5$ cho $p = x^2 + 2x + 3$. Tìm số dư của $x^3$ modulo $p$.
3. $\mathbb{F}_5[x]/(p)$ có bao nhiêu phần tử?
:::

::: exercise exr:quo-induced-maps {level=2}
Cho $T \colon V \to V$ là tuyến tính, và cho $W$ là một không gian con với $T(W) \subseteq W$.

1. Chứng minh rằng $\bar{T}(v + W) = T(v) + W$ là một ánh xạ tuyến tính được xác định tốt trên $V/W$. (Áp dụng @thm:quo-universal cho $q \circ T$.)
2. Cho $T(x, y, z) = (x + y, y, 2z)$ trên $\mathbb{R}^3$, và cho $W$ là bao tuyến tính của $e_1$. Kiểm tra $T(W) \subseteq W$, và tìm ma trận của $\bar{T}$ trong cơ sở $e_2 + W$, $e_3 + W$.
3. Chứng minh rằng điều kiện $T(W) \subseteq W$ là cần thiết, với $T(x, y) = (y, x)$ trên $\mathbb{R}^2$ và $W$ là bao tuyến tính của $e_1$.
:::

::: exercise exr:quo-hamming {level=2}
Cho $H$ là ma trận cỡ 3 × 7 trên $\mathbb{F}_2$ có cột thứ $j$ chứa các chữ số nhị phân của $j$, và cho $C = \ker H$ là mã Hamming.

1. Chứng minh rằng $H$ có hạng 3, và tìm $\dim C$ và số từ mã.
2. Dùng @thm:quo-first-isomorphism để giải thích vì sao hai vectơ nằm trong cùng một lớp kề của $C$ khi và chỉ khi $H$ cho chúng cùng một giá trị, là hội chứng.
3. Chứng minh rằng mỗi lớp kề trong 8 lớp kề của $C$ chứa đúng một vectơ có nhiều nhất một phần tử bằng 1.
4. Một từ mã được gửi đi và một phần tử bị lật. Giải thích hội chứng tìm ra phần tử bị lật như thế nào.
:::

::: exercise exr:quo-second-iso-example {level=2}
Trong $\mathbb{R}^4$ cho $U$ là bao tuyến tính của $e_1, e_2, e_3$ và $W$ là bao tuyến tính của $e_3, e_4$.

1. Tìm $U \cap W$ và $U + W$.
2. Cho các cơ sở của $U/(U \cap W)$ và $(U + W)/W$, và đẳng cấu của @thm:quo-second-isomorphism trên các cơ sở đó.
:::

::: exercise exr:quo-universal-unique {level=3}
Cho $W$ là một không gian con của $V$. Cho $Q$ là một không gian cùng một ánh xạ tuyến tính $p \colon V \to Q$ bằng không trên $W$. Giả sử mỗi ánh xạ tuyến tính $T$ bằng không trên $W$ là $S \circ p$ với đúng một ánh xạ tuyến tính $S$ trên $Q$. Chứng minh rằng có đúng một đẳng cấu $\varphi \colon V/W \to Q$ với $\varphi \circ q = p$. Vậy tính chất phổ dụng xác định $V/W$ sai khác một đẳng cấu.
:::

::: exercise exr:quo-alternating-proof {level=3}
Cho $0 \to V_1 \xrightarrow{f_1} V_2 \xrightarrow{f_2} \cdots \xrightarrow{f_{n-1}} V_n \to 0$ là khớp, với mọi $V_i$ hữu hạn chiều. Chứng minh $\sum_{i=1}^n (-1)^i \dim V_i = 0$. (Tách dãy thành các dãy khớp ngắn $0 \to \ker f_i \to V_i \to \operatorname{im} f_i \to 0$.)
:::

::: exercise exr:quo-continuous-mod-zero {level=3}
Cho $V$ là không gian các hàm thực liên tục trên $[0, 1]$.

1. Cho $W_1$ là tập các $f$ với $f(0) = f(1) = 0$. Tìm $\operatorname{codim} W_1$.
2. Cho $W_2$ là tập các $f$ bằng không trên $[0, \tfrac12]$. Chứng minh rằng $V/W_2$ đẳng cấu với không gian các hàm liên tục trên $[0, \tfrac12]$, và do đó vô hạn chiều.
:::

::: exercise exr:quo-sequences-mod-finite {level=3}
Cho $V = F^{\mathbb{N}}$ là không gian mọi dãy trên $F$, và cho $W$ là không gian con gồm các dãy chỉ có hữu hạn số hạng khác không. Với mỗi số nguyên tố $\ell$, cho $a_\ell$ là dãy có $1$ tại các bội của $\ell$ và $0$ ở những chỗ khác. Chứng minh rằng các lớp kề $a_\ell + W$ độc lập trong $V/W$, và do đó $V/W$ vô hạn chiều.
:::

::: exercise exr:quo-correspondence-count {level=3}
Cho $U$ là một không gian con số chiều $k$ của $\mathbb{F}_q^n$. Dùng @thm:quo-correspondence để chứng minh rằng số không gian con số chiều $m$ chứa $U$ bằng số không gian con số chiều $m - k$ trong $\mathbb{F}_q^{n-k}$. Tìm số đó với $q = 2$, $n = 4$, $k = 1$ và $m = 2$, bằng @prop:fld-count-subspaces.
:::

::: exercise exr:quo-cardinal-dimension {level=4 source=roman2008}
Cho $W$ là một không gian con của một không gian vectơ $V$ bất kỳ.

1. Chứng minh $\dim V = \dim W + \dim V/W$ như các bản số.
2. Suy ra rằng một không gian con có đối chiều hữu hạn trong một không gian vô hạn chiều có cùng số chiều với không gian đó.
3. Cho một không gian con $W$ của $\mathbb{R}[x]$ với $\dim W = \dim V/W$.
:::

::: exercise exr:quo-modules {level=4 source=noether1927}
Một môđun trên một vành giao hoán $R$ thỏa mãn các quy tắc của không gian vectơ, với vô hướng lấy từ $R$, và các vô hướng này có thể không có nghịch đảo. Một ví dụ là một nhóm abel, với $R = \mathbb{Z}$. Hãy đi lại các chứng minh của chương này cho môđun. Chứng minh rằng lớp kề, không gian thương, @thm:quo-universal và ba định lý đẳng cấu được mang sang. Chứng minh rằng @thm:quo-dimension và @prop:quo-split thì không, với môđun $\mathbb{Z}$ và môđun con $2\mathbb{Z}$ của nó.
:::

::: exercise exr:quo-normal-form-compute {level=2 compute=true}
Trong $\mathbb{F}_5^4$ cho $W$ là bao tuyến tính của $(1, 2, 3, 4)$ và $(0, 1, 1, 1)$. Dùng `examples/A2/quotient` hoặc chương trình của riêng bạn để xếp 625 vectơ của $\mathbb{F}_5^4$ theo dạng chuẩn của chúng. Đếm số lớp kề và kích thước của chúng, và kiểm tra rằng số đếm phù hợp với @thm:quo-dimension.
:::

::: exercise exr:quo-lean-first-iso {level=2 lean=true}
Trong Lean với Mathlib, `f.quotKerEquivRange` là đẳng cấu của @thm:quo-first-isomorphism cho một ánh xạ tuyến tính `f`, và `Submodule.finrank_quotient_add_finrank` là công thức @eq:quo-dimension. Hãy dùng chúng để phát biểu và chứng minh các điều sau, với một trường `K` và các không gian `V`, `W` trên nó.

1. `V ⧸ LinearMap.ker f` đẳng cấu với `LinearMap.range f`.
2. Đẳng cấu biến lớp của `v` thành `f v`.
3. Nếu `V` hữu hạn chiều và `U` là một không gian con, thì `finrank K (V ⧸ U) + finrank K U = finrank K V`.
:::

::: lean exr:quo-lean-first-iso
:::
