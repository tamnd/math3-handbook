---
title: "Đệ quy theo toàn bộ giá trị trước"
source: content/F5-computability/03-primitive-recursion/05-prec-course-of-values.md
source_hash: "78263ce2"
translator: agent
reviewed_by: ""
---

Lược đồ @eq:prec-schema cho $h(x, y + 1)$ từ một giá trị duy nhất $h(x, y)$. Nhiều phép đệ quy nhìn xa hơn về phía trước. Các số Fibonacci dùng hai giá trị trước đó, và các số Catalan của D1 dùng tất cả các giá trị trước đó. Mục này chứng tỏ rằng những phép đệ quy như vậy vẫn nằm trong lớp: các mã của Chương 1 gói nhiều giá trị vào một số, và một phép đệ quy nguyên thủy mang gói đó đi.

## Nhiều hàm cùng lúc

Nhiều hàm có thể được định nghĩa cùng nhau, mỗi bước dùng các giá trị cuối cùng của tất cả các hàm đó. Cho $f_1, \dots, f_n \colon \mathbb{N}^k \to \mathbb{N}$ và $g_1, \dots, g_n \colon \mathbb{N}^{k + 1 + n} \to \mathbb{N}$ là đệ quy nguyên thủy, và cho
$$ h_j(x, 0) = f_j(x), \qquad h_j(x, y + 1) = g_j\bigl(x, y, h_1(x, y), \dots, h_n(x, y)\bigr) \quad (1 \le j \le n). $$
Khi đó mỗi $h_j$ là đệ quy nguyên thủy. Thật vậy, $H(x, y) = \operatorname{code}(h_1(x, y), \dots, h_n(x, y))$ thỏa
$$ H(x, 0) = \operatorname{code}(f_1(x), \dots, f_n(x)), \qquad H(x, y + 1) = \operatorname{code}\bigl(g_1(x, y, e_1, \dots, e_n), \dots, g_n(x, y, e_1, \dots, e_n)\bigr), $$
với $e_i = \operatorname{entry}(H(x, y), i)$. Đây là một phép đệ quy nguyên thủy theo @prop:prec-coding, và $h_j(x, y) = \operatorname{entry}(H(x, y), j)$. Chứng minh của @thm:prec-loop đã dùng cùng cách này cho các thanh ghi của một vòng lặp.

Các số Fibonacci $F_0 = 0$, $F_1 = 1$, $F_{y + 2} = F_{y + 1} + F_y$ có được theo cách này, dưới dạng cặp $a(y) = F_y$ và $b(y) = F_{y + 1}$:
$$ a(0) = 0, \quad b(0) = 1, \qquad a(y + 1) = b(y), \quad b(y + 1) = a(y) + b(y). $$
Vòng lặp giữ hai giá trị cuối, như một chương trình làm, và nó cần $y$ lượt, trong khi lời gọi đệ quy của F1 cho $F_y$ cần một số lời gọi tăng như $F_y$.

## Mọi giá trị trước đó

Với $h \colon \mathbb{N}^{k + 1} \to \mathbb{N}$, *lịch sử* của $h$ tại $(x, y)$ là mã của tất cả các giá trị trước đó của nó, giá trị mới nhất đứng đầu:
$$ \overline{h}(x, y) = \operatorname{code}\bigl(h(x, y - 1), h(x, y - 2), \dots, h(x, 0)\bigr), $$
với $\overline{h}(x, 0) = \operatorname{code}() = 0$. Khi đó $\operatorname{entry}(\overline{h}(x, y), i) = h(x, y - i)$ với $1 \le i \le y$. Một định nghĩa trong đó $h(x, y)$ được cho từ $x$, $y$ và $\overline{h}(x, y)$ là một định nghĩa bằng **đệ quy theo toàn bộ giá trị trước**. Theo quy nạp mạnh theo $y$, nó định nghĩa nhiều nhất một hàm, và chứng minh dưới đây chứng tỏ rằng nó định nghĩa một hàm.

::: proposition prop:prec-course-of-values (Đệ quy theo toàn bộ giá trị trước) {lean="none: chứng minh cần phép mã hóa dãy, mà thư viện này chưa phát biểu"}
Cho $g \colon \mathbb{N}^{k + 2} \to \mathbb{N}$ là đệ quy nguyên thủy, và cho $h \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ thỏa
$$ h(x, y) = g\bigl(x, y, \overline{h}(x, y)\bigr) $$ {#eq:prec-course-of-values}
với mọi $x$ và $y$. Khi đó $h$ là đệ quy nguyên thủy. Điều tương tự đúng khi không có $x$, với $g \colon \mathbb{N}^2 \to \mathbb{N}$ và $h \colon \mathbb{N} \to \mathbb{N}$.
:::

::: proof
Lịch sử lớn lên mỗi lần một giá trị, được đặt ở đầu:
$$ \overline{h}(x, 0) = 0, \qquad \overline{h}(x, y + 1) = \operatorname{cons}\bigl(h(x, y), \overline{h}(x, y)\bigr) = \operatorname{cons}\bigl(g(x, y, \overline{h}(x, y)), \overline{h}(x, y)\bigr). $$
Đẳng thức thứ hai đúng vì $\operatorname{code}(a_1, a_2, \dots, a_m) = \operatorname{cons}(a_1, \operatorname{code}(a_2, \dots, a_m))$. Vế phải là một hàm đệ quy nguyên thủy của $x$, $y$ và $\overline{h}(x, y)$, nên $\overline{h}$ được định nghĩa bằng đệ quy nguyên thủy và là đệ quy nguyên thủy. Khi đó $h(x, y) = g(x, y, \overline{h}(x, y))$ là một hàm hợp. Khi không có $x$, phép đệ quy là $\operatorname{Rec}(0, \cdot)$.
:::

Thứ tự với giá trị mới nhất đứng đầu làm cho bước chỉ là một $\operatorname{cons}$. Với giá trị cũ nhất đứng đầu, bước sẽ phải đặt giá trị mới ở cuối, việc đó cũng là đệ quy nguyên thủy nhưng cần một chứng minh dài hơn.

Ví dụ, các số Catalan $C_0 = 1$ và $C_{y} = \sum_{i < y} C_i \, C_{y - 1 - i}$ với $y \ge 1$ đếm các cây nhị phân có $y$ nút (D1, @def:catalan-number). Ở đây $C_i = \operatorname{entry}(\overline{C}(y), y - i)$ với $i < y$. Vậy bước là
$$ g(y, z) = \begin{cases} 1 & \text{nếu } y = 0, \\ \sum_{i < y} \operatorname{entry}(z, y - i) \cdot \operatorname{entry}(z, i + 1) & \text{nếu } y \ge 1, \end{cases} $$
vì $C_{y - 1 - i} = \operatorname{entry}(\overline{C}(y), i + 1)$. Nó là một tổng bị chặn và một định nghĩa theo trường hợp, nên $y \mapsto C_y$ là đệ quy nguyên thủy theo @prop:prec-course-of-values. Các giá trị là $1, 1, 2, 5, 14, 42, \dots$.

## Điều còn thiếu

Mỗi phép đệ quy của chương này cho tới đây đệ quy theo một đối số và chạy xuống tới $0$ trong một số bước biết trước. Một phép đệ quy theo hai đối số cùng lúc, trong đó giá trị tại $(m + 1, n + 1)$ gọi hàm tại một điểm mà đối số thứ hai của nó lại là một giá trị của hàm, thuộc một loại khác. Mục tiếp theo chứng tỏ rằng một phép đệ quy lồng như vậy có thể ra khỏi lớp.

::: check chk:prec-course-of-values
1. Viết $\overline{h}(3)$ cho các số Fibonacci $h(y) = F_y$, trước hết dưới dạng một danh sách rồi dưới dạng $\operatorname{cons}$ áp dụng ba lần vào $0$.
2. Định nghĩa $h(0) = 1$ và $h(y) = h(0) + h(1) + \dots + h(y - 1)$ với $y \ge 1$. Viết bước $g$ của @eq:prec-course-of-values và tính $h(4)$.
3. Tại sao $\operatorname{entry}(\overline{h}(x, y), i) = h(x, y - i)$ chỉ đúng với $1 \le i \le y$? Nó bằng bao nhiêu khi $i > y$?
:::
