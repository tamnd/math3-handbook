---
title: Phần tử khả nghịch và phần tử lũy đẳng của vành số nguyên modulo n
source: content/A4-rings/07-chinese-remainder-rings/06-rcrt-zn.md
source_hash: "34e8980a"
translator: agent
reviewed_by: ""
---

Cho $n \geq 2$ có phân tích thành thừa số nguyên tố $n = p_1^{k_1} p_2^{k_2} \cdots p_r^{k_r}$, với $r$ số nguyên tố phân biệt. Các lũy thừa nguyên tố $p_i^{k_i}$ đôi một nguyên tố cùng nhau, nên @cor:rcrt-f1 cho
$$ \mathbb{Z}/n \;\cong\; \mathbb{Z}/p_1^{k_1} \times \mathbb{Z}/p_2^{k_2} \times \dots \times \mathbb{Z}/p_r^{k_r} . $$ {#eq:rcrt-zn}
Với các kết quả về tích của @sec:rcrt-products, mỗi câu hỏi về $\mathbb{Z}/n$ trở thành một câu hỏi về $\mathbb{Z}/p^k$ với một lũy thừa nguyên tố. Mục này tìm các phần tử khả nghịch, các phần tử lũy đẳng và các căn bậc hai của $1$ theo cách này.

## Các phần tử khả nghịch

Theo phần 1 của @prop:rcrt-units-product, @eq:rcrt-zn cho một đẳng cấu nhóm
$$ (\mathbb{Z}/n)^\times \;\cong\; (\mathbb{Z}/p_1^{k_1})^\times \times \dots \times (\mathbb{Z}/p_r^{k_r})^\times . $$ {#eq:rcrt-units-zn}
A3 đã chứng minh điều này cho hai nhân tử nguyên tố cùng nhau chỉ bằng nhóm (@cor:sdp-units-crt). Ở đây nó suy ra từ cấu trúc vành. Một số nguyên nguyên tố cùng nhau với $p^k$ khi và chỉ khi $p$ không chia hết nó, nên $\mathbb{Z}/p^k$ có $p^k - p^{k-1}$ phần tử khả nghịch. Đếm hai vế của @eq:rcrt-units-zn:
$$ \varphi(n) = \prod_{i=1}^{r} p_i^{k_i - 1}(p_i - 1) . $$
Đây là công thức của F1 cho hàm phi Euler, giờ với một chứng minh bằng vành.

@fig:rcrt-units-grid cho thấy trường hợp $n = 21$. Một lớp là phần tử khả nghịch khi và chỉ khi số dư của nó modulo $3$ là phần tử khả nghịch và số dư của nó modulo $7$ là phần tử khả nghịch.

::: figure fig:rcrt-units-grid {fig=a4-rcrt-units-grid width=0.9}
Các lớp của $\mathbb{Z}/21$ trong một lưới, với các hàng cho các số dư modulo $3$ và các cột cho các số dư modulo $7$. Các ô tô đậm là $12$ phần tử khả nghịch. Chúng lấp đầy khối gồm các hàng $1$, $2$ và các cột $1$ đến $6$, tức là $(\mathbb{Z}/3)^\times \times (\mathbb{Z}/7)^\times$.
:::

A3, Chương 8 đã tìm nhóm $(\mathbb{Z}/p^k)^\times$ với mỗi lũy thừa nguyên tố (@prop:fab-units-structure). Với một số nguyên tố lẻ, nó là nhóm cyclic cấp $p^{k-1}(p - 1)$. Với $p = 2$, nó tầm thường khi $k = 1$, là nhóm cyclic cấp $2$ khi $k = 2$, và là $\mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$ khi $k \geq 3$. Cùng với @eq:rcrt-units-zn, điều này cho cấu trúc của mọi $(\mathbb{Z}/n)^\times$. Chẳng hạn,
$$ (\mathbb{Z}/21)^\times \cong \mathbb{Z}/2 \times \mathbb{Z}/6, \qquad (\mathbb{Z}/40)^\times \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \times \mathbb{Z}/4 . $$
@cor:fab-units-cyclic cho biết nhóm nào trong các nhóm này là cyclic.

## Các phần tử lũy đẳng

::: proposition prop:rcrt-idempotents-zn (Các phần tử lũy đẳng của vành số nguyên modulo n)
Cho $n \geq 2$ có $r$ ước nguyên tố phân biệt. Khi đó $\mathbb{Z}/n$ có đúng $2^r$ phần tử lũy đẳng. Cho $p^k$ là lũy thừa chính xác của một số nguyên tố $p$ trong $n$. Với mỗi tập $S$ các ước nguyên tố của $n$ có một phần tử lũy đẳng $e$, với $e \equiv 1$ modulo $p^k$ khi $p$ thuộc $S$ và $e \equiv 0$ modulo $p^k$ với các $p$ còn lại.
:::

::: proof
Trước hết cho $n = p^k$. Nếu $e^2 \equiv e \pmod{p^k}$, thì $p^k$ chia hết $e(e - 1)$. Các số nguyên $e$ và $e - 1$ nguyên tố cùng nhau, nên $p$ chia hết tối đa một trong hai số, và $p^k$ chia hết số đó. Vậy $e \equiv 0$ hoặc $e \equiv 1$, và $\mathbb{Z}/p^k$ chỉ có các phần tử lũy đẳng $0$ và $1$.

Với $n$ tổng quát, một phần tử lũy đẳng của tích @eq:rcrt-zn là một bộ các phần tử lũy đẳng (@prop:rcrt-units-product). Mỗi vị trí là $0$ hoặc $1$, và các vị trí có $1$ tạo thành tập $S$. Có $2^r$ bộ như vậy.
:::

Vậy số phần tử lũy đẳng chỉ phụ thuộc vào số ước nguyên tố, không phụ thuộc vào các lũy thừa của chúng. Với $n = 30$ có $2^3 = 8$ phần tử, các đỉnh của @fig:rcrt-idempotents. Với $n = 12 = 4 \cdot 3$ có $4$ phần tử: các số $0$, $1$, $4$ và $9$. Ở đây $9 \equiv 1 \pmod 4$ và $9 \equiv 0 \pmod 3$. Với @prop:rcrt-idempotent-split, mỗi phần tử lũy đẳng tách $\mathbb{Z}/n$ thành hai nhân tử, và các phần tử lũy đẳng $e_i$ chỉ có một số $1$ tách nó thành $r$ nhân tử của @eq:rcrt-zn.

## Căn bậc hai của một

Một trường chỉ có hai căn bậc hai $1$ và $-1$ của $1$, vì $x^2 - 1 = (x - 1)(x + 1)$ và một trường không có ước của không. Trong $\mathbb{Z}/n$ có thể có nhiều hơn. @fig:rcrt-square-roots cho thấy bốn căn bậc hai của $1$ trong $\mathbb{Z}/15$.

::: figure fig:rcrt-square-roots {fig=a4-rcrt-square-roots width=0.8}
Lưới của $\mathbb{Z}/15$ như trong @fig:rcrt-opening. Các ô tô đậm chứa $1$, $4$, $11$ và $14$, có bình phương bằng $1$. Chúng nằm ở chỗ các hàng $1$ và $2$ gặp các cột $1$ và $4$, vì $\pm 1$ là các căn bậc hai của $1$ modulo $3$ và modulo $5$.
:::

::: proposition prop:rcrt-square-roots (Số căn bậc hai của một)
Cho $n = 2^{k_0} p_1^{k_1} \cdots p_r^{k_r}$ với các số nguyên tố lẻ $p_1, \dots, p_r$, $r \geq 0$ và $k_0 \geq 0$. Số các $x$ trong $\mathbb{Z}/n$ với $x^2 = 1$ là $2^r c$, trong đó $c = 1$ khi $k_0 \leq 1$, $c = 2$ khi $k_0 = 2$, và $c = 4$ khi $k_0 \geq 3$.
:::

::: proof
Theo @eq:rcrt-zn, $x^2 = 1$ trong $\mathbb{Z}/n$ khi và chỉ khi $x^2 = 1$ trong mỗi nhân tử. Vậy số căn bậc hai của $1$ là tích của các số tương ứng cho các nhân tử.

Cho $p$ là một số nguyên tố lẻ. Nếu $x^2 \equiv 1 \pmod{p^k}$, thì $p^k$ chia hết $(x - 1)(x + 1)$. Hai thừa số hơn kém nhau $2$, nên số nguyên tố lẻ $p$ chia hết tối đa một trong hai, và $p^k$ chia hết thừa số đó. Vậy $x \equiv \pm 1$, và đây là hai lớp khác nhau. Với $p = 2$, các căn bậc hai của $1$ là các phần tử có cấp không quá $2$ trong $(\mathbb{Z}/2^k)^\times$. Theo @prop:fab-units-structure có $1$ căn khi $k = 1$, có $2$ căn khi $k = 2$, và có $4$ căn khi $k \geq 3$, các phần tử có cấp không quá $2$ trong $\mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$.
:::

Với $n = 15$ số căn là $2^2 = 4$, và với $n = 8$ nó là $4$: các số $1$, $3$, $5$ và $7$. Với $n$ lẻ, các căn bậc hai của $1$ và các phần tử lũy đẳng tương ứng với nhau. Nếu $e$ lũy đẳng, thì $u = 2e - 1$ có $u^2 = 4e^2 - 4e + 1 = 1$. Ngược lại, $e = (1 + u)/2$, vì $2$ là phần tử khả nghịch modulo một $n$ lẻ.

Một căn bậc hai của $1$ khác $\pm 1$ tách $n$. Nếu $u^2 \equiv 1$ và $u \not\equiv \pm 1 \pmod n$, thì $n$ chia hết $(u - 1)(u + 1)$ nhưng không chia hết thừa số nào. Vậy $\gcd(u - 1, n)$ là một ước của $n$ khác $1$ và $n$. Với $n = 15$ và $u = 4$ điều này cho $\gcd(3, 15) = 3$. Một số phương pháp phân tích các số nguyên lớn tìm kiếm một $u$ như vậy.

::: check chk:rcrt-zn
1. Viết $(\mathbb{Z}/45)^\times$ thành một tích các nhóm cyclic, và tìm $\varphi(45)$.
2. Liệt kê các phần tử lũy đẳng của $\mathbb{Z}/36$.
3. Có bao nhiêu căn bậc hai của $1$ trong $\mathbb{Z}/24$? Liệt kê chúng.
:::
