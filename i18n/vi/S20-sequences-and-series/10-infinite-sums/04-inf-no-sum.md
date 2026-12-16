---
title: "Các tổng riêng không ổn định"
source: content/S20-sequences-and-series/10-infinite-sums/04-inf-no-sum.md
source_hash: "bf15be43"
translator: agent
reviewed_by: ""
---

Một chuỗi có thể phân kỳ ngay cả khi các tổng riêng của nó nằm giữa hai số. Mục này cho thấy một chuỗi như vậy, cảnh báo về các dấu ngoặc trong một tổng không có điểm kết thúc, và đưa ra một phép thử tìm ra nhiều chuỗi phân kỳ cùng một lúc.

## Một, không, một, không

Chuỗi
$$ 1 - 1 + 1 - 1 + 1 - \dots $$
có các số hạng $a_k = (-1)^{k+1}$. Các tổng riêng của nó là $1, 0, 1, 0, \dots$: $S_n = 1$ với $n$ lẻ và $S_n = 0$ với $n$ chẵn. Chúng không lớn vượt mọi số, vì chúng nằm giữa 0 và 1. Nhưng chúng không bao giờ ổn định, vì chúng nhảy giữa hai giá trị mãi mãi (@fig:inf-zigzag).

::: proposition prop:inf-jump (Một chuỗi nhảy qua lại)
Chuỗi $1 - 1 + 1 - 1 + \dots$ là phân kỳ.
:::

::: proof
Giả sử một số $S$ là tổng của nó. Lấy sai số cho phép $\varepsilon = \frac12$. Có một $N$ sao cho $|S_n - S| < \frac12$ với mọi $n \ge N$. Chọn một số lẻ $n \ge N$. Khi đó $S_n = 1$ và $S_{n+1} = 0$, nên $|1 - S| < \frac12$ và $|0 - S| < \frac12$. Bất đẳng thức thứ nhất cho $S > \frac12$, và bất đẳng thức thứ hai cho $S < \frac12$. Điều này không thể xảy ra, nên chuỗi không có tổng.
:::

::: figure fig:inf-zigzag {fig=s20-inf-zigzag width=0.7}
Các tổng riêng của $1 - 1 + 1 - 1 + \dots$ nhảy giữa 1 và 0. Một dải có độ rộng 1 quanh một số $S$ không thể chứa cùng lúc các chấm ở 1 và các chấm ở 0. Dải được vẽ là dải quanh $S = \frac12$, và mọi chấm đều nằm trên các mép của nó, không nằm bên trong.
:::

::: pitfall pit:inf-brackets (Dấu ngoặc trong một tổng không có điểm kết thúc)
Kenji đặt dấu ngoặc theo hai cách:
$$ (1 - 1) + (1 - 1) + \dots = 0 + 0 + \dots = 0, \qquad 1 + (-1 + 1) + (-1 + 1) + \dots = 1 + 0 + 0 + \dots = 1. $$
Bạn ấy kết luận rằng $0 = 1$. Lỗi ở đây là các dấu ngoặc làm thay đổi chuỗi. Chuỗi có dấu ngoặc thứ nhất có các tổng riêng $S_2, S_4, S_6, \dots$ của chuỗi cũ, và chuỗi thứ hai có $S_1, S_3, S_5, \dots$. Mỗi chuỗi mới đều có tổng, nhưng chuỗi cũ thì không. Khi một chuỗi có tổng $S$, các dấu ngoặc không thể làm thay đổi nó. Các tổng riêng của chuỗi mới là một số tổng riêng cũ, theo đúng thứ tự, nên chúng cũng ổn định gần $S$. Trong một chuỗi phân kỳ, các dấu ngoặc có thể cho bất kỳ câu trả lời nào trong nhiều câu trả lời khác nhau.
:::

## Các số hạng của một chuỗi có tổng

Nếu một chuỗi có tổng, các tổng riêng của nó tiến gần nhau. Hai tổng riêng liền nhau khác nhau một số hạng, vì $a_n = S_n - S_{n-1}$. Vậy các số hạng phải trở nên nhỏ.

::: theorem thm:inf-term-test (Các số hạng của một chuỗi có tổng)
Nếu chuỗi $a_1 + a_2 + \dots$ có tổng, thì các số hạng của nó ổn định gần 0: với mọi $\varepsilon > 0$, có một $N$ sao cho $|a_n| < \varepsilon$ với mọi $n \ge N$.
:::

::: proof
Gọi $S$ là tổng, và cho $\varepsilon > 0$. Có một $M$ sao cho $|S_n - S| < \frac\varepsilon2$ với mọi $n \ge M$. Đặt $N = M + 1$. Với $n \ge N$, cả $n$ và $n - 1$ đều ít nhất là $M$. Vậy
$$ |a_n| = |S_n - S_{n-1}| = |(S_n - S) - (S_{n-1} - S)| \le |S_n - S| + |S_{n-1} - S| < \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon. $$
:::

Ta dùng định lý theo chiều ngược lại. Nếu các số hạng không ổn định gần 0, chuỗi không có tổng.

::: example ex:inf-term-test (Phân kỳ ngay lập tức)
Các số hạng của $1 - 1 + 1 - \dots$ là $1$ hoặc $-1$, nên $|a_n| = 1$ với mọi $n$, và chúng không ổn định gần 0. Chuỗi là phân kỳ. Cùng phép thử này là một chứng minh thứ hai của @prop:inf-jump.

Chuỗi $\frac12 + \frac23 + \frac34 + \dots = \sum_{k=1}^{\infty} \frac{k}{k + 1}$ có các số hạng $1 - \frac1{k + 1}$, ổn định gần 1. Vậy nó phân kỳ. Mọi chuỗi cấp số cộng trừ $0 + 0 + \dots$ cũng không qua được phép thử, điều này cho một chứng minh thứ hai của @ex:inf-arith.
:::

::: pitfall pit:inf-converse (Số hạng nhỏ là chưa đủ)
Sara nói: “Các số hạng $\frac1n$ ổn định gần 0, nên chuỗi điều hòa có tổng.” Điều này dùng @thm:inf-term-test theo chiều sai. Định lý nói rằng cần có các số hạng ổn định gần 0 thì mới có tổng. Nó không nói rằng như vậy là đủ. Chuỗi điều hòa có các số hạng ổn định gần 0, và theo @thm:inf-harmonic, nó không có tổng. Phép thử có thể chứng minh rằng một chuỗi là phân kỳ. Nó không bao giờ chứng minh được rằng một chuỗi có tổng.
:::

Đến đây ta có ba kiểu hành vi. Các tổng riêng có thể ổn định gần một số, chúng có thể lớn vượt mọi số, hoặc chúng không làm điều nào trong hai điều đó, như trong @fig:inf-zigzag. Mục tiếp theo cho thấy kiểu thứ ba không thể xảy ra khi mọi số hạng đều dương.

::: check chk:inf-no-sum
1. Viết sáu tổng riêng đầu tiên của $2 - 3 + 2 - 3 + \dots$, trong đó các số hạng lần lượt là $2$ và $-3$. Chuỗi có tổng không?
2. Dùng @thm:inf-term-test để chứng tỏ rằng $\sum_{k=1}^{\infty} \frac{2k}{k + 3}$ là phân kỳ.
3. Mai nói: “Các số hạng của $\sum_{k=1}^{\infty} \frac1{k^2}$ ổn định gần 0, nên chuỗi này có tổng.” Lý do của bạn ấy có đúng không?
4. Đặt dấu ngoặc trong $1 - 1 + 1 - 1 + \dots$ để được tổng $1 + 0 + 0 + \dots$, và cho biết chuỗi mới giữ lại những tổng riêng nào.
:::
