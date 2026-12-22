---
title: "Lời giải"
source: content/A7-commutative-algebra/05-integral-extensions/solutions.md
source_hash: "9aa65a6e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:intx-opening
1. Theo @eq:intx-omega, $\omega^3 = \omega^2 - \omega = -1$. Khi đó $\omega^5 = \omega^3 \omega^2 = -(\omega - 1) = 1 - \omega$.
2. Đa thức $x^2 - x - 1$, vì $\bigl((1 + \sqrt 5)/2\bigr)^2 = (3 + \sqrt 5)/2 = (1 + \sqrt 5)/2 + 1$.
3. Ta có $N(2 + \omega) = 4 + 2 + 1 = 7$, và số liên hợp của nó là $2 + \bar\omega = 3 - \omega$. Thật vậy, $(2 + \omega)(3 - \omega) = 6 + \omega - \omega^2 = 7$.
:::

::: answer chk:intx-integral
1. Ở đây $i \cdot 1 = i$ và $i \cdot i = -1$, nên $P = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $\det(xI_2 - P) = x^2 + 1$. Mẹo định thức cho ra $i^2 + 1 = 0$.
2. Nó được sinh như một vành bởi $\tfrac12$. Hữu hạn phần tử của $\mathbb{Z}[\tfrac12]$ có một mẫu số chung $2^N$, nên bao tuyến tính trên $\mathbb{Z}$ của chúng không chứa $2^{-N-1}$.
3. Nhân @eq:intx-integral-equation với $a^n$ ta được $(ab)^n + a a_1 (ab)^{n-1} + \dots + a^n a_n = 0$. Với $a + b$, đa thức $f(x - a)$ là đa thức monic bậc $n$ trên $A$, có nghiệm $a + b$.
:::

::: answer chk:intx-closure
1. Số $(3 + \sqrt{-7})/2$ có $t = 3$ và $n = (9 + 7)/4 = 4$, nên nó nguyên, là nghiệm của $x^2 - 3x + 4$. Số $(1 + \sqrt{-7})/4$ có $t = \tfrac12$, nên nó không nguyên.
2. Ta có $3 \equiv 3$ và $-6 \equiv 2 \pmod 4$, nên $\mathbb{Z}[\sqrt 3]$ và $\mathbb{Z}[\sqrt{-6}]$ đóng nguyên. Vì $13 \equiv 1 \pmod 4$, số $(1 + \sqrt{13})/2$ không có mặt trong $\mathbb{Z}[\sqrt{13}]$.
3. Đặt $S = \mathbb{Z} \setminus p\mathbb{Z}$. Bao đóng nguyên của $\mathbb{Z}[\sqrt{-3}]$ trong $\mathbb{Q}(\sqrt{-3})$ là $\mathbb{Z}[\omega]$ theo @prop:intx-quadratic. Theo phần 1 của @prop:intx-normal-local, bao đóng nguyên của $S^{-1}\mathbb{Z}[\sqrt{-3}]$ trong $\mathbb{Q}(\sqrt{-3})$ là $S^{-1}\mathbb{Z}[\omega]$. Với $p = 3$, ta có $2 \in S$ và $\omega = (1 + \sqrt{-3})/2$ nằm trong $S^{-1}\mathbb{Z}[\sqrt{-3}]$, nên hai vành trùng nhau. Với $p = 2$, mọi phần tử của $S^{-1}\mathbb{Z}[\sqrt{-3}]$ có dạng $(a + b\sqrt{-3})/s$ với $s$ lẻ, và $\omega$ không có dạng này.
:::

::: answer chk:intx-going-up
1. Vành $\mathbb{Z}[\sqrt{-5}]/(2) \cong \mathbb{F}_2[x]/(x^2 + 1) = \mathbb{F}_2[x]/((x + 1)^2)$ có một iđêan nguyên tố. Vậy iđêan nguyên tố duy nhất nằm trên $2$ là $(2, 1 + \sqrt{-5})$, và tính không so sánh được không có gì để kiểm tra.
2. Đó là $(x - 1, y - 1)$ và $(x - 1, y + 1)$, hai điểm của parabol $x = y^2$ nằm trên $x = 1$.
3. Vành $\mathbb{Q}$ không nguyên trên $\mathbb{Z}$, vì $\tfrac12$ không nguyên. Và $\dim \mathbb{Q} = 0 \ne 1 = \dim \mathbb{Z}$.
:::

::: answer chk:intx-going-down
1. Các iđêan nguyên tố nằm trên $(5)$ là $(2 + i)$ và $(2 - i)$. Một iđêan nguyên tố nằm trên $(5)$ chứa $5 = (2 + i)(2 - i)$, nên nó chứa $2 + i$ hoặc $2 - i$. Cả $(2 + i)$ và $(2 - i)$ đều nằm trên $(5)$, nên theo @prop:intx-incomparability iđêan nguyên tố đó là một trong hai iđêan này. Modulo $(x - 2, 2 - i)$ ta có $i \equiv 2$, nên $2 + i \equiv 4 \not\equiv 0$ trong $\mathbb{F}_5$. Chỉ có $(2 - i)$ nằm bên trong.
2. Nếu $as = 0$ trong miền nguyên $B$, thì $a = 0$ hoặc $s = 0$. Nhưng $0 \in \mathfrak{p}'$ và $0 \in \mathfrak{q}$.
3. Có. Vành cơ sở $\mathbb{Z}$ đóng nguyên, và $\mathbb{Z}[\sqrt{-3}]$ là một miền nguyên. Bản thân nó không cần đóng nguyên. Trực tiếp: mọi $\mathfrak{q}$ nằm trên $(p)$ đều chứa $(0)$, iđêan nằm trên $(0)$.
:::

::: answer chk:intx-gaussian
1. Các nghiệm của $x^2 + 1$ modulo $13$ là $5$ và $8$. Khi đó $(13, i - 5) = (3 + 2i)$, vì $3 + 2 \cdot 5 = 13$ và $N(3 + 2i) = 13$. Tương tự, $(13, i - 8) = (13, i + 5) = (3 - 2i)$.
2. Giả sử $(3) = IJ$. Iđêan $(3)$ là nguyên tố và chứa $IJ$, nên nó chứa, chẳng hạn, $I$. Ngoài ra $(3) = IJ \subseteq I$, nên $I = (3)$. Khi đó $3 \in 3J$, nên $1 \in J$.
3. Modulo $7$, ta có $x^2 + 5 \equiv x^2 - 2 = (x - 3)(x + 3)$, nên $g = 2$ và $f = 1$. Modulo $11$, ta có $x^2 + 5 \equiv x^2 - 6$, và $6$ không là số chính phương modulo $11$. Vậy $g = 1$ và $f = 2$.
:::

::: answer chk:intx-finite
1. Ta có $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(2i) = 0$ và $\operatorname{Tr}(-4) = -8$, nên $\operatorname{disc}\mathbb{Z}[2i] = -16 = 2^2 \cdot (-4)$. Chỉ số là $2$.
2. Đó là $1/2$ và $\sqrt 2/4$. Chẳng hạn, $\operatorname{Tr}(\sqrt 2 \cdot \sqrt 2/4) = \operatorname{Tr}(\tfrac12) = 1$.
3. Ở đây $L = K$, và vết từ $L$ xuống $K$ là ánh xạ đồng nhất. Vậy $\operatorname{Tr}(\omega) = \omega \notin A$, dù $\omega$ nguyên trên $A$. Đa thức tối tiểu $x - \omega$ không nằm trong $A[x]$, nên @lem:intx-minpoly không đúng.
:::

## Bài tập

::: solution exr:intx-sqrt2-sqrt3
Đặt $\alpha = \sqrt 2 + \sqrt 3$. Khi đó $\alpha^2 = 5 + 2\sqrt 6$, nên $(\alpha^2 - 5)^2 = 24$ và $\alpha^4 - 10\alpha^2 + 1 = 0$. Tiếp theo, $\alpha^3 = 11\sqrt 2 + 9\sqrt 3$, nên $\sqrt 2 = (\alpha^3 - 9\alpha)/2$ và $\sqrt 3 = \alpha - \sqrt 2$ nằm trong $\mathbb{Q}(\alpha)$. Vậy $\mathbb{Q}(\alpha) = \mathbb{Q}(\sqrt 2, \sqrt 3)$. Nếu $\sqrt 3 = a + b\sqrt 2$ với $a, b \in \mathbb{Q}$, thì $2ab = 0$, và $a^2 = 3$ hoặc $2b^2 = 3$, điều này không thể xảy ra. Vậy $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$, bậc bằng $4$, và đa thức bậc $4$ kia bất khả quy. Nó là đa thức monic trên $\mathbb{Z}$, nên $\alpha$ nguyên.
:::

::: solution exr:intx-half
Giả sử $2^{-n} + a_1 2^{-n+1} + \dots + a_n = 0$ với $a_i \in \mathbb{Z}$. Nhân với $2^n$ ta được $1 + 2a_1 + 4a_2 + \dots + 2^n a_n = 0$. Modulo $2$, đẳng thức này nói rằng $1 \equiv 0$.
:::

::: solution exr:intx-sqrt5
Với $\varphi = (1 + \sqrt 5)/2$, ta có $\varphi^2 = (3 + \sqrt 5)/2 = \varphi + 1$. Các phần tử của $\mathbb{Z}[\sqrt 5]$ có dạng $a + b\sqrt 5$ với $a, b$ nguyên, còn $\varphi$ có $a = b = \tfrac12$. Nó nằm trong trường các thương $\mathbb{Q}(\sqrt 5)$ và nguyên, nên $\mathbb{Z}[\sqrt 5]$ không đóng nguyên.
:::

::: solution exr:intx-tower
1. Viết $z \in A''$ dưới dạng $\sum_j a'_j y_j$ với $a'_j \in A'$, và mỗi $a'_j = \sum_i a_{ij} x_i$ với $a_{ij} \in A$. Khi đó $z = \sum_{i, j} a_{ij} x_i y_j$.
2. Một phương trình @eq:intx-integral-equation với $a_i \in A$ có các hệ số nằm trong mọi vành $A' \supseteq A$.
3. Với phần 2 của mệnh đề, $b_l$ nguyên trên $A_{l-1}$ theo bước 2. Vậy $A_l$ là một $A_{l-1}$-môđun hữu hạn theo @thm:intx-integral-criteria, và bước 1 cùng với quy nạp cho ta khẳng định. Phần 4 là cùng lập luận đó cho $B' \subseteq B'[c]$. Với $\mathbb{Z}[\sqrt 2, \sqrt 3]$, vành $\mathbb{Z}[\sqrt 2]$ có các phần tử sinh $1, \sqrt 2$, còn $\mathbb{Z}[\sqrt 2][\sqrt 3]$ có các phần tử sinh $1, \sqrt 3$ trên nó. Vậy $1, \sqrt 2, \sqrt 3, \sqrt 6$ là một hệ sinh.
:::

::: solution exr:intx-ufd-normal
1. Viết $a$ và $b$ dưới dạng một phần tử khả nghịch nhân với một tích các phần tử nguyên tố. Giản ước mỗi phần tử nguyên tố xuất hiện trong cả hai, với số lần bằng số lần nó xuất hiện trong cả hai. Quá trình này dừng, vì $b$ chỉ có hữu hạn nhân tử nguyên tố.
2. Chứng minh chính là chứng minh của @prop:intx-ufd-normal. Vành $k[x, y]$ là một miền phân tích duy nhất theo A4, @cor:pring-z-ufd, nên nó đóng nguyên.
3. Phần tử $\omega$ nằm trong $\mathbb{Q}(\sqrt{-3})$, nguyên, và không nằm trong $\mathbb{Z}[\sqrt{-3}]$. Vậy $\mathbb{Z}[\sqrt{-3}]$ không đóng nguyên, và theo mệnh đề nó không phải là một miền phân tích duy nhất. Trong @eq:intx-four, các phần tử $2$ và $1 \pm \sqrt{-3}$ có chuẩn $4$, và không phần tử nào có chuẩn $2$, vì $a^2 + 3b^2 = 2$ vô nghiệm. Vậy cả ba đều bất khả quy. Các phần tử khả nghịch của $\mathbb{Z}[\sqrt{-3}]$ là $\pm 1$, vì $a^2 + 3b^2 = 1$ buộc $b = 0$. Vậy $2$ không bằng một phần tử khả nghịch nhân với $1 \pm \sqrt{-3}$.
:::

::: solution exr:intx-quadratic
1. Đặt $t = 2r$ và $w = 2s$. Khi đó $4n = t^2 + 3w^2$, nên $3w^2 \in \mathbb{Z}$, và $w \in \mathbb{Z}$ vì bình phương mẫu số của $w$ chia hết $3$. Bây giờ $t^2 + 3w^2 \equiv t^2 - w^2 \equiv 0 \pmod 4$, và các số chính phương đồng dư với $0$ hoặc $1$ modulo $4$, nên $t \equiv w \pmod 2$. Khi đó $x = (t - w)/2 + w\omega \in \mathbb{Z}[\omega]$.
2. Như ở bước 1, $w \in \mathbb{Z}$ và $t^2 + 5w^2 \equiv t^2 + w^2 \equiv 0 \pmod 4$. Điều này buộc $t$ và $w$ chẵn, nên $r, s \in \mathbb{Z}$. Ngược lại, cả hai vành đều nguyên trên $\mathbb{Z}$, vì $\omega$ và $\sqrt{-5}$ là nghiệm của các đa thức monic hệ số nguyên. Vậy mỗi vành là toàn bộ bao đóng nguyên.
3. Ta có $N(a + b\omega) = a^2 + ab + b^2$. Vì $4N = (2a + b)^2 + 3b^2$, chuẩn $1$ buộc $|b| \le 1$ và chuẩn $3$ buộc $|b| \le 2$. Thử các giá trị $b$ này ta được các danh sách. Chuẩn $1$ cho sáu phần tử khả nghịch $\pm 1$, $\pm\omega$ và $\pm(1 - \omega)$. Chuẩn $3$ cho $\pm(1 + \omega)$, $\pm(2 - \omega)$ và $\pm(1 - 2\omega)$, sáu phần tử liên kết của $\sqrt{-3} = 2\omega - 1$.
:::

::: solution exr:intx-field
1. Nếu $a_n = 0$, thì $b(b^{n-1} + \dots + a_{n-1}) = 0$. Với $b \ne 0$ trong một miền nguyên, nhân tử thứ hai bằng không, đó là một phương trình có bậc nhỏ hơn.
2. Chứng minh chính là chứng minh của @prop:intx-field. Trong $k[x]/(x^2)$, lớp của $x$ là nghiệm của $T^2$, nên vành này nguyên trên trường $k$, nhưng $x$ lũy linh và không khả nghịch.
3. Chứng minh chính là chứng minh của phần 2. Ta có $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$, nên $(1 + i)$ tối đại. Nó chứa $2 = -i(1 + i)^2$ và không chứa $1$, nên $(1 + i) \cap \mathbb{Z} = (2)$, một iđêan tối đại, đúng như mệnh đề khẳng định.
:::

::: solution exr:intx-cusp
1. Ta có $A \subseteq k[x] \subseteq k(x)$, và $x = x^3/x^2$ nằm trong trường các thương của $A$. Vậy cả hai trường đều là $k(x)$.
2. Phần tử $x$ là nghiệm của $T^2 - x^2 \in A[T]$, nên $k[x] = A[x]$ nguyên theo @prop:intx-tower. Nó là một miền phân tích duy nhất, nên đóng nguyên.
3. Một phần tử của $k(x)$ nguyên trên $A$ thì nguyên trên $k[x]$, nên nó nằm trong $k[x]$. Ngược lại, $k[x]$ nguyên trên $A$. Vậy bao đóng là $k[x]$, vành này chứa $x \notin A$.
:::

::: solution exr:intx-discriminant
1. Ta có $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt{-5}) = 0$ và $\operatorname{Tr}(-5) = -10$. Cơ sở đối ngẫu là $1/2$ và $-\sqrt{-5}/10$. Lưới $\mathbb{Z}\tfrac12 + \mathbb{Z}\tfrac{\sqrt{-5}}{10}$ chứa $\mathbb{Z} + \mathbb{Z}\sqrt{-5}$ với chỉ số $2 \cdot 10 = 20 = \lvert -20 \rvert$.
2. Phép nhân với $\sqrt 2$ có đa thức đặc trưng $(x^2 - 2)^2$ trên $\mathbb{Q}(\sqrt 2, \sqrt 3)$, nên $\operatorname{Tr}(\sqrt 2) = 0$, và tương tự cho $\sqrt 3$ và $\sqrt 6$. Tích của hai vectơ cơ sở khác nhau là một bội hữu tỉ của $\sqrt 2$, $\sqrt 3$ hoặc $\sqrt 6$, có vết $0$. Các bình phương $1, 2, 3, 6$ có các vết $4, 8, 12, 24$. Vậy biệt thức là $4 \cdot 8 \cdot 12 \cdot 24 = 9216$.
3. Phần tử $y = (\sqrt 2 + \sqrt 6)/2$ có $y^2 = (8 + 4\sqrt 3)/4 = 2 + \sqrt 3$, nên $(y^2 - 2)^2 = 3$ và $y^4 - 4y^2 + 1 = 0$. Trong cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$, phần tử $y$ có các tọa độ $0, \tfrac12, 0, \tfrac12$, nên $y \notin \mathbb{Z}[\sqrt 2, \sqrt 3]$.
:::

::: solution exr:intx-integral-criteria
1. Đặt $\theta(m_i) = p_{i1} m_1 + p_{i2} m_2$ và $Q = xI_2 - P$. Ma trận phụ hợp của nó là $\begin{pmatrix} x - p_{22} & p_{12} \\ p_{21} & x - p_{11} \end{pmatrix}$, và nhân $Q (m_1, m_2)^{\mathsf T} = 0$ với ma trận này ta được $\det(Q) m_i = 0$. Ở đây $\det Q = x^2 - (p_{11} + p_{22})x + (p_{11}p_{22} - p_{12}p_{21})$, với cả hai hệ số bậc thấp nằm trong $I$.
2. Vành $C = \mathbb{Z}[\sqrt[3]{2}, \sqrt 2]$ được căng bởi sáu tích $\sqrt[3]{2}^a \sqrt 2^b$ với $a < 3$ và $b < 2$. Nó chứa $\sqrt[3]{2} + \sqrt 2$.
3. Lấy $A = \mathbb{Z}$, $b = \tfrac12 \in \mathbb{Q}$ và $M = \mathbb{Z}/3$, trong đó $\tfrac12$ tác động như $2$, nghịch đảo của $2$ modulo $3$. Khi đó $M$ là một $\mathbb{Z}[\tfrac12]$-môđun khác không, hữu hạn trên $\mathbb{Z}$, nhưng $3M = 0$, nên nó không trung thành.
:::

::: solution exr:intx-lying-over
1. Với $b \in B$ có một phương trình @eq:intx-integral-equation và $s \in S$, ta chia cho $s^n$, như trong chứng minh của @prop:intx-normal-local.
2. Một vành khác không có một iđêan tối đại theo bổ đề Zorn (A4, @prop:rquo-maximal-exists). Vành $A_{\mathfrak{p}}$ khác không, vì $0 \notin A \setminus \mathfrak{p}$. Nó nhúng vào $B_{\mathfrak{p}}$ theo A6, @prop:injf-localization-exact, nên $B_{\mathfrak{p}} \ne 0$.
3. Chứng minh chính là chứng minh của @thm:intx-lying-over. Modulo $x - 4$, vành trở thành $k[y]/((y - 2)(y + 2))$, với các iđêan nguyên tố $(x - 4, y - 2)$ và $(x - 4, y + 2)$. Modulo $x$, nó trở thành $k[y]/(y^2)$, với iđêan nguyên tố duy nhất $(x, y)$.
:::

::: solution exr:intx-normal-local
1. Chia @eq:intx-integral-equation cho $s^n$.
2. Đây là nửa sau của chứng minh của @prop:intx-normal-local. Hệ số của $(tb)^{n-i}$ là $\alpha_i = a_i s^i t^i / s_i$, nằm trong $A$ vì $s_i$ chia hết $t$. Gọi $E$ là vế trái, sao cho $uE = 0$ trong $B$. Khi đó $u^n E = (utb)^n + \sum_i u^i \alpha_i (utb)^{n - i} = 0$, một phương trình monic cho $utb$ trên $A$. Cần đến phần tử $u$ vì $E = 0$ chỉ đúng trong $S^{-1}B$.
3. Vành $A_{x^2}$ chứa $x = x^3/x^2$ và $1/x = x/x^2$, và mọi $f/x^{2j}$ nằm trong $k[x, 1/x]$. Vành này là một địa phương hóa của vành đóng nguyên $k[x]$, nên nó đóng nguyên theo phần 1 của @prop:intx-normal-local. Nếu $\mathfrak{m}$ chứa $x^2$, thì $(x^3)^2 = (x^2)^3 \in \mathfrak{m}$, nên $x^3 \in \mathfrak{m}$ và $\mathfrak{m} = (x^2, x^3)$. Trong trường hợp còn lại, $A_{\mathfrak{m}}$ là một địa phương hóa của $A_{x^2}$, do đó đóng nguyên.
:::

::: solution exr:intx-going-down
1. Ta có $(as)(a's') = (aa')(ss')$ với $aa' \notin \mathfrak{p}'$ và $ss' \notin \mathfrak{q}$, vì cả hai đều là iđêan nguyên tố, và $1 = 1 \cdot 1 \in U$. Về $0$, xem lời giải của @chk:intx-going-down.
2. Đặt $h(x) = a^{-r} m_y(ax)$. Nó là đa thức monic, và $h(s) = a^{-r} m_y(as) = a^{-r} m_y(y) = 0$. Một phân tích $h = h_1 h_2$ trên $K$ cho $m_y(x) = a^r h_1(x/a) h_2(x/a)$, một phân tích của $m_y$ với cùng các bậc. Vậy $h$ bất khả quy, và nó là đa thức tối tiểu của $s$.
3. Lấy $a = 1$ để thấy iđêan nguyên tố đó không giao với $B \setminus \mathfrak{q}$, và lấy $s = 1$ để thấy nó không giao với $A \setminus \mathfrak{p}'$. Trong ví dụ, $(2 + i)$ chứa $5$, nằm trong $(x, 2 + i)$, và co về $(5)$. Nếu $as \in (2 + i)$ với $a \in \mathbb{Z}[x]$, thì $a \in (2 + i) \cap \mathbb{Z}[x] = (5)$ hoặc $s \in (2 + i) \subseteq \mathfrak{q}$. Vậy nó không giao với $U$.
:::

::: solution exr:intx-cusp-curve
1. Modulo $y^2 - x^3$, mọi $f$ đều có dạng $f_0(x) + y f_1(x)$. Khi đó $\varphi(f) = f_0(t^2) + t^3 f_1(t^2)$, trong đó phần đầu chỉ có các bậc chẵn và phần sau chỉ có các bậc lẻ. Vậy $\varphi(f) = 0$ buộc $f_0 = f_1 = 0$.
2. Vành $R$ đẳng cấu với ảnh $k[t^2, t^3]$, một vành con của $k[t]$. Trường các thương của nó chứa $t = t^3/t^2$, ảnh của $y/x$, nên nó là $k(t)$.
3. Đây là @exr:intx-cusp với $t$ thay cho $x$.
:::

::: solution exr:intx-going-down-fails
1. Ta có $y \in A$ và $x^2 - x \in A$, và $x$ là nghiệm của $T^2 - T - (x^2 - x)$. Vậy $B = A[x]$ nguyên. Một $f \in \mathfrak{p}'$ triệt tiêu trên đường thẳng $x + y = 1$, nên $f(1, 0) = 0$. Vì $f \in A$, ta cũng có $f(0, 0) = f(1, 0) = 0$, nên $f \in \mathfrak{p}$. Phần tử $x^2 - x$ nằm trong $\mathfrak{p}$, nhưng khi thay $y = 1 - x$ nó vẫn là $x^2 - x \neq 0$, nên nó không nằm trong $(x + y - 1)B$.
2. Đa thức $g = (x + y - 1)(y - x)$ có $g(0, y) = y(y - 1) = g(1, y)$, nên $g \in \mathfrak{p}' \subseteq \mathfrak{q}'$. Mà $x + y - 1 \notin \mathfrak{q}$, vì giá trị của nó tại gốc tọa độ là $-1$. Vậy $x + y - 1 \notin \mathfrak{q}'$, và $y - x \in \mathfrak{q}'$.
3. Ta có $f(0, y) = 0 = f(1, y)$, nên $f \in A$. Nó nằm trong $(y - x)B \subseteq \mathfrak{q}'$, nên $f \in \mathfrak{q}' \cap A = \mathfrak{p}' \subseteq (x + y - 1)B$. Nhưng $f(x, 1 - x) = x(x - 1)(1 - 2x) \ne 0$. Vậy không tồn tại $\mathfrak{q}'$ như vậy.
:::

::: solution exr:intx-cohen-seidenberg
1. Cho trước $\mathfrak{q}_0$ nằm trên $\mathfrak{p}_0$, @thm:intx-going-up cho một $\mathfrak{q}_1 \supseteq \mathfrak{q}_0$ nằm trên $\mathfrak{p}_1$, và quy nạp tiếp tục. Với tính đi xuống, cho $A \subseteq B$ là một mở rộng nguyên của các miền nguyên với $A$ đóng nguyên. Cho $\mathfrak{p}_0 \subseteq \dots \subseteq \mathfrak{p}_n$ là một xích các iđêan nguyên tố của $A$, và $\mathfrak{q}_n$ là một iđêan nguyên tố nằm trên $\mathfrak{p}_n$. Khi đó có các iđêan nguyên tố $\mathfrak{q}_0 \subseteq \dots \subseteq \mathfrak{q}_n$ với $\mathfrak{q}_i$ nằm trên $\mathfrak{p}_i$. Ta bắt đầu từ $\mathfrak{q}_n$ và áp dụng @thm:intx-going-down $n$ lần.
2. Ta có $\mathfrak{p} \subseteq \mathfrak{p}B \cap A$. Nếu $a \in \mathfrak{p}B \cap A$, @lem:intx-ideal-integral cho $a^n = -(a_1 a^{n-1} + \dots + a_n)$ với $a_i \in \mathfrak{p}$, nên $a^n \in \mathfrak{p}$ và $a \in \mathfrak{p}$.
3. Đặt $S = A \setminus \mathfrak{p}$. Theo phần 2, $\mathfrak{p}B$ không giao với $S$, và bổ đề Zorn cho ta $\mathfrak{q}$. Nếu $b, b' \notin \mathfrak{q}$, thì $\mathfrak{q} + bB$ và $\mathfrak{q} + b'B$ giao với $S$, tại $s$ và $s'$. Khi đó $ss' \in \mathfrak{q} + bb'B$, nên $bb' \notin \mathfrak{q}$. Vậy $\mathfrak{q}$ là iđêan nguyên tố. Nó chứa $\mathfrak{p}$ và không giao với $S$, nên $\mathfrak{q} \cap A = \mathfrak{p}$.
:::

::: solution exr:intx-compute
Số nguyên tố $2$ phân nhánh, với nghiệm $1$. Các số nguyên tố phân rã là $5$, $13$, $17$ và $29$, với các nghiệm lần lượt là $2, 3$, rồi $5, 8$, rồi $4, 13$, rồi $12, 17$. Đó là các số nguyên tố nhỏ hơn $30$ và $\equiv 1 \pmod 4$. Các số nguyên tố trơ là $3$, $7$, $11$, $19$ và $23$. Với các nghiệm nhỏ hơn, $(5, i - 2) = (2 - i)$, $(13, i - 5) = (3 + 2i)$, $(17, i - 4) = (4 - i)$ và $(29, i - 12) = (5 + 2i)$. Trong mỗi trường hợp, $a + br \equiv 0 \pmod p$ và $a^2 + b^2 = p$.
:::

::: solution exr:intx-lean
Thư viện chứng minh phát biểu này dưới dạng thể hiện `UniqueFactorizationMonoid.instIsIntegrallyClosed`.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsDomain R] [UniqueFactorizationMonoid R] :
    IsIntegrallyClosed R := by
  exact UniqueFactorizationMonoid.instIsIntegrallyClosed
```
:::
