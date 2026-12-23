---
title: "Sự tương đương của các mô hình"
source: content/F5-computability/04-partial-recursive/05-murec-equivalence.md
source_hash: "8a7befa5"
translator: agent
reviewed_by: ""
---

Giờ ta có ba định nghĩa của một hàm tính được: bằng các chương trình thanh ghi (@def:rgm-computable), bằng các máy Turing (@def:turm-computable) và bằng các hạng thức đệ quy (@def:murec-partial-recursive). Chúng được xây dựng theo những cách khác nhau, với những thành phần cơ bản khác nhau, và chúng trùng nhau.

::: theorem thm:murec-equivalence (Sự tương đương của các mô hình) {lean="none: chứng minh cần dạng chuẩn và các chương trình cho các hàm đệ quy bộ phận, mà thư viện này chưa phát biểu"}
Với một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ với $k \ge 1$, các điều sau là tương đương:

1. $f$ tính được bằng một chương trình thanh ghi;
2. $f$ tính được bằng máy Turing;
3. $f$ là đệ quy bộ phận.

Hơn nữa, $f$ là đệ quy toàn phần khi và chỉ khi nó toàn phần và tính được.
:::

::: proof
1 và 2 tương đương theo @thm:turm-equivalence. 3 kéo theo 1 theo @thm:murec-recursive-computable, và 1 kéo theo 3 theo @thm:murec-normal-form. Câu cuối suy ra từ đó, vì một hàm đệ quy toàn phần là một hàm đệ quy bộ phận toàn phần.
:::

Mỗi mũi tên của @fig:murec-opening là một trình biên dịch: nó biến một mô tả trong một mô hình thành một mô tả trong một mô hình khác, với cùng một hàm. Các trình biên dịch của Chương 2 và của @sec:murec-to-machines là các chương trình mà ta chạy được, như các gói `tm` và `mu` làm. Mũi tên từ các chương trình thanh ghi tới các hạng thức đệ quy cũng là một trình biên dịch: hạng thức $U(\mu s \, [\, T_k(e, x, s) \,])$ được viết ra từ $e$, với $T_k$ và $U$ cố định một lần cho mọi chương trình.

Vì ba lớp này trùng nhau, tập sách dùng các từ *tính được*, *đệ quy bộ phận* và *tính được bằng máy Turing* cho cùng các hàm bộ phận, và chọn mô hình làm cho lập luận ngắn nhất. Một hàm tính được toàn phần cũng chính là một hàm đệ quy toàn phần. Một tập là *quyết định được* khi hàm chỉ thị của nó tính được (@def:rgm-decidable), điều này cũng chính là *đệ quy* theo nghĩa của @def:murec-total-recursive.

## Xâu, số nguyên và danh sách

Các mô hình tính trên các số, và các mã của Chương 1 đưa các phép tính tới các đối tượng hữu hạn khác. Một hàm trên các xâu, trên các số nguyên hay trên các danh sách là tính được khi hàm mà nó cảm sinh trên các mã là tính được. Với các số nguyên ta dùng mã $\zeta(n) = 2n$ với $n \ge 0$ và $\zeta(n) = -2n - 1$ với $n < 0$, mã liệt kê $0, -1, 1, -2, 2, \dots$ thành $0, 1, 2, 3, 4, \dots$. Các danh sách số tự nhiên có các mã của @thm:rgm-sequence-coding, và các xâu trên $\{1, \dots, b\}$ có các mã $\operatorname{str}_b$ của @prop:rgm-strings.

::: proposition prop:murec-strings (Tính toán trên các mã) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các hàm sau của các mã là đệ quy nguyên thủy.

1. Với các xâu trên $\{1, \dots, b\}$: chữ cái cuối, phần còn lại khi bỏ chữ cái cuối, việc thêm một chữ cái vào cuối, độ dài và phép nối.
2. Các phép chuyển giữa hai mã của một xâu: từ $\operatorname{str}_b(w)$ sang $\operatorname{code}(w)$, mã của $w$ như một dãy các chữ cái, và chiều ngược lại.
3. Với các số nguyên: dấu, giá trị tuyệt đối, phép cộng, phép trừ và phép nhân, trên các mã $\zeta$.
4. Với các danh sách: độ dài, phần tử thứ $i$, việc thêm một phần tử vào đầu, phép nối và phép đảo ngược.
:::

::: proof
1. Phần 2 của @prop:rgm-strings cho $\operatorname{last}(z) = \operatorname{rem}(z \mathbin{\dot -} 1, b) + 1$, $\operatorname{rest}(z) = \operatorname{quot}(z \mathbin{\dot -} \operatorname{last}(z), b)$ và ánh xạ $z \mapsto bz + c$, tất cả đều đệ quy nguyên thủy với $z > 0$, và được đặt bằng $0$ tại $z = 0$ theo trường hợp. Cho $\operatorname{rest}^{(n)}$ là $\operatorname{rest}$ được áp dụng $n$ lần, một phép đệ quy nguyên thủy theo $n$. Vì $\operatorname{rest}(z) < z$ với $z > 0$, độ dài là $|z| = \mu n \le z \, [\, \operatorname{rest}^{(n)}(z) = 0 \,]$. Phép nối là $(u, v) \mapsto u \cdot b^{|v|} + v$.
2. Từ $\operatorname{str}_b$ sang $\operatorname{code}$: cho $S(z, 0) = 0$ và $S(z, n + 1) = \operatorname{cons}(\operatorname{last}(\operatorname{rest}^{(n)}(z)), S(z, n))$. Khi đó $S(z, n)$ là mã của $n$ chữ cái cuối, theo thứ tự, và phép chuyển là $S(z, |z|)$. Chiều ngược lại: cho $V(w, 0) = 0$ và $V(w, n + 1) = b \, V(w, n) + \operatorname{entry}(w, n + 1)$; khi đó $V(w, \operatorname{lh}(w))$ là mã $\operatorname{str}_b$ của các chữ cái của $w$.
3. Dấu của số nguyên có mã $z$ là tính chẵn lẻ của $z$, và giá trị tuyệt đối của nó là $\operatorname{quot}(z + \operatorname{rem}(z, 2), 2)$. Mỗi phép toán là một định nghĩa theo trường hợp của hai dấu, với $+$, $\mathbin{\dot -}$ và $\cdot$ trên các giá trị tuyệt đối, và một phép mã hóa bằng $\zeta$ ở cuối. Chẳng hạn tổng của hai số nguyên trái dấu có giá trị tuyệt đối $|a - b|$, tức là $(a \mathbin{\dot -} b) + (b \mathbin{\dot -} a)$.
4. Độ dài, các phần tử và $\operatorname{cons}$ là đệ quy nguyên thủy theo @prop:prec-coding. Phép nối của các danh sách $u$ và $v$ là $C(u, v, \operatorname{lh}(u))$ với $C(u, v, 0) = v$ và $C(u, v, n + 1) = \operatorname{cons}(\operatorname{entry}(u, \operatorname{lh}(u) \mathbin{\dot -} n), C(u, v, n))$, hàm đặt các phần tử của $u$ vào trước $v$ từ phần tử cuối tới phần tử đầu. Phép đảo ngược của $u$ là $R(u, \operatorname{lh}(u))$ với $R(u, 0) = 0$ và $R(u, n + 1) = \operatorname{cons}(\operatorname{entry}(u, n + 1), R(u, n))$.
:::

Phần 2 là lý do vì sao việc chọn mã không quan trọng. Một hàm trên các xâu là tính được với một mã khi và chỉ khi nó tính được với mã kia, vì hai mã khác nhau bởi các phép chuyển đệ quy nguyên thủy ở cả hai phía. Cùng lập luận đó đúng cho hai mã bất kỳ tính được từ nhau. Một máy Turing tính trực tiếp trên các từ. Nó cho cùng các hàm trên các xâu như việc tính trên các mã. Điều này suy ra từ @thm:turm-equivalence và từ các máy Turing biến một từ thành chữ số đơn phân của mã của nó và ngược lại. Các máy như vậy có thể được xây dựng bằng các phương pháp của Chương 2, và tập sách không dùng sự kiện này.

::: check chk:murec-equivalence
1. Tính $\zeta(-3)$, $\zeta(3)$, và số nguyên có mã $8$.
2. Với $z = \operatorname{str}_2(121) = 9$, tính $|z|$, $S(z, 1)$, $S(z, 2)$ và $S(z, |z|)$ dưới dạng mã của các dãy chữ cái.
3. Mũi tên nào của @fig:murec-opening cho thấy hàm Ackermann-Péter tính được bằng máy Turing?
:::
