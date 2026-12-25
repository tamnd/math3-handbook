---
title: "Số nhớ là gì?"
source: content/T5-local-fields/09-witt-vectors/01-lwit-opening.md
source_hash: "e71e443f"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường đặc số $0$, đầy đủ với một định giá rời rạc, có trường thặng dư $k$ là một trường [[perfect-field|hoàn chỉnh]] có đặc số $p$. Trong mục này, ta cũng giả sử rằng $p$ là một phần tử đơn trị hóa, như trong $\mathbb{Q}_p$. Theo @eq:lcdv-teichmuller-digits, mỗi $x \in \mathcal{O}_K$ là một chuỗi $\sum [a_i]p^i$ với đúng một dãy các $a_i \in k$. Tích của hai chữ số là một chữ số, vì $[a][b] = [ab]$. Tổng của hai chữ số là
$$ [a] + [b] = [a + b] + p[c] + p^2[d] + \cdots $$ {#eq:lwit-first-carry}
với $c, d, \ldots \in k$. Phần tử $c$ là gì?

::: proposition prop:lwit-carry (Số nhớ đầu tiên) {lean="none: phát biểu dùng số nhớ đầu tiên của phần mở đầu, mà thư viện này chưa phát biểu"}
Gọi $\alpha, \beta \in k$ là các căn bậc $p$ của $a$ và $b$. Khi đó phần tử $c$ trong @eq:lwit-first-carry là
$$ c = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, \alpha^i\beta^{p - i} . $$ {#eq:lwit-carry}
:::

::: proof
Các số $\frac1p\binom pi$ với $1 \leq i \leq p - 1$ là số nguyên. Các phần tử $[\alpha + \beta]$ và $[\alpha] + [\beta]$ đồng dư modulo $p$. Theo @lem:lcdv-congruence, các lũy thừa bậc $p$ của chúng đồng dư modulo $p^2$. Do đó
$$ [a + b] = [\alpha + \beta]^p \equiv ([\alpha] + [\beta])^p = [a] + [b] + p\sum_{i = 1}^{p - 1} \frac1p\binom pi\, [\alpha]^i[\beta]^{p - i} \pmod{p^2} . $$
Ta trừ hai vế, chia cho $p$ rồi rút gọn modulo $p$.
:::

Khi $p = 2$, công thức này cho $c = -\alpha\beta = \alpha\beta$, là căn bậc hai của $ab$. Khi $p = 3$, nó cho $c = -(\alpha^2\beta + \alpha\beta^2)$ với các căn bậc ba $\alpha$ và $\beta$.

::: example ex:lwit-first-carries (Ba số nhớ)
Trong $\mathbb{Z}_3$, lấy $a = b = 2$. Mỗi phần tử của $\mathbb{F}_3$ là căn bậc ba của chính nó, nên $c = -(8 + 8) = -16$, và số này bằng $2$ trong $\mathbb{F}_3$. Đây là số nhớ đầu tiên trong phần bên phải của @fig:lwit-opening: $-2 = 1 + 3 \cdot (-1)$.

Trong $\mathbb{Z}_5$, lấy $a = b = 1$. Tổng trong @eq:lwit-carry là $\frac15(2^5 - 2) = 6$, nên $c = -6 = 4$. Đúng vậy, theo @ex:lcdv-digits-of-two, ta có $2 = [2] + [4]5 + \cdots$.

Gọi $\omega$ là một nghiệm của $x^2 + x + 1$ và đặt $\mathcal{O} = \mathbb{Z}_2[\omega]$, với trường thặng dư $\mathbb{F}_4$. Ta cũng ký hiệu lớp của phần tử này là $\omega$. Vì $\omega^3 = 1$, ta có $[\omega] = \omega$ và $[\omega^2] = \omega^2$. Lấy $a = 1$ và $b = \omega$. Các căn bậc hai là $\alpha = 1$ và $\beta = \omega^2$, nên $c = \omega^2$. Để kiểm tra, ta có $1 + \omega = -\omega^2$ trong $\mathcal{O}$, và sau khi chia cho $2$, phần tử $-\omega^2 - [\omega^2] = -2\omega^2 = 2(1 + \omega)$ có lớp $1 + \omega = \omega^2$.
:::

@fig:lwit-carry cho các giá trị của $c$ với mọi cặp trong $\mathbb{F}_5$. Số nhớ thông thường của các chữ số $0, \dots, 4$ chỉ có các giá trị $0$ và $1$.

::: figure fig:lwit-carry {fig=t5-lwit-carry width=0.7}
Số nhớ đầu tiên $c$ của $[a] + [b]$ trong $\mathbb{Z}_5$, ở hàng $a$ và cột $b$ trong $\mathbb{F}_5$. Bảng này đối xứng. Số nhớ là $0$ nếu $a = 0$, $b = 0$ hoặc $a + b = 0$. Nó là $4$ với $(1, 1), (1, 3)$, là $3$ với $(1, 2), (2, 2)$, là $2$ với $(3, 3), (3, 4)$, và là $1$ với $(2, 4), (4, 4)$.
:::

Các căn trong @eq:lwit-carry là dấu hiệu cho thấy ta đang dùng các tọa độ không phù hợp. Lũy thừa bậc $p$ của $c$ là
$$ c^p = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, a^ib^{p - i} , $$ {#eq:lwit-carry-power}
vì ánh xạ Frobenius giữ cố định các số nguyên $\frac1p\binom pi$ trong $k$. Công thức này không có căn. Vì vậy ta mô tả $x = \sum [a_i]p^i$ bằng dãy $x_i = a_i^{p^i}$ thay cho các $a_i$. Khi đó
$$ x = [x_0] + [x_1^{1/p}]p + [x_2^{1/p^2}]p^2 + \cdots $$ {#eq:lwit-coordinates}

Làm thế nào để tìm quy tắc cho mọi tọa độ của một tổng? Ta cố định $n$ và đặt $y_i = x_i^{1/p^n} \in k$. Khi đó $x_i^{1/p^i} = y_i^{p^{n - i}}$, và
$$ x \equiv \sum_{i = 0}^{n} p^i\,[y_i]^{p^{n - i}} \pmod{p^{n + 1}} . $$ {#eq:lwit-why-ghost}
Ở đây, ta có thể thay phần tử nâng $[y_i]$ bằng bất kỳ phần tử nâng nào khác của $y_i$. Điều này suy ra từ @lem:lcdv-congruence: phép nâng lên lũy thừa bậc $p^{n - i}$ biến một đồng dư modulo $p$ thành một đồng dư modulo $p^{n - i + 1}$, và nhân tử $p^i$ bù phần còn thiếu. Vậy lớp của $x$ modulo $p^{n + 1}$ là giá trị của đa thức cố định $\sum p^iX_i^{p^{n - i}}$ tại các phần tử nâng bất kỳ của các $y_i$. Các đa thức này là chủ đề của mục tiếp theo. Trong cách mô tả này, các phần tử $x$ được cộng và nhân như các số, và điều đó sẽ buộc quy tắc cho các tọa độ phải có một dạng duy nhất.

::: check chk:lwit-opening
1. Hãy tính số nhớ $c$ của $[3] + [3]$ trong $\mathbb{Z}_5$ từ @eq:lwit-carry, và so sánh với @fig:lwit-carry.
2. Hãy dùng @eq:lwit-carry để chứng tỏ rằng $c = 0$ khi $b = -a$ nếu $p$ lẻ. Điều gì xảy ra khi $p = 2$?
3. Trong $\mathbb{Z}_3$, các chữ số là $-1, 0, 1$. Hãy viết $7$ và $10$ bằng các chữ số này, rồi cộng hai số.
:::
