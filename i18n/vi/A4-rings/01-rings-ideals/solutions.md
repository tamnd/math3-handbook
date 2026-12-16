---
title: Lời giải
source: content/A4-rings/01-rings-ideals/solutions.md
source_hash: "b1e509ba"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rng-rings
1. Các số nguyên lẻ không là một vành: $1 + 1 = 2$ không lẻ. Các số nguyên với $a * b = 0$ cũng không là một vành: một phần tử đơn vị $e$ sẽ cho $a = e * a = 0$ với mọi $a$.
2. $(a - b)(a + b) = a^2 + ab - ba - b^2$ theo các luật phân phối và @prop:rng-basic-rules. Các số hạng $ab - ba$ triệt tiêu vì $ab = ba$.
3. Theo phần 3, $(-2)(-3) = 2 \cdot 3 = 6 = 0$. Tính trực tiếp, $-2 = 4$ và $-3 = 3$, và $4 \cdot 3 = 12 = 0$.
:::

::: answer chk:rng-examples
1. $(1 + 2i)(3 - i) = 3 - i + 6i - 2i^2 = 5 + 5i$, và $(1 + \sqrt{2})^2 = 3 + 2\sqrt{2}$.
2. $(1 + i)(1 + j) = 1 + i + j + k$ và $(1 + j)(1 + i) = 1 + i + j - k$, vì $ij = k$ và $ji = -k$.
3. $\{1, 2\} + \{2, 3\} = \{1, 3\}$ và $\{1, 2\}\{2, 3\} = \{2\}$. Cộng $\{1, 2\}$ vào cả hai vế, dùng $A + A = \emptyset$: $X = \{3\} + \{1, 2\} = \{1, 2, 3\}$.
4. $A = E_{12}$ và $B = E_{11}$: theo @eq:rng-matrix-units, $AB = 0$ và $BA = E_{12} \neq 0$.
:::

::: answer chk:rng-units
1. Các phần tử khả nghịch là $1, 2, 4, 7, 8, 11, 13, 14$, với $2^{-1} = 8$, $7^{-1} = 13$, và $1, 4, 11, 14$ là nghịch đảo của chính chúng. Các ước của không là $3, 5, 6, 9, 10, 12$.
2. $17 = 3 \cdot 5 + 2$ và $5 = 2 \cdot 2 + 1$. Vậy $1 = 5 - 2 \cdot 2 = 5 - 2(17 - 3 \cdot 5) = 7 \cdot 5 - 2 \cdot 17$, và $5^{-1} = 7$. Quả thật $35 = 2 \cdot 17 + 1$.
3. Trong $\mathbb{Z}/8$ các phần tử lũy linh là $0, 2, 4, 6$, và các phần tử lũy đẳng là $0, 1$. Trong $\mathbb{Z}/10$ phần tử lũy linh duy nhất là $0$, và các phần tử lũy đẳng là $0, 1, 5, 6$.
4. $(1, 1)$ là phần tử đơn vị, nên nó khả nghịch. $(2, 1)$ không khả nghịch, vì $2$ không là phần tử khả nghịch của $\mathbb{Z}$. $(2, 0)$ là một ước của không: $(2, 0)(0, 1) = (0, 0)$.
:::

::: answer chk:rng-subrings
1. Tập thứ nhất là một vành con: nó chứa $1$, nó đóng với hiệu, và $(a + 2bi)(c + 2di) = (ac - 4bd) + 2(ad + bc)i$. Tập thứ hai không chứa $1$, nên nó không là vành con.
2. Không. Nó không chứa $0$, và $I_2 + I_2$ có định thức $4$.
3. Có. Nó chứa $I_2$, nó đóng với hiệu, và $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix} \begin{bmatrix} c & d \\ 0 & c \end{bmatrix} = \begin{bmatrix} ac & ad + bc \\ 0 & ac \end{bmatrix}$. Tích này đối xứng theo hai nhân tử, nên vành con này giao hoán.
4. $qi = -b + ai + dj - ck$ và $iq = -b + ai - dj + ck$. Chúng bằng nhau đúng khi $c = d = 0$.
:::

::: answer chk:rng-homomorphisms
1. $a \mapsto 2a$ thì không: nó gửi $1$ tới $2$. Phép rút gọn $\mathbb{Z}/6 \to \mathbb{Z}/3$ được định nghĩa tốt vì $3$ chia hết $6$, và nó là một đồng cấu vành.
2. Hạt nhân là iđêan các đa thức có hệ số tự do bằng $0$, và ảnh là $\mathbb{Z}$.
3. Không. Trong $\mathbb{Z}/6$, $6 \cdot 1 = 0$, nên ảnh của $1$ sẽ thỏa mãn $6 \cdot 1 = 0$ trong $\mathbb{Z}$.
4. Phép tính của @ex:rng-homomorphisms vẫn đúng với $3$ thay cho $2$, vì $3^2 = 9 = -1$ trong $\mathbb{Z}/5$.
:::

::: answer chk:rng-ideals
1. $\{0, 3, 6, 9\} = (3)$ là một iđêan. $\{0, 4, 8, 1\}$ thì không: nó chứa phần tử khả nghịch $1$ nhưng không là toàn bộ vành.
2. $6\mathbb{Z} + 15\mathbb{Z} = 3\mathbb{Z}$, $6\mathbb{Z} \cap 15\mathbb{Z} = 30\mathbb{Z}$ và $(6\mathbb{Z})(15\mathbb{Z}) = 90\mathbb{Z}$.
3. Không. Các đa thức $2x$ và $-2x + 1$ nằm trong tập đó, nhưng tổng $1$ của chúng thì không.
4. $(1) = \mathbb{Z}/18$ với $18$ phần tử, $(2)$ với $9$, $(3)$ với $6$, $(6)$ với $3$, $(9)$ với $2$, và $(18) = 0$ với $1$.
:::

::: answer chk:rng-simple
1. $\mathbb{Z}/7$ và $\mathbb{R}$, tức là các trường. $\mathbb{Z}/8$ có iđêan $(2)$, và $\mathbb{Z}[i]$ có iđêan $(2)$.
2. Cả hai đều không. Một đồng cấu $\mathbb{R} \to \mathbb{Z}$ sẽ gửi $\tfrac12$ tới một số nguyên $y$ với $2y = 1$. Một đồng cấu $\mathbb{Z}/5 \to \mathbb{Z}/10$ sẽ gửi $0 = 5 \cdot 1$ tới $5 \cdot 1 = 5 \neq 0$.
3. $E_{11} \cdot E_{11} \cdot E_{11} + E_{21} E_{11} E_{12} = E_{11} + E_{22} = I_2$.
:::

## Bài tập

::: solution exr:rng-z18
1. Các phần tử khả nghịch là các số nguyên tố cùng nhau với $18$: $1, 5, 7, 11, 13, 17$. Các nghịch đảo là $1^{-1} = 1$, $5^{-1} = 11$, $7^{-1} = 13$ và $17^{-1} = 17$, vì $55 = 3 \cdot 18 + 1$, $91 = 5 \cdot 18 + 1$ và $17 = -1$.
2. Các ước của không là các phần tử khác không còn lại: $2, 4, 8, 10, 14, 16$, mỗi phần tử với $a \cdot 9 = 0$; $3, 15$, mỗi phần tử với $a \cdot 6 = 0$; và $6, 12$, mỗi phần tử với $a \cdot 3 = 0$; và $9$, với $9 \cdot 2 = 0$. Tổng cộng có $11 = 18 - 1 - \varphi(18)$ ước của không.
3. Các phần tử lũy linh là các bội của $6$: $0, 6, 12$. Các phần tử lũy đẳng là $0, 1, 9, 10$, vì $81 = 4 \cdot 18 + 9$ và $100 = 5 \cdot 18 + 10$.
:::

::: solution exr:rng-subring-sets
1. Có. Nó chứa $1$, và nó đóng với hiệu và tích, theo công thức của @sec:rng-examples với $a, b, c, d$ hữu tỉ.
2. Có. Nó chứa $1 = 1/1$. Với $a/b$ và $c/d$ mà $b$ và $d$ lẻ, hiệu $(ad - bc)/(bd)$ và tích $ac/(bd)$ có mẫu số lẻ $bd$.
3. Không. Nó không chứa hằng số $1$. Nó là một iđêan, iđêan $(x)$.
4. Có. Nó chứa $1$, và $(f - g)'(0) = 0$ và $(fg)'(0) = f'(0)g(0) + f(0)g'(0) = 0$.
5. Có. Nó chứa $I_2$, nó đóng với hiệu, và tích của hai ma trận như vậy là $\begin{bmatrix} aa' + 4bc' & 2(ab' + bd') \\ 2(ca' + dc') & 4cb' + dd' \end{bmatrix}$.
:::

::: solution exr:rng-kernel-product
Mỗi tọa độ là một phép rút gọn, tôn trọng tổng và tích, và $\varphi(1) = (1, 1)$. Vậy $\varphi$ là một đồng cấu vành. Hạt nhân là tập các số nguyên chia hết cho $6$ và cho $4$, tức là $\operatorname{lcm}(4, 6)\mathbb{Z} = 12\mathbb{Z}$. Như một ánh xạ của các nhóm cộng, $\varphi$ dán các lớp ghép của $12\mathbb{Z}$, nên ảnh của nó có $12$ phần tử theo A3. Đích có $24$ phần tử, nên $\varphi$ không toàn ánh. Ví dụ, $(1, 0)$ không nằm trong ảnh, vì $a \equiv 1 \pmod 6$ làm $a$ lẻ còn $a \equiv 0 \pmod 4$ làm $a$ chẵn.
:::

::: solution exr:rng-square-of-sum
Lấy $A = E_{12}$ và $B = E_{21}$. Khi đó $A^2 = B^2 = 0$ và $AB = E_{11}$, nên $A^2 + 2AB + B^2 = 2E_{11}$. Nhưng $A + B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, và $(A + B)^2 = I_2$. Trong mọi vành, $(a + b)^2 = a^2 + ab + ba + b^2$, nên $(a + b)^2 = a^2 + 2ab + b^2$ đúng khi $ab + ba = ab + ab$, tức là khi $ba = ab$.
:::

::: solution exr:rng-nilpotents-zn
1. Nếu $a^m = 0$ trong $\mathbb{Z}/n$, thì mỗi $p_i$ chia hết $a^m$, nên nó chia hết $a$ theo bổ đề Euclid (@thm:euclid-lemma). Vì các $p_i$ là các số nguyên tố phân biệt, tích của chúng chia hết $a$. Ngược lại, nếu $p_1 \cdots p_r$ chia hết $a$ và $e$ là số lớn nhất trong các $e_i$, thì $p_i^{e_i}$ chia hết $a^e$ với mỗi $i$, nên $n$ chia hết $a^e$.
2. Số các bội của $p_1 \cdots p_r$ trong $0, 1, \dots, n - 1$ là $n/(p_1 \cdots p_r)$. Với $12$, $36$ và $72$ tích các số nguyên tố là $6$, và các số đếm là $2$, $6$ và $12$.
3. Phần 1 cho $a^e = 0$. Vì $n \geq p_i^{e_i} \geq 2^{e_i}$, mỗi $e_i$ nhiều nhất là $\log_2 n \leq n$. Đây là lý do bước 5 của @alg:rng-classify có thể thử $a^n$.
:::

::: solution exr:rng-complement-idempotent
1. $(1 - e)^2 = 1 - 2e + e^2 = 1 - 2e + e = 1 - e$, và $e(1 - e) = e - e^2 = 0$, và tương tự $(1 - e)e = 0$.
2. Trong $\mathbb{Z}/12$: $0 \leftrightarrow 1$ và $4 \leftrightarrow 9$, vì $1 - 4 = -3 = 9$. Trong $\mathbb{Z}/36$: $0 \leftrightarrow 1$ và $9 \leftrightarrow 28$. Trong $\mathbb{Z}/72$: $0 \leftrightarrow 1$ và $9 \leftrightarrow 64$.
3. Ánh xạ tôn trọng tổng và tích, vì $(ab)e = (ae)(be)$ nhờ $e^2 = e$ và tính giao hoán, và điều tương tự đúng với $1 - e$. Nếu $ae = 0$ và $a(1 - e) = 0$, thì $a = ae + a(1 - e) = 0$, nên ánh xạ là đơn ánh. Nó cũng toàn ánh: $(xe, y(1 - e))$ là ảnh của $xe + y(1 - e)$. Vậy $R \cong Re \times R(1 - e)$. Với $\mathbb{Z}/12$ và $e = 4$ điều này cho $\mathbb{Z}/12 \cong \mathbb{Z}/3 \times \mathbb{Z}/4$.
:::

::: solution exr:rng-gaussian-units
1. $N(zw) = zw\overline{zw} = z\bar z w \bar w = N(z)N(w)$, vì phép liên hợp tôn trọng tích và $\mathbb{C}$ giao hoán.
2. Nếu $zw = 1$, thì $N(z)N(w) = N(1) = 1$ với các số nguyên dương $N(z)$ và $N(w)$, nên $N(z) = 1$. Ngược lại, nếu $N(z) = 1$, thì $z\bar z = 1$ với $\bar z \in \mathbb{Z}[i]$.
3. $a^2 + b^2 = 1$ với các số nguyên $a, b$ cho $(a, b) = (\pm 1, 0)$ hoặc $(0, \pm 1)$. Vậy các phần tử khả nghịch là $\pm 1$ và $\pm i$. Các lũy thừa của $i$ là $i, -1, -i, 1$, nên nhóm này cyclic cấp $4$, sinh bởi $i$.
:::

::: solution exr:rng-finite-domain
Cho $a \neq 0$. Nếu $ax = ay$, thì $a(x - y) = 0$, nên $x - y = 0$, vì $R$ không có ước của không. Vậy $x \mapsto ax$ là đơn ánh. Một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh, nên $ab = 1$ với một $b$ nào đó. Vì $R$ giao hoán, $a$ khả nghịch. Vành $\mathbb{Z}$ cho thấy “hữu hạn” là cần thiết: nó không có ước của không, nhưng $2$ không khả nghịch.
:::

::: solution exr:rng-ideals-zn
1. Nếu $\pi(a), \pi(b) \in I$, thì $\pi(a - b) = \pi(a) - \pi(b) \in I$ và $\pi(ra) = \pi(r)\pi(a) \in I$. Nó chứa $n\mathbb{Z}$, vì $\pi(n) = 0 \in I$.
2. Theo @thm:rng-ideals-of-z, $J = d\mathbb{Z}$ với một $d \geq 0$ nào đó. Vì $n \in J$, $d$ chia hết $n$, nên $d \geq 1$. Khi đó $I = \pi(J)$ là tập các bội của $d$ trong $\mathbb{Z}/n$, tức là $(d)$. Iđêan $(d)$ có $n/d$ phần tử, nên các ước khác nhau cho các iđêan khác nhau.
3. Các ước của $30$ là $1, 2, 3, 5, 6, 10, 15, 30$, nên có tám iđêan. Iđêan $(d)$ nằm trong $(e)$ đúng khi $e$ chia hết $d$. Vì $30 = 2 \cdot 3 \cdot 5$, hình vẽ là hình lập phương của các tập con của $\{2, 3, 5\}$, như trong khung bên trái của @fig:rng-subset-ring.
:::

::: solution exr:rng-nilpotent-unit
1. Cho $a^m = 0$. Khi đó $(1 + a)(1 - a + a^2 - \dots + (-1)^{m-1}a^{m-1}) = 1 + (-1)^{m-1}a^m = 1$, và tích theo thứ tự ngược lại cũng vậy. Vậy $1 + a$ khả nghịch. Áp dụng điều này cho $-a$, cũng lũy linh, để thấy $1 - a$ khả nghịch.
2. $u + a = u(1 + u^{-1}a)$. Vì $R$ giao hoán, $(u^{-1}a)^m = u^{-m}a^m = 0$, nên $1 + u^{-1}a$ khả nghịch theo phần 1, và tích cũng vậy.
3. Trong $\mathbb{Z}/72$, $6^3 = 216 = 0$, nên $7^{-1} = 1 - 6 + 36 = 31$. Quả thật $7 \cdot 31 = 217 = 3 \cdot 72 + 1$. Với ma trận, $N^2 = E_{13}$ và $N^3 = 0$, nên $(I_3 + N)^{-1} = I_3 - N + N^2 = \begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$.
4. $u = E_{12} + E_{21}$ khả nghịch, vì $u^2 = I_2$, và $a = -E_{12}$ lũy linh. Nhưng $u + a = E_{21}$ không khả nghịch.
:::

::: solution exr:rng-matrix-ideals
Cho $I$ là một iđêan hai phía khác không của $M_n(F)$, và cho $A \in I$ có $A_{kl} = c \neq 0$. Theo @eq:rng-matrix-units, $E_{ik} A E_{lj} = cE_{ij}$ với mọi $i, j$, và tích này nằm trong $I$. Nhân với $c^{-1}I_n$ để được $E_{ij} \in I$. Khi đó $I_n = E_{11} + \dots + E_{nn} \in I$, nên $I = M_n(F)$.

Với một vành giao hoán $R$ và một iđêan $J$ của $M_n(R)$, cho $I$ là tập các phần tử ở vị trí $(1, 1)$ của các ma trận trong $J$. Nó là một iđêan của $R$: tổng và các bội với $rI_n$ vẫn nằm trong $J$. Với $A \in J$, $E_{1k}AE_{l1} = A_{kl}E_{11}$ nằm trong $J$, nên mọi phần tử của $A$ nằm trong $I$, và $J \subseteq M_n(I)$. Ngược lại, với $c \in I$ có một $A \in J$ với $A_{11} = c$, và khi đó $E_{i1}AE_{1j} = cE_{ij} \in J$. Vậy mọi ma trận có phần tử trong $I$, là một tổng các số hạng như vậy, nằm trong $J$. Do đó $J = M_n(I)$. Vì một iđêan $M_n(I)$ thỏa mãn tiêu chuẩn iđêan, đây là tất cả các iđêan. Với $R = \mathbb{Z}$, các iđêan hai phía của $M_2(\mathbb{Z})$ là các tập $M_2(m\mathbb{Z})$, với $m \geq 0$.
:::

::: solution exr:rng-boolean
1. $a + a = (a + a)^2 = a^2 + a^2 + a^2 + a^2 = a + a + a + a$, nên $a + a = 0$.
2. $a + b = (a + b)^2 = a^2 + ab + ba + b^2 = a + ab + ba + b$, nên $ab + ba = 0$. Theo phần 1, $ba = -ba$, nên $ab = -ba = ba$.
3. Với mọi $a$, $a(a - 1) = a^2 - a = 0$. Khi không có ước của không, $a = 0$ hoặc $a = 1$. Vậy vành là $\{0, 1\}$ với $1 + 1 = 0$, tức là $\mathbb{Z}/2$.
:::

::: solution exr:rng-gaussian-to-z5
1. Một đồng cấu vành gửi $a + bi$ tới $a\varphi(1) + b\varphi(i) = a + bx$, nên nó được xác định bởi $x$. Ngoài ra $x^2 = \varphi(i^2) = \varphi(-1) = -1$.
2. Ánh xạ tôn trọng tổng. Với tích, $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$ đi tới $ac - bd + (ad + bc)x$, và $(a + bx)(c + dx) = ac + (ad + bc)x + bdx^2$. Hai kết quả trùng nhau vì $x^2 = -1$. Ánh xạ gửi $1$ tới $1$.
3. Trong $\mathbb{Z}/5$, $x^2 = 4$ có các nghiệm $2$ và $3$, nên có hai đồng cấu. Trong $\mathbb{Z}/3$ các bình phương là $0$ và $1$, nên $x^2 = 2$ vô nghiệm, và không có đồng cấu nào. Trong $\mathbb{Z}/13$, $x^2 = 12$ có các nghiệm $5$ và $8$, vì $25 = 26 - 1$, nên có hai đồng cấu.
:::

::: solution exr:rng-quaternions-division
Cả hai vế của $\overline{pq} = \bar q \bar p$ đều cộng tính theo $p$ và theo $q$, nên chỉ cần kiểm tra với $p, q \in \{1, i, j, k\}$. Ví dụ, $\overline{ij} = \bar k = -k$ và $\bar j \bar i = (-j)(-i) = ji = -k$. Với $q = a + v$ trong đó $v = bi + cj + dk$, ta có $\bar q = a - v$, nên $q\bar q = a^2 - v^2 = a^2 + b^2 + c^2 + d^2$ theo phần 2 của @exr:rng-hamilton, và $\bar q q$ cũng vậy. Khi đó $N(pq) = pq\overline{pq} = p q \bar q \bar p = p N(q) \bar p = N(p)N(q)$, vì số thực $N(q)$ giao hoán với $p$. Với $q \neq 0$, $N(q) > 0$, và $q^{-1} = \bar q / N(q)$. Vậy mọi quaternion khác không đều khả nghịch, và $\mathbb{H}$ là một vành chia. Với $q = 1 + i + j + k$, $N(q) = 4$ và $q^{-1} = (1 - i - j - k)/4$.
:::

::: solution exr:rng-hamilton
1. Vì $i^2 = -1$, nghịch đảo của $i$ là $-i$, và tương tự $j^{-1} = -j$ và $k^{-1} = -k$. Nhân $ijk = -1$ bên phải với $k$: $ij k^2 = -k$, nên $ij = k$. Nhân $ijk = -1$ bên trái với $i^{-1} = -i$: $jk = i$. Nhân $ij = k$ bên trái với $i$: $-j = ik$. Nhân nó bên phải với $j$: $-i = kj$. Nhân $jk = i$ bên trái với $j$: $-k = ji$. Cuối cùng, $ki = k(jk) = (kj)k = -ik = j$.
2. $v = bi + cj + dk$ có $v^2 = -(b^2 + c^2 + d^2) + bc(ij + ji) + bd(ik + ki) + cd(jk + kj)$, và mỗi ngoặc bằng $0$ theo phần 1. Vậy mọi $v$ với $b^2 + c^2 + d^2 = 1$ là một nghiệm của $x^2 + 1$, và có vô hạn nghiệm như vậy. Trong một trường, một đa thức bậc $2$ có nhiều nhất $2$ nghiệm, vì $x^2 + 1 = (x - r)(x + r)$ với một nghiệm $r$, và tích của các phần tử khác không của một trường là khác không.
3. Với các số nguyên, $N(p)N(q) = N(pq)$, và $pq$ có hệ số nguyên khi $p$ và $q$ có hệ số nguyên. Viết ra, đây là đồng nhất thức bốn bình phương của Euler: $(a^2 + b^2 + c^2 + d^2)(e^2 + f^2 + g^2 + h^2)$ là tổng các bình phương của bốn hệ số của $pq$.
4. Viết $ij = x + yi + zj$ với $x, y, z$ thực. Nhân bên trái với $i$. Vế trái là $i^2 j = -j$. Vế phải là $xi - y + z\,ij = (zx - y) + (x + zy)i + z^2 j$. So sánh các hệ số của $j$: $z^2 = -1$, không số thực $z$ nào thỏa mãn.
:::

::: solution exr:rng-wedderburn
1. Tâm là một vành con theo @sec:rng-subrings, nó giao hoán, và nghịch đảo của một phần tử $a \neq 0$ thuộc tâm cũng thuộc tâm, vì $xa = ax$ cho $a^{-1}x = xa^{-1}$. Vậy $Z$ là một trường hữu hạn, có $q \geq 2$ phần tử. Vành $D$ là một không gian vectơ trên $Z$ với tích làm phép nhân vô hướng. Nếu nó có số chiều $n$, thì $|D| = q^n$.
2. $C(a)$ chứa $1$ và $Z$, và nó đóng với hiệu, tích và nghịch đảo của các phần tử khác không, theo cùng phép tính như trong phần 1. Vậy nó là một vành chia và một không gian vectơ trên $Z$, có $q^d$ phần tử. Phép nhân bên trái làm $D$ thành một không gian vectơ trên $C(a)$, có số chiều $m$ nào đó. Vậy $q^n = q^{dm}$, và $d$ chia hết $n$.
3. Tâm của nhóm $D^{\times}$ là $Z^{\times}$, có cấp $q - 1$. Tâm hóa của $a$ trong $D^{\times}$ là $C(a)^{\times}$, có cấp $q^{d_a} - 1$, nên lớp của $a$ có $(q^n - 1)/(q^{d_a} - 1)$ phần tử theo @prop:act-class-size. Một lớp có nhiều hơn một phần tử đúng khi $a \notin Z$, tức là khi $d_a < n$. Phương trình lớp (@thm:act-class-equation) là công thức đã nêu.
4. Với một ước $d < n$ của $n$, $x^n - 1 = \Phi_n(x) \cdot \prod_{e \mid n, e < n} \Phi_e(x)$, và $x^d - 1$ là tích của các $\Phi_e$ với $e \mid d$, mỗi đa thức này đều xuất hiện trong nhân tử thứ hai. Vậy $(x^n - 1)/(x^d - 1) = \Phi_n(x) g(x)$ với $g$ là một tích các đa thức hệ số nguyên. Tại $x = q$, $\Phi_n(q)$ chia hết mỗi số hạng của tổng và $q^n - 1$, nên nó chia hết $q - 1$.
5. Với $\zeta \neq 1$ trên đường tròn đơn vị, $|q - \zeta| > q - 1$, vì $1$ là điểm của đường tròn đơn vị gần $q$ nhất. Với $n \geq 2$ mọi nghiệm $\zeta$ của $\Phi_n$ đều khác $1$, nên $|\Phi_n(q)| = \prod |q - \zeta| > (q - 1)^{\varphi(n)} \geq q - 1$. Điều này mâu thuẫn với phần 4, nên $n = 1$, và $D = Z$ giao hoán.
:::

::: solution exr:rng-classify-compute
1. Với mọi $n \leq 100$ chương trình tìm được $\varphi(n)$ phần tử khả nghịch, $n - 1 - \varphi(n)$ ước của không, $n/(p_1 \cdots p_r)$ phần tử lũy linh và $2^r$ phần tử lũy đẳng, trong đó $p_1, \dots, p_r$ là các số nguyên tố phân biệt của $n$.
2. Nhiều phần tử lũy linh nhất: $n = 64$, với $32$. Nhiều phần tử lũy đẳng nhất: $8 = 2^3$, với tám số $30, 42, 60, 66, 70, 78, 84, 90$ có ba thừa số nguyên tố. Không $n \leq 100$ nào có bốn, vì $2 \cdot 3 \cdot 5 \cdot 7 = 210$.
3. Có $44$ giá trị $n$ như vậy: các số chẵn từ $6$ tới $100$ không phải lũy thừa của $2$. Chứng minh: nhiều ước của không hơn phần tử khả nghịch nghĩa là $\varphi(n) < (n - 1)/2$. Nếu $n = 2^k$, thì $\varphi(n) = n/2$, quá lớn. Nếu $n$ chẵn với một thừa số nguyên tố lẻ $p$, thì $\varphi(n) \leq n \cdot \tfrac12 \cdot \tfrac23 = n/3 < (n - 1)/2$ với $n \geq 6$. Nếu $n \leq 100$ lẻ, nó có nhiều nhất hai thừa số nguyên tố, vì $3 \cdot 5 \cdot 7 = 105$. Khi đó $\varphi(n) \geq n \cdot \tfrac23 \cdot \tfrac45 > n/2$.

Một chương trình ngắn bằng Go:

```text
for n := 2; n <= 100; n++ {
    c := zn.New(n).Count()
    fmt.Println(n, c.Units, c.ZeroDivisors, c.Nilpotents, c.Idempotents)
}
```
:::
