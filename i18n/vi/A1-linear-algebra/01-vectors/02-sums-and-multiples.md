---
title: Tổng và bội
source: content/A1-linear-algebra/01-vectors/02-sums-and-multiples.md
source_hash: "c88486b3"
translator: agent
reviewed_by: ""
---

Đi bước $\mathbf{u} = (2, 1)$ rồi đi bước $\mathbf{v} = (1, 3)$. Bạn dừng lại ở vị trí cách điểm xuất phát $2 + 1 = 3$ đơn vị về phía đông và $1 + 3 = 4$ đơn vị về phía bắc, tức là tại $(3, 4)$. Nếu bạn đi $\mathbf{v}$ trước và $\mathbf{u}$ sau, bạn vẫn dừng ở cùng chỗ đó. @fig:vector-sum-parallelogram vẽ cả hai lộ trình. Ghép lại, chúng là các cạnh của một hình bình hành, và kết quả là đường chéo của nó.

::: figure fig:vector-sum-parallelogram {fig=a1-parallelogram width=0.6}
Quy tắc hình bình hành cho $\mathbf{u} = (2, 1)$ và $\mathbf{v} = (1, 3)$. Ở (a), gốc của $\mathbf{v}$ đặt tại ngọn của $\mathbf{u}$; ở (b), thứ tự đảo lại. Cả hai lộ trình đều kết thúc tại $(3, 4)$. Ở (c), hai lộ trình là các cạnh của một hình bình hành, và đường chéo của nó là $\mathbf{u} + \mathbf{v}$.
:::

Bây giờ đi $\mathbf{v}$ hai lần. Bạn đi $2 \cdot 1 = 2$ về phía đông và $2 \cdot 3 = 6$ về phía bắc: mũi tên giữ nguyên hướng và dài gấp đôi. Đi $\mathbf{v}$ theo chiều ngược lại cho $(-1, -3)$. Cả hai bước này đều nhân mỗi thành phần với cùng một số.

::: definition def:sum-and-multiple (Tổng và bội vô hướng)
Cho $\mathbf{u} = (u_1, \dots, u_n)$ và $\mathbf{v} = (v_1, \dots, v_n)$ là các vectơ trong $\mathbb{R}^n$ và $c$ là một số thực. Tổng của $\mathbf{u}$ và $\mathbf{v}$ và **bội vô hướng** của $\mathbf{v}$ với $c$ là các vectơ
$$ \mathbf{u} + \mathbf{v} = (u_1 + v_1, \dots, u_n + v_n), \qquad c\mathbf{v} = (c v_1, \dots, c v_n). $$
:::

::: lean def:sum-and-multiple
:::

Trong đại số tuyến tính, một số thực nhân với một vectơ được gọi là một [số vô hướng]{.idx}. Vectơ có mọi thành phần bằng 0 là **vectơ không** $\mathbf{0}$; mũi tên của nó không có độ dài và không có hướng. Vectơ đối của $\mathbf{v}$ là $-\mathbf{v} = (-1)\mathbf{v}$, và hiệu là $\mathbf{u} - \mathbf{v} = \mathbf{u} + (-\mathbf{v})$.

Hiệu cũng có hình vẽ. Vì $\mathbf{v} + (\mathbf{u} - \mathbf{v}) = \mathbf{u}$, vectơ $\mathbf{u} - \mathbf{v}$ là bước đi từ ngọn của $\mathbf{v}$ đến ngọn của $\mathbf{u}$. Đây lại là quy tắc của @sec:arrows-and-lists: mũi tên từ $P$ đến $Q$ biểu diễn $Q - P$.

::: example ex:sums-and-multiples (Tổng và bội)
Với $\mathbf{u} = (2, 1)$ và $\mathbf{v} = (1, 3)$:
$$ \mathbf{u} + \mathbf{v} = (3, 4), \quad \mathbf{u} - \mathbf{v} = (1, -2), \quad 2\mathbf{u} = (4, 2), \quad -\tfrac12 \mathbf{v} = (-\tfrac12, -\tfrac32). $$
Trong $\mathbb{R}^3$, $(1, 0, 2) + 3(0, 1, -1) = (1, 3, -1)$.
:::

@fig:scalar-multiples vẽ các bội của một vectơ. Bội dương chỉ cùng hướng, bội âm chỉ ngược hướng, và $0\mathbf{v} = \mathbf{0}$. Gộp lại, các bội lấp đầy đường thẳng qua gốc tọa độ theo hướng của $\mathbf{v}$.

::: figure fig:scalar-multiples {fig=a1-scalar-multiples width=0.75}
Các bội $c\mathbf{v}$ của $\mathbf{v} = (2, 1)$ với $c = -2, -1, 0, \tfrac12, 1, 2, \tfrac52$. Mọi ngọn đều nằm trên một đường thẳng qua gốc tọa độ; một $c$ âm làm mũi tên quay ngược lại.
:::

Bạn không cộng được $(1, 2)$ với $(1, 2, 3)$: định nghĩa đòi hỏi hai vectơ có cùng số thành phần, và $(1, 2)$ không có thành phần thứ ba để cộng với 3.

## Các quy tắc tính toán với vectơ

Tổng và bội được tính theo từng thành phần, nên chúng tuân theo các quy tắc tính toán với số. Ta gom lại tám quy tắc. Chương 4 lấy tám quy tắc này làm định nghĩa của không gian vectơ, nên bạn nên nhớ tên của chúng.

::: proposition prop:vector-arithmetic (Các quy tắc tính toán với vectơ)
Cho $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ là các vectơ trong $\mathbb{R}^n$ và $c$, $d$ là các số thực. Khi đó:

1. $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;
3. $\mathbf{v} + \mathbf{0} = \mathbf{v}$;
4. $\mathbf{v} + (-\mathbf{v}) = \mathbf{0}$;
5. $1\mathbf{v} = \mathbf{v}$;
6. $(cd)\mathbf{v} = c(d\mathbf{v})$;
7. $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$;
8. $(c + d)\mathbf{v} = c\mathbf{v} + d\mathbf{v}$.
:::

::: proof
Hai vectơ bằng nhau khi các thành phần của chúng bằng nhau ở từng vị trí (@def:vector), nên ta so sánh thành phần thứ $i$ của hai vế, với mỗi $i$ từ 1 đến $n$. Với quy tắc 1, thành phần thứ $i$ của $\mathbf{u} + \mathbf{v}$ là $u_i + v_i$ và thành phần thứ $i$ của $\mathbf{v} + \mathbf{u}$ là $v_i + u_i$; hai số này bằng nhau vì phép cộng số thực có tính giao hoán. Với quy tắc 7, thành phần thứ $i$ của $c(\mathbf{u} + \mathbf{v})$ là $c(u_i + v_i)$, và thành phần thứ $i$ của $c\mathbf{u} + c\mathbf{v}$ là $c u_i + c v_i$; hai số này bằng nhau theo luật phân phối của số thực. Sáu quy tắc còn lại được chứng minh theo cùng cách, mỗi quy tắc dùng một tính chất của số thực ở từng thành phần. Quy tắc 2 dùng tính kết hợp của phép cộng, quy tắc 3 dùng $v_i + 0 = v_i$, và quy tắc 4 dùng $v_i + (-v_i) = 0$. Quy tắc 5 dùng $1 \cdot v_i = v_i$, quy tắc 6 dùng tính kết hợp của phép nhân, và quy tắc 8 dùng luật phân phối $(c + d)v_i = c v_i + d v_i$.
:::

Lean kiểm tra tám quy tắc trong một mệnh đề duy nhất, nối với nhau bằng ký hiệu $\land$ nghĩa là “và”:

::: lean prop:vector-arithmetic
:::

Quy tắc 1 chính là hình bình hành trên @fig:vector-sum-parallelogram: hai lộ trình vòng quanh nó kết thúc tại cùng một điểm. Quy tắc 7 nói rằng nếu bạn co giãn một hình bình hành với hệ số $c$ thì đường chéo của nó cũng co giãn với hệ số $c$.

::: pitfall
Ở đây không có quy tắc nào cho tích của hai vectơ. Cột $(u_1 v_1, \dots, u_n v_n)$ vẫn tồn tại, nhưng nó không có ý nghĩa gì với mũi tên và không được dùng trong chương này. Tích của các vectơ thực sự quan trọng là tích vô hướng ở @sec:dot-length-angle, và giá trị của nó là một số, không phải một vectơ.
:::

::: pitfall
Tổng của hai mũi tên là mũi tên của lộ trình nối đuôi nhau. Hãy vẽ $\mathbf{v}$ từ ngọn của $\mathbf{u}$, rồi nối gốc tọa độ với ngọn mới. Nếu bạn vẽ cả hai mũi tên từ gốc tọa độ thì mũi tên từ ngọn của $\mathbf{u}$ đến ngọn của $\mathbf{v}$ là $\mathbf{v} - \mathbf{u}$, không phải $\mathbf{u} + \mathbf{v}$.
:::

::: check chk:sums-and-multiples
1. Tính $3(1, -1, 2) - 2(0, 1, 1)$.
2. Tìm vectơ $\mathbf{x}$ thỏa mãn $2\mathbf{x} + (1, 4) = (5, 0)$.
3. Bội nào của $(2, 1)$ có ngọn tại $(-3, -\tfrac32)$?
:::
