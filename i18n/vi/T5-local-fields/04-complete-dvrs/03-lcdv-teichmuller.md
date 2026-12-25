---
title: "Đại diện Teichmüller"
source: content/T5-local-fields/04-complete-dvrs/03-lcdv-teichmuller.md
source_hash: "f2a0e13b"
translator: agent
reviewed_by: ""
---

Trong @eq:lcdv-powers-of-two, các lũy thừa $2^{5^n}$ hội tụ. Lý do là mỗi bước đều tiến thêm được một chút.

::: lemma lem:lcdv-congruence (Lũy thừa bậc $p$ làm mạnh thêm một đồng dư thức)
Cho $k$ có đặc số $p > 0$, và cho $x, y \in \mathcal{O}_K$ với $x \equiv y \pmod{\pi^n}$ với một $n \geq 1$ nào đó. Khi đó $x^{p^s} \equiv y^{p^s} \pmod{\pi^{n + s}}$ với mọi $s \geq 0$.
:::

::: proof
Chỉ cần xét $s = 1$. Viết $x = y + \pi^nz$. Trong công thức nhị thức cho $x^p$, các số hạng chứa $(\pi^nz)^i$ với $1 \leq i \leq p - 1$ có hệ số chia hết cho $p$, nên chúng chia hết cho $\pi^{n + 1}$. Số hạng cuối chia hết cho $\pi^{pn}$, và $pn \geq n + 1$.
:::

::: lean lem:lcdv-congruence
:::

Nếu hai phần tử nâng của một phần tử $b \in k$ khác nhau thì các lũy thừa bậc $p^n$ của chúng vẫn gần nhau. Như vậy kết quả không còn phụ thuộc vào cách chọn phần tử nâng. Cái giá phải trả là lớp cũng bị nâng lên lũy thừa bậc $p^n$, nên ta phải xuất phát từ một căn bậc $p^n$ trong $k$. Một trường $k$ có đặc số $p$ là [[perfect-field|hoàn chỉnh]] khi và chỉ khi mỗi $a \in k$ có một căn bậc $p$ trong $k$. Căn này là duy nhất, và ta viết $a^{1/p^n}$ cho căn bậc $p^n$. Mọi trường hữu hạn đều hoàn chỉnh.

::: theorem thm:lcdv-teichmuller (Các đại diện nhân tính)
Cho $k$ là một trường hoàn chỉnh có đặc số $p > 0$.

1. Có đúng một ánh xạ $k \to \mathcal{O}_K$, viết là $a \mapsto [a]$, sao cho $[a]$ nằm trong lớp $a$ và $[ab] = [a][b]$ với mọi $a, b \in k$.
2. Nếu $x_n \in \mathcal{O}_K$ là một phần tử bất kỳ trong lớp của $a^{1/p^n}$ thì
$$ x_n^{p^n} \equiv [a] \pmod{\pi^{n + 1}} , \qquad [a] = \lim_{n \to \infty} x_n^{p^n} . $$ {#eq:lcdv-teichmuller}
3. Một phần tử $x \in \mathcal{O}_K$ có dạng $[a]$ khi và chỉ khi $x$ là một lũy thừa bậc $p^n$ trong $\mathcal{O}_K$ với mỗi $n$.
4. Nếu $K$ có đặc số $p$ thì ta còn có $[a + b] = [a] + [b]$.
:::

::: proof
Trước hết ta xây dựng $[a]$, sau đó suy ra các tính chất của nó. Với mỗi $n$, chọn $x_n$ trong lớp của $a^{1/p^n}$. Các phần tử $x_{n + 1}^p$ và $x_n$ nằm trong cùng một lớp, nên theo @lem:lcdv-congruence với $s = n$ ta có
$$ x_{n + 1}^{p^{n + 1}} \equiv x_n^{p^n} \pmod{\pi^{n + 1}} . $$
Vậy dãy $x_n^{p^n}$ hội tụ, và giới hạn $[a]$ của nó đồng dư với $x_n^{p^n}$ modulo $\pi^{n + 1}$. Với $n = 0$, điều này nói rằng $[a]$ nằm trong lớp của $x_0$, tức là $a$. Nếu $x_n'$ là một cách chọn khác thì $x_n' \equiv x_n \pmod \pi$ và $x_n'^{p^n} \equiv x_n^{p^n} \pmod{\pi^{n + 1}}$. Vậy giới hạn không phụ thuộc vào cách chọn, và phần 2 đúng.

Nếu $y_n$ nằm trong lớp của $b^{1/p^n}$ thì $x_ny_n$ nằm trong lớp của $(ab)^{1/p^n}$. Lấy giới hạn, ta được $[ab] = [a][b]$. Nếu $K$ có đặc số $p$ thì $(x_n + y_n)^{p^n} = x_n^{p^n} + y_n^{p^n}$, và lấy giới hạn ta được phần 4.

Cho $s: k \to \mathcal{O}_K$ là một ánh xạ như trong phần 1. Khi đó $s(a) = s(a^{1/p^n})^{p^n}$, và ta có thể chọn $s(a^{1/p^n})$ làm $x_n$. Vậy $s(a) \equiv [a] \pmod{\pi^{n + 1}}$ với mọi $n$, và $s(a) = [a]$.

Đối với phần 3, ta có $[a] = [a^{1/p^n}]^{p^n}$. Ngược lại, giả sử với mỗi $n$ ta có $x = y_n^{p^n}$ với một $y_n \in \mathcal{O}_K$, và gọi $a$ là lớp của $x$. Khi đó $y_n$ nằm trong lớp của $a^{1/p^n}$. Theo phần 2, dãy hằng $x$ có giới hạn $[a]$.
:::

::: lean thm:lcdv-teichmuller
:::

Phần tử $[a]$ được gọi là **đại diện Teichmüller** của $a$. Ta có $[0] = 0$ và $[1] = 1$. Vậy các phần tử $[a]$ là một hệ đại diện chứa $0$, và ta áp dụng được @thm:lcmp-expansion: mỗi $x \in \mathcal{O}_K$ là một tổng
$$ x = \sum_{i \geq 0} [a_i]\pi^i , \qquad a_i \in k , $$ {#eq:lcdv-teichmuller-digits}
với đúng một dãy $a_0, a_1, a_2, \ldots$

::: corollary cor:lcdv-teichmuller-finite (Trường thặng dư hữu hạn) {lean="none: chứng minh cần giới hạn của các lũy thừa x mũ q mũ n, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường hữu hạn có $q$ phần tử. Khi đó các $[a]$ với $a \neq 0$ là $q - 1$ căn của đơn vị trong $K$ có cấp nguyên tố cùng nhau với $p$. Với mỗi $x \in \mathcal{O}_K$ trong lớp $a$, ta có $[a] = \lim x^{q^n}$.
:::

::: proof
Với $a \neq 0$, ta có $[a]^{q - 1} = [a^{q - 1}] = 1$. Có $q - 1$ phần tử $[a]$ như vậy và chúng khác nhau, nên theo @prop:lhen-roots-of-unity chúng là tất cả các căn của đơn vị có cấp nguyên tố cùng nhau với $p$. Với $q = p^f$, ta có $a^{1/q^n} = a$, nên ta có thể chọn $x$ làm $x_{fn}$ trong phần 2 của định lý.
:::

@fig:lcdv-teichmuller cho thấy bốn đại diện $[1], [2], [3], [4]$ trong $\mathbb{Z}_5$. Trong cây của các đĩa, mỗi đại diện là một đường đi vô hạn.

::: figure fig:lcdv-teichmuller {fig=t5-lcdv-teichmuller width=0.95}
Bốn căn bậc bốn của đơn vị trong $\mathbb{Z}_5$ trên cây của các lớp thặng dư modulo $5$, $25$ và $125$. Lớp của $2$ modulo $5$ chứa $[2]$, số này đồng dư với $7$ modulo $25$ và với $57$ modulo $125$. Với $[4] = -1$, mọi chữ số đều là $4$.
:::

::: example ex:lcdv-teichmuller-two (Số $[2]$ trong $\mathbb{Z}_5$)
Phần 2 của định lý nói rằng $2^{5^n} \equiv [2] \pmod{5^{n + 1}}$. Vậy số thứ năm trong @eq:lcdv-powers-of-two cho ta
$$ [2] \equiv 2057 = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 \pmod{5^5} . $$
Vì $[2]^2 = [4]$ và $[4] = -1$, đây là một căn bậc hai của $-1$. Ta kiểm tra: $2057^2 + 1 = 4231250 = 5^5 \cdot 1354$. Căn còn lại là $[3] = [-1][2] = -[2]$.
:::

::: example ex:lcdv-digits-of-two (Số 2 viết bằng các chữ số mới)
Ta viết $2 = \sum [a_i]5^i$ trong $\mathbb{Z}_5$. Chữ số đầu tiên là $a_0 = 2$, và
$$ 2 - [2] \equiv 2 - 2057 = -5 \cdot 411 \pmod{5^5} . $$
Ta có $-411 \equiv 4 \pmod 5$, nên $a_1 = 4$. Với $[4] = -1$, phần còn lại là $-411 + 1 = -5 \cdot 82$, và $-82 \equiv 3 \pmod 5$, nên $a_2 = 3$. Phần còn lại tiếp theo là $-82 - [3] = -82 + [2] \equiv 1975 \pmod{5^3}$, và $1975 = 5^2 \cdot 79$. Vậy $a_3 = 0$. Ở đây số nguyên $2$ có vô hạn chữ số: $2 = [2] + [4]5 + [3]5^2 + [0]5^3 + [4]5^4 + \cdots$ Thật vậy, một tổng hữu hạn nằm trong $\mathbb{Z}[i]$ với $i = [2]$. Phần thực của nó chia hết cho $5$, vì chữ số đầu tiên là $i$, nên tổng đó khác $2$.
:::

::: pitfall pit:lcdv-teichmuller-sum (Các chữ số không bảo toàn tổng)
Trong $\mathbb{Z}_5$, ta có $[1] + [1] = 2$, và $2 \neq [2]$. Vậy tổng của hai chuỗi @eq:lcdv-teichmuller-digits có số nhớ. Trong đặc số $0$, không có cách chọn đại diện nào tránh được số nhớ. Nếu tổng được bảo toàn thì một đại diện $x$ của $1$ sẽ thỏa mãn $px = 0$, và điều này buộc $x = 0$. Khi $\pi = p$, các số nhớ được cho bởi các đa thức, và Chương 9 tìm ra chúng.
:::

::: check chk:lcdv-teichmuller
1. Tính $[2]$ và $[3]$ trong $\mathbb{Z}_7$ modulo $49$ từ $2^7$ và $3^7$.
2. Những phần tử nào của $\mathbb{F}_9((t))$ có dạng $[a]$?
3. Cho $k = \mathbb{F}_p(s)$, một trường không hoàn chỉnh, và $K = k((t))$. Với những $a \in k$ nào thì phần 2 của @thm:lcdv-teichmuller vẫn có nghĩa?
:::
