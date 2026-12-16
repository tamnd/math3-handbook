---
title: Bài tập
source: content/A4-rings/01-rings-ideals/exercises.md
source_hash: "8671bd0a"
translator: agent
reviewed_by: ""
---

::: exercise exr:rng-z18 {level=1}
Trong vành $\mathbb{Z}/18$:

1. liệt kê các phần tử khả nghịch cùng nghịch đảo của chúng;
2. liệt kê các ước của không, và với mỗi ước hãy cho một $b$ khác không với $ab = 0$;
3. liệt kê các phần tử lũy linh và lũy đẳng.
:::

::: exercise exr:rng-subring-sets {level=1}
Tập nào trong các tập sau là vành con? Nêu lý do cho mỗi câu trả lời.

1. $\{a + b\sqrt{2} : a, b \in \mathbb{Q}\}$ trong $\mathbb{R}$.
2. Các số hữu tỉ $a/b$ với $b$ lẻ, trong $\mathbb{Q}$.
3. Các đa thức $f$ với $f(0) = 0$, trong $\mathbb{R}[x]$.
4. Các đa thức $f$ với $f'(0) = 0$, trong $\mathbb{R}[x]$.
5. Các ma trận $\begin{bmatrix} a & 2b \\ 2c & d \end{bmatrix}$ với $a, b, c, d \in \mathbb{Z}$, trong $M_2(\mathbb{Z})$.
:::

::: exercise exr:rng-kernel-product {level=1}
Cho $\varphi : \mathbb{Z} \to \mathbb{Z}/6 \times \mathbb{Z}/4$ gửi $a$ tới $(a \bmod 6, a \bmod 4)$. Chứng tỏ rằng $\varphi$ là một đồng cấu vành, và tìm hạt nhân của nó. Ảnh của nó có bao nhiêu phần tử? $\varphi$ có toàn ánh không?
:::

::: exercise exr:rng-square-of-sum {level=1}
Tìm hai ma trận $A$ và $B$ trong $M_2(\mathbb{Z})$ với $(A + B)^2 \neq A^2 + 2AB + B^2$. Chứng tỏ rằng trong mọi vành, $(a + b)^2 = a^2 + 2ab + b^2$ đúng khi $ab = ba$.
:::

::: exercise exr:rng-nilpotents-zn {level=2}
Cho $n \geq 2$, và viết $n = p_1^{e_1} \cdots p_r^{e_r}$ với các số nguyên tố phân biệt $p_i$.

1. Chứng tỏ rằng $a$ lũy linh trong $\mathbb{Z}/n$ đúng khi $p_1 p_2 \cdots p_r$ chia hết $a$.
2. Suy ra rằng $\mathbb{Z}/n$ có $n/(p_1 \cdots p_r)$ phần tử lũy linh. Kiểm tra điều này với @fig:rng-nilpotent.
3. Chứng tỏ rằng một phần tử lũy linh $a$ thỏa mãn $a^e = 0$, trong đó $e$ là số lớn nhất trong $e_1, \dots, e_r$, và rằng $e \leq n$.
:::

::: exercise exr:rng-complement-idempotent {level=2}
Cho $e$ là một phần tử lũy đẳng của một vành $R$.

1. Chứng tỏ rằng $1 - e$ lũy đẳng và rằng $e(1 - e) = (1 - e)e = 0$.
2. Ghép cặp các phần tử lũy đẳng của $\mathbb{Z}/12$, $\mathbb{Z}/36$ và $\mathbb{Z}/72$ trong @fig:rng-nilpotent thành $e$ và $1 - e$.
3. Cho $R$ giao hoán. Chứng tỏ rằng $a \mapsto (ae, a(1 - e))$ là một ánh xạ đơn ánh $R \to Re \times R(1 - e)$ tôn trọng tổng và tích. Ở đây $Re = \{ae : a \in R\}$ là một vành với phần tử đơn vị $e$.
:::

::: exercise exr:rng-gaussian-units {level=2}
Với $z = a + bi$ trong $\mathbb{Z}[i]$, đặt $N(z) = a^2 + b^2 = z\bar z$.

1. Chứng tỏ rằng $N(zw) = N(z)N(w)$.
2. Chứng tỏ rằng $z$ là một phần tử khả nghịch của $\mathbb{Z}[i]$ đúng khi $N(z) = 1$.
3. Suy ra rằng $\mathbb{Z}[i]^{\times} = \{1, -1, i, -i\}$, và rằng nhóm này cyclic cấp $4$.
:::

::: exercise exr:rng-finite-domain {level=2}
Cho $R$ là một vành giao hoán hữu hạn với $1 \neq 0$ và không có ước của không. Chứng tỏ rằng $R$ là một trường. (Gợi ý: với $a \neq 0$, ánh xạ $x \mapsto ax$ từ $R$ tới $R$ là đơn ánh.) Cho một ví dụ để thấy rằng từ “hữu hạn” là cần thiết.
:::

::: exercise exr:rng-ideals-zn {level=2}
Cho $n \geq 1$, và cho $\pi : \mathbb{Z} \to \mathbb{Z}/n$ là phép rút gọn.

1. Cho $I$ là một iđêan của $\mathbb{Z}/n$. Chứng tỏ rằng $J = \{a \in \mathbb{Z} : \pi(a) \in I\}$ là một iđêan của $\mathbb{Z}$ chứa $n\mathbb{Z}$.
2. Suy ra rằng $I = (d)$ với một ước dương $d$ của $n$, và rằng $d$ là duy nhất.
3. Liệt kê các iđêan của $\mathbb{Z}/30$, và vẽ chúng như trong @fig:rng-ideal-lattice.
:::

::: exercise exr:rng-nilpotent-unit {level=3}
Cho $a$ là một phần tử lũy linh của một vành $R$.

1. Chứng tỏ rằng $1 + a$ và $1 - a$ khả nghịch. (Gợi ý: nghĩ tới cấp số nhân.)
2. Cho $R$ giao hoán, và cho $u$ là một phần tử khả nghịch. Chứng tỏ rằng $u + a$ khả nghịch.
3. Tìm nghịch đảo của $1 + 6$ trong $\mathbb{Z}/72$ bằng phần 1, và nghịch đảo của $I_3 + N$ trong $M_3(\mathbb{R})$, trong đó $N$ có $1$ ở các vị trí $(1, 2)$ và $(2, 3)$ và $0$ ở mọi chỗ khác.
4. Chỉ ra bằng một ví dụ trong $M_2(\mathbb{R})$ rằng phần 2 không đúng khi không có tính giao hoán.
:::

::: exercise exr:rng-matrix-ideals {level=3}
Chứng minh @prop:rng-matrix-ideals với mọi $n \geq 1$. Sau đó chứng tỏ rằng với một vành giao hoán $R$, các iđêan hai phía của $M_n(R)$ là các tập $M_n(I)$ gồm các ma trận có phần tử trong một iđêan $I$ của $R$. Các iđêan hai phía của $M_2(\mathbb{Z})$ là gì?
:::

::: exercise exr:rng-boolean {level=3}
Một vành $R$ là vành Boole khi $a^2 = a$ với mọi $a$ trong $R$, như trong vành các tập con của một tập.

1. Chứng tỏ rằng $a + a = 0$ với mọi $a$ trong một vành Boole. (Gợi ý: khai triển $(a + a)^2$.)
2. Chứng tỏ rằng một vành Boole là giao hoán. (Gợi ý: khai triển $(a + b)^2$.)
3. Chứng tỏ rằng một vành Boole không có ước của không là $\mathbb{Z}/2$.
:::

::: exercise exr:rng-gaussian-to-z5 {level=3}
Cho $m \geq 2$.

1. Chứng tỏ rằng một đồng cấu vành $\varphi : \mathbb{Z}[i] \to \mathbb{Z}/m$ được xác định bởi $x = \varphi(i)$, và rằng $x^2 = -1$ trong $\mathbb{Z}/m$.
2. Ngược lại, cho $x^2 = -1$ trong $\mathbb{Z}/m$. Chứng tỏ rằng $a + bi \mapsto a + bx \bmod m$ là một đồng cấu vành.
3. Tìm mọi đồng cấu vành $\mathbb{Z}[i] \to \mathbb{Z}/5$, $\mathbb{Z}[i] \to \mathbb{Z}/3$ và $\mathbb{Z}[i] \to \mathbb{Z}/13$.
:::

::: exercise exr:rng-quaternions-division {level=3}
Với các quaternion $p$ và $q$, chứng tỏ rằng $\overline{pq} = \bar q \bar p$ và $q\bar q = \bar q q = N(q)$, trong đó $N(q) = a^2 + b^2 + c^2 + d^2$ với $q = a + bi + cj + dk$. Suy ra rằng $N(pq) = N(p)N(q)$ và rằng $\mathbb{H}$ là một vành chia. Tìm nghịch đảo của $1 + i + j + k$.
:::

::: exercise exr:rng-hamilton {level=4 source=hamilton1844}
Hamilton viết các quy tắc của ông cho các đơn vị $i$, $j$ và $k$ dưới dạng $i^2 = j^2 = k^2 = ijk = -1$.

1. Giả sử tích các quaternion có tính kết hợp và $\pm 1$ giao hoán với $i$, $j$ và $k$. Từ bốn phương trình, hãy suy ra $ij = k$, $jk = i$, $ki = j$ và $ji = -k$, $kj = -i$, $ik = -j$.
2. Chứng tỏ rằng $(bi + cj + dk)^2 = -(b^2 + c^2 + d^2)$. Suy ra rằng đa thức $x^2 + 1$ có vô hạn nghiệm trong $\mathbb{H}$. Vì sao điều này không thể xảy ra trong một trường?
3. Dùng $N(pq) = N(p)N(q)$ để chứng tỏ rằng tích của hai tổng bốn bình phương các số nguyên là một tổng bốn bình phương các số nguyên.
4. Ban đầu Hamilton thử nhân các bộ ba $a + bi + cj$. Chứng tỏ rằng không có phép nhân nào trên $\mathbb{R}^3$ làm nó thành một vành chia với $\mathbb{R}$ là một vành con của tâm và với $i^2 = -1$. (Gợi ý: với $ij = x + yi + zj$, nhân bên trái với $i$ và so sánh các hệ số.)
:::

::: exercise exr:rng-wedderburn {level=4 source=witt1931}
Định lý Wedderburn nói rằng một vành chia hữu hạn $D$ là giao hoán. Chứng minh của Witt dùng phương trình lớp của A3 (@thm:act-class-equation). Cho $Z$ là tâm của $D$.

1. Chứng tỏ rằng $Z$ là một trường, có $q$ phần tử với một $q \geq 2$ nào đó. Chứng tỏ rằng $D$ là một không gian vectơ trên $Z$, nên $|D| = q^n$ với một $n \geq 1$ nào đó.
2. Với $a$ trong $D$, chứng tỏ rằng $C(a) = \{x \in D : xa = ax\}$ là một vành chia chứa $Z$, có $q^d$ phần tử với một $d$ nào đó là ước của $n$.
3. Viết phương trình lớp của nhóm $D^{\times}$ dưới dạng $q^n - 1 = (q - 1) + \sum_a (q^n - 1)/(q^{d_a} - 1)$, một tổng trên các đại diện của các lớp có nhiều hơn một phần tử, với $d_a < n$.
4. Cho $\Phi_n(x) = \prod (x - \zeta)$ lấy trên các số phức $\zeta$ có cấp đúng bằng $n$ trong $\mathbb{C}^{\times}$. Chấp nhận rằng $\Phi_n$ có hệ số nguyên, và rằng $x^n - 1 = \prod_{e \mid n} \Phi_e(x)$. Chứng tỏ rằng số nguyên $\Phi_n(q)$ chia hết $q - 1$.
5. Chứng tỏ rằng $|\Phi_n(q)| > q - 1$ khi $n \geq 2$, và kết luận rằng $n = 1$ và $D = Z$.
:::

::: exercise exr:rng-classify-compute {level=2 compute=true}
Dùng gói `zn` của @alg:rng-classify.

1. Với mỗi $n \leq 100$, đếm các phần tử khả nghịch, các ước của không, các phần tử lũy linh và các phần tử lũy đẳng của $\mathbb{Z}/n$. Kiểm tra các số đếm với @prop:rng-zn-unit-or-zero-divisor, @exr:rng-nilpotents-zn và quy tắc rằng $\mathbb{Z}/n$ có $2^r$ phần tử lũy đẳng khi $n$ có $r$ thừa số nguyên tố phân biệt.
2. Những $n \leq 100$ nào cho nhiều phần tử lũy linh nhất, và những số nào cho nhiều phần tử lũy đẳng nhất?
3. Với những $n \leq 100$ nào thì có nhiều ước của không hơn phần tử khả nghịch? Mô tả các $n$ này, và chứng minh mô tả của bạn.
:::

## Cùng trao đổi

- Các số nguyên là một vành có ít phần tử khả nghịch và không có ước của không, còn $\mathbb{Z}/12$ có nhiều cả hai loại. Thảo luận với một người bạn vì sao phép rút gọn modulo $n$ làm xuất hiện các ước của không, và vì sao một $n$ nguyên tố thì không làm xuất hiện ước nào.
- Giải thích cho một người bạn biết về nhóm vì sao một đồng cấu vành phải gửi $1$ tới $1$, với ánh xạ $a \mapsto (a, 0)$ làm ví dụ. Hỏi họ xem một đồng cấu nhóm có cần một quy tắc tương tự không.
- Iđêan không phải là vành con, và iđêan duy nhất chứa $1$ là toàn bộ vành. Trao đổi về lý do vì sao hạt nhân, chứ không phải ảnh, là mô hình đúng cho một iđêan.
- Một dự án nhỏ: vẽ các iđêan của $\mathbb{Z}/n$ với vài giá trị $n$, như trong @fig:rng-ideal-lattice. Với những $n$ nào thì các iđêan tạo thành một xích, và với những $n$ nào thì chúng tạo thành hình của các tập con của một tập?
