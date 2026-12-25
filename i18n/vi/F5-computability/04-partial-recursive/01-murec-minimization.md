---
title: "Tìm kiếm không bị chặn"
source: content/F5-computability/04-partial-recursive/01-murec-minimization.md
source_hash: "52b8c3a0"
translator: agent
reviewed_by: ""
---

Cực tiểu hóa bị chặn của Chương 3 tìm số $y \le z$ nhỏ nhất có một tính chất, và báo $z + 1$ khi không có số nào. Nó luôn dừng. Nhiều phép tìm kiếm trong toán học không có cận nào được biết trước: số $y$ nhỏ nhất với $y^2 > x$ có cận $x + 1$, nhưng phản ví dụ nhỏ nhất cho một giả thuyết thì không có cận nào. Bỏ cận đi, và phép tìm kiếm có thể chạy mãi.

::: definition def:murec-minimization (Phép cực tiểu hóa)
Cho $f \colon \mathbb{N}^{k + 1} \rightharpoonup \mathbb{N}$ là một hàm bộ phận. **Phép cực tiểu hóa** của $f$ là hàm bộ phận $\mathbb{N}^k \rightharpoonup \mathbb{N}$
$$ x \mapsto \mu y \, [\, f(x, y) = 0 \,], $$ {#eq:murec-mu}
mà giá trị tại $x = (x_1, \dots, x_k)$ là số $y$ sao cho $f(x, y) = 0$ và $f(x, z)$ xác định và khác không với mọi $z < y$. Nếu không có số $y$ như vậy thì giá trị không xác định. Với một quan hệ $P \subseteq \mathbb{N}^{k + 1}$ ta viết $\mu y \, [\, P(x, y) \,]$ cho $\mu y \, [\, \overline{\operatorname{sg}}(\chi_P(x, y)) = 0 \,]$, số $y$ nhỏ nhất với $P(x, y)$.
:::

::: lean def:murec-minimization
:::

Toán tử $\mu$ còn được gọi là toán tử μ, hay phép tìm kiếm không bị chặn. Giá trị được tìm bằng thuật toán hiển nhiên: lần lượt tính $f(x, 0)$, $f(x, 1)$, $f(x, 2)$, và cứ thế, và dừng ở giá trị $0$ đầu tiên. Định nghĩa nói chính xác thuật toán này trả về gì. Giá trị của nó không xác định trong hai trường hợp, được vẽ trong @fig:murec-search:

1. mọi $f(x, y)$ đều xác định và không cái nào bằng $0$, nên phép tìm kiếm không bao giờ dừng;
2. một $f(x, z)$ nào đó không xác định trước khi gặp số $0$ đầu tiên, nên việc tính $f(x, z)$ không bao giờ dừng và phép tìm kiếm không bao giờ vượt qua $z$.

Trường hợp thứ hai không phải là một chi tiết kỹ thuật. Một thuật toán không thể bỏ qua $f(x, z)$, vì nó không thể biết rằng việc tính $f(x, z)$ sẽ không bao giờ kết thúc. Một $\mu$ nhìn vượt qua các giá trị không xác định sẽ quyết định được một chương trình có dừng hay không. Cho $g(e, 0)$ bằng $0$ khi chương trình $P_e$ dừng trên đầu vào $e$ và không xác định trong trường hợp ngược lại. Một chương trình tính được giá trị này bằng cách chạy $P_e$ trên $e$ rồi ghi $0$. Cho $g(e, 1) = 0$. (Chương 6 xây dựng chương trình phổ dụng chạy $P_e$.) Một phép tìm kiếm bỏ qua các giá trị không xác định sẽ trả về $0$ khi $P_e$ dừng trên $e$ và $1$ khi nó không dừng. Chương 6 chứng minh rằng không chương trình nào làm được điều đó.

::: figure fig:murec-search {fig=f5-murec-search width=1.0}
Hai phép tìm kiếm. Ở trên, $\mu y \, [\, (x + 1) \mathbin{\dot -} (y + 1)^2 = 0 \,]$ tại $x = 10$: các giá trị $10$, $7$, $2$, $0$ với $y = 0, 1, 2, 3$, nên phép tìm kiếm dừng ở $3$, căn bậc hai nguyên của $10$. Ở dưới, một hàm bằng $2$ tại $y = 0$, không xác định tại $y = 1$ và bằng $0$ tại $y = 2$: phép tìm kiếm chờ mãi tại $y = 1$, và phép cực tiểu hóa không xác định, mặc dù $f(x, 2) = 0$.
:::

Vài ví dụ cho thấy phạm vi của toán tử này.

- Căn bậc hai nguyên $\lfloor \sqrt{x} \rfloor$ là $\mu y \, [\, (y + 1)^2 > x \,]$, phép tìm kiếm phía trên của @fig:murec-search. Nó toàn phần, và nó cũng đệ quy nguyên thủy, vì phép tìm kiếm dừng tại một $y \le x$ (@exr:murec-isqrt).
- $\mu y \, [\, x + y = 3 \,]$ bằng $3 - x$ với $x \le 3$ và không xác định với $x > 3$.
- $\mu y \, [\, x + 1 = 0 \,]$ không xác định với mọi $x$: nó là hàm rỗng, với miền xác định rỗng.
- $\mu y \, [\, 2y = x \,]$ bằng $x / 2$ với $x$ chẵn và không xác định với $x$ lẻ. Nó đảo ngược $y \mapsto 2y$, và @prop:murec-inverse làm điều tương tự cho mọi hàm tăng ngặt.

Khi tính chất $P$ quyết định được và với mọi $x$ đều có một $y$ với $P(x, y)$, phép tìm kiếm luôn dừng, và $x \mapsto \mu y \, [\, P(x, y) \,]$ là toàn phần. Khi đó phép tìm kiếm không cần một cận được viết trước, chỉ cần một chứng minh rằng nó kết thúc. Hàm Ackermann-Péter của Chương 3 thuộc loại này: đồ thị của nó là một vị từ đệ quy nguyên thủy (@exr:prec-ackermann-graph), nên $A(m, n) = \mu v \, [\, G(m, n, v) \,]$ với vị từ đệ quy nguyên thủy $G(m, n, v)$: “$A(m, n) = v$”. Phép tìm kiếm dừng vì $A$ toàn phần. Theo @thm:prec-ackermann-not-pr, không hàm đệ quy nguyên thủy nào chặn được phép tìm kiếm này.

::: check chk:murec-minimization
1. Tính $\mu y \, [\, y^2 \ge x \,]$ với $x = 0, 1, 5, 9$.
2. Cho $f(x, y) = 1$ với $y < x$ và $f(x, y)$ không xác định với $y \ge x$. $\mu y \, [\, f(x, y) = 0 \,]$ xác định ở đâu?
3. Vì sao căn bậc hai nguyên không cần một phép tìm kiếm không bị chặn?
:::
