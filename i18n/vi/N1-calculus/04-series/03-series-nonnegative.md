---
title: Chuỗi có số hạng không âm
source: content/N1-calculus/04-series/03-series-nonnegative.md
source_hash: "e4959ba3"
translator: agent
reviewed_by: ""
---

Chuỗi $\sum 1/n^2 = 1 + \tfrac14 + \tfrac19 + \cdots$ có hội tụ không? Các số hạng của nó dần tới 0, nhưng các số hạng của chuỗi điều hòa cũng vậy. Các tổng riêng là $s_{10} = 1.5498$, $s_{100} = 1.6350$, $s_{1000} = 1.6439$. Chúng tăng, nhưng mỗi lần tăng ít hơn, và có vẻ luôn nhỏ hơn 2. Để chứng minh điều đó, ta so sánh mỗi số hạng với một số hạng của chuỗi rút gọn ở @ex:ser-telescoping. Với $k \ge 2$,
$$ \frac{1}{k^2} < \frac{1}{k(k - 1)} = \frac{1}{k - 1} - \frac1k , $$
nên
$$ s_n < 1 + \Bigl(1 - \frac12\Bigr) + \Bigl(\frac12 - \frac13\Bigr) + \dots + \Bigl(\frac1{n-1} - \frac1n\Bigr) = 2 - \frac1n < 2 . $$
Các tổng riêng tăng và luôn nhỏ hơn 2. Theo @thm:monotone-convergence, chúng hội tụ. Năm 1734, Euler tìm ra tổng này bằng $\pi^2/6 \approx 1.6449$; ta không cần biết giá trị đó để biết rằng tổng tồn tại.

Lập luận này đúng cho mọi chuỗi có số hạng $a_n \ge 0$, và mục này biến nó thành các tiêu chuẩn.

::: proposition prop:ser-nonneg-bounded (Chuỗi không âm)
Cho $a_n \ge 0$ với mọi $n$. Khi đó $\sum a_n$ hội tụ khi và chỉ khi các tổng riêng của nó bị chặn trên. Nếu chúng không bị chặn thì $\sum a_n = \infty$.
:::

::: proof
Vì $s_{n+1} = s_n + a_{n+1} \ge s_n$ nên các tổng riêng tăng. Theo @thm:monotone-convergence, một dãy tăng và bị chặn trên thì hội tụ. Một dãy hội tụ thì bị chặn (@prop:convergent-bounded), và điều này cho chiều ngược lại. Nếu các tổng riêng không bị chặn thì với mỗi $M$ có một $s_N$ lớn hơn $M$, và mọi $s_n$ với $n \ge N$ cũng vậy; do đó $s_n \to \infty$.
:::

::: lean prop:ser-nonneg-bounded
:::

Vậy với một chuỗi có số hạng không âm, chỉ có hai trường hợp: tổng hữu hạn, hoặc tổng bằng $\infty$. Các tổng riêng không thể dao động như các tổng riêng của $1 - 1 + 1 - \cdots$.

## So sánh

::: theorem thm:comparison-test (Tiêu chuẩn so sánh)
Cho $0 \le a_n \le b_n$ với mọi $n \ge N$.

1. Nếu $\sum b_n$ hội tụ thì $\sum a_n$ hội tụ, và $\sum_{n=N}^\infty a_n \le \sum_{n=N}^\infty b_n$.
2. Nếu $\sum a_n$ phân kỳ thì $\sum b_n$ phân kỳ.
:::

::: proof
Theo @prop:ser-tail, ta có thể bỏ các số hạng đứng trước $N$ và giả sử $N = 1$. Các tổng riêng thỏa $a_1 + \dots + a_n \le b_1 + \dots + b_n \le B$, trong đó $B = \sum b_n$, vì mỗi số hạng của dãy tăng các tổng riêng của $\sum b_n$ nhiều nhất bằng giới hạn của dãy đó. Vậy các tổng riêng của $\sum a_n$ bị chặn bởi $B$, và $\sum a_n$ hội tụ theo @prop:ser-nonneg-bounded. Theo @prop:limit-preserves-le, tổng của nó nhiều nhất bằng $B$. Phần 2 là phần 1 đọc theo chiều ngược lại: nếu $\sum b_n$ hội tụ thì $\sum a_n$ sẽ hội tụ.
:::

::: lean thm:comparison-test
:::

Để dùng tiêu chuẩn này, bạn hãy đoán độ lớn của $a_n$ khi $n$ lớn, rồi so sánh với một chuỗi đã biết. Chuỗi hình học, chuỗi điều hòa và $\sum 1/n^2$ là những chuỗi nên thử trước tiên.

::: example ex:ser-comparison (Ba phép so sánh)
1. $\sum \frac{1}{2^n + n}$ hội tụ, vì $\frac{1}{2^n + n} \le \frac{1}{2^n}$.
2. $\sum \frac{1}{\sqrt n}$ phân kỳ, vì $\sqrt n \le n$ cho $\frac{1}{\sqrt n} \ge \frac1n$.
3. $\sum \frac{1}{n!}$ hội tụ, vì $n! = 1 \cdot 2 \cdots n \ge 2^{n-1}$ cho $\frac{1}{n!} \le \frac{1}{2^{n-1}}$. Tổng của nó, khi thêm số hạng $\frac{1}{0!} = 1$ vào đầu, là số $e$ của @def:euler-number. Điều này được chứng minh ở Chương 16.
:::

::: example ex:ser-comparison-wrong (Một phép so sánh không kết luận được gì)
Từ $\frac{1}{n^2} \le \frac1n$ và sự phân kỳ của $\sum \frac1n$, ta không biết được gì về $\sum \frac{1}{n^2}$. Một chuỗi nằm dưới một chuỗi phân kỳ có thể hội tụ hoặc phân kỳ. Tương tự, một chuỗi nằm trên một chuỗi hội tụ có thể hội tụ hoặc phân kỳ. Bất đẳng thức phải đi đúng chiều.
:::

Các số hạng thường phức tạp, nhưng khi $n$ lớn thì chúng có dáng điệu như một dãy đơn giản hơn. Khi đó, việc tìm bất đẳng thức chính xác khá vất vả, và một giới hạn làm thay công việc đó.

::: proposition prop:ser-limit-comparison (Tiêu chuẩn so sánh dạng giới hạn)
Cho $a_n > 0$ và $b_n > 0$, và $a_n / b_n \to c$ với $0 < c < \infty$. Khi đó $\sum a_n$ và $\sum b_n$ cùng hội tụ hoặc cùng phân kỳ.
:::

::: proof
Lấy $\varepsilon = c/2$ trong định nghĩa giới hạn. Có một $N$ sao cho $|a_n/b_n - c| < c/2$, tức là $\tfrac{c}{2} b_n < a_n < \tfrac{3c}{2} b_n$, với $n \ge N$. Nếu $\sum b_n$ hội tụ thì $\sum \tfrac{3c}{2} b_n$ cũng hội tụ (@prop:ser-linear), và bất đẳng thức bên phải cùng với @thm:comparison-test cho thấy $\sum a_n$ hội tụ. Nếu $\sum a_n$ hội tụ thì bất đẳng thức bên trái, theo cùng cách đó, cho thấy $\sum b_n$ hội tụ.
:::

::: lean prop:ser-limit-comparison
:::

::: example ex:ser-limit-comparison (Số hạng trội quyết định)
Với $a_n = \frac{2n + 1}{n^3 + n}$, lấy $b_n = \frac{1}{n^2}$. Khi đó $\frac{a_n}{b_n} = \frac{2n^3 + n^2}{n^3 + n} \to 2$, và $\sum a_n$ hội tụ vì $\sum \frac{1}{n^2}$ hội tụ. Với $a_n = \frac{1}{2n - 1}$, lấy $b_n = \frac1n$; tỉ số dần tới $\tfrac12$, nên $1 + \tfrac13 + \tfrac15 + \cdots$ phân kỳ cùng với chuỗi điều hòa.
:::

## Tiêu chuẩn cô đặc và chuỗi p

Cách nhóm đã chứng minh @prop:harmonic-diverges dùng được cho mọi dãy giảm. @fig:ser-condensation vẽ cách nhóm đó cho $a_k = k^{-3/2}$.

::: figure fig:ser-condensation {fig=n1-condensation width=1}
Các cột $a_k = 1/k^{3/2}$ trên $[k, k + 1]$, chia thành các khối $2^j \le k < 2^{j+1}$ có độ dài $1, 2, 4, 8$. Cột đầu tiên của mỗi khối là cột cao nhất, nên khối nằm dưới hình chữ nhật nét đứt có chiều rộng $2^j$ và chiều cao $a_{2^j}$, có diện tích $2^j a_{2^j}$.
:::

::: proposition prop:ser-condensation (Tiêu chuẩn cô đặc Cauchy)
Cho $(a_n)$ là dãy giảm với $a_n \ge 0$. Khi đó $\sum_{n=1}^\infty a_n$ hội tụ khi và chỉ khi $\sum_{j=0}^\infty 2^j a_{2^j}$ hội tụ.
:::

::: proof
Gọi $s_n$ là các tổng riêng của $\sum a_n$, và $t_k = \sum_{j=0}^{k} 2^j a_{2^j}$. Khối các chỉ số $2^j \le n < 2^{j+1}$ có $2^j$ số hạng, mỗi số hạng nhiều nhất bằng $a_{2^j}$, như trong hình. Cộng các khối với $j = 0, \dots, k$, ta được
$$ s_{2^{k+1} - 1} \le t_k . $$
Khối $2^{j-1} < n \le 2^j$ có $2^{j-1}$ số hạng, mỗi số hạng ít nhất bằng $a_{2^j}$. Cộng các khối này với $j = 1, \dots, k$, ta được
$$ s_{2^k} \ge a_1 + \sum_{j=1}^{k} 2^{j-1} a_{2^j} \ge \frac12 t_k . $$
Nếu $(t_k)$ bị chặn thì bất đẳng thức thứ nhất chặn $s_n$ với $n \le 2^{k+1} - 1$, do đó chặn $s_n$ với mọi $n$. Nếu $(s_n)$ bị chặn thì bất đẳng thức thứ hai chặn $(t_k)$. Theo @prop:ser-nonneg-bounded, hai chuỗi cùng hội tụ hoặc cùng phân kỳ.
:::

::: lean prop:ser-condensation
:::

Chuỗi cô đặc $\sum 2^j a_{2^j}$ chỉ lấy mẫu các số hạng tại các lũy thừa của 2, nhưng mỗi mẫu được tính $2^j$ lần. Với $a_n = 1/n$, chuỗi cô đặc là $\sum 1$, và chuỗi này phân kỳ: đó lại là chuỗi điều hòa. Với $a_n = 1/n^p$, chuỗi cô đặc là một chuỗi hình học.

::: proposition prop:p-series (Chuỗi p)
Cho $p$ là một số hữu tỉ. Chuỗi $\sum_{n=1}^\infty \frac{1}{n^p}$ hội tụ nếu $p > 1$ và phân kỳ nếu $p \le 1$.
:::

::: proof
Nếu $p \le 0$ thì $1/n^p = n^{-p} \ge 1$, nên các số hạng không dần tới 0 và chuỗi phân kỳ theo @prop:ser-terms-to-zero. Giả sử $p > 0$. Khi đó $n^p$ tăng theo $n$, nên $a_n = 1/n^p$ giảm, và ta áp dụng được tiêu chuẩn cô đặc. Chuỗi cô đặc là
$$ \sum_{j=0}^\infty 2^j \frac{1}{(2^j)^p} = \sum_{j=0}^\infty \bigl(2^{1-p}\bigr)^j , $$
một chuỗi hình học với công bội $r = 2^{1-p}$. Chuỗi này hội tụ khi và chỉ khi $r < 1$, tức là khi $1 - p < 0$. Theo @prop:ser-condensation, chuỗi $p$ hội tụ khi và chỉ khi $p > 1$.
:::

::: lean prop:p-series
:::

Mệnh đề chỉ xét $p$ hữu tỉ vì lũy thừa $x^p$ với số mũ thực chỉ có ở Chương 16. Chứng minh không thay đổi với $p$ thực. @fig:ser-p-series-map cho thấy ba trường hợp quan trọng nhất.

::: figure fig:ser-p-series-map {fig=n1-p-series-map width=1}
(a) Các tổng riêng của $\sum 1/k^p$ với $p = \tfrac12, 1, 2$ tới $n = 40$, với $s_{40} \approx 11.27$, $4.279$ và $1.620$. Với $p = 2$, chúng chững lại dưới 2; với $p = 1$ và $p = \tfrac12$, chúng tăng không bị chặn. (b) Trục số mũ: phân kỳ khi $p \le 1$, hội tụ khi $p > 1$.
:::

Trường hợp biên $p = 1$ thuộc về phía phân kỳ. Vậy các chuỗi $p$ cho ta một thang đo: một chuỗi có số hạng cỡ $1/n^{1.01}$ thì hội tụ, còn một chuỗi có số hạng cỡ $1/n$ thì phân kỳ. Trong thực hành, phần lớn các phép so sánh là so sánh với một chuỗi $p$ hoặc một chuỗi hình học.

::: pitfall pit:ser-comparison-signs
Các tiêu chuẩn so sánh cần các số hạng $a_n \ge 0$, hoặc ít nhất là từ một chỉ số nào đó trở đi. Với số hạng có cả hai dấu, chúng có thể sai. Các số hạng $(-1)^n$ thỏa $(-1)^n \le \frac{1}{n^2}$, và $\sum \frac{1}{n^2}$ hội tụ, nhưng $\sum (-1)^n$ phân kỳ. Với chuỗi có số hạng mang cả hai dấu, bạn hãy so sánh $|a_n|$ thay vào đó (@sec:series-absolute).
:::

::: check chk:ser-nonnegative
1. Dùng một phép so sánh để xét: $\sum \frac{1}{n^2 + 5}$, $\sum \frac{n}{n^2 + 1}$, $\sum \frac{1}{3^n - 2}$.
2. Tìm chuỗi cô đặc của $\sum \frac{1}{n^{3/2}}$ và tổng của nó.
3. Với những $p$ hữu tỉ nào thì $\sum \frac{n}{n^{p} + 1}$ hội tụ?
:::
