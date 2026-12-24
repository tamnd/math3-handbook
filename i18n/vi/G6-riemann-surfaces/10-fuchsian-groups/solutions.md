---
title: "Lời giải"
source: content/G6-riemann-surfaces/10-fuchsian-groups/solutions.md
source_hash: "924c6faf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fuch-tilings
1. Cả ba đỉnh đều ở vô cực, nên diện tích là $\pi$.
2. Tổng của $4g$ góc bằng nhau là $2 \pi$, nên mỗi góc bằng $\frac{\pi}{2g}$. Diện tích là $(4g - 2) \pi - 2 \pi = 2 \pi (2g - 2)$.
3. Diện tích của nó sẽ là $2 \pi - 4 \cdot \frac{\pi}{2} = 0$.
:::

::: answer chk:fuch-groups
1. Định thức bằng $1$ và vết bằng $3$, nên ánh xạ là hyperbolic. Các điểm bất động thỏa mãn $z^2 - z - 1 = 0$, nên chúng là $\frac{1 \pm \sqrt{5}}{2}$.
2. Chỉ khi $\lambda = 1$. Cho $T(z) = z + 1$ và $g(z) = \lambda z$. Khi đó $g^n T g^{-n}$ là $z \mapsto z + \lambda^n$. Với $\lambda \neq 1$, các ánh xạ này dần tới ánh xạ đồng nhất khi $n \to \infty$ hoặc khi $n \to - \infty$, và chúng không phải là ánh xạ đồng nhất.
3. Các ánh xạ $z \mapsto z + \frac{1}{n}$ dần tới ánh xạ đồng nhất.
:::

::: answer chk:fuch-dirichlet
1. Các ảnh của $i$ là $4^n i$. Theo tính đối xứng qua đường tròn $|z| = 2$, đường trung trực của $i$ và $4i$ là đường tròn này. Vậy miền là $\frac{1}{2} \leq |z| \leq 2$.
2. Phép đối xứng qua đường tròn là $z \mapsto 1 + \frac{1}{\bar{z} - 1} = \frac{\bar{z}}{\bar{z} - 1}$. Nó đưa $2i$ tới $\frac{4 + 2i}{5}$, và đây là ảnh của $2i$ qua $z \mapsto \frac{z}{z + 1}$. Ta không cần điều kiện này, vì $|z - 1| \geq 1$ với mọi $z \in F$.
3. Phép $S$ cho $- \frac{5}{2 + i} = -2 + i$, và $T^2$ cho $i$.
:::

::: answer chk:fuch-polygon
1. Tổng các góc sẽ là $2 \pi$, và khi đó diện tích bằng $0$. Với $m = 2$, tổng các góc là $\pi$, nên mỗi góc bằng $\frac{\pi}{4}$, và diện tích là $\pi$.
2. Với mọi $n \geq 3$. Điều kiện là diện tích dương, tức là $\frac{2 \pi}{n} < \frac{5 \pi}{7}$ (@exr:fuch-regular-polygon).
3. Diện tích là $2 \pi (1 - \frac{1}{2} - \frac{1}{4} - \frac{1}{5}) = \frac{\pi}{10}$.
:::

::: answer chk:fuch-area
1. Diện tích là $2 \pi (0 + 1 - \frac{1}{2}) = \pi$. Với $(0; m_1, m_2)$, công thức cho $- 2 \pi (\frac{1}{m_1} + \frac{1}{m_2}) < 0$.
2. Mọi lũy thừa $\neq 1$ của tự đẳng cấu sinh ra cùng một nhóm, nên nhóm này tác động không có điểm bất động. Ánh xạ thương $X \to Y$ là một phép phủ bậc $p$, và @thm:brc-riemann-hurwitz cho $2 = p (2h - 2)$, trong đó $h$ là giống của $Y$. Vậy $p (h - 1) = 1$, điều này không thể xảy ra.
3. Chỉ số là $168$, nên diện tích là $168 \cdot \frac{\pi}{3} = 56 \pi$.
:::

::: answer chk:fuch-quotients
1. Ta có $\mu = 14$ và $\nu_\infty = 2$. Trong $\mathbb{F}_{13}$, ta có $5^2 = -1$, và $x^2 - x + 1 = 0$ có các nghiệm $4$ và $10$. Vậy $\nu_2 = \nu_3 = 2$, và $g = 1 + \frac{7}{6} - \frac{1}{2} - \frac{2}{3} - 1 = 0$.
2. Mỗi điểm của $\mathbb{Q} \cup \{ \infty \}$ là một ảnh của $\infty$. Bề rộng là $1$, vì $T \in \Gamma(1)$.
3. Các phần tử $S$ và $ST$ cấp $2$ và $3$ tác động bên phải trên $\mu$ lớp kề $\Gamma M$. Nếu $S$ hoặc $ST$ cố định $\Gamma M$ thì $\Gamma$ chứa phần tử eliptic $M S M^{-1}$ hoặc $M S T M^{-1}$. Vậy mọi quỹ đạo của $S$ có $2$ phần tử và mọi quỹ đạo của $ST$ có $3$ phần tử, và $2 \mid \mu$ và $3 \mid \mu$.
:::

::: answer chk:fuch-moduli
1. Có, vì $S$ đưa $2i$ tới $\frac{i}{2}$.
2. Có $6 \cdot 3 - 6 = 12$ tham số thực. Mặt được cắt dọc theo $3 \cdot 3 - 3 = 6$ đường trắc địa thành $2 \cdot 3 - 2 = 4$ chiếc quần.
:::

## Bài tập

::: solution exr:fuch-types-examples
Ánh xạ $2z$ là hyperbolic với các điểm bất động $0$ và $\infty$. Ánh xạ $z + 1$ là parabolic với điểm bất động $\infty$. Ánh xạ $- \frac{1}{z}$ có vết $0$, nên nó là eliptic, với điểm bất động $i$. Ánh xạ cuối cùng có định thức $1$ và vết $2$. Nó là parabolic, và $z = \frac{z}{3z + 1}$ cho $z^2 = 0$, nên điểm bất động của nó là $0$.
:::

::: solution exr:fuch-area-examples
Theo @cor:fuch-polygon-area, các diện tích là $\pi (1 - \frac{1}{2} - \frac{1}{3} - \frac{1}{7}) = \frac{\pi}{42}$, rồi $4 \pi - 6 \cdot \frac{\pi}{2} = \pi$, và $2 \pi - 0 = 2 \pi$.
:::

::: solution exr:fuch-gamma-zero-two
Theo @prop:fuch-x011 với $p = 2$, chỉ số là $3$. Các hàng $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ thuộc về các đại diện $1$, $S$, $ST$. Phương trình $x^2 + 1 = 0$ có một nghiệm $1$ trong $\mathbb{F}_2$, còn $x^2 - x + 1 = 0$ không có nghiệm nào. Vậy $\nu_2 = 1$, $\nu_3 = 0$, $\nu_\infty = 2$, và giống là $1 + \frac{3}{12} - \frac{1}{4} - 0 - 1 = 0$.
:::

::: solution exr:fuch-signature-examples
1. Hàm $u = x^5$ có bậc $5 \cdot 2 = 10$ và hằng trên các quỹ đạo của nhóm. Vậy nó là ánh xạ thương lên $\mathbb{P}^1$. Trên $u = 0$ có hai điểm $(0, \pm i)$ với $e = 5$, trên $u = 1$ có năm điểm $(\zeta^k, 0)$ với $e = 2$, và trên $u = \infty$ có một điểm với $e = 10$. Theo $y^2 = u - 1$, không có điểm rẽ nhánh nào khác. Vậy ký hiệu là $(0; 2, 5, 10)$, với diện tích $2 \pi (1 - \frac{1}{2} - \frac{1}{5} - \frac{1}{10}) = \frac{2 \pi}{5}$. Mặt có giống $2$ và diện tích $4 \pi = 10 \cdot \frac{2 \pi}{5}$.
2. Ký hiệu này có diện tích $2 \pi (1 - \frac{1}{2} - \frac{1}{3} - \frac{1}{2d}) = 2 \pi \cdot \frac{d - 3}{6d}$. Tích của nó với $6 d^2$ là $2 \pi d (d - 3)$. Đường cong có giống $g = \frac{(d - 1)(d - 2)}{2}$, nên $2g - 2 = d (d - 3)$, và các diện tích khớp nhau.
:::

::: solution exr:fuch-abelian
Cho $\Gamma \neq 1$ là nhóm abel và $h \neq 1$ trong $\Gamma$. Chứng minh của @prop:fuch-hurwitz-area tìm ra mọi phần tử giao hoán với $h$, trong ba dạng chuẩn tắc.

1. Nếu $h$ là eliptic với điểm bất động $p$ thì $\Gamma$ cố định $p$. Vậy $\Gamma = \Gamma_p$ hữu hạn và cyclic theo @thm:fuch-discrete.
2. Nếu $h(z) = z \pm 1$ thì $\Gamma$ gồm các phép tịnh tiến $z \mapsto z + b$. Các số $b$ tạo thành một nhóm con rời rạc của $\mathbb{R}$, nên chúng là các bội của một số.
3. Nếu $h(z) = \lambda z$ thì $\Gamma$ gồm các ánh xạ $z \mapsto \mu z$ với $\mu > 0$. Các số $\log \mu$ tạo thành một nhóm con rời rạc của $\mathbb{R}$, và một lần nữa $\Gamma$ là cyclic.

Nếu xuyến là hyperbolic thì nó sẽ là $H/\Gamma$ với một nhóm Fuchs $\Gamma \cong \pi_1 \cong \mathbb{Z}^2$ (@thm:unfm-quotients). Nhóm này abel và không cyclic.
:::

::: solution exr:fuch-reduce-hand
1. Ta có $z = \frac{3 + i}{10}$, nên $Sz = - \frac{10}{3 + i} = - (3 - i) = - 3 + i$, và $T^3 S z = i$. Vậy
$$ M = T^3 S = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 3 & -1 \\ 1 & 0 \end{pmatrix} . $$
2. Phần tử cấp $2$ cố định $i$ là $S$. Vậy câu trả lời là
$$ M^{-1} S M = \begin{pmatrix} 0 & 1 \\ -1 & 3 \end{pmatrix} \begin{pmatrix} -1 & 0 \\ 3 & -1 \end{pmatrix} = \begin{pmatrix} 3 & -1 \\ 10 & -3 \end{pmatrix} . $$
Các điểm bất động của nó thỏa mãn $10 z^2 - 6z + 1 = 0$, nên $z = \frac{3 \pm i}{10}$.
:::

::: solution exr:fuch-regular-polygon
1. Theo @cor:fuch-polygon-area, diện tích là $(n - 2) \pi - n \alpha > 0$, nên điều kiện là cần. Một đa giác đều có tâm $0$ được bao bởi $n$ đường tròn có tâm $c \, e^{2 \pi i k/n}$ và bán kính $s = \sqrt{c^2 - 1}$. Như trong @ex:fuch-octagon, ta có $c \sin \frac{\pi}{n} = s \cos \frac{\alpha}{2}$, nên
$$ c^2 = \frac{\cos^2 \frac{\alpha}{2}}{\cos^2 \frac{\alpha}{2} - \sin^2 \frac{\pi}{n}} . $$
Cho $0 < \alpha < \frac{(n - 2) \pi}{n}$. Khi đó $\frac{\alpha}{2} < \frac{\pi}{2} - \frac{\pi}{n}$, nên $\cos \frac{\alpha}{2} > \sin \frac{\pi}{n}$, và công thức cho $c > 1$. Vì $c \sin \frac{\pi}{n} < s$, các đường tròn kề nhau cắt nhau, và chúng cắt nhau theo góc $\alpha$.
2. Với $\frac{\alpha}{2} = \frac{\pi}{n}$, ta được $c^2 = \cos^2 \frac{\pi}{4g} / \cos \frac{\pi}{2g}$. Diện tích là $(4g - 2) \pi - 2 \pi = 4 \pi (g - 1)$.
:::

::: solution exr:fuch-prime-level
Phương trình $x^2 + 1 = 0$ có hai nghiệm trong $\mathbb{F}_p$ khi $p \equiv 1 \bmod 4$ và không có nghiệm trong các trường hợp khác, vì $\mathbb{F}_p^*$ là cyclic cấp $p - 1$. Các nghiệm của $x^2 - x + 1 = 0$ là các phần tử cấp $6$. Có hai nghiệm khi $p \equiv 1 \bmod 3$ và không có nghiệm trong các trường hợp khác. Theo @prop:fuch-x011, giống là $\frac{p + 1}{12} - \frac{\nu_2}{4} - \frac{\nu_3}{3}$. Điều này cho
$$ g = k - 1 , \quad k , \quad k , \quad k + 1 \qquad \text{với } r = 1 , \; 5 , \; 7 , \; 11 . $$
Vậy $g = 0$ đúng khi $p = 13$, $5$ và $7$. Với $p = 11$, ta có $k = 0$, $r = 11$ và $g = 1$.
:::

::: solution exr:fuch-level-two
Chỉ số của $\Gamma(2)$ trong $\operatorname{PSL}(2, \mathbb{Z})$ là cấp $6$ của $\operatorname{SL}_2(\mathbb{F}_2)$, vì $- I \equiv I \bmod 2$. Một ma trận trong $\Gamma(2)$ có $a$ và $d$ lẻ, nên vết của nó chẵn. Nếu nó là eliptic thì vết bằng $0$ và $d = - a$, nên $a^2 + bc = -1$. Nhưng $a^2 \equiv 1$ và $bc \equiv 0 \bmod 4$, mâu thuẫn. Vậy $\nu_2 = \nu_3 = 0$. Nhóm này chuẩn tắc, chứa $T^2$ và không chứa $T$. Vậy mọi điểm nhọn có bề rộng $2$, và có $\frac{6}{2} = 3$ điểm nhọn. Giống là $1 + \frac{6}{12} - \frac{3}{2} = 0$.

Vậy $X(2) \cong \mathbb{P}^1$ (@prop:unfm-list). Sau một phép biến đổi Möbius, các điểm nhọn là $0$, $1$ và $\infty$, và $H/\Gamma(2) \cong \mathbb{C} \setminus \{ 0, 1 \}$. Theo phần 2 của @thm:fuch-discrete, nhóm $\Gamma(2)$ tác động trên $H$ bằng một tác động phủ. Vậy $H \to H/\Gamma(2)$ là một ánh xạ phủ, và $H$ đơn liên. Chứng minh của @thm:unfm-picard dùng một ánh xạ như vậy.
:::

::: solution exr:fuch-compact-quotient
Như trong chứng minh của @thm:fuch-dirichlet, có một đĩa đóng $K$ trong $H$ mà các ảnh của nó phủ $H$. Giả sử có các $z_n \in H$ và $h_n \neq 1$ trong $\Gamma$ với $d(z_n, h_n z_n) \to 0$. Chọn $g_n$ với $k_n = g_n z_n \in K$, và đặt $f_n = g_n h_n g_n^{-1}$. Khi đó $d(k_n, f_n k_n) \to 0$. Vậy với $n$ lớn, điểm $f_n k_n$ nằm trong một đĩa đóng lớn hơn $K'$, và $f_n K' \cap K' \neq \varnothing$. Theo @thm:fuch-discrete, chỉ có hữu hạn $f_n$ xuất hiện. Với một dãy con, $f_n = f$ là hằng và $k_n \to k \in K$. Vậy $fk = k$ và $f \neq 1$, và $f$ là eliptic, các $h_n$ của dãy con cũng vậy.

1. Nếu $\Gamma$ chứa một phần tử parabolic, ta có thể giả sử nó là $h(z) = z \pm 1$. Đặt $z_n = in$ và $h_n = h$. Theo @eq:unfm-cosh, ta có $\cosh d(z_n, h z_n) = 1 + \frac{1}{2 n^2}$, nên các khoảng cách dần tới $0$. Vậy $h$ sẽ là eliptic, mâu thuẫn.
2. Nếu không có $\delta$ như vậy thì có các $z_n$ và $h_n$ như trên, và $\Gamma$ có một phần tử eliptic.
:::

::: solution exr:fuch-prove-dirichlet
Tập $D_p$ là giao của các tập $\{ d(z, p) \leq d(z, gp) \}$ với $gp \neq p$. Các tập này đóng và lồi theo @lem:fuch-bisector. Với $z \in H$, cho $gp$ là một điểm của quỹ đạo gần $z$ nhất. Điểm đó tồn tại, vì quỹ đạo không có điểm giới hạn trong $H$. Khi đó $g^{-1} z \in D_p$.

Với $g \in \Gamma_p$, ta có $g D_p = D_{gp} = D_p$. Cho $z$ là một điểm trong của $D_p$ cũng nằm trong $g D_p$ với $gp \neq p$. Khi đó $d(z, p) \leq d(z, gp)$ và $d(z, gp) \leq d(z, p)$. Vậy $z$ nằm trên đường trung trực của $p$ và $gp$, và có những điểm gần $z$ nằm gần $gp$ hơn. Chúng không thuộc $D_p$, mâu thuẫn.

Nhóm $\Gamma_p$ được sinh bởi một phép quay góc $\frac{2 \pi}{m}$. Cho $W$ là một hình quạt đóng có đỉnh $p$ và góc $\frac{2 \pi}{m}$. Khi đó $D_p \cap W$ là một miền cơ bản. Các ảnh của nó qua $\Gamma_p$ phủ $D_p$, nên mọi ảnh phủ $H$. Nếu một điểm trong của $D_p \cap W$ là một điểm trong của $g(D_p \cap W)$ thì $g \in \Gamma_p$, và phần trong của $W$ và $gW$ giao nhau, nên $g = 1$.
:::

::: solution exr:fuch-finite-index
1. Thương $H/\Gamma'$ compact, vì nó được phủ bởi ảnh của hữu hạn tập $h_i D$, trong đó $D$ là một miền cơ bản compact của $\Gamma$. Ký hiệu của nó là $(g')$. Theo @thm:fuch-area,
$$ 2g' - 2 = n \Big( 2h - 2 + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$
2. Theo phần 1 của @thm:fuch-quotient, ánh xạ $H \to H/\Gamma$ có chỉ số phân nhánh $m_i$ tại một điểm eliptic cấp $m_i$, còn $H \to H/\Gamma'$ có chỉ số $1$ ở mọi nơi. Vậy $\pi \colon H/\Gamma' \to H/\Gamma$ có chỉ số $m_i$ tại mỗi điểm nằm trên điểm eliptic thứ $i$. Bậc của nó là $n$, như trong chứng minh của @thm:fuch-genus-formula. Vậy $m_i$ chia hết $n$, và có $\frac{n}{m_i}$ điểm như vậy. @thm:brc-riemann-hurwitz cho
$$ 2g' - 2 = n (2h - 2) + \sum_{i=1}^r \frac{n}{m_i} (m_i - 1) , $$
cùng một số. Nếu $\Gamma'$ chuẩn tắc thì nhóm $\Gamma/\Gamma'$ cấp $n$ tác động trên $H/\Gamma'$, và đây là @eq:brc-quotient-rh.
:::

::: solution exr:fuch-prime-principal
Một phần tử eliptic của $\operatorname{PSL}(2, \mathbb{Z})$ có vết $0$ hoặc $\pm 1$. Một ma trận $M \equiv \pm I \bmod p$ có vết $\pm 2 \bmod p$. Vì $p \geq 5$ không chia hết số nào trong $1, 2, 3$, các vết này không trùng nhau, và $\nu_2 = \nu_3 = 0$. Nhóm này chuẩn tắc và chứa $T^h$ đúng khi $p \mid h$. Vậy mọi điểm nhọn có bề rộng $p$, và $\nu_\infty = \frac{\mu}{p} = \frac{p^2 - 1}{2}$ với $\mu = \frac{p (p^2 - 1)}{2}$ từ @ex:fuch-modular-groups. Vậy
$$ g = 1 + \frac{p (p^2 - 1)}{24} - \frac{p^2 - 1}{4} = 1 + \frac{(p^2 - 1)(p - 6)}{24} . $$
Giống bằng $0$ với $p = 5$, bằng $3$ với $p = 7$ và bằng $26$ với $p = 11$.
:::

::: solution exr:fuch-second-area
1. Ký hiệu là $(g; m_1, \dots, m_r)$ với $m_1 \leq \dots \leq m_r$. Đặt $a = \frac{A}{2 \pi} = 2g - 2 + \sum (1 - \frac{1}{m_i}) > 0$. Nếu $g \geq 1$ hoặc $r \geq 5$ thì $a \geq \frac{1}{2}$. Cho $g = 0$. Nếu $r = 4$ thì các $m_i$ không đều bằng $2$, nên $a \geq - 2 + \frac{3}{2} + \frac{2}{3} = \frac{1}{6}$. Với $r \leq 2$, không có ký hiệu nào. Cho $r = 3$. Nếu $m_1 \geq 3$ thì chúng không đều bằng $3$, nên $a \geq 1 - \frac{2}{3} - \frac{1}{4} = \frac{1}{12}$. Nếu $m_1 = m_2 = 2$ thì số đó là $- \frac{1}{m_3} < 0$, nên trường hợp này không xảy ra. Nếu $m_1 = 2$ và $m_2 \geq 5$ thì $a \geq 1 - \frac{1}{2} - \frac{2}{5} = \frac{1}{10}$. Nếu $m_1 = 2$ và $m_2 = 4$ thì $m_3 \geq 5$ và $a \geq \frac{1}{4} - \frac{1}{5} = \frac{1}{20}$. Nếu $m_1 = 2$ và $m_2 = 3$ thì $a = \frac{1}{6} - \frac{1}{m_3}$ và $m_3 \geq 7$. Số này bằng $\frac{1}{42}$ với $7$, bằng $\frac{1}{24}$ với $8$, và ít nhất là $\frac{1}{18}$ với $m_3 \geq 9$. Vậy các giá trị nhỏ nhất là $\frac{1}{42}$ và $\frac{1}{24}$, tức là các diện tích $\frac{\pi}{21}$ và $\frac{\pi}{12}$, chỉ với $(0; 2, 3, 7)$ và $(0; 2, 3, 8)$. Cả hai đều xuất hiện theo @prop:fuch-triangle-groups.
2. Trong chứng minh của @prop:fuch-hurwitz-area, ta có $\operatorname{Aut}(X) = N/\Gamma$, trong đó $H/N$ compact. Theo @thm:fuch-area, diện tích của $N$ là $\frac{4 \pi (g - 1)}{|\operatorname{Aut}(X)|} < \frac{4 \pi (g - 1)}{48 (g - 1)} = \frac{\pi}{12}$. Vậy nó bằng $\frac{\pi}{21}$, và $|\operatorname{Aut}(X)| = 84 (g - 1)$.
:::

::: solution exr:fuch-klein-modular
1. Vì $\Gamma(7)$ chuẩn tắc, mỗi phần tử của $\operatorname{PSL}(2, \mathbb{Z})$ hoán vị các quỹ đạo của $\Gamma(7)$, và điều này là chỉnh hình trong các bản đồ. Vậy $G$ tác động trên $X = X(7)$. Tác động không tầm thường, vì $X(7) \to X(1)$ có bậc $168$. Vì $G$ là nhóm đơn, chỉ có $1$ tác động như ánh xạ đồng nhất. Giả sử $X$ siêu eliptic, với một hàm $f$ bậc $2$, và cho $J \neq 1$ là tự đẳng cấu hoán đổi hai điểm của mỗi thớ của $f$. Với $h \in \operatorname{Aut}(X)$, hàm $f \circ h$ là ảnh của $f$ qua một phép biến đổi Möbius theo @prop:acrv-hyperelliptic-canonical. Vậy $h$ hoán vị các thớ của $f$ và giao hoán với $J$. Nếu $J \in G$ thì $G$ có tâm $\neq 1$ và không phải là nhóm đơn. Nếu $J \notin G$ thì $G$ và $J$ sinh ra một nhóm cấp $336$. Số này lớn hơn $84 \cdot 2 = 168$. Cả hai trường hợp đều không thể xảy ra. Vậy $X$ không siêu eliptic. Nhóm tác động trên không gian $\Omega(X)$ có số chiều $3$, và do đó tác động trên các tọa độ của ánh xạ chính tắc.
2. Ta có
$$ B A B^{-1} = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 5 & 0 \\ 0 & 3 \end{pmatrix} = \begin{pmatrix} 15 & 9 \\ 0 & 15 \end{pmatrix} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = A^2 . $$
Điều tương tự đúng với các ánh xạ tuyến tính. Ngoài ra $A^7 = 1$, và $3^3 = 27 = -1$, nên $B^3 = 1$ trong $G$. Vì $A \neq 1$ như một ánh xạ tuyến tính và $A^7 = 1$, nó chéo hóa được với một trị riêng $\zeta \neq 1$, $\zeta^7 = 1$. Cho $x$ là một vectơ riêng, $y = Bx$ và $z = By$, nên $Bz = x$. Từ $A^2 B x = B A x = \zeta B x$, ta được $A y = \zeta^4 y$, vì $A$ là một lũy thừa của $A^2$, cụ thể $A = (A^2)^4$. Tương tự, $A z = \zeta^{16} z = \zeta^2 z$. Ba trị riêng khác nhau, nên $x, y, z$ là một cơ sở.
3. Với $h \in G$, dạng $F \circ h$ cũng triệt tiêu trên $X$, nên $F \circ h = \chi(h) F$ với một đồng cấu $\chi \colon G \to \mathbb{C}^*$. Vì $G$ là nhóm đơn và không abel, ta có $\chi = 1$. Vậy $F$ bất biến dưới $A$ và $B$. Ánh xạ $A$ nhân $x^a y^b z^c$ với $\zeta^{a + 4b + 2c}$. Có $15$ đơn thức bậc $4$, tạo thành năm quỹ đạo dưới $B$. Với các đại diện $x^4$, $x^3 y$, $x^3 z$, $x^2 y^2$, $x^2 y z$, số mũ là $4$, $7$, $5$, $10$, $8$, và $B$ nhân nó với một phần tử khả nghịch modulo $7$. Vậy chỉ có $x^3 y$, $y^3 z$, $z^3 x$ bất biến dưới $A$. Do tính bất biến dưới $B$, chúng có cùng hệ số. Vậy $F = c \, (x^3 y + y^3 z + z^3 x)$, và $X(7)$ là đường bậc bốn Klein.
:::

::: solution exr:fuch-pants
1. Cho đường trắc địa là trục ảo và đoạn đi từ $i$ tới $e^t i$. Đường vuông góc tại $i$ là đường tròn đơn vị. Đường trắc địa $L$ trực giao với nó tại điểm cách $i$ một khoảng $a > 0$ về bên phải. Hai đường vuông góc khác nhau của một đường trắc địa không cắt nhau, vì một tam giác có hai góc vuông không có diện tích dương. Vậy $L$ không cắt trục. Phép nghịch đảo $z \mapsto 1/\bar{z}$ biến $L$ thành chính nó, nên $L$ có các đầu mút $e^{-r}$ và $e^r$ với một $r > 0$ nào đó. Tương tự, $M$ có các đầu mút $e^{t - r'}$ và $e^{t + r'}$. Cho $t > t_0 = r + r'$. Ánh xạ $w(z) = \frac{z - e^r}{z - e^{-r}}$ đưa $L$ tới trục ảo và $M$ tới một nửa đường tròn có các đầu mút $0 < u < v$. Đường tròn $|w| = \sqrt{uv}$ trực giao với cả hai. Nó cắt $M$ tại một điểm có góc $\varphi$ với $\mathbb{R}$, trong đó $\cos \varphi = \frac{2 \sqrt{uv}}{u + v}$. Độ dài của đường vuông góc chung là
$$ \delta(t) = \int_\varphi^{\pi/2} \frac{d \theta}{\sin \theta} = \operatorname{artanh} \frac{2 \sqrt{uv}}{u + v} . $$
Nó liên tục theo $t$. Khi $t \to t_0$, ta có $u \to 0$, và $v$ có giới hạn dương, nên $\delta \to 0$. Khi $t \to \infty$, cả $u$ và $v$ đều dần tới $1$, nên $\delta \to \infty$. Vậy $\delta(t) = c$ với một $t$ nào đó.

   Đường vuông góc chung $N$ này không cắt hai đường vuông góc còn lại, vì mỗi đường đó trực giao với $L$ hoặc với $M$ giống như $N$, và khác với nó. Một đầu mút của $N$ nằm giữa các đầu mút của $M$. Vậy $N$ nằm ngoài đường tròn đơn vị, và tương tự nằm trong $|z| = e^t$. Do đó sáu đường trắc địa bao một lục giác có các góc vuông.
2. Lấy lục giác và ảnh đối xứng của nó, và dán chúng dọc theo ba cạnh không phải là $a, b, c$. Tại mỗi góc trong sáu góc, hai góc vuông tạo thành một góc bẹt. Vậy biên gồm ba đường trắc địa đóng với các độ dài $2a, 2b, 2c$. Dán hai chiếc quần như vậy dọc theo các đường cong có cùng độ dài. Quanh mỗi điểm, các mảnh tạo thành một đĩa của $H$: hai nửa đĩa tại một cạnh, hoặc bốn góc vuông, hoặc hai góc vuông và một nửa đĩa tại một góc. Các phép đổi của các bản đồ này là các phép đẳng cự của $H$ bảo toàn hướng, nên chúng chỉnh hình. Vậy kết quả $X$ là một mặt Riemann compact với một mêtric $m$, là $m_H$ trong các bản đồ. Ta dán không xoắn, để các góc gặp các góc. Có $6$ đỉnh, $12$ cạnh và $4$ mặt. Vậy $2 - 2g = -2$ và $g = 2$.

   Mêtric $m$ là mêtric hyperbolic $m_X = \lambda |dz|$ của $X$. Viết $m = e^u m_X$. Cả hai đều có độ cong $-1$, nên $\Delta u = \lambda^2 (e^{2u} - 1)$ theo @eq:unfm-curvature. Tại một điểm cực đại của $u$, ta có $\Delta u \leq 0$, nên ở đó $u \leq 0$, và tại một điểm cực tiểu thì $u \geq 0$. Vậy $u = 0$.
3. Cho $X = H/\Gamma$. Một đường trắc địa đóng có độ dài $l$ của $X$ nâng lên thành một đường trắc địa của $H$. Trên đường đó, một $g \in \Gamma$ nào đó tác động như một phép tịnh tiến một đoạn $l$. Vậy $g$ liên hợp với $z \mapsto e^l z$, và $|\operatorname{tr} g| = 2 \cosh \frac{l}{2}$. Vì $\Gamma$ đếm được, chỉ có đếm được độ dài xuất hiện trên $X$. Các mặt song chỉnh hình có cùng các độ dài, theo @thm:unfm-quotients. Nếu chỉ có đếm được mặt có giống $2$ sai khác ánh xạ song chỉnh hình thì chỉ có đếm được độ dài xuất hiện trên tất cả các mặt đó. Nhưng theo phần 2, mỗi số $2a > 0$ đều xuất hiện.
:::

::: solution exr:fuch-compute
1. Giống bằng $0$ với $N = 1$ tới $10$, $12$, $13$, $16$, $18$, $25$. Giống bằng $1$ với $11$, $14$, $15$, $17$, $19$, $20$, $21$, $24$, $27$, $32$, $36$, $49$. Giống bằng $2$ với $22$, $23$, $26$, $28$, $29$, $31$, $37$, $50$. Giống bằng $3$ với $30$, $33$, $34$, $35$, $39$, $40$, $41$, $43$, $45$, $48$. Giống bằng $4$ với $38$, $44$, $47$, và bằng $5$ với $42$, $46$.
2. Phép kiểm thử `TestGenusFormulas` của gói thực hiện phép so sánh này với $N \leq 100$, và mọi số đều khớp. Chẳng hạn, $N = 50 = 2 \cdot 25$ cho $\mu = 50 \cdot \frac{3}{2} \cdot \frac{6}{5} = 90$. Các nghiệm của $x^2 = -1$ là $7$ và $43$, nên $\nu_2 = 2$. Modulo $2$, phương trình $x^2 - x + 1 = 0$ không có nghiệm, nên $\nu_3 = 0$. Các ước $1, 2, 5, 10, 25, 50$ cho $\nu_\infty = 1 + 1 + 4 + 4 + 1 + 1 = 12$. Giống là $1 + \frac{90}{12} - \frac{2}{4} - 6 = 2$.
:::

::: solution exr:fuch-lean
Nếu $|x| \leq \frac{1}{2}$ và $x^2 + y^2 \geq 1$ thì $y^2 \geq 1 - x^2 \geq \frac{3}{4}$. Hai điều kiện này là hai phần của `ModularGroup.fd`.

```lean
import Mathlib.NumberTheory.Modular

open scoped MatrixGroups
open UpperHalfPlane

example (z : ℍ) : ∃ g : SL(2, ℤ), g • z ∈ ModularGroup.fd := by
  exact ModularGroup.exists_smul_mem_fd z

example (z : ℍ) (hz : z ∈ ModularGroup.fd) : 3 / 4 ≤ z.im ^ 2 := by
  have h1 : 1 ≤ Complex.normSq (z : ℂ) := hz.1
  have h2 : |z.re| ≤ 1 / 2 := hz.2
  have h3 := abs_le.mp h2
  rw [Complex.normSq_apply] at h1
  simp only [UpperHalfPlane.coe_re, UpperHalfPlane.coe_im] at h1
  nlinarith [h3.1, h3.2]
```
:::
