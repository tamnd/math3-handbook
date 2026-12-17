---
title: Lời giải
source: content/G2-classical-geometry/09-projective-maps/solutions.md
source_hash: "116bdb40"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pmap-transformations
1. $[2 : 3 : 1] \mapsto [2 : 3 : 3]$, tức là điểm $(2/3, 1)$ của bản đồ.
2. Có, vì $2I$ là một bội của $I$. Cũng có, vì $\operatorname{diag}(-1, -1, 1) = -\operatorname{diag}(1, 1, -1)$.
3. $27 \cdot 26 \cdot 8 = 5616$.
:::

::: answer chk:pmap-frames
1. Không. Ba điểm đầu nằm trên đường thẳng $z = 0$.
2. $\operatorname{diag}(1, 2, 3)$. Nó biến $e_1$, $e_2$, $e_3$ thành chính chúng và biến $(1, 1, 1)$ thành $(1, 2, 3)$.
3. Theo định nghĩa, một phép cộng tuyến biến mỗi đường thẳng thành một đường thẳng, nên $f(\ell_\infty)$ là một đường thẳng.
:::

::: answer chk:pmap-cross-ratio
1. $(0, \infty; 1, 3) = (1 - 0)/(3 - 0) = 1/3$, và $(1, 2; 3, 4) = (2 \cdot 2)/(1 \cdot 3) = 4/3$.
2. $(A, C; B, D) = 1 - 3 = -2$ và $(B, A; C, D) = 1/3$.
3. $\infty$, theo @ex:pmap-midpoint, vì $0$ là trung điểm của $1$ và $-1$.
:::

::: answer chk:pmap-perspectivities
1. Có, khi $\ell \ne m$. Đây là @exr:pmap-perspectivity-fixed.
2. $x \mapsto 1/(1 - x)$.
3. Đúng một. Theo @thm:pmap-three-points, có một ánh xạ xạ ảnh với $A \mapsto A$, $B \mapsto B$, $C \mapsto D$. Nó đưa $D$ đến điểm $D'$ với $(A, B; D, D') = (A, B; C, D) = -1$. Vì ta cũng có $(A, B; D, C) = 1/(-1) = -1$, nên $D' = C$.
:::

::: answer chk:pmap-conics
1. $xz - y^2$ có ma trận với các hàng $(0, 0, \tfrac12)$, $(0, -1, 0)$, $(\tfrac12, 0, 0)$, và định thức của nó là $\tfrac14$.
2. Không. Ma trận $I$ khả nghịch, nhưng $x^2 + y^2 + z^2 > 0$ với $(x, y, z) \ne 0$, nên tập này rỗng.
3. Sáu điểm: $[0 : 1 : 1]$, $[0 : 4 : 1]$, $[1 : 0 : 1]$, $[4 : 0 : 1]$, $[1 : 2 : 0]$ và $[1 : 3 : 0]$.
:::

::: answer chk:pmap-pascal
1. Đường thẳng $3y = 1$, tức là $y = 1/3$.
2. Với $xz - y^2$, $Sp = (p_3/2, -p_2, p_1/2)$. Đây là một bội của $(0, 0, 1)$ chỉ khi $P = [1 : 0 : 0]$, điểm ở vô cực của parabol $x = y^2$.
3. Cônic có $6$ điểm, nên có $6! = 720$ hình lục giác có thứ tự.
:::

::: answer chk:pmap-compute
1. Ở đây $d = 2$ và $a = b = c = 1$, nên ma trận có các cột $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$. Nó biến $(1, 1, 1)$ thành $(2, 2, 2)$, tức là điểm $[1 : 1 : 1]$.
2. Các điểm là $0$, $\infty$, $1$, $3$, nên tỉ số kép là $(1 - 0)/(3 - 0) = 1/3$, tức là $5$ trong $\mathbb{F}_7$.
3. Cônic trên $\mathbb{F}_3$ chỉ có $4$ điểm. Trên $\mathbb{F}_5$ nó có $6$ điểm, và phép kiểm thử sẽ kiểm tra $720$ hình lục giác.
:::

## Bài tập

::: solution exr:pmap-cross-ratio-example
Với $C = \infty$, bỏ đi các thừa số chứa $c$: $(0, 1; \infty, 2) = (2 - 1)/(2 - 0) = 1/2$. Phương trình $(D - 1)/D = -1$ cho $D = 1/2$, trung điểm của $0$ và $1$.
:::

::: solution exr:pmap-diagonal
Một điểm bất động là lớp của một vectơ riêng. Các trị riêng $1$, $2$, $3$ phân biệt, nên các điểm bất động là $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[0 : 0 : 1]$. Một ánh xạ $[A]$ đưa đường thẳng $[l]$ đến $[A^{-\mathsf T} l]$, và $A^{-\mathsf T} = \operatorname{diag}(1, \tfrac12, \tfrac13)$. Vậy các đường thẳng bất động là $x = 0$, $y = 0$ và $z = 0$, các cạnh của tam giác tạo bởi các điểm bất động.
:::

::: solution exr:pmap-polar-example
Với $S = \operatorname{diag}(1, 1, -1)$ và $p = (2, 0, 1)$, đường đối cực là $2x - 1 = 0$, tức là đường thẳng $x = 1/2$. Nó cắt đường tròn tại $T_{\pm} = (1/2, \pm\sqrt3/2)$. Tiếp tuyến tại $T_+$ là đường đối cực của $T_+$, tức là $x/2 + (\sqrt3/2)y = 1$. Điểm $(2, 0)$ thỏa mãn phương trình này, và $T_-$ cũng vậy.
:::

::: solution exr:pmap-six-values-example
Nếu hai trong sáu giá trị bằng nhau, thì việc áp dụng một trong sáu ánh xạ cho thấy $\lambda$ bằng một trong năm giá trị còn lại. Các phương trình là $\lambda = 1/\lambda$, $\lambda = 1 - \lambda$, $\lambda = \lambda/(\lambda - 1)$, $\lambda = 1/(1 - \lambda)$ và $\lambda = (\lambda - 1)/\lambda$. Với $\lambda \ne 0, 1$, chúng cho $\lambda = -1$, $\tfrac12$, $2$, và các nghiệm của $\lambda^2 - \lambda + 1 = 0$, tức là $(1 \pm i\sqrt3)/2$. Ba giá trị đầu là các giá trị điều hòa, và mỗi giá trị cho ba giá trị $-1$, $\tfrac12$, $2$. Hai nghiệm phức chỉ cho hai giá trị $\lambda$ và $\bar\lambda$. Các giá trị thực là $-1$, $\tfrac12$ và $2$.
:::

::: solution exr:pmap-fourth-harmonic
Các điểm $P$ và $R$ nằm ngoài $\ell$, và $Q$ và $S$ cũng nằm ngoài $\ell$, vì $PA$ và $RB$ cắt $\ell$ tại hai điểm khác nhau. Không có ba điểm nào trong $P$, $Q$, $R$, $S$ thẳng hàng: chẳng hạn, nếu $P$, $Q$, $R$ thẳng hàng, thì $R$ nằm trên $PQ = PA$ và trên $PC$, nên $R = P$. Các trường hợp khác tương tự. Bây giờ $PQ \cap RS = PA \cap RA = A$, $PS \cap QR = PB \cap RB = B$, $PR \cap \ell = C$ và $QS \cap \ell = D$. Vậy @prop:pmap-complete-quadrilateral cho $(A, B; C, D) = -1$. Tỉ số kép là một tọa độ trên $\ell$, nên $D$ là như nhau với mọi cách chọn.
:::

::: solution exr:pmap-three-fixed
Ba điểm là lớp của các vectơ riêng $u$, $v$, $w$, và $u$, $v$ độc lập với các trị riêng $\lambda$, $\mu$. Viết $w = \alpha u + \beta v$ với $\alpha, \beta \ne 0$. Khi đó $Aw = \alpha\lambda u + \beta\mu v = \nu w$ cho $\lambda = \nu = \mu$, nên $A = \lambda I$. Với $t = [t : 1]$ và $\infty = [1 : 0]$, một ánh xạ giữ cố định $\infty$ có ma trận với phần tử dưới bên trái bằng $0$, nên nó là $x \mapsto ax + b$ với $a \ne 0$. Nó giữ cố định $0$ khi $b = 0$: các ánh xạ $x \mapsto ax$. Nó không giữ cố định điểm hữu hạn nào khi $ax + b = x$ vô nghiệm, tức là $a = 1$ và $b \ne 0$: các phép tịnh tiến.
:::

::: solution exr:pmap-affine-types
Ánh xạ $[x : y : z] \mapsto [z : y : x]$ đưa đường tròn đến $z^2 + y^2 = x^2$, tức là $x^2 - y^2 = z^2$. Nó đưa đường thẳng $x = 0$ đến đường thẳng ở vô cực, và $x = 0$ cắt đường tròn tại $2$ điểm $(0, \pm 1)$. Ánh xạ $[x : y : z] \mapsto [z - x : y : z + x]$ đưa đường tròn đến $xz = y^2$, vì $(z - x)(z + x) = y^2$. Nó đưa đường thẳng $x + z = 0$ đến đường thẳng ở vô cực. Trong bản đồ, đường thẳng này là $x = -1$, tiếp tuyến tại $(-1, 0)$, và nó cắt đường tròn tại $1$ điểm.
:::

::: solution exr:pmap-pappus
Với $A = [0 : a_2 : a_3]$ mà $a_3 \ne 0$, lấy $A_\varepsilon = [\varepsilon a_2^2/a_3 : a_2 : a_3]$, và với $B = [b_1 : b_2 : 0]$ mà $b_1 \ne 0$, lấy $B_\varepsilon = [b_1 : b_2 : \varepsilon b_2^2/b_1]$. Làm tương tự với các điểm khác. Chúng nằm trên $xz = \varepsilon y^2$, mà ma trận có định thức $\varepsilon/4 \ne 0$, và với $\varepsilon$ nhỏ chúng phân biệt. Theo @thm:pmap-pascal, $\det(X_\varepsilon, Y_\varepsilon, Z_\varepsilon) = 0$, trong đó $X_\varepsilon = (A_\varepsilon \times B_\varepsilon) \times (D_\varepsilon \times E_\varepsilon)$, và tương tự. Các vectơ này là đa thức theo $\varepsilon$. Tại $\varepsilon = 0$, chúng là các vectơ của $X = AB \cap DE$, $Y$, $Z$, và các vectơ này khác không vì các cạnh đối nhau là các đường thẳng phân biệt. Vậy $\det(X, Y, Z) = 0$. Đây là @thm:rpp-pappus với $A_1, A_2, A_3 = A, C, E$ và $B_1, B_2, B_3 = D, F, B$, vì khi đó $X = C_{13}$, $Y = C_{23}$ và $Z = C_{12}$.
:::

::: solution exr:pmap-conjugation
Ánh xạ $\sigma$ giữ cố định bốn điểm của mục tiêu chuẩn, vì tọa độ của chúng là số thực. Nếu $\sigma$ là ánh xạ xạ ảnh, thì @thm:pmap-frame buộc nó là ánh xạ đồng nhất. Nhưng $\sigma([i : 0 : 1]) = [-i : 0 : 1]$, và đây là một điểm khác.
:::

::: solution exr:pmap-pgl-count
Mặt phẳng có $q^2 + q + 1$ điểm. Điểm thứ nhất là một điểm bất kỳ, điểm thứ hai là một điểm bất kỳ khác, điểm thứ ba là một điểm bất kỳ nằm ngoài đường thẳng của hai điểm đầu, và điều này để lại $q^2$ cách chọn. Điểm thứ tư phải tránh ba đường thẳng qua các cặp của ba điểm đầu. Các đường thẳng này phủ $3(q + 1) - 3 = 3q$ điểm, nên còn lại $(q - 1)^2$ điểm. Tích là $(q^2 + q + 1)(q^2 + q)\,q^2 (q - 1)^2 = q^3(q^3 - 1)(q^2 - 1)$. Với $\mathrm{GL}_3(\mathbb{F}_q)$, các cột lần lượt là một vectơ khác không bất kỳ, rồi một vectơ bất kỳ nằm ngoài bao tuyến tính của nó, rồi một vectơ bất kỳ nằm ngoài mặt phẳng của hai cột đầu: $(q^3 - 1)(q^3 - q)(q^3 - q^2)$. Hạt nhân của @prop:pmap-pgl-kernel gồm $q - 1$ ma trận vô hướng, và thương là $q^3(q^3 - 1)(q^2 - 1)$.
:::

::: solution exr:pmap-perspectivity-fixed
Chọn hai điểm phân biệt $A$, $B$ của $\ell$ khác $X_0$, và cho $A' = \varphi(A)$, $B' = \varphi(B)$. Các điểm này khác $X_0$, nên chúng nằm ngoài $\ell$. Các đường thẳng $AA'$ và $BB'$ phân biệt, vì đường thẳng qua $A$ và $B$ là $\ell$. Cho $O = AA' \cap BB'$. Khi đó $O$ không nằm trên $\ell$: nếu không thì $O = A$ và $O = B$. Tương tự, $O$ không nằm trên $m$. Phép phối cảnh $\pi$ từ $\ell$ đến $m$ với tâm $O$ cho $A \mapsto A'$, $B \mapsto B'$ và $X_0 \mapsto X_0$, giống như $\varphi$. Theo @thm:pmap-three-points, $\varphi = \pi$.
:::

::: solution exr:pmap-five-points
Gọi các điểm là $P$, $Q$, $A$, $B$, $C$. Các đường thẳng $PA$, $PB$, $PC$ phân biệt và khác $PQ$, và điều tương tự đúng tại $Q$. Một chùm là một đường thẳng của mặt phẳng đối ngẫu, nên theo @thm:pmap-three-points có một ánh xạ xạ ảnh $\varphi$ giữa các chùm với $PA \mapsto QA$, $PB \mapsto QB$ và $PC \mapsto QC$. Nếu $\varphi(PQ) = PQ$, thì đối ngẫu của @exr:pmap-perspectivity-fixed nói rằng các điểm $\ell \cap \varphi(\ell)$ nằm trên một đường thẳng. Khi đó $A$, $B$, $C$ thẳng hàng, điều này sai. Vậy @thm:pmap-steiner cho một cônic qua năm điểm. Cho $C'$ là một cônic bất kỳ qua các điểm đó. Theo phần đảo trong @thm:pmap-steiner, $C'$ đến từ một ánh xạ $\varphi'$. Với $X = A$, đường thẳng $\varphi'(PA)$ đi qua $A$ và $Q$, nên nó là $QA$. Điều tương tự đúng với $B$ và $C$. Vậy $\varphi' = \varphi$, và $C' = C$.
:::

::: solution exr:pmap-polar-ruler
Viết $A = [a]$, $B = [b]$ và $P = [a + tb]$ với $t \ne 0$. Khi đó $a^{\mathsf T} S b \ne 0$, vì nếu không thì $A$ nằm trên tiếp tuyến tại $B$. Một điểm $[a + sb]$ nằm trên đường đối cực của $P$ khi $(a + tb)^{\mathsf T} S (a + sb) = (s + t)\, a^{\mathsf T} S b = 0$, tức là $s = -t$. Trong cơ sở $a$, $b$, các điểm là $(1, 0)$, $(0, 1)$, $(1, t)$, $(1, -t)$, và tỉ số kép là $(-t \cdot 1)/(1 \cdot t) = -1$. Vậy đường đối cực cắt $AB$ tại điểm liên hợp điều hòa $H$ của $P$, và cắt $C'D'$ tại điểm liên hợp điều hòa $K$ của $P$.

Cho $E = AC' \cap BD'$ và $F = AD' \cap BC'$, và cho $H' = EF \cap AB$ và $K' = EF \cap C'D'$. Phép phối cảnh từ $E$ biến $A, B, P, H'$ trên $AB$ thành $C', D', P, K'$. Phép phối cảnh từ $F$ biến $C', D', P, K'$ thành $B, A, P, H'$. Vậy $x = (A, B; P, H')$ thỏa mãn $x = (B, A; P, H') = 1/x$. Điểm $P$ không nằm trên $EF$, vì ba điểm chéo của tứ đỉnh toàn phần $AC'BD'$ không thẳng hàng khi $1 + 1 \ne 0$, như chứng minh của @prop:pmap-complete-quadrilateral cho thấy. Vậy $x \ne 1$, và $x = -1$. Do đó $H' = H$, và tương tự $K' = K$. Đường thẳng $EF$ là $HK$, tức là đường đối cực của $P$.
:::

::: solution exr:pmap-rectify
Với tờ giấy, bước 1 cho $(a, b, c, d) = (2, -2, 2, 2)$, và với bức ảnh cho $(4, -4, 8, 8)$. Bước 4 cho một bội của
$$H = \begin{pmatrix} 2 & 2 & 0 \\ 0 & 4 & 0 \\ 0 & 1 & 1 \end{pmatrix}, \qquad (x, y) \mapsto \Big(\frac{2x + 2y}{y + 1}, \frac{4y}{y + 1}\Big).$$
Nghịch đảo là một bội của ma trận phụ hợp, $(u, v) \mapsto \big((2u - v)/(4 - v), v/(4 - v)\big)$. Tâm $(1, \tfrac12)$ đi đến $(2, \tfrac43)$. Đường chéo từ $(0, 0)$ đến $(3, 2)$ và đường chéo từ $(4, 0)$ đến $(1, 2)$ đều đi qua $(2, \tfrac43)$, tại $\tfrac23$ độ dài của chúng. Điểm $[x : y : 0]$ đi đến $[2x + 2y : 4y : y]$, nên đường chân trời là đường thẳng $v = 4$. Nó đi qua $(2, 4)$, nơi ảnh của các cạnh $x = 0$ và $x = 2$ cắt nhau.
:::

::: solution exr:pmap-pascal-hexagram
$720$ thứ tự chia thành các lớp gồm $12$ thứ tự, gồm $6$ phép quay vòng và các phép đảo ngược của chúng, nên có $60$ hình lục giác. Với sáu điểm ở vị trí tổng quát, chương trình của chúng tôi tìm thấy $45$ điểm nằm trên bốn đường thẳng và $80$ điểm nằm trên đúng ba đường thẳng. $45$ điểm đó là các giao điểm $AB \cap DE$ của hai dây cung không có đầu mút chung: mỗi điểm như vậy là giao điểm của hai cạnh đối nhau trong bốn hình lục giác. $80$ điểm chia thành hai họ, gồm $20$ và $60$ điểm, được tìm ra vào thế kỷ mười chín. Mọi giao điểm khác của hai đường thẳng Pascal chỉ nằm trên hai đường thẳng.
:::

::: solution exr:pmap-von-staudt
Vì $f(\infty) = \infty$ và $(x, y; m, \infty) = -1$ với trung điểm $m$, điểm $f(m)$ là trung điểm của $f(x)$ và $f(y)$. Với $y = 0$, điều này cho $f(x/2) = f(x)/2$, và khi đó $f(x + y) = 2f((x + y)/2) = f(x) + f(y)$. Vậy $f(-x) = -f(x)$. Với $x > 0$, $x \ne 1$, bộ bốn $(x, -x; 1, x^2)$ là hàng điểm điều hòa, và $(f(x), -f(x); 1, f(x^2))$ cũng vậy. Vì ta cũng có $(f(x), -f(x); 1, f(x)^2) = -1$, nên $f(x^2) = f(x)^2$. Vậy $f$ biến số chính phương thành số chính phương, và $f(y) - f(x) = f(y - x) \ge 0$ với $y > x$. Một ánh xạ cộng tính giữ nguyên thứ tự và giữ cố định $1$ thì giữ cố định mọi số hữu tỉ, và do đó giữ cố định mọi số thực.
:::

::: solution exr:pmap-poncelet-reciprocal
Cho $S = \operatorname{diag}(1, 1, -1)$, và cho $T$ là ma trận của $K$, với các hàng $(1, 0, -c)$, $(0, 1, 0)$, $(-c, 0, c^2 - r^2)$. Đường đối cực của $[p]$ là $[l]$ với $l = Sp$, nên $p = Sl$, và $[p] \in K$ nghĩa là $l^{\mathsf T} STS\, l = 0$. Vậy các đường đối cực tạo thành cônic $C_M$ của mặt phẳng đối ngẫu, với $M = STS$. Các hàng của nó là $(1, 0, c)$, $(0, 1, 0)$, $(c, 0, c^2 - r^2)$, và $\det M = -r^2$. Theo đoạn văn trước @thm:pmap-brianchon, các đường thẳng này là các tiếp tuyến của cônic $C_N$ với $N = M^{-1} = \operatorname{adj}(M)/\det M$. Khối trên bên trái của $\operatorname{adj}(M)$ là $\operatorname{diag}(c^2 - r^2, -r^2)$. Vậy $C_N$ cắt $z = 0$ tại nơi $(r^2 - c^2)x^2 + r^2 y^2 = 0$. Phương trình này có $0$, $1$ hay $2$ nghiệm $[x : y]$ khi $|c| < r$, $|c| = r$ hay $|c| > r$. Vậy $C_N$ là một đường elip, một parabol hay một đường hypebol.
:::
