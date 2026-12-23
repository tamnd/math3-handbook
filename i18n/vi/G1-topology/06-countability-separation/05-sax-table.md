---
title: Một bảng các không gian
source: content/G1-topology/06-countability-separation/05-sax-table.md
source_hash: "bb880b16"
translator: agent
reviewed_by: ""
---

Lynn Steen và Arthur Seebach đã gom 143 không gian vào một cuốn sách, mỗi không gian có một danh sách các tính chất nó có và không có [@steen1978]. Một bảng như vậy trả lời ngay những câu hỏi như “có một không gian chính quy khả li nào không chuẩn tắc không?”. @fig:sax-table là một bảng nhỏ kiểu này, với mười lăm không gian của tập sách và mười tính chất của các chương 5 và 6.

::: figure fig:sax-table {fig=g1-sax-table width=1.0}
Mười lăm không gian và mười tính chất: $T_0$, $T_1$, Hausdorff ($T_2$), chính quy (cq), chuẩn tắc (ct), đếm được thứ nhất (1C), đếm được thứ hai (2C), khả li (kl), Lindelöf (Lin) và compact (cpt). Một ô tô đầy nghĩa là không gian có tính chất đó, và một ô trống nghĩa là không có.
:::

Phần lớn các ô suy ra từ các kết quả của tập sách. Ta nêu lý do cho các hàng cần nhiều hơn một dòng.

- Các không gian $\mathbb{R}$, $\mathbb{Q}$ và khối lập phương Hilbert của @def:cpt-hilbert-cube là các không gian mêtric khả li. Vì vậy chúng có mọi tính chất của bảng trừ tính compact, mà chỉ khối lập phương Hilbert có (@prop:cpt-hilbert-cube).
- Một không gian rời rạc không đếm được là một không gian mêtric với mêtric bằng $1$ cho các điểm khác nhau. Nó không khả li, vì mỗi tập con là đóng.
- Tôpô đối hữu hạn trên $\mathbb{R}$ không thỏa tiên đề đếm được thứ nhất. Cho $B_1, B_2, \dots$ là các lân cận của $x$. Mỗi lân cận chỉ bỏ sót hữu hạn điểm, nên có một $y \ne x$ nằm trong tất cả chúng, và lân cận $\mathbb{R} \setminus \{ y \}$ không chứa $B_n$ nào. Mỗi tập vô hạn là trù mật, và mỗi tập con là compact.
- Tôpô đối đếm được trên $\mathbb{R}$ không thỏa tiên đề đếm được thứ nhất theo nhận xét sau @thm:sax-sequence-lemma. Nó là một không gian Lindelöf: một tập mở khác rỗng của một phủ bỏ sót đếm được điểm, và thêm đếm được tập nữa là phủ được các điểm đó. Nó không khả li, vì một tập đếm được là đóng. Nó không compact: nếu $x_1, x_2, \dots$ là các điểm khác nhau thì các tập mở $\mathbb{R} \setminus \{ x_n, x_{n+1}, \dots \}$ lớn dần theo $n$ và phủ $\mathbb{R}$, nhưng không có hữu hạn tập nào trong số đó phủ được.
- Đường thẳng có hai gốc thỏa tiên đề đếm được thứ hai: hai bản sao của một cơ sở đếm được của $\mathbb{R}$, mỗi bản cho một bản sao của đường thẳng, cho một cơ sở đếm được.
- Với $[0, \omega_1)$ và $[0, \omega_1]$, cho $\gamma < \omega_1$ là cận trên đúng của các số thứ tự đếm được nằm trong một tập đếm được. Tập mở $(\gamma, \omega_1)$ khác rỗng và không giao tập đếm được đó, nên không không gian nào trong hai không gian này khả li. @exr:sax-well-ordered-1c chứng minh rằng $[0, \omega_1)$ thỏa tiên đề đếm được thứ nhất còn $[0, \omega_1]$ thì không.
- Hình vuông có thứ tự của @ex:tsp-ordered-square có không đếm được tập mở rời nhau $\{ s \} \times (0, 1)$, nên nó không khả li. Nó compact: chứng minh của @exr:tcpt-omega-one-closed vẫn đúng với cận trên nhỏ nhất thay cho phần tử nhỏ nhất. Theo @thm:sax-compact-normal, nó chuẩn tắc.

::: example ex:sax-table-reading (Đọc bảng)
Một không gian khả li, chính quy và không chuẩn tắc phải không có tính chất Lindelöf, theo @thm:sax-lindelof-normal. Bảng có hai không gian như vậy, mặt phẳng Sorgenfrey và mặt phẳng Moore. Một không gian compact và không chuẩn tắc phải không phải là không gian Hausdorff, theo @thm:sax-compact-normal, như không gian Sierpiński và đường thẳng đối hữu hạn.
:::

Chương trình vẽ hình kiểm tra mỗi hàng với các phép kéo theo của @fig:sax-ladder trước khi vẽ bảng. Vì vậy không hàng nào của bảng có thể vi phạm một định lý của chương này. Bảng có những chỗ trống: không không gian nào của nó là không gian Hausdorff mà không chính quy. Không gian của @ex:sax-k-line lấp chỗ trống này, và @exr:sax-k-line-row yêu cầu bạn tìm hàng của nó.

::: check chk:sax-table
1. Những không gian nào của bảng thỏa tiên đề đếm được thứ nhất mà không thỏa tiên đề đếm được thứ hai?
2. Tìm trong bảng một không gian khả li có một tập con rời rạc đóng không đếm được. Nó có chuẩn tắc không?
3. Những không gian nào của bảng là không gian Hausdorff compact? Kiểm tra rằng chúng đều chuẩn tắc.
:::
