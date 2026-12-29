---
title: "Định lý phần bù của Crapo"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/06-mfl-crapo.md
source_hash: "19951ab2"
translator: agent
reviewed_by: ""
---

Định lý Weisner thu hẹp hệ thức truy hồi cho $\mu(\hat{0}, \hat{1})$, chỉ còn lại các phần tử $x$ với $x \vee a = \hat{1}$. Nếu ta dùng thêm cả dạng đối ngẫu, thì chỉ còn lại các phần bù của $a$. Nhắc lại từ @def:dml-complement rằng $x$ là một phần bù của $a$ khi $x \wedge a = \hat{0}$ và $x \vee a = \hat{1}$. Ta viết $\operatorname{comp}(a)$ cho tập các phần bù của $a$.

## Định lý

::: theorem thm:mfl-crapo (Định lý phần bù) {lean="none: Mathlib has `IsCompl` and `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn, và cho $a \in L$. Khi đó

$$ \mu(\hat{0}, \hat{1}) = \sum_{x, y \in \operatorname{comp}(a), \; x \le y} \mu(\hat{0}, x) \, \mu(y, \hat{1}) . $$ {#eq:mfl-crapo}
:::

Đây là **định lý phần bù của Crapo**. Cả $x$ lẫn $y$ đều chạy qua các phần bù của $a$, và các cặp với $x = y$ cũng được tính. Trước khi chứng minh, sau đây là kế hoạch của chứng minh trong bốn dòng.

1. Đẳng thức $\mu = \mu \zeta \mu$ viết $\mu(\hat{0}, \hat{1})$ thành một tổng trên mọi cặp $x \le y$.
2. Các cặp với $x \vee a \ne \hat{1}$ cho $0$, nhờ một tổng theo $y$.
3. Các cặp với $y \wedge a \ne \hat{0}$ cho $0$, nhờ @thm:mfl-weisner trong đoạn $[\hat{0}, y]$.
4. Trong các cặp còn lại, cả $x$ lẫn $y$ đều là phần bù của $a$.

::: proof
Bước 1. Trong đại số liên thuộc của $L$ ta có $\zeta \mu = \delta$ (@thm:mob-incidence-inverse), nên $\mu = \mu \zeta \mu$. Tại $(\hat{0}, \hat{1})$ điều này cho

$$ \mu(\hat{0}, \hat{1}) = \sum_{x \le y} \mu(\hat{0}, x) \, \mu(y, \hat{1}) , $$

trong đó tổng chạy qua mọi cặp $x \le y$ trong $L$.

Bước 2. Cố định $x$ với $x \vee a \ne \hat{1}$. Khi đó $x \ne \hat{1}$, và $\sum_{y \ge x} \mu(y, \hat{1}) = \delta(x, \hat{1}) = 0$. Vậy các $x$ này không đóng góp gì, và

$$ \mu(\hat{0}, \hat{1}) = \sum_{y \in L} \mu(y, \hat{1}) \, S(y), \quad S(y) = \sum_{x \le y, \; x \vee a = \hat{1}} \mu(\hat{0}, x) . $$

Bước 3. Cố định $y$ với $b = y \wedge a \ne \hat{0}$. Với $x \le y$, ta có $x \vee b \le y$, và $x \vee a = (x \vee b) \vee a$, vì $b \le a$. Vậy việc $x \vee a$ có bằng $\hat{1}$ hay không chỉ phụ thuộc vào $z = x \vee b$. Ta nhóm các hạng tử của $S(y)$ theo $z$:

$$ S(y) = \sum_{z \in [b, y], \; z \vee a = \hat{1}} \;\; \sum_{x \in [\hat{0}, y], \; x \vee b = z} \mu(\hat{0}, x) . $$

Đoạn $[\hat{0}, y]$ là một dàn có cùng các phép hội và cùng các giá trị của $\mu$ như $L$, và $b > \hat{0}$ thuộc đoạn đó. Theo @eq:mfl-weisner trong $[\hat{0}, y]$, mỗi tổng bên trong bằng $0$. Vậy $S(y) = 0$.

Bước 4. Các hạng tử còn lại thỏa mãn $x \le y$, $x \vee a = \hat{1}$ và $y \wedge a = \hat{0}$. Khi đó $y \vee a \ge x \vee a = \hat{1}$ và $x \wedge a \le y \wedge a = \hat{0}$. Vậy cả $x$ lẫn $y$ đều là phần bù của $a$. Ngược lại, mỗi cặp phần bù $x \le y$ thỏa mãn hai điều kiện đó. Đây chính là @eq:mfl-crapo.
:::

Các trường hợp biên đều khớp. Với $a = \hat{0}$, phần bù duy nhất là $\hat{1}$, và @eq:mfl-crapo trở thành $\mu(\hat{0}, \hat{1}) = \mu(\hat{0}, \hat{1}) \, \mu(\hat{1}, \hat{1})$. Với $a = \hat{1}$, phần bù duy nhất là $\hat{0}$, và ta được cùng kết quả. Trong dàn có một phần tử, $a = \hat{0} = \hat{1}$ là phần bù của chính nó, và cả hai vế đều bằng $1$. Hàm `Crapo` của `examples/D13/mobiuslat` tính vế phải.

::: example ex:mfl-crapo-partitions (Các phân hoạch của bốn điểm)
Trong $\Pi_4$, cho $a = 12$. Một phần bù $x$ có hạng ít nhất là $2$, vì $x \vee a = \hat{1}$ (@thm:dml-semimodular), và $x \ne \hat{1}$, vì $x \wedge a = \hat{0}$. Vậy $x$ có hạng $2$, và nó không đặt $1$ và $2$ vào cùng một khối. Còn lại $134$, $234$, $13|24$ và $14|23$. Không có hai phân hoạch nào trong số đó so sánh được với nhau, nên chỉ các cặp $x = y$ được tính. Các giá trị là $\mu(\hat{0}, 134) = 2$, $\mu(\hat{0}, 13|24) = 1$, và $\mu(x, \hat{1}) = -1$ với mỗi $x$ có hạng $2$. Vậy @eq:mfl-crapo cho $-(2 + 2 + 1 + 1) = -6$. So sánh với @fig:mfl-partitions: định lý Weisner dùng năm phần tử, và các phần bù là bốn phần tử trong số đó.
:::

::: example ex:mfl-crapo-pentagon (Ngũ giác)
Trong $N_5$, lấy phần tử $b$. Các phần bù của nó là $a$ và $c$, và $a < c$. Vậy có ba cặp được tính: $(a, a)$, $(a, c)$ và $(c, c)$. @fig:mfl-complements cho thấy các tích. Các đoạn $[a, \hat{1}]$ và $[\hat{0}, c]$ là các xích có ba phần tử, nên $\mu(a, \hat{1}) = \mu(\hat{0}, c) = 0$. Chỉ còn lại cặp $(a, c)$, với $\mu(\hat{0}, a) \, \mu(c, \hat{1}) = (-1)(-1) = 1$. Kết quả này khớp với $\mu(\hat{0}, \hat{1}) = 1$ từ @ex:mfl-pentagon-algebra.
:::

::: figure fig:mfl-complements {fig=d13-mfl-complements width=0.75}
Bên trái: ngũ giác $N_5$ với phần tử $b$ (chấm rỗng) và hai phần bù $a < c$ của nó (chấm lớn). Bên phải: ba cặp phần bù $x \le y$ và các tích $\mu(\hat{0}, x) \, \mu(y, \hat{1})$ của chúng. Chỉ có cặp $(a, c)$ cho tích khác $0$.
:::

## Các phần bù so sánh được và trường hợp môđula

Trong $N_5$, các phần bù $a < c$ của $b$ so sánh được với nhau, và cặp $(a, c)$ cho toàn bộ giá trị. Trong một dàn môđula, điều này không thể xảy ra. Cho $x \le y$ là các phần bù của $a$ trong một dàn môđula. Luật của @def:dml-modular với $x \le y$ cho

$$ x = x \vee (a \wedge y) = (x \vee a) \wedge y = y . $$

Vậy trong một dàn môđula, @eq:mfl-crapo là một tổng trên từng phần bù riêng lẻ:

$$ \mu(\hat{0}, \hat{1}) = \sum_{x \in \operatorname{comp}(a)} \mu(\hat{0}, x) \, \mu(x, \hat{1}) . $$ {#eq:mfl-crapo-modular}

Dàn $\Pi_4$ không phải là dàn môđula, nhưng @ex:mfl-crapo-partitions có cùng dạng đó, vì các phần bù của $12$ trong dàn này không so sánh được với nhau. Nói chung các cặp $x < y$ là cần thiết: trong số 78 dàn có nhiều nhất 7 phần tử, 27 dàn chứa một phần tử có hai phần bù so sánh được với nhau.

## Dàn không có phần bù

::: corollary cor:mfl-no-complement (Không có phần bù thì bằng không) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn. Nếu một phần tử $a \in L$ nào đó không có phần bù, thì $\mu(\hat{0}, \hat{1}) = 0$. Vậy nếu $\mu(\hat{0}, \hat{1}) \ne 0$, thì $L$ là dàn có phần bù.
:::

::: proof
Nếu $\operatorname{comp}(a)$ rỗng, thì tổng trong @eq:mfl-crapo là tổng rỗng.
:::

Chẳng hạn, một xích với $n \ge 3$ phần tử không phải là dàn có phần bù, như @sec:dml-decompositions chỉ ra, và giá trị $\mu(\hat{0}, \hat{1})$ của nó bằng $0$. Mệnh đề đảo của hệ quả này sai: @exr:mfl-complemented yêu cầu tìm một dàn có phần bù với $\mu(\hat{0}, \hat{1}) = 0$.

Hệ quả này biến định lý về dấu thành một khẳng định về phần bù. Cho $L$ là một dàn nửa môđula hữu hạn và là dàn nguyên tử. Theo phần 3 của @thm:mfl-sign, $\mu(x, y) \ne 0$ với mọi $x \le y$. Mỗi đoạn $[x, y]$ là một dàn mà hàm Möbius của nó tại $(x, y)$ bằng $\mu(x, y)$. Vậy theo @cor:mfl-no-complement, mỗi đoạn là dàn có phần bù, và $L$ là dàn có phần bù tương đối. Đây là một chứng minh thứ hai cho kết quả của @exr:dml-relative.

::: check chk:mfl-crapo

1. Trong $B_3$, cho $a = \{1\}$. Tìm $\operatorname{comp}(a)$, và kiểm tra @eq:mfl-crapo.
2. Trong $\Pi_3$, cho $a = 12$. Tìm $\operatorname{comp}(a)$, và kiểm tra @eq:mfl-crapo với $\mu(\hat{0}, \hat{1}) = 2$.
3. Trong Bước 3, chứng minh dùng điều kiện $y \wedge a \ne \hat{0}$ ở đâu?
:::
