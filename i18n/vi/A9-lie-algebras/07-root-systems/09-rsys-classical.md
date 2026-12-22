---
title: "Các hệ nghiệm cổ điển"
source: content/A9-lie-algebras/07-root-systems/09-rsys-classical.md
source_hash: "dca432d9"
translator: agent
reviewed_by: ""
---

Hạng $2$ có bốn hệ nghiệm. Trong mọi hạng $n \geq 1$ có các hệ đến từ các vectơ nguyên, và chúng thuộc về các đại số cổ điển.

## Bốn dãy

::: proposition prop:rsys-classical (Các hệ nghiệm $A_n$, $B_n$, $C_n$, $D_n$) {lean="none: Mathlib does not construct the root systems of types A, B, C and D"}
Cho $E = \mathbb{R}^n$ với các loại $B_n$, $C_n$ và $D_n$. Với $A_n$ cho $E$ là không gian các vectơ trong $\mathbb{R}^{n+1}$ có tổng các tọa độ bằng $0$. Các tập sau là các hệ nghiệm hạng $n$ với các cơ sở nghiệm đã ghi. Trong các danh sách $i \neq j$, và mọi cách chọn dấu đều xuất hiện.

| Loại | Các nghiệm | Số nghiệm | Cơ sở nghiệm |
| --- | --- | --- | --- |
| $A_n$, $n \geq 1$ | $\varepsilon_i - \varepsilon_j$ | $n(n + 1)$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_n - \varepsilon_{n+1}$ |
| $B_n$, $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ và $\pm\varepsilon_i$ | $2n^2$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_n$ |
| $C_n$, $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ và $\pm2\varepsilon_i$ | $2n^2$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, 2\varepsilon_n$ |
| $D_n$, $n \geq 2$ | $\pm\varepsilon_i \pm \varepsilon_j$ | $2n(n - 1)$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_{n-1} + \varepsilon_n$ |

Đối ngẫu của $B_n$ là $C_n$, và đối ngẫu của $C_n$ là $B_n$. Mọi hệ nghiệm này đều bất khả quy trừ $D_2$, vốn là $A_1 \times A_1$.
:::

::: proof
*Các cơ sở nghiệm.* Trong mỗi hàng cơ sở nghiệm đã ghi có $n$ phần tử. Ta viết mỗi nghiệm, hoặc nghiệm đối của nó, thành một tổ hợp của chúng với các hệ số nguyên $\geq 0$. Với $i < j$,
$$ \varepsilon_i - \varepsilon_j = (\varepsilon_i - \varepsilon_{i+1}) + \dots + (\varepsilon_{j-1} - \varepsilon_j) . $$ {#eq:rsys-sum-of-simple}
Với $A_n$ đó là tất cả. Với $B_n$ ta có $\varepsilon_i = (\varepsilon_i - \varepsilon_n) + \varepsilon_n$ và $\varepsilon_i + \varepsilon_j$ là tổng của $\varepsilon_i$ và $\varepsilon_j$. Với $C_n$ ta có $2\varepsilon_i = 2(\varepsilon_i - \varepsilon_n) + 2\varepsilon_n$ và $\varepsilon_i + \varepsilon_j = (\varepsilon_i - \varepsilon_j) + 2\varepsilon_j$. Với $D_n$ và $i < j < n$ ta có $\varepsilon_i + \varepsilon_j = (\varepsilon_i - \varepsilon_{n-1}) + (\varepsilon_j - \varepsilon_n) + (\varepsilon_{n-1} + \varepsilon_n)$. Với $i < n - 1$ ta có $\varepsilon_i + \varepsilon_n = (\varepsilon_i - \varepsilon_{n-1}) + (\varepsilon_{n-1} + \varepsilon_n)$. Các hiệu $\varepsilon_i - \varepsilon_i$ trong các công thức này là $0$. Điều này chứng minh (B2). Mỗi tập nghiệm sinh ra $E$: trong $A_n$ một vectơ $v$ có tổng các tọa độ bằng $0$ là $\sum_{i=1}^n (v_1 + \dots + v_i)(\varepsilon_i - \varepsilon_{i+1})$, và trong các loại khác $E$ là không gian sinh của các $\varepsilon_i$, vốn là tổ hợp của các nghiệm. Vậy $n$ vectơ sinh ra $E$ với $\dim E = n$, và (B1) đúng.

*Các tiên đề cho $A_n$, $B_n$ và $D_n$.* Cho $M$ là tập các vectơ của $E$ có tọa độ nguyên. Một vectơ của $M$ có $(v, v) = 2$ có hai tọa độ $\pm1$ và các tọa độ khác là $0$, và một vectơ có $(v, v) = 1$ có một tọa độ $\pm1$. Vậy
$$ A_n, D_n = \{v \in M : (v, v) = 2\}, \qquad B_n = \{v \in M : (v, v) \in \{1, 2\}\} . $$ {#eq:rsys-short-vectors}
Các tập này hữu hạn và không chứa $0$, và chúng sinh ra $E$. Với hai vectơ như vậy, $(\beta, \alpha)$ là một số nguyên và $(\alpha, \alpha)$ là $1$ hoặc $2$, nên $\langle\beta, \alpha\rangle = 2(\beta, \alpha)/(\alpha, \alpha) \in \mathbb{Z}$. Đây là (R4). Vậy $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ thuộc $M$ và có cùng độ dài với $\beta$, và (R3) đúng. Cho cả $\alpha$ và $c\alpha$ thuộc tập này. Các tọa độ khác không của chúng là $\pm1$, nên $c = \pm1$. Đây là (R2).

*$C_n$ và tính đối ngẫu.* Trong $B_n$ đối nghiệm của $\pm\varepsilon_i$ là $\pm2\varepsilon_i$, và đối nghiệm của $\pm\varepsilon_i \pm \varepsilon_j$ là chính vectơ đó. Vậy $B_n^\vee = C_n$. Theo @prop:rsys-dual, $C_n$ là một hệ nghiệm và $C_n^\vee = B_n$.

*Các số nghiệm.* Có $(n + 1)n$ cặp có thứ tự $i \neq j$ trong $A_n$. Có $\tfrac12n(n - 1)$ tập $\{i, j\}$ với bốn cách chọn dấu, nên $D_n$ có $2n(n - 1)$ nghiệm. Với $B_n$ và $C_n$ ta cộng thêm $2n$ và được $2n^2$.

*Tính bất khả quy.* Ta dùng @prop:rsys-irreducible-base. Trong $A_n$, $B_n$ và $C_n$ mỗi phần tử của cơ sở nghiệm không trực giao với phần tử tiếp theo. Vậy nếu $\Delta$ là hợp của hai tập con trực giao, toàn bộ $\Delta$ nằm trong một tập, và tập kia rỗng. Trong $D_n$ với $n \geq 3$ điều tương tự đúng cho $n - 1$ phần tử đầu, và $\varepsilon_{n-1} + \varepsilon_n$ không trực giao với $\varepsilon_{n-2} - \varepsilon_{n-1}$. Trong $D_2$ hai phần tử của cơ sở nghiệm trực giao.
:::

## Trở lại các đại số cổ điển

Theo @prop:rtsp-classical-roots và @eq:rtsp-classical-form, các nghiệm của $\mathfrak{so}_{2n+1}$, $\mathfrak{sp}_{2n}$ và $\mathfrak{so}_{2n}$ là các vectơ này, và tích trong là một bội của tích trong chuẩn tắc. Vậy các hệ nghiệm của chúng là $B_n$, $C_n$ và $D_n$. Với $\mathfrak{sl}_{n+1}$ công thức của @ex:rtsp-hexagon cho $t_{\varepsilon_i - \varepsilon_j} = \tfrac{1}{2(n + 1)}(E_{ii} - E_{jj})$. Vậy tích trong của hai nghiệm là $\tfrac{1}{2(n+1)}$ lần tích trong chuẩn tắc, và hệ nghiệm là $A_n$. Trừ $\mathfrak{so}_2$ các đại số này nửa đơn (@ex:kill-semisimple). Theo @thm:rsys-simple-irreducible các đại số $\mathfrak{sl}_{n+1}$, $\mathfrak{so}_{2n+1}$ và $\mathfrak{sp}_{2n}$ với $n \geq 1$, và $\mathfrak{so}_{2n}$ với $n \geq 3$, là đơn.

Trong các hạng nhỏ một số tên trùng nhau. $A_1$, $B_1$ và $C_1$ đẳng cấu với nhau, và $B_2$ và $C_2$ cũng vậy theo @thm:rsys-rank-two. Ngoài ra $A_3$ và $D_3$ đẳng cấu (@exr:rsys-a3-d3).

::: example ex:rsys-rank-three (Ba chiều)
Hệ nghiệm $A_3$ có $12$ nghiệm, đều có cùng độ dài. Trong các tọa độ của $D_3$ chúng là các vectơ $\pm\varepsilon_i \pm \varepsilon_j$ trong $\mathbb{R}^3$. Đây là các trung điểm của $12$ cạnh của một hình lập phương có các đỉnh $(\pm1, \pm1, \pm1)$. Chúng là các đỉnh của một khối có $8$ tam giác và $6$ hình vuông, khối lập phương-bát diện (@fig:rsys-a3).

Các cạnh là các cặp nghiệm có góc $60^\circ$, tức là có tích trong $1$. Hai nghiệm như vậy trùng nhau ở một tọa độ khác không, và các tọa độ khác không còn lại của chúng đứng ở các vị trí khác nhau. Ba nghiệm $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 + \varepsilon_3$, $\varepsilon_2 + \varepsilon_3$ lập thành một tam giác tại đỉnh $(1, 1, 1)$ của hình lập phương. Bốn nghiệm $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1 \pm \varepsilon_3$ lập thành một hình vuông trên mặt $x_1 = 1$. Các đỉnh và các mặt khác cho các tam giác và các hình vuông khác. Mỗi cạnh nằm trong một tam giác và một hình vuông, nên có $8 \cdot 3 = 6 \cdot 4 = 24$ cạnh.

Nếu ta thêm sáu vectơ $\pm\varepsilon_i$, các tâm của các mặt của hình lập phương, ta được $18$ nghiệm của $B_3$ (@fig:rsys-b3).
:::

::: figure fig:rsys-a3 {fig=a9-rsys-a3 width=0.55}
$12$ nghiệm của $A_3$ trong các tọa độ của $D_3$. Chúng là các đỉnh của một khối lập phương-bát diện, có các cạnh vẽ màu xám. Cơ sở nghiệm $\alpha_1 = \varepsilon_2 - \varepsilon_3$, $\alpha_2 = \varepsilon_1 - \varepsilon_2$, $\alpha_3 = \varepsilon_2 + \varepsilon_3$ của @exr:rsys-a3-d3 được vẽ bằng màu.
:::

::: figure fig:rsys-b3 {fig=a9-rsys-b3 width=0.55}
$18$ nghiệm của $B_3$: $12$ nghiệm dài chỉ đến các trung điểm của các cạnh của hình lập phương, và $6$ nghiệm ngắn, vẽ bằng màu, chỉ đến các tâm của các mặt của nó.
:::

Còn năm hệ nghiệm bất khả quy nữa. $G_2$ là một trong số đó. Các hệ còn lại có tên $F_4$, $E_6$, $E_7$ và $E_8$, với $48$, $72$, $126$ và $240$ nghiệm. Chương 9 dựng chúng và chứng minh rằng danh sách này đầy đủ.

::: check chk:rsys-classical
1. Tìm các nghiệm dương của $B_3$ đối với cơ sở nghiệm của @prop:rsys-classical, và chiều cao của $\varepsilon_1 + \varepsilon_2$.
2. $B_4$, $C_4$ và $D_4$ có bao nhiêu nghiệm? Bao nhiêu nghiệm của $C_4$ là nghiệm dài?
3. Vì sao $B_n$ với $n \geq 2$ không bằng đối ngẫu của nó, và vì sao $B_3$ và $C_3$ không đẳng cấu?
:::
