---
title: Lũy thừa và căn
source: content/N5-complex-analysis/02-complex-power-series/07-cps-powers.md
source_hash: "a274cef3"
translator: agent
reviewed_by: ""
---

Với $x > 0$ và $a$ thực, N1 định nghĩa [[real-power|lũy thừa với số mũ thực]] $x^a = e^{a \ln x}$ (@def:real-power). Với một nhánh của lôgarit, cùng công thức đó dùng được cho số phức, và việc chọn nhánh trở thành việc chọn lũy thừa.

::: definition def:cps-power (Lũy thừa phức)
Cho $L$ là một nhánh của lôgarit trên một tập mở $U$, và cho $a \in \mathbb{C}$. Hàm $z \mapsto e^{a L(z)}$ trên $U$ là một nhánh của **lũy thừa phức** $z^a$. Với $z \ne 0$, **lũy thừa chính** là
$$ z^a = e^{a \operatorname{Log} z} . $$ {#eq:cps-principal-power}
**Căn bậc hai chính** là $\sqrt{z} = z^{1/2} = e^{\frac12 \operatorname{Log} z} = \sqrt{|z|} \, e^{i \operatorname{Arg}(z)/2}$, với $\sqrt{0} = 0$.
:::

::: lean def:cps-power
:::

Một nhánh $e^{aL(z)}$ của lũy thừa chỉnh hình trên $U$, vì nó là hợp của các hàm chỉnh hình, và quy tắc hàm hợp cho
$$ \frac{d}{dz} e^{a L(z)} = \frac{a}{z} \, e^{a L(z)} = a \, e^{(a - 1) L(z)} . $$
Vậy đạo hàm của $z^a$ là $a z^{a-1}$, trong đó cả hai lũy thừa dùng cùng một nhánh. Lũy thừa chính chỉnh hình trên mặt phẳng có vết cắt $\mathbb{C}^-$.

## Mọi giá trị

Theo @eq:cps-all-logs, các lôgarit của $z \ne 0$ là $\operatorname{Log} z + 2\pi i k$, nên các giá trị mà các nhánh của $z^a$ có thể nhận tại $z$ là
$$ e^{a(\operatorname{Log} z + 2\pi i k)} = z^a \, e^{2\pi i k a} , \qquad k \in \mathbb{Z} , $$ {#eq:cps-all-powers}
với $z^a$ là lũy thừa chính. Hai giá trị trong số đó trùng nhau khi $(k - k') a$ là số nguyên (@thm:cps-exp-periodic). Nếu $a$ là số nguyên, mọi giá trị đều trùng với lũy thừa thông thường $z^a$. Nếu $a = p/q$ là phân số tối giản, có đúng $q$ giá trị, là giá trị chính nhân với các căn bậc $q$ của đơn vị. Trong các trường hợp còn lại có vô số giá trị.

::: example ex:cps-i-to-i (Số $i^i$)
Lôgarit chính của $i$ là $i\pi/2$, nên giá trị chính là $i^i = e^{i \cdot i\pi/2} = e^{-\pi/2} = 0.2079$, một số thực. Theo @eq:cps-all-powers, mọi giá trị là $e^{-\pi/2 - 2\pi k}$ với $k$ nguyên, và tất cả đều là số thực. Giá trị ứng với $k = -1$ là $e^{3\pi/2} = 111.3$.
:::

## Căn bậc hai chính

Căn bậc hai chính chia đôi acgumen chính. Vì $\operatorname{Arg} z \in (-\pi, \pi)$ trên mặt phẳng có vết cắt, căn $\sqrt{z}$ có một acgumen trong $(-\pi/2, \pi/2)$, nên nó nằm trong nửa mặt phẳng phải $\operatorname{Re} w > 0$.

::: proposition prop:cps-sqrt (Căn bậc hai ánh xạ mặt phẳng có vết cắt lên một nửa mặt phẳng)
Căn bậc hai chính ánh xạ mặt phẳng có vết cắt $\mathbb{C}^-$ một đối một lên nửa mặt phẳng $H = \{ w : \operatorname{Re} w > 0 \}$, và ánh xạ ngược của nó là $w \mapsto w^2$. Đạo hàm của nó là $1/(2\sqrt{z})$.
:::

::: proof
Ta đã thấy $\sqrt{z} \in H$, và $(\sqrt z)^2 = z$. Cho $w \in H$, và viết $w = |w| e^{i\varphi}$ với $\varphi \in (-\pi/2, \pi/2)$. Khi đó $w^2 = |w|^2 e^{2i\varphi}$ với $2\varphi \in (-\pi, \pi)$, nên $w^2 \in \mathbb{C}^-$, $\operatorname{Arg}(w^2) = 2\varphi$, và $\sqrt{w^2} = |w| e^{i\varphi} = w$. Vậy hai ánh xạ là ngược của nhau. Đạo hàm là $\frac12 z^{-1/2} = 1/(2\sqrt z)$ theo quy tắc ở trên.
:::

::: lean prop:cps-sqrt
:::

@fig:cps-sqrt cho thấy một lưới cực của mặt phẳng có vết cắt và ảnh của nó.

::: figure fig:cps-sqrt {fig=n5-cps-sqrt width=0.75}
(a) Mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$, với các đường tròn $|z| = 1, 2, 3, 4$ và các tia theo các góc $k\pi/4$ với $k = -3, \dots, 3$. (b) Ảnh của chúng qua $\sqrt{z}$: các nửa đường tròn bán kính $1$, $1.414$, $1.732$ và $2$, và các tia theo các góc $k\pi/8$ trong nửa mặt phẳng phải. Hai bờ của vết cắt đi tới hai nửa của trục ảo.
:::

Căn bậc hai chính không liên tục trên nửa trục âm, và @exr:cps-no-sqrt chứng tỏ rằng không có căn bậc hai nào liên tục trên cả một đường tròn quanh $0$.

::: pitfall pit:cps-power-rules
Các quy tắc $(zw)^a = z^a w^a$ và $(z^a)^b = z^{ab}$ không đúng cho lũy thừa chính: $\sqrt{-1} \cdot \sqrt{-1} = -1$, trong khi $\sqrt{(-1)(-1)} = 1$. Quy tắc $z^a z^b = z^{a+b}$ thì đúng cho một nhánh cố định, vì $e^{aL} e^{bL} = e^{(a+b)L}$.
:::

## Chuỗi nhị thức

N1 đã chứng minh chuỗi nhị thức Newton $(1 + x)^a = \sum_n \binom{a}{n} x^n$ với $a$ thực và $|x| < 1$ (@thm:binomial-series). Hệ số nhị thức
$$ \binom{a}{n} = \frac{a(a - 1) \cdots (a - n + 1)}{n!} $$
có nghĩa với $a$ phức, và chuỗi của [[binomial-series|chuỗi nhị thức]] cũng vậy.

::: proposition prop:cps-binomial (Chuỗi nhị thức)
Với $a \in \mathbb{C}$ và $|z| < 1$, với lũy thừa chính,
$$ (1 + z)^a = \sum_{n=0}^{\infty} \binom{a}{n} z^n . $$ {#eq:cps-binomial}
:::

::: proof
Nếu $a$ là một số nguyên không âm, tổng là hữu hạn, và @eq:cps-binomial là công thức nhị thức. Trong trường hợp còn lại $\binom{a}{n} \ne 0$ với mọi $n$, và
$$ \left| \binom{a}{n} \Big/ \binom{a}{n+1} \right| = \frac{n + 1}{|a - n|} \to 1 , $$
nên chuỗi có bán kính $1$. Gọi tổng của nó là $B(z)$. Vì $(n + 1) \binom{a}{n+1} = (a - n) \binom{a}{n}$, hệ số của $z^n$ trong $(1 + z) B'(z)$ là
$$ (n + 1) \binom{a}{n+1} + n \binom{a}{n} = a \binom{a}{n} , $$
và $(1 + z) B' = a B$ trên đĩa. Lũy thừa chính $P(z) = (1 + z)^a$ chỉnh hình và khác không trên đĩa, với $(1 + z) P' = a P$. Khi đó
$$ \left( \frac{B}{P} \right)' = \frac{B' P - B P'}{P^2} = \frac{1}{P} \left( B' - \frac{a B}{1 + z} \right) = 0 , $$
nên $B/P$ là hằng trên đĩa (@thm:hol-zero-derivative). Tại $z = 0$ cả $B$ và $P$ đều bằng $1$, nên $B = P$.
:::

::: lean prop:cps-binomial
:::

Với $a = 1/2$, mệnh đề cho chuỗi của căn bậc hai chính,
$$ \sqrt{1 + z} = 1 + \frac{z}{2} - \frac{z^2}{8} + \frac{z^3}{16} - \frac{5 z^4}{128} + \cdots , \qquad |z| < 1 . $$

::: check chk:cps-powers
1. Tính giá trị chính của $2^i$, và mọi giá trị của $1^{1/4}$.
2. Chứng tỏ rằng $|z^a| = |z|^{\operatorname{Re} a} e^{-\operatorname{Im} a \operatorname{Arg} z}$ với lũy thừa chính.
3. Tìm ba số hạng đầu của chuỗi của $(1 + z)^i$.
:::
