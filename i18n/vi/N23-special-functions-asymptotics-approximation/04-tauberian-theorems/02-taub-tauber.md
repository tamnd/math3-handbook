---
title: "Các định lý của Tauber"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/02-taub-tauber.md
source_hash: "e452afce"
translator: agent
reviewed_by: ""
---

## Định lý thứ nhất

Định lý Abel đi từ các giá trị $s_n$ đến trung bình $f(x) = \sum a_n x^n$. Một **định lý Tauber** đi theo chiều ngược lại: từ giới hạn của một trung bình của một hàm hoặc một dãy, cùng với một điều kiện, định lý kết luận rằng chính hàm hoặc dãy đó có giới hạn ấy. Điều kiện này được gọi là *điều kiện Tauber*. Tên gọi đến từ định lý của mục này, mà Alfred Tauber chứng minh năm 1897 [@tauber1897].

Bước đầu tiên là so sánh trực tiếp $s_N$ với một giá trị của $f$. Ta lấy điểm $x = 1 - \frac1N$, vì các lũy thừa $x^n$ gần 1 với $n$ nhỏ hơn $N$ nhiều, và gần 0 với $n$ lớn hơn $N$ nhiều. Cho các số phức $a_n$ sao cho $\sum a_n x^n$ hội tụ với $0 \le x < 1$, và cho $N \ge 1$. Khi đó
$$ \Big| s_N - f \Big( 1 - \frac1N \Big) \Big| \le \frac1N \sum_{n=1}^{N} n |a_n| + \sup_{n > N} n |a_n| . $$ {#eq:taub-difference}
Để chứng minh bất đẳng thức này, đặt $x = 1 - \frac1N$ và viết
$$ s_N - f(x) = \sum_{n=1}^{N} a_n (1 - x^n) - \sum_{n > N} a_n x^n . $$
Trong tổng thứ nhất, $0 \le 1 - x^n \le n (1 - x) = \frac nN$. Đối với tổng thứ hai, gọi $S$ là cận trên đúng trong @eq:taub-difference, và giả sử $S$ hữu hạn. Khi đó $|a_n| \le \frac Sn \le \frac SN$ với $n > N$, nên giá trị tuyệt đối của tổng không vượt quá $\frac SN \sum_{n \ge 0} x^n = \frac{S}{N (1 - x)} = S$.

::: theorem thm:taub-tauber-first (Định lý thứ nhất của Tauber) {lean="none: Mathlib có định lý Abel về chuỗi lũy thừa và không có định lý đảo nào của định lý này"}
Cho $a_0, a_1, \dots$ là các số phức sao cho $f(x) = \sum_{n \ge 0} a_n x^n$ hội tụ với $0 \le x < 1$ và $f(x) \to s$ khi $x \to 1-$. Nếu $n a_n \to 0$ khi $n \to \infty$ thì $\sum_{n \ge 0} a_n$ hội tụ và có tổng $s$.
:::

::: proof
Cho $N \to \infty$ trong @eq:taub-difference. Cận trên đúng tiến tới 0, vì $n |a_n| \to 0$. Số hạng đầu tiên là trung bình cộng của $N$ số đầu tiên của dãy $n |a_n|$, và các trung bình của một dãy có giới hạn 0 cũng tiến tới 0. Vậy $s_N - f(1 - \frac1N) \to 0$, và $f(1 - \frac1N) \to s$.
:::

Chính bất đẳng thức đó còn cho một sự kiện khác, mà ta cần trong @sec:taub-littlewood. Nếu $n |a_n| \le C$ với mọi $n \ge 1$ thì
$$ \Big| s_N - f \Big( 1 - \frac1N \Big) \Big| \le 2C \qquad \text{với mọi } N \ge 1 . $$ {#eq:taub-bounded-sums}
Vậy các trung bình Abel bị chặn cho các tổng riêng bị chặn, ngay cả khi không có gì hội tụ.

## Định lý thứ hai

Điều kiện $n a_n \to 0$ là một điều kiện mạnh. Chứng minh dùng trung bình cộng của các số $n a_n$, và hóa ra chính trung bình này mới là điều quan trọng. Tauber đã tự tìm ra điều kiện cần và đủ.

::: theorem thm:taub-tauber-second (Định lý thứ hai của Tauber) {lean="none: Mathlib có định lý Abel về chuỗi lũy thừa và không có định lý đảo nào của định lý này"}
Cho $a_0, a_1, \dots$ là các số phức sao cho $f(x) = \sum_{n \ge 0} a_n x^n$ hội tụ với $0 \le x < 1$ và $f(x) \to s$ khi $x \to 1-$. Khi đó $\sum_{n \ge 0} a_n = s$ khi và chỉ khi
$$ \frac1n \sum_{k=1}^{n} k a_k \to 0 \qquad (n \to \infty) . $$ {#eq:taub-tauber-mean}
:::

::: proof
Đặt $w_0 = 0$ và $w_n = \sum_{k=1}^{n} k a_k$. Ta biểu diễn cả $s_n$ lẫn $f(x)$ qua các số $w_k$, rồi áp dụng định lý thứ nhất cho một chuỗi có các số hạng $\frac{w_k}{k (k + 1)}$.

*Hai công thức.* Với $k \ge 1$ ta có $a_k = \frac{w_k - w_{k-1}}{k}$. Phép lấy tổng từng phần cho
$$ s_n - a_0 = \sum_{k=1}^{n} \frac{w_k - w_{k-1}}{k} = \frac{w_n}{n + 1} + \sum_{k=1}^{n} \frac{w_k}{k (k + 1)} . $$ {#eq:taub-parts-sum}
Cho $0 < x < 1$. Chuỗi $\sum k |a_k| r^k$ hội tụ với mỗi $r < 1$, và $|w_k| r^k \le \sum_{j \le k} j |a_j| r^j$. Vậy $w_k r^k$ bị chặn với mỗi $r < 1$, và mọi chuỗi dưới đây hội tụ tuyệt đối. Lại lấy tổng từng phần, với $\frac{x^k}{k} - \frac{x^{k+1}}{k + 1} = x^k \big( \frac{1}{k (k + 1)} + \frac{1 - x}{k + 1} \big)$, ta được
$$ f(x) - a_0 = \sum_{k=1}^{\infty} \frac{w_k}{k (k + 1)} \, x^k + (1 - x) \sum_{k=1}^{\infty} \frac{w_k}{k + 1} \, x^k . $$ {#eq:taub-parts-power}

*Điều kiện là đủ.* Giả sử $\frac{w_k}{k} \to 0$. Với $\varepsilon > 0$ cho trước, có $K$ sao cho $|w_k| \le \varepsilon (k + 1)$ với $k > K$. Vậy số hạng cuối của @eq:taub-parts-power có giá trị tuyệt đối không vượt quá $(1 - x) \sum_{k \le K} |w_k| + \varepsilon$, và số hạng đó tiến tới 0 khi $x \to 1-$. Do đó các số $b_k = \frac{w_k}{k (k + 1)}$ thỏa mãn $\sum b_k x^k \to s - a_0$. Ngoài ra $k b_k = \frac{w_k}{k + 1} \to 0$. Theo @thm:taub-tauber-first, $\sum b_k = s - a_0$. Bây giờ cho $n \to \infty$ trong @eq:taub-parts-sum, ta được $s_n - a_0 \to 0 + s - a_0$.

*Điều kiện là cần.* Giả sử $s_n \to s$. Khi đó
$$ \frac{w_n}{n} = \frac1n \sum_{k=1}^{n} k (s_k - s_{k-1}) = s_n - \frac1n \sum_{k=0}^{n-1} s_k , $$
và cả hai phần ở vế phải đều tiến tới $s$.
:::

::: example ex:taub-powers-of-two (Các số hạng tại lũy thừa của 2)
Đặt $a_n = \frac1k$ với $n = 2^k$, $k \ge 1$, và $a_n = 0$ với mọi $n$ khác. Khi đó $n a_n = \frac{2^k}{k}$ tại $n = 2^k$, nên $n a_n$ thậm chí không bị chặn. Nhưng các trung bình trong @eq:taub-tauber-mean tiến tới 0. Với $2^K \le n < 2^{K+1}$, trung bình không vượt quá giá trị của nó tại $n = 2^K$, tức là $m_K = 2^{-K} \sum_{k=1}^{K} \frac{2^k}{k}$. Phần có $k \le \frac K2$ không vượt quá $2 \cdot 2^{-K/2}$, và phần có $k > \frac K2$ không vượt quá $\frac2K \cdot 2 = \frac4K$.

| $K$ | trung bình $m_K$ | tổng $s_n$ tại $n = 2^K$ |
| --- | --- | --- |
| $10$ | $0.2317$ | $2.929$ |
| $20$ | $0.1060$ | $3.598$ |
| $100$ | $0.0202$ | $5.187$ |

Các tổng riêng chính là các tổng riêng của chuỗi điều hòa, và chúng tiến tới vô cùng. Sự phân kỳ này không mâu thuẫn với @thm:taub-tauber-second, vì $f(x) \to \infty$ cũng đúng. Tự nó, điều kiện @eq:taub-tauber-mean không làm cho một chuỗi hội tụ. Điều kiện này chỉ nối các tổng riêng với các trung bình Abel.

Bây giờ ta lấy thêm dấu: $a_n = \frac{(-1)^k}{k}$ tại $n = 2^k$. Chuỗi hội tụ đến $-\ln 2$. Các trung bình vẫn tiến tới 0, đúng như chúng phải thế, nhưng $n a_n$ không bị chặn. Vậy định lý thứ nhất không áp dụng được cho chuỗi này, còn định lý thứ hai thì áp dụng được.
:::

## Các hàm giảm chậm

Điều kiện của định lý thứ hai là cần và đủ, nhưng khó kiểm tra: ta phải biết tất cả các tổng $\sum_{k \le n} k a_k$. Ta muốn có một điều kiện đọc được ngay từ độ lớn của từng số hạng. Tốt nhất là phát biểu điều kiện đó cho các hàm. Biến là $u = \ln t$, như trong @sec:taub-opening.

::: definition def:taub-slowly-decreasing (Hàm giảm chậm) {lean="none: Mathlib không có khái niệm hàm giảm chậm"}
Hàm $h \colon \mathbb{R} \to \mathbb{R}$ là một **hàm giảm chậm** (slowly decreasing function) tại $+\infty$ nếu với mỗi $\varepsilon > 0$ có $\delta > 0$ và $X$ sao cho
$$ h(y) - h(x) \ge -\varepsilon \qquad \text{khi } X \le x \le y \le x + \delta . $$
:::

Bất đẳng thức này chỉ có một phía. Hàm có thể nhảy lên một lượng bất kỳ, nhưng không được đi xuống quá $\varepsilon$ trong một khoảng có độ dài $\delta$. Mỗi hàm không giảm là giảm chậm, và mỗi hàm liên tục đều trên một nửa đường thẳng $[X, \infty)$ nào đó cũng vậy. @fig:taub-slowly cho thấy một hàm giảm chậm có vô hạn bước nhảy và không có giới hạn.

::: figure fig:taub-slowly {fig=n23-taub-slowly width=0.8}
Hàm $h(x) = 1 - (x - \lfloor x \rfloor)$ đi xuống với hệ số góc $-1$ và nhảy lên 1 đơn vị tại mỗi số nguyên. Hàm này giảm chậm với $\delta = \varepsilon$. Hình chữ nhật tô màu có bề rộng $\delta = 0.4$, và phần của nó ở dưới điểm xuất phát có chiều cao $\varepsilon = 0.4$. Sau điểm xuất phát, đồ thị không ra khỏi hình chữ nhật qua cạnh dưới.
:::

::: pitfall pit:taub-delta (Cùng một δ cho mọi x)
Số $\delta$ phụ thuộc vào $\varepsilon$ và không phụ thuộc vào $x$. Hàm $h(x) = \sin(x^2)$ liên tục và bị chặn, nên với mỗi $x$ có một $\delta$ nào đó. Nhưng ở gần $x = \sqrt{2\pi n}$, hàm đi từ $1$ xuống $-1$ trong một khoảng có độ dài cỡ $\frac{\pi}{2x}$. Không $\delta$ nào dùng được cho mọi $x$ lớn, và $h$ không phải là hàm giảm chậm.
:::

Cho các số thực $a_n$ thỏa mãn $n a_n \ge -C$ với mọi $n \ge 1$, trong đó $C > 0$, và đặt $s(t) = \sum_{0 \le n \le t} a_n$ với $t > 0$. Với $0 < t \le t'$ ta có
$$ s(t') - s(t) = \sum_{t < n \le t'} a_n \ge -C \sum_{t < n \le t'} \frac1n \ge -C \Big( \frac1t + \ln \frac{t'}{t} \Big) . $$ {#eq:taub-slowly-sums}
Ở bước cuối, số hạng đầu tiên của tổng nhỏ hơn $\frac1t$, và mỗi số hạng $\frac1n$ về sau không vượt quá $\int_{n-1}^{n} \frac{dy}{y}$. Vậy $h(u) = s(e^u)$ thỏa mãn $h(u') - h(u) \ge -C (e^{-u} + u' - u)$ với $u \le u'$. Hàm này giảm chậm: với $\varepsilon$ cho trước, ta lấy $\delta = \frac{\varepsilon}{2C}$ và $X = \ln \frac{2C}{\varepsilon}$. Theo biến $t$, điều đó có nghĩa là $s$ đi xuống không quá $\varepsilon$ khi $t$ tăng theo một thừa số cố định $e^\delta$, với mọi $t$ lớn.

::: check chk:taub-tauber
1. Cho $\sum a_n$ khả tổng Abel với tổng $s$ và $a_n = o(\frac1n)$. Nếu $n |a_n| \le 0.01$ với mọi $n \ge 1$ thì @eq:taub-difference cho cận nào đối với $|s_{100} - f(0.99)|$?
2. Dùng @thm:taub-tauber-second và @eq:taub-tauber-mean để chỉ ra rằng $\sum (-1)^n$ không hội tụ, dù chuỗi này khả tổng Abel.
3. Trong các hàm $-x$, $-x^2$, $\lfloor x \rfloor$ và $-\lfloor x \rfloor$, những hàm nào giảm chậm tại $+\infty$?
:::
