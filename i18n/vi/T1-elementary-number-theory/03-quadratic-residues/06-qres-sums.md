---
title: Tổng của ký hiệu Legendre và phi thặng dư nhỏ nhất
source: content/T1-elementary-number-theory/03-quadratic-residues/06-qres-sums.md
source_hash: "b2a97a1a"
translator: agent
reviewed_by: ""
---

Một nửa số phần tử khả nghịch modulo $p$ là thặng dư, nhưng là nửa nào? @fig:qres-runs cho thấy các thặng dư modulo 101 dưới dạng một mã vạch. Chúng trông có vẻ ngẫu nhiên, và nhiều phần của lý thuyết số cố gắng làm cho điều này chính xác. Mục này chứng minh hai phép đếm chính xác và một cận bằng các công cụ sơ cấp.

::: figure fig:qres-runs {fig=t1-qres-runs width=0.95}
Các thặng dư modulo 101: có một vạch tại mỗi $a$ từ 1 đến 100 là thặng dư bậc hai. Hình mẫu đối xứng, vì $-1$ là một thặng dư modulo 101. Dãy thặng dư liên tiếp dài nhất là $19, \dots, 25$.
:::

## Một tổng trên parabol

::: proposition prop:qres-quadratic-sum (Tổng trên một parabol)
Cho $p$ là một số nguyên tố lẻ và $p \nmid a$. Khi đó
$$
\sum_{x=0}^{p-1} \left(\frac{x^2 + a}{p}\right) = -1.
$$
:::

::: proof
Với mỗi $x$, số các $y$ modulo $p$ với $y^2 \equiv x^2 + a$ là $1 + \left(\frac{x^2 + a}{p}\right)$. Vậy số $N$ các cặp $(x, y)$ với $y^2 - x^2 \equiv a$ là $p + S$, trong đó $S$ là tổng. Ta đếm các cặp theo một cách khác. Đặt $u = y - x$ và $v = y + x$. Vì 2 là phần tử khả nghịch, các cặp $(x, y)$ và $(u, v)$ tương ứng một đối một, và điều kiện trở thành $uv \equiv a$. Mỗi phần tử khả nghịch trong $p - 1$ phần tử $u$ cho một $v$, và $u = 0$ không cho giá trị nào. Vậy $N = p - 1$ và $S = -1$.
:::

Tổng của $p$ số hạng $\pm 1$ (với nhiều nhất hai số 0) nhỏ hết mức có thể. Vậy các giá trị của $x^2 + a$ gần như đúng một nửa là thặng dư và một nửa là phi thặng dư. @exr:qres-consecutive dùng tổng này để đếm các cặp thặng dư liên tiếp $a, a + 1$. Có $(p - 4 - \left(\frac{-1}{p}\right))/4$ cặp như vậy, cho ra 24 với $p = 101$, như trong @fig:qres-runs.

## Các điểm trên một đường tròn

::: proposition prop:qres-circle-count (Các điểm trên một đường tròn)
Cho $p$ là một số nguyên tố lẻ và $p \nmid a$. Phương trình đồng dư $x^2 + y^2 \equiv a \pmod p$ có đúng $p - \left(\frac{-1}{p}\right)$ nghiệm $(x, y)$.
:::

::: proof
Với mỗi $x$ có $1 + \left(\frac{a - x^2}{p}\right)$ giá trị của $y$. Theo @prop:qres-multiplicative, $\left(\frac{a - x^2}{p}\right) = \left(\frac{-1}{p}\right) \left(\frac{x^2 - a}{p}\right)$. Vậy số nghiệm là
$$
p + \left(\frac{-1}{p}\right) \sum_{x=0}^{p-1} \left(\frac{x^2 - a}{p}\right) = p - \left(\frac{-1}{p}\right),
$$
theo @prop:qres-quadratic-sum với $-a$ thay cho $a$.
:::

Với $p = 13$ và $a = 1$ có $13 - 1 = 12$ điểm, được vẽ trong @fig:qres-circle-points. Với $p = 7$ có $7 + 1 = 8$ điểm. Đường tròn thực $x^2 + y^2 = 1$ có vô hạn điểm, nhưng số điểm của nó modulo $p$ gần với $p$, số điểm của một đường thẳng.

::: figure fig:qres-circle-points {fig=t1-qres-circle-points width=0.6}
Mười hai nghiệm của $x^2 + y^2 \equiv 1 \pmod{13}$ trong 169 cặp $(x, y)$. Hình mẫu đối xứng qua $x \mapsto -x$, $y \mapsto -y$ và phép đổi chỗ $x$ và $y$.
:::

Mọi lớp đồng dư $a$ đều là tổng của hai bình phương modulo $p$, vì $p - \left(\frac{-1}{p}\right) > 0$. Chương 6 đặt câu hỏi khó hơn cho các số nguyên: những $n$ nào là tổng của hai bình phương $x^2 + y^2$ với $x, y \in \mathbb{Z}$?

## Phi thặng dư nhỏ nhất

Gọi $n_p$ là phi thặng dư bậc hai nhỏ nhất modulo số nguyên tố lẻ $p$. @sec:qres-roots cần một phi thặng dư để khởi động thuật toán Tonelli-Shanks, và phép tìm $2, 3, 4, \dots$ dừng tại $n_p$. $n_p$ có thể lớn đến đâu?

::: proposition prop:qres-least-nonresidue (Phi thặng dư nhỏ nhất là nhỏ)
Cho $p$ là một số nguyên tố lẻ. Phi thặng dư nhỏ nhất $n_p$ là một số nguyên tố, và $n_p < \sqrt{p} + 1$.
:::

::: proof
Viết $n = n_p$. Khi đó $n > 1$. Nếu $n = bc$ với $1 < b, c < n$, thì $b$ và $c$ là thặng dư, và do đó $n$ cũng vậy theo @prop:qres-multiplicative. Vậy $n$ là một số nguyên tố.

Gọi $m$ là số nguyên nhỏ nhất với $mn > p$. Khi đó $(m - 1) n < p < mn$, nên $0 < mn - p < n$. Mọi số dương nhỏ hơn $n$ đều là thặng dư, nên $mn - p$ là một thặng dư, và $mn \equiv mn - p$ cũng vậy. Vì $n$ là một phi thặng dư, $m$ là một phi thặng dư, và $m \geq n$. Do đó $p > (m - 1) n \geq (n - 1) n > (n - 1)^2$, và $n - 1 < \sqrt{p}$.
:::

Cận này yếu. Với $p < 200$, phi thặng dư nhỏ nhất lớn nhất là 7, lần đầu tại $p = 71$, và dưới 1000 thì lớn nhất là 13, tại $p = 479$. @exr:qres-least-nonresidue-compute đi tới $10^6$. Năm 1919, Vinogradov chỉ ra rằng $n_p$ nhỏ hơn $p^{c}$ với mỗi $c > 1/(2\sqrt{e}) \approx 0.303$ và mọi $p$ đủ lớn. Burgess cải thiện số mũ thành $1/(4\sqrt{e}) \approx 0.152$ năm 1957 [@burgess1957], và tính đến tháng 12 năm 2026 chưa có số mũ nào tốt hơn có chứng minh đã được bình duyệt. Với giả thuyết Riemann tổng quát, Bach chứng minh $n_p < 2 (\ln p)^2$ [@bach1990].

Theo chiều ngược lại, $n_p$ không bị chặn. Cho $q_1, \dots, q_r$ là $r$ số nguyên tố đầu tiên. Chương 4 chỉ ra rằng mỗi $q_i$ là một thặng dư modulo mọi số nguyên tố $p \equiv 1 \pmod{8 q_1 \cdots q_r}$, và Chương 10 chỉ ra rằng có những số nguyên tố như vậy. Với chúng, $n_p > q_r$.

::: check chk:qres-sums
1. Hãy tính $\sum_{x=0}^{6} \left(\frac{x^2 + 1}{7}\right)$ từng số hạng một và so sánh với @prop:qres-quadratic-sum.
2. Phương trình $x^2 + y^2 \equiv 3 \pmod{11}$ có bao nhiêu nghiệm?
3. Hãy tìm $n_{23}$ và $n_{41}$, và kiểm tra cận của @prop:qres-least-nonresidue.
:::
