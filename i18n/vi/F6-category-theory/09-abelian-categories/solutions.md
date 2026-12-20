---
title: Lời giải
source: content/F6-category-theory/09-abelian-categories/solutions.md
source_hash: "aa822914"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:abc-zero
1. Ánh xạ hằng với giá trị $d$: nó gửi $a$ và $b$ tới điểm gốc $d$.
2. Không. Một đồng cấu trường bảo toàn đặc số, nên không có trường nào có đồng cấu tới cả $\mathbb{F}_2$ lẫn $\mathbb{Q}$. Do đó không có vật đầu, và không có vật không.
3. Tập $\operatorname{Hom}(0, 0)$ có một phần tử, vừa là $1_0$ vừa là $0_{0, 0}$. Nếu $1_X = 0_{X, X}$, thì mỗi $f \colon X \to Y$ thỏa $f = f \circ 1_X = f \circ 0 = 0$, nên $\operatorname{Hom}(X, Y)$ có một phần tử và $X$ là vật đầu. Một cách đối ngẫu, $X$ là vật cuối, nên nó là một vật không.
:::

::: answer chk:abc-additive
1. $i_1(x) = (x, 0)$, $i_2(y) = (0, y)$, $p_1(x, y) = x$ và $p_2(x, y) = y$. Khi đó $p_1 i_1 = 1$, $p_2 i_2 = 1$, $p_2 i_1 = 0$, $p_1 i_2 = 0$, và $(i_1 p_1 + i_2 p_2)(x, y) = (x, 0) + (0, y) = (x, y)$.
2. Ma trận $\left(\begin{smallmatrix} 1 & -h \\ 0 & 1 \end{smallmatrix}\right)$. Theo @prop:abc-matrices, tích theo cả hai thứ tự đều có các phần tử $1$, $h - h = 0$, $0$ và $1$.
3. Không. Vật duy nhất $\ast$ của nó có $1 \ne 0$, nên nó không phải là vật không. Một song tích $\ast \oplus \ast = \ast$ sẽ cần các số nguyên với $p_1 i_1 = 1$, nên $i_1 = \pm 1$, và $p_2 i_1 = 0$, nên $p_2 = 0$. Điều này mâu thuẫn với $p_2 i_2 = 1$.
:::

::: answer chk:abc-kernels
1. Hạt nhân là $\{0, 3, 6, 9\} \cong \mathbb{Z}/4$. Ảnh là $\{0, 4, 8\}$, nên đối hạt nhân là $(\mathbb{Z}/12)/\{0, 4, 8\} \cong \mathbb{Z}/4$.
2. Nhóm con $A_3$ là chuẩn tắc, nên đối hạt nhân là ánh xạ dấu $S_3 \to S_3 / A_3 \cong \mathbb{Z}/2$.
3. Hạt nhân được sinh bởi $(-2, 1)$, vì $2 \cdot (-2) + 4 \cdot 1 = 0$ và các tọa độ có ước chung lớn nhất là $1$. Ảnh là $2 \mathbb{Z}$, nên đối hạt nhân là $\mathbb{Z}/2$.
:::

::: answer chk:abc-abelian
1. Hạt nhân là $\{0, 4, 8\}$, và $\bar f(x + \{0, 4, 8\}) = 2x$. Nó gửi các lớp kề của $0$, $1$, $2$ và $3$ tới $0$, $2$, $4$ và $6$.
2. Không: đối hạt nhân $\mathbb{Q}/\mathbb{Z}$ của nó khác $0$. Hạt nhân là $0$, nên đối ảnh là $\mathbb{Z}$. Ảnh là hạt nhân của $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, tức là $\mathbb{Z}$, và $\bar f = 1$.
3. Ảnh là $\{(2a, 4a)\}$, và tập $S$ trong chứng minh của @prop:abc-free-not-abelian là $\mathbb{Z} (1, 2)$. Do đó đối hạt nhân là $\mathbb{Z}^2 \to \mathbb{Z}$, $(x, y) \mapsto y - 2x$. Trong $\mathsf{Ab}$, đối hạt nhân là $\mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: answer chk:abc-exact
1. Có. Ánh xạ $x \mapsto 4x$ xác định tốt vì $4 \cdot 3 = 12$, và nó là đơn ánh với ảnh $\{0, 4, 8\}$. Đó là hạt nhân của phép rút gọn mod $4$, và phép rút gọn này là toàn ánh.
2. $\operatorname{Hom}(\mathbb{Z}/3, A)$ là tập các phần tử $a$ với $3a = 0$. Điều này cho $0 \to \mathbb{Z}/3 \to \{0, 4, 8\} \to 0 \to 0$, và ánh xạ thứ nhất $x \mapsto 4x$ là một đẳng cấu. Do đó kết quả là khớp, kể cả ở bên phải. Dãy này chẻ ra, vì $\mathbb{Z}/12 \cong \mathbb{Z}/3 \oplus \mathbb{Z}/4$.
3. Có. Hạt nhân và ảnh của $f \oplus f$ là tổng của hạt nhân và ảnh của $f$, nên một dãy là khớp khi và chỉ khi dãy nhân đôi của nó là khớp.
:::

::: answer chk:abc-chase
1. Phần 1 không dùng $a_5$.
2. Sáu nhóm là $\ker a = \ker b = \mathbb{Z}$, $\ker c = \mathbb{Z}/2$, $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}$ và $\operatorname{coker} c = \mathbb{Z}/2$. Để tính $\delta(1)$, ta nâng $1$ lên $y = 1$. Khi đó $b(y) = 0 = i'(0)$, nên $\delta = 0$. Dãy $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ là khớp.
3. Ở đây $A = B = \mathbb{Z}$, $C = 0$, $a = b = 3$ và $c = 0$. Mọi hạt nhân đều là $0$, $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}/3$ và $\operatorname{coker} c = 0$. Dãy là $0 \to 0 \to 0 \to \mathbb{Z}/3 \xrightarrow{1} \mathbb{Z}/3 \to 0$.
:::

::: answer chk:abc-embedding
1. Nếu $F(X) = 0$, thì $F(1_X) = 1_{F(X)} = 0 = F(0_{X, X})$. Vì $F$ trung thành, $1_X = 0$, và $X$ là một vật không.
2. Không. Một ánh xạ $\mathbb{Z} \oplus \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$ là một ma trận $2 \times 2$ các số nguyên, và ảnh của hàm tử gồm các ma trận $\left(\begin{smallmatrix} n & 0 \\ 0 & n \end{smallmatrix}\right)$. Phép hoán đổi $\left(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\right)$ không nằm trong ảnh.
3. Phép săn cho $\delta$ dưới dạng một đồng cấu môđun $F(\ker c) \to F(\operatorname{coker} a)$. Tính đầy cho một cấu xạ của $\mathcal{A}_0$ mà $F$ gửi tới nó.
:::

## Bài tập

::: solution exr:abc-module-zero
Môđun không có đúng một đồng cấu tới mỗi môđun và đúng một đồng cấu từ mỗi môđun, nên nó là một vật không. Cấu xạ không $M \to 0 \to N$ gửi $m$ tới $0$ rồi tới $0$, nên nó là phần tử không của $\operatorname{Hom}(M, N)$. Trong phạm trù các vành giao hoán có đơn vị, $\mathbb{Z}$ là vật đầu và vành không là vật cuối. Một vật không sẽ đẳng cấu với cả hai. Nhưng không có đồng cấu nào từ vành không tới $\mathbb{Z}$, vì nó sẽ gửi $1 = 0$ tới $1 \ne 0$. Do đó không có vật không.
:::

::: solution exr:abc-kernel-equalizer
Một bộ cân bằng của $f$ và $0$ là một cấu xạ $e$ với $f e = 0 e = 0$, sao cho mỗi $g$ với $f g = 0 g = 0$ phân tích qua $e$ theo đúng một cách. Đây chính là định nghĩa của hạt nhân. Ở đây $(f - g)(x, y) = -2x + 2y$, với hạt nhân $\{(t, t)\}$. Do đó bộ cân bằng là $\mathbb{Z} \to \mathbb{Z}^2$, $t \mapsto (t, t)$, và quả thật $f(t, t) = 2t = g(t, t)$.
:::

::: solution exr:abc-biproduct-z2
Theo @thm:abc-biproduct, $B$ là một đối tích với các phép nhúng $i_1$ và $i_2$. Các phương trình $p_1 i_1 = 1$ và $p_1 i_2 = 0$ xác định $p_1$ nhờ tính duy nhất trong tính chất phổ dụng của đối tích, và $p_2$ cũng vậy. Ở đây $p_1(x, 0) = x$ và $p_1(x, x) = 0$ cho $p_1(0, 1) = 0 - 1 = 1$, nên $p_1(a, b) = a + b$. Còn $p_2(x, 0) = 0$ và $p_2(x, x) = x$ cho $p_2(a, b) = b$. Kiểm tra: $(i_1 p_1 + i_2 p_2)(a, b) = (a + b, 0) + (b, b) = (a + 2b, b) = (a, b)$.
:::

::: solution exr:abc-three-groups
1. Khớp tại mọi vị trí. Ánh xạ $x \mapsto 3x$ là đơn ánh với ảnh $\{0, 3\}$, chính là hạt nhân của phép rút gọn mod $3$, và phép rút gọn này là toàn ánh.
2. Khớp tại $\mathbb{Z}/2$ và tại $\mathbb{Z}/4$ thứ nhất: ảnh của ánh xạ thứ nhất là $\{0, 2\}$, chính là hạt nhân của ánh xạ thứ hai. Dãy không khớp tại $\mathbb{Z}/4$ cuối cùng, vì ảnh $\{0, 2\}$ của ánh xạ thứ hai không phải là toàn bộ $\mathbb{Z}/4$.
3. Khớp tại hai vị trí bên trong, vì ảnh và hạt nhân của $x \mapsto 2x$ trên $\mathbb{Z}/4$ đều là $\{0, 2\}$.
:::

::: solution exr:abc-mono-cancel
Nếu $f$ là toàn cấu và $h f = 0 = 0 f$, thì $h = 0$. Ngược lại, nếu $h f = h' f$, thì $(h - h') f = 0$, nên $h = h'$. Một cấu xạ $h$ phân tích qua $Y \to 0$ khi và chỉ khi $h = 0$, nên $Y \to 0$ là một đối hạt nhân của $f$ khi và chỉ khi mỗi $h$ với $h f = 0$ đều bằng $0$. Trong $S_3$, các liên hợp của $(1\,2)$ là ba phép chuyển vị, và chúng sinh ra $S_3$. Do đó bao đóng chuẩn tắc của $\{e, (1\,2)\}$ là $S_3$, và đối hạt nhân là $S_3 \to 0$. Phép bao hàm không phải là toàn ánh, nên theo @thm:cat-epi-grp nó không phải là một toàn cấu.
:::

::: solution exr:abc-finite-abelian
Các nhóm con, các nhóm thương và các tổng trực tiếp hữu hạn của các nhóm abel hữu hạn đều hữu hạn. Do đó phạm trù con đầy chứa $0$, các song tích, và các hạt nhân và đối hạt nhân của $\mathsf{Ab}$. Một hạt nhân trong $\mathsf{Ab}$ nằm trong phạm trù con cũng là một hạt nhân ở đó, và điều tương tự đúng với đối hạt nhân. Do đó các đối ảnh, các ảnh và các ánh xạ $\bar f$ chính là của $\mathsf{Ab}$, và các ánh xạ $\bar f$ là đẳng cấu. Theo @thm:abc-coimage-image, phạm trù con là abel, và phép bao hàm bảo toàn hạt nhân và đối hạt nhân, nên nó khớp. Các nhóm có cấp là một lũy thừa của $p$ cũng đóng theo cùng cách đó, nên chúng cũng tạo thành một phạm trù abel. Các nhóm cyclic hữu hạn thì không. Một song tích của $\mathbb{Z}/2$ và $\mathbb{Z}/2$ trong phạm trù con thỏa năm phương trình trong $\mathsf{Ab}$, nên nó đẳng cấu với $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, vốn không cyclic. Do đó phạm trù con không cộng tính.
:::

::: solution exr:abc-grp-not-additive
Giả sử $\mathsf{Grp}$ có một cấu trúc tiền cộng tính. Tích $\mathbb{Z}/2 \times \mathbb{Z}/2$ tồn tại, nên theo @thm:abc-biproduct nó cũng sẽ là một đối tích của $\mathbb{Z}/2$ và $\mathbb{Z}/2$. Đối tích là duy nhất sai khác một đẳng cấu, và đối tích trong $\mathsf{Grp}$ là tích tự do $\mathbb{Z}/2 \ast \mathbb{Z}/2$. Tích tự do này vô hạn, vì các từ $abab \cdots ab$ là từ rút gọn và đôi một khác nhau. Một nhóm cấp $4$ không đẳng cấu với nó. Với phần thứ hai, tích theo từng điểm của ánh xạ đồng nhất với chính nó là $x \mapsto x^2$. Khi đó $(1\,2)^2 (2\,3)^2 = e$, nhưng $((1\,2)(2\,3))^2$ là bình phương của một chu trình độ dài $3$, khác $e$. Do đó $x \mapsto x^2$ không phải là một đồng cấu của $S_3$.
:::

::: solution exr:abc-hom-not-right-exact
Một ánh xạ $\mathbb{Z}/2 \to A$ là một phần tử $a$ với $2a = 0$. Do đó $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ và $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$, và kết quả là $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$. Dãy này khớp tại ba vị trí đầu, nhưng không khớp tại $\mathbb{Z}/2$, vì $0 \to \mathbb{Z}/2$ không phải là toàn ánh. Hàm tử $\operatorname{Hom}(-, \mathbb{Z})$ cho $0 \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to 0$, tức là $0 \to 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$, vì $h \mapsto h \circ 2$ nhân đôi. Phép nhân với $2$ không phải là toàn ánh, nên dãy không khớp ở đầu bên phải.
:::

::: solution exr:abc-split-additive
Hàm tử $F$ bảo toàn tổng, hợp thành, cấu xạ không và cấu xạ đồng nhất. Do đó $F(i_1)$, $F(i_2)$, $F(p_1)$ và $F(p_2)$ thỏa năm phương trình, và $F(A \oplus C)$ là một song tích của $F(A)$ và $F(C)$. Trong mọi song tích, dãy $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ là khớp. Thật vậy, $i_1$ là đơn cấu vì $p_1 i_1 = 1$, $p_2$ là toàn cấu vì $p_2 i_2 = 1$, và $p_2 i_1 = 0$. Nếu $p_2 h = 0$, thì $h = (i_1 p_1 + i_2 p_2) h = i_1 (p_1 h)$, nên $i_1$ là một hạt nhân của $p_2$. Một dãy khớp chẻ ra đẳng cấu với một dãy như vậy, và $F$ bảo toàn đẳng cấu giữa các dãy. Với phần cuối, $- \otimes \mathbb{Z}/2$ gửi $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ tới $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$, và ánh xạ thứ nhất không phải là đơn ánh. Dãy này không chẻ ra.
:::

::: solution exr:abc-prove-biproduct
Cho $g_1 \colon A \to Y$ và $g_2 \colon B \to Y$, và đặt $u = g_1 p_1 + g_2 p_2$. Khi đó $u i_1 = g_1 p_1 i_1 + g_2 p_2 i_1 = g_1$, và $u i_2 = g_2$ theo cùng cách. Nếu $v i_1 = g_1$ và $v i_2 = g_2$, thì $v = v (i_1 p_1 + i_2 p_2) = g_1 p_1 + g_2 p_2 = u$. Do đó $A \oplus B$ là một đối tích. Với $n$ vật, cho các $f_j \colon X \to A_j$, ta đặt $u = \sum_j i_j f_j$. Khi đó $p_k u = f_k$, và mỗi $v$ với $p_k v = f_k$ với mọi $k$ đều thỏa $v = \sum_j i_j p_j v = u$. Trường hợp đối tích dùng cùng lập luận đó với $u = \sum_j g_j p_j$.
:::

::: solution exr:abc-prove-five
Cho $u \in B_3$. Vì $a_4$ là toàn cấu, $g_3(u) = a_4(x_4)$ với một $x_4 \in A_4$ nào đó. Khi đó $a_5(f_4(x_4)) = g_4(a_4(x_4)) = g_4(g_3(u)) = 0$, nên $f_4(x_4) = 0$ vì $a_5$ là đơn cấu. Theo tính khớp tại $A_4$, $x_4 = f_3(x_3)$ với một $x_3 \in A_3$ nào đó. Khi đó $g_3(a_3(x_3)) = a_4(f_3(x_3)) = g_3(u)$, nên $g_3(u - a_3(x_3)) = 0$. Theo tính khớp tại $B_3$, $u - a_3(x_3) = g_2(w)$ với một $w \in B_2$ nào đó. Vì $a_2$ là toàn cấu, $w = a_2(x_2)$ với một $x_2 \in A_2$ nào đó. Khi đó $a_3(f_2(x_2)) = g_2(a_2(x_2)) = u - a_3(x_3)$, nên $u = a_3(x_3 + f_2(x_2))$. Do đó $a_3$ là toàn cấu.
:::

::: solution exr:abc-prove-snake
Tại $\ker b$: hợp thành $\ker a \to \ker b \to \ker c$ là $p i = 0$. Cho $y \in \ker b$ với $p(y) = 0$. Khi đó $y = i(x)$ với một $x \in A$ nào đó, và $i'(a(x)) = b(i(x)) = 0$, nên $a(x) = 0$ vì $i'$ là đơn cấu. Do đó $y$ đến từ $\ker a$.

Tại $\operatorname{coker} b$: hợp thành được cảm sinh bởi $p' i' = 0$. Cho $v \in B'$ với $p'(v) \in \operatorname{im} c$, chẳng hạn $p'(v) = c(z)$. Vì $p$ là toàn cấu, $z = p(y)$ với một $y \in B$ nào đó, và $p'(v) = c(p(y)) = p'(b(y))$. Do đó $v - b(y) = i'(x)$ với một $x \in A'$ nào đó, và lớp của $v$ trong $\operatorname{coker} b$ là ảnh của $x + \operatorname{im} a$.

Nếu $i$ là đơn cấu, thì thu hẹp $\ker a \to \ker b$ của nó là đơn cấu. Nếu $p'$ là toàn cấu, mỗi $w \in C'$ đều bằng $p'(v)$ với một $v$ nào đó, nên lớp của $w$ trong $\operatorname{coker} c$ là ảnh của lớp của $v$.
:::

::: solution exr:abc-prove-adjoint
Một liên hợp trái bảo toàn mọi đối giới hạn, theo đối ngẫu của @thm:adj-preserves-limits. Một đối hạt nhân của $f$ là một bộ đối cân bằng của $f$ và $0$, và $F(0) = 0$ vì $F$ cộng tính. Do đó $F$ gửi một đối hạt nhân của $f$ tới một đối hạt nhân của $F(f)$. Nếu $A \to B \to C \to 0$ khớp, thì $B \to C$ là một đối hạt nhân của $A \to B$. Do đó $F(B) \to F(C)$ là một đối hạt nhân của $F(A) \to F(B)$, và $F(A) \to F(B) \to F(C) \to 0$ khớp.
:::

::: solution exr:abc-prove-coimage
Hạt nhân của $f$ là phép bao hàm $k \colon \ker f \to M$. Theo ví dụ đầu tiên sau @def:abc-kernel, đối hạt nhân của nó là ánh xạ thương $q \colon M \to M / \ker f$. Do đó $\operatorname{coim} f = M / \ker f$. Đối hạt nhân của $f$ là $N \to N / f(M)$, và hạt nhân của nó là phép bao hàm $i$ của $f(M)$. Do đó $\operatorname{im} f = f(M)$. Ánh xạ $\bar f$ là ánh xạ duy nhất với $i \bar f q = f$, nên $\bar f(m + \ker f) = f(m)$. Đây là đẳng cấu của @thm:modh-isomorphism-theorems. Phạm trù $\mathsf{Mod}_R$ cộng tính và có hạt nhân và đối hạt nhân, và mỗi $\bar f$ là một đẳng cấu, nên theo @thm:abc-coimage-image nó là abel.
:::

::: solution exr:abc-grothendieck
1. Tổng trực tiếp $\bigoplus_i A_i$ là một đối tích, nên AB3 đúng. Một đối giới hạn trên một tập định hướng $I$ là tập các cặp $(i, x)$ với $x \in A_i$, trong đó hai cặp được coi là bằng nhau nếu ảnh của chúng trùng nhau trong một $A_k$ nào đó với $k$ ở trên cả hai chỉ số. Đối giới hạn giao hoán với đối hạt nhân, nên đối giới hạn của các dãy là khớp ở giữa và ở đầu bên phải. Với đầu bên trái, cho $x \in A_i$ được gửi tới $0$ trong đối giới hạn của các $B_j$. Khi đó ảnh của nó trong một $B_k$ nào đó là $0$, nên ảnh của nó trong $A_k$ là $0$, vì $A_k \to B_k$ là đơn ánh. Do đó $x$ bằng $0$ trong đối giới hạn. Đây là AB5. Một tổng trực tiếp là đối giới hạn có hướng của các tổng riêng hữu hạn của nó, và một tổng hữu hạn các đơn cấu là đơn cấu, nên AB4 đúng.
2. Một tích các dãy khớp của nhóm abel là khớp, vì hạt nhân và ảnh của tích được tính theo từng tọa độ. Đây là AB4\*. Với AB5\*, ta lấy giới hạn theo $n$ với các phép bao hàm $p^{n + 1} \mathbb{Z} \to p^n \mathbb{Z}$, ánh xạ đồng nhất của $\mathbb{Z}$ và các phép rút gọn $\mathbb{Z}/p^{n + 1} \to \mathbb{Z}/p^n$. Các giới hạn là $\bigcap_n p^n \mathbb{Z} = 0$, rồi $\mathbb{Z}$, và nhóm $\mathbb{Z}_p$ các số nguyên $p$-adic. Nhóm $\mathbb{Z}_p$ không đếm được còn $\mathbb{Z}$ đếm được, nên $\mathbb{Z} \to \mathbb{Z}_p$ không phải là toàn ánh. Dãy giới hạn $0 \to 0 \to \mathbb{Z} \to \mathbb{Z}_p \to 0$ không khớp.
3. Giả sử một nhóm hữu hạn $C$ là một đối tích của vô hạn đếm được bản sao của $\mathbb{Z}/2$. Khi đó $\operatorname{Hom}(C, \mathbb{Z}/2)$ sẽ song ánh với tập vô hạn các dãy phần tử của $\mathbb{Z}/2$. Nhưng $C$ hữu hạn, nên $\operatorname{Hom}(C, \mathbb{Z}/2)$ hữu hạn.
:::

::: solution exr:abc-mitchell
Cho $\mathcal{B}_0$ là phạm trù con đầy trên $S$ và một vật không. Cho trước $\mathcal{B}_n$, ta chọn một hạt nhân và một đối hạt nhân của mỗi cấu xạ của $\mathcal{B}_n$ và một song tích của mỗi cặp vật của nó. Cho $\mathcal{B}_{n + 1}$ là phạm trù con đầy trên các vật này và các vật của $\mathcal{B}_n$. Mỗi bước thêm vào một tập các vật, vì các tập hom của $\mathcal{A}$ là tập. Cho $\mathcal{A}_0$ là phạm trù con đầy trên hợp các vật của mọi $\mathcal{B}_n$. Nó là nhỏ. Mỗi cấu xạ hoặc cặp vật của $\mathcal{A}_0$ nằm trong một $\mathcal{B}_n$ nào đó, nên hạt nhân, đối hạt nhân và song tích đã chọn của nó nằm trong $\mathcal{B}_{n + 1}$. Chúng vẫn có tính chất phổ dụng của mình trong phạm trù con đầy $\mathcal{A}_0$. Do đó $\mathcal{A}_0$ cộng tính với hạt nhân và đối hạt nhân, và các đối ảnh, các ảnh và các ánh xạ $\bar f$ của nó chính là của $\mathcal{A}$. Nghịch đảo của mỗi $\bar f$ nằm trong $\mathcal{A}_0$, vì $\mathcal{A}_0$ đầy. Theo @thm:abc-coimage-image, $\mathcal{A}_0$ là abel, và phép bao hàm là khớp.

Với bổ đề năm, cho $S$ là mười vật của biểu đồ, và cho $F \colon \mathcal{A}_0 \to \mathsf{Mod}_R$ như trong @thm:abc-freyd-mitchell. Một hàm tử khớp bảo toàn các hàng khớp, các đơn cấu, các toàn cấu và các đẳng cấu, nên ảnh của biểu đồ thỏa các giả thiết của @thm:abc-five trong $\mathsf{Mod}_R$. Do đó $F(a_3)$ là một đẳng cấu. Một hàm tử khớp trung thành phản ánh đơn cấu và toàn cấu, nên $a_3$ là đơn cấu và toàn cấu trong $\mathcal{A}_0$, và do đó nó là một đẳng cấu ở đó và trong $\mathcal{A}$.
:::

::: solution exr:abc-compute
Với $k = 1, 2, 4, 5, 7, 8$, số $k$ khả nghịch mod $9$ và mod $3$. Do đó ba ánh xạ dọc là đẳng cấu, và `Sequence` trả về các cấp $1, 1, 1, 1, 1, 1$. Với $k = 3$ và $k = 6$, các ánh xạ $a$ và $c$ bằng $0$, vì $3 \mid k$. Ánh xạ $b$ có hạt nhân và ảnh đều là $\{0, 3, 6\}$. Do đó `Sequence` trả về các cấp $3, 3, 3, 3, 3, 3$. Với $k = 3$, ta nâng $z \in \{0, 1, 2\}$ lên $y = z$ trong $\mathbb{Z}/9$. Khi đó $b(y) = 3z = i'(z)$, nên $\delta(z) = z$, và `Delta` trả về chỉ số của $z$ trong $\operatorname{coker} a = \mathbb{Z}/3$. Do đó $\delta$ là ánh xạ đồng nhất của $\mathbb{Z}/3$. Với $k = 6$, cùng các bước đó cho $\delta(z) = 2z$. Trong dãy với $k = 3$, ánh xạ $\ker a \to \ker b$ là đẳng cấu $x \mapsto 3x$, ánh xạ $\ker b \to \ker c$ là $0$, $\delta$ là một đẳng cấu, $\operatorname{coker} a \to \operatorname{coker} b$ là $0$, và $\operatorname{coker} b \to \operatorname{coker} c$ là một đẳng cấu. Điều này phù hợp với tính khớp.
:::

::: solution exr:abc-lean
Hai cấu xạ $a$ và $b$ với `a ≫ f = b ≫ f` cho `(a - b) ≫ f = 0` nhờ `Preadditive.sub_comp`. Giả thiết cho `a - b = 0`, và `sub_eq_zero` biến điều này thành `a = b`:

```lean
import Mathlib.CategoryTheory.Preadditive.Basic
open CategoryTheory

example {C : Type*} [Category C] [Preadditive C] {X Y : C} (f : X ⟶ Y)
    (h : ∀ {Z : C} (g : Z ⟶ X), g ≫ f = 0 → g = 0) : Mono f := by
  constructor
  intro Z a b w
  have hz : (a - b) ≫ f = 0 := by rw [Preadditive.sub_comp, w, sub_self]
  exact sub_eq_zero.mp (h _ hz)
```

Mathlib có kết quả này dưới tên `Preadditive.mono_of_cancel_zero`, và có sự tương đương dưới tên `Preadditive.mono_iff_cancel_zero`.
:::
