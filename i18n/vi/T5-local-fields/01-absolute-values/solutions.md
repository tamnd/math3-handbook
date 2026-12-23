---
title: "Lời giải"
source: content/T5-local-fields/01-absolute-values/solutions.md
source_hash: "3b6827c2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:labs-opening
1. Các cấp là $1$ tại $0$, $-1$ tại $i$ và tại $-i$, và $\operatorname{ord}_\infty = 2 - 1 = 1$. Tổng là $1 - 1 - 1 + 1 = 0$.
2. Mọi cấp tại các điểm thực là $0$, và cấp tại vô cực là $2$. Vậy tổng là $2$. Còn thiếu chỗ của đa thức bất khả quy $t^2 + 1$. Cấp tại đó là $-1$, và nó được tính với trọng số $2$, tức là bậc của đa thức.
3. $x = \pm\frac83$. Một số hữu tỉ được xác định bởi các cấp của nó tại các số nguyên tố, nếu không kể dấu, nên có hai số.
:::

::: answer chk:labs-definition
1. Chẳng hạn $\lvert f \rvert = 2^{-n}$, trong đó $n$ là cấp của $f$ tại $t = 0$. Trường $\mathbb{F}_2(t)$ không đại số trên $\mathbb{F}_2$, vì $t$ siêu việt.
2. Có, vì $\lvert 2 \rvert > 1$. Theo phần 3 của @prop:labs-characteristic-p, $\lvert 2 \rvert = 2^s = \frac32$, nên $s = \log_2\frac32 = 0.58\dots$ và $\lvert 3 \rvert = 3^s = 1.90\dots$.
3. Một giá trị tuyệt đối Archimedes có $\lvert 3 \rvert = 3^s > 1$. Vậy giá trị này là phi Archimedes, và nó không tầm thường trên $\mathbb{Q}$. Theo @thm:padl-ostrowski, trên $\mathbb{Q}$ nó là một lũy thừa của $\lvert x \rvert_3$. Vậy $\lvert 2 \rvert = 1$, $\lvert 6 \rvert = \frac12$ và $\lvert \frac59 \rvert = 4$. Nếu $K$ có đặc số $p$ thì $\lvert 3 \rvert$ là $0$ hoặc $1$, nên trường hợp này không xảy ra.
:::

::: answer chk:labs-geometry
1. Hiệu $10 - 1 = 9$ có độ lớn $\frac19$, nên $D(1, \frac19) = D(10, \frac19)$. Đĩa này nằm trong $D(4, \frac13) = D(1, \frac13)$, vì $\lvert 4 - 1 \rvert_3 = \frac13$. Đĩa $D(5, \frac13)$ rời $D(4, \frac13)$, vì $\lvert 5 - 4 \rvert_3 = 1$, nên nó cũng rời đĩa nhỏ.
2. Năm. Ta chuyển một điểm về $0$. Khi đó mọi điểm nằm trong $\mathbb{Z}_5$, và khoảng cách $1$ có nghĩa là các lớp khác nhau modulo $5$. Các điểm $0, 1, 2, 3, 4$ đạt được cận này.
3. Hai độ lớn lớn nhất bằng nhau, nên $\lvert x_3 \rvert = 5$.
:::

::: answer chk:labs-valuation
1. Các định giá là $2$, $-2$ và $0$. Vậy $\frac95$ nằm trong $\mathfrak{m}_K$, $\frac59$ không nằm trong $\mathcal{O}_K$, và $\frac{10}{7}$ là phần tử khả nghịch của vành định giá. Vì $10 \equiv 1$ và $7 \equiv 1 \pmod 3$, lớp của nó là $1$.
2. Không. Nếu nó rời rạc thì cả hai số là lũy thừa của cùng một số, nên $2^m = 3^n$ với các số nguyên $m, n \geq 1$ nào đó. Điều này sai. Theo @prop:labs-value-group, nhóm giá trị trù mật.
3. Hai giá trị tuyệt đối tương đương, nên chúng có cùng vành định giá, gồm các phân số $\frac ab$ với $5 \nmid b$. Định giá đã chuẩn hóa là $v_5$ cho cả hai.
:::

::: answer chk:labs-approximation
1. Chẳng hạn $a = \frac{10}{21}$. Các độ lớn của nó là $3$, $\frac12$, $\frac15$ và $\frac{10}{21}$.
2. Có. Ta lấy $a_1 = \frac18$, $a_2 = 9$, $a_\infty = 100$ và $\varepsilon = 10^{-6}$ trong @thm:labs-weak-approximation. Khi đó $\lvert x - \frac18 \rvert_2 < 8 = \lvert \frac18 \rvert_2$, nên $\lvert x \rvert_2 = 8$ theo @eq:padl-isosceles. Tương tự, $\lvert x - 9 \rvert_3 < \frac19$ cho $\lvert x \rvert_3 = \frac19$.
3. Với $n = 1$, khi ta cần một phần tử có độ lớn lớn hơn $1$. Và trong @prop:padl-equivalent, mà ta dùng cho $n = 2$. Mệnh đề đó không đúng nếu giá trị tuyệt đối thứ nhất tầm thường và giá trị thứ hai thì không, vì khi đó phần 3 đúng còn phần 1 không đúng.
:::

::: answer chk:labs-rational-functions
1. $t^2 + 1 = (t + 1)^2$, và $t^3 + t^2 + 1$ bất khả quy. Các cấp là $2$ tại $t + 1$, $-1$ tại $t^3 + t^2 + 1$ và $3 - 2 = 1$ tại $\infty$. Với các bậc làm trọng số, tổng là $2 - 3 + 1 = 0$.
2. Bậc $1$: $t$, $t + 1$, $t + 2$ và $\infty$, vậy có bốn chỗ. Bậc $2$: có $9$ đa thức với hệ số cao nhất 1, và $6$ trong số đó là tích của hai đa thức bậc nhất. Vậy có ba đa thức bất khả quy: $t^2 + 1$, $t^2 + t + 2$ và $t^2 + 2t + 2$.
3. Bậc $1$ cho $t - a$ và cho $\infty$, với trường thặng dư $\mathbb{R}$. Bậc $2$ cho $t^2 + bt + c$ với $b^2 < 4c$, với trường thặng dư $\mathbb{C}$.
:::

::: answer chk:labs-gauss-norm
1. Các hạng tử có các độ lớn $\frac{r^3}{2}$, $r$ và $\frac14$. Với $r = \frac14$, chuẩn là $\frac14$, với $r = 1$ nó là $1$, và với $r = 4$ nó là $32$.
2. Với $r = \frac14$, khi $x$ và $4$ có cùng độ lớn, và với $r = \sqrt 2$, khi $\frac{r^3}{2} = r$.
3. Bất đẳng thức tam giác mạnh không đúng: độ lớn của một tổng có thể vượt quá độ lớn lớn nhất của các số hạng. Với $g = h = x + 1$, ta có $gh = x^2 + 2x + 1$ với hệ số lớn nhất là $2$, nhưng tích của các chuẩn là $1$.
:::

::: answer chk:labs-archimedean
1. Với $0 < s \leq 1$. Với $s > 1$, bất đẳng thức tam giác không đúng cho $1 + 1$, vì $2^s > 2$.
2. Chỉ tại $z = 3$, vì $f(z) = \lvert 9 - 3(z + \bar z) + z\bar z \rvert = \lvert 3 - z \rvert^2$.
3. Trường $\mathbb{Q}(i)$ không đầy đủ. Bổ sung đầy đủ của nó là $\mathbb{C}$.
:::

::: answer chk:labs-computing
1. Cho $e \equiv c \pmod M$. Khi đó $\frac le \equiv nc^{-1} \pmod M$, và lớp này khác lớp của $n$ nếu $c \not\equiv 1$ và $n$ nguyên tố cùng nhau với $M$. Có thể sửa bằng cách lấy $l \equiv nc \pmod M$.
2. Ta có $d = 1$, $M = 3$, $n = 1$ và $\varepsilon = \frac12$. Vậy $j = 1$ và $e = 4$. Số $l \equiv 1 \pmod 3$ gần $40$ nhất là $40$. Kết quả là $x = \frac{40}{4} = 10$, và $10 - 1 = 9$ có độ lớn $\frac19 \leq \frac13$.
3. Nếu $q$ là ước của phần còn lại và $q$ là tích của các đa thức bậc nhỏ hơn thì một nhân tử như vậy cũng là ước của phần còn lại. Nhưng mọi nhân tử bậc nhỏ hơn đã được tách ra trước đó.
:::

## Bài tập

::: solution exr:labs-orders
Ta có $\frac{t^3 + 1}{t^2 + t} = \frac{(t + 1)(t^2 - t + 1)}{t(t + 1)} = \frac{t^2 - t + 1}{t}$. Vậy $\operatorname{ord}_t = -1$, và $\operatorname{ord}_\infty = 1 - 2 = -1$ trong cả ba trường hợp.

Trên $\mathbb{Q}$, đa thức $t^2 - t + 1$ không có nghiệm, và trên $\mathbb{F}_2$ nó là $t^2 + t + 1$. Trong cả hai trường hợp, nó bất khả quy, cấp tại đó là $1$, và tổng là $2 - 1 - 1 = 0$. Trên $\mathbb{F}_3$, nó là $t^2 + 2t + 1 = (t + 1)^2$. Vậy cấp tại $t + 1$ là $2$, và tổng lại là $2 - 1 - 1 = 0$. Mọi cấp khác là $0$.
:::

::: solution exr:labs-sizes
$\lvert x \rvert_\infty = \frac{12}{35}$, $\lvert x \rvert_2 = \frac14$, $\lvert x \rvert_3 = \frac13$, $\lvert x \rvert_5 = 5$, $\lvert x \rvert_7 = 7$, và mọi độ lớn khác là $1$. Cho $y$ có cùng các độ lớn tại $\infty$ và tại mọi số nguyên tố trừ $5$. Theo công thức tích, nó cũng có cùng độ lớn tại $5$. Vậy $\frac yx$ có độ lớn $1$ tại mọi số nguyên tố, và $y = \pm\frac{12}{35}$.
:::

::: solution exr:labs-triples
1. Không. Hai cạnh dài nhất phải bằng nhau.
2. Có, chẳng hạn $0$, $25$ và $\frac15$. Các hiệu là $25$ với độ lớn $\frac{1}{25}$, và $\frac15$ và $\frac15 - 25$ với độ lớn $5$.
3. Không. Mọi khoảng cách trong $\mathbb{Q}_5$ là lũy thừa của $5$.
:::

::: solution exr:labs-gauss-three
Các hạng tử có các độ lớn $\frac{r^2}{9}$, $\frac r3$ và $1$. Các chuẩn là $1$ với $r = 1$, $1$ với $r = 3$ và $9$ với $r = 9$. Tại $r = 3$, cả ba hạng tử có độ lớn $1$. Với $r < 3$, hạng tử $1$ lớn hơn các hạng tử khác, và với $r > 3$ thì hạng tử $9x^2$ lớn hơn. Vậy một nghiệm có độ lớn $3$.
:::

::: solution exr:labs-restriction
Nếu hạn chế lên $\mathbb{Q}$ không tầm thường thì theo @thm:padl-ostrowski, nó là một lũy thừa của $\lvert x \rvert_\infty$ hoặc của $\lvert x \rvert_p$. Khả năng thứ nhất không xảy ra, vì $\lvert 2 \rvert \leq 1$. Gọi $k$ là trường thặng dư. Nếu hạn chế là tầm thường thì mọi số nguyên khác không có độ lớn $1$ và khác $0$ trong $k$. Vậy $k$ có đặc số $0$. Nếu nó là một lũy thừa của $\lvert x \rvert_p$ thì $\lvert p \rvert < 1$, nên $p = 0$ trong $k$, và $k$ có đặc số $p$.
:::

::: solution exr:labs-no-boundary
Theo @prop:labs-discs, mọi đĩa $A$ đều vừa mở vừa đóng. Biên là bao đóng của $A$ trừ phần trong của $A$. Cả hai đều là $A$, nên biên rỗng.

Đường tròn là $D(0, 1)$ trừ $D^{-}(0, 1)$. Nó là giao của một tập vừa mở vừa đóng với phần bù của một tập như vậy, nên nó vừa mở vừa đóng. Nó không phải là một đĩa. Nó chứa $1$ và $2$, hai điểm có khoảng cách $1$. Một đĩa chứa cả hai có tâm $1$ và chứa mọi điểm cách tâm này một khoảng bằng $1$, nên nó chứa $0$. Nhưng $0$ không nằm trên đường tròn.
:::

::: solution exr:labs-algebraic-trivial
Độ lớn của các số nguyên không vượt quá $1$, nên trong cả hai trường hợp giá trị tuyệt đối là phi Archimedes. Mỗi $f \in k(t)$ có dạng $f = g + ht$ với $g, h \in k(t^2)$. Vì $\lvert t \rvert^2 = \lvert t^2 \rvert = 1$, ta được $\lvert f \rvert \leq 1$. Với $f \neq 0$, điều này cũng đúng cho $f^{-1}$, nên $\lvert f \rvert = 1$.

Trong trường hợp tổng quát, giả sử $x \in L$ có $\lvert x \rvert > 1$. Có một phương trình $x^n + a_{n - 1}x^{n - 1} + \dots + a_0 = 0$ với $a_i \in K$. Hạng tử thứ nhất có độ lớn $\lvert x \rvert^n$, và các hạng tử khác có độ lớn không vượt quá $\lvert x \rvert^i$ với $i < n$. Vậy có đúng một hạng tử lớn nhất, và tổng không thể bằng $0$. Do đó $\lvert x \rvert \leq 1$ với mọi $x \in L$. Với $x \neq 0$, điều này cũng đúng cho $x^{-1}$.
:::

::: solution exr:labs-switch
1. Với $\lvert x \rvert < 1$, ta có $x^n \to 0$, nên giới hạn là $1$. Với $\lvert x \rvert > 1$, độ lớn của $1 + x^n$ tiến tới vô cực, nên giới hạn là $0$.
2. $\frac{1}{1 + x^n} - 1 = -\frac{x^n}{1 + x^n}$. Vì $\lvert x^n \rvert < 1$, mẫu số có độ lớn $1$. Vậy khoảng cách là $\lvert x \rvert^n$.
3. Các lũy thừa của $2$ modulo $5$ là $1, 2, 4, 3$ và cứ lặp lại như vậy. Với $n \equiv 2 \pmod 4$, số $1 + 2^n$ chia hết cho $5$, nên nghịch đảo của nó có độ lớn ít nhất là $5$. Với mọi $n$ khác, nghịch đảo có độ lớn $1$. Khoảng cách giữa một số hạng loại thứ nhất và một số hạng loại thứ hai ít nhất là $5$. Vậy đây không phải là một dãy Cauchy.
:::

::: solution exr:labs-by-hand
Ta có $M = 20$ và lớp $11$, vì $11 \equiv 3 \pmod 4$ và $11 \equiv 1 \pmod 5$. Với $e = 201 = 1 + 10 \cdot 20$, hai phân số liên tiếp dạng $\frac{l}{201}$ với $l \equiv 11 \pmod{20}$ cách nhau một khoảng nhỏ hơn $0.1$. Ta cần $l$ gần $201 \cdot 1.4142 = 284.3$, nên $l = 291$. Kết quả là $x = \frac{291}{201} = \frac{97}{67} = 1.4477\dots$ với sai số $0.034$.

Kiểm tra: $97 - 3 \cdot 67 = -104 = -8 \cdot 13$, và $97 - 67 = 30 = 5 \cdot 6$.
:::

::: solution exr:labs-no-pole
Cho $f \neq 0$ và $f = \frac gh$ với $g$ và $h$ nguyên tố cùng nhau. Một nhân tử bất khả quy $P$ của $h$ cho $\operatorname{ord}_P(f) < 0$. Vậy $h$ là hằng số và $f$ là một đa thức. Khi đó $\operatorname{ord}_\infty(f) = -\deg f \geq 0$, nên $\deg f = 0$ và $f \in k$.

Một số hữu tỉ với $\lvert x \rvert_p \leq 1$ với mọi $p$ là một số nguyên. Nếu thêm $\lvert x \rvert_\infty \leq 1$ thì số đó là $0$, $1$ hoặc $-1$.
:::

::: solution exr:labs-all-values
Cho $k$ là một trường, và gọi $A$ là tập các tổng hữu hạn $f = \sum_\gamma a_\gamma t^\gamma$ với các số thực $\gamma \geq 0$ và $a_\gamma \in k$. Với $t^\gamma t^\delta = t^{\gamma + \delta}$, đây là một vành giao hoán. Với $f \neq 0$, gọi $v(f)$ là số $\gamma$ nhỏ nhất có $a_\gamma \neq 0$.

Cho $f$ và $g$ khác không với các hạng tử thấp nhất $at^\gamma$ và $bt^\delta$. Mọi tích khác của các hạng tử trong $fg$ có số mũ lớn hơn, nên hạng tử thấp nhất của $fg$ là $abt^{\gamma + \delta} \neq 0$. Vậy $A$ là một miền nguyên và $v(fg) = v(f) + v(g)$. Quy tắc $v(f + g) \geq \min(v(f), v(g))$ có thể đọc ra từ các số mũ.

Gọi $K$ là trường các thương, và đặt $v(\frac fg) = v(f) - v(g)$. Theo quy tắc cho tích, định nghĩa này là đúng đắn. Với hai phân thức có cùng một mẫu số, quy tắc cho tổng suy ra từ quy tắc trong $A$. Vậy $\lvert x \rvert = e^{-v(x)}$ là một giá trị tuyệt đối phi Archimedes trên $K$. Các phần tử $t^\gamma$ và $t^{-\gamma}$ có các độ lớn $e^{-\gamma}$ và $e^{\gamma}$, nên mọi số thực dương đều xuất hiện.
:::

::: solution exr:labs-free-radius
Cho $a_ix^i$ và $a_jx^j$ là các hạng tử khác không với $i < j$. Nếu độ lớn của chúng ứng với $r$ bằng nhau thì $r^{j - i} = \lvert \frac{a_i}{a_j} \rvert$, trái với giả thiết. Vậy trong mỗi đa thức $g \neq 0$ có đúng một hạng tử lớn nhất, và $g = ax^i(1 + u)$ với $a \in K^\times$ và $u \in K(x)$, $\lVert u \rVert_r < 1$.

Cho $f \in K(x)$ với $\lVert f \rVert_r = 1$. Khi đó $f = cx^n\frac{1 + u}{1 + u'}$ với $c \in K^\times$, $n \in \mathbb{Z}$, $\lVert u \rVert_r < 1$ và $\lVert u' \rVert_r < 1$. Vậy $\lvert c \rvert r^n = 1$, và giả thiết cho $n = 0$ và $\lvert c \rvert = 1$. Bây giờ
$$ f - c = c\,\frac{u - u'}{1 + u'} $$
có chuẩn nhỏ hơn $1$. Vậy lớp của $f$ là lớp của $c$, và trường thặng dư là $k$.

Với $r = 1$, trường thặng dư lớn lên từ $k$ thành $k(\bar x)$, và nhóm giá trị giữ nguyên. Ở đây trường thặng dư giữ nguyên. Nhóm giá trị lớn lên, vì bây giờ nó chứa $r$ và mọi lũy thừa của $r$.
:::

::: solution exr:labs-exponents
1. Ta lấy $x = p$ với một số nguyên tố $p$. Chỉ các chỗ $p$ và $\infty$ có độ lớn khác $1$, và $p^{-s_p}p^{s_\infty} = 1$. Vậy $s_p = s_\infty$ với mỗi $p$.
2. Cho $w \in S$. Chỗ $w$ không tầm thường, nên có $a \in K$ với $\lvert a \rvert_w > 1$. Theo @thm:labs-weak-approximation, có một dãy $(x_n)$ trong $K$ hội tụ tới $a$ tại $w$ và tới $1$ tại các chỗ khác của $S$. Các độ lớn cũng hội tụ, vì $\bigl\lvert \lvert x \rvert_v - \lvert y \rvert_v \bigr\rvert_\infty \leq \lvert x - y \rvert_v$. Vậy tích ứng với $x_n$ hội tụ tới $\lvert a \rvert_w^{s_w}$. Số này khác $1$, vì $s_w \neq 0$. Do đó khi $n$ đủ lớn, tích ứng với $x_n$ khác $1$.
:::

::: solution exr:labs-sqrt-two
Theo @cor:labs-archimedean-embedding, chúng là $\lvert \sigma(x) \rvert_\infty^s$ với một phép nhúng $\sigma \colon \mathbb{Q}(\sqrt 2) \to \mathbb{C}$ và $0 < s \leq 1$. Có hai phép nhúng, $\sqrt 2 \mapsto \sqrt 2$ và $\sqrt 2 \mapsto -\sqrt 2$. Mọi hàm này đều là giá trị tuyệt đối. Hai phép nhúng cho hai chỗ khác nhau, vì $1 + \sqrt 2$ có độ lớn lớn hơn $1$ theo phép nhúng thứ nhất và nhỏ hơn $1$ theo phép nhúng thứ hai. Vậy có hai chỗ Archimedes.

Ta cần $a + b\sqrt 2 \approx 1$ và $a - b\sqrt 2 \approx 0$, nên $a = \frac12$ và $b \approx \frac{1}{2\sqrt 2} = 0.3535\dots$. Với $b = \frac{6}{17} = 0.3529\dots$, hai giá trị là $0.99913\dots$ và $0.00086\dots$.
:::

::: solution exr:labs-s-units
Gọi $P_1, \dots, P_n$ là các đa thức bất khả quy có hệ số cao nhất 1 trong $S$. Một hàm $f \in U_S$ không có nhân tử bất khả quy nào khác, nên $f = cP_1^{e_1} \cdots P_n^{e_n}$ với $c \in k^\times$ và $e_i \in \mathbb{Z}$. Ánh xạ $f \mapsto (e_1, \dots, e_n)$ là một đồng cấu $U_S \to \mathbb{Z}^n$ với hạt nhân $k^\times$. Vậy $U_S/k^\times$ là một nhóm con của $\mathbb{Z}^n$, và một nhóm con như vậy là tự do và hữu hạn sinh.

Nếu $\infty \in S$ thì mọi vectơ trong $\mathbb{Z}^n$ đều xuất hiện, và hạng là $n = \lvert S \rvert - 1$. Nếu $\infty \notin S$ thì $n = \lvert S \rvert$, và ta còn cần $\operatorname{ord}_\infty(f) = 0$. Theo công thức tích, đây là $e_1\deg P_1 + \dots + e_n\deg P_n = 0$. Các nghiệm tạo thành hạt nhân của một ánh xạ khác không $\mathbb{Z}^n \to \mathbb{Z}$, nên hạng là $n - 1$. Trong cả hai trường hợp, hạng là $\lvert S \rvert - 1$.
:::

::: solution exr:labs-rank-two
1. Cho $w(f) = (a, b)$ và $w(g) = (a', b')$. Các cấp tại $x$ cộng lại, và $(fg)_0 = f_0g_0$. Vậy các cấp tại $y$ cũng cộng lại, và $w(fg) = w(f) + w(g)$. Với tổng, cho $a \leq a'$ và $f + g \neq 0$. Nếu $a < a'$ thì $f + g$ có cấp $a$ tại $x$ và $(f + g)_0 = f_0$, nên $w(f + g) = w(f)$ là giá trị nhỏ hơn trong hai giá trị. Nếu $a = a'$ thì $x^{-a}(f + g)$ có giá trị $f_0 + g_0$ tại $x = 0$. Nếu giá trị này khác $0$ thì $f + g$ có cấp $a$ tại $x$ và thành phần thứ hai ít nhất là $\min(b, b')$. Nếu nó bằng $0$ thì cấp của $f + g$ tại $x$ lớn hơn $a$, và $w(f + g)$ lớn hơn cả hai.
2. $V$ gồm $0$ và mọi $f$ với $w(f) \geq (0, 0)$. Giá trị dương nhỏ nhất là $(0, 1) = w(y)$, nên iđêan tối đại là $\mathfrak{m} = yV$. Gọi $\mathfrak{p}$ là tập gồm $0$ và mọi $f$ với $a > 0$. Đây là một iđêan, và nó nguyên tố, vì nếu $f, g \in V$ có $a = a' = 0$ thì tích của chúng có $a + a' = 0$. Nó khác $\mathfrak{m}$, vì $y \notin \mathfrak{p}$, và $x \in \mathfrak{p}$. Cho $\mathfrak{q} \neq 0$ là một iđêan nguyên tố bất kỳ. Nếu $\mathfrak{q}$ chứa một phần tử có $w = (0, b)$ thì nó chứa $y^b$ và do đó chứa $y$, và $\mathfrak{q} = \mathfrak{m}$. Nếu không, $\mathfrak{q} \subseteq \mathfrak{p}$. Cho $f \in \mathfrak{q}$ có $w(f) = (a, b)$, và cho $g \in \mathfrak{p}$ với $g \neq 0$. Với $n > a$, thành phần thứ nhất của $w(g^n)$ lớn hơn $a$. Vậy $g^n \in fV \subseteq \mathfrak{q}$ và $g \in \mathfrak{q}$. Do đó $\mathfrak{q} = \mathfrak{p}$.
3. Gọi $R$ là tập gồm $0$ và mọi $f$ với $a \geq 0$. Đây là một vành chứa $V$. Nó khác $V$, vì $w(y^{-1}) = (0, -1)$, và nó không phải là toàn bộ trường, vì $x^{-1} \notin R$. Nhưng trong @sec:labs-valuation ta đã thấy rằng không có vành nào nằm thực sự giữa vành định giá của một giá trị tuyệt đối và trường.
:::

::: solution exr:labs-five-places
`Approximate` của @alg:labs-approximate với bốn điều kiện, $a = 1.41421356$ và $\varepsilon = 10^{-6}$ cho
$$ x = \frac{113158624684208131}{80015200030080003} = 1.4142141\dots . $$
Mẫu số là $3e$ với $d = 3$, vì $\frac13$ có một thừa số $3$ trong mẫu số. Phép tính thứ hai phân tích các hiệu thành thừa số. Các cấp của $x - 1$ tại $2$, của $x - \frac13$ tại $3$, của $x - 2$ tại $5$ và của $x$ tại $7$ là $10$, $5$, $4$ và $3$. Khoảng cách tới $1.41421356$ nhỏ hơn $6 \cdot 10^{-7}$.
:::

::: solution exr:labs-lean
Một chiều là bất đẳng thức tam giác mạnh. Với chiều kia, ta dùng nó cho hai thứ tự khác của các điểm. Cạnh lớn hơn không thể bị chặn bởi cạnh nhỏ hơn, nên nó bị chặn bởi cạnh thứ ba.

```lean
import Mathlib.Topology.MetricSpace.Ultra.Basic

example {X : Type*} [PseudoMetricSpace X] [IsUltrametricDist X] (x y z : X)
    (h : dist x y ≠ dist y z) :
    dist x z = max (dist x y) (dist y z) := by
  apply le_antisymm (dist_triangle_max x y z)
  have h1 := dist_triangle_max x z y
  have h2 := dist_triangle_max y x z
  rw [dist_comm z y] at h1
  rw [dist_comm y x] at h2
  rcases lt_or_gt_of_ne h with hlt | hlt
  · rw [max_eq_right hlt.le]
    rcases le_max_iff.mp h2 with h3 | h3
    · exact absurd h3 (not_le.mpr hlt)
    · exact h3
  · rw [max_eq_left hlt.le]
    rcases le_max_iff.mp h1 with h3 | h3
    · exact h3
    · exact absurd h3 (not_le.mpr hlt)
```
:::
