---
title: "Đặc trưng cộng tính"
source: content/D5-coding-theory/10-macwilliams/02-macw-characters.md
source_hash: "e71c9962"
translator: agent
reviewed_by: ""
---

Một tổng trên $C$ có thể kiểm tra điều kiện $v \in C^{\perp}$. Với $q = 2$, lấy các số $(-1)^{u \cdot v}$ với $u \in C$: chúng triệt tiêu nhau từng cặp, trừ khi tất cả đều bằng 1. Với $q$ lớn hơn, ta thay $-1$ bằng các căn khác của đơn vị.

Cho $q = p^m$ với $p$ nguyên tố, và đặt $\omega = e^{2\pi i/p}$. Từ đây trở đi, $p$ là đặc số của trường, và xác suất lật không còn xuất hiện.

::: definition def:macw-character (Đặc trưng cộng tính)
Một **đặc trưng cộng tính của trường hữu hạn** $\mathbb{F}_q$ là một ánh xạ $\chi$ từ $\mathbb{F}_q$ vào tập các số phức khác không, thỏa $\chi(a + b) = \chi(a) \chi(b)$ với mọi $a, b \in \mathbb{F}_q$. Nó là tầm thường nếu $\chi(a) = 1$ với mọi $a$.
:::

::: lean def:macw-character
:::

Từ $\chi(0) = \chi(0)^2$ ta được $\chi(0) = 1$. Gọi $\operatorname{Tr}$ là vết từ $\mathbb{F}_q$ xuống $\mathbb{F}_p$. Với $a, x \in \mathbb{F}_q$, đặt $\chi_a(x) = \omega^{\operatorname{Tr}(ax)}$. Số mũ là một phần tử của $\mathbb{F}_p$, và điều này có nghĩa vì $\omega^p = 1$.

::: proposition prop:macw-characters-all (Mọi đặc trưng cộng tính)
Các ánh xạ $\chi_a$ với $a \in \mathbb{F}_q$ là $q$ đặc trưng cộng tính khác nhau của $\mathbb{F}_q$, và không có đặc trưng cộng tính nào khác. Chỉ có $\chi_0$ là tầm thường.
:::

::: proof
Vết có tính cộng tính, nên mỗi $\chi_a$ là một đặc trưng cộng tính. Bây giờ cho $\chi$ là một đặc trưng cộng tính bất kỳ. Trong $\mathbb{F}_q$, tổng của $p$ bản sao của $x$ bằng 0, nên $\chi(x)^p = \chi(0) = 1$. Do đó $\chi(x) = \omega^{\lambda(x)}$ với đúng một $\lambda(x) \in \mathbb{F}_p$. Quy tắc của $\chi$ cho $\lambda(x + y) = \lambda(x) + \lambda(y)$. Vậy $\lambda$ là $\mathbb{F}_p$-tuyến tính, vì nhân với một phần tử của $\mathbb{F}_p$ là một phép cộng lặp lại. Theo @thm:ffc-trace-functionals, có đúng một $a$ sao cho $\lambda(x) = \operatorname{Tr}(ax)$ với mọi $x$, tức là sao cho $\chi = \chi_a$. Đặc trưng tầm thường có $\lambda = 0$ và $a = 0$.
:::

::: lean prop:macw-characters-all
:::

Với $q = p$, vết là ánh xạ đồng nhất, và $\chi_a(x) = \omega^{ax}$. Đây là các vectơ của biến đổi Fourier rời rạc (@def:cip-dft), sai khác dấu của số mũ và một hằng số nhân. @fig:macw-characters vẽ chúng với $q = 5$. Với $q = 2$ có một đặc trưng không tầm thường, đó là $\chi_1(x) = (-1)^x$. Với $\mathbb{F}_4 = \{0, 1, \beta, \beta + 1\}$, trong đó $\beta^2 = \beta + 1$, vết là $x + x^2$, và $\chi_1$ nhận các giá trị $1, 1, -1, -1$.

::: figure fig:macw-characters {fig=d5-macw-characters width=1}
Năm đặc trưng cộng tính của $\mathbb{F}_5$. Mỗi đường tròn là đường tròn đơn vị của mặt phẳng phức, và nhãn $x$ đặt tại điểm $\chi_a(x)$. Với $a \ne 0$, các điểm là các đỉnh của một ngũ giác đều, nên tổng của chúng bằng 0.
:::

::: proposition prop:macw-character-sum (Tổng của một đặc trưng)
Cho $\chi$ là một đặc trưng cộng tính của $\mathbb{F}_q$. Khi đó $\sum_{x \in \mathbb{F}_q} \chi(x)$ bằng $q$ nếu $\chi$ tầm thường, và bằng 0 trong trường hợp ngược lại.
:::

::: proof
Gọi $S$ là tổng đó. Nếu $\chi$ tầm thường thì $S = q$. Nếu không, có một $b$ với $\chi(b) \ne 1$. Khi đó $\chi(b) S = \sum_x \chi(b + x) = S$, vì $b + x$ chạy khắp $\mathbb{F}_q$ cùng với $x$. Vậy $S = 0$.
:::

::: lean prop:macw-character-sum
:::

::: proposition prop:macw-code-sum (Tổng trên một mã)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$, cho $v \in \mathbb{F}_q^n$, và cho $\chi$ là một đặc trưng cộng tính không tầm thường của $\mathbb{F}_q$. Khi đó
$$ \sum_{u \in C} \chi(u \cdot v) = \begin{cases} |C| & \text{nếu } v \in C^{\perp} , \\ 0 & \text{nếu } v \notin C^{\perp} . \end{cases} $$ {#eq:macw-code-sum}
:::

::: proof
Nếu $v \in C^{\perp}$ thì mọi số hạng đều bằng $\chi(0) = 1$. Nếu $v \notin C^{\perp}$ thì ánh xạ tuyến tính $u \mapsto u \cdot v$ từ $C$ vào $\mathbb{F}_q$ khác 0, nên nó là toàn ánh. Nó nhận mỗi giá trị cùng một số lần, cụ thể là $|C|/q$ lần. Vậy tổng bằng $|C|/q$ nhân với tổng trong @prop:macw-character-sum, tức là bằng 0.
:::

::: lean prop:macw-code-sum
:::

Chứng minh dùng tính tuyến tính của $C$. Với tập $C = \{00, 01, 10\}$ và $v = 11$, tổng bằng $1 - 1 - 1 = -1$.

## Đặc trưng của các nhóm hữu hạn {#sec:macw-link-a8 link=A8}

Định nghĩa và @prop:macw-character-sum vẫn đúng khi thay $(\mathbb{F}_q, +)$ bằng một nhóm giao hoán hữu hạn bất kỳ. A8 nghiên cứu mọi nhóm hữu hạn. Ở đó, một [[group-character|đặc trưng]] là vết của một biểu diễn, và với một nhóm giao hoán, nó là một tổng của các ánh xạ như trong định nghĩa của ta.

::: check chk:macw-characters
1. Cho $\chi = \chi_2$ với $q = 5$. Tính $\chi(4)$ dưới dạng một lũy thừa của $\omega$. Với $x$ nào thì $\chi(x) = \omega$?
2. Trường $\mathbb{F}_8$ có bao nhiêu đặc trưng cộng tính, và chúng nhận những giá trị nào?
3. Cho $C$ là mã lặp nhị phân độ dài 3. Tổng trong @prop:macw-code-sum bằng bao nhiêu với $v = 110$ và với $v = 100$?
:::
