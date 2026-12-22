---
title: "Xóa một tiếng vọng"
source: content/C6-signal-processing/05-z-transform/01-ztrf-opening.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cho $D \ge 1$ là độ trễ tính bằng mẫu và $a$ là độ lớn của tiếng vọng. Bản ghi là
$$ y[n] = x[n] + a\, x[n-D] . $$ {#eq:ztrf-echo}
Ta biết $y$, $a$ và $D$, và muốn tìm $x$.

## Một dòng chương trình

Hãy thử với các số nhỏ. Cho $D = 2$ và $a = \frac12$, và cho âm thanh là $x = (1, 2)$ tại các thời điểm $0$ và $1$. Khi đó $y = (1, 2, \frac12, 1)$. Tại các thời điểm $0$ và $1$ chưa có tiếng vọng nào đến, nên $x[0] = 1$ và $x[1] = 2$. Tại thời điểm $2$ có tiếng vọng của $x[0]$, và ta biết độ lớn của nó: $x[2] = \frac12 - \frac12 \cdot 1 = 0$. Tương tự, $x[3] = 0$. Âm thanh đã trở lại.

Tổng quát, ta giải @eq:ztrf-echo theo $x[n]$:
$$ x[n] = y[n] - a\, x[n-D] . $$ {#eq:ztrf-echo-inverse}
Vế phải dùng một giá trị của $x$ đã biết. Vậy đây là một bộ lọc đệ quy (@alg:ltis-filter) với đầu vào $y$.

Bộ lọc đệ quy này làm gì với một sai số trong $y$? Xung đơn vị cho $1$ tại thời điểm $0$. Sau $D$ bước nó trở lại với thừa số $-a$, và sau $2D$ bước với thừa số $(-a)^2$. Vậy đáp ứng xung $g$ là
$$ g[kD] = (-a)^k \quad (k \ge 0), \qquad g[n] = 0 \ \text{với mọi } n \text{ khác} , \qquad \lVert g \rVert_1 = \sum_{k \ge 0} |a|^k . $$ {#eq:ztrf-echo-taps}
Với $|a| < 1$ tổng này là $\frac{1}{1 - |a|}$. Theo @thm:ltis-stability bộ lọc nghịch đảo ổn định, và một sai số có độ lớn không quá $\varepsilon$ trong mỗi $y[n]$ gây ra một sai số không quá $\frac{\varepsilon}{1 - |a|}$ trong mỗi $x[n]$. Với $a = 0.6$ thừa số này là $2.5$. Xem @fig:ztrf-echo.

## Tiếng vọng to hơn giọng nói

Cho $a = 2$. Hệ thức truy hồi @eq:ztrf-echo-inverse vẫn đúng với các số chính xác, nhưng $\lVert g \rVert_1 = \infty$, và một sai số $10^{-6}$ trong $y[0]$ gây ra một sai số $2^{40} \cdot 10^{-6}$ sau $40$ lần trễ, tức là hơn một triệu.

Còn một cách khác. Ta giải phương trình theo mẫu cũ hơn:
$$ x[n] = \frac1a\, y[n+D] - \frac1a\, x[n+D] . $$ {#eq:ztrf-echo-future}
Hãy bắt đầu ở cuối bản ghi, nơi $x$ bằng $0$, và đi ngược thời gian. Mỗi bước chia một sai số cũ cho $2$. Các hệ số của bộ lọc nghịch đảo này là $\frac1a, -\frac{1}{a^2}, \frac{1}{a^3}, \dots$ tại các thời điểm $-D, -2D, -3D, \dots$, và các giá trị tuyệt đối của chúng có tổng $\frac{1}{|a| - 1}$. Vậy bộ lọc nghịch đảo này ổn định, nhưng không nhân quả: nó cần bản ghi của tương lai. Với một bản ghi đã lưu sẵn thì điều này không gây hại gì.

Với $|a| = 1$ thì không cách nào trong hai cách ổn định, và cũng không có cách nào khác. Lấy $a = 1$ và âm $x[n] = e^{i\omega n}$ với $\omega = \frac{\pi}{D}$. Tiếng vọng đến muộn nửa chu kỳ, nên $y = 0$. Không ai phân biệt được bản ghi này với sự im lặng.

## Bộ lọc nhìn như đa thức

Trong @ex:ltis-polynomial một bộ lọc hữu hạn trở thành một đa thức, và tích chập trở thành tích. Bây giờ ta viết $z^{-1}$ cho biến, tức là cho phép làm trễ một bước. Tiếng vọng là đa thức $H(z) = 1 + a\, z^{-D}$. Để hoàn tác bộ lọc, ta khai triển $\frac{1}{H(z)}$, và có hai cách làm:
$$ \frac{1}{1 + a z^{-D}} = \sum_{k \ge 0} (-a)^k z^{-kD} , \qquad \frac{1}{1 + a z^{-D}} = \frac{a^{-1} z^D}{1 + a^{-1} z^D} = \sum_{k \ge 1} (-1)^{k-1} a^{-k} z^{kD} . $$ {#eq:ztrf-two-expansions}
Chuỗi thứ nhất có các hệ số của @eq:ztrf-echo-inverse, và chuỗi thứ hai có các hệ số của @eq:ztrf-echo-future. Chuỗi thứ nhất hội tụ khi $|z|^D > |a|$, chuỗi thứ hai khi $|z|^D < |a|$. Vậy công thức chỉ xác định một bộ lọc khi đi cùng với nơi mà chuỗi hội tụ. Bộ lọc ổn định nếu nơi này chứa đường tròn đơn vị $|z| = 1$, vì $\sum_n |g[n]|$ là tổng các giá trị tuyệt đối của các số hạng ở đó.

::: check chk:ztrf-opening
1. Một bản ghi có $y = (4, 0, 3, 0, \dots)$, với $y[n] = 0$ khi $n \ge 3$, và tiếng vọng có $a = -\frac12$ và $D = 1$. Tìm $x[0], \dots, x[4]$ bằng @eq:ztrf-echo-inverse.
2. Hai bức tường của một con phố cho $y[n] = x[n] + a\, x[n-D] + b\, x[n-E]$ với $0 < D < E$. Viết bộ lọc đệ quy xóa cả hai tiếng vọng. Chứng tỏ rằng nó ổn định nếu $|a| + |b| < 1$.
3. Với những $a$ nào thì bộ lọc $1 + a z^{-D}$ có một bộ lọc nghịch đảo ổn định, và với những $a$ nào thì bộ lọc nghịch đảo này nhân quả?
:::
