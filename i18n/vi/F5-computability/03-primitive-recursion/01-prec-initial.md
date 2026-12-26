---
title: "Các hàm ban đầu và phép hợp"
source: content/F5-computability/03-primitive-recursion/01-prec-initial.md
source_hash: "d8fc3f01"
translator: agent
reviewed_by: ""
---

Một chương trình thanh ghi là một danh sách các lệnh, và ý nghĩa của nó là một lần chạy. Có một cách khác để mô tả một thuật toán: đưa ra vài hàm tính được chỉ bằng một cái nhìn, và vài quy tắc xây dựng hàm mới từ hàm cũ. Mỗi quy tắc biến một thuật toán cho các hàm cũ thành một thuật toán cho hàm mới. Một hàm thuộc lớp này khi một danh sách hữu hạn các lần áp dụng quy tắc tạo ra nó. Một danh sách như vậy cũng là một chương trình, nhưng nó là một định nghĩa chứ không phải một cái máy. Nó không có thanh ghi, không có trạng thái và không có thời gian.

Trong chương này mọi hàm đều toàn phần, với các đối số và giá trị trong $\mathbb{N}$, và có ít nhất một đối số. Ta viết $x$ cho một bộ $(x_1, \dots, x_k)$ các đối số, và $\max x$ cho số lớn nhất trong $x_1, \dots, x_k$.

::: definition def:prec-initial (Các hàm ban đầu và phép hợp)
**Các hàm ban đầu** là:

1. hàm không $\operatorname{zero} \colon \mathbb{N} \to \mathbb{N}$, với $\operatorname{zero}(x) = 0$;
2. hàm kế tiếp $\operatorname{succ} \colon \mathbb{N} \to \mathbb{N}$, với $\operatorname{succ}(x) = x + 1$;
3. với $1 \le i \le k$, phép chiếu $\operatorname{proj}^k_i \colon \mathbb{N}^k \to \mathbb{N}$, với $\operatorname{proj}^k_i(x_1, \dots, x_k) = x_i$.

Cho $l, k \ge 1$, cho $g \colon \mathbb{N}^l \to \mathbb{N}$, và cho $f_1, \dots, f_l \colon \mathbb{N}^k \to \mathbb{N}$. [[composition|Hàm hợp]] $g \circ (f_1, \dots, f_l)$ là hàm $h \colon \mathbb{N}^k \to \mathbb{N}$ với
$$ h(x) = g(f_1(x), \dots, f_l(x)). $$
:::

::: lean def:prec-initial
:::

Với $l = 1$ đây là hàm hợp $g \circ f_1$ của F1. Mỗi hàm ban đầu được tính bởi một chương trình thanh ghi vài dòng, và @prop:rgm-macro hợp các chương trình. Vậy mọi hàm được xây dựng từ các hàm ban đầu bằng phép hợp đều tính được.

## Phép hợp làm được gì

Các phép chiếu trông như không làm gì, nhưng cùng với phép hợp chúng di chuyển các đối số. Cho $g \colon \mathbb{N}^2 \to \mathbb{N}$. Khi đó
$$ \begin{gathered} g \circ (\operatorname{proj}^2_2, \operatorname{proj}^2_1)(x, y) = g(y, x), \quad g \circ (\operatorname{proj}^1_1, \operatorname{proj}^1_1)(x) = g(x, x), \\ g \circ (\operatorname{proj}^3_1, \operatorname{proj}^3_3)(x, y, z) = g(x, z). \end{gathered} $$
Vậy ta có thể đổi chỗ các đối số, lặp lại một đối số, và thêm các đối số mà hàm bỏ qua. Từ nay ta làm điều này mà không viết các phép chiếu, và viết chẳng hạn $h(x, y, z) = g(x, z)$.

Các hằng đến từ hàm không và hàm kế tiếp. Hàm hằng $c$ có $k$ đối số là
$$ \underbrace{\operatorname{succ} \circ \cdots \circ \operatorname{succ}}_{c} \circ \operatorname{zero} \circ \operatorname{proj}^k_1 . $$
Ta cũng viết nó là $c$.

Riêng phép hợp thì không đi được xa. Mọi hàm được xây dựng từ các hàm ban đầu bằng phép hợp là một hằng $c$ hoặc có dạng $x_i + c$. Chứng minh là bằng quy nạp theo cách xây dựng: các hàm ban đầu có các dạng này, và đặt các hàm như vậy vào một hàm như vậy lại cho một hàm như vậy. Phép cộng $x + y$ không có dạng nào trong hai dạng đó. Quy tắc thứ hai, trong @sec:prec-recursion, là một vòng lặp.

## Các hạng thức

Một hàm của lớp có thể được xây dựng theo nhiều cách, và thuật toán là cách xây dựng, không phải hàm. Vậy ta đặt tên cho các cách. Một *hạng thức* là một cây hữu hạn: một lá là $\operatorname{zero}$, $\operatorname{succ}$ hoặc một phép chiếu $\operatorname{proj}^k_i$, và một nút trong áp dụng một quy tắc cho các nút con của nó. Mỗi hạng thức có một số ngôi, là số đối số của hàm mà nó biểu thị, và một nút chỉ đúng dạng khi số ngôi của các nút con khớp với quy tắc. Với phép hợp, các nút con $g, f_1, \dots, f_l$ phải có số ngôi $l, k, \dots, k$.

Gói Go lưu một hạng thức dưới dạng một struct gồm một loại và một danh sách các nút con, được xây dựng bởi các hàm `Zero`, `Succ`, `Proj`, `Comp`, `Rec` và `Rec0`. Phương thức `Arity` trả về $-1$ khi một hạng thức không đúng dạng. Các hạng thức là các danh sách hữu hạn ký hiệu, nên chúng có thể được đánh số, như các chương trình của Chương 1 đã được đánh số trong @prop:rgm-numbering. @sec:prec-diagonal dùng phép đánh số này.

::: check chk:prec-initial
1. Viết hàm $(x, y, z) \mapsto y$ và hằng $2$ có hai đối số dưới dạng hàm hợp của các hàm ban đầu.
2. Cho $h = \operatorname{succ} \circ (\operatorname{succ} \circ \operatorname{proj}^2_2)$. $h(5, 7)$ bằng bao nhiêu?
3. Vì sao $(x, y) \mapsto x + y$ không được xây dựng từ các hàm ban đầu chỉ bằng phép hợp?
:::
