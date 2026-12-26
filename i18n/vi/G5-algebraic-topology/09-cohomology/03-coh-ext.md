---
title: "Giải thức tự do, Ext và Tor"
source: content/G5-algebraic-topology/09-cohomology/03-coh-ext.md
source_hash: "58390bda"
translator: agent
reviewed_by: ""
---

Mục này dựng các nhóm $\operatorname{Ext}(A, G)$ và $\operatorname{Tor}(A, G)$ từ một phép trình bày $A$ bằng các nhóm tự do. Chúng đo các hiệu ứng như lớp $\sigma + \tau$ của Mục 9.2.

## Giải thức tự do

::: definition def:coh-resolution (Giải thức tự do)
Một **giải thức tự do của một nhóm abel** $A$ là một dãy khớp
$$ 0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0 $$ {#eq:coh-resolution}
trong đó $F_0$ và $F_1$ là các nhóm abel tự do.
:::

::: lean def:coh-resolution
:::

Với nhóm cyclic $\mathbb{Z}/n$, $n \ge 1$, dãy $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ là một giải thức tự do, được vẽ với $n = 3$ trong @fig:coh-resolution.

Mỗi nhóm abel đều có một giải thức tự do. Cho $F_0$ là nhóm tự do trên các phần tử của $A$, và cho $q$ gửi mỗi phần tử cơ sở tới phần tử mà nó gọi tên (@prop:modh-quotient-of-free). Hạt nhân $F_1$ của nó là tự do theo mệnh đề tiếp theo, mệnh đề này mở rộng @thm:fab-subgroup-free cho các nhóm abel tự do có hạng bất kỳ.

::: proposition prop:coh-subgroup-free (Nhóm con của nhóm abel tự do là tự do) {lean="none: Mathlib chỉ có kết quả này cho các nhóm Abel tự do có hạng hữu hạn"}
Mọi nhóm con của một nhóm abel tự do đều là tự do.
:::

::: proof
Cho $F$ là nhóm tự do với cơ sở $(e_i)_{i \in I}$, và cho $H \subseteq F$ là một nhóm con. Với $J \subseteq I$, cho $F_J$ là nhóm con sinh bởi các $e_i$ với $i \in J$, và cho $H_J = H \cap F_J$. Cho $P$ là tập các cặp $(J, B)$ trong đó $J \subseteq I$ và $B$ là một cơ sở của $H_J$. Sắp thứ tự $P$ bởi $(J, B) \le (J', B')$ khi $J \subseteq J'$ và $B \subseteq B'$. Cặp $(\emptyset, \emptyset)$ nằm trong $P$.

Cho $(J_k, B_k)$ là một xích trong $P$, và cho $J$ và $B$ là các hợp. Một tập con hữu hạn của $B$ nằm trong một $B_k$ nào đó, nên $B$ độc lập. Một phần tử của $H_J$ là một tổng hữu hạn các vectơ cơ sở $e_i$, nên nó nằm trong một $F_{J_k}$ nào đó, và nó là một tổng các phần tử của $B_k$. Vậy $(J, B)$ nằm trong $P$, và nó là một cận trên của xích. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử cực đại $(J, B)$.

Giả sử $J \ne I$, và chọn $i \notin J$. Cho $J' = J \cup \{ i \}$, và cho $c \colon F_{J'} \to \mathbb{Z}$ cho hệ số của $e_i$. Ảnh $c(H_{J'})$ là một nhóm con của $\mathbb{Z}$, nên nó là $d \mathbb{Z}$ với một $d \ge 0$ nào đó. Nếu $d = 0$, thì $H_{J'} = H_J$, và $(J', B)$ nằm trong $P$, ở trên $(J, B)$. Nếu $d > 0$, chọn $h \in H_{J'}$ với $c(h) = d$. Với $x \in H_{J'}$ ta có $c(x) = m d$ với một số nguyên $m$, và $x - m h$ nằm trong $H_J$. Vậy $B \cup \{ h \}$ sinh ra $H_{J'}$. Nó độc lập, vì $c$ triệt tiêu $B$ và $c(h) \ne 0$. Khi đó $(J', B \cup \{ h \})$ nằm trong $P$, ở trên $(J, B)$. Trong cả hai trường hợp $(J, B)$ không cực đại, mâu thuẫn. Vậy $J = I$, và $B$ là một cơ sở của $H_I = H$.
:::

::: figure fig:coh-resolution {fig=g5-coh-resolution width=0.85}
Giải thức tự do $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$. Ánh xạ thứ nhất gửi mỗi số nguyên trên dòng trên cùng tới ba lần số đó trên dòng giữa. Ánh xạ thứ hai gửi các bội của $3$ tới lớp $\bar{0}$ của $\mathbb{Z}/3$, và tô màu các số nguyên còn lại theo các lớp $\bar{1}$ và $\bar{2}$ của chúng.
:::

## Ext và Tor

Cho $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ là một giải thức tự do, và cho $G$ là một nhóm abel. Một ánh xạ $f \colon F_1 \to F_0$ cho $f^*(\varphi) = \varphi \circ f$ trên các nhóm $\operatorname{Hom}(\cdot, G)$ của các đồng cấu vào $G$.

::: definition def:coh-ext (Nhóm Ext)
Với một giải thức tự do $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ và một nhóm abel $G$, nhóm
$$ \operatorname{Ext}(A, G) = \operatorname{coker} \big( r^* \colon \operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G) \big) $$ {#eq:coh-ext}
là **nhóm Ext** của $A$ và $G$.
:::

::: lean def:coh-ext
:::

::: definition def:coh-tor (Nhóm Tor)
Với một giải thức tự do $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ và một nhóm abel $G$, nhóm
$$ \operatorname{Tor}(A, G) = \ker \big( r \otimes 1 \colon F_1 \otimes G \to F_0 \otimes G \big) $$ {#eq:coh-tor}
là **nhóm Tor** của $A$ và $G$.
:::

::: lean def:coh-tor
:::

Dãy $0 \to \operatorname{Hom}(A, G) \to \operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G)$ là khớp: một ánh xạ trên $F_0$ triệt tiêu $r(F_1)$ là một ánh xạ trên $A$. Ánh xạ $r^*$ không nhất thiết là toàn ánh, và $\operatorname{Ext}$ đo mức độ nó không là toàn ánh. Tương tự, $F_1 \otimes G \to F_0 \otimes G \to A \otimes G \to 0$ là khớp theo @lem:coh-right-exact, và $\operatorname{Tor}$ đo mức độ $r \otimes 1$ không là đơn ánh.

::: theorem thm:coh-ext-well-defined (Ext và Tor không phụ thuộc vào giải thức) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0$ và $0 \to F'_1 \xrightarrow{r'} F'_0 \xrightarrow{q'} A' \to 0$ là các giải thức tự do, và cho $\alpha \colon A \to A'$ là một đồng cấu.

1. Có các ánh xạ $f_0 \colon F_0 \to F'_0$ và $f_1 \colon F_1 \to F'_1$ với $q' f_0 = \alpha q$ và $r' f_1 = f_0 r$.
2. Các ánh xạ mà $f_1$ cảm sinh trên $\operatorname{Ext}(\cdot, G)$ và trên $\operatorname{Tor}(\cdot, G)$ không phụ thuộc vào cách chọn $f_0$ và $f_1$.
3. Với $A = A'$ và $\alpha = 1$, các ánh xạ này là đẳng cấu. Vậy $\operatorname{Ext}(A, G)$ và $\operatorname{Tor}(A, G)$ được định nghĩa tốt sai khác một đẳng cấu duy nhất, và $\alpha$ cảm sinh các ánh xạ $\alpha^* \colon \operatorname{Ext}(A', G) \to \operatorname{Ext}(A, G)$ và $\alpha_* \colon \operatorname{Tor}(A, G) \to \operatorname{Tor}(A', G)$.
:::

::: proof
1. Cho $(e_i)$ là một cơ sở của $F_0$. Vì $q'$ là toàn ánh, chọn $x_i \in F'_0$ với $q'(x_i) = \alpha q(e_i)$, và đặt $f_0(e_i) = x_i$ (@thm:modh-free-universal). Khi đó $q' f_0 = \alpha q$ trên cơ sở, nên trên cả $F_0$. Với $y \in F_1$ ta có $q' f_0 r(y) = \alpha q r(y) = 0$. Vậy $f_0 r(y)$ nằm trong hạt nhân của $q'$, tức ảnh của đơn ánh $r'$. Cho $f_1(y)$ là phần tử duy nhất với $r' f_1(y) = f_0 r(y)$. Ánh xạ $f_1$ này là một đồng cấu.
2. Cho $(g_0, g_1)$ là một cách chọn khác. Khi đó $q'(f_0 - g_0) = 0$, nên $f_0 - g_0$ nhận giá trị trong $r'(F'_1)$. Vì $r'$ là đơn ánh, có đúng một ánh xạ $s \colon F_0 \to F'_1$ với $r' s = f_0 - g_0$. Khi đó $r' s r = (f_0 - g_0) r = r' (f_1 - g_1)$, nên $s r = f_1 - g_1$. Với $\varphi \in \operatorname{Hom}(F'_1, G)$ điều này cho $f_1^* \varphi - g_1^* \varphi = \varphi s r = r^* (\varphi s)$, một phần tử của ảnh của $r^*$. Vậy $f_1^*$ và $g_1^*$ trùng nhau trên $\operatorname{Ext}$. Với $x \in \operatorname{Tor}(A, G)$, tức $x \in F_1 \otimes G$ với $(r \otimes 1)(x) = 0$, ta được $(f_1 \otimes 1)(x) - (g_1 \otimes 1)(x) = (s \otimes 1)(r \otimes 1)(x) = 0$. Ngoài ra $f_1^*$ gửi ảnh của $r'^*$ vào ảnh của $r^*$, và $f_1 \otimes 1$ gửi hạt nhân của $r \otimes 1$ vào hạt nhân của $r' \otimes 1$, vì $r' f_1 = f_0 r$. Vậy các ánh xạ cảm sinh tồn tại.
3. Lấy các ánh xạ $(f_0, f_1)$ từ giải thức thứ nhất tới giải thức thứ hai trên $1_A$, và các ánh xạ $(g_0, g_1)$ theo chiều ngược lại. Hợp thành $(g_0 f_0, g_1 f_1)$ nằm trên $1_A$, và ánh xạ đồng nhất của giải thức thứ nhất cũng vậy. Theo phần 2 chúng cảm sinh cùng một ánh xạ, chính là ánh xạ đồng nhất. Điều tương tự đúng theo thứ tự ngược lại. Vậy các ánh xạ cảm sinh là các đẳng cấu nghịch đảo của nhau. Theo phần 2 chúng không phụ thuộc vào các cách chọn.
:::

::: proposition prop:coh-ext-cyclic (Ext của các nhóm cyclic) {lean="none: chứng minh cần tính độc lập của Ext và Tor đối với giải thức, mà thư viện này chưa phát biểu"}
Cho $A$, $A'$ và $G$ là các nhóm abel và $n \ge 1$.

1. Nếu $A$ là tự do, thì $\operatorname{Ext}(A, G) = 0$.
2. $\operatorname{Ext}(\mathbb{Z}/n, G) \cong G / n G$. Nói riêng $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Z}) \cong \mathbb{Z}/n$ và $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Z}/m) \cong \mathbb{Z}/\gcd(m, n)$.
3. $\operatorname{Ext}(A \oplus A', G) \cong \operatorname{Ext}(A, G) \oplus \operatorname{Ext}(A', G)$.
:::

::: proof
1. Dùng giải thức $0 \to 0 \to A \to A \to 0$. Khi đó $\operatorname{Hom}(F_1, G) = 0$.
2. Dùng giải thức $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. Một ánh xạ $\varphi \colon \mathbb{Z} \to G$ được cho bởi $g = \varphi(1)$, nên $\operatorname{Hom}(\mathbb{Z}, G) \cong G$. Qua phép đồng nhất này $r^*$ là phép nhân với $n$ trên $G$, vì $(\varphi \circ n)(1) = n g$. Đối hạt nhân của nó là $G / n G$. Với $G = \mathbb{Z}/m$, nhóm $G / n G$ là $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/\gcd(m, n)$ theo @lem:coh-tensor-rules.
3. Tổng trực tiếp của hai giải thức tự do là một giải thức tự do của $A \oplus A'$. Ánh xạ $r^*$ cho tổng là tổng trực tiếp của hai ánh xạ $r^*$, và đối hạt nhân của nó cũng vậy.
:::

::: proposition prop:coh-tor-cyclic (Tor của các nhóm cyclic) {lean="none: chứng minh cần tính độc lập của Ext và Tor đối với giải thức, mà thư viện này chưa phát biểu"}
Cho $A$, $A'$ và $G$ là các nhóm abel và $n \ge 1$.

1. Nếu $A$ là tự do, thì $\operatorname{Tor}(A, G) = 0$.
2. $\operatorname{Tor}(\mathbb{Z}/n, G) \cong \{ g \in G : n g = 0 \}$. Nói riêng $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Z}) = 0$ và $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Z}/m) \cong \mathbb{Z}/\gcd(m, n)$.
3. $\operatorname{Tor}(A \oplus A', G) \cong \operatorname{Tor}(A, G) \oplus \operatorname{Tor}(A', G)$.
:::

::: proof
1. Dùng giải thức với $F_1 = 0$.
2. Dùng giải thức $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. Theo quy tắc 1 của @lem:coh-tensor-rules, $r \otimes 1$ là phép nhân với $n$ trên $G$. Hạt nhân của nó là tập các $g$ với $n g = 0$. Trong $\mathbb{Z}$ tập đó là $0$. Trong $\mathbb{Z}/m$ với $d = \gcd(m, n)$, lớp $[k]$ thỏa mãn $n k \equiv 0 \pmod m$ đúng khi $(m/d) \mid k$. Các lớp này tạo thành nhóm con cyclic cấp $d$ sinh bởi $[m/d]$.
3. Như với $\operatorname{Ext}$, với hạt nhân thay cho đối hạt nhân.
:::

Một nhóm hữu hạn sinh $A$ là $\mathbb{Z}^b \oplus \mathbb{Z}/t_1 \oplus \dots \oplus \mathbb{Z}/t_k$ (@thm:fab-structure). Vậy hai mệnh đề trên cho
$$ \operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}/t_1 \oplus \dots \oplus \mathbb{Z}/t_k , \qquad \operatorname{Tor}(A, \mathbb{Z}) = 0 . $$ {#eq:coh-ext-z}
Với hai nhóm cyclic, $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/n)$ (@prop:modh-hom-cyclic), $\mathbb{Z}/m \otimes \mathbb{Z}/n$, $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ và $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ đều là nhóm cyclic cấp $\gcd(m, n)$ (@fig:coh-ext-table).

::: figure fig:coh-ext-table {fig=g5-coh-ext-table width=0.85}
Các nhóm $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ ở (a) và $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ ở (b) với $1 \le m, n \le 6$. Mỗi ô cho cấp của nhóm, và ô càng sẫm thì cấp càng lớn. Cả hai lưới đều là bảng của $\gcd(m, n)$.
:::

Tên $\operatorname{Ext}$ đến từ các mở rộng $0 \to G \to E \to A \to 0$, mà $\operatorname{Ext}(A, G)$ phân loại (@exr:coh-group-extensions). Tên $\operatorname{Tor}$ đến từ xoắn (torsion): với một nhóm hữu hạn sinh $A$, $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z})$ là nhóm con xoắn của $A$ (@exr:coh-ext-tor-cyclic).

Cho $A = \mathbb{Z}^m / P \mathbb{Z}^k$ với một ma trận nguyên $P$ có các cột độc lập (@def:modh-presentation). Khi đó $0 \to \mathbb{Z}^k \xrightarrow{P} \mathbb{Z}^m \to A \to 0$ là một giải thức tự do, và $r^*$ là ma trận chuyển vị $P^T$. Vậy $\operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}^k / P^T \mathbb{Z}^m$, và $P^T$ có các nhân tử bất biến của $P$.

::: check chk:coh-ext
1. Hãy tính $\operatorname{Ext}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4)$ và $\operatorname{Tor}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4)$.
2. Hãy tính $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Q})$ và $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Q})$.
3. Hãy cho một giải thức tự do của $\mathbb{Z}/2 \oplus \mathbb{Z}/3$ với $F_0 = F_1 = \mathbb{Z}$.
:::
