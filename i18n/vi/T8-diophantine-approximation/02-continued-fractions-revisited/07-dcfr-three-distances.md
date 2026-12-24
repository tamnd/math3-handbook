---
title: "Ba khoảng cách"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/07-dcfr-three-distances.md
source_hash: "3913be25"
translator: agent
reviewed_by: ""
---

Uốn khoảng $[0, 1)$ thành một đường tròn có độ dài $1$. Đánh dấu trên đó các điểm $0, \xi, 2\xi, \dots, (N-1)\xi$ theo môđun $1$. Chúng cắt đường tròn thành $N$ cung. Với mười bội của tỉ số vàng, ta được năm cung có độ dài $0.0902$, ba cung có độ dài $0.1459$ và hai cung có độ dài $0.0557$ (@fig:dcfr-three-distances). Đó chỉ là ba độ dài, và $0.1459 = 0.0902 + 0.0557$.

::: figure fig:dcfr-three-distances {fig=t8-dcfr-three-distances width=0.95}
Các điểm $k\xi$ với $0 \leq k \leq 9$ trên đường tròn có độ dài $1$, với tỉ số vàng (bên trái) và với $e$ (bên phải). Ba kiểu nét cho thấy ba độ dài. Số các cung là $5, 2, 3$ ở bên trái và $3, 6, 1$ ở bên phải, theo thứ tự của định lý tiếp theo.
:::

Ta viết $\{x\} = x - \lfloor x\rfloor$. Điểm $k\xi$ trên đường tròn là $\{k\xi\}$, và ta đi quanh đường tròn theo chiều các số tăng dần.

::: theorem thm:dcfr-three-distances (Định lý ba khoảng cách) {lean="none: Mathlib has no three-distance theorem"}
Cho $\xi$ vô tỉ và $N \geq 2$. Trong các số $\{\xi\}, \{2\xi\}, \dots, \{(N-1)\xi\}$, gọi $\{r\xi\}$ là số nhỏ nhất và $\{s\xi\}$ là số lớn nhất, và đặt $\alpha = \{r\xi\}$ và $\beta = 1 - \{s\xi\}$. Khi đó $r + s \geq N$, và điểm tiếp theo sau $k\xi$ được cho như sau.

| Chỉ số $k$ | Điểm tiếp theo | Độ dài của cung | Số các cung |
| --- | --- | --- | --- |
| $0 \leq k < N - r$ | $(k + r)\xi$ | $\alpha$ | $N - r$ |
| $s \leq k < N$ | $(k - s)\xi$ | $\beta$ | $N - s$ |
| $N - r \leq k < s$ | $(k + r - s)\xi$ | $\alpha + \beta$ | $r + s - N$ |

Vậy ta có **định lý ba khoảng cách**: các cung có không quá ba độ dài, và nếu có ba độ dài, thì độ dài lớn nhất là tổng của hai độ dài kia. Có đúng hai độ dài khi và chỉ khi $N = r + s$.
:::

Với $N = 1$, có một cung với độ dài $1$. Kế hoạch của chứng minh như sau. Hai điểm kề của $0$ quyết định mọi cung, vì hiệu của hai chỉ số lại là một chỉ số, sai khác dấu. Một điểm bên trong một cung sẽ cho một chỉ số $m < N$ mà $m\xi$ gần $0$ hơn $r\xi$ hoặc $s\xi$.

::: proof
Vì $\xi$ vô tỉ, các điểm này đôi một khác nhau. Với $1 \leq m \leq N - 1$, ta có
$$ \alpha \leq \{m\xi\} \leq 1 - \beta . $$ {#eq:dcfr-neighbors}
Cho $i\xi$ là một điểm khác, và gọi $\delta \in (0, 1)$ là độ dài của đường đi từ $k\xi$ đến $i\xi$. Vậy $\delta = \{(i-k)\xi\}$.

*Trường hợp thứ nhất, $k < N - r$.* Điểm $(k+r)\xi$ nằm sau $k\xi$ ở khoảng cách $\alpha$. Giả sử $\delta < \alpha$. Nếu $i > k$, thì $\{(i-k)\xi\} = \delta < \alpha$ mâu thuẫn với @eq:dcfr-neighbors cho $m = i - k$. Nếu $i < k$, thì $m = k + r - i$ thỏa mãn $r < m \leq k + r \leq N - 1$ và $\{m\xi\} = \alpha - \delta < \alpha$, lại là một mâu thuẫn.

*Trường hợp thứ hai, $k \geq s$.* Thay $\xi$ bằng $-\xi$. Việc này đảo chiều đường tròn, và nó đổi chỗ $r$ với $s$ và $\alpha$ với $\beta$. Theo trường hợp thứ nhất, điểm đứng trước $h\xi$ là $(h+s)\xi$ ở khoảng cách $\beta$, với $0 \leq h < N - s$. Với $h = k - s$, đây là khẳng định cần chứng minh.

Nếu $r + s < N$, thì $k = s$ sẽ thuộc cả hai trường hợp, và $k + r = k - s$. Điều này sai, nên $r + s \geq N$. Các chỉ số còn lại là các chỉ số có $N - r \leq k < s$.

*Trường hợp thứ ba, $N - r \leq k < s$.* Chỉ số $k + r - s$ nằm từ $0$ đến $N - 1$, và điểm của nó nằm sau $k\xi$ ở khoảng cách $\alpha + \beta$. Nếu $r = s$, thì số nhỏ nhất và số lớn nhất trùng nhau, nên $N = 2$ và không có $k$ nào như vậy. Vậy $r \neq s$ và $\alpha + \beta < 1$. Giả sử $0 < \delta < \alpha + \beta$.

- Nếu $i > k$, thì $\delta \geq \alpha$ theo @eq:dcfr-neighbors. Ở đây $i \neq k + r$, vì $k + r \geq N$. Vậy $0 < \delta - \alpha < \beta$. Với $m = k + r - i$, ta có $1 \leq m < r$ và $\{m\xi\} = 1 - (\delta - \alpha) > 1 - \beta$, một mâu thuẫn.
- Nếu $i < k$, thì $\{(k-i)\xi\} = 1 - \delta$, nên $\delta \geq \beta$. Ở đây $i \neq k - s$, vì $k < s$. Vậy $0 < \delta - \beta < \alpha$. Với $m = i - k + s$, ta có $1 \leq m < s$ và $\{m\xi\} = \delta - \beta < \alpha$, một mâu thuẫn.

Số các cung là số các chỉ số trong ba trường hợp. Hai số đầu ít nhất là $1$. Ở đây $\alpha \neq \beta$, vì nếu không thì $\{r\xi\} + \{s\xi\} = 1$ và $(r+s)\xi$ là một số nguyên. Vậy có hai độ dài khi $r + s = N$ và ba độ dài khi $r + s > N$.
:::

## Các độ dài và các phân số hội tụ

Các điểm $r\xi$ và $s\xi$ là hai điểm kề của $0$ ở hai phía, nên $r$ và $s$ là mẫu số của những xấp xỉ tốt. Đặt $\delta_i = \lvert q_i\xi - p_i\rvert$ với $i \geq -1$, nên $\delta_{-1} = 1$ và $\delta_{i-1} = a_{i+1}\delta_i + \delta_{i+1}$.

::: proposition prop:dcfr-arcs-convergents (Hai điểm kề của 0) {lean="none: Mathlib has no three-distance theorem"}
Cho $N \geq 2$. Có đúng một cặp $(n, j)$ với $n \geq 0$, $0 \leq j < a_{n+1}$, $(n, j) \neq (0, 0)$ và
$$ \max(q_n,\ q_{n-1} + jq_n) < N \leq q_{n-1} + (j+1)q_n . $$
Khi đó $\{r, s\} = \{q_n,\ q_{n-1} + jq_n\}$. Hai cung nhỏ có độ dài $\delta_n$ và $\delta_{n-1} - j\delta_n$. Với $n$ chẵn, ta có $r = q_n$, và với $n$ lẻ, ta có $s = q_n$.
:::

::: proof
Với $n = 0$, các khoảng trong mệnh đề là $j < N \leq j + 1$ với $1 \leq j < a_1$. Với $n \geq 1$, chúng đi từ $q_n$ qua các số $q_{n-1} + jq_n$ đến $q_{n-1} + a_{n+1}q_n = q_{n+1}$. Gộp lại, chúng phủ mỗi $N \geq 2$ đúng một lần.

Đặt $u = q_n$, $v = q_{n-1} + jq_n$ và $u' = p_n$, $v' = p_{n-1} + jp_n$. Khi đó $uv' - u'v = \pm1$ (@prop:cfr-determinant). Số $u\xi - u'$ có dấu $(-1)^n$ và giá trị tuyệt đối $\delta_n$. Số $v\xi - v'$ có dấu ngược lại và giá trị tuyệt đối $\delta_{n-1} - j\delta_n > 0$.

Cho $1 \leq k < N$ và cho $h$ là một số nguyên bất kỳ. Vì định thức là $\pm1$, có các số nguyên $a, b$ với $k = au + bv$ và $h = au' + bv'$. Ta có $1 \leq k < u + v$, nên $a, b$ không cùng dương và không cùng $\leq 0$. Nếu $a \geq 1$ và $b \leq 0$, thì
$$ k\xi - h = a(u\xi - u') + b(v\xi - v') $$
có dấu $(-1)^n$ và giá trị tuyệt đối ít nhất là $\delta_n$, với dấu bằng khi $k = u$. Nếu $a \leq 0$ và $b \geq 1$, thì nó có dấu ngược lại và giá trị tuyệt đối ít nhất là $\delta_{n-1} - j\delta_n$, với dấu bằng khi $k = v$. Cả $u$ và $v$ đều nhỏ hơn $N$. Vậy các điểm của chúng là hai điểm kề của $0$ ở hai phía.
:::

Với tỉ số vàng và $N = 10$, ta có $n = 5$, $j = 0$ và các mẫu số $q_5 = 8$ và $q_4 = 5$. Vậy có $10 - 5 = 5$ cung với độ dài $\delta_4 = 0.0902$, $10 - 8 = 2$ cung với độ dài $\delta_5 = 0.0557$ và $8 + 5 - 10 = 3$ cung với độ dài $\delta_4 + \delta_5$. Theo định lý, hai độ dài xuất hiện khi và chỉ khi $N = q_{n-1} + (j+1)q_n$. Nói riêng, chúng xuất hiện với mỗi $N = q_n \geq 2$.

Nếu mọi thương riêng của $\xi$ không quá $A$, thì các cung có cùng cấp độ lớn. Cung nhỏ nhất là $\delta_n > \frac{1}{2q_{n+1}} \geq \frac{1}{2(A+1)q_n} > \frac{1}{2(A+1)N}$. Cung lớn nhất không quá $\delta_{n-1} + \delta_n < \frac{2}{q_n} \leq \frac{2(A+1)}{N}$, vì $q_n < N \leq q_{n+1} \leq (A+1)q_n$. Vậy các điểm $k\xi$ trải đều với mọi $N$. Một thương riêng lớn tạo ra các cung có cấp độ lớn khác nhau với nhiều $N$.

::: check chk:dcfr-three-distances
1. Liệt kê các cung với tỉ số vàng và $N = 5$.
2. Trong ví dụ với $N = 10$, chỉ số nào đứng ngay sau $k = 6$?
3. Các số $n$ và $j$ nào ứng với $N = 10$ và $\xi = \sqrt2 - 1$? Các mẫu số là $1, 2, 5, 12, \dots$.
:::
