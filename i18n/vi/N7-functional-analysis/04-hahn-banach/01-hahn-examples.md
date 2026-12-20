---
title: Bài toán mở rộng
source: content/N7-functional-analysis/04-hahn-banach/01-hahn-examples.md
source_hash: "7924cace"
translator: agent
reviewed_by: ""
---

Cho $X$ là một không gian định chuẩn, $M$ là một không gian con của $X$, và $f$ là một phiếm hàm tuyến tính bị chặn trên $M$. Một mở rộng của $f$ là một phiếm hàm $F$ trên $X$ với $F(m) = f(m)$ với mọi $m \in M$. Ta muốn có một mở rộng $F \in X^*$ với $\lVert F \rVert = \lVert f \rVert$.

Đại số tuyến tính cho ngay một mở rộng. Lấy một cơ sở của $M$, mở rộng nó thành một cơ sở của $X$ bằng bổ đề Zorn, và cho $F$ bằng $0$ trên các vectơ cơ sở mới. Nhưng $F$ này không nhất thiết bị chặn, và chuẩn của nó có thể lớn hơn chuẩn của $f$. Mỗi mở rộng đều có $\lVert F \rVert \ge \lVert f \rVert$, vì cận trên đúng cho $\lVert F \rVert$ được lấy trên một tập lớn hơn. Vậy câu hỏi là chuẩn có thể không đổi hay không.

## Ba chuẩn trên mặt phẳng

::: example ex:hahn-plane (Các mở rộng trên mặt phẳng)
Cho $M$ là trục thứ nhất của $\mathbb{R}^2$ và $f(t, 0) = t$, nên $\lVert f \rVert = 1$ với cả ba chuẩn. Mỗi mở rộng có dạng $F(x, y) = x + c y$ với một số thực $c$. Theo lý thuyết đối ngẫu của A1 và của Chương 3, chuẩn của $F$ với $\lVert \cdot \rVert_1$ là $\max(1, |c|)$, với $\lVert \cdot \rVert_2$ là $\sqrt{1 + c^2}$, và với $\lVert \cdot \rVert_\infty$ là $1 + |c|$. Vậy các mở rộng có chuẩn $1$ là các $F$ với $|c| \le 1$ khi dùng $\lVert \cdot \rVert_1$, và chỉ có $F(x, y) = x$ với hai chuẩn còn lại.
:::

Ba câu trả lời trong @ex:hahn-plane cho thấy hai điều có thể xảy ra. Hoặc mở rộng là duy nhất, hoặc có cả một khoảng các mở rộng. Mục 4.2 chỉ ra rằng mỗi bước của chứng minh tổng quát đều gặp một khoảng như vậy, và khoảng này không bao giờ rỗng.

## Không gian con trù mật và không gian Hilbert

Hai trường hợp đã được giải quyết. Nếu $M$ trù mật trong $X$, thì $f$ liên tục đều trên $M$, và $\mathbb{R}$ đầy đủ. Vậy $f$ có đúng một mở rộng liên tục $F$ lên $X$, theo định lý mở rộng của N3 (@thm:cmpl-extension). $F$ này tuyến tính, bằng cách lấy giới hạn các hệ thức tuyến tính trên $M$. Nó có $|F(x)| \le \lVert f \rVert \lVert x \rVert$, bằng cách lấy giới hạn cùng bất đẳng thức đó trên $M$. Vậy $\lVert F \rVert = \lVert f \rVert$, và không có mở rộng bị chặn nào khác. Chương 3 đã dùng điều này cho $c_{00}$ trong $c_0$, $\ell^1$ và $\ell^p$.

Nếu $X$ là một không gian Hilbert và $M$ đóng, thì Chương 2 cho câu trả lời (@prop:hilb-extension). Phiếm hàm $F = f \circ P_M$ là mở rộng duy nhất với cùng chuẩn, trong đó $P_M$ là phép chiếu trực giao lên $M$. Đây là câu trả lời cho $\lVert \cdot \rVert_2$ trong @ex:hahn-plane: $P_M(x, y) = (x, 0)$ và $F(x, y) = x$.

Một không gian định chuẩn tổng quát không có phép chiếu trực giao, và một không gian con $M$ không nhất thiết trù mật. Trong ví dụ tiếp theo, không công cụ nào dùng được.

::: example ex:hahn-limit (Giới hạn trên $c$)
Cho $X = \ell^\infty$ và $M = c$, không gian các dãy hội tụ. Phiếm hàm $f(x) = \lim_k x_k$ có $|f(x)| \le \lVert x \rVert_\infty$ và $f(\mathbf{1}) = 1$, nên $\lVert f \rVert = 1$. Không gian con $c$ đóng trong $\ell^\infty$, và nó không trù mật, vì mỗi $x \in c$ có $\lVert x - y \rVert_\infty \ge 1$ với $y = (1, -1, 1, -1, \ldots)$.
:::

Giới hạn trong @ex:hahn-limit có một mở rộng lên $\ell^\infty$ với chuẩn $1$ hay không? Không có công thức nào trong tầm mắt. Một tổng $F(x) = \sum_k b_k x_k$ với $b \in \ell^1$ không dùng được. Nếu nó mở rộng $f$, thì $b_k = F(e_k) = f(e_k) = 0$ với mỗi $k$, nên $F = 0$, trong khi $f(\mathbf{1}) = 1$. Mục 4.7 tìm ra một mở rộng, và chỉ ra rằng mỗi mở rộng như vậy là một phần tử mới của đối ngẫu của $\ell^\infty$.

::: check chk:hahn-examples
1. Trong $\mathbb{R}^2$ với $\lVert \cdot \rVert_\infty$, cho $M$ là đường thẳng qua $(1, 1)$ và $f(t, t) = t$. Tìm $\lVert f \rVert$ và mọi mở rộng của $f$ với cùng chuẩn.
2. Trong $\mathbb{R}^2$ với $\lVert \cdot \rVert_1$, cho $M$ là đường thẳng qua $(1, 1)$ và $f(t, t) = t$. Tìm $\lVert f \rVert$ và mọi mở rộng của $f$ với cùng chuẩn.
3. Trong @ex:hahn-limit, chứng minh rằng $\lVert x - y \rVert_\infty \ge 1$ với mỗi $x \in c$.
:::
