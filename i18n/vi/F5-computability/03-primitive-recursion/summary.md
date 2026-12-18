---
title: Tóm tắt
source: content/F5-computability/03-primitive-recursion/summary.md
source_hash: "12f29e6e"
translator: agent
reviewed_by: ""
---

- Các hàm ban đầu là $\operatorname{zero}$, $\operatorname{succ}$ và các phép chiếu $\operatorname{proj}^k_i$. Riêng phép hợp chỉ cho các hằng và các hàm $x_i + c$ (@def:prec-initial, @sec:prec-initial).
- Đệ quy nguyên thủy định nghĩa $h(x, 0) = f(x)$ và $h(x, y + 1) = g(x, y, h(x, y))$, một vòng lặp chạy $y$ lần (@def:prec-primitive-recursion, @eq:prec-schema, @fig:prec-schema). Các hàm đệ quy nguyên thủy là các hàm được biểu thị bởi một hạng thức xây dựng bằng phép hợp và phép đệ quy (@def:prec-primitive-recursive, @fig:prec-tree). Chúng bao gồm phép cộng, phép nhân, lũy thừa, giai thừa và phép trừ cắt cụt (@prop:prec-arithmetic), và chúng là toàn phần và tính được (@alg:prec-eval, @thm:prec-computable).
- Các vị từ đệ quy nguyên thủy đóng dưới các phép nối, các lượng từ bị chặn, định nghĩa theo trường hợp và cực tiểu hóa bị chặn (@def:prec-bounded-minimization, @thm:prec-closure, @fig:prec-bounded). Các số nguyên tố, $p_n$, các số mũ và các mã của dãy của Chương 1 là đệ quy nguyên thủy (@prop:prec-nth-prime, @prop:prec-coding).
- Các chương trình LOOP, trong đó số lượt của mỗi vòng lặp được cố định khi bắt đầu vòng lặp, tính đúng các hàm đệ quy nguyên thủy (@def:prec-loop-program, @alg:prec-loop, @thm:prec-loop, @fig:prec-loop). Độ sâu của các vòng lặp chặn sự tăng trưởng.
- Đệ quy đồng thời và đệ quy theo toàn bộ giá trị trước, dùng tất cả các giá trị trước đó, vẫn nằm trong lớp (@prop:prec-course-of-values).
- Hàm Ackermann-Péter $A$ được định nghĩa bằng một phép đệ quy lồng (@def:prec-ackermann). Các hàng của nó là $n + 1$, $n + 2$, $2n + 3$, $2^{n + 3} - 3$ và các tháp lũy thừa (@fig:prec-growth). Một chương trình với một ngăn xếp tính nó (@alg:prec-ackermann, @prop:prec-ackermann-computable, @fig:prec-ackermann-stack). Mọi hàm đệ quy nguyên thủy đều nằm dưới một hàng nào đó (@prop:prec-ackermann-monotone, @thm:prec-ackermann-dominates, @fig:prec-domination), nên $n \mapsto A(n, n)$ là toàn phần và tính được nhưng không là đệ quy nguyên thủy (@thm:prec-ackermann-not-pr).
- Đánh số các hạng thức và thay đổi đường chéo cho một hàm thứ hai như vậy (@thm:prec-diagonal, @fig:prec-diagonal). Không danh sách tính được nào gồm các hàm toàn phần chứa mọi hàm toàn phần tính được, và điều này dẫn tới các hàm bộ phận của Chương 4.

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{zero}$, $\operatorname{succ}$ | hàm không và hàm kế tiếp | @sec:prec-initial |
| $\operatorname{proj}^k_i$ | phép chiếu của $k$ đối số lên đối số thứ $i$ | @sec:prec-initial |
| $g \circ (f_1, \dots, f_l)$ | hàm hợp của $g$ với $f_1, \dots, f_l$ | @sec:prec-initial |
| $\operatorname{Rec}(f, g)$, $\operatorname{Rec}(a, g)$ | hàm cho bởi đệ quy nguyên thủy từ $f$ hoặc từ số $a$, với bước $g$ | @sec:prec-recursion |
| $x \mathbin{\dot -} y$ | phép trừ cắt cụt, bằng $x - y$ nếu $x \ge y$ và bằng $0$ trong trường hợp ngược lại | @sec:prec-recursion |
| $\operatorname{sg}$, $\overline{\operatorname{sg}}$ | hàm dấu, bằng $0$ tại $0$ và bằng $1$ tại mọi điểm khác, và $1 \mathbin{\dot -} \operatorname{sg}$ | @sec:prec-recursion |
| $\chi_P$ | hàm chỉ thị của một vị từ $P$ | @sec:prec-predicates |
| $\mu y \le z \, [P(x, y)]$ | số nhỏ nhất $y \le z$ với $P(x, y)$, hoặc $z + 1$ nếu không có | @sec:prec-predicates |
| $p_n$ | số nguyên tố thứ $n$, với $p_0 = 2$ | @sec:prec-predicates |
| $\operatorname{ex}(p, x)$ | số mũ của $p$ trong $x$ | @sec:prec-predicates |
| $\operatorname{cons}$, $\operatorname{hd}$, $\operatorname{tl}$ | việc đặt một số vào đầu một mã, và phần tử đầu tiên cùng phần còn lại | @sec:prec-predicates |
| $\overline{h}(x, y)$ | lịch sử, mã của $h(x, y - 1), \dots, h(x, 0)$ | @sec:prec-course-of-values |
| $A(m, n)$ | hàm Ackermann-Péter | @sec:prec-ackermann |
| $[t]$ | mã của hạng thức $t$ | @sec:prec-diagonal |
| $f_e$ | hạng thức thứ $e$ có số ngôi $1$ theo thứ tự các mã | @sec:prec-diagonal |
| $d(e)$ | hàm đường chéo $f_e(e) + 1$ | @sec:prec-diagonal |
