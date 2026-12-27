---
title: "Lời giải"
source: content/F8-model-theory/06-real-closed-fields/solutions.md
source_hash: "638f3827"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcfm-opening
1. Khi chia, ta được $x^2 - 2 = \tfrac{1}{2} x \cdot 2x - 2$, nên dãy là $x^2 - 2$, $2x$, $2$. Tại $0$, các giá trị là $-2, 0, 2$, và sau khi bỏ số không thì có $1$ lần đổi dấu. Tại $2$, các giá trị là $2, 4, 2$, không có lần đổi dấu nào. Vậy có $V(0) - V(2) = 1$ nghiệm trong $(0, 2)$, đó là $\sqrt{2}$.
2. “Không”. Ở đây $a = -3$ và $b = 1$, và $256 b^3 = 256 < 2187 = 27 a^4$. Thật vậy, $1 - 3 + 1 = -1 < 0$ tại $x = 1$.
3. Các giá trị tại $1/2$ là $-3/8$, $-9/4$, $0$, $9/4$. Sau khi bỏ số không, các dấu là $-, -, +$, nên $V(1/2) = 1$. Vì $V(0) = 2$ và $V(1) = 1$, nghiệm ở giữa nằm trong $(0, 1/2)$.
:::

::: answer chk:rcfm-formally-real
1. Trong một trường sắp thứ tự, $n \cdot 1 = 1 + \dots + 1 > 0$ với $n \geq 1$, nên $n \cdot 1 \neq 0$. Trong $\mathbb{Q}(i)$ ta có $-1 = i^2$, nên trường này không phải là thực hình thức, và không có thứ tự nào.
2. Trong $\mathbb{F}_7$ ta có $3^2 + 2^2 = 13 = -1$. Trong $\mathbb{Q}$ ta có $3 = 1^2 + 1^2 + 1^2$.
3. Hệ số cao nhất của $t^2 - 1000 t$ là $1$, nên $t^2 > 1000 t$. Tiếp theo, $t - (t - 1/t) = 1/t > 0$, nên $t - 1/t < t$. Phần tử $t - 1$ lớn hơn mỗi số thực $r$, vì $t - 1 - r$ có hệ số cao nhất là $1$, và nhỏ hơn $t$, vì $t - (t - 1) = 1 > 0$.
:::

::: answer chk:rcfm-closed
1. Với điều kiện 2: $2 > 0$, nhưng cả $2$ lẫn $-2$ đều không phải là bình phương trong $\mathbb{Q}$. Với điều kiện 4: đa thức $x^2 - 2$ nhận giá trị $-1$ tại $1$ và giá trị $2$ tại $2$, nhưng không có nghiệm hữu tỉ.
2. Ở đây $a = 3$, $b = 4$ và $r = \sqrt{25} = 5$. Khi đó $x = \sqrt{4} = 2$ và $y = \pm 1$, và $2xy = 4$ cho ta $y = 1$. Thật vậy, $(2 + i)^2 = 4 + 4i - 1 = 3 + 4i$.
3. Cho $q \in R[x]$ là một đa thức bất khả quy, và gọi $z$ là một nghiệm của $q$ trong $R(i)$, trường này là đóng đại số theo điều kiện 3. Khi đó $R(z) \subseteq R(i)$, nên $q$ có bậc $1$ hoặc $2$. Một đa thức bậc hai monic $x^2 + bx + c = (x + b/2)^2 - (b^2 - 4c)/4$ có một nghiệm trong $R$ khi và chỉ khi $(b^2 - 4c)/4$ là một bình phương, và trong $R$ các bình phương là các phần tử $\geq 0$. Vậy đa thức này là bất khả quy khi và chỉ khi $b^2 < 4c$.
:::

::: answer chk:rcfm-sturm
1. Khi chia, ta được $x^2 + bx + c = \left(\tfrac{1}{2} x + \tfrac{1}{4} b\right)(2x + b) + c - \tfrac{1}{4} b^2$. Đặt $D = b^2 - 4c$. Nếu $D \neq 0$ thì dãy là $p$, $2x + b$, $D/4$. Các hệ số cao nhất cho các dấu $+, +, \operatorname{sgn} D$ đối với $V(+\infty)$ và $+, -, \operatorname{sgn} D$ đối với $V(-\infty)$. Với $D > 0$ ta được $V(-\infty) - V(+\infty) = 2 - 0 = 2$, và với $D < 0$ ta được $1 - 1 = 0$. Nếu $D = 0$ thì dãy là $p$, $2x + b$, và số nghiệm là $1 - 0 = 1$.
2. Ở đây $p = x^3 + x^2 - x - 1$ và $p' = 3x^2 + 2x - 1 = (3x - 1)(x + 1)$. Phép chia có đa thức dư là $-\tfrac{8}{9}(x + 1)$, nên $p_2 = \tfrac{8}{9}(x + 1)$, và $p_2$ chia hết $p'$. Cả ba đa thức của dãy đều bằng không tại $-1$, nên $V(-1) = 0$. Tại $-2$, các giá trị là $-3, 7, -8/9$, nên $V(-2) = 2$. Nhưng $(-2, -1]$ chỉ chứa nghiệm $-1$. Định lý cần điều kiện $p(b) \neq 0$.
3. Dãy là $x^4 - 2$, $4x^3$, $2$. Tại $0$, các giá trị là $-2, 0, 2$, nên $V(0) = 1$. Tại $2$, các giá trị là $14, 32, 2$, nên $V(2) = 0$. Có $1$ nghiệm, đó là $\sqrt[4]{2}$.
:::

::: answer chk:rcfm-real-closure
1. Gọi $A$ là trường các số đại số thực. Bốn nghiệm của $x^4 - 10x^2 + 1$ trong $A$ là $\pm \sqrt{2} \pm \sqrt{3}$, và nghiệm lớn nhất là $\sqrt{2} + \sqrt{3}$. Theo @cor:rcfm-sturm-line, đa thức này cũng có $4$ nghiệm trong $R$. Ánh xạ $\varphi$ là một đẳng cấu trường trên $\mathbb{Q}$, nên đưa các nghiệm trong $A$ tới các nghiệm trong $R$, và $\varphi$ bảo toàn thứ tự. Vậy $\varphi(\sqrt{2} + \sqrt{3}) = \varphi(\sqrt{2}) + \varphi(\sqrt{3})$ là nghiệm lớn nhất trong $R$.
2. Không có các căn bậc hai ấy, bổ đề Zorn cho một trường đóng thực $R \supseteq K$, nhưng thứ tự của $R$ không nhất thiết mở rộng thứ tự của $K$. Trong $(\mathbb{Q}(\sqrt{2}), <_2)$, phần tử $-\sqrt{2}$ là dương. Trường các số đại số thực là tối đại trong số các mở rộng đại số thực hình thức của $\mathbb{Q}(\sqrt{2})$, và trong trường ấy $-\sqrt{2} < 0$. Căn bậc hai của $-\sqrt{2}$ trong $L$ làm cho $-\sqrt{2}$ là một bình phương trong $R$, và do đó là dương.
3. Cho $\sigma$ là một tự đẳng cấu của trường $\mathbb{R}$. Theo @cor:rcfm-intermediate, $\sigma$ bảo toàn thứ tự, và $\sigma$ là ánh xạ đồng nhất trên $\mathbb{Q}$. Cho $x \in \mathbb{R}$. Với các số hữu tỉ $r < x < s$, ta được $r < \sigma(x) < s$. Vì $\mathbb{Q}$ trù mật trong $\mathbb{R}$, ta có $\sigma(x) = x$.
:::

::: answer chk:rcfm-tarski
1. Vì $x^2 + bx + c = (x + b/2)^2 - (b^2 - 4c)/4$, giá trị nhỏ nhất là $-(b^2 - 4c)/4$. Vậy kết quả là $b^2 - 4c > 0$. Công thức đã cho là $-(x^2 + bx + c) > 0$, một bất đẳng thức không kèm phương trình nào, nên Bước 4 xử lý công thức này.
2. Với $A = \mathbb{Z}$, trường $k$ là $\mathbb{Q}$. Nghiệm $\sqrt{2}$ trong $\mathfrak{M}$ không thuộc $k$, nên Bước 3 không thể chuyển nghiệm này sang $\mathfrak{N}$ qua $k$. Nghiệm này thuộc bao đóng thực $R_0$, và Bước 1 đặt $R_0$ vào cả hai trường.
3. Ảnh là tập các $z \in R^m$ thỏa mãn $\exists x \, (x \in S \wedge z_1 = F_1(x) \wedge \dots \wedge z_m = F_m(x))$. Đây là một công thức với tham số, nên tập này là nửa đại số, theo phần 1 của @cor:rcfm-tarski-seidenberg.
:::

::: answer chk:rcfm-definable
1. Tập đã cho được xác định bởi $x^3 - x = (x + 1) x (x - 1) \geq 0$. Đa thức này âm trên $(-\infty, -1)$ và $(0, 1)$, và dương trên $(-1, 0)$ và $(1, \infty)$. Vậy tập đã cho là $\{-1\} \cup (-1, 0) \cup \{0\} \cup \{1\} \cup (1, \infty)$.
2. Lấy $N = 2$ và $c = 2$. Với $x \geq 2$ ta có $x^3 + 1 \leq 2x^3 \leq x^4$, nên $f(x) \leq x^2$.
3. “Không”. Với $x \geq N + 1$ ta có $x^x \geq x^{N+1} > x^N$, trái với @prop:rcfm-growth.
:::

::: answer chk:rcfm-hilbert
1. Ta có $x^2 - 2xy + 2y^2 = (x - y)^2 + y^2$ và $x^4 + 1 = (x^2 - 1)^2 + (\sqrt{2} \, x)^2$.
2. Ta có $M(1, 1) = 1 + 1 - 3 + 1 = 0$. Vì $M \geq 0$ tại mọi điểm theo @prop:rcfm-motzkin, không có điểm nào cho giá trị nhỏ hơn.
3. Ở hai chỗ. Thứ tự của $K$ hạn chế trên $R$ là thứ tự của $R$, vì một trường đóng thực chỉ có một thứ tự. Và $R \preccurlyeq S$ là phần 2 của @cor:rcfm-decidable, phần này cần giả thiết $R$ là một mô hình của $\operatorname{RCF}$.
:::

::: answer chk:rcfm-computing
1. Các nghiệm là $-\sqrt{2} < 1 < \sqrt{2}$. Trên bảy ô từ trái sang phải, $x^2 - 2$ có các dấu $+, 0, -, -, -, 0, +$, và $x - 1$ có các dấu $-, -, -, 0, +, +, +$.
2. Bước 4 cần dấu của $p$ tại mỗi điểm đã biết. Tại một nghiệm của $q$, đó là dấu của đa thức dư khi chia $p$ cho $q$. Không có các đa thức dư, bảng của $L'$ không chứa các dấu này, và bước 5 không thể tìm ra các nghiệm của $p$.
3. Bảng có một ô, là cả đường thẳng, với dấu của các hằng số. Bảng quyết định mỗi công thức $\exists x \, \varphi$ mà trong đó không có đa thức nào của $\varphi$ chứa $x$: khi đó $\exists x \, \varphi$ tương đương với $\varphi$.
:::

## Bài tập

::: solution exr:rcfm-cubic-chain
Khi chia, ta được $x^3 + x + 1 = \tfrac{1}{3} x (3x^2 + 1) + \tfrac{2}{3} x + 1$, nên $p_2 = -\tfrac{2}{3} x - 1$. Phần dư khi chia $3x^2 + 1$ cho $p_2$ là giá trị $31/4$ của $3x^2 + 1$ tại nghiệm $-3/2$ của $p_2$. Vậy dãy là
$$ x^3 + x + 1 , \quad 3x^2 + 1 , \quad -\tfrac{2}{3} x - 1 , \quad -\tfrac{31}{4} . $$
Các hệ số cao nhất có các dấu $+, +, -, -$, nên $V(+\infty) = 1$. Với các bậc $3, 2, 1, 0$, các dấu tại $-\infty$ là $-, +, +, -$, nên $V(-\infty) = 2$. Có đúng một nghiệm thực. Nghiệm này nằm trong $(-1, 0)$, vì $p(-1) = -1$ và $p(0) = 1$.
:::

::: solution exr:rcfm-finite-fields
1. Giả sử $q$ lẻ. Khi đó $a \neq -a$ với $a \neq 0$. Mỗi bình phương $s \neq 0$ có đúng hai căn bậc hai $\pm a$, vì $x^2 - s$ có nhiều nhất hai nghiệm. Vậy có $(q - 1)/2$ bình phương $\neq 0$, và tính cả $0$ thì có $(q + 1)/2$ bình phương.
2. Nếu $q$ chẵn thì $-1 = 1 = 1^2 + 0^2$. Giả sử $q$ lẻ. Tập $X = \{a^2\}$ có $(q + 1)/2$ phần tử, và tập $Y = \{-1 - b^2\}$ cũng vậy, vì $Y$ là ảnh của $X$ qua song ánh $u \mapsto -1 - u$. Tổng số phần tử của hai tập lớn hơn $q$, nên hai tập có phần tử chung: $a^2 = -1 - b^2$, và $-1 = a^2 + b^2$.
:::

::: solution exr:rcfm-orders-q
Thứ tự thông thường là một thứ tự. Cho $<$ là một thứ tự bất kỳ của $\mathbb{Q}$. Vì $1 = 1^2 > 0$, phép quy nạp cho $n \cdot 1 > 0$ với mỗi số nguyên $n \geq 1$. Vậy một số nguyên $m$ là dương theo $<$ khi và chỉ khi $m \geq 1$. Cho $n \geq 1$. Vì $(m/n) \cdot n^2 = mn$ và $n^2 > 0$, số $m/n$ là dương theo $<$ khi và chỉ khi $mn \geq 1$, tức là khi và chỉ khi $m \geq 1$. Vậy $<$ có cùng các phần tử dương với thứ tự thông thường, và chính là thứ tự thông thường.
:::

::: solution exr:rcfm-disc-square
Công thức là
$$ \forall x \, \forall y \, \bigl( x^2 + y^2 \leq r^2 \rightarrow (-s \leq x \wedge x \leq s \wedge -s \leq y \wedge y \leq s) \bigr) . $$
Công thức này tương đương với $0 \leq s \wedge r^2 \leq s^2$.

Giả sử công thức đúng. Điểm $(0, 0)$ thuộc hình tròn, nên $0 \leq s$. Điểm $(\lvert r \rvert, 0)$ thuộc hình tròn, nên $\lvert r \rvert \leq s$, và $r^2 \leq s^2$, vì hai vế đều $\geq 0$. Ngược lại, giả sử $0 \leq s$ và $r^2 \leq s^2$, và giả sử $x^2 + y^2 \leq r^2$. Khi đó $x^2 \leq s^2$. Nếu $\lvert x \rvert > s \geq 0$ thì $x^2 > s^2$. Vậy $\lvert x \rvert \leq s$, và tương tự $\lvert y \rvert \leq s$. Chứng minh chỉ dùng các tiên đề của trường sắp thứ tự.
:::

::: solution exr:rcfm-fourth-root
1. Gọi $S$ là một bao đóng thực của $(K, <)$ (@thm:rcfm-real-closure). Các phần tử của $S$ đại số trên $\mathbb{Q}$ tạo thành một bao đóng thực $\mathbb{Q}^{\mathrm{a}}$ của $\mathbb{Q}$ (@cor:rcfm-algebraic-part), và $K \subseteq \mathbb{Q}^{\mathrm{a}}$, vì $K$ là đại số trên $\mathbb{Q}$. Trường $A$ các số đại số thực cũng là một bao đóng thực của $\mathbb{Q}$. Phần 2 của @thm:rcfm-real-closure cho một đẳng cấu $\mathbb{Q}^{\mathrm{a}} \to A$ bảo toàn thứ tự. Hạn chế của đẳng cấu này trên $K$ là phép nhúng cần tìm.
2. Một phép nhúng $\sigma : K \to \mathbb{R}$ được xác định bởi $\sigma(\alpha)$, là một nghiệm thực của $x^4 - 2 = (x^2 - \sqrt{2})(x^2 + \sqrt{2})$. Vậy $\sigma(\alpha) = \sqrt[4]{2}$ hoặc $\sigma(\alpha) = -\sqrt[4]{2}$. Cả hai cách chọn đều cho phép nhúng, vì $K \cong \mathbb{Q}[x] / (x^4 - 2)$. Mỗi phép nhúng $\sigma$ cho ta thứ tự: $x <_\sigma y$ nếu $\sigma(x) < \sigma(y)$. Theo phần 1, mỗi thứ tự là một trong hai thứ tự này. Hai thứ tự này khác nhau, vì $\alpha > 0$ trong thứ tự thứ nhất và $\alpha < 0$ trong thứ tự thứ hai.
:::

::: solution exr:rcfm-infinite-element
Lấy thứ tự của $\mathbb{R}(t)$ trong @ex:rcfm-infinite và một bao đóng thực $R$ của trường sắp thứ tự này. Khi đó $t - n > 0$ trong $\mathbb{R}(t)$ với mỗi số nguyên $n$, và thứ tự của $R$ mở rộng thứ tự này.

Chứng minh bằng tính compact: thêm một hằng $c$ vào $\mathcal{L}_{\mathrm{or}}$, và lấy tập $\operatorname{RCF} \cup \{ c > n \cdot 1 : n \geq 1 \}$, trong đó $n \cdot 1$ là hạng thức $1 + \dots + 1$. Một phần hữu hạn chỉ nhắc tới các số $n \leq N$ với một $N$ nào đó. Trường $\mathbb{R}$ với $c = N + 1$ thỏa mãn phần này. Vậy tập trên có một mô hình, đó là một trường đóng thực có một phần tử $c$ lớn hơn mỗi số nguyên.
:::

::: solution exr:rcfm-rolle
1. Nếu $p$ là hằng thì $p' = 0$. Nếu không, $u = p - p(a)$ khác hằng, và $a$, $b$ là các nghiệm của $u$. Đa thức $u$ có hữu hạn nghiệm, nên có một nghiệm nhỏ nhất $b' \in (a, b]$. Đặt $a' = a$. Khi đó $u$ không có nghiệm trong $(a', b')$. Viết $u = (x - a')^m (x - b')^n w$ với $m, n \geq 1$ và $w(a') \neq 0 \neq w(b')$. Khi đó $w$ không có nghiệm trong $[a', b']$, nên $w$ có một dấu duy nhất trên đoạn ấy (phần 3 của @cor:rcfm-intermediate). Quy tắc đạo hàm của tích cho $p' = u' = (x - a')^{m-1} (x - b')^{n-1} h$ với
$$ h = m (x - b') w + n (x - a') w + (x - a')(x - b') w' . $$
Vậy $h(a') = m (a' - b') w(a')$ và $h(b') = n (b' - a') w(b')$. Hai giá trị này trái dấu, nên $h$ có một nghiệm $t \in (a', b')$, theo phần 2 của hệ quả ấy, và $p'(t) = 0$.

2. Đặt $g = (b - a) p - (p(b) - p(a))(x - a)$. Khi đó $g(a) = (b - a) p(a) = g(b)$. Theo phần 1, có $t \in (a, b)$ với $0 = g'(t) = (b - a) p'(t) - (p(b) - p(a))$.
3. Cho $u < v$ trong $[a, b]$. Theo phần 2, có $t \in (u, v) \subseteq (a, b)$ với $p(v) - p(u) = p'(t)(v - u) > 0$.

Việc chọn hai nghiệm kề nhau là cần thiết. Nếu hai nghiệm không kề nhau thì $w$ có thể đổi dấu giữa $a'$ và $b'$.
:::

::: solution exr:rcfm-two-roots
Công thức là
$$ \exists x \, \exists y \, (0 < x < 1 \wedge 0 < y < 1 \wedge x \neq y \wedge x^2 + px + q = 0 \wedge y^2 + py + q = 0) . $$
Công thức này tương đương với
$$ p^2 - 4q > 0 \wedge q > 0 \wedge 1 + p + q > 0 \wedge -2 < p \wedge p < 0 . $$
Đặt $f = x^2 + px + q$. Nếu $f$ có hai nghiệm phân biệt $r_1, r_2$ trong $(0, 1)$ thì $f = (x - r_1)(x - r_2)$. Vậy $p^2 - 4q = (r_1 - r_2)^2 > 0$, $q = r_1 r_2 > 0$, $f(1) = (1 - r_1)(1 - r_2) > 0$ và $-p = r_1 + r_2 \in (0, 2)$.

Ngược lại, giả sử các điều kiện đúng. Vì $p^2 - 4q > 0$, trường đã cho chứa hai nghiệm $r_{1,2} = (-p \pm \sqrt{p^2 - 4q})/2$. Tích $q$ của chúng là dương, nên hai nghiệm cùng dấu, và tổng $-p$ của chúng là dương, nên cả hai nghiệm là dương. Tương tự, $(1 - r_1)(1 - r_2) = f(1) > 0$ và $(1 - r_1) + (1 - r_2) = 2 + p > 0$, nên cả hai nghiệm nhỏ hơn $1$. Kiểm thử `TestTwoRootsInUnitInterval` của gói `rcf` kiểm tra kết quả này trên một lưới.
:::

::: solution exr:rcfm-integers
Theo @cor:rcfm-line, một tập con định nghĩa được của $\mathbb{R}$ là một hợp hữu hạn của các điểm và các khoảng mở. Một khoảng mở $(c, d)$ với $c < d$ chứa những số không hữu tỉ, vì khoảng ấy không đếm được còn $\mathbb{Q}$ đếm được. Nếu một tập không chứa khoảng nào như vậy và là một hợp hữu hạn của các điểm và các khoảng, thì tập ấy là hữu hạn. Các tập $\mathbb{Z}$, $\mathbb{N}$ và $\mathbb{Q}$ không chứa khoảng $(c, d)$ nào với $c < d$, và chúng là vô hạn.
:::

::: solution exr:rcfm-components
Như trong chứng minh của @cor:rcfm-line, có các điểm $c_1 < \dots < c_s$ sao cho $S$ là hợp của một số trong $2s + 1$ mảnh $(-\infty, c_1)$, $\{c_1\}$, $(c_1, c_2)$, $\dots$, $(c_s, \infty)$. Lấy các dãy tối đại gồm các mảnh kề nhau nằm trong $S$. Hợp của một dãy như vậy là một điểm hoặc một khoảng, nên là liên thông. Giữa hai dãy có một mảnh nằm ngoài $S$, và mảnh này chứa một điểm $c \notin S$. Khi đó $S \subseteq (-\infty, c) \cup (c, \infty)$, nên không có tập con liên thông nào của $S$ có điểm chung với cả hai dãy. Vậy các thành phần liên thông là hợp của từng dãy, và có không quá $2s + 1$ thành phần.
:::

::: solution exr:rcfm-distance
1. Gọi $X$ là tập đã cho. Theo @cor:rcfm-line, $X$ là một hợp hữu hạn của các điểm và các khoảng mở. Không có khoảng nào là $(-\infty, d)$, vì $X$ có một cận dưới. Gọi $m$ là phần tử nhỏ nhất trong số các điểm và các đầu mút trái của các khoảng. Khi đó $m$ là một cận dưới. Nếu $m \in X$ thì $m$ là cận dưới lớn nhất. Nếu không, $m$ là đầu mút trái của một khoảng $(m, d) \subseteq X$. Cho $v > m$. Khi đó $(m + \min(v, d))/2$ là một điểm của $X$ nhỏ hơn $v$, nên $v$ không phải là một cận dưới.
2. Cố định $x$. Tập $D_x$ các phần tử $t$ thỏa mãn $\exists y \, (y \in S \wedge t \geq 0 \wedge t^2 = \sum_i (x_i - y_i)^2)$ là định nghĩa được, khác rỗng, và $0$ là một cận dưới. Các căn bậc hai tồn tại, vì $R$ là đóng thực. Theo phần 1, $d(x)$ tồn tại. Đồ thị của $d$ là tập các cặp $(x, u)$ thỏa mãn
$$ \forall t \, (t \in D_x \rightarrow u \leq t) \wedge \forall v \, \bigl( \forall t \, (t \in D_x \rightarrow v \leq t) \rightarrow v \leq u \bigr) . $$
Đây là một công thức với tham số, nên đồ thị là nửa đại số, theo @cor:rcfm-tarski-seidenberg.
:::

::: solution exr:rcfm-one-variable
Nếu $p = 0$, lấy $g = h = 0$. Nếu không, theo phần 3 của @chk:rcfm-closed, ta viết $p = \kappa \prod_j (x - c_j)^{m_j} \prod_k q_k$ với các $c_j \in R$ phân biệt và các đa thức bậc hai monic bất khả quy $q_k$.

Mỗi $m_j$ là chẵn. Lấy một khoảng mở $I$ quanh $c_j$ không chứa nghiệm nào khác của $p$. Khi đó $u = p / (x - c_j)^{m_j}$ không có nghiệm trong $I$, nên $u$ có một dấu duy nhất $\neq 0$ trên $I$ (@cor:rcfm-intermediate). Nếu $m_j$ lẻ thì $(x - c_j)^{m_j}$ có cả hai dấu trên $I$, và $p$ cũng vậy, vô lý. Tiếp theo, $\kappa > 0$, vì $p(x)$ có dấu của $\kappa$ với $x$ đủ lớn (@lem:rcfm-root-bound).

Bây giờ mỗi nhân tử là một tổng của hai bình phương: $\kappa = (\sqrt{\kappa})^2 + 0^2$, $(x - c_j)^{m_j} = ((x - c_j)^{m_j/2})^2 + 0^2$, và $x^2 + bx + c = (x + b/2)^2 + \left(\sqrt{c - b^2/4}\right)^2$, trong đó $c - b^2/4 > 0$. Theo đồng nhất thức trong gợi ý, một tích của hai tổng của hai bình phương là một tổng của hai bình phương.
:::

::: solution exr:rcfm-real-algebraic
1. Tập $A$ là một trường con của $\mathbb{R}$ (@thm:fext-algebraic-subfield), nên là thực hình thức. Cho $a \in A$. Một trong hai số $a$ và $-a$ là $\geq 0$, và số ấy có một căn bậc hai thực $b$. Khi đó $b$ là đại số trên $\mathbb{Q}(a)$, do đó đại số trên $\mathbb{Q}$ (@thm:fext-algebraic-tower), nên $b \in A$. Một đa thức bậc lẻ trên $A$ có một nghiệm thực, theo định lý giá trị trung gian. Nghiệm này là đại số trên $A$, do đó đại số trên $\mathbb{Q}$, nên thuộc $A$.
2. Mỗi phần tử của $A$ là một nghiệm của một đa thức khác không trong $\mathbb{Q}[x]$, có đếm được đa thức như vậy, và mỗi đa thức có hữu hạn nghiệm. Vậy $A$ đếm được. Theo phần 2 của @cor:rcfm-decidable, $A \preccurlyeq \mathbb{R}$.
3. “Có”. Đây chính là ý nghĩa của $A \preccurlyeq \mathbb{R}$.
:::

::: solution exr:rcfm-nullstellensatz
1. Một tích của hai phần tử của $T$ là $(\sigma_1 + h_1 f)(\sigma_2 + h_2 f) = \sigma_1 \sigma_2 + (h_1 \sigma_2 + h_2 \sigma_1 + h_1 h_2 f) f$, và $T$ đóng đối với phép cộng. Nếu $-g^{2m} = \sigma + hf$ thì $g^{2m} + \sigma = (-h) f$, và ta đã loại trừ điều này.
2. Họ các tập đang xét chứa $T$, và hợp của một xích trong họ lại thuộc họ, nên bổ đề Zorn cho ta $P$. Mỗi tập như vậy chứa các bình phương, vì $T$ chứa chúng. Giả sử $a \notin P$ và $-a \notin P$. Các tập $P + aP$ và $P - aP$ đóng đối với phép cộng và phép nhân, như trong @lem:rcfm-cone-step, và chúng lớn hơn $P$. Do tính tối đại, chúng chứa các phần tử $-g^{2k} = p_1 + a q_1$ và $-g^{2l} = p_2 - a q_2$ với $p_i, q_i \in P$. Khi đó $a q_1 = -(g^{2k} + p_1)$ và $a q_2 = g^{2l} + p_2$, nên
$$ -g^{2(k+l)} = g^{2k} p_2 + g^{2l} p_1 + p_1 p_2 + a^2 q_1 q_2 \in P , $$
điều này sai.

3. Vì $P + P \subseteq P$, ta cũng có $\mathfrak{p} + \mathfrak{p} \subseteq \mathfrak{p}$. Cho $a \in \mathfrak{p}$ và $b \in R[x]$. Theo bước 2, $b \in P$ hoặc $-b \in P$, và trong cả hai trường hợp, $ab$ và $-ab$ là các tích của hai phần tử của $P$. Vậy $\mathfrak{p}$ là một iđêan. Iđêan này không chứa $1$, vì $-1 = -g^0 \notin P$. Cho $ab \in \mathfrak{p}$ với $a, b \notin \mathfrak{p}$. Sau khi đổi dấu $a$ và đổi dấu $b$ nếu cần, ta có thể giả sử $-a \notin P$ và $-b \notin P$, theo bước 2. Do tính tối đại, $P - aP$ chứa một phần tử $-g^{2k} = p_1 - a q_1$ nào đó. Khi đó $-g^{2k} b = p_1 b + (-ab) q_1 \in P$. Tương tự, $-g^{2l} = p_2 - b q_2$, và
$$ -g^{2(k+l)} = g^{2k} p_2 + (-g^{2k} b) \, q_2 \in P , $$
điều này sai. Vậy $\mathfrak{p}$ là nguyên tố. Vì $f$ và $-f$ thuộc $T$, ta có $f \in \mathfrak{p}$. Nếu $g \in \mathfrak{p}$ thì $-g^2 = (-g) g \in P$, điều này sai.

4. Đặt $B = R[x] / \mathfrak{p}$, và gọi $\bar{a} \neq 0$ là dương nếu $a \in P$. Định nghĩa này không phụ thuộc vào cách chọn $a$, vì $P + \mathfrak{p} \subseteq P$. Theo bước 2 và bước 3, đúng một trong hai phần tử $\bar{a}$ và $-\bar{a}$ là dương. Tổng của các phần tử dương là dương: nếu $a, b \in P$ và $a + b \in \mathfrak{p}$ thì $-a = -(a + b) + b \in P$ và $a \in \mathfrak{p}$. Tích của các phần tử dương là dương, và khác $0$ vì $\mathfrak{p}$ là nguyên tố. Vậy $B$ là một miền nguyên sắp thứ tự. Các hằng số trong $R$ được ánh xạ đơn ánh vào $B$, vì một iđêan chứa một hằng số $c \neq 0$ thì chứa $1$. Các bình phương khác $0$ là dương, nên thứ tự trên $R$ là thứ tự của $R$. Như trong Bước 1 của chứng minh của @thm:rcfm-tarski, thứ tự này mở rộng được lên trường các thương $k$ của $B$. Gọi $S$ là một bao đóng thực của $k$. Điểm $\xi = (\bar{x}_1, \dots, \bar{x}_n) \in S^n$ thỏa mãn $f(\xi) = \bar{f} = 0$ và $g(\xi) = \bar{g} \neq 0$. Vậy $\exists y \, (f(y) = 0 \wedge g(y) \neq 0)$ đúng trong $S$. Theo phần 2 của @cor:rcfm-decidable, công thức này đúng trong $R$, trái với giả thiết.

Trong bước 3, việc đổi dấu được làm trước, vì tập $P - aP$ chỉ lớn hơn $P$ khi $-a \notin P$.
:::

::: solution exr:rcfm-field-language
1. Theo @thm:rcfm-tarski, một công thức của $\mathcal{L}_{\mathrm{or}}$ tương đương trong $\mathbb{R}$ với một công thức không có lượng từ. Ta đưa các phủ định vào tới các công thức nguyên tử. Trong $\mathbb{R}$, ta có $f > 0$ khi và chỉ khi $\exists z \, (f z^2 = 1)$, và $f \neq 0$ khi và chỉ khi $\exists z \, (fz = 1)$. Phủ định của $f > 0$ là $f = 0 \vee \exists z \, (-f z^2 = 1)$. Hội và tuyển của các công thức tồn tại là các công thức tồn tại, sau khi đổi tên các biến. Vậy mỗi công thức của $\mathcal{L}_{\mathrm{or}}$, và do đó mỗi công thức của ngôn ngữ các trường, tương đương trong $\mathbb{R}$ với một công thức tồn tại. Sự tương đương này là một câu đúng trong $\mathbb{R}$, nên thuộc $T$. Theo @thm:qelm-robinson-test, $T$ là đầy đủ theo mô hình.
2. Các mô hình của $T$ là các trường đóng thực. Các câu sau đúng trong $\mathbb{R}$: “$-1$ không phải là một tổng của $n$ bình phương”, “$x$ hoặc $-x$ là một bình phương”, và “mỗi đa thức monic bậc $n$ có một nghiệm” với $n$ lẻ. Vậy một mô hình của $T$ thỏa mãn các câu này. Theo điều kiện 2 của @thm:rcfm-equivalents, mô hình ấy là đóng thực. Ngược lại, một trường đóng thực với thứ tự của nó là một mô hình của $\operatorname{RCF}$, và lý thuyết này là đầy đủ (@cor:rcfm-decidable), nên trường ấy thỏa mãn mọi câu đúng trong $\mathbb{R}$. Bây giờ mỗi trường thực hình thức có một thứ tự (@thm:rcfm-orderable) và một bao đóng thực (@thm:rcfm-real-closure), và mỗi trường đóng thực là thực hình thức. Cùng với phần 1, $T$ là một bạn mô hình (@def:qelm-model-companion).
3. Lấy công thức $\forall z \, (x + z^2 = 0 \rightarrow z = 0)$. Nếu $x \geq 0$ và $x + z^2 = 0$ thì $z^2 = -x \leq 0$, nên $z = 0$. Nếu $x < 0$ thì $z = \sqrt{-x} \neq 0$ thỏa mãn $x + z^2 = 0$.
4. Một công thức không có lượng từ theo $x$ với tham số là một tổ hợp Boole của các phương trình $f(x) = 0$ với $f \in \mathbb{R}[x]$. Mỗi phương trình định nghĩa một tập hữu hạn hoặc toàn bộ $\mathbb{R}$. Các tổ hợp Boole của những tập hữu hạn và những tập có phần bù hữu hạn lại là hữu hạn hoặc có phần bù hữu hạn, còn $[0, \infty)$ không thuộc loại nào trong hai loại này.
:::

::: solution exr:rcfm-root-size
1. Cho $x$ là một nghiệm với $\lvert x \rvert \geq 1 + A$. Nếu $A = 0$ thì $x^n = 0$, nên $x = 0$, điều này sai. Nếu $A > 0$ thì $\lvert x \rvert > 1$ và
$$ \lvert x \rvert^n = \Bigl\lvert \sum_{j < n} c_j x^j \Bigr\rvert \leq A \sum_{j < n} \lvert x \rvert^j = A \, \frac{\lvert x \rvert^n - 1}{\lvert x \rvert - 1} < A \, \frac{\lvert x \rvert^n}{\lvert x \rvert - 1} . $$
Vậy $\lvert x \rvert - 1 < A$, điều này sai.

2. Một nghiệm $x$ khác $0$, và $y = 1/x$ là một nghiệm của $y^n + (c_1 / c_0) y^{n-1} + \dots + (c_{n-1} / c_0) y + 1 / c_0$. Giá trị tuyệt đối lớn nhất của các hệ số này là $B / \lvert c_0 \rvert$. Theo phần 1, $\lvert y \rvert < 1 + B / \lvert c_0 \rvert$, và từ đó ta được cận cần tìm.
3. Viết $q = a_n x^n + \dots + a_0$ với $a_n \neq 0$. Khi đó $\lvert a_n \rvert \geq 1$, nên các hệ số $a_j / a_n$ của đa thức monic tương ứng có giá trị tuyệt đối không quá $H$, và mỗi nghiệm thỏa mãn $\lvert x \rvert < 1 + H$. Với một nghiệm $x \neq 0$, viết $q = x^k q_1$ với $q_1(0) \neq 0$. Khi đó $1/x$ là một nghiệm của đa thức có các hệ số của $q_1$ theo thứ tự ngược lại. Đa thức này có các hệ số nguyên với giá trị tuyệt đối không quá $H$, nên $\lvert 1/x \rvert < 1 + H$, và $\lvert x \rvert > 1/(1 + H)$.
4. Với $n$ cố định, câu cần viết là
$$ \forall c_0 \dots \forall c_{n-1} \, \forall a \, \forall x \, \Bigl( \bigwedge_{j < n} (c_j \leq a \wedge -c_j \leq a) \wedge x^n + c_{n-1} x^{n-1} + \dots + c_0 = 0 \rightarrow (x < 1 + a \wedge -x < 1 + a) \Bigr) . $$
Câu này nói về mỗi cận trên $a$ của các $\lvert c_j \rvert$, và với cận nhỏ nhất ta được phần 1. Theo phần 1 của @cor:rcfm-decidable, một câu đúng trong $\mathbb{R}$ thì đúng trong mỗi trường đóng thực. Vậy một chứng minh trên $\mathbb{R}$, với bất cứ công cụ nào của giải tích, là đủ cho các trường này. Dù sao, chứng minh ở phần 1 cũng đúng trong mỗi trường sắp thứ tự.
:::

::: solution exr:rcfm-artin-schreier
1. Trường $C$ là hữu hạn trên $K$, nên đại số trên $K$. Đa thức tối tiểu trên $K$ của mỗi phần tử của $C$ phân rã trong $C$, vì $C$ là đóng đại số. Vậy $C / K$ là chuẩn tắc. Ở đặc số $0$, mở rộng này là tách được, nên là Galois. Ở đặc số $p > 0$, ánh xạ $x \mapsto x^p$ là một đẳng cấu từ $C$ lên $C^p = C$ đưa $K$ tới $K^p$. Vậy $[C : K] = [C : K^p] = [C : K] \, [K : K^p]$, và $K = K^p$. Theo @thm:sepn-perfect-fields, $K$ là hoàn chỉnh, nên $C / K$ cũng là tách được.
2. Nhóm $\operatorname{Gal}(C / K')$ có cấp $[C : K'] > 1$. Theo định lý Cauchy (@thm:act-cauchy), nhóm này có một nhóm con $H$ cấp $q$, và $H$ là cyclic. Gọi $F$ là trường cố định của $H$. Theo @thm:ftgt-fundamental, $[C : F] = q$, $\operatorname{Gal}(C / F) = H$, và $F \supseteq K'$.

   Giả sử $q$ là đặc số. Theo @prop:kumm-artin-schreier, $C = F(\beta)$ với $a = \beta^q - \beta \in F$. Cho $\gamma \in C$ là một nghiệm của $x^q - x - a \beta^{q-1}$, và viết $\gamma = \sum_{j < q} c_j \beta^j$ với $c_j \in F$. Khi đó $\gamma^q = \sum_j c_j^q (\beta + a)^j$. Ta so sánh các hệ số của $\beta^{q-1}$ trong $\gamma^q - \gamma = a \beta^{q-1}$ và được $c^q - c = a$ với $c = c_{q-1} \in F$. Vậy $x^q - x - a$ có một nghiệm trong $F$, và theo @prop:kumm-artin-schreier, mọi nghiệm của đa thức này đều thuộc $F$. Một trong các nghiệm ấy là $\beta$, trái với $[C : F] = q$.

   Vậy $q$ không phải là đặc số. Nếu $q = 2$ thì $-1 \in F$ là một căn nguyên thủy bậc hai của đơn vị. Nếu $q$ lẻ, cho $\zeta \in C$ là một căn nguyên thủy bậc $q$ của đơn vị. Phần tử $\zeta$ là một nghiệm của $x^{q-1} + \dots + 1$, nên $[F(\zeta) : F] \leq q - 1$. Bậc này chia hết $[C : F] = q$, nên bằng $1$, và $\zeta \in F$.
3. Cho $\sigma$ là một phần tử sinh của $\operatorname{Gal}(C / F)$, và cho $\zeta \in F$ là một căn nguyên thủy bậc $q$ của đơn vị. Chuẩn của $\zeta$ là $\zeta^q = 1$, nên $\zeta = \beta / \sigma(\beta)$ với một $\beta \in C$ nào đó, theo @thm:kumm-hilbert90. Khi đó $\sigma(\beta) = \zeta^{-1} \beta \neq \beta$ và $\sigma(\beta^q) = \beta^q$. Vậy $\beta \notin F$ và $a = \beta^q \in F$, và $C = F(\beta)$ vì $q$ là số nguyên tố. Đa thức tối tiểu của $\beta$ trên $F$ là $x^q - a$, vì $[F(\beta) : F] = q$. Trong cơ sở $1, \beta, \dots, \beta^{q-1}$, phép nhân với $\beta$ có ma trận là ma trận đồng hành của $x^q - a$, nên $N(\beta) = (-1)^{q+1} a$. Chuẩn này là $a$ khi $q$ lẻ và là $-a$ khi $q = 2$. Chuẩn có tính chất nhân (@prop:fext-norm-multiplicative), nên $N(\gamma)^q = N(\gamma^q) = N(\beta)$ với $N(\gamma) \in F$. Khi $q$ lẻ, ta được $a = N(\gamma)^q$. Khi $q = 2$, ta được $a = -N(\gamma)^2 = (i N(\gamma))^2$, vì $i \in K' \subseteq F$. Vậy $a = \delta^q$ với $\delta \in F$. Khi đó $x^q - a = \prod_j (x - \zeta^j \delta)$ phân rã trên $F$, và $\beta \in F$, trái với $[C : F] = q$. Do đó $C = K(i)$. Vì $[C : K] \geq 2$, ta có $i \notin K$ và $[C : K] = 2$.
4. Cho $a, b \in K$. Vì $C$ là đóng đại số, $a + bi = (c + di)^2$ với $c, d \in K$. Ánh xạ $u + vi \mapsto u - vi$ là một tự đẳng cấu của $C$ trên $K$, và $N(u + vi) = (u + vi)(u - vi) = u^2 + v^2$ có tính chất nhân. Vậy $a^2 + b^2 = N(a + bi) = N(c + di)^2 = (c^2 + d^2)^2$. Bằng quy nạp, mỗi tổng các bình phương trong $K$ là một bình phương. Vì $i \notin K$, phần tử $-1$ không phải là một bình phương, nên không phải là một tổng các bình phương, và $K$ là thực hình thức. Ở đặc số $p > 0$, phần tử $-1$ là một tổng của $p - 1$ số $1$, nên đặc số là $0$.
5. Phần tử $-1$ không phải là một bình phương trong $K$, và $K(i) = C$ là đóng đại số. Đây là điều kiện 3 của @thm:rcfm-equivalents.
:::

::: solution exr:rcfm-quintic
Hàm `CountAllRoots` của gói `rcf` đếm các nghiệm thực bằng định lý Sturm, theo công thức $V(-\infty) - V(+\infty)$. Kiểm thử `TestQuintic` chạy hàm này với mỗi $a$:
```go file=examples/F8/rcf/rcfm_test.go region=quintic
for a := int64(-10); a <= 10; a++ {
    want := 1
    if a >= 2 {
        want = 3
    }
    if n := CountAllRoots(P(1, -a, 0, 0, 0, 1)); n != want {
        t.Errorf("a = %d: %d roots, want %d", a, n, want)
    }
}
```
Kiểm thử này cho kết quả đạt. Vậy đa thức có $3$ nghiệm thực với $a = 2, 3, \dots, 10$ và $1$ nghiệm thực với các giá trị khác.

Chứng minh bằng tay, dùng @exr:rcfm-rolle: đặt $f = x^5 - ax + 1$, nên $f' = 5x^4 - a$. Nếu $a \leq 0$ thì $f' > 0$, có thể trừ điểm $x = 0$, nên $f$ tăng ngặt và có đúng một nghiệm. Giả sử $a > 0$ và đặt $t = \sqrt[4]{a/5}$. Khi đó $f$ tăng trên $(-\infty, -t]$, giảm trên $[-t, t]$ và tăng trên $[t, \infty)$. Với $t^4 = a/5$,
$$ f(-t) = 1 + \tfrac{4}{5} a t > 0 , \qquad f(t) = 1 - \tfrac{4}{5} a t . $$
Vậy luôn có một nghiệm nhỏ hơn $-t$, và có thêm hai nghiệm nữa khi và chỉ khi $f(t) < 0$. Điều kiện này nghĩa là $\tfrac{4}{5} a t > 1$, hay sau khi nâng lên lũy thừa bậc bốn, $256 a^5 > 3125$. Với $a = 1$, bất đẳng thức này sai, và với $a \geq 2$, bất đẳng thức này đúng, vì $256 \cdot 32 = 8192$. Trường hợp $f(t) = 0$ không xảy ra với $a$ nguyên.
:::

::: solution exr:rcfm-lean
Trong mỗi thứ tự, $a \geq 0$ hoặc $a \leq 0$, và trong cả hai trường hợp $a \cdot a \geq 0$. Khi đó $a \cdot a = -1$ sẽ cho $0 \leq -1$, vô lý.

```lean
import Mathlib

theorem mul_self_nonneg' {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (a : K) : 0 ≤ a * a := by
  rcases le_total 0 a with h | h
  · exact mul_nonneg h h
  · exact mul_nonneg_of_nonpos_of_nonpos h h

theorem mul_self_ne_neg_one {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (a : K) : a * a ≠ -1 := by
  intro h
  have h0 := mul_self_nonneg' a
  rw [h] at h0
  linarith
```
:::
