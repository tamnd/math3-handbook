---
title: Trên trường hữu hạn
source: content/A4-rings/10-canonical-forms/08-canf-finite-fields.md
source_hash: "99e3f43f"
translator: agent
reviewed_by: ""
---

Trên một trường hữu hạn, có hữu hạn ma trận mỗi cỡ, nên có hữu hạn lớp đồng dạng, và ta có thể đếm chúng. @thm:canf-similarity biến phép đếm này thành phép đếm các danh sách nhân tử bất biến. Jordan tìm ra dạng của ông năm 1870 cho các ma trận trên các trường $\mathbb{Z}/p$, khi nghiên cứu các nhóm ma trận khả nghịch trên chúng.

Cho $F$ là một trường hữu hạn có $q$ phần tử. Trước hết ta đếm các đa thức đơn khởi bậc $2$. Có $q^2$ đa thức như vậy, $x^2 + bx + c$. Các đa thức khả quy là $(x - a)^2$, có $q$ đa thức, và $(x - a)(x - b)$ với $a \neq b$, có $q(q - 1)/2$ đa thức. Vậy có
$$ q^2 - q - \frac{q(q - 1)}{2} = \frac{q^2 - q}{2} $$
đa thức bất khả quy đơn khởi bậc $2$ trên $F$.

::: proposition prop:canf-classes-gl2 (Các lớp ma trận 2 nhân 2 trên một trường hữu hạn)
Cho $F$ là một trường hữu hạn có $q$ phần tử.

1. Có $q^2 + q$ lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên $F$, thuộc bốn loại:

| Loại | Nhân tử bất biến | Số lớp | Số ma trận trong một lớp |
| --- | --- | --- | --- |
| vô hướng $aI$ | $x - a,\ x - a$ | $q$ | $1$ |
| một khối $J_2(a)$ | $(x - a)^2$ | $q$ | $q^2 - 1$ |
| hai giá trị riêng $a \neq b$ | $(x - a)(x - b)$ | $q(q - 1)/2$ | $q(q + 1)$ |
| không có giá trị riêng | $f$ bất khả quy bậc $2$ | $(q^2 - q)/2$ | $q(q - 1)$ |

2. Nhóm $\mathrm{GL}_2(F)$ có $q^2 - 1$ lớp liên hợp. Chúng là các lớp của phần 1 không có giá trị riêng $0$: $q - 1$ lớp vô hướng, $q - 1$ lớp loại $J_2(a)$, $(q - 1)(q - 2)/2$ lớp có hai giá trị riêng, và $(q^2 - q)/2$ lớp không có giá trị riêng.
:::

::: proof
1. Theo @thm:canf-similarity, các lớp tương ứng với các danh sách $d_1 \mid \dots \mid d_s$ các đa thức đơn khởi có bậc ít nhất $1$ với tổng các bậc là $2$. Hoặc $s = 2$, và khi đó $d_1 = x - a$ chia hết $d_2$ bậc $1$, nên $d_2 = d_1$. Hoặc $s = 1$, và $d_1$ là một đa thức bậc hai đơn khởi bất kỳ. Phân loại các đa thức bậc hai như trên cho bốn hàng, và $q + q + q(q - 1)/2 + (q^2 - q)/2 = q^2 + q$.

Về kích thước, $\mathrm{GL}_2(F)$ tác động lên các ma trận bởi $S \cdot A = SAS^{-1}$, và các lớp là các quỹ đạo. Theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), một lớp có $\lvert \mathrm{GL}_2(F) \rvert / \lvert Z(A) \rvert$ phần tử, trong đó $Z(A) = \{ S : SA = AS \}$ là [[centralizer|tâm hóa tử]] của $A$ trong $\mathrm{GL}_2(F)$, và $\lvert \mathrm{GL}_2(F) \rvert = (q^2 - 1)(q^2 - q)$. Một ma trận vô hướng giao hoán với mọi $S$, nên lớp của nó có một phần tử. Cho $A$ không vô hướng. Khi đó có một $v$ không phải vectơ riêng, và $v, Av$ là một cơ sở. Nếu $SA = AS$, viết $Sv = sv + tAv$. Khi đó $S$ và $sI + tA$ bằng nhau trên $v$, và trên $Av$ vì $S(Av) = A(Sv)$. Vậy $Z(A)$ là tập các $sI + tA$ khả nghịch.

- Với $A = J_2(a)$, $sI + tA$ là ma trận tam giác với đường chéo $s + ta$, nên nó khả nghịch với $q^2 - q$ cặp $(s, t)$. Lớp có $q^2 - 1$ phần tử.
- Với $A = \operatorname{diag}(a, b)$, $a \neq b$, $sI + tA = \operatorname{diag}(s + ta, s + tb)$. Ánh xạ $(s, t) \mapsto (s + ta, s + tb)$ là một song ánh của $F^2$, nên $(q - 1)^2$ cặp cho một ma trận khả nghịch. Lớp có $q(q + 1)$ phần tử.
- Với $A$ có $\chi_A = f$ bất khả quy, $sI + tA$ suy biến chỉ khi nó có giá trị riêng $0$. Khi đó $s + t\mu = 0$ với một nghiệm $\mu$ của $f$, điều này đòi hỏi $s = t = 0$, vì $\mu \notin F$. Vậy $q^2 - 1$ cặp cho một ma trận khả nghịch, và lớp có $q(q - 1)$ phần tử.

2. Hai ma trận khả nghịch liên hợp trong $\mathrm{GL}_2(F)$ khi và chỉ khi chúng đồng dạng. Một ma trận khả nghịch khi và chỉ khi $0$ không phải là nghiệm của $\chi_A$. Điều này loại $a = 0$ khỏi hai hàng đầu, và loại các cặp với $0 \in \{a, b\}$ khỏi hàng thứ ba. Không đa thức bất khả quy $f$ bậc $2$ nào có nghiệm $0$. Vậy số đếm là $2(q - 1) + (q - 1)(q - 2)/2 + (q^2 - q)/2 = q^2 - 1$.
:::

Các kích thước kiểm tra lại phép đếm. Trong $M_2(F)$, các lớp gộp lại có $q + q(q^2 - 1) + \frac{q(q-1)}{2} q(q + 1) + \frac{q^2 - q}{2} q(q - 1) = q^4$ phần tử, là số tất cả các ma trận cỡ $2 \times 2$.

::: example ex:canf-classes-f3 (Trường có ba phần tử)
Với $q = 3$, có $12$ lớp đồng dạng của các ma trận cỡ $2 \times 2$. $3$ lớp vô hướng mỗi lớp có $1$ phần tử. $3$ lớp $J_2(a)$ mỗi lớp có $8$. $3$ lớp có hai giá trị riêng mỗi lớp có $12$. $3$ lớp không có giá trị riêng, ứng với $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$, mỗi lớp có $6$. Tổng cộng $3 + 24 + 36 + 18 = 81 = 3^4$. Nhóm $\mathrm{GL}_2(\mathbb{Z}/3)$ có $48$ phần tử trong $8$ lớp, với các kích thước $1, 1, 8, 8, 12, 6, 6, 6$. @fig:canf-gl2-classes vẽ các lớp.
:::

::: figure fig:canf-gl2-classes {fig=a4-canf-gl2-classes width=0.95}
$12$ lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên trường có $3$ phần tử, mỗi loại một hàng. Mỗi ô là một lớp, ghi các nhân tử bất biến của nó, và độ rộng của ô là số ma trận trong lớp. Các lớp của các ma trận suy biến, có giá trị riêng $0$, được tô đậm. Các lớp còn lại là $8$ lớp liên hợp của $\mathrm{GL}_2$.
:::

Cùng phương pháp đếm được các lớp của các ma trận lớn hơn. Nó cũng cho các lớp liên hợp của $\mathrm{GL}_n(F)$, là điểm xuất phát cho các đặc trưng của các nhóm này trong A8.

::: check chk:canf-finite-fields
1. Có bao nhiêu lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên trường có $5$ phần tử? $\mathrm{GL}_2$ trên trường đó có bao nhiêu lớp liên hợp?
2. Những lớp nào của các ma trận cỡ $2 \times 2$ trên trường có $2$ phần tử chứa một ma trận $A$ với $A^2 = I$?
3. Kiểm tra các kích thước cho $\mathrm{GL}_2$ trên trường có $3$ phần tử: tổng của chúng có bằng $48$ không?
:::
