---
title: "Một lập luận đường chéo"
source: content/F5-computability/03-primitive-recursion/07-prec-diagonal.md
source_hash: "b86c5528"
translator: agent
reviewed_by: ""
---

Hàm Ackermann-Péter thoát khỏi các hàm đệ quy nguyên thủy nhờ sự tăng trưởng. Có một lối ra thứ hai, không cần bất đẳng thức nào: đánh số các hạng thức, và thay đổi đường chéo. Lập luận này ngắn, và nó trở lại trong mọi chương sau của tập sách.

## Đánh số các hạng thức

Một hạng thức là một cây hữu hạn, nên nó có thể được mã hóa bởi một số bằng các mã của dãy của @prop:prec-coding. Cho $[t]$ là mã của hạng thức $t$:

- $[\operatorname{zero}] = \operatorname{code}(0)$ và $[\operatorname{succ}] = \operatorname{code}(1)$;
- $[\operatorname{proj}^k_i] = \operatorname{code}(2, k, i)$;
- $[g \circ (f_1, \dots, f_l)] = \operatorname{code}(3, [g], [f_1], \dots, [f_l])$;
- $[\operatorname{Rec}(f, g)] = \operatorname{code}(4, [f], [g])$ và $[\operatorname{Rec}(a, g)] = \operatorname{code}(5, a, [g])$.

Các hạng thức khác nhau nhận các mã khác nhau, vì một mã xác định các phần tử của nó. Không phải mọi số đều là mã của một hạng thức: $0$ mã hóa dãy rỗng, $\operatorname{code}(2, 1, 3)$ sẽ là một phép chiếu $\operatorname{proj}^1_3$ không tồn tại, và $\operatorname{code}(4, [\operatorname{zero}], [\operatorname{zero}])$ có một bước với số ngôi sai. Việc một số $e$ có mã hóa một hạng thức hay không, và số ngôi của hạng thức đó, có thể được quyết định bằng cách giải mã $e$ và kiểm tra các phần của nó, như hàm Go `Decode` làm. Mỗi phần tử của một mã nhỏ hơn mã đó, nên phép kiểm tra chỉ gọi chính nó trên các số nhỏ hơn và kết thúc. Các mã đầu tiên của các hạng thức có số ngôi $1$ là
$$ [\operatorname{zero}] = 1, \quad [\operatorname{succ}] = 2, \quad [\operatorname{proj}^1_1] = 76, \quad [\operatorname{zero} \circ \operatorname{zero}] = 88, $$
theo sau là $150$, $297$ và $462$ cho $\operatorname{succ} \circ \operatorname{zero}$, $\operatorname{zero} \circ \operatorname{succ}$ và $\operatorname{succ} \circ \operatorname{succ}$. Mã thứ tám là của $\operatorname{proj}^1_1 \circ \operatorname{zero}$, bằng $4\,769\,413$. Các mã tăng nhanh theo độ sâu của một hạng thức: hạng thức $\operatorname{add}$ của @prop:prec-arithmetic có một mã gồm $196$ chữ số.

Cho $f_0, f_1, f_2, \dots$ là các hạng thức có số ngôi $1$ theo thứ tự các mã của chúng, và cũng viết $f_e$ cho hàm của hạng thức đó. Mọi hàm đệ quy nguyên thủy một biến là $f_e$ với một $e$ nào đó, thực ra với vô hạn $e$. Nó có một hạng thức $t$ có số ngôi $1$ theo @def:prec-primitive-recursive, và $\operatorname{proj}^1_1 \circ t$, $\operatorname{proj}^1_1 \circ (\operatorname{proj}^1_1 \circ t)$, $\dots$ là các hạng thức khác cho cùng một hàm.

::: theorem thm:prec-diagonal (Hàm đường chéo) {lean="none: phát biểu dùng một cách đánh số các định nghĩa đệ quy nguyên thủy, mà Mathlib không có"}
Hàm $d(e) = f_e(e) + 1$ là toàn phần và tính được, và nó không là đệ quy nguyên thủy.
:::

::: proof
*Không là đệ quy nguyên thủy.* Nếu $d$ là đệ quy nguyên thủy, thì $d = f_e$ với một $e$ nào đó. Tại đối số $e$ điều này cho $f_e(e) + 1 = d(e) = f_e(e)$, một điều sai.

*Toàn phần và tính được.* Để tính $d(e)$, trước hết tìm mã của $f_e$: lần lượt giải mã $c = 0, 1, 2, \dots$ và đếm các số mã hóa hạng thức có số ngôi $1$, cho tới khi số đếm đạt $e + 1$. Phép tìm kiếm kết thúc, vì $\operatorname{succ}, \operatorname{succ} \circ \operatorname{succ}, \dots$ là vô hạn hạng thức có số ngôi $1$. Rồi tính giá trị của hạng thức tại $e$ bằng @alg:prec-eval, và cộng $1$. Mỗi bước đều tính được: việc giải mã dùng các hàm của @prop:prec-coding, và việc tính giá trị của một hạng thức đã mã hóa tại một danh sách đối số đã mã hóa là một phép đệ quy trên các hạng thức con. Như trong chứng minh của @prop:prec-ackermann-computable, một chương trình macro có thể chạy phép đệ quy này với một ngăn xếp các tác vụ đang chờ, giữ trong một thanh ghi dưới dạng một mã. Mỗi tác vụ là một mã của một hạng thức con cùng với các đối số của nó, và việc tính giá trị kết thúc vì mỗi hạng thức là một cây hữu hạn và mỗi phép đệ quy đếm $y$ tăng tới một cận cố định. Vậy $d$ tính được, và nó xác định tại mọi $e$.
:::

@fig:prec-diagonal cho thấy bảy hàng đầu tiên. Các giá trị trong mỗi hàng là các giá trị của một hàm trong danh sách, và $d$ khác hàng $e$ tại cột $e$.

::: figure fig:prec-diagonal {fig=f5-prec-diagonal width=1.0}
Bảng $f_e(x)$ cho bảy hạng thức đầu tiên có số ngôi $1$ theo thứ tự các mã của chúng, và $x = 0, \dots, 6$. Các ô đường chéo được tô màu, với các giá trị $0, 2, 2, 0, 1, 0, 8$. Hàng cuối là $d(x) = f_x(x) + 1$, tức là $1, 3, 3, 1, 2, 1, 9$, và nó khác mỗi hàng $e$ tại cột $e$. Bảng đầy đủ có một hàng cho mọi hàm đệ quy nguyên thủy một biến, và $d$ không nằm trong hàng nào.
:::

Phép kiểm thử `TestDiagonal` của gói Go giải mã các số theo thứ tự, kiểm tra rằng $d(e) \ne f_e(e)$ và ghi lại các giá trị với $x \le 3$; chương trình vẽ hình tính các cột $x = 4, 5, 6$.

## Lập luận cho thấy điều gì

Chứng minh đã dùng hai điều về danh sách $f_0, f_1, \dots$: mỗi $f_e$ là toàn phần, và hàm $(e, x) \mapsto f_e(x)$ tính được. Mọi danh sách có hai tính chất này có thể được chéo hóa theo cùng cách. Vậy:

1. *Không danh sách tính được nào gồm các hàm toàn phần chứa mọi hàm toàn phần tính được.* Nếu $(e, x) \mapsto g_e(x)$ là toàn phần và tính được, thì $x \mapsto g_x(x) + 1$ là toàn phần và tính được và khác mọi $g_e$.
2. *Bộ tính giá trị không là đệ quy nguyên thủy.* Hàm $E(e, x) = f_e(x)$ là toàn phần và tính được. Nếu nó là đệ quy nguyên thủy, thì $d(x) = \operatorname{succ}(E(x, x))$ cũng vậy.

Điểm 2 là một chứng minh thứ hai rằng các hàm đệ quy nguyên thủy không phải là tất cả các hàm toàn phần tính được. Chứng minh bằng @thm:prec-ackermann-not-pr nói nhiều hơn về vị trí của khoảng trống: đó là vấn đề tăng trưởng, và một phép đệ quy lồng duy nhất lấp nó cho $A$. Điểm 1 nói rằng không việc lấp khoảng trống nào sẽ hoàn thành công việc. Thêm $A$ vào các hàm ban đầu, và lập luận đường chéo áp dụng cho lớp lớn hơn. Thêm một danh sách tính được bất kỳ gồm các hàm toàn phần, và nó lại áp dụng.

Lối ra là từ bỏ tính toàn phần. Các chương trình thanh ghi có thể được liệt kê theo các mã của chúng, và một chương trình vạn năng có thể chạy chương trình thứ $e$ trên $x$. Với danh sách đó, lập luận đường chéo không cho mâu thuẫn. Chương trình mà trên đầu vào $x$ chạy chương trình thứ $x$ trên $x$ rồi cộng $1$ cũng nằm trong danh sách, chẳng hạn với số thứ tự $e$. Trên đầu vào $e$ nó chạy chính nó trên $e$, và lối ra duy nhất là nó chạy mãi mãi: khi đó không vế nào của đẳng thức xác định, và không có gì để so sánh. Chương 4 thêm một phép tìm kiếm không bị chặn $\mu$ vào các quy tắc, và các hàm mà nó cho là hàm bộ phận. Chương 6 chứng tỏ rằng việc một chương trình có dừng hay không là không quyết định được, và đó là cái giá để danh sách đầy đủ.

::: check chk:prec-diagonal
1. Kiểm tra rằng $[\operatorname{proj}^1_1] = \operatorname{code}(2, 1, 1) = 76$, với $\operatorname{cons}(a, z) = 1 + \pi(a, z)$ và @eq:rgm-pairing.
2. Tính $d(7)$, với $f_7 = \operatorname{proj}^1_1 \circ \operatorname{zero}$.
3. Hàm $A(n, n)$ là toàn phần và tính được. Tại sao lập luận của @thm:prec-diagonal không chứng tỏ rằng nó khác mọi hàm toàn phần tính được?
:::
