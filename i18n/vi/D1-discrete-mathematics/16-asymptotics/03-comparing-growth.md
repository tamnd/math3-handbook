---
title: So sánh tốc độ tăng
source: content/D1-discrete-mathematics/16-asymptotics/03-comparing-growth.md
source_hash: "6d50fb2e"
translator: agent
reviewed_by: ""
---

Thời gian chạy của các thuật toán được dựng từ một vài loại hàm: logarit, lũy thừa, hàm mũ và giai thừa. Mục này xếp chúng theo thứ tự. Bảng dưới đây cho thấy thứ tự đó có ý nghĩa gì trong thực tế, trên một máy thực hiện $10^9$ bước mỗi giây.

| số bước | $n = 10$ | $n = 100$ | $n = 1000$ | $n = 10^6$ |
|:--|--:|--:|--:|--:|
| $\log_2 n$ | 3 ns | 7 ns | 10 ns | 20 ns |
| $n$ | 10 ns | 100 ns | 1 µs | 1 ms |
| $n \log_2 n$ | 33 ns | 664 ns | 10 µs | 20 ms |
| $n^2$ | 100 ns | 10 µs | 1 ms | 17 phút |
| $n^3$ | 1 µs | 1 ms | 1 s | 32 năm |
| $2^n$ | 1 µs | $4 \cdot 10^{13}$ năm | $3 \cdot 10^{284}$ năm | lâu hơn nhiều |

Ở đây ns là nano giây, $10^{-9}$ giây, và µs là micro giây, $10^{-6}$ giây. Một máy nhanh hơn chia mỗi ô cho một hằng số. Điều đó không thay đổi bức tranh: một thuật toán với $2^n$ bước là vô dụng khi $n = 100$ trên bất kỳ máy nào.

## Chậm hơn và nhanh hơn

Để nói rằng một hàm tăng nhanh hơn nhiều so với một hàm khác, ta dùng một khái niệm giới hạn. Một dãy $u(n)$ *tiến tới 0*, viết là $u(n) \to 0$, nếu với mỗi số thực $\delta > 0$ có một $n_0$ với $|u(n)| < \delta$ với mọi $n \ge n_0$. N1 nghiên cứu giới hạn một cách tổng quát; ở đây ta chỉ cần trường hợp này. Ta nói rằng $g$ tăng nhanh hơn $f$ khi $f(n)/g(n) \to 0$, với $g(n) \ne 0$ khi $n$ lớn.

Nếu $g$ tăng nhanh hơn $f$, thì $f(n) = O(g(n))$: lấy $\delta = 1$, ta có $|f(n)| < |g(n)|$ khi $n$ lớn. Nhưng $g(n)$ không là $O(f(n))$. Thật vậy, nếu $|g(n)| \le C |f(n)|$ với $n \ge n_1$, thì $|f(n)/g(n)| \ge 1/C$ với các $n$ đó, và điều này mâu thuẫn với $f(n)/g(n) \to 0$ khi lấy $\delta = 1/C$.

::: proposition prop:growth-hierarchy (Thứ tự của tốc độ tăng)
Cho $k \ge 1$ là một số nguyên và $c > 1$ là một số thực. Khi đó

1. $n^k / c^n \to 0$: mỗi hàm mũ tăng nhanh hơn mỗi lũy thừa;
2. $c^n / n! \to 0$ và $n! / n^n \to 0$;
3. $(\log_2 n)^k / n \to 0$: mỗi lũy thừa của logarit tăng chậm hơn $n$.

Vậy trong danh sách
$$ \log_2 n, \quad n, \quad n \log_2 n, \quad n^2, \quad n^3, \quad 2^n, \quad 3^n, \quad n!, \quad n^n $$
mỗi hàm tăng nhanh hơn hàm đứng trước nó.
:::

::: proof
1. Viết $c = 1 + h$ với $h > 0$. Theo định lý nhị thức (@prop:bin-expansion), mọi số hạng của $(1 + h)^n$ đều không âm, nên $c^n \ge \binom{n}{k+1} h^{k+1}$ khi $n \ge k + 1$. Khi $n \ge 2k + 2$, mỗi thừa số $n, n - 1, \dots, n - k$ của $\binom{n}{k+1} = \frac{n (n-1) \cdots (n-k)}{(k+1)!}$ đều ít nhất bằng $n/2$. Vậy
$$ \frac{n^k}{c^n} \le \frac{n^k \, (k+1)! \, 2^{k+1}}{n^{k+1} \, h^{k+1}} = \frac{D}{n} , \qquad D = \frac{(k+1)! \, 2^{k+1}}{h^{k+1}} . $$
Cho trước $\delta > 0$, ta có $D/n < \delta$ khi $n > D/\delta$. Vậy $n^k / c^n \to 0$.
2. Cho $m$ là một số nguyên với $m \ge 2c$. Với $n > m$,
$$ \frac{c^n}{n!} = \frac{c^m}{m!} \cdot \frac{c}{m+1} \cdot \frac{c}{m+2} \cdots \frac{c}{n} \le \frac{c^m}{m!} \Bigl(\frac{1}{2}\Bigr)^{n-m} , $$
và vế phải tiến tới 0. Tiếp theo, $\frac{n!}{n^n} = \frac{1}{n} \cdot \frac{2}{n} \cdots \frac{n}{n} \le \frac{1}{n}$, vì mỗi thừa số sau thừa số đầu tiên đều không quá 1.
3. Đặt $m = \lfloor \log_2 n \rfloor$, để $2^m \le n$ và $\log_2 n < m + 1$. Khi đó $(\log_2 n)^k / n < (m+1)^k / 2^m$. Theo phần 1 với $c = 2$, và vì $(m+1)^k \le 2^k m^k$ khi $m \ge 1$, vế phải tiến tới 0 khi $m$ tăng, và $m$ tăng theo $n$.

Với danh sách: $\log_2 n / n \to 0$ là phần 3 với $k = 1$. Tiếp theo, $n / (n \log_2 n) = 1/\log_2 n \to 0$, vì $\log_2 n > 1/\delta$ khi $n > 2^{1/\delta}$. Rồi $n \log_2 n / n^2 = \log_2 n / n \to 0$ lại theo phần 3, và $n^2 / n^3 = 1/n \to 0$. Phần 1 với $c = 2$ đặt $n^3$ trước $2^n$. Vì $(2/3)^n \le n / (3/2)^n$, phần 1 với $c = 3/2$ đặt $2^n$ trước $3^n$. Phần 2 với $c = 3$ đặt $3^n$ trước $n!$, và $n!/n^n \to 0$ kết thúc danh sách.
:::

Cùng phương pháp đó cho thấy $(\log_2 n)^k / n^{\varepsilon} \to 0$ với mỗi số thực $\varepsilon > 0$: trong phần 3, dùng $c = 2^{\varepsilon}$ ở phần 1. Điều này dùng các lũy thừa thực, mà N1 định nghĩa. Vậy một logarit tăng chậm hơn mọi lũy thừa dương, dù nhỏ đến đâu. Các đường cong của @fig:growth-curves cho thấy danh sách này với $n$ nhỏ. Với $n$ nhỏ, thứ tự có thể khác, như $2^3 < 3^2$ cho thấy, và mệnh đề chỉ nói về $n$ lớn.

## Logarit

Các logarit với các cơ số khác nhau sai khác nhau một thừa số hằng: $\log_a n = \log_b n / \log_b a$. Vậy $\log_a n = \Theta(\log_b n)$ với mọi cơ số $a, b > 1$, và ta viết $O(\log n)$ mà không ghi cơ số. Bên trong một số mũ thì cơ số quan trọng: $2^{\log_2 n} = n$, trong khi $2^{\log_4 n} = \sqrt{n}$.

Logarit tự nhiên $\ln$ là logarit cơ số $e \approx 2.718$. Ta dùng hai sự kiện về nó từ giải tích: $\ln$ là hàm tăng, và
$$ 1 - \frac{1}{y} \le \ln y \le y - 1 \qquad \text{với mọi } y > 0 . $$ {#eq:asy-ln-bounds}

::: proposition prop:harmonic-log (Số điều hòa)
Với mỗi $n \ge 1$, số điều hòa $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ thỏa mãn
$$ \ln(n + 1) \le H_n \le 1 + \ln n . $$
Vậy $H_n = \Theta(\log n)$, và $H_n = \ln n + O(1)$.
:::

::: proof
Cho $k \ge 1$ và $y = (k+1)/k$. Khi đó $y - 1 = 1/k$ và $1 - 1/y = 1/(k+1)$, nên @eq:asy-ln-bounds cho
$$ \frac{1}{k+1} \le \ln(k+1) - \ln k \le \frac{1}{k} . $$
Cộng các bất đẳng thức bên phải với $k = 1, \dots, n$. Các hiệu logarit rút gọn dây chuyền thành $\ln(n+1) - \ln 1 = \ln(n+1)$, nên $\ln(n+1) \le H_n$. Cộng các bất đẳng thức bên trái với $k = 1, \dots, n - 1$. Điều này cho $H_n - 1 \le \ln n$.
:::

Ví dụ, $H_{10^6}$ nằm giữa $\ln(10^6 + 1) \approx 13.82$ và $1 + 13.82 = 14.82$; giá trị của nó vào khoảng 14.39. Chương 15 đã thấy rằng người sưu tầm phiếu cần trung bình $n H_n$ hộp, nên số này là $n \ln n + O(n)$. Một tổng như $\sum_{k=1}^n 1/k$ cũng xuất hiện khi một thuật toán thực hiện $n/k$ bước ở vòng thứ $k$: tổng cộng là $n H_n = \Theta(n \log n)$.

## Giai thừa

$n!$ tăng nhanh đến đâu? Phần 2 của @prop:growth-hierarchy đặt nó giữa các hàm mũ và $n^n$. Với các thuật toán, logarit của nó quan trọng hơn, vì Mục 7 chỉ ra rằng sắp xếp cần khoảng $\log_2 n!$ phép so sánh. Một cận trên thì dễ: $n! \le n^n$, nên $\log_2 n! \le n \log_2 n$. Một cận dưới có cùng tốc độ tăng đến từ các thừa số lớn nhất: $\lceil n/2 \rceil$ thừa số $n, n-1, \dots, n - \lceil n/2 \rceil + 1$ của $n!$ đều ít nhất bằng $n/2$. Vậy $n! \ge (n/2)^{n/2}$ khi $n \ge 2$, và
$$ \tfrac{n}{2} \log_2 \tfrac{n}{2} \le \log_2 n! \le n \log_2 n . $$ {#eq:asy-log-factorial}
Vì $\frac{n}{2} \log_2 \frac{n}{2} = \frac{n}{2} (\log_2 n - 1) \ge \frac{n}{4} \log_2 n$ khi $n \ge 4$, điều này cho $\log_2 n! = \Theta(n \log n)$.

Giải tích cho một kết quả sắc hơn nhiều, công thức Stirling [@stirling1730]: $n! / \bigl( \sqrt{2 \pi n} \, (n/e)^n \bigr)$ tiến tới 1. Vậy $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$. Chứng minh của nó cần giải tích, và chương này không dùng đến nó.

::: check chk:asy-growth
1. Xếp theo thứ tự tốc độ tăng: $n^2$, $\sqrt{n}$, $(1.01)^n$, $n^{100}$, $\log_2 n$, $n!$.
2. Theo bảng, $n$ có thể lớn đến đâu để một thuật toán với $n^2$ bước chạy xong trong một giây? Với $2^n$ bước thì sao?
3. Kiểm tra @prop:harmonic-log với $n = 1, 2, 3$. Dùng $\ln 2 \approx 0.693$, $\ln 3 \approx 1.099$ và $\ln 4 \approx 1.386$.
:::
