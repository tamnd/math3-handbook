---
title: "Các số hạng dương và phép so sánh"
source: content/S20-sequences-and-series/10-infinite-sums/05-inf-compare.md
source_hash: "3227ce4a"
translator: agent
reviewed_by: ""
---

Khi mọi số hạng của một chuỗi đều dương, các tổng riêng chỉ đi lên. Khi đó chỉ có hai trường hợp: các tổng riêng lớn vượt mọi số, hoặc chúng nằm dưới một cận nào đó. Mục này chứng tỏ rằng trong trường hợp thứ hai, chuỗi có tổng. Sau đó, nó so sánh các chuỗi với nhau.

## Các tổng riêng bị chặn

Nếu $a_k \ge 0$ với mọi $k$, thì $S_{n+1} = S_n + a_{n+1} \ge S_n$. Vậy các tổng riêng không bao giờ giảm: chúng tạo thành một dãy không giảm. Điều này yếu hơn một dãy số tăng theo nghĩa của @def:npt-monotone, vì một số hạng $a_{n+1} = 0$ cho $S_{n+1} = S_n$. Các tổng riêng không thể nhảy như trong @sec:inf-no-sum.

::: theorem thm:inf-bounded (Các tổng riêng bị chặn)
Cho $a_k \ge 0$ với mọi $k$. Nếu có một số $M$ sao cho $S_n \le M$ với mọi $n$, thì chuỗi $a_1 + a_2 + \dots$ có một tổng $S$, và $S \le M$.
:::

::: proof
Ta dựng các đoạn $[L_0, R_0]$, $[L_1, R_1]$, $\dots$, mỗi đoạn nằm trong đoạn đứng trước nó và rộng bằng một nửa đoạn đó. Mỗi đoạn có hai tính chất: có một tổng riêng ít nhất bằng đầu mút trái của nó, và không có tổng riêng nào lớn hơn đầu mút phải của nó. Đoạn thứ nhất là $[S_1, M]$. Nếu đã dựng được $[L, R]$, gọi $c = \frac{L + R}{2}$ là trung điểm của nó. Nếu có một tổng riêng ít nhất bằng $c$, đoạn tiếp theo là $[c, R]$. Nếu không, nó là $[L, c]$. Trong cả hai trường hợp, hai tính chất vẫn đúng.

Độ rộng của các đoạn là $\frac{M - S_1}{2^j}$, và chúng giảm về 0. Theo @rem:rexp-complete, có đúng một số thực $S$ nằm trong tất cả các đoạn. Nó nằm trong $[S_1, M]$, nên $S \le M$.

Bây giờ cho $\varepsilon > 0$. Chọn $j$ sao cho độ rộng của $[L_j, R_j]$ nhỏ hơn $\varepsilon$. Có một tổng riêng $S_N$ ít nhất bằng $L_j$. Các tổng riêng không bao giờ giảm, nên $S_n \ge L_j$ với mọi $n \ge N$. Ngoài ra $S_n \le R_j$. Vậy $S_n$ và $S$ đều nằm trong $[L_j, R_j]$, và $|S_n - S| < \varepsilon$ với mọi $n \ge N$.
:::

Chứng minh dựa trên @rem:rexp-complete, tính chất mà S18 đã thừa nhận. Không có nó, định lý sai: trong một thế giới chỉ có các phân số, một chuỗi các phân số với các tổng riêng bị chặn có thể không có tổng nào là một phân số. Các chữ số thập phân của $\sqrt2$ cho một chuỗi như vậy: $1 + 0.4 + 0.01 + 0.004 + \dots$

## Các bình phương ở mẫu số

::: example ex:inf-squares (Một cận cho các bình phương)
Xét chuỗi $1 + \frac14 + \frac19 + \frac1{16} + \dots = \sum_{k=1}^{\infty} \frac1{k^2}$. Với $k \ge 2$, $k^2 > k(k - 1)$, nên
$$ \frac1{k^2} < \frac1{k(k - 1)} = \frac1{k - 1} - \frac1k. $$
Vế phải là một hiệu của hai số liền nhau, nên tổng của nó thu gọn được theo @thm:sig-telescope. @fig:inf-squares so sánh hai loại số hạng. Với $n \ge 2$,
$$ S_n = 1 + \sum_{k=2}^{n} \frac1{k^2} < 1 + \sum_{k=2}^{n} \left(\frac1{k - 1} - \frac1k\right) = 1 + 1 - \frac1n = 2 - \frac1n < 2. $$
Các số hạng đều dương, nên theo @thm:inf-bounded, chuỗi có tổng, và tổng không vượt quá 2.
:::

::: figure fig:inf-squares {fig=s20-inf-squares width=0.7}
Các cột $\frac1{k^2}$ với $k = 2, \dots, 10$, được vẽ đậm, bên trong các cột nhạt $\frac1{k(k - 1)}$. Các cột nhạt có tổng nhỏ hơn 1, nên các cột đậm cũng vậy.
:::

Chứng minh cho một cận, nhưng không cho tổng. Việc tìm tổng từng là một bài toán nổi tiếng, nay được gọi là bài toán Basel. Jacob, Johann và Daniel Bernoulli đã thử giải nó nhưng không thành công. Leonhard Euler giải được nó vào năm 1735 [@oconnor1998e]:
$$ 1 + \frac14 + \frac19 + \frac1{16} + \dots = \frac{\pi^2}{6} \approx 1.6449. $$

| $n$ | 1 | 2 | 5 | 10 | 100 | 1000 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $S_n$ | $1$ | $1.25$ | $1.4636$ | $1.5498$ | $1.6350$ | $1.6439$ |
| $2 - \frac1n$ | $1$ | $1.5$ | $1.8$ | $1.9$ | $1.99$ | $1.999$ |

@fig:inf-basel cho thấy các tổng riêng và các cận với 20 giá trị đầu tiên của $n$.

::: figure fig:inf-basel {fig=s20-inf-basel width=0.65}
Các tổng riêng của $\sum \frac1{k^2}$ với $n = 1, \dots, 20$ (các chấm đậm) và các cận $2 - \frac1n$ (các chấm rỗng). Các chấm đậm đi lên về phía đường nét đứt tại $\frac{\pi^2}{6} \approx 1.645$, và các cận đi lên về phía 2.
:::

## Chuỗi của e

S18 đã gặp một chuỗi khác có các số hạng dương. Cho $s_j = 1 + 1 + \frac1{2!} + \dots + \frac1{j!}$. Theo @thm:enum-series, $s_j < e \le s_j + \frac{1}{j! \cdot j}$. Vậy $|s_j - e| \le \frac1{j! \cdot j} \le \frac1j$, và các tổng riêng ổn định gần $e$:
$$ 1 + 1 + \frac1{2!} + \frac1{3!} + \frac1{4!} + \dots = e. $$
Các tổng riêng ổn định nhanh. Mười một số hạng, đến $\frac1{10!}$, cho $e$ chính xác đến bảy chữ số thập phân, $2.7182818$.

## Tiêu chuẩn so sánh

Cận cho các bình phương đã so sánh một chuỗi với một chuỗi khác, từng số hạng một. Cùng ý tưởng đó dùng được trong trường hợp tổng quát.

::: theorem thm:inf-compare (Tiêu chuẩn so sánh)
Cho $0 \le a_k \le b_k$ với mọi $k$.

1. Nếu $\sum b_k$ có tổng, thì $\sum a_k$ có tổng.
2. Nếu $\sum a_k$ phân kỳ, thì $\sum b_k$ phân kỳ.
:::

::: proof
Gọi $S_n$ và $T_n$ là các tổng riêng của $\sum a_k$ và $\sum b_k$. Khi đó $S_n \le T_n$ với mọi $n$.

1. Gọi $B$ là tổng của $\sum b_k$. Trước hết, $T_m \le B$ với mọi $m$. Nếu $T_m > B$ với một $m$ nào đó, thì $T_n \ge T_m$ với $n \ge m$, vì các $T_n$ không bao giờ giảm. Vậy với sai số cho phép $T_m - B$, không có $N$ nào dùng được, điều này không thể xảy ra. Vậy $S_n \le T_n \le B$ với mọi $n$, và @thm:inf-bounded cho một tổng của $\sum a_k$.
2. Nếu $\sum b_k$ có tổng, thì phần 1 sẽ cho một tổng của $\sum a_k$.
:::

::: example ex:inf-compare (Hai phép so sánh)
Với mọi $k \ge 1$, $\sqrt{k} \le k$, nên $\frac1{\sqrt k} \ge \frac1k$. Chuỗi điều hòa phân kỳ, nên theo phần 2, chuỗi $\sum \frac1{\sqrt k}$ cũng phân kỳ. Tổng riêng $S_{100}$ của nó vào khoảng $18.59$.

Với mọi $k \ge 1$, $\frac1{2^k + 1} < \frac1{2^k}$. Chuỗi của Zeno có tổng, nên theo phần 1, chuỗi $\sum \frac1{2^k + 1}$ cũng có tổng, và tổng nhỏ hơn 1.
:::

::: pitfall pit:inf-wrong-way (Một phép so sánh theo chiều sai)
Minh nói: “$\frac1{k^2} \le \frac1k$, và chuỗi điều hòa phân kỳ, nên $\sum \frac1{k^2}$ phân kỳ.” Tiêu chuẩn so sánh không nói gì ở đây. Một chuỗi nằm dưới một chuỗi phân kỳ vẫn có thể có tổng, như @ex:inf-squares cho thấy. Để chứng minh sự phân kỳ, hãy đặt chuỗi phân kỳ ở dưới. Để chứng minh có tổng, hãy đặt chuỗi có tổng ở trên.
:::

::: check chk:inf-compare
1. Chứng tỏ rằng các tổng riêng của $\sum_{k=1}^{\infty} \frac1{k^3}$ nhỏ hơn 2. Chuỗi có tổng không?
2. Chuỗi $\sum_{k=1}^{\infty} \frac{1}{10^k + k}$ có tổng không? Hãy so sánh nó với một chuỗi mà bạn biết tổng.
3. Chuỗi $\sum_{k=1}^{\infty} \frac{2}{k}$ có tổng không? Hãy đưa ra một lý do.
4. Tính $s_4 = 1 + 1 + \frac1{2!} + \frac1{3!} + \frac1{4!}$ dưới dạng phân số, và đưa ra khoảng chứa $e$ từ @thm:enum-series.
:::
