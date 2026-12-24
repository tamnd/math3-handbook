---
title: "Phức lập phương"
source: content/G17-geometric-group-theory/11-cube-complexes/02-spcc-cubes.md
source_hash: "b3723514"
translator: agent
reviewed_by: ""
---

::: definition def:spcc-cube-complex (Phức lập phương)
Một **phức lập phương** là một phức liên thông $X$ gồm các ô, với các tính chất sau. Mỗi ô $n$ chiều là một bản sao của khối lập phương $[0, 1]^n$. Xét ô $n$ chiều và ánh xạ dán của nó. Trên mỗi mặt trong $2n$ mặt, ánh xạ này là một phép đẳng cự lên một khối lập phương $[0, 1]^{n-1}$, tiếp theo là ánh xạ của một ô $(n-1)$ chiều vào $X$. Số chiều của các ô bị chặn.
:::

Số chiều lớn nhất của một ô là số chiều của $X$. Khoảng cách giữa hai điểm là cận dưới đúng của độ dài các đường đi gồm hữu hạn đoạn thẳng, như trong Mục 9.4. Khi đó $X$ là một không gian trắc địa đầy đủ [@bridsonhaefliger1999, Theorem I.7.50]. Một phức lập phương có số chiều không quá $2$, trong đó mọi cạnh đều nằm trong các hình vuông, là một phức đa giác như trong Chương 9. Ta gọi nó là một *phức hình vuông*.

Hai mặt của cùng một khối lập phương có thể được dán với nhau. Ví dụ, một mặt xuyến là một hình vuông với các cạnh đối được dán lại. Một đồ thị là một phức lập phương có số chiều $1$.

## Phức liên kết và phức cờ

Cho $x$ là một đỉnh của $X$. Mỗi góc tại $x$ của một khối lập phương $n$ chiều, với $n \geq 1$, cho một đơn hình có $n$ đỉnh, một đỉnh cho mỗi cạnh của khối lập phương tại góc này. *Phức liên kết (link)* $\operatorname{lk}(x)$ được dán từ các đơn hình này như $X$ được dán từ các khối lập phương. Các đỉnh của nó là các cạnh có hướng của $X$ bắt đầu tại $x$. Một khuyên tại $x$ cho hai đỉnh như vậy. Với số chiều $2$, đây là đồ thị liên kết trong @def:catz-link, và mỗi cạnh của đồ thị có độ dài $\frac\pi2$.

Một phức liên kết có thể có một đơn hình với các đỉnh không khác nhau hết, hoặc có hai đơn hình với cùng các đỉnh. Định nghĩa sau đây loại trừ cả hai trường hợp.

::: definition def:spcc-flag (Phức cờ)
Một phức đơn hình là một **phức cờ** nếu mỗi tập hữu hạn gồm các đỉnh đôi một được nối bởi cạnh là tập các đỉnh của một đơn hình. Ta nói một phức liên kết *là phức cờ* nếu nó vừa là một phức đơn hình vừa là một phức cờ.
:::

Trong một phức cờ, đồ thị gồm các đỉnh và các cạnh xác định mọi đơn hình khác. Vậy phức liên kết biết một khối lập phương ngay khi nó biết các hình vuông tại một góc (@fig:spcc-flag).

::: figure fig:spcc-flag {fig=g17-spcc-flag width=1.0}
Ba hình vuông tại một góc, và phức liên kết của góc này. (a) Ba hình vuông mà không có khối lập phương. Phức liên kết là một tam giác không có phần trong, nên nó không phải là phức cờ. Quanh đỉnh này, tổng các góc chỉ là $\frac{3\pi}{2}$. (b) Với khối lập phương đặc, tam giác được lấp đầy, và phức liên kết là phức cờ. (c) Bốn hình vuông tại một đỉnh. Phức liên kết có bốn đỉnh, và không có ba đỉnh nào đôi một được nối với nhau.
:::

::: theorem thm:spcc-gromov (Điều kiện Gromov về phức liên kết)
Một phức lập phương có độ cong không dương khi và chỉ khi phức liên kết của mỗi đỉnh là phức cờ.
:::

Ta chứng minh định lý này cho các phức hình vuông. Với các số chiều cao hơn, ta chỉ phát biểu nó: nguồn là [@gromov1987], với các chứng minh trong [@bridsonhaefliger1999, Theorem II.5.20]. Nếu một khối lập phương được dán với chính nó, trước hết hãy cắt mỗi khối lập phương $n$ chiều thành $2^n$ khối lập phương bằng nhau, hai lần. Khi đó các khối lập phương được nhúng, và điều kiện về các phức liên kết vẫn nói cùng một điều.

::: proof
Cho $X$ có số chiều không quá $2$. Nếu một cạnh của $X$ không nằm trong hình vuông nào, ta dán vào cạnh đó một hình vuông dọc theo một cạnh của hình vuông. Việc này không làm thay đổi việc $X$ có độ cong không dương hay không, hoặc việc một phức liên kết có là phức cờ hay không. Đó là vì phép chiếu hình vuông lên cạnh này không làm đường đi nào dài hơn. Vậy ta có thể dùng @thm:catz-link-condition. Trong phức liên kết của một đỉnh, một vòng đơn ánh gồm $k$ cạnh có độ dài $\frac{k\pi}{2}$. Vậy $X$ có độ cong không dương khi và chỉ khi không có phức liên kết nào có một vòng đơn ánh gồm $1$, $2$ hoặc $3$ cạnh.

Một vòng gồm một cạnh là một cạnh nối một đỉnh với chính nó. Một vòng gồm hai cạnh là một cặp cạnh có cùng các đầu mút. Một đồ thị là một phức đơn hình khi và chỉ khi nó không có cả hai loại vòng này. Trong một đồ thị như vậy, một vòng gồm ba cạnh là ba đỉnh đôi một được nối với nhau. Phức liên kết của một phức hình vuông không chứa đơn hình $2$ chiều nào, nên nó là phức cờ khi và chỉ khi không có bộ ba nào như vậy.
:::

::: corollary cor:spcc-cover (Phủ phổ dụng)
Cho $X$ là một phức lập phương trong đó mỗi phức liên kết là phức cờ. Khi đó phủ phổ dụng của nó là một không gian CAT(0), nên nó co rút được.
:::

::: proof
Theo @thm:spcc-gromov, $X$ có độ cong không dương, và nó đầy đủ. Vậy @thm:catz-cartan-hadamard áp dụng được. Một không gian CAT(0) co rút được dọc theo các đường trắc địa của nó, theo @prop:catz-geodesics.

Điều này dựa vào @thm:catz-cartan-hadamard, và với số chiều ít nhất là $3$ còn dựa vào @thm:spcc-gromov. Ta đã phát biểu cả hai mà không chứng minh. Các phần 2 và 3 của @prop:spcc-salvetti cũng dựa vào chúng.
:::

::: example ex:spcc-cubes (Bốn phức)
1. Bề mặt của một khối lập phương có phức liên kết như trong @fig:spcc-flag (a) tại mỗi đỉnh. Nó không có độ cong không dương, còn khối lập phương đặc thì có.
2. Mặt xuyến tạo từ một hình vuông với từ $[a, b]$ có một đỉnh. Gọi $a^+$ và $a^-$ là các cạnh có hướng $a$ và $\bar a$ bắt đầu tại đó (trong Mục 9.4 các dấu được đặt ngược lại). Phức liên kết là vòng $a^+, b^+, a^-, b^-$ gồm bốn cạnh.
3. *Chai Klein* tạo từ một hình vuông với từ $a\,a\,b\,b$ có một đỉnh. Tại một góc giữa hai cạnh $s, t$ của từ này, các cạnh có hướng $\bar s$ và $t$ được nối với nhau. Vậy các cạnh của phức liên kết là $a^-a^+$, $a^-b^+$, $b^-b^+$ và $b^-a^+$. Chúng tạo thành một vòng $a^+, a^-, b^+, b^-$ gồm bốn cạnh, và phức liên kết là phức cờ.
4. Cho $T_1$ và $T_2$ là các cây. Tích của chúng là một phức hình vuông với một hình vuông cho mỗi cặp cạnh. Trong phức liên kết của $(x, y)$, mỗi cạnh của $T_1$ tại $x$ được nối với mỗi cạnh của $T_2$ tại $y$, và không có cạnh nào khác. Vậy mọi vòng có độ dài chẵn, và độ dài $2$ không xuất hiện. Phức liên kết là phức cờ.
:::

::: check chk:spcc-cubes
1. Dán hai hình vuông dọc theo toàn bộ biên của chúng. Phức liên kết của một góc là gì, và điều kiện nào không được thỏa mãn?
2. Phức liên kết của một góc trong phức lập phương $\mathbb{R}^3$ với các đỉnh trong $\mathbb{Z}^3$ có bao nhiêu đỉnh, cạnh và tam giác?
:::
