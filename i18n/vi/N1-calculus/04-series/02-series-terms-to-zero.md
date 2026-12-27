---
title: Số hạng dần tới không
source: content/N1-calculus/04-series/02-series-terms-to-zero.md
source_hash: "a8030383"
translator: agent
reviewed_by: ""
---

Nếu một chuỗi hội tụ thì các tổng riêng của nó ổn định dần, nên mỗi số hạng mới phải làm chúng thay đổi ngày càng ít. Lấy chuỗi $\sum 1/2^n$ của mục trước: tổng của nó bằng 1, và số hạng $a_{10} = 1/1024$ đưa $s_9$ tới $s_{10}$ với độ dịch chuyển nhỏ hơn $0.001$. Tiêu chuẩn đầu tiên cho chuỗi chỉ hỏi đúng câu hỏi này về các số hạng.

::: proposition prop:ser-terms-to-zero (Số hạng của một chuỗi hội tụ dần tới không)
Nếu $\sum_{n=1}^\infty a_n$ hội tụ thì $a_n \to 0$. Nói cách khác, nếu $a_n$ không dần tới 0 thì chuỗi phân kỳ.
:::

::: proof
Gọi $L$ là tổng. Khi đó $s_n \to L$ và cũng có $s_{n-1} \to L$, vì $(s_{n-1})$ chính là dãy đó dịch đi một vị trí. Theo @thm:limit-algebra, $a_n = s_n - s_{n-1} \to L - L = 0$.
:::

::: lean prop:ser-terms-to-zero
:::

Dạng thứ hai là dạng hữu ích. Chuỗi $\sum \frac{n}{n + 1}$ phân kỳ, vì các số hạng của nó dần tới 1. Chuỗi $\sum (-1)^n$ phân kỳ, vì các số hạng của nó không dần tới giá trị nào cả. Chuỗi hình học với $|r| \ge 1$ phân kỳ, vì $|r^n| \ge 1$; điều này hoàn tất chứng minh của @prop:ser-geometric.

Mệnh đề đảo là sai, và ví dụ chính của chương này chỉ ra điều đó. Các số hạng dần tới 0 không đủ để chuỗi hội tụ.

## Chuỗi điều hòa

**Chuỗi điều hòa** là
$$ \sum_{n=1}^{\infty} \frac{1}{n} = 1 + \frac12 + \frac13 + \frac14 + \cdots . $$
Các số hạng của nó dần tới 0. Các tổng riêng của nó tăng chậm: $s_4 = 2.083$, $s_{11} = 3.020$, và phải tới $n = 12367$ chúng mới vượt 10. Một máy tính cộng một triệu số hạng được $s_{10^6} \approx 14.39$. Những con số như vậy không cho biết các tổng có dừng lại dưới một cận nào đó hay không. Cách nhóm ở @fig:ser-harmonic-blocks, có từ thời Oresme ở thế kỷ mười bốn, cho thấy chúng không dừng lại.

::: figure fig:ser-harmonic-blocks {fig=n1-harmonic-blocks width=1}
Các số hạng $1/k$ được vẽ thành các cột trên $[k - 1, k]$, nhóm thành các khối $k = 3, 4$, rồi $k = 5, \dots, 8$, rồi $k = 9, \dots, 16$. Mỗi khối có $2^{j}$ số hạng, mỗi số hạng ít nhất bằng $1/2^{j+1}$, nên diện tích tô đậm của mỗi khối ít nhất bằng $\tfrac12$.
:::

::: proposition prop:harmonic-diverges (Chuỗi điều hòa phân kỳ)
Các tổng riêng của chuỗi điều hòa thỏa $s_{2^k} \ge 1 + k/2$ với mọi $k \ge 0$. Vậy $s_n \to \infty$, và $\sum_{n=1}^\infty \frac1n = \infty$.
:::

::: proof
Nhóm các số hạng sau số hạng đầu thành các khối, mỗi khối kết thúc tại một lũy thừa của 2:
$$ s_{2^k} = 1 + \frac12 + \Bigl(\frac13 + \frac14\Bigr) + \Bigl(\frac15 + \dots + \frac18\Bigr) + \dots + \Bigl(\frac{1}{2^{k-1} + 1} + \dots + \frac{1}{2^k}\Bigr) . $$
Khối kết thúc tại $2^j$ có $2^{j-1}$ số hạng, và số hạng nhỏ nhất trong đó là $1/2^j$. Vậy khối đó ít nhất bằng $2^{j-1} \cdot 2^{-j} = \tfrac12$. Sau số hạng đầu có $k$ khối (số hạng $\tfrac12$ là khối ứng với $j = 1$), nên $s_{2^k} \ge 1 + k/2$.

Các tổng riêng tăng, vì mọi số hạng đều dương. Cho trước một cận $M$ bất kỳ, chọn $k$ sao cho $1 + k/2 > M$; khi đó $s_n \ge s_{2^k} > M$ với mọi $n \ge 2^k$. Vậy $s_n \to \infty$.
:::

::: lean prop:harmonic-diverges
:::

Chứng minh cho một cận dưới tăng theo số lần nhân đôi của $n$. Cũng cách nhóm đó, đánh giá từ phía trên, cho một cận trên: khối bắt đầu tại $2^{j-1}$ có $2^{j-1}$ số hạng, mỗi số hạng nhiều nhất bằng $1/2^{j-1}$, nên mỗi khối như vậy nhiều nhất bằng 1. Gộp lại, $s_n$ tăng như $\log_2 n$, sai khác một hệ số nằm giữa $\tfrac12$ và 1.

@fig:ser-harmonic-integral cho một phép so sánh chặt hơn. Nó dùng lôgarit tự nhiên, hàm mà cuốn sách này định nghĩa ở Chương 16; ở đây nó chỉ đóng vai trò một ví dụ.

::: figure fig:ser-harmonic-integral {fig=n1-harmonic-integral width=1}
Các hình chữ nhật có chiều cao $1/k$ trên $[k, k + 1]$ với $k = 1, \dots, 8$ nằm phía trên đường cong $y = 1/x$. Vậy $s_8 \approx 2.718$ lớn hơn diện tích dưới đường cong từ 1 đến 9, là $\ln 9 \approx 2.197$ (Chương 16).
:::

::: example ex:ser-harmonic-log (Chuỗi điều hòa và lôgarit)
Diện tích dưới $y = 1/x$ từ 1 đến $n + 1$ bằng $\ln(n + 1)$, một sự kiện được chứng minh ở Chương 16. Các hình chữ nhật của @fig:ser-harmonic-integral phủ diện tích này, nên $s_n \ge \ln(n + 1)$. Các hình chữ nhật có chiều cao $1/k$ trên $[k - 1, k]$ với $k \ge 2$ nằm phía dưới đường cong, nên $s_n - 1 \le \ln n$. Gộp lại,
$$ \ln(n + 1) \le s_n \le 1 + \ln n . $$
Để vượt 100, các tổng riêng cần $\ln n \ge 99$, tức là cần hơn $e^{99} \approx 10^{43}$ số hạng. Một phân tích kỹ hơn cho khoảng $1.5 \times 10^{43}$ số hạng. Một máy tính cộng $10^{9}$ số hạng mỗi giây sẽ cần khoảng $5 \times 10^{26}$ năm.
:::

## Tiêu chuẩn Cauchy cho chuỗi

Để chứng minh một chuỗi hội tụ, ta thường không biết trước tổng của nó. Tiêu chuẩn Cauchy cho dãy (@thm:cauchy-criterion) nói rằng một dãy hội tụ khi và chỉ khi các số hạng của nó tiến lại gần nhau. Với các tổng riêng, $s_m - s_n$ là một khối các số hạng liên tiếp.

::: proposition prop:ser-cauchy (Tiêu chuẩn Cauchy cho chuỗi)
Chuỗi $\sum a_n$ hội tụ khi và chỉ khi với mọi $\varepsilon > 0$ có một $N$ sao cho
$$ |a_{n+1} + a_{n+2} + \dots + a_m| < \varepsilon \quad\text{với mọi } m > n \ge N . $$
:::

::: proof
Tổng nằm giữa hai dấu giá trị tuyệt đối là $s_m - s_n$. Vậy điều kiện này nói rằng $(s_n)$ là một dãy Cauchy (@def:cauchy-sequence), và theo @thm:cauchy-criterion, điều đó xảy ra khi và chỉ khi $(s_n)$ hội tụ.
:::

::: lean prop:ser-cauchy
:::

Tiêu chuẩn này nói rằng một chuỗi hội tụ có các khối nhỏ ở xa, với độ dài bất kỳ. Chuỗi điều hòa không thỏa điều đó: khối từ $n + 1$ đến $2n$ có $n$ số hạng, mỗi số hạng ít nhất bằng $1/(2n)$, nên khối đó ít nhất bằng $\tfrac12$ với mọi $n$. Đây là chứng minh của @prop:harmonic-diverges trong một dòng. Với $m = n + 1$, tiêu chuẩn cho $|a_{n+1}| < \varepsilon$ khi $n \ge N$, và đó lại chính là @prop:ser-terms-to-zero.

::: pitfall pit:ser-terms-zero-converse
“Các số hạng dần tới 0, nên chuỗi hội tụ” là lỗi phổ biến nhất khi làm việc với chuỗi. Chuỗi điều hòa có các số hạng dần tới 0 và các tổng riêng dần tới $\infty$. Phép thử của @prop:ser-terms-to-zero chỉ có thể chứng minh sự phân kỳ. Khi $a_n \to 0$, nó không cho biết gì, và phải dùng một tiêu chuẩn khác để kết luận.
:::

::: check chk:ser-terms-to-zero
1. @prop:ser-terms-to-zero chỉ ra chuỗi nào trong các chuỗi sau phân kỳ: $\sum \frac{n^2}{2n^2 + 1}$, $\sum \frac{1}{\sqrt n}$, $\sum (-1)^n \frac{n}{n + 3}$?
2. Dùng cách nhóm trong chứng minh của @prop:harmonic-diverges để tìm một $n$ sao cho $s_n \ge 6$.
3. Chứng minh rằng khối $\frac{1}{n+1} + \dots + \frac{1}{2n}$ nhiều nhất bằng 1 với mọi $n$.
:::
