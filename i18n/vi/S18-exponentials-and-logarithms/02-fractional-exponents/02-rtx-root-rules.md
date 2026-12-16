---
title: "Các quy tắc về căn"
source: content/S18-exponentials-and-logarithms/02-fractional-exponents/02-rtx-root-rules.md
source_hash: "80165b0f"
translator: agent
reviewed_by: ""
---

Lấy một hình lập phương có cạnh $s$ và thể tích $V = s^3$. Làm cho mỗi cạnh dài gấp đôi. Hình lập phương mới được ghép từ 8 bản sao của hình cũ, như @fig:rtx-scale cho thấy, nên thể tích của nó là $8V$. Cạnh của nó là $2s$. Vậy $\sqrt[3]{8V} = 2\sqrt[3]{V} = \sqrt[3]{8} \cdot \sqrt[3]{V}$. Căn bậc ba của một tích là tích của các căn bậc ba. Mục này chứng minh quy tắc này và ba quy tắc khác.

::: figure fig:rtx-scale {fig=s18-rtx-scale width=0.85}
(a) Một hình lập phương có cạnh $s$ và thể tích $V$. (b) Hình lập phương có cạnh $2s$ được ghép từ 8 bản sao, nên thể tích của nó là $8V$ và $\sqrt[3]{8V} = 2\sqrt[3]{V}$.
:::

Mọi chứng minh đều dùng một ý. Để chỉ ra rằng một số $x$ là $\sqrt[n]{a}$, hãy kiểm tra rằng $x^n = a$, và khi $n$ chẵn thì kiểm tra thêm $x \ge 0$. Theo @prop:rtx-power-order, không có số nào khác qua được phép thử này. Trong mục này, các số dưới một dấu căn có chỉ số chẵn đều bằng 0 hoặc dương.

## Tích và thương

::: proposition prop:rtx-product (Căn của một tích)
Cho $n \ge 2$. Với $a \ge 0$ và $b \ge 0$, và với mọi số thực $a$ và $b$ khi $n$ lẻ,

$$\sqrt[n]{ab} = \sqrt[n]{a} \cdot \sqrt[n]{b}.$$
:::

::: proof
Đặt $x = \sqrt[n]{a} \cdot \sqrt[n]{b}$. Theo quy tắc $(uv)^n = u^n v^n$ của S15, $x^n = \left(\sqrt[n]{a}\right)^n \left(\sqrt[n]{b}\right)^n = ab$. Khi $n$ chẵn, cả hai căn đều bằng 0 hoặc dương, nên $x \ge 0$. Vậy $x$ là căn bậc $n$ của $ab$.
:::

::: proposition prop:rtx-quotient (Căn của một thương)
Với cùng các điều kiện đó, và với $b \ne 0$, $\sqrt[n]{\dfrac{a}{b}} = \dfrac{\sqrt[n]{a}}{\sqrt[n]{b}}$.
:::

::: proof
Đặt $x = \frac{\sqrt[n]{a}}{\sqrt[n]{b}}$. Khi đó $x^n = \frac{a}{b}$ theo quy tắc $\left(\frac{u}{v}\right)^n = \frac{u^n}{v^n}$, và $x \ge 0$ khi $n$ chẵn.
:::

Đây là @prop:surd-product và @prop:surd-quotient của S15, cho mọi chỉ số. Ta dùng chúng như ở đó, để đưa một lũy thừa đúng ra ngoài dấu căn.

::: example ex:rtx-simplify
Rút gọn (a) $\sqrt[3]{54}$, (b) $\sqrt[4]{48}$, (c) $\sqrt[3]{-250}$ và (d) $\sqrt[3]{16} + \sqrt[3]{54}$.

(a) $54 = 27 \cdot 2$, nên $\sqrt[3]{54} = \sqrt[3]{27} \cdot \sqrt[3]{2} = 3\sqrt[3]{2}$.

(b) $48 = 16 \cdot 3$, nên $\sqrt[4]{48} = 2\sqrt[4]{3}$.

(c) $-250 = (-125) \cdot 2$, nên $\sqrt[3]{-250} = -5\sqrt[3]{2}$.

(d) $\sqrt[3]{16} = 2\sqrt[3]{2}$ và $\sqrt[3]{54} = 3\sqrt[3]{2}$. Đây là các căn thức đồng dạng, có cùng chỉ số và cùng số dưới dấu căn, nên tổng là $5\sqrt[3]{2}$.
:::

Như trong S15, một căn thức ở dạng tối giản khi không có thừa số nào dưới dấu căn là một lũy thừa bậc $n$ khác 1, và không còn căn nào ở mẫu số.

::: example ex:rtx-denominator
Viết $\dfrac{6}{\sqrt[3]{2}}$ sao cho mẫu số không còn căn.

Ta cần một lập phương dưới dấu căn ở mẫu số. Nhân cả tử và mẫu với $\sqrt[3]{4}$: khi đó $\sqrt[3]{2} \cdot \sqrt[3]{4} = \sqrt[3]{8} = 2$. Vậy $\dfrac{6}{\sqrt[3]{2}} = \dfrac{6\sqrt[3]{4}}{2} = 3\sqrt[3]{4}$. Nhân với $\sqrt[3]{2}$ thì chưa đủ, vì $\sqrt[3]{2} \cdot \sqrt[3]{2} = \sqrt[3]{4}$ không phải là một số tự nhiên.
:::

## Căn của một căn, và lũy thừa của một căn

Căn bậc hai của căn bậc hai của 81 là bao nhiêu? Đó là $\sqrt{9} = 3$, và đó cũng là $\sqrt[4]{81}$. @fig:rtx-root-root cho thấy điều này như hai cỗ máy nối tiếp nhau.

::: figure fig:rtx-root-root {fig=s18-rtx-root-root width=0.85}
Hai cỗ máy căn bậc hai nối tiếp nhau làm công việc của một cỗ máy căn bậc bốn: $81 \to 9 \to 3$ và $81 \to 3$. Cũng như vậy, một căn bậc hai sau một căn bậc ba là một căn bậc sáu: $64 \to 4 \to 2$.
:::

::: proposition prop:rtx-root-root (Căn của một căn)
Cho $m, n \ge 2$ là các số tự nhiên và $a \ge 0$. Khi đó $\sqrt[m]{\sqrt[n]{a}} = \sqrt[mn]{a}$.
:::

::: proof
Đặt $x = \sqrt[m]{\sqrt[n]{a}}$. Khi đó $x \ge 0$, và $x^{mn} = \left(x^m\right)^n = \left(\sqrt[n]{a}\right)^n = a$. Vậy $x$ là căn bậc $mn$ của $a$.
:::

::: proposition prop:rtx-power-root (Lũy thừa của một căn)
Cho $n \ge 2$ là một số tự nhiên và $m$ là một số nguyên. Cho $a \ge 0$, và $a > 0$ khi $m \le 0$. Khi đó $\left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}$.
:::

::: proof
Đặt $x = \left(\sqrt[n]{a}\right)^m$. Khi đó $x \ge 0$, và theo quy tắc $\left(u^m\right)^n = u^{mn} = \left(u^n\right)^m$ cho số mũ nguyên, $x^n = \left(\left(\sqrt[n]{a}\right)^n\right)^m = a^m$. Vậy $x$ là căn bậc $n$ của $a^m$.
:::

Vậy $\left(\sqrt[3]{8}\right)^2 = 2^2 = 4$ và $\sqrt[3]{8^2} = \sqrt[3]{64} = 4$. Cách thứ nhất dễ tính tay hơn: hãy lấy căn trước, khi số còn nhỏ.

## Tổng thì khác

::: pitfall pit:rtx-sum ($\sqrt[3]{8 + 27}$ có bằng $\sqrt[3]{8} + \sqrt[3]{27}$ không?)
Không. Các quy tắc nói về tích và thương. Ở đây $\sqrt[3]{8} + \sqrt[3]{27} = 2 + 3 = 5$, nhưng $5^3 = 125$, chứ không phải 35. Thật ra $\sqrt[3]{35} \approx 3.27$. @fig:rtx-sum-pitfall cho thấy điều đó: một hình lập phương chứa được bằng hai hình lập phương gộp lại thì nhỏ hơn nhiều so với một hình lập phương có cạnh bằng tổng các cạnh của chúng.
:::

::: figure fig:rtx-sum-pitfall {fig=s18-rtx-sum-pitfall width=0.9}
(a) Hai hình lập phương có cạnh 2 và 3, thể tích 8 và 27. (b) Một hình lập phương có thể tích $8 + 27 = 35$ có cạnh $\sqrt[3]{35} \approx 3.27$, chứ không phải $2 + 3 = 5$. Hình vuông nét đứt cho thấy cạnh 5.
:::

::: check chk:rtx-root-rules
1. Rút gọn $\sqrt[3]{40}$, $\sqrt[4]{162}$ và $\sqrt[5]{-64}$.
2. Tính $\sqrt[3]{4} \cdot \sqrt[3]{16}$ và $\dfrac{\sqrt[4]{48}}{\sqrt[4]{3}}$.
3. Viết $\sqrt{\sqrt[3]{5}}$ thành một căn, và tính $\left(\sqrt[5]{32}\right)^3$.
4. Viết $\dfrac{10}{\sqrt[3]{5}}$ sao cho mẫu số không còn căn.
:::
