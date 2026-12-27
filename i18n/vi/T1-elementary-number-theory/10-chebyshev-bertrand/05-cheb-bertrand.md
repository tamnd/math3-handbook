---
title: Định đề Bertrand
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/05-cheb-bertrand.md
source_hash: "040188f3"
translator: agent
reviewed_by: ""
---

Năm 1845, cho một câu hỏi về hoán vị, Joseph Bertrand cần một số nguyên tố $p$ với $m < p < 2m - 2$ cho mỗi $m > 3$. Ông kiểm tra điều này với mọi $m$ đến ba triệu và dùng nó như một định đề [@bertrand1845]. Chebyshev chứng minh nó năm 1852 [@chebyshev1852]. Ramanujan đưa ra một chứng minh ngắn hơn năm 1919 [@ramanujan1919]. Chứng minh dưới đây là của Erdős, người công bố nó năm 1932, khi còn là sinh viên [@erdos1932].

::: theorem thm:cheb-bertrand (Định đề Bertrand)
Với mọi số nguyên $n \geq 1$, có một số nguyên tố $p$ với $n < p \leq 2n$.
:::

::: lean thm:cheb-bertrand
:::

Khẳng định này vẫn được gọi là **định đề Bertrand**, dù nó là một định lý. Chứng minh có hai phần. Các $n$ nhỏ được kiểm tra bằng một chuỗi số nguyên tố, và các $n$ lớn bằng hệ số nhị thức trung tâm.

::: proof
Các $n$ nhỏ. Trong chuỗi số nguyên tố
$$
2, \ 3, \ 5, \ 7, \ 13, \ 23, \ 43, \ 83, \ 163, \ 317, \ 631
$$
mỗi số hạng nhỏ hơn hai lần số hạng đứng trước nó. Cho $1 \leq n < 631$, và cho $q$ là số hạng đầu tiên của chuỗi với $q > n$. Nếu $q = 2$, thì $n = 1$ và $p = 2$ thỏa mãn. Trong trường hợp còn lại, số hạng $q'$ đứng trước $q$ không vượt quá $n$, và $q < 2q' \leq 2n$. Vậy $p = q$ thỏa mãn.

Các $n$ lớn. Cho $n \geq 512$, và giả sử không có số nguyên tố nào nằm trong $(n, 2n]$. Đặt $N = \binom{2n}{n}$. Theo @prop:cheb-central-primes, mọi ước nguyên tố $p$ của $N$ đều có $p \leq 2n/3$. Chia chúng thành hai loại.

- Các số nguyên tố $p \leq \sqrt{2n}$. Có ít hơn $\sqrt{2n}$ số như vậy, và mỗi số đóng góp $p^{v_p(N)} \leq 2n$.
- Các số nguyên tố $\sqrt{2n} < p \leq 2n/3$. Mỗi số đóng góp $p^{v_p(N)} \leq p$, và tích của chúng nhỏ hơn $4^{2n/3}$ theo @prop:cheb-primorial.

Cùng với @prop:cheb-central-bounds, điều này cho
$$
\frac{4^n}{2n} \leq N < (2n)^{\sqrt{2n}} \cdot 4^{2n/3}, \qquad \text{so} \qquad 4^{n/3} < (2n)^{1 + \sqrt{2n}} .
$$
Đặt $y = \sqrt{2n}$, nên $y \geq 32$. Lấy lôgarit và chia cho $y$, bất đẳng thức cuối cùng trở thành $h(y) < 0$, trong đó
$$
h(y) = \frac{\log 2}{3}\, y - 2 \Big( 1 + \frac{1}{y} \Big) \log y .
$$
Nhưng $h(32) = 7.39\ldots - 7.14\ldots > 0$, và với $y \geq 32$,
$$
h'(y) = \frac{\log 2}{3} - \frac{2}{y} - \frac{2}{y^2} + \frac{2 \log y}{y^2} > 0.231 - 0.063 - 0.002 > 0 .
$$
Vậy $h(y) > 0$ với mọi $y \geq 32$, mâu thuẫn.
:::

Hai phần chồng lên nhau, vì chuỗi phủ mọi $n < 631$ và bất đẳng thức phủ mọi $n \geq 512$. Một phép tính kỹ hơn cho thấy $4^{n/3} < (2n)^{1 + \sqrt{2n}}$ sai với mọi $n \geq 468$. @fig:cheb-bertrand-chain cho thấy chuỗi này.

::: figure fig:cheb-bertrand-chain {fig=t1-cheb-bertrand-chain width=0.95}
Chuỗi số nguyên tố từ 2 đến 631 trên thang lôgarit, với các lũy thừa của 2 ở bên dưới. Mỗi số nguyên tố nhỏ hơn hai lần số đứng trước nó, nên mỗi khoảng $(n, 2n]$ với $n < 631$ chứa một số hạng của chuỗi.
:::

## Các hệ quả

Định đề Bertrand chặn các khoảng cách giữa các số nguyên tố liên tiếp. Cho $p_k$ là số nguyên tố thứ $k$, nên $p_1 = 2$, $p_2 = 3$ và $p_3 = 5$.

::: proposition prop:cheb-gaps (Khoảng cách sau một số nguyên tố)
Với mọi $k \geq 1$, $p_{k + 1} < 2 p_k$. Vậy $p_k \leq 2^k$, và $\pi(2^k) \geq k$.
:::

::: proof
Theo @thm:cheb-bertrand với $n = p_k$, có một số nguyên tố nằm trong $(p_k, 2p_k]$. Số đó không phải $2p_k$, nên $p_{k + 1} < 2p_k$. Quy nạp từ $p_1 = 2$ cho $p_k \leq 2^k$. Vậy $k$ số nguyên tố $p_1, \dots, p_k$ đều không vượt quá $2^k$, và $\pi(2^k) \geq k$.
:::

Cùng phương pháp đó cho nhiều hơn. Ramanujan chứng minh rằng $(n, 2n]$ chứa ít nhất 2, 3, 4 và 5 số nguyên tố với $n \geq 6$, $9$, $15$ và $21$ [@ramanujan1919]. Chỉ có $n = 1, 2, 3, 5$ là có đúng một số nguyên tố trong $(n, 2n]$. Mỗi câu hỏi sau đây vẫn còn mở.

- Legendre hỏi rằng có phải luôn có một số nguyên tố nằm giữa $m^2$ và $(m + 1)^2$ hay không.
- Có vô hạn số nguyên tố sinh đôi, tức là các cặp $p$, $p + 2$ mà cả hai đều là số nguyên tố, hay không?
- Goldbach hỏi rằng có phải mọi số chẵn $n \geq 4$ đều là tổng của hai số nguyên tố hay không.

::: check chk:cheb-bertrand
1. Tìm số nguyên tố nhỏ nhất trong $(n, 2n]$ với $n = 10$, $100$ và $1000$.
2. Kéo dài chuỗi qua 631 thêm ba số nguyên tố, mỗi số nhỏ hơn hai lần số đứng trước.
3. Vì sao @thm:cheb-bertrand cho một số nguyên tố có đúng $d$ chữ số thập phân với mọi $d \geq 1$?
:::
