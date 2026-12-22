---
title: "Lời giải"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/solutions.md
source_hash: "3a6cd1aa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:padl-opening
1. $(4 + 7t)^2 - 2 \equiv 14 + 56t = 7(2 + 8t) \pmod{49}$, nên $t \equiv 5 \pmod 7$ và $x = 39$. Trong bước tiếp theo $39^2 - 2 = 1519 = 49 \cdot 31$, và $31 + 78t \equiv 0 \pmod 7$ cho $t = 4$ và $x = 39 + 4 \cdot 49 = 235$. Đây là $49 - 10$ và $343 - 108$.
2. Các bình phương modulo $5$ là $0$, $1$ và $4$. Vậy ngay phương trình đồng dư đầu tiên $x^2 \equiv 2 \pmod 5$ đã vô nghiệm.
3. Các tổng riêng là $\frac{3^n - 1}{2}$. Chúng khác $-\frac12$ một lượng $\frac{3^n}{2}$, nên tổng là $-\frac12$.
:::

::: answer chk:padl-absolute-values
1. $\lvert x \rvert_2 = \frac12$, $\lvert x \rvert_3 = \frac19$, $\lvert x \rvert_5 = 25$, $\lvert x \rvert_\infty = \frac{18}{25}$, và mọi giá trị khác là $1$. Tích là $\frac{1}{18} \cdot 25 \cdot \frac{18}{25} = 1$.
2. Một lũy thừa $\lvert x \rvert_\infty^s$ có $\lvert 6 \rvert > 1$. Vậy giá trị tuyệt đối là $\lvert x \rvert_p^s$ với một số nguyên tố $p$ chia hết $6$. Cả $p = 2$ với $s = 1$ và $p = 3$ với $3^{-s} = \frac12$ đều có thể, nên chỗ không được xác định.
3. Mỗi phần tử khác không $x$ của một trường hữu hạn có $x^m = 1$ với một $m \geq 1$ nào đó. Vậy $\lvert x \rvert^m = 1$ và $\lvert x \rvert = 1$.
:::

::: answer chk:padl-field
1. $-\frac12 = \frac{1}{1 - 3} = 1 + 3 + 9 + \cdots$, nên mọi chữ số là $1$. Ta cộng $1$ và được $\frac12$ với các chữ số $2, 1, 1, 1, \dots$.
2. $v_5\bigl(\frac{10}{3}\bigr) = 1$, $v_5\bigl(\frac{3}{10}\bigr) = -1$ và $v_5\bigl(\frac79\bigr) = 0$. Vậy $\frac{10}{3}$ nằm trong $\mathbb{Z}_5$ nhưng không khả nghịch, $\frac{3}{10}$ không nằm trong $\mathbb{Z}_5$, và $\frac79$ khả nghịch.
3. Hình cầu là $\{x : \lvert x - a \rvert_p \leq p^{-k}\}$, nên nó đóng. Nó cũng là $\{x : \lvert x - a \rvert_p < p^{-k + 1}\}$, vì các giá trị là các lũy thừa của $p$. Vậy nó mở. Nó là hợp của $p$ hình cầu $a + jp^k + p^{k + 1}\mathbb{Z}_p$ với $0 \leq j < p$.
:::

::: answer chk:padl-hensel
1. Chỉ với $11$. Ta dùng @prop:padl-squares. Số $5$ không phải một bình phương modulo $3$ hay modulo $7$. Trong $\mathbb{Q}_5$, định giá của nó lẻ. Modulo $11$, ta có $4^2 = 16 \equiv 5$.
2. $\lvert f(1) \rvert_2 = \frac{1}{16}$ và $\lvert f'(1) \rvert_2 = \lvert 2 \rvert_2 = \frac12$, nên $t = \frac14$. Có đúng một nghiệm ở khoảng cách nhỏ hơn $\frac12$ từ $1$. Khoảng cách của nó từ $1$ là $\frac{1}{16} : \frac12 = \frac18$, nên nó là $9$ modulo $16$.
3. Cho $u \equiv 1 + 9t \pmod{27}$ và $a = 1 + 3t$. Khi đó $a^3 = 1 + 9t + 27t^2 + 27t^3 \equiv u \pmod{27}$. Với $f(x) = x^3 - u$, ta có $\lvert f(a) \rvert_3 \leq \frac{1}{27}$ và $\lvert f'(a) \rvert_3^2 = \lvert 3a^2 \rvert_3^2 = \frac19$. Vậy @thm:padl-hensel cho một nghiệm. Lập phương của một phần tử khả nghịch $\pm(1 + 3t)$ là $\pm1$ modulo $9$, nên $4$ không phải một lập phương.
:::

::: answer chk:padl-series
1. Theo @thm:cheb-legendre-formula của T1, định giá $v_p(n!)$ tiến tới $\infty$. Vậy $n! \to 0$ trong $\mathbb{Q}_p$, và chuỗi hội tụ. Trong $\mathbb{R}$, nó phân kỳ, vì các số hạng ít nhất là $1$.
2. Các giá trị tuyệt đối của các hệ số là $\frac13, 1, \frac13, \frac19, \dots$. Vậy $N = 1$, và có nhiều nhất một không điểm. Có một không điểm: phương trình $f(x) = 0$ là $x = g(x)$ với $g(x) = -(3 + 3x^2 + 9x^3 + \cdots)$. Hàm $g$ đưa $\mathbb{Z}_3$ tới chính nó, và $\lvert g(x) - g(y) \rvert_3 \leq \frac13\lvert x - y \rvert_3$. Vậy dãy $0, g(0), g(g(0)), \dots$ là một dãy Cauchy, và giới hạn của nó là một không điểm.
3. Ta có $x = z + z' = \pm(\alpha^{13} + \beta^{13})$. Với $\alpha\beta = 2$, ta được $\alpha^m + \beta^m = u_{m + 1} - 2u_{m - 1}$, vì $(\alpha - \beta)(\alpha^m + \beta^m) = \alpha^{m + 1} - \beta^{m + 1} - \alpha\beta(\alpha^{m - 1} - \beta^{m - 1})$. Với $m = 13$, đây là $-91 - 2 \cdot 45 = -181$. Vậy $x = \pm181$.
:::

::: answer chk:padl-local-global
1. Số nguyên tố $2$ chia hết $6$ và $10$. Khi thay $z$ bởi $2z$, ta được $3x^2 + 5y^2 - 30z^2 = 0$. Số nguyên tố $3$ chia hết $3$ và $30$, và với $3y$ thay cho $y$, ta được $x^2 + 15y^2 - 10z^2 = 0$. Số nguyên tố $5$ chia hết $15$ và $10$, và với $5x$ thay cho $x$, ta được $5x^2 + 3y^2 - 2z^2 = 0$. Các hệ số $5, 3, -2$ không có nhân tử bình phương và đôi một nguyên tố cùng nhau. Phương trình này có nghiệm $(1, 1, 2)$, nên phương trình đầu cũng có một nghiệm khác không.
2. Tại $2$ và tại $3$. Với $p = 3$, số $-ab = -1$ không phải một bình phương modulo $3$. Với $p = 2$, cho $(x, y, z)$ là một nghiệm trong $\mathbb{Z}_2$ có một số khả nghịch. Nếu $z$ khả nghịch thì $3z^2 \equiv 3 \pmod 4$, nhưng một tổng của hai bình phương là $0$, $1$ hoặc $2$ modulo $4$. Nếu $z$ chẵn thì $x^2 + y^2 \equiv 0 \pmod 4$, nên $x$ và $y$ chẵn, một mâu thuẫn. Trong $\mathbb{R}$ và với mọi số nguyên tố khác, có các nghiệm khác không.
:::

::: answer chk:padl-places
1. Ta có $\operatorname{N}(x) = 5$. Vậy $(x)$ là một nguyên tố $\mathfrak{p}$ có chuẩn $5$, và $\lvert x \rvert_{\mathfrak{p}} = \frac15$. Chỗ vô hạn duy nhất là phức và cho $\lvert 2 + i \rvert^2 = 5$. Mọi giá trị khác là $1$, và tích là $1$.
2. Một trên $\mathbb{Q}_2$, vì $-1 \not\equiv 1 \pmod 8$. Một trên $\mathbb{Q}_3$, vì $-1$ không phải một bình phương modulo $3$. Hai trên $\mathbb{Q}_5$, vì $-1 \equiv 2^2 \pmod 5$. Đây là số các nguyên tố của $\mathbb{Q}(i)$ trên $2$, $3$ và $5$.
3. Trong $\mathbb{Q}_3$ có $a$ với $a^2 = -2$, vì $-2 \equiv 1 \pmod 3$. Vậy $x^4 + 1 = (x^2 - 1)^2 - a^2x^2 = (x^2 + ax - 1)(x^2 - ax - 1)$. Cả hai nhân tử có biệt thức $a^2 + 4 = 2$, không phải một bình phương trong $\mathbb{Q}_3$. Vậy có hai nhân tử bậc $2$. Theo @prop:padl-roots-of-unity, trường $\mathbb{Q}_{17}$ chứa mọi nghiệm của $x^{16} = 1$, nên $x^4 + 1$ có bốn nhân tử bậc $1$.
:::

## Bài tập

::: solution exr:padl-digits
Vì $2 \cdot 1 \equiv 7 \pmod 5$, chữ số đầu là $1$, và $(\frac72 - 1)/5 = \frac12$. Khi đó $\frac12 \equiv 3$, và $(\frac12 - 3)/5 = -\frac12$. Khi đó $-\frac12 \equiv 2$, và $(-\frac12 - 2)/5 = -\frac12$. Vậy các chữ số là $1, 3, 2, 2, 2, \dots$. Kiểm tra: $1 + 3 \cdot 5 + 2 \cdot \frac{25}{1 - 5} = 16 - \frac{25}{2} = \frac72$.
:::

::: solution exr:padl-sizes
$50 = 2 \cdot 5^2$, nên $\lvert 50 \rvert_5 = \frac{1}{25}$ và $\bigl\lvert \frac{3}{50} \bigr\rvert_5 = 25$.
:::

::: solution exr:padl-squares-seven
Các bình phương khác không modulo $7$ là $1, 2, 4$. Theo @prop:padl-squares, chỉ $2$ là một bình phương trong $\mathbb{Q}_7$.
:::

::: solution exr:padl-geometric
Các tổng riêng là $\frac{1 - 7^n}{1 - 7}$, và $7^n \to 0$. Vậy tổng là $-\frac16$. Theo @thm:padl-expansion, mọi chữ số của nó là $1$.
:::

::: solution exr:padl-seventeen
Vì $17 \equiv 1 \pmod 8$, có một phần tử khả nghịch $x_0 \in \mathbb{Z}_2$ với $x_0^2 = 17$. Cho $x$ là một số nguyên với $x^2 \equiv 17 \pmod{2^k}$. Khi đó $x$ lẻ, và $2^k$ chia hết $(x - x_0)(x + x_0)$. Cả hai nhân tử chẵn, và hiệu $2x_0$ của chúng không chia hết cho $4$. Vậy đúng một nhân tử chia hết cho $4$, nhân tử kia có định giá $1$, và nhân tử thứ nhất chia hết cho $2^{k - 1}$. Điều này nghĩa là $x \equiv \pm x_0 \pmod{2^{k - 1}}$. Ngược lại, các $x$ này là nghiệm. Hai lớp modulo $2^{k - 1}$ khác nhau, vì $2^{k - 1}$ với $k \geq 3$ không chia hết $2x_0$. Mỗi lớp gồm hai lớp modulo $2^k$. Vậy có bốn nghiệm.
:::

::: solution exr:padl-factorials
Ta có $n \cdot n! = (n + 1)! - n!$. Vậy tổng riêng tới $n = m$ là $(m + 1)! - 1$. Vì $m! \to 0$ trong $\mathbb{Q}_p$, giới hạn là $-1$.
:::

::: solution exr:padl-product
Cho $x = \pm\prod_p p^{k_p}$ là cách phân tích, trong đó chỉ hữu hạn $k_p$ khác $0$. Khi đó $\lvert x \rvert_p = p^{-k_p}$, bằng $1$ nếu $k_p = 0$, và $\lvert x \rvert_\infty = \prod_p p^{k_p}$. Tích của tất cả là $1$.
:::

::: solution exr:padl-squares
Cho $x = y^2$ với $y = p^mw$ và một phần tử khả nghịch $w$. Khi đó $k = 2m$ chẵn và $u = w^2$. Với $p$ lẻ, $u$ là một bình phương modulo $p$. Với $p = 2$, ta viết $w = 1 + 2t$, và $w^2 = 1 + 4t(t + 1) \equiv 1 \pmod 8$, vì $t(t + 1)$ chẵn.

Ngược lại, cho $k = 2m$. Chỉ cần chứng tỏ rằng $u$ là một bình phương, vì khi đó $x = (p^m)^2u$ là một bình phương. Cho $f(x) = x^2 - u$. Với $p$ lẻ, cho $a^2 \equiv u \pmod p$. Khi đó $f'(a) = 2a$ khả nghịch, và @thm:padl-hensel cho một nghiệm. Với $p = 2$ và $u \equiv 1 \pmod 8$, ta lấy $a = 1$. Khi đó $\lvert f(1) \rvert_2 \leq \frac18 < \frac14 = \lvert f'(1) \rvert_2^2$, và lại có một nghiệm.

Số các lớp: lớp của $x$ modulo các bình phương được cho bởi $k$ modulo $2$ và bởi lớp của $u$. Với $p$ lẻ, các phần tử khả nghịch có $2$ lớp, vì một nửa các thặng dư khác không modulo $p$ là bình phương. Với $p = 2$, thương của hai phần tử khả nghịch là $1$ modulo $8$ khi và chỉ khi chúng trùng nhau modulo $8$, nên có $4$ lớp, là các lớp của $1, 3, 5, 7$. Điều này cho $4$ và $8$ lớp.
:::

::: solution exr:padl-circle
Cho $x^2 + y^2 = 3$, và chọn $m \geq 0$ sao cho $x' = 3^mx$ và $y' = 3^my$ nằm trong $\mathbb{Z}_3$, với $m$ nhỏ nhất có thể. Khi đó $x'^2 + y'^2 = 3^{2m + 1}$ chia hết cho $3$. Các bình phương modulo $3$ là $0$ và $1$, nên $x'$ và $y'$ cùng chia hết cho $3$. Nếu $m \geq 1$ thì $m$ không phải nhỏ nhất. Nếu $m = 0$ thì $9$ chia hết $x^2 + y^2 = 3$, một mâu thuẫn.
:::

::: solution exr:padl-not-isomorphic
Theo định lý phần dư Trung Hoa, có một số nguyên $r$ không chia hết cho $p$ và thỏa mãn $pr \equiv 1 \pmod q$, hoặc $pr \equiv 1 \pmod 8$ nếu $q = 2$. Cho $n = pr$. Theo @prop:padl-squares, $n$ là một bình phương trong $\mathbb{Q}_q$. Nó không phải một bình phương trong $\mathbb{Q}_p$, vì $v_p(n) = 1$. Một đẳng cấu của các trường đưa $1$ tới $1$ và do đó đưa $n$ tới $n$, và nó đưa các bình phương tới các bình phương. Vậy không có đẳng cấu nào.
:::

::: solution exr:padl-periodic
Cho các chữ số của $x$ tuần hoàn từ hàng $k$ trở đi với chu kỳ $m$. Cho $s$ là số nguyên có $k$ chữ số đầu và $t$ là số nguyên có các chữ số của một chu kỳ. Khi đó
$$ x = s + p^kt(1 + p^m + p^{2m} + \cdots) = s + \frac{p^kt}{1 - p^m} , $$
một số hữu tỉ.

Ngược lại, cho $x = \frac ab$ với các số nguyên $a$, $b > 0$ và $p \nmid b$. Cho $x_0 = x$ và $x_{i + 1} = (x_i - a_i)/p$, trong đó $a_i$ là chữ số với $a_i \equiv x_i \pmod p$. Khi đó $a_0, a_1, \dots$ là các chữ số của $x$. Theo quy nạp, $bx_i$ là một số nguyên: $bx_i - ba_i$ là một số nguyên chia hết cho $p$ trong $\mathbb{Z}_p$, nên nó chia hết cho $p$ trong $\mathbb{Z}$. Cho $M = \max(\lvert a \rvert, b)$ với giá trị tuyệt đối thông thường. Nếu $\lvert bx_i \rvert \leq M$ thì $\lvert bx_{i + 1} \rvert \leq (M + (p - 1)b)/p \leq M$. Vậy các số nguyên $bx_i$ chỉ nhận hữu hạn giá trị, và có $i < j$ với $x_i = x_j$. Mỗi $x_i$ xác định số tiếp theo và chữ số $a_i$. Vậy các chữ số tuần hoàn từ hàng $i$ trở đi.
:::

::: solution exr:padl-equivalent
Giả sử phần 3 đúng, và cho $x \in F$. Nếu $\lvert x \rvert_1 > 1$ thì $\lvert 1/x \rvert_1 < 1$, nên $\lvert x \rvert_2 > 1$. Vì giá trị tuyệt đối thứ nhất không tầm thường, có $y$ với $\lvert y \rvert_1 > 1$, và khi đó $\lvert y \rvert_2 > 1$.

Cho $x \neq 0$ và cho $t$ là số thực với $\lvert x \rvert_1 = \lvert y \rvert_1^t$. Cho $\frac mn > t$ với các số nguyên $m$ và $n > 0$. Khi đó $\lvert x^ny^{-m} \rvert_1 < 1$. Vậy $\lvert x^ny^{-m} \rvert_2 < 1$, và $\lvert x \rvert_2 < \lvert y \rvert_2^{m/n}$. Với $\frac mn < t$, ta được $\lvert x \rvert_2 > \lvert y \rvert_2^{m/n}$ theo cùng cách. Vậy $\lvert x \rvert_2 = \lvert y \rvert_2^t$ với cùng $t$. Cho $s = \log\lvert y \rvert_1/\log\lvert y \rvert_2 > 0$. Khi đó $\lvert x \rvert_1 = \lvert y \rvert_1^t = \lvert y \rvert_2^{st} = \lvert x \rvert_2^s$. Số $s$ không phụ thuộc vào $x$.
:::

::: solution exr:padl-quadratic-extensions
Một mở rộng bậc hai của một trường có đặc số $0$ là $\mathbb{Q}_p(\sqrt d)$, trong đó $d \in \mathbb{Q}_p^\times$ không phải một bình phương. Giả sử $\mathbb{Q}_p(\sqrt d)$ chứa một căn bậc hai của $d'$, trong đó $d'$ không phải một bình phương. Khi đó $d' = (u + w\sqrt d)^2$ với $u, w \in \mathbb{Q}_p$, nên $2uw = 0$. Vì $d'$ không phải một bình phương, $w \neq 0$ và $u = 0$, và $d' = dw^2$. Ngược lại, nếu $d' = dw^2$ thì hai trường là một. Vậy các mở rộng bậc hai tương ứng với các lớp của $\mathbb{Q}_p^\times$ modulo các bình phương, trừ lớp của $1$. Theo @prop:padl-squares, có $4 - 1 = 3$ mở rộng với $p$ lẻ và $8 - 1 = 7$ mở rộng với $p = 2$.
:::

::: solution exr:padl-density
*Các số nguyên.* Cho $x_p \in \mathbb{Z}_p$ với $p \in S$ và cho $k \geq 1$. Theo @prop:padl-ring, có các số nguyên $c_p \equiv x_p \pmod{p^k}$. Theo định lý phần dư Trung Hoa, có một số nguyên $c$ với $c \equiv c_p \pmod{p^k}$ với mọi $p \in S$. Vậy $\lvert c - x_p \rvert_p \leq p^{-k}$ với mọi $p \in S$.

*Các số hữu tỉ.* Cho $x_\infty \in \mathbb{R}$, $x_p \in \mathbb{Q}_p$ với $p \in S$, và $\varepsilon > 0$. Cho $D = \prod_{p \in S}p^m$ với $m$ đủ lớn để $Dx_p \in \mathbb{Z}_p$ với mọi $p \in S$. Theo phần thứ nhất, có một số nguyên $c$ gần $Dx_p$ tới mức $\lvert \frac cD - x_p \rvert_p < \varepsilon$ với mọi $p \in S$. Cho $N = \prod_{p \in S}p^k$ với $p^{-k} < \varepsilon$ với mọi $p \in S$, và cho $\ell$ là một số nguyên tố không thuộc $S$. Với mọi số nguyên $i \geq 0$ và $j$, số $Nj/\ell^i$ có $\lvert Nj/\ell^i \rvert_p < \varepsilon$ với $p \in S$. Với $i$ cố định, các số này cách đều nhau một khoảng $N/\ell^i$ trên đường thẳng thực, và khoảng này nhỏ hơn $\varepsilon$ với $i$ lớn. Vậy có $j$ sao cho $y = \frac cD + \frac{Nj}{\ell^i}$ thỏa mãn $\lvert y - x_\infty \rvert_\infty < \varepsilon$. Theo bất đẳng thức tam giác mạnh, $\lvert y - x_p \rvert_p < \varepsilon$ với mọi $p \in S$.
:::

::: solution exr:padl-exponential
Với $x = 0$, chuỗi hội tụ. Cho $x \neq 0$ và $v = v_p(x)$. Cho $s_p(n)$ là tổng các chữ số của $n$ trong cơ số $p$. Theo @thm:cheb-legendre-formula của T1
$$ v_p\Bigl(\frac{x^n}{n!}\Bigr) = nv - \frac{n - s_p(n)}{p - 1} = n\Bigl(v - \frac{1}{p - 1}\Bigr) + \frac{s_p(n)}{p - 1} . $$
Nếu $v > \frac{1}{p - 1}$ thì số này tiến tới $\infty$. Vậy các số hạng tiến tới $0$, và chuỗi hội tụ theo @lem:padl-terms. Nếu $v \leq \frac{1}{p - 1}$ thì với $n = p^k$, giá trị nhiều nhất là $\frac{1}{p - 1}$, vì $s_p(p^k) = 1$. Vậy các số hạng không tiến tới $0$, và chuỗi phân kỳ. Điều kiện $v > \frac{1}{p - 1}$ là $\lvert x \rvert_p < p^{-1/(p - 1)}$. Với $p$ lẻ, điều này nghĩa là $x \in p\mathbb{Z}_p$, và với $p = 2$, nó nghĩa là $x \in 4\mathbb{Z}_2$.
:::

::: solution exr:padl-skolem
Cho $z_m$ là cột có các phần tử $u_m, \dots, u_{m + d - 1}$. Hệ thức truy hồi cho $z_{m + 1} = Az_m$ với một ma trận nguyên $A$, có $d - 1$ hàng đầu dịch các phần tử và hàng cuối là $(c_d, \dots, c_1)$. Định thức của nó là $\pm c_d \neq 0$. Với $w = (1, 0, \dots, 0)$, ta có $u_m = wA^mz_0$.

Cho $p$ là một số nguyên tố lẻ không chia hết $c_d$. Khi đó $A$ modulo $p$ là một phần tử của nhóm hữu hạn $\mathrm{GL}_d(\mathbb{F}_p)$. Vậy có $M \geq 1$ với $A^M = I + pB$, trong đó $B$ là một ma trận nguyên. Cho $0 \leq r < M$. Với $s \geq 0$, ta có
$$ u_{r + Ms} = wA^r(I + pB)^sz_0 = \sum_{k \geq 0}\binom sk p^kb_k , \qquad b_k = wA^rB^kz_0 \in \mathbb{Z} . $$
Số hạng thứ $k$ là một đa thức theo $s$, và các hệ số của nó là các số nguyên chia cho $k!$ và nhân với $p^k$. Định giá của chúng ít nhất là $k - \frac{k - 1}{p - 1} \geq \frac k2$ với $k \geq 1$, vì $p \geq 3$. Vậy theo @lem:padl-terms, ta có thể sắp xếp tổng theo các lũy thừa của $s$, như trong chứng minh của @thm:padl-nagell. Kết quả là một chuỗi lũy thừa $f_r(s)$ với các hệ số trong $\mathbb{Z}_p$ tiến tới $0$, và $f_r(s) = u_{r + Ms}$ với mọi số nguyên $s \geq 0$.

Nếu mọi hệ số của $f_r$ là $0$ thì $u_m = 0$ với mọi $m$ trong $\{r, r + M, r + 2M, \dots\}$. Nếu không, @thm:padl-strassmann nói rằng $f_r$ có hữu hạn không điểm, nên chỉ hữu hạn $m \equiv r \pmod M$ có $u_m = 0$. Có $M$ giá trị của $r$, và điều này chứng minh khẳng định.
:::

::: solution exr:padl-compute
Hàm `Root` của @alg:padl-newton với $f(x) = x^2 - 2$, $a = 3$, $p = 7$ và $n = 100$ cho nghiệm modulo $7^{100}$. Các chữ số từ hàng thấp nhất trở đi là:

| Các hàng | | |
| --- | --- | --- |
| 0 tới 19 | $3126121246$ | $6211021146$ |
| 20 tới 39 | $1326635563$ | $4501630462$ |
| 40 tới 59 | $4464244261$ | $3413142660$ |
| 60 tới 79 | $3551120661$ | $1244423663$ |
| 80 tới 99 | $6144221305$ | $6636114520$ |

Các chữ số $0, 1, \dots, 6$ xuất hiện $7$, $20$, $16$, $12$, $17$, $7$ và $21$ lần. Bài kiểm thử của gói chương trình bình phương kết quả và so sánh nó với $2$ modulo $7^{100}$.
:::

::: solution exr:padl-lean
Nếu $x$, $y$ hoặc $x + y$ là $0$ thì khẳng định đúng. Nếu không, $\lvert x \rvert_p = p^{-v_p(x)}$, và các lũy thừa của $p$ đơn điệu theo số mũ.

```lean
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.NumberTheory.Padics.PadicNorm

example (p : ℕ) [Fact p.Prime] (x y : ℚ) :
    padicNorm p (x + y) ≤ max (padicNorm p x) (padicNorm p y) := by
  rcases eq_or_ne x 0 with rfl | hx
  · simp
  rcases eq_or_ne y 0 with rfl | hy
  · simp
  rcases eq_or_ne (x + y) 0 with h | h
  · rw [h, padicNorm.zero]
    exact le_max_of_le_left (padicNorm.nonneg x)
  have hp : (1 : ℚ) ≤ p := by exact_mod_cast (Fact.out : p.Prime).one_lt.le
  have hv := padicValRat.min_le_padicValRat_add (p := p) h
  rw [padicNorm.eq_zpow_of_ne_zero h, padicNorm.eq_zpow_of_ne_zero hx,
    padicNorm.eq_zpow_of_ne_zero hy, le_max_iff]
  rcases min_le_iff.mp hv with h1 | h1
  · exact Or.inl (zpow_le_zpow_right₀ hp (neg_le_neg h1))
  · exact Or.inr (zpow_le_zpow_right₀ hp (neg_le_neg h1))
```
:::
