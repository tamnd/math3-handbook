---
title: "Các phi thặng dư nhỏ nhất"
source: content/T3-analytic-number-theory/10-large-sieve/07-anls-nonresidues.md
source_hash: "629c286d"
translator: agent
reviewed_by: ""
---

Với một số nguyên tố lẻ $p$, gọi $n_p$ là phi thặng dư bậc hai dương nhỏ nhất modulo $p$. Đó là một số nguyên tố, và $n_p < \sqrt p + 1$ (@prop:qres-least-nonresidue). Nó có thể lớn tới đâu?

## Bảng số

Nếu các số nguyên tố $2, 3, 5, \dots$ xử sự như những đồng xu độc lập, thì $n_p$ bằng $p_k$, số nguyên tố thứ $k$, với tỉ lệ $2^{-k}$ của mọi số nguyên tố $p$. Bảng sau đếm trên 9591 số nguyên tố lẻ nhỏ hơn $10^5$.

| $n_p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số các $p$ | 4808 | 2408 | 1202 | 602 | 306 | 152 | 65 | 32 | 9 | 6 | 1 |
| $2^{-k} \cdot 9591$ | 4795.5 | 2397.8 | 1198.9 | 599.4 | 299.7 | 149.9 | 74.9 | 37.5 | 18.7 | 9.4 | 4.7 |

Trung bình của $n_p$ là 3.6004. Giá trị lớn nhất là 31, và nó chỉ xuất hiện với $p = 31\,391$. @fig:anls-nonresidue cho thấy các tỉ lệ này.

::: figure fig:anls-nonresidue {fig=t3-anls-nonresidue width=0.8}
Tỉ lệ các số nguyên tố lẻ nhỏ hơn $10^5$ có phi thặng dư nhỏ nhất cho trước (chấm đặc), và các lũy thừa $2^{-k}$ (vòng tròn trên một đường nét đứt). Thang đứng là thang lôgarit.
:::

Với một $k$ cố định, tỉ lệ $2^{-k}$ là một định lý: theo luật thuận nghịch bậc hai, điều kiện này là một điều kiện trên lớp của $p$ modulo $8 p_2 \cdots p_k$. Người ta phỏng đoán rằng $n_p = O_\varepsilon(p^\varepsilon)$ với mọi $\varepsilon > 0$. Sàng lớn cho thấy chỉ có ít ngoại lệ, và đây là lần đầu tiên Linnik dùng nó.

## Vì sao sàng lớn thích hợp

Cho $p$ là một số nguyên tố với $n_p > y$. Khi đó các số mà mọi thừa số nguyên tố đều không vượt quá $y$ là thặng dư bậc hai, nên chúng bỏ trống *một nửa* số lớp modulo $p$. Nếu có nhiều $p$ như vậy, thì cái sàng nói rằng chỉ có ít số loại này. Nhưng thực ra có nhiều số loại này.

::: lemma lem:anls-exceptions
Cho $N \ge 1$ và $y \ge 1$ là các số thực. Gọi $B$ là số các số nguyên tố lẻ $p \le N$ với $n_p > y$, và gọi $\Psi$ là số các số nguyên dương $n \le N^2$ không có thừa số nguyên tố nào lớn hơn $y$. Khi đó
$$ B \le \frac{2N^2}\Psi . $$ {#eq:anls-exceptions}
:::

::: proof
Gọi $\mathcal Z$ là tập gồm $\Psi$ số nguyên đó. Nó nằm trong $(0, N^2]$. Cho $p$ là một trong $B$ số nguyên tố. Khi đó $y < n_p < p$, nên $p$ không chia hết phần tử nào của $\mathcal Z$. Mỗi phần tử là một tích các số nguyên tố không vượt quá $y$, và các số nguyên tố này là thặng dư bậc hai modulo $p$. Vậy $\mathcal Z$ bỏ trống lớp 0 và $\frac{p - 1}2$ lớp phi thặng dư. Với $\nu(p) = \frac{p + 1}2$ ta có $\frac{\nu(p)}{p - \nu(p)} = \frac{p + 1}{p - 1} > 1$. Với mọi số nguyên tố khác, lấy $\nu = 0$. Ta dùng @thm:anls-sieve với $Q = \lfloor N \rfloor$. Trong $L$ ta chỉ để lại các số hạng mà $q$ là một trong $B$ số nguyên tố, nên $L \ge B$. Do đó $\Psi \cdot B \le N^2 + N^2$.
:::

Bổ đề này mạnh khi $y$ là một lũy thừa nhỏ của $N$.

## Các số chỉ có thừa số nguyên tố nhỏ

::: lemma lem:anls-smooth
Với mọi số nguyên $k \ge 2$, tồn tại một hằng số $c_k > 0$ có tính chất sau. Với mọi số thực $x \ge 1$, có ít nhất $c_k x$ số nguyên dương $n \le x$ không có thừa số nguyên tố nào lớn hơn $x^{1/k}$.
:::

::: proof
Đặt $u = x^{1/k}$, và gọi $\mathcal P$ là tập các số nguyên tố $p$ với $u^{1 - 1/k} < p \le u$. Theo công thức Mertens thứ hai (@thm:ands-mertens), tổng của $\frac1p$ trên $\mathcal P$ tiến tới $-\log(1 - \frac1k) > \frac1k$ khi $x \to \infty$. Vậy tổng này ít nhất là $\frac1{2k}$ với $x$ lớn hơn một $x_k$ nào đó.

Lấy $k$ số nguyên tố $q_1, \dots, q_k$ từ $\mathcal P$, có tính đến thứ tự và cho phép lặp lại. Tích của chúng không vượt quá $u^k = x$ và lớn hơn $u^{k - 1}$. Với mỗi số nguyên dương $m \le \frac x{q_1 \cdots q_k}$, số $n = m q_1 \cdots q_k$ không vượt quá $x$. Ở đây $m < u$, nên $n$ không có thừa số nguyên tố nào lớn hơn $u$. Vì $\lfloor t \rfloor \ge \frac t2$ với $t \ge 1$, số tất cả các bộ $(m, q_1, \dots, q_k)$ ít nhất là
$$ \sum_{q_1, \dots, q_k \in \mathcal P} \frac x{2 q_1 \cdots q_k} = \frac x2 \Big( \sum_{p \in \mathcal P} \frac1p \Big)^k \ge \frac x{2(2k)^k} . $$
Cùng một $n$ xuất hiện bao nhiêu lần? Một số $n \le u^k$ có nhiều nhất $\frac k{1 - 1/k} \le 2k$ thừa số nguyên tố thuộc $\mathcal P$, tính cả bội. Vậy nó đến từ nhiều nhất $(2k)^k$ bộ. Với $x \ge x_k$ có ít nhất $\frac x{2(2k)^{2k}}$ số $n$ như vậy. Với $1 \le x < x_k$, chỉ riêng số $n = 1$ là đủ nếu $c_k \le \frac1{x_k}$.
:::

::: theorem thm:anls-linnik (Linnik)
Với mọi $\varepsilon > 0$, tồn tại một hằng số $C(\varepsilon)$ sao cho với mọi $N \ge 1$, có nhiều nhất $C(\varepsilon)$ số nguyên tố lẻ $p \le N$ không có phi thặng dư bậc hai nào từ 1 đến $N^\varepsilon$.
:::

::: proof
Ta có thể giả sử $\varepsilon \le 1$. Đặt $k = \lceil \frac2\varepsilon \rceil \ge 2$ và $x = N^2$. Khi đó $x^{1/k} \le N^\varepsilon$. Theo @lem:anls-smooth, có ít nhất $c_k N^2$ số nguyên dương không vượt quá $N^2$ mà không có thừa số nguyên tố nào lớn hơn $N^\varepsilon$. Vậy @lem:anls-exceptions với $y = N^\varepsilon$ cho $B \le \frac2{c_k}$.
:::

Định lý so sánh $n_p$ với $N^\varepsilon$ chứ không phải với $p^\varepsilon$. Các khoảng $(\sqrt N, N]$ khắc phục điều này: số các $p \le N$ với $n_p > p^\varepsilon$ là $O_\varepsilon(\log\log N)$ với $N \ge 3$.

::: check chk:anls-nonresidues
1. Hãy tìm $n_7$, $n_{23}$ và $n_{71}$.
2. Với những $p$ nào thì $n_p > 3$? Hãy cho các lớp modulo 24.
3. Trong chứng minh của @lem:anls-exceptions, ta dùng việc $\mathcal Z$ bỏ trống khoảng một nửa số lớp, chứ không chỉ một lớp, ở đâu?
:::
