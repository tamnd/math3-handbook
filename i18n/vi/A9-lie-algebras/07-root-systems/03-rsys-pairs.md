---
title: "Các cặp nghiệm"
source: content/A9-lie-algebras/07-root-systems/03-rsys-pairs.md
source_hash: "8cc3bf48"
translator: agent
reviewed_by: ""
---

Tiên đề về tính nguyên trông có vẻ yếu. Với hai nghiệm nó chỉ để lại bảy góc.

## Bảy góc

Cho $\alpha, \beta \in \Phi$ với góc $\theta$ giữa chúng. Theo định nghĩa của góc, $(\alpha, \beta)^2 = (\alpha, \alpha)(\beta, \beta)\cos^2\theta$. Vậy
$$ \langle\alpha, \beta\rangle\langle\beta, \alpha\rangle = \frac{4(\alpha, \beta)^2}{(\alpha, \alpha)(\beta, \beta)} = 4\cos^2\theta . $$ {#eq:rsys-four-cos}

::: proposition prop:rsys-pairs (Góc và độ dài của hai nghiệm)
Cho $\alpha$ và $\beta$ là các nghiệm của một hệ nghiệm với $\beta \neq \pm\alpha$ và $(\alpha, \alpha) \leq (\beta, \beta)$. Khi đó $\langle\alpha, \beta\rangle\langle\beta, \alpha\rangle \in \{0, 1, 2, 3\}$, và cặp này nằm trong một hàng của bảng.

| $\langle\alpha, \beta\rangle$ | $\langle\beta, \alpha\rangle$ | Góc $\theta$ | $(\beta, \beta)/(\alpha, \alpha)$ |
| --- | --- | --- | --- |
| $0$ | $0$ | $90^\circ$ | không xác định |
| $1$ | $1$ | $60^\circ$ | $1$ |
| $-1$ | $-1$ | $120^\circ$ | $1$ |
| $1$ | $2$ | $45^\circ$ | $2$ |
| $-1$ | $-2$ | $135^\circ$ | $2$ |
| $1$ | $3$ | $30^\circ$ | $3$ |
| $-1$ | $-3$ | $150^\circ$ | $3$ |
:::

::: proof
Theo (R4) cả hai thừa số trong @eq:rsys-four-cos là số nguyên. Theo (R2) các nghiệm không tỉ lệ với nhau, nên $\cos^2\theta < 1$. Vậy tích là một số nguyên từ $0$ đến $3$.

Trước hết giả sử $(\alpha, \beta) = 0$. Khi đó cả hai số nguyên là $0$ và $\theta = 90^\circ$. Các số nguyên không nói gì về các độ dài.

Bây giờ giả sử $(\alpha, \beta) \neq 0$. Khi đó hai số nguyên khác $0$, và cả hai có dấu của $(\alpha, \beta)$. Thương của chúng là
$$ \frac{\langle\beta, \alpha\rangle}{\langle\alpha, \beta\rangle} = \frac{(\beta, \beta)}{(\alpha, \alpha)} \geq 1 . $$ {#eq:rsys-length-ratio}
Vậy $\langle\alpha, \beta\rangle$ là thừa số có giá trị tuyệt đối nhỏ hơn hoặc bằng. Tích là $p \in \{1, 2, 3\}$. Các số này chỉ có một cách phân tích $1 \cdot p$ thành các số nguyên dương. Vậy $\langle\alpha, \beta\rangle = \pm1$ và $\langle\beta, \alpha\rangle = \pm p$ với cùng một dấu, và tỉ số là $p$. Từ $\cos\theta = \pm\tfrac12\sqrt p$ ta được các góc $60^\circ$, $45^\circ$, $30^\circ$ cho dấu $+$ và $120^\circ$, $135^\circ$, $150^\circ$ cho dấu $-$.
:::

::: lean prop:rsys-pairs
:::

@fig:rsys-angles vẽ bảy hàng này. Với các nghiệm trực giao, mỗi tỉ số độ dài cần được xem xét riêng. Trong $A_1 \times A_1$ nó có thể là số dương bất kỳ. Trong $B_2$ hai nghiệm trực giao có độ dài bằng nhau. Bây giờ lấy hệ nghiệm của $\mathfrak{so}_7$, với các nghiệm $\pm\varepsilon_i$ và $\pm\varepsilon_i \pm \varepsilon_j$ trong $\mathbb{R}^3$ (được gọi là $B_3$ trong Mục 7.9). Ở đó các nghiệm $\varepsilon_1$ và $\varepsilon_2 + \varepsilon_3$ trực giao với tỉ số độ dài $\sqrt2$.

::: figure fig:rsys-angles {fig=a9-rsys-angles width=1}
Bảy vị trí của hai nghiệm, với $\alpha$ không dài hơn $\beta$. Dưới mỗi cặp là góc và tỉ số của độ dài của $\beta$ với độ dài của $\alpha$. Với góc vuông tỉ số không xác định.
:::

## Tổng và hiệu

::: corollary cor:rsys-difference (Hiệu và tổng của các nghiệm)
Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$.

1. Nếu $(\alpha, \beta) > 0$, thì $\alpha - \beta \in \Phi$.
2. Nếu $(\alpha, \beta) < 0$, thì $\alpha + \beta \in \Phi$.
:::

::: proof
1. Tích của các số nguyên dương $\langle\alpha, \beta\rangle$ và $\langle\beta, \alpha\rangle$ nhiều nhất là $3$, nên một trong hai số là $1$. Nếu $\langle\alpha, \beta\rangle = 1$, thì $s_\beta(\alpha) = \alpha - \beta$ là một nghiệm theo (R3). Nếu $\langle\beta, \alpha\rangle = 1$, thì $s_\alpha(\beta) = \beta - \alpha$ là một nghiệm, và phần tử đối của nó cũng vậy.

2. Áp dụng phần 1 cho $\alpha$ và $-\beta$.
:::

::: lean cor:rsys-difference
:::

Chiều ngược lại của phần 1 không đúng. Trong $B_2$ các nghiệm $\varepsilon_1$ và $\varepsilon_2$ trực giao, và cả $\varepsilon_1 - \varepsilon_2$ lẫn $\varepsilon_1 + \varepsilon_2$ là nghiệm.

Trong Chương 6 các biểu diễn của $\mathfrak{sl}_2$ cho thấy các dây nghiệm không có chỗ trống. Bây giờ ta có được điều này từ các tiên đề.

::: proposition prop:rsys-strings (Dây nghiệm trong một hệ nghiệm)
Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$. Các số nguyên $i$ có $\beta + i\alpha \in \Phi$ là các số có $-r \leq i \leq q$, với các số nguyên $r, q \geq 0$ nào đó có $r - q = \langle\beta, \alpha\rangle$. Dây có $r + q + 1 \leq 4$ nghiệm.
:::

::: proof
Không vectơ $\beta + i\alpha$ nào là một bội của $\alpha$. Cho $q$ và $-r$ là số $i$ lớn nhất và nhỏ nhất có $\beta + i\alpha \in \Phi$. Chúng tồn tại vì $\Phi$ hữu hạn, và $-r \leq 0 \leq q$ vì $\beta$ là một nghiệm. Giả sử thiếu một số nào đó ở giữa chúng. Khi đó có các số nguyên $a < b$ với $\beta + a\alpha$ và $\beta + b\alpha$ thuộc $\Phi$, và với $\beta + (a + 1)\alpha$ và $\beta + (b - 1)\alpha$ không thuộc $\Phi$. Theo @cor:rsys-difference, $(\beta + a\alpha, \alpha) \geq 0$ và $(\beta + b\alpha, \alpha) \leq 0$. Nhưng $(\beta + b\alpha, \alpha) - (\beta + a\alpha, \alpha) = (b - a)(\alpha, \alpha) > 0$, mâu thuẫn.

Phép phản xạ $s_\alpha$ đưa $\beta + i\alpha$ đến $\beta - (\langle\beta, \alpha\rangle + i)\alpha$. Nó đưa dây đến chính nó và đảo ngược thứ tự, nên nó đưa đầu mút $i = q$ đến đầu mút $i = -r$. Điều này cho $\langle\beta, \alpha\rangle + q = r$. Về độ dài của dây, cho $\gamma = \beta - r\alpha$ là nghiệm đầu tiên của dây. Dây của $\gamma$ là cùng tập đó và bắt đầu từ $\gamma$, nên $\langle\gamma, \alpha\rangle = 0 - (r + q)$. Theo @prop:rsys-pairs số nguyên này ít nhất là $-3$.
:::

::: lean prop:rsys-strings
:::

Giá trị $3$ xuất hiện trong $G_2$, và @fig:rtsp-g2-strings cho thấy một dây gồm bốn nghiệm.

::: example ex:rsys-strings-only (Đọc các nghiệm từ các số nguyên)
Cho $\alpha$ và $\beta$ là các nghiệm với $\langle\alpha, \beta\rangle = -1$ và $\langle\beta, \alpha\rangle = -2$. Bảng cho $\theta = 135^\circ$, và $\beta$ dài hơn với thừa số $\sqrt2$. Trong dây của $\beta$ dọc theo $\alpha$, $r - q = -2$ và $r + q \leq 3$. Vậy $(r, q)$ là $(0, 2)$, vì $r = 1$ sẽ cần $q = 3$. Vậy $\beta + \alpha$ và $\beta + 2\alpha$ là nghiệm, còn $\beta - \alpha$ thì không.
:::

::: check chk:rsys-pairs
1. Hai nghiệm có $\langle\alpha, \beta\rangle = 1$ và $\langle\beta, \alpha\rangle = 3$. Tìm bốn nghiệm khác $\pm\alpha$ và $\pm\beta$.
2. Một hệ nghiệm có thể chứa hai nghiệm với tỉ số độ dài $\sqrt5$ và một góc khác $90^\circ$ không?
3. Cho $\alpha$ và $\beta$ là các nghiệm với $\alpha + \beta \in \Phi$ và $\alpha - \beta \notin \Phi$. Dấu của $(\alpha, \beta)$ là gì?
:::
