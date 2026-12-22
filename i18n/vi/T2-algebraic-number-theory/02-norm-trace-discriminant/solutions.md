---
title: "Lời giải"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/solutions.md
source_hash: "612048c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nrmd-opening
1. Với $z = r + s\sqrt5$ các vết là $\operatorname{Tr}(z) = 2r$ và $\operatorname{Tr}(z\sqrt5) = 10s$. Vậy $r$ là một bội của $\tfrac12$ và $s$ là một bội của $\tfrac1{10}$, còn lại $2 \cdot 10 = 20$ số. Các số nguyên trong đó là $0$ và $\frac{1 + \sqrt5}{2}$, vì $\mathcal{O}_K = \mathbb{Z}\bigl[\frac{1 + \sqrt5}{2}\bigr]$ (A7, @prop:intx-quadratic).
2. Theo định nghĩa $3b = 1 + \theta + \theta^2$. Hãy trừ đi $b$.
3. Số $283$ là một số nguyên tố, nên nó không có nhân tử chính phương nào lớn hơn $1$. Nếu danh sách bỏ sót một số nguyên, thì một số chính phương $m^2$ với $m > 1$ sẽ chia hết $283$. Vậy đoạn văn đó gợi ý rằng danh sách là một cơ sở của $\mathcal{O}_K$. Chứng minh là @cor:nrmd-squarefree.
:::

::: answer chk:nrmd-norm
1. Trong $\mathbb{Q}(\sqrt7)$ chuẩn là $4 - 7 = -3$ và vết là $4$. Trường $\mathbb{Q}(\sqrt7, i)$ có bậc 2 trên $\mathbb{Q}(\sqrt7)$, nên chuẩn là $(-3)^2 = 9$ và vết là $2 \cdot 4 = 8$.
2. Có. Chuẩn là $25 - 24 = 1$, và nghịch đảo là $5 - 2\sqrt6$.
3. Chuẩn có tính nhân và $\operatorname{N}(6) = 6^3$. Vậy $\operatorname{N}(6/\alpha) = 216/6 = 36$. Theo @prop:nrmd-units số $6/\alpha$ là một số nguyên của $K$.
4. Theo @eq:nrmd-cubic-form, $\operatorname{N}(1 + \theta) = 1 + 2 = 3$, nên $1 + \theta$ không phải là phần tử khả nghịch. $\operatorname{N}(1 + \theta + \theta^2) = 1 + 2 + 4 - 6 = 1$, nên số này là phần tử khả nghịch. $\operatorname{N}(1 - \theta^2) = 1 - 4 = -3$, nên $1 - \theta^2$ không phải là phần tử khả nghịch.
:::

::: answer chk:nrmd-basis
1. Các vết là $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt{-5}) = 0$ và $\operatorname{Tr}(-5) = -10$, và định thức là $2 \cdot (-10) - 0 = -20$. Ma trận của các phép nhúng có các hàng $(1, \sqrt{-5})$ và $(1, -\sqrt{-5})$. Định thức của nó là $-2\sqrt{-5}$, với bình phương $-20$.
2. Phép đổi cơ sở có định thức $1 \cdot 1 \cdot 2 = 2$. Vậy biệt thức là $4 \cdot (-23) = -92$.
3. Diện tích là $\sqrt{\operatorname{disc}(1, \sqrt3)} = \sqrt{12} = 2\sqrt3$.
4. Không. Theo @eq:nrmd-change biệt thức là $5m^2$ với $m = \lvert\det P\rvert$, trong đó $P$ là ma trận nguyên biểu diễn cơ sở theo $1, \omega$. Và $15 = 5m^2$ không có nghiệm trong $\mathbb{Z}$.
:::

::: answer chk:nrmd-polynomial
1. Với $n = 3$, $a = 0$ và $b = -10$ công thức cho $(-1)^3 \cdot 27 \cdot 100 = -2700$.
2. Theo @eq:nrmd-norm-linear, $\operatorname{N}(2 - a) = f(2) = 5$, nên $\operatorname{N}(a - 2) = (-1)^3 \cdot 5 = -5$. Theo cùng cách đó $\operatorname{N}(-1 - a) = f(-1) = -1$ và $\operatorname{N}(a + 1) = 1$. Vậy $a + 1$ là một phần tử khả nghịch, theo @prop:nrmd-units.
3. Các lũy thừa của $a$ và các lũy thừa của $a + 5$ sinh ra cùng một nhóm. Một lý do khác là các hiệu của các nghiệm không thay đổi.
:::

::: answer chk:nrmd-index
1. $\mathbb{Z}[2\sqrt2] = \mathbb{Z} + \mathbb{Z} \cdot 2\sqrt2$ có chỉ số $2$ trong $\mathbb{Z}[\sqrt2]$, và biệt thức của nó là $4 \cdot 8 = 32$.
2. $1125 = 3^2 \cdot 5^3$ có các ước chính phương $1$, $9$, $25$ và $225$. Vậy $d_K$ là một trong các số $1125$, $125$, $45$ và $5$.
3. Với $b$ chẵn, đó là vành $\mathbb{Z}[2i]$, một thứ tự có chỉ số $2$. Tập hợp với $a$ chẵn không phải là một vành có $1$, vì $1$ không nằm trong nó.
4. Cơ sở $1, 2a, 4a^2$ đến từ $1, a, a^2$ qua một ma trận có định thức $8$. Vậy biệt thức tăng $64$ lần, và chỉ số của $2a$ bằng $8$ lần chỉ số của $a$.
:::

::: answer chk:nrmd-finding
1. $1 + 3 + 9 + 27 = 40$.
2. $81 = 3^4$, nên chỉ $3$ có thể chia hết chỉ số. Số $a + 1$ là một nghiệm của $(x - 1)^3 - 3(x - 1) + 1 = x^3 - 3x^2 + 3$, là Eisenstein tại $3$. Theo @lem:nrmd-eisenstein, $3$ không chia hết chỉ số của $\mathbb{Z}[a + 1] = \mathbb{Z}[a]$.
3. $17 \equiv -1 \pmod 9$, với $h = 17$ và $k = 1$. Cơ sở là $1, \theta, (1 - \theta + \theta^2)/3$, và $d_K = -3 \cdot 17^2 = -867$.
4. Với $m$ không có nhân tử bình phương và $m \not\equiv \pm1 \pmod 9$. Trong trường hợp 1 chỉ số của $\theta$ là $k$, và trong trường hợp 2 nó là $3k$.
:::

::: answer chk:nrmd-stickelberger
1. Đa thức $x^5 - 2$ có một nghiệm thực, nên $r_1 = 1$ và $r_2 = 2$. Dấu là dương.
2. $r_2$ là lẻ và $2r_2 \le 4$, nên $r_2 = 1$ và $r_1 = 2$. Có hai phép nhúng thực.
3. $152 = 2^3 \cdot 19$, nên chỉ số là $1$ hoặc $2$. Vì $-38 \equiv 2 \pmod 4$, chỉ số là lẻ. Vậy nó là $1$.
4. Với các nghiệm $a_1, a_2, a_3$, tổng $P + N$ là $(a_1 + a_2 + a_3)(a_1a_2 + a_1a_3 + a_2a_3) - 3a_1a_2a_3$. Nhân tử thứ nhất bằng $0$, và tích của các nghiệm là $-c$. Vậy $P + N = 3c$.
:::

::: answer chk:nrmd-composite
1. Các biệt thức $5$ và $13$ nguyên tố cùng nhau, và bậc là $4$ vì $\sqrt{13} \notin \mathbb{Q}(\sqrt5)$. Với $\omega = \frac{1 + \sqrt5}{2}$ và $\omega' = \frac{1 + \sqrt{13}}{2}$, một cơ sở nguyên là $1, \omega, \omega', \omega\omega'$. Biệt thức là $5^2 \cdot 13^2 = 4225$.
2. Các bậc $3$ và $2$ nguyên tố cùng nhau, nên bậc là $6$ (A5, @prop:fext-compositum-degree). Các biệt thức $-108$ và $5$ nguyên tố cùng nhau. Vậy $d = (-108)^2 \cdot 5^3 = 1458000$.
3. Các biệt thức $-4$ và $12$ có nhân tử chung $4$. Trường này cũng chứa $\sqrt{-3}$, và $\mathbb{Q}(\sqrt{-3})$ có biệt thức $-3$. Các trường con $\mathbb{Q}(i)$ và $\mathbb{Q}(\sqrt{-3})$ thỏa các giả thiết, và biệt thức là $(-4)^2 \cdot (-3)^2 = 144$.
:::

## Bài tập

::: solution exr:nrmd-one-plus
Với $a = b = 1$ và $c = 0$ trong @eq:nrmd-cubic-form, $\operatorname{N}(1 + \theta) = 1 + 2 = 3$. Vết là $\operatorname{Tr}(1) + \operatorname{Tr}(\theta) = 3 + 0 = 3$.

Số $y = 1 + \theta$ thỏa $(y - 1)^3 = 2$, tức là $y^3 - 3y^2 + 3y - 3 = 0$. Đây là đa thức tối tiểu, vì $y$ sinh ra $K$ và có bậc 3. Tổng của các nghiệm là $3$, và tích của chúng là $3$.
:::

::: solution exr:nrmd-not-defined
1. Trường có bậc 2, nên một cơ sở có hai phần tử, và định nghĩa chỉ dành cho một cơ sở. Ba số này phụ thuộc tuyến tính: $5 = 5 \cdot 1$.
2. Ma trận các vết là ma trận đường chéo, với các phần tử $\operatorname{Tr}(1) = 2$ và $\operatorname{Tr}(75) = 150$, vì $\operatorname{Tr}(5\sqrt3) = 0$. Vậy biệt thức là $300$. Ở đây $d_K = 12$, vì $3 \equiv 3 \pmod 4$. Vậy $300 = 5^2 \cdot 12$, và chỉ số là $5$.
:::

::: solution exr:nrmd-cubic-formula
Với $n = 3$ dấu là $(-1)^3$, và $\operatorname{disc}(x^3 + ax + b) = -(27b^2 + 4a^3) = -4a^3 - 27b^2$. Trong công thức của A5 cho $x^3 + a'x^2 + b'x + c'$ ta đặt $a' = 0$, $b' = a$, $c' = b$. Các số hạng có $a'$ triệt tiêu, và còn lại $-4a^3 - 27b^2$.

Với $x^3 - 3x + b$ biệt thức là $108 - 27b^2 = 27(4 - b^2)$. Nó dương với $b = -1$, $0$ và $1$. Với $b = \pm 2$ nó bằng $0$.
:::

::: solution exr:nrmd-unit-test
Chuẩn của $2 + \sqrt3$ là $4 - 3 = 1$. Vậy nó là một phần tử khả nghịch, với nghịch đảo $2 - \sqrt3$. Chuẩn của $1 + \sqrt3$ là $1 - 3 = -2$, nên nó không phải là phần tử khả nghịch. Nghịch đảo $\frac{\sqrt3 - 1}{2}$ của nó có chuẩn $-\tfrac12$, nên không phải là một số nguyên của trường.
:::

::: solution exr:nrmd-units
1. Cho $\sigma_1, \dots, \sigma_n$ là các phép nhúng của $K$, trong đó $\sigma_1$ là phép bao hàm $K \subset \mathbb{C}$. Theo @eq:nrmd-absolute, $\operatorname{N}(\alpha)/\alpha = \sigma_2(\alpha) \cdots \sigma_n(\alpha)$. Mỗi $\sigma_i(\alpha)$ là một nghiệm của đa thức monic có hệ số nguyên của $\alpha$, nên tích là một số nguyên đại số. Với $n = 1$ tích là rỗng và bằng $1$. Vế trái nằm trong $K$, vì $\operatorname{N}(\alpha) \in \mathbb{Q}$ và $\alpha \in K$ khác $0$. Vậy $\operatorname{N}(\alpha)/\alpha \in \mathcal{O}_K$.
2. Cho $\alpha\beta = 1$ với $\alpha, \beta \in \mathcal{O}_K$. Khi đó $\operatorname{N}(\alpha)\operatorname{N}(\beta) = \operatorname{N}(1) = 1$, và cả hai nhân tử nằm trong $\mathbb{Z}$. Vậy $\operatorname{N}(\alpha)$ là $1$ hoặc $-1$.
3. Cho $\operatorname{N}(\alpha) = e$ với $e = 1$ hoặc $e = -1$. Theo phần 1, $e/\alpha$ nằm trong $\mathcal{O}_K$, và $1/\alpha = e \cdot (e/\alpha)$ cũng vậy.
:::

::: solution exr:nrmd-biquadratic
1. Tự đẳng cấu cố định $\sqrt2$ và đổi dấu $\sqrt3$ cũng đổi dấu $\sqrt6$. Vậy vết của $\alpha$ xuống $\mathbb{Q}(\sqrt2)$ là $2a + 2b\sqrt2$. Theo cùng cách đó, các vết xuống $\mathbb{Q}(\sqrt3)$ và $\mathbb{Q}(\sqrt6)$ là $2a + 2c\sqrt3$ và $2a + 2d\sqrt6$. Chúng là các số nguyên của các trường này theo @prop:nrmd-embeddings, và các vành số nguyên là $\mathbb{Z}[\sqrt2]$, $\mathbb{Z}[\sqrt3]$ và $\mathbb{Z}[\sqrt6]$. Vậy $2a, 2b, 2c, 2d \in \mathbb{Z}$.
2. Viết $A = 2a$, $B = 2b$, $C = 2c$, $D = 2d$. Chuẩn xuống $\mathbb{Q}(\sqrt2)$ là
$$ (a + b\sqrt2)^2 - 3(c + d\sqrt2)^2 = \tfrac14\bigl( A^2 + 2B^2 - 3C^2 - 6D^2 \bigr) + \tfrac12\bigl( AB - 3CD \bigr)\sqrt2 , $$
và nó nằm trong $\mathbb{Z}[\sqrt2]$. Vậy $A^2 + 2B^2 - 3C^2 - 6D^2 \equiv 0 \pmod 4$ và $AB \equiv CD \pmod 2$. Điều kiện thứ nhất modulo $2$ cho $A \equiv C$. Giả sử cả hai đều lẻ. Khi đó $B \equiv D \pmod 2$ theo điều kiện thứ hai, nên $2B^2 - 6D^2 \equiv 2(B^2 + D^2) \equiv 0 \pmod 4$. Nhưng $A^2 - 3C^2 \equiv 1 - 3 \equiv 2 \pmod 4$, mâu thuẫn. Vậy $A$ và $C$ đều chẵn, và $a, c \in \mathbb{Z}$. Khi đó điều kiện thứ nhất cho $2B^2 - 6D^2 \equiv 0 \pmod 4$, nên $B \equiv D \pmod 2$.
3. Cho $\beta = \frac{\sqrt2 + \sqrt6}{2}$. Theo phần 2 ta có thể viết
$$ \alpha = a + c\sqrt3 + \frac{B\sqrt2 + D\sqrt6}{2} = a + \frac{B - D}{2}\sqrt2 + c\sqrt3 + D\beta $$
với các hệ số nguyên. Bốn số $1, \sqrt2, \sqrt3, \beta$ là các số nguyên của trường, vì $\beta$ là một nghiệm của $x^4 - 4x^2 + 1$. Chúng độc lập tuyến tính trên $\mathbb{Q}$. Vậy chúng là một cơ sở nguyên.
:::

::: solution exr:nrmd-minus-283
Modulo $2$ đa thức là $x^4 + x + 1$. Nó không có nghiệm trong $\mathbb{F}_2$. Đa thức bậc hai bất khả quy duy nhất trên $\mathbb{F}_2$ là $x^2 + x + 1$, và bình phương của nó là $x^4 + x^2 + 1$. Vậy $x^4 + x + 1$ bất khả quy, và $x^4 - x - 1$ bất khả quy trên $\mathbb{Q}$ (A4, @thm:irrt-mod-p).

Theo @eq:nrmd-trinomial với $n = 4$ và $a = b = -1$, biệt thức là $(-1)^6(256 \cdot (-1) - 27) = -283$. Số $283$ là số nguyên tố, vì $2, 3, 5, 7, 11, 13$ không chia hết nó và $17^2 = 289$. Vậy biệt thức không có nhân tử bình phương, và theo @cor:nrmd-squarefree $\mathcal{O}_K = \mathbb{Z}[a]$ và $d_K = -283$.

Dấu là âm, nên $r_2$ là lẻ theo @prop:nrmd-sign. Vì $r_1 + 2r_2 = 4$, ta có $r_2 = 1$ và $r_1 = 2$. Đa thức có hai nghiệm thực.
:::

::: solution exr:nrmd-sign
Sắp thứ tự các phép nhúng sao cho $\sigma_1, \dots, \sigma_{r_1}$ là thực và các phép nhúng khác tạo thành $r_2$ cặp phép nhúng liên hợp phức. Các phần tử của $\overline{S}$ là $\overline{\sigma_i(w_j)}$. Vậy $\overline{S}$ đến từ $S$ khi ta đổi chỗ hai hàng của mỗi cặp. Mỗi lần đổi chỗ làm đổi dấu của định thức, và $\overline{\det S} = \det\overline{S} = (-1)^{r_2}\det S$.

Số $\det S$ khác $0$, vì bình phương của nó là biệt thức của một cơ sở. Nếu $r_2$ chẵn, thì $\det S$ là thực, và bình phương của nó dương. Nếu $r_2$ lẻ, thì $\overline{\det S} = -\det S$, nên $\det S = iy$ với một số thực $y \neq 0$, và bình phương $-y^2$ của nó âm. Theo @prop:nrmd-square bình phương này là $\operatorname{disc}(w_1, \dots, w_n)$. Một cơ sở nguyên cho phát biểu về $d_K$.
:::

::: solution exr:nrmd-one-minus-zeta
1. Đa thức tối tiểu của $\zeta$ là $\Phi_5(x) = x^4 + x^3 + x^2 + x + 1$. Theo @eq:nrmd-norm-linear, $\operatorname{N}(1 - \zeta) = \Phi_5(1) = 5$.
2. Thương là $1 + \zeta$, một số nguyên của $K$. Theo @eq:nrmd-norm-linear, $\operatorname{N}(-1 - \zeta) = \Phi_5(-1) = 1$, và bậc là chẵn, nên $\operatorname{N}(1 + \zeta) = 1$. Theo @prop:nrmd-units nó là một phần tử khả nghịch. Từ $\Phi_5(\zeta) = 0$ ta được
$$ (1 + \zeta)(\zeta + \zeta^3) = \zeta + \zeta^2 + \zeta^3 + \zeta^4 = -1 , $$
nên nghịch đảo là $-\zeta - \zeta^3$.
3. Theo phần 1, $5 = (1 - \zeta)(1 - \zeta^2)(1 - \zeta^3)(1 - \zeta^4)$. Mỗi thương $(1 - \zeta^j)/(1 - \zeta) = 1 + \zeta + \dots + \zeta^{j-1}$ với $1 \le j \le 4$ là một số nguyên của $K$. Chuẩn của nó là $5/5 = 1$, vì $1 - \zeta^j$ là một liên hợp của $1 - \zeta$. Vậy nó là một phần tử khả nghịch, và $5 = (1 - \zeta)^4u$ với một phần tử khả nghịch $u$.
:::

::: solution exr:nrmd-cube-root-12
Số $\theta' = \theta^2/2$ thỏa $\theta'^3 = 144/8 = 18$, nên nó là một số nguyên của $K$. Cho $\Lambda = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta'$. Biệt thức của $1, \theta, \theta^2$ là $-27 \cdot 144$ theo @eq:nrmd-trinomial, nên biệt thức của $1, \theta, \theta'$ là $-27 \cdot 144/4 = -972 = -2^2 \cdot 3^5$. Chỉ $2$ và $3$ có thể chia hết chỉ số của $\Lambda$.

Đa thức $x^3 - 12$ là Eisenstein tại $3$, nên $3$ không chia hết chỉ số của $\mathbb{Z}[\theta]$. Vì $\theta^2 = 2\theta'$, vành $\mathbb{Z}[\theta]$ nằm trong $\Lambda$, và $3$ không chia hết chỉ số của $\Lambda$. Đa thức $x^3 - 18$ là Eisenstein tại $2$, nên $2$ không chia hết chỉ số của $\mathbb{Z}[\theta']$. Vì $\theta'^2 = \theta^4/4 = 3\theta$, vành $\mathbb{Z}[\theta']$ cũng nằm trong $\Lambda$, và $2$ không chia hết chỉ số của $\Lambda$. Vậy chỉ số bằng $1$. Một cơ sở nguyên là $1, \sqrt[3]{12}, \sqrt[3]{18}$, và $d_K = -972$.
:::

::: solution exr:nrmd-trinomial
Theo chứng minh của @prop:nrmd-power-basis, $\operatorname{disc} f = (-1)^{n(n-1)/2}\prod_i f'(a_i)$. Bước đó chỉ dùng cách phân tích của $f(x)$ trên $\mathbb{C}$, nên $f(x)$ không cần bất khả quy. Ta phải chứng tỏ rằng
$$ \prod_{i=1}^n f'(a_i) = n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n . $$

1. Nếu $b \neq 0$, thì $0$ không phải là một nghiệm. Từ $a_i^n = -a\,a_i - b$ ta được
$$ a_if'(a_i) = na_i^n + a\,a_i = -na\,a_i - nb + a\,a_i = -(n - 1)a\,a_i - nb . $$
2. Cho $a \neq 0$ và $b \neq 0$, và đặt $c = (n - 1)a$. Khi đó
$$ \prod_i a_if'(a_i) = \prod_i c\Bigl( -\frac{nb}{c} - a_i \Bigr) = c^n f\Bigl( -\frac{nb}{c} \Bigr) = (-1)^nn^nb^n - \frac{ac^n nb}{c} + c^nb . $$
Vì $a/c = 1/(n - 1)$, hai số hạng cuối là $c^nb\bigl(1 - \frac{n}{n-1}\bigr) = -\frac{c^nb}{n-1} = -(n - 1)^{n-1}a^nb$. Tích của các nghiệm là $(-1)^nb$. Ta chia cho nó và được $n^nb^{n-1} - (-1)^n(n - 1)^{n-1}a^n$, như mong muốn. Với $a = 0$ tích của các số $-nb$ là $(-1)^nn^nb^n$, và phép chia cho $n^nb^{n-1}$.
3. Cho $b = 0$, nên $f(x) = x(x^{n-1} + a)$. Một nghiệm là $0$, với $f'(0) = a$. Điều này cũng đúng với $n = 2$. $n - 1$ nghiệm còn lại thỏa $a_i^{n-1} = -a$, nên $f'(a_i) = na_i^{n-1} + a = -(n - 1)a$. Tích là $a \cdot (-1)^{n-1}(n - 1)^{n-1}a^{n-1}$, là công thức với $b = 0$.
:::

::: solution exr:nrmd-pure-cubic
Ta có $\theta'^2 = \theta^4/k^2 = m\theta/k^2 = h\theta$ và $\theta\theta' = m/k = hk$ và $\theta^2 = k\theta'$. Cả ba số $1, \theta, \theta'$ là các số nguyên của $K$, vì $\theta'^3 = h\theta\theta' = h^2k$. Chúng độc lập tuyến tính.

1. Các vết của $\theta$ và $\theta'$ bằng $0$. Vậy ma trận gồm vết của các tích là
$$ \begin{pmatrix} 3 & 0 & 0 \\ 0 & 0 & 3hk \\ 0 & 3hk & 0 \end{pmatrix} , \qquad \text{với định thức } -27h^2k^2 . $$
2. Các công thức ở trên cho thấy $\Lambda$ là một vành, nên nó chứa $\mathbb{Z}[\theta]$ và $\mathbb{Z}[\theta']$. Cho $p \mid h$. Khi đó $p \nmid k$, và $p$ chia hết $hk^2$ đúng một lần. Vậy $x^3 - hk^2$ là Eisenstein tại $p$, và $p$ không chia hết $[\mathcal{O}_K : \mathbb{Z}[\theta]]$ theo @lem:nrmd-eisenstein. Chỉ số của $\Lambda$ là một ước của chỉ số này. Nếu $p \mid k$, cùng lập luận đó đúng với $\theta'$ và $x^3 - h^2k$.
3. Ta có $(x + m)^3 - m = x^3 + 3mx^2 + 3m^2x + (m^3 - m)$. Số nguyên tố $3$ chia hết ba hệ số thấp hơn, vì $m^3 \equiv m \pmod 3$. Nếu $3 \nmid m$, thì $m^3 \equiv 1$ hoặc $-1 \pmod 9$, tùy theo $m \equiv 1$ hoặc $-1 \pmod 3$. Vậy $9 \mid m^3 - m$ khi và chỉ khi $m \equiv \pm1 \pmod 9$. Trong mọi trường hợp khác đa thức là Eisenstein tại $3$.

   *Trường hợp 1.* Cho $m \not\equiv \pm1 \pmod 9$. Các số nguyên tố có thể chia hết chỉ số của $\Lambda$ là $3$ và các số nguyên tố của $hk$. Nếu $3 \mid m$, thì phần 2 loại trừ tất cả chúng. Nếu $3 \nmid m$, thì đa thức của $\theta - m$ là Eisenstein tại $3$, nên $3$ không chia hết chỉ số của $\mathbb{Z}[\theta - m] = \mathbb{Z}[\theta]$. Vậy chỉ số bằng $1$, và $d_K = -27h^2k^2$.
4. *Trường hợp 2.* Cho $m \equiv \varepsilon \pmod 9$. Khi đó $\eta^3 = \varepsilon m \equiv 1 \pmod 9$, và $t$ là một số nguyên. Đặt $u = \eta - 1$, nên $(1 + u)^3 = 1 + 9t$, tức là $u^3 + 3u^2 + 3u = 9t$. Với $u^2 = 3\nu$ điều này trở thành $3\nu u + 9\nu + 3u = 9t$, hay $u(\nu + 1) = 3(t - \nu)$. Bình phương của phương trình này là $3\nu(\nu + 1)^2 = 9(t - \nu)^2$. Ta chia cho $3$ và gom lại:
$$ \nu^3 + 2\nu^2 + \nu = 3t^2 - 6t\nu + 3\nu^2 , \qquad \nu^3 - \nu^2 + (1 + 6t)\nu - 3t^2 = 0 . $$
Vậy $\nu$ là một số nguyên của $K$, và số sau cũng vậy:
$$ k(\nu + \eta) = \frac{k(1 + \eta + \eta^2)}{3} = \frac{k + \varepsilon k\theta + k^2\theta'}{3} , $$
vì $\eta^2 = \theta^2 = k\theta'$. Bây giờ $3 \nmid k$, nên $k^2 - 1$ chia hết cho $3$. Ta trừ đi $\frac{k^2 - 1}{3}\theta'$ và tìm được số nguyên
$$ \beta = \frac{k + \varepsilon k\theta + \theta'}{3} . $$
Dàn $\Lambda'$ với cơ sở $1, \theta, \beta$ chứa $\theta' = 3\beta - k - \varepsilon k\theta$, nên nó chứa $\Lambda$. Phép đổi từ $1, \theta, \theta'$ sang $1, \theta, \beta$ có định thức $\tfrac13$, nên $\operatorname{disc}(1, \theta, \beta) = -27h^2k^2/9 = -3h^2k^2$. Các số nguyên tố của $hk$ không chia hết chỉ số của $\Lambda'$, vì chỉ số này chia hết chỉ số của $\Lambda$. Số nguyên tố $3$ không chia hết nó, vì $3 \nmid hk$ và do đó $9 \nmid 3h^2k^2$. Vậy chỉ số bằng $1$. Đây là phần 2 của mệnh đề, vì $\theta' = \theta^2/k$.
:::

::: solution exr:nrmd-no-sum
1. Viết $a = p + yi$ và $b = q + z\omega$ với $p, y, q, z$ hữu tỉ. Khi đó $\alpha = (p + q) + yi + z\omega$. Các tọa độ của nó trong cơ sở nguyên $1, i, \omega, i\omega$ là $p + q$, $y$, $z$ và $0$. Vậy chúng là số nguyên.
2. Các liên hợp của $\alpha$ đến từ các dấu của $i$ và $\sqrt5$. Sáu hiệu của chúng, sai khác dấu, là $2yi$ hai lần, $z\sqrt5$ hai lần, và $z\sqrt5 + 2yi$ cùng $z\sqrt5 - 2yi$ mỗi số một lần. Tích của hai số cuối là $5z^2 + 4y^2$. Vậy biệt thức là
$$ (2yi)^4 (z\sqrt5)^4 (4y^2 + 5z^2)^2 = 16y^4 \cdot 25z^4 \cdot (4y^2 + 5z^2)^2 = 400\,\bigl(y^2z^2(4y^2 + 5z^2)\bigr)^2 . $$
Nếu $y = 0$ hoặc $z = 0$, thì nó bằng $0$ và $\alpha$ không sinh ra $M$. Ngược lại $y^2 \ge 1$ và $z^2 \ge 1$, và theo @thm:nrmd-index chỉ số của $\alpha$ là $y^2z^2(4y^2 + 5z^2) \ge 9$. Trong cả hai trường hợp $\mathcal{O}_M \neq \mathbb{Z}[\alpha]$.
3. Với $\gamma = i\omega$ ta có $\gamma^2 = -\omega^2 = -\omega - 1$. Số $\omega + 1$ là một nghiệm của $x^2 - 3x + 1$, nên $\gamma$ là một nghiệm của $x^4 + 3x^2 + 1$. Các lũy thừa là $1$, $\gamma = i\omega$, $\gamma^2 = -1 - \omega$ và $\gamma^3 = -i\omega^3 = -i(2\omega + 1) = -i - 2i\omega$. Chúng cho $\omega = -1 - \gamma^2$ và $i = -\gamma^3 - 2\gamma$. Vậy cơ sở nguyên $1, i, \omega, i\omega$ nằm trong $\mathbb{Z}[\gamma]$, và $\mathcal{O}_M = \mathbb{Z}[\gamma]$.
:::

::: solution exr:nrmd-81
1. Các số $1$ và $-1$ không phải là nghiệm, nên $f(x)$ bất khả quy. Theo @eq:nrmd-trinomial biệt thức của nó là $-(27 - 108) = 81 = 3^4$. Số $a + 1$ là một nghiệm của $f(x - 1) = x^3 - 3x^2 + 3$, là Eisenstein tại $3$. Theo @lem:nrmd-eisenstein số nguyên tố $3$ không chia hết chỉ số của $\mathbb{Z}[a + 1] = \mathbb{Z}[a]$, và không số nguyên tố nào khác có thể chia hết nó. Vậy $\mathcal{O}_K = \mathbb{Z}[a]$ và $d_K = 81$.
2. Cho $c = a^2 - 2$. Từ $a^3 = 3a - 1$ ta được $a^4 = 3a^2 - a$. Vậy
$$ c^2 = a^4 - 4a^2 + 4 = -a^2 - a + 4 , \qquad c^3 = c \cdot c^2 = -a^4 - a^3 + 6a^2 + 2a - 8 = 3a^2 - 7 . $$
Do đó $c^3 - 3c + 1 = 3a^2 - 7 - 3a^2 + 6 + 1 = 0$. Các số $a$ và $c$ khác nhau, vì $1, a, a^2$ độc lập tuyến tính. Tổng của các nghiệm bằng $0$, nên nghiệm thứ ba là $-a - c = 2 - a - a^2$. Cả ba nghiệm nằm trong $K$. Vậy $K$ là trường phân rã của $f(x)$, và nó là một mở rộng Galois của $\mathbb{Q}$ (A5, @thm:ftgt-galois-equiv).
3. Nếu $K$ là Galois bậc $3$, thì nhóm là nhóm cyclic cấp $3$. Cho $w_1, w_2, w_3$ là một cơ sở nguyên và $D = \det(\sigma_i(w_j))$, trong đó các $\sigma_i$ là các phần tử của nhóm. Mỗi $\tau$ trong nhóm hoán vị các $\sigma_i$ bằng một hoán vị có cấp $1$ hoặc $3$, là hoán vị chẵn. Vậy $\tau(D) = D$ với mọi $\tau$, và $D \in \mathbb{Q}$. Nó cũng là một số nguyên đại số, nên $D \in \mathbb{Z}$, và $d_K = D^2$.
:::

::: solution exr:nrmd-zeta-9
Bậc là $6$, và ta lấy đạo hàm của $(x^3 - 1)\Phi_9(x) = x^9 - 1$ rồi đặt $x = \zeta$. Điều này cho $(\zeta^3 - 1)\Phi_9'(\zeta) = 9\zeta^8$. Bây giờ ta lấy chuẩn. $\operatorname{N}(9) = 9^6 = 3^{12}$. $\operatorname{N}(\zeta) = \Phi_9(0) = 1$, vì bậc là chẵn. Số $\zeta^3$ là một căn nguyên thủy bậc ba của đơn vị. Trường $\mathbb{Q}(\zeta^3)$ của nó có bậc $2$, và ở đó $\zeta^3 - 1$ có chuẩn $\Phi_3(1) = 3$. Vậy theo công thức cho tháp của @prop:nrmd-embeddings chuẩn của nó từ $\mathbb{Q}(\zeta)$ là $3^3$. Do đó
$$ \operatorname{N}\bigl(\Phi_9'(\zeta)\bigr) = \frac{3^{12}}{3^3} = 3^9 = 19683 . $$
Dấu trong @eq:nrmd-power-basis là $(-1)^{6 \cdot 5/2} = -1$. Vậy biệt thức là $-19683$.

Chỉ $3$ có thể chia hết chỉ số. Đa thức
$$ \Phi_9(x + 1) = (x + 1)^6 + (x + 1)^3 + 1 = x^6 + 6x^5 + 15x^4 + 21x^3 + 18x^2 + 9x + 3 $$
là Eisenstein tại $3$, và $\zeta - 1$ là một nghiệm. Theo @lem:nrmd-eisenstein chỉ số bằng $1$.
:::

::: solution exr:nrmd-many-monogenic
1. Cho $q_1, \dots, q_s$ là các số nguyên tố chia hết $n$, và $Q = q_1^2 \cdots q_s^2$. Theo định lý thặng dư Trung Hoa các điều kiện $m \equiv 1 + q_i \pmod{q_i^2}$ là một điều kiện $m \equiv c \pmod Q$. Lấy các số $c + jQ$ với $1 \le j \le T$. Chúng không chia hết cho $q_i$ nào. Nếu một số trong đó có nhân tử bình phương, thì nó chia hết cho $p^2$ với một số nguyên tố $p \nmid Q$ mà $p^2 \le c + TQ$. Với một $p$ có nhiều nhất $T/p^2 + 1$ số $j$ như vậy. Vậy số các giá trị $j$ mà $c + jQ$ có nhân tử bình phương nhiều nhất là
$$ T\sum_p \frac{1}{p^2} + \sqrt{c + TQ} . $$
Với $p = 2i + 1$ lẻ ta có $\frac{1}{p^2} < \frac{1}{4i(i + 1)}$, và $\sum_{i \ge 1}\frac{1}{i(i + 1)} = 1$. Vậy tổng trên mọi số nguyên tố nhỏ hơn $\tfrac14 + \tfrac14 = \tfrac12$. Ít nhất $\tfrac12T - \sqrt{c + TQ}$ số trong đó không có nhân tử bình phương, và số lượng này tăng không bị chặn theo $T$.
2. Cho $\theta = \sqrt[n]{m}$ và $L = \mathbb{Q}(\theta)$. Với một số nguyên tố $p \mid m$ đa thức $x^n - m$ là Eisenstein tại $p$, vì $m$ không có nhân tử bình phương. Vậy nó bất khả quy, $[L : \mathbb{Q}] = n$, và $p$ không chia hết chỉ số của $\theta$. Theo @eq:nrmd-trinomial với $a = 0$ và $b = -m$ biệt thức của $\mathbb{Z}[\theta]$ là $\pm n^nm^{n-1}$. Vậy chỉ còn các số nguyên tố $q \mid n$.
3. Cho $n = q^el$ với $e \ge 1$ và $q \nmid l$. Đặt $y = \theta^l$ và $E = \mathbb{Q}(y)$. Khi đó $y$ là một nghiệm của $x^{q^e} - m$, bất khả quy theo phần 2 với $q^e$ thay cho $n$. Vậy $[E : \mathbb{Q}] = q^e$ và $[L : E] = l$.

   *Số nguyên tố $q$ và $\mathbb{Z}[y]$.* Số $y - m$ là một nghiệm của $(x + m)^{q^e} - m$. Các hệ số của $x^j$ với $0 < j < q^e$ chia hết cho $q$. Hệ số cuối cùng là $m^{q^e} - m$. Từ $m \equiv 1 \pmod q$ ta được $m^q \equiv 1 \pmod{q^2}$, nên $m^{q^e} \equiv 1$ và $m^{q^e} - m \equiv -q \pmod{q^2}$. Vậy đa thức là Eisenstein tại $q$, và $q$ không chia hết $[\mathcal{O}_E : \mathbb{Z}[y]]$.

   *Bước đi lên $L$.* Giả sử $q$ chia hết chỉ số của $\theta$. Theo @prop:nrmd-test có một số nguyên $z = \frac1q\sum_{i=0}^{n-1} c_i\theta^i$ của $L$ với $0 \le c_i < q$, không phải tất cả bằng $0$. Ta gom các lũy thừa của $y = \theta^l$ và viết
$$ z = \sum_{j=0}^{l-1} e_j\theta^j , \qquad e_j \in E , \quad qe_j \in \mathbb{Z}[y] . $$
Đa thức tối tiểu của $\theta$ trên $E$ là $x^l - y$. Các phép nhúng của $L$ cố định $E$ nhân $\theta$ với các căn bậc $l$ của đơn vị. Vậy $\operatorname{Tr}_{L/E}(\theta^i) = 0$ khi $l \nmid i$. Điều này cho $\operatorname{Tr}_{L/E}(z) = le_0$, và $\operatorname{Tr}_{L/E}(z\theta^{l-j}) = lye_j$ với $1 \le j < l$. Các vết này nằm trong $\mathcal{O}_E$ theo @prop:nrmd-embeddings. Ta nhân với $y$ hoặc với $y^{q^e - 1}$ khi cần, và dùng $y^{q^e} = m$. Vậy $lme_j \in \mathcal{O}_E$ với mọi $j$. Vì $q \nmid lm$, có các số nguyên $u, v$ với $ulm + vq = 1$, và $e_j = u(lme_j) + v(qe_j)$ nằm trong $\mathcal{O}_E$. Nhưng $e_j$ bằng $\frac1q$ nhân với một tổng các lũy thừa của $y$ có hệ số lấy từ danh sách $c_0, \dots, c_{n-1}$. Theo @prop:nrmd-test và bước đầu tiên, các hệ số này đều bằng $0$. Điều này đúng với mọi $j$, mâu thuẫn.

Vậy $\mathcal{O}_L = \mathbb{Z}[\theta]$ và $\lvert d_L\rvert = n^nm^{n-1}$. Các giá trị khác nhau của $m$ cho các biệt thức khác nhau, vì $n \ge 2$. Vậy các trường là khác nhau, và có vô hạn trường như vậy.
:::

::: solution exr:nrmd-all-cubics
Có $121$ đa thức, và $33$ trong số đó có một nghiệm trong $\mathbb{Z}$. Với $88$ đa thức còn lại, chương trình tìm được chỉ số $1$ trong $74$ trường hợp, chỉ số $2$ trong $12$ trường hợp và chỉ số $3$ trong $2$ trường hợp. Phép đổi $x$ thành $-x$ thay $b$ bằng $-b$ và không làm thay đổi trường. Các trường hợp với $b > 0$ và chỉ số lớn hơn $1$ nằm trong bảng. Một cơ sở nguyên là $1, a, z$ ở mỗi hàng, trong đó $a$ là một nghiệm.

| đa thức | $\operatorname{disc}\mathbb{Z}[a]$ | chỉ số | $z$ | $d_K$ |
| --- | --- | --- | --- | --- |
| $x^3 - 4x + 4$ | $-176$ | $2$ | $a^2/2$ | $-44$ |
| $x^3 - x + 4$ | $-428$ | $2$ | $(a + a^2)/2$ | $-107$ |
| $x^3 + 4$ | $-432$ | $2$ | $a^2/2$ | $-108$ |
| $x^3 + 2x + 4$ | $-464$ | $2$ | $a^2/2$ | $-116$ |
| $x^3 + 3x + 5$ | $-783$ | $3$ | $(1 + a + a^2)/3$ | $-87$ |
| $x^3 + 4x + 4$ | $-688$ | $2$ | $a^2/2$ | $-172$ |
| $x^3 + 5x + 2$ | $-608$ | $2$ | $(a + a^2)/2$ | $-152$ |

Có $42$ biệt thức khác nhau, từ $-1175$ đến $473$. Các biệt thức dương là $81$, $148$, $229$, $257$ và $473$, và các trường này có ba phép nhúng thực. Tất cả $42$ số đều là $0$ hoặc $1$ modulo $4$. Chúng là các điểm của @fig:nrmd-stickelberger. Phép thử `TestCubics` của chương trình ví dụ cho cùng kết quả đếm.
:::

::: solution exr:nrmd-lean
Ma trận có các phần tử trong một kiểu có thủ tục quyết định cho đẳng thức, và phát biểu không có biến. Vậy nhân có thể tính cả hai vế.

```lean
import Mathlib

example :
    (Matrix.of fun i j : Fin 3 =>
      Matrix.trace ((!![0, 0, 2; 1, 0, 0; 0, 1, 0] :
        Matrix (Fin 3) (Fin 3) ℤ) ^ (i.val + j.val))).det = -108 := by
  decide
```

Các vết là $3$, $0$, $0$, $6$ và $0$ với các số mũ từ $0$ đến $4$. Vậy ma trận có phần tử $3$ ở góc đầu tiên, và các phần tử $6$ ở các vị trí $(1, 2)$ và $(2, 1)$ khi phép đếm bắt đầu từ $0$.
:::
