---
title: "Tính ổn định"
source: content/C6-signal-processing/01-lti-systems/04-ltis-stability.md
source_hash: "f8c139a9"
translator: agent
reviewed_by: ""
---

Một bộ lọc trong một chiếc máy chạy rất lâu, trên những đầu vào mà trước đó chưa ai thấy. Khi nào một đầu vào bị chặn luôn cho một đầu ra bị chặn?

## Đầu vào bị chặn, đầu ra bị chặn

Tổng tích lũy $y[n] = y[n-1] + x[n]$ có đáp ứng xung là bước nhảy đơn vị $u$. Đầu vào $1, 1, 1, \dots$ từ thời điểm $0$ bị chặn bởi $1$, nhưng đầu ra là $n + 1$. Với $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$ và $\lvert x[n] \rvert \le 1$, cận $\lvert y[n-1] \rvert \le 1$ kéo theo $\lvert y[n] \rvert \le 0.9 + 0.1 = 1$. Vậy đầu ra này luôn bị chặn bởi $1$.

::: definition def:ltis-stable (Bộ lọc ổn định)
Một bộ lọc với đáp ứng xung $h$ là **ổn định đầu vào bị chặn đầu ra bị chặn**, gọi tắt là ổn định, nếu với mọi tín hiệu bị chặn $x$, tích chập $x * h$ tồn tại và bị chặn.
:::

::: lean def:ltis-stable
:::

Định nghĩa không đòi hỏi một hằng số dùng chung cho mọi đầu vào, nhưng một hằng số như vậy là hệ quả.

::: theorem thm:ltis-stability (Tính ổn định)
Một bộ lọc ổn định khi và chỉ khi đáp ứng xung $h$ của nó nằm trong $\ell^1$. Trong trường hợp này ánh xạ $x \mapsto x * h$ bị chặn trên $\ell^\infty$, và chuẩn của nó bằng đúng $\lVert h \rVert_1$.
:::

::: proof
Nếu $h \in \ell^1$ thì theo @prop:ltis-convolution-rules[(a)] với $p = \infty$, đầu ra tồn tại và $\lVert x * h \rVert_\infty \le \lVert h \rVert_1 \lVert x \rVert_\infty$. Vậy bộ lọc ổn định, và chuẩn của nó không quá $\lVert h \rVert_1$.

Ngược lại, cho bộ lọc ổn định. Ta chọn đầu vào làm cho mọi tích trong tổng tại thời điểm $0$ đều dương:
$$ x[k] = \frac{\overline{h[-k]}}{\lvert h[-k] \rvert} \quad \text{nếu } h[-k] \ne 0, \qquad x[k] = 0 \quad \text{trong trường hợp còn lại}. $$ {#eq:ltis-worst-input}
Tín hiệu này bị chặn bởi $1$, và $x[k]\, h[-k] = \lvert h[-k] \rvert$. Vì $(x * h)[0]$ tồn tại nên $\sum_k \lvert h[-k] \rvert < \infty$, tức là $h \in \ell^1$. Với $h \ne 0$, chính đầu vào này có $\lVert x \rVert_\infty = 1$ và $(x * h)[0] = \lVert h \rVert_1$. Vậy chuẩn ít nhất là $\lVert h \rVert_1$.
:::

::: lean thm:ltis-stability
:::

Xem @fig:ltis-worst-input.

::: figure fig:ltis-worst-input {fig=c6-ltis-worst-input width=1}
Đầu vào bị chặn xấu nhất. (a) Đáp ứng xung $h[n] = 0.8^n \cos \frac{\pi n}{3}$ với $n \ge 0$. (b) Đầu vào có các giá trị $1$ và $-1$, mang dấu của $h[-k]$ tại mỗi thời điểm $k \le 0$. (c) Đầu ra đạt $\lVert h \rVert_1 \approx 3.525$ tại thời điểm $0$. Không đầu vào nào bị chặn bởi $1$ có thể lên cao hơn.
:::

::: example ex:ltis-norms (Chuẩn của bốn bộ lọc)
Trung bình cộng của ba số kề nhau và các trọng số $\frac14, \frac12, \frac14$ có $\lVert h \rVert_1 = 1$. Bộ lọc đệ quy cũng vậy, vì $\sum_n 0.1 \cdot 0.9^n = 1$. Với mọi bộ lọc có $h \ge 0$, đầu vào xấu nhất là một hằng số.

Với $h[n] = 0.8^n \cos \frac{\pi n}{3}$, côsin lần lượt nhận các giá trị $1, \frac12, -\frac12, -1, -\frac12, \frac12$. Vậy sau ba bước các giá trị tuyệt đối lặp lại, sai khác thừa số $0.8^3 = 0.512$, và $\lVert h \rVert_1 = \frac{1 + 0.4 + 0.32}{1 - 0.512} \approx 3.525$. Một âm thuần không đạt tới giá trị này. Mức khuếch đại lớn nhất của bộ lọc này đối với một âm là $2.793$, tại $\omega \approx 1.056$.
:::

Bộ lọc đệ quy $y[n] = a\,y[n-1] + x[n]$ có $h[n] = a^n$ với $n \ge 0$. Theo chuỗi hình học, nó ổn định đúng khi $\lvert a \rvert < 1$, và khi đó chuẩn của nó là $\frac{1}{1 - \lvert a \rvert}$.

Mọi bộ lọc FIR đều ổn định. Mục tiếp theo tìm chuẩn trên $\ell^2$.

::: check chk:ltis-stability
1. Bộ lọc với $h[n] = \frac{1}{n+1}$ khi $n \ge 0$ có ổn định không? Hãy đưa ra một đầu vào bị chặn chứng tỏ câu trả lời của bạn.
2. Chuẩn trên $\ell^\infty$ của $y[n] = x[n] - x[n-1]$ là bao nhiêu? Đầu vào nào đạt chuẩn đó?
:::
