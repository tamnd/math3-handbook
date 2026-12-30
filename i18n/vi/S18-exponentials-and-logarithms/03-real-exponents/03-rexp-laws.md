---
title: "Các quy tắc vẫn đúng"
source: content/S18-exponentials-and-logarithms/03-real-exponents/03-rexp-laws.md
source_hash: "5c82d79c"
translator: agent
reviewed_by: ""
---

Ta đã xây dựng $b^x$ với $x$ thực sao cho quy tắc thứ tự vẫn đúng. Các quy tắc về số mũ có còn đúng không? $2^{\sqrt{2}} \cdot 2^{\sqrt{2}}$ có bằng $2^{2\sqrt{2}}$ không? Trong mục này ta chứng minh rằng mọi quy tắc của S15 đều đúng với số mũ thực, bằng cùng phép kẹp như trong @sec:rexp-squeeze.

## Quy tắc thứ tự cho số mũ thực

Ta cần một sự kiện về trục số: giữa hai số thực khác nhau luôn có một số hữu tỉ. Với $x < y$, hãy làm tròn $y$ xuống đến $n$ chữ số thập phân. Chẳng hạn, với $n = 1$ ta được $1.4$ từ $1.41$, và $-1.5$ từ $-1.41$. Số đã làm tròn là một phân số, nó không lớn hơn $y$, và nó lớn hơn $x$ khi $n$ đủ lớn.

::: proposition prop:rexp-order-real (Quy tắc thứ tự cho số mũ thực)
Cho $b > 1$, và cho $x < y$ là các số thực. Khi đó $b^x < b^y$.
:::

::: proof
Chọn các số hữu tỉ $r$ và $s$ sao cho $x < r < s < y$. Theo @def:rexp-real-power, $b^x \le b^r$, vì $x \le r$. Cũng như vậy, $b^s \le b^y$. Theo @prop:rexp-order, $b^r < b^s$. Gộp lại, $b^x \le b^r < b^s \le b^y$.
:::

Vậy hàm số $x \mapsto b^x$ trên mọi số thực là đồng biến khi $b > 1$. Ngoài ra $b^x > 0$ với mọi $x$: với một số hữu tỉ $r \le x$, ta có $b^x \ge b^r > 0$.

## Quy tắc của tích

::: theorem thm:rexp-laws (Các quy tắc về số mũ cho số mũ thực)
Cho $a > 0$ và $b > 0$, và cho $x$ và $y$ là các số thực. Khi đó
$$b^x \cdot b^y = b^{x + y}, \qquad \frac{b^x}{b^y} = b^{x - y}, \qquad \left(b^x\right)^y = b^{xy}, \qquad (ab)^x = a^x b^x.$$
:::

Ta chứng minh đầy đủ quy tắc thứ nhất với $b > 1$, rồi tới quy tắc thứ hai và thứ ba. Quy tắc thứ tư có một chứng minh cùng kiểu, trong @exr:rexp-product-bases. Trường hợp $0 < b < 1$ suy ra từ trường hợp $\frac{1}{b} > 1$, như trong @sec:rexp-bases.

::: proof
Cho $\varepsilon$ là một số dương nhỏ. Chọn các số hữu tỉ $r \le x \le s$ và $r' \le y \le s'$ sao cho $s - r \le \frac{1}{n}$ và $s' - r' \le \frac{1}{n}$, với một số tự nhiên $n$ mà ta sẽ cố định sau. Theo định nghĩa,
$$b^r \le b^x \le b^s \quad \text{và} \quad b^{r'} \le b^y \le b^{s'}.$$
Mọi số này đều dương, nên ta có thể nhân hai dòng với nhau: $b^{r + r'} \le b^x b^y \le b^{s + s'}$, theo quy tắc cho số mũ hữu tỉ. Ngoài ra $r + r' \le x + y \le s + s'$, nên $b^{r + r'} \le b^{x + y} \le b^{s + s'}$ theo quy tắc thứ tự. Vậy cả hai số $b^x b^y$ và $b^{x + y}$ đều nằm trong khoảng từ $b^{r + r'}$ đến $b^{s + s'}$. Độ rộng của khoảng này là
$$b^{s + s'} - b^{r + r'} = b^{r + r'}\left(b^{(s - r) + (s' - r')} - 1\right) \le b^{s + s'}\left(b^{2/n} - 1\right) \le b^{s + s'} \cdot \frac{b^2 - 1}{n},$$
theo quy tắc thứ tự và @prop:rexp-root-bound với cơ số $b^2$. Ở đây $s + s' \le x + y + 2$, nên thừa số $b^{s + s'}$ luôn nhỏ hơn một số cố định, chẳng hạn $b^t$ với một số tự nhiên $t \ge x + y + 2$. Vậy với $n$ lớn, độ rộng nhỏ hơn $\varepsilon$. Hai số cùng nằm trong những khoảng có độ rộng nhỏ tùy ý thì bằng nhau, như trong @sec:rexp-squeeze. Vậy $b^x b^y = b^{x + y}$.
:::

@fig:rexp-product-squeeze cho thấy ý của chứng minh: hai số bị bắt trong cùng một khoảng nhỏ.

::: figure fig:rexp-product-squeeze {fig=s18-rexp-product-squeeze width=0.9}
Chứng minh quy tắc của tích với $b = 2$ và $x = y = \sqrt{2}$, với một chữ số thập phân. Cả $2^{\sqrt{2}} \cdot 2^{\sqrt{2}}$ và $2^{2\sqrt{2}}$ đều nằm giữa $2^{2.8}$ và $2^{3.0}$. Với nhiều chữ số thập phân hơn, khoảng co lại, và lần nào nó cũng chứa cả hai số.
:::

Quy tắc của thương suy ra từ quy tắc của tích: $b^{x - y} \cdot b^y = b^x$, nên $b^{x - y} = \frac{b^x}{b^y}$. Với $x = 0$, nó cho $b^{-y} = \frac{1}{b^y}$.

Với quy tắc của lũy thừa, cho $b > 1$ và $x, y > 0$. Bước chính là thứ tự của các cơ số: với $0 < u < v$ và một số hữu tỉ $q > 0$, ta có $u^q < v^q$, điều mà bạn chứng minh trong @exr:rexp-base-order. Với các số hữu tỉ $0 < r \le x \le s$ và $0 < r' \le y \le s'$, bước này và quy tắc thứ tự cho
$$b^{rr'} = \left(b^r\right)^{r'} \le \left(b^x\right)^{r'} \le \left(b^x\right)^y \le \left(b^x\right)^{s'} \le \left(b^s\right)^{s'} = b^{ss'}.$$
Ngoài ra $b^{rr'} \le b^{xy} \le b^{ss'}$, vì $rr' \le xy \le ss'$. Khoảng co lại như trước, nên $\left(b^x\right)^y = b^{xy}$. Các trường hợp dấu khác của $x$ và $y$ suy ra nhờ $b^{-x} = \frac{1}{b^x}$.

## Dùng các quy tắc

::: example ex:rexp-root-two-twice
$\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 2^{\sqrt{2} \cdot \sqrt{2}} = 2^2 = 4$. Một số mũ vô tỉ dùng hai lần cho một số tự nhiên. @fig:rexp-two-steps cho thấy hai bước đó.
:::

::: figure fig:rexp-two-steps {fig=s18-rexp-two-steps width=0.85}
Hai bước của lũy thừa $\sqrt{2}$. Bước thứ nhất đưa 2 tới $2^{\sqrt{2}} \approx 2.665$. Bước thứ hai đưa $2^{\sqrt{2}}$ tới $\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 2^2 = 4$.
:::

::: example ex:rexp-simplify
Rút gọn với $a > 0$:

(a) $3^{1 + \sqrt{5}} \cdot 3^{1 - \sqrt{5}} = 3^{(1 + \sqrt{5}) + (1 - \sqrt{5})} = 3^2 = 9$.

(b) $\dfrac{a^{\pi + 2}}{a^{\pi}} = a^{(\pi + 2) - \pi} = a^2$.

(c) $\left(a^{\sqrt{3}}\right)^{\sqrt{12}} = a^{\sqrt{36}} = a^6$.

(d) $2^{\sqrt{2}} \cdot 5^{\sqrt{2}} = 10^{\sqrt{2}}$, theo quy tắc của tích các cơ số.
:::

::: pitfall pit:rexp-multiply-exponents (Nhân khi lẽ ra phải cộng)
Ben viết $2^{\sqrt{2}} \cdot 2^{\sqrt{2}} = 2^{\sqrt{2} \cdot \sqrt{2}} = 2^2 = 4$. Nhưng một tích các lũy thừa thì cộng các số mũ: $2^{\sqrt{2}} \cdot 2^{\sqrt{2}} = 2^{2\sqrt{2}} \approx 7.10$. Các số mũ chỉ nhân với nhau với một lũy thừa của một lũy thừa, như trong @ex:rexp-root-two-twice. Một phép thử với số tự nhiên bắt được lỗi này: $2^3 \cdot 2^3 = 64$, chứ không phải $2^9$.
:::

::: check chk:rexp-laws
1. Rút gọn $5^{\sqrt{3}} \cdot 5^{2 - \sqrt{3}}$ và $\left(7^{\sqrt{2}}\right)^{\sqrt{8}}$.
2. Viết $\dfrac{4^{\pi}}{2^{\pi}}$ thành một lũy thừa.
3. $\left(3^{\sqrt{2}}\right)^2$ bằng $3^{\sqrt{2} + 2}$ hay bằng $3^{2\sqrt{2}}$?
4. Tìm hai số hữu tỉ nằm giữa $\sqrt{2}$ và $1.415$.
:::
