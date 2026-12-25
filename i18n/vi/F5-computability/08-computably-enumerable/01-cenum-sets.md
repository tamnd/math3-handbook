---
title: Tập đếm được một cách hiệu quả
source: content/F5-computability/08-computably-enumerable/01-cenum-sets.md
source_hash: "9028f954"
translator: agent
reviewed_by: ""
---

Một chương trình dừng trên các phần tử của một tập và chạy mãi trên các số khác sẽ xác nhận mỗi phần tử trong thời gian hữu hạn. Chạy đan xen biến một chương trình như vậy thành một danh sách (@prop:halt-dovetail). Mục này lấy miền xác định của các chương trình làm định nghĩa và chứng tỏ rằng các định nghĩa tự nhiên khác cho cùng các tập đó.

::: definition def:cenum-ce (Tập đếm được một cách hiệu quả)
Một tập $A \subseteq \mathbb{N}$ là một **tập đếm được một cách hiệu quả**, hay tập c.e., nếu $A = W_e$ với một $e$ nào đó, tức là nếu $A$ là miền xác định của một hàm bộ phận tính được một biến. Một tập $A \subseteq \mathbb{N}^k$ là c.e. nếu nó là miền xác định của một hàm bộ phận tính được $k$ biến.
:::

::: lean def:cenum-ce
:::

Các sách cũ nói đếm được đệ quy, hay r.e. F2 dùng từ *tập liệt kê được* cho một tập mà một chương trình có thể liệt kê, và @thm:cenum-equivalent-forms chứng tỏ rằng đây là cùng một khái niệm. Theo định nghĩa, $W_0, W_1, W_2, \dots$ là một danh sách mọi tập c.e., mỗi tập xuất hiện nhiều lần. Một chương trình $P_e$ với $W_e = A$ trả lời “có” trên các phần tử của $A$ và không trả lời gì trên các số khác.

Mọi tập quyết định được đều là c.e. Nếu một chương trình tính hàm chỉ thị $\chi_A$, hãy sửa nó để nó lặp mãi khi câu trả lời là $0$. Chương trình mới dừng đúng trên $A$. Mathlib gọi một vị từ c.e. là `REPred`.

::: theorem thm:cenum-equivalent-forms (Bốn dạng của định nghĩa)
Với một tập $A \subseteq \mathbb{N}$, các điều sau là tương đương.

1. $A$ là miền xác định của một hàm bộ phận tính được.
2. $A$ là tập giá trị của một hàm bộ phận tính được.
3. $A = \emptyset$, hoặc $A$ là tập giá trị của một hàm toàn phần tính được.
4. $A = \{ x : \exists y \, R(x, y) \}$ với một quan hệ quyết định được $R \subseteq \mathbb{N}^2$.
:::

::: lean thm:cenum-equivalent-forms
:::

Dạng 3 là một cỗ máy in: một chương trình lần lượt in $f(0), f(1), f(2), \dots$ in ra đúng các phần tử của $A$. Nó có thể in chúng theo thứ tự bất kỳ và nhiều lần. Dạng 4 nói rằng mỗi phần tử có một bằng chứng $y$ mà một chương trình có thể kiểm tra.

::: proof
Ta chứng minh $1 \Rightarrow 4 \Rightarrow 3 \Rightarrow 2 \Rightarrow 1$, theo hình vuông của @fig:cenum-forms.

($1 \Rightarrow 4$) Cho $A = W_e$. Theo @exr:murec-graph, $x \in W_e$ khi và chỉ khi $\exists s \, T(e, x, s)$, và vị từ $T$ của Kleene là đệ quy nguyên thủy (@thm:murec-normal-form). Lấy $R(x, s) = T(e, x, s)$.

($4 \Rightarrow 3$) Cho $A \ne \emptyset$ và cố định $a \in A$. Định nghĩa
$$ f(z) = \begin{cases} \pi_1(z) & \text{if } R(\pi_1(z), \pi_2(z)), \\ a & \text{otherwise.} \end{cases} $$
Khi đó $f$ toàn phần và tính được, và mỗi giá trị của nó thuộc $A$. Nếu $x \in A$ với bằng chứng $y$, thì $f(\pi(x, y)) = x$. Vậy $A$ là tập giá trị của $f$.

($3 \Rightarrow 2$) Một hàm toàn phần là một hàm bộ phận, và $\emptyset$ là tập giá trị của hàm không xác định ở đâu cả.

($2 \Rightarrow 1$) Cho $A$ là tập giá trị của $\varphi_e$. Trên đầu vào $x$, một chương trình chạy qua $z = 0, 1, 2, \dots$ và viết $z = \pi(u, t)$. Nó chạy $P_e$ trên $u$ trong $t$ bước, và dừng nếu lần chạy đó dừng với đầu ra $x$. Nó dừng khi và chỉ khi $\varphi_e(u) = x$ với một $u$ nào đó, nên miền xác định của nó là $A$.
:::

::: figure fig:cenum-forms {fig=f5-cenum-forms width=0.9}
Bốn dạng của một tập c.e., và các chứng minh của @thm:cenum-equivalent-forms giữa chúng. Mỗi mũi tên ghi tên cách dựng biến một mô tả theo dạng này thành một mô tả theo dạng tiếp theo.
:::

Chứng minh của $2 \Rightarrow 1$ chạy đan xen trên các cặp $(u, t)$, như Chương 6 đã làm. Thứ tự của danh sách bị mất trên đường đi. Trong @fig:cenum-opening, chương trình $P_{10}$ dừng ngay trên $10$, nên $10$ đến trước $9$. Một chương trình in ra một tập vô hạn theo thứ tự tăng dần sẽ quyết định được tập đó (@exr:cenum-squares), nên $K$ không có danh sách như vậy.

Các tập c.e. đóng với phép và, phép hoặc, $\exists$ và $\forall$ bị chặn, nhưng không đóng với phép phủ định hay $\forall$ không bị chặn.

::: proposition prop:cenum-union (Tính đóng với hợp, giao và nghịch ảnh)
Nếu $A$ và $B$ là c.e., thì $A \cup B$ và $A \cap B$ cũng vậy. Nếu $f$ toàn phần và tính được và $B$ là c.e., thì $f^{-1}(B)$ là c.e. Nói riêng, nếu $A \le_m B$ và $B$ là c.e., thì $A$ là c.e.
:::

::: proof
Cho $A = W_a$ và $B = W_b$. Với $A \cap B$, chạy $P_a$ trên $x$ rồi chạy $P_b$ trên $x$. Với $A \cup B$, chạy $P_a$ và $P_b$ trên $x$ luân phiên, mỗi lần một bước, và dừng ngay khi một trong hai lần chạy dừng. Với $f^{-1}(B)$, tính $f(x)$ và chạy $P_b$ trên nó. Một phép quy dẫn là một hàm $f$ như vậy (@def:rice-many-one).
:::

::: lean prop:cenum-union
:::

::: proposition prop:cenum-projection (Phép chiếu)
Nếu $R \subseteq \mathbb{N}^2$ là c.e., thì $\{ x : \exists y \, R(x, y) \}$ là c.e.
:::

::: proof
Chứng minh của $1 \Rightarrow 4$ dùng được cho các tập cặp, nên $R(x, y) \iff \exists s \, Q(x, y, s)$ với một $Q$ quyết định được. Khi đó $\exists y \, R(x, y) \iff \exists z \, Q(x, \pi_1(z), \pi_2(z))$, và quan hệ $Q(x, \pi_1(z), \pi_2(z))$ giữa $x$ và $z$ là quyết định được. Áp dụng dạng 4.
:::

::: lean prop:cenum-projection
:::

Một phép tìm kiếm trên một bằng chứng giữ cho tập là c.e., còn một phép tìm kiếm trên mọi $y$ để tìm một phản ví dụ thì không, như @sec:cenum-rice-shapiro chứng tỏ. Theo @exr:murec-graph, miền xác định và đồ thị của một hàm bộ phận tính được là c.e. Ngược lại, một hàm có đồ thị c.e. là tính được (@exr:cenum-graph).

::: check chk:cenum-sets
1. Tập các $e$ sao cho $P_e$ có một lệnh $\mathrm{halt}$ có là c.e. không?
2. Cho một hàm toàn phần tính được có tập giá trị là $K$.
3. Vì sao chứng minh của $4 \Rightarrow 3$ cần một phần tử $a \in A$?
:::
