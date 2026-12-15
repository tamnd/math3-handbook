---
title: Ký hiệu O, Ω và Θ
source: content/D1-discrete-mathematics/16-asymptotics/02-big-o.md
source_hash: "0da69be0"
translator: agent
reviewed_by: ""
---

Giả sử một thuật toán mất $T(n) = 3n^2 + 5n + 7$ bước. Trên một máy nhanh hơn, mỗi bước ngắn hơn, và một trình biên dịch khác có thể biến số 3 thành số 2. Số hạng $3n^2$ là số hạng quan trọng khi $n$ lớn: tại $n = 1000$ nó là 3 000 000, trong khi $5n + 7$ là 5007. Điều không đổi trên mọi máy là $T(n)$ tăng như $n^2$. Ký hiệu của mục này giữ lại đúng thông tin đó.

## O lớn

Trong mục này, $f$ và $g$ là các dãy số thực, $f(n)$ và $g(n)$ với các số tự nhiên $n$. Chúng có thể không xác định hoặc âm với một vài $n$ nhỏ, chẳng hạn $\log_2 n$ tại $n = 0$, vì chỉ các $n$ lớn mới quan trọng.

::: definition def:big-o (O lớn)
Ta viết $f(n) = O(g(n))$, và nói rằng $f$ là **O lớn** của $g$, nếu có một số thực $C > 0$ và một số tự nhiên $n_0$ sao cho
$$ |f(n)| \le C \, |g(n)| \qquad \text{với mọi } n \ge n_0 . $$ {#eq:asy-big-o}
:::

Vậy, sai khác một thừa số hằng, $|f|$ không vượt quá $|g|$ kể từ một điểm nào đó trở đi. @fig:big-o-definition cho thấy hình ảnh này. Hằng số $C$ hấp thụ các khác biệt giữa các máy, và $n_0$ cho phép ta bỏ qua các đầu vào nhỏ.

::: figure fig:big-o-definition {fig=d1-big-o-definition width=0.9}
Ý nghĩa của $f(n) = O(g(n))$. Dãy $f$ (các chấm) có thể nằm trên $g$ khi $n$ nhỏ, thậm chí nằm trên $C g$. Từ $n_0$ trở đi, nó nằm dưới $C g$ (đường cong nét đứt).
:::

Để chứng minh $f(n) = O(g(n))$, bạn tìm một cặp $C$, $n_0$ thỏa mãn. Cặp nào cũng được, và nó không cần là cặp tốt nhất.

::: example ex:asy-quadratic (Một đa thức bậc hai)
Đặt $T(n) = 3n^2 + 5n + 7$. Với $n \ge 1$, ta có $n \le n^2$ và $1 \le n^2$, nên
$$ T(n) \le 3n^2 + 5n^2 + 7n^2 = 15 n^2 . $$
Vậy $T(n) = O(n^2)$ với $C = 15$ và $n_0 = 1$. Một hằng số nhỏ hơn cần một $n_0$ lớn hơn. Ví dụ, $T(n) \le 4n^2$ đúng khi $n^2 \ge 5n + 7$, điều này đúng với $n \ge 7$ ($49 \ge 42$) và sai với $n = 6$ ($36 < 37$). Vậy $C = 4$ và $n_0 = 7$ cũng thỏa mãn.
:::

Để chứng minh rằng $f(n) = O(g(n))$ là sai, bạn chỉ ra rằng không cặp nào thỏa mãn.

::: example ex:asy-not-big-o (Bình phương không là O(n))
Giả sử $n^2 \le C n$ với mọi $n \ge n_0$. Chia cho $n$: khi đó $n \le C$ với mọi $n \ge n_0$. Điều này sai với $n = \max(n_0, \lceil C \rceil + 1)$. Vậy $n^2$ không là $O(n)$.
:::

Dấu $=$ trong $f(n) = O(g(n))$ là một truyền thống, và nó không phải là một phương trình. Ta có $n = O(n^2)$ và $n^2 = O(n^2)$, nhưng không có $n = n^2$. Hãy đọc $O(g(n))$ là “một hàm nào đó không vượt quá một hằng số nhân với $|g(n)|$ khi $n$ lớn”, và đọc dấu $=$ là “là”. Mệnh đề chỉ có nghĩa khi đọc từ trái sang phải: không ai viết $O(n) = n$. Trong cuốn sách này, $O$ cho các dãy luôn nói về $n \to \infty$. N1 dùng cùng chữ cái đó cho các hàm gần một điểm, với cùng ý tưởng.

## Omega lớn và Theta lớn

O lớn cho một cận trên. Hai ký hiệu nữa cho một cận dưới và cho cả hai cận cùng lúc.

::: definition def:big-omega (Omega lớn)
Ta viết $f(n) = \Omega(g(n))$, và nói rằng $f$ là **Omega lớn** của $g$, nếu có một số thực $c > 0$ và một số tự nhiên $n_0$ sao cho $|f(n)| \ge c \, |g(n)|$ với mọi $n \ge n_0$.
:::

::: definition def:big-theta (Theta lớn)
Ta viết $f(n) = \Theta(g(n))$, và nói rằng $f$ là **Theta lớn** của $g$, nếu $f(n) = O(g(n))$ và $f(n) = \Omega(g(n))$. Như vậy có $c > 0$, $C > 0$ và $n_0$ với
$$ c \, |g(n)| \le |f(n)| \le C \, |g(n)| \qquad \text{với mọi } n \ge n_0 . $$
:::

Vậy $f(n) = \Omega(g(n))$ đúng khi $g(n) = O(f(n))$: lấy $C = 1/c$. Và $f(n) = \Theta(g(n))$ nói rằng $f$ và $g$ có cùng tốc độ tăng, sai khác các thừa số hằng. Trong @ex:asy-quadratic, $T(n) \ge 3n^2$ với mọi $n$, nên $T(n) = \Theta(n^2)$.

::: pitfall pit:asy-big-o-is-not-theta (O chỉ là một cận trên)
Mệnh đề “sắp xếp chèn mất $O(n^2)$ bước” là đúng, và mệnh đề “tìm kiếm nhị phân mất $O(n^2)$ bước” cũng vậy. Mệnh đề thứ hai yếu, vì tìm kiếm nhị phân mất $O(\log n)$ bước. Khi bạn muốn nói rằng một chi phí tăng đúng như $g$, hãy viết $\Theta(g)$. Nhiều tài liệu viết $O$ khi họ muốn nói $\Theta$; hãy đọc chúng một cách cẩn thận.
:::

## Các quy tắc

Một vài quy tắc cho phần lớn các kết quả mà không cần hằng số nào.

::: theorem thm:big-o-rules (Các quy tắc cho O)
Cho $f_1(n) = O(g_1(n))$ và $f_2(n) = O(g_2(n))$, và cho $a$ là một số thực.

1. $a f_1(n) = O(g_1(n))$.
2. $f_1(n) + f_2(n) = O(|g_1(n)| + |g_2(n)|)$. Nếu $|g_1(n)| \le |g_2(n)|$ với mọi $n$ lớn, thì $f_1(n) + f_2(n) = O(g_2(n))$.
3. $f_1(n) f_2(n) = O(g_1(n) g_2(n))$.
4. Nếu $g_1(n) = O(h(n))$, thì $f_1(n) = O(h(n))$.
5. Nếu $|u(k)| \le C v(k)$ với mọi $k \ge 1$, với một hằng số $C$, thì $\sum_{k=1}^{n} u(k) = O\bigl( \sum_{k=1}^{n} v(k) \bigr)$.
:::

::: proof
Giả sử $|f_1(n)| \le C_1 |g_1(n)|$ với $n \ge n_1$, và $|f_2(n)| \le C_2 |g_2(n)|$ với $n \ge n_2$. Đặt $N = \max(n_1, n_2)$.

1. $|a f_1(n)| \le (|a| + 1) C_1 |g_1(n)|$ với $n \ge n_1$. Ta dùng $|a| + 1$ chứ không phải $|a|$, vì hằng số phải dương.
2. Theo bất đẳng thức tam giác, $|f_1(n) + f_2(n)| \le C_1 |g_1(n)| + C_2 |g_2(n)| \le \max(C_1, C_2) (|g_1(n)| + |g_2(n)|)$ với $n \ge N$. Nếu thêm $|g_1(n)| \le |g_2(n)|$, thì vế phải không quá $2 \max(C_1, C_2) |g_2(n)|$.
3. $|f_1(n) f_2(n)| \le C_1 C_2 |g_1(n) g_2(n)|$ với $n \ge N$.
4. Giả sử $|g_1(n)| \le C_3 |h(n)|$ với $n \ge n_3$. Khi đó $|f_1(n)| \le C_1 C_3 |h(n)|$ với $n \ge \max(n_1, n_3)$.
5. $\bigl| \sum_{k=1}^{n} u(k) \bigr| \le \sum_{k=1}^{n} |u(k)| \le C \sum_{k=1}^{n} v(k)$ với mọi $n \ge 1$, và vế phải không âm.
:::

Quy tắc 2 nói rằng trong một tổng, số hạng lớn nhất thắng. Quy tắc 3 nói rằng $O$ đi qua các tích. Quy tắc 4 nói rằng các cận có thể nối tiếp nhau. Quy tắc 5 cho phép bạn chặn một vòng lặp từng số hạng một, nhưng hãy lưu ý rằng hằng số $C$ phải như nhau với mọi $k$.

::: corollary cor:asy-polynomial (Đa thức)
Cho $p(n) = a_d n^d + a_{d-1} n^{d-1} + \dots + a_0$ với các hệ số thực và $a_d > 0$. Khi đó $p(n) = \Theta(n^d)$.
:::

::: proof
Mỗi số hạng thỏa $a_k n^k = O(n^d)$, theo quy tắc 1 và vì $n^k \le n^d$ khi $n \ge 1$. Theo quy tắc 2, $p(n) = O(n^d)$. Với cận dưới, đặt $A = |a_0| + \dots + |a_{d-1}|$. Với $n \ge 1$, ta có $|a_k n^k| \le |a_k| n^{d-1}$ khi $k < d$, nên
$$ p(n) \ge a_d n^d - A n^{d-1} = n^{d-1} (a_d n - A) \ge \tfrac{a_d}{2} n^d $$
ngay khi $n \ge 2A / a_d$.
:::

## Tổng

Các vòng lặp cộng dồn chi phí, nên ta thường cần tốc độ tăng của một tổng.

::: proposition prop:asy-power-sum (Tổng các lũy thừa)
Với mỗi số tự nhiên $d$,
$$ \sum_{k=1}^{n} k^d = \Theta(n^{d+1}) . $$
:::

::: proof
Mỗi số hạng trong $n$ số hạng không quá $n^d$, nên tổng không quá $n^{d+1}$. Với cận dưới, chỉ giữ lại các số hạng có $k \ge n/2$. Có ít nhất $n/2$ số hạng như vậy, và mỗi số hạng ít nhất bằng $(n/2)^d$. Vậy tổng ít nhất bằng $(n/2)^{d+1} = 2^{-d-1} n^{d+1}$.
:::

Mẹo của cận dưới, giữ lại nửa trên của các số hạng, dùng được cho nhiều tổng. Các giá trị chính xác $\sum k = n(n+1)/2$ và $\sum k^2 = n(n+1)(2n+1)/6$ phù hợp với mệnh đề.

::: example ex:asy-all-pairs (Một vòng lặp kép)
Một chương trình so sánh mỗi cặp $i < j$ trong $n$ phần tử:

```text
for i = 0, ..., n-1:
    for j = i+1, ..., n-1:
        compare item i with item j
```

Vòng lặp trong chạy $n - 1 - i$ lần, nên số phép so sánh là $\sum_{i=0}^{n-1} (n - 1 - i) = \binom{n}{2} = \Theta(n^2)$. Quy tắc 5 cho cận trên mà không cần tính toán: nhiều nhất $n$ lần đi qua vòng lặp trong với mỗi giá trị trong $n$ giá trị của $i$.
:::

::: check chk:asy-big-o
1. Tìm các hằng số $C$ và $n_0$ với $2n^3 + 10 n^2 \le C n^3$ khi $n \ge n_0$. Tìm một cặp thứ hai với $C < 3$.
2. $2^{n+1} = O(2^n)$ có đúng không? $2^{2n} = O(2^n)$ có đúng không?
3. Hãy chỉ ra rằng $f(n) = \Theta(g(n))$ tương đương với $g(n) = \Theta(f(n))$.
:::
