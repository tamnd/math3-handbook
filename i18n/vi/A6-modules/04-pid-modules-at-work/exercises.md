---
title: Bài tập
source: content/A6-modules/04-pid-modules-at-work/exercises.md
source_hash: "8cdc235a"
translator: agent
reviewed_by: ""
---

::: exercise exr:pidm-smith-three {level=1}
Tìm dạng chuẩn Smith của $\begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix}$ bằng các phép biến đổi, và kiểm tra lại bằng các định thức con. Nhóm abel nào có ma trận này làm ma trận quan hệ?
:::

::: exercise exr:pidm-order-72 {level=1}
1. Liệt kê các nhân tử bất biến của sáu nhóm abel cấp $72$.
2. Nhóm nào trong số đó là $\mathbb{Z}/4 \oplus \mathbb{Z}/18$, và nhóm nào là $\mathbb{Z}/6 \oplus \mathbb{Z}/12$?
3. Đếm số phần tử cấp $2$ và cấp $3$ trong mỗi nhóm.
:::

::: exercise exr:pidm-relations-two {level=1}
Tìm nhóm abel có các phần tử sinh $e_1, e_2$ và các quan hệ $2e_1 + 4e_2 = 0$ và $6e_1 + 2e_2 = 0$.
:::

::: exercise exr:pidm-hermite-two {level=1}
Tìm dạng chuẩn Hermite của $\begin{pmatrix} 3 & 6 & 9 \\ 4 & 5 & 6 \end{pmatrix}$. Vectơ $(1, 2, 3)$ có thuộc nhóm con của $\mathbb{Z}^3$ sinh bởi các hàng không?
:::

::: exercise exr:pidm-cycle-four {level=1}
Lấy chu trình $C_4$ với các đỉnh $1, 2, 3, 4$ theo thứ tự và đỉnh hút $4$.

1. Liệt kê tám cấu hình ổn định trên các đỉnh $1, 2, 3$.
2. Chạy phép thử của @def:pidm-recurrent trên $(0, 1, 1)$, trên $(1, 0, 0)$ và trên $(0, 1, 0)$.
3. Tìm bốn cấu hình hồi quy.
:::

::: exercise exr:pidm-integer-solutions {level=2}
Tìm mọi nghiệm nguyên của $6x + 10y + 15z = 7$. Hãy cho một cơ sở của các nghiệm của $6x + 10y + 15z = 0$, và kiểm tra rằng đó là một cơ sở.
:::

::: exercise exr:pidm-square-diagonal {level=2}
Cho $G$ là hình vuông $1, 2, 3, 4$ với đường chéo $13$.

1. Viết ma trận Laplace $L$ và ma trận Laplace rút gọn $L_4$.
2. Tìm dạng chuẩn Smith của $L_4$ bằng các phép biến đổi, và kết luận rằng $K(G) \cong \mathbb{Z}/8$.
3. Tìm các cấu hình ổn định, và kiểm tra rằng có $8$ cấu hình trong số đó là hồi quy.
:::

::: exercise exr:pidm-jordan-four {level=2}
Với một ma trận phức $A$ cỡ $4 \times 4$, dạng chuẩn Smith của $xI - A$ là $\operatorname{diag}(1, 1, x - 2, (x - 2)(x - 3)^2)$.

1. Tìm đa thức đặc trưng và đa thức tối tiểu của $A$.
2. Tìm dạng hữu tỉ và dạng Jordan của $A$.
3. Tìm hạng của $A - 2I$ và của $A - 3I$.
:::

::: exercise exr:pidm-repeated-root {level=2}
Tìm nghiệm tổng quát của $a_{n+3} = -a_{n+2} + a_{n+1} + a_n$, và nghiệm với $a_0 = 1$, $a_1 = 0$, $a_2 = 3$.
:::

::: exercise exr:pidm-system-ode {level=2}
Cho $A = \begin{pmatrix} 1 & 1 \\ -1 & 3 \end{pmatrix}$.

1. Tìm dạng Jordan của $A$.
2. Dùng @prop:pidm-exp-jordan để cho biết những hàm nào xuất hiện trong các nghiệm của $x' = Ax$.
3. Tìm nghiệm với $x(0) = (1, 0)$, và kiểm tra lại nghiệm đó.
:::

::: exercise exr:pidm-compute {level=2 compute=true}
Bánh xe $W_n$ là chu trình $C_n$ cùng với một đỉnh nữa nối với cả $n$ đỉnh của chu trình.

1. Dùng `examples/A6/pidwork`, hoặc một chương trình của riêng bạn, để tính các nhân tử bất biến của $K(W_n)$ với $n = 3, \dots, 12$.
2. So sánh các số nhận được với các số Fibonacci $F_n$ và các số Lucas $L_n$ ($F_1 = F_2 = 1$, $L_1 = 1$, $L_2 = 3$), và dự đoán $K(W_n)$ trong hai trường hợp $n$ lẻ và chẵn.
:::

::: exercise exr:pidm-lean {level=2 lean=true}
Trong Mathlib, `ZMod.chineseRemainder` nhận một chứng minh rằng $m$ và $n$ nguyên tố cùng nhau và cho một đẳng cấu vành `ZMod (m * n) ≃+* ZMod m × ZMod n`. Chứng minh rằng $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ như các vành.

```lean
example : ZMod 6 ≃+* ZMod 2 × ZMod 3 :=
  sorry
```
:::

::: exercise exr:pidm-hermite-count {level=3}
1. Dùng @thm:pidm-hermite để chứng minh rằng các nhóm con chỉ số $N$ của $\mathbb{Z}^3$ tương ứng với các ma trận cỡ $3 \times 3$ ở dạng chuẩn Hermite có $\det = N$.
2. Chứng minh rằng $\mathbb{Z}^3$ có $p^2 + p + 1$ nhóm con chỉ số $p$, với $p$ là một số nguyên tố.
3. Liệt kê bảy nhóm con chỉ số $2$.
:::

::: exercise exr:pidm-local-global {level=3}
Cho $A$ là một ma trận nguyên cỡ $m \times n$ và $b \in \mathbb{Z}^m$. Chứng minh rằng $Ax = b$ có nghiệm trong $\mathbb{Z}^n$ khi và chỉ khi $Ax \equiv b \pmod N$ có nghiệm với mọi $N \geq 2$. Hãy cho một ví dụ trong đó $Ax = b$ có nghiệm hữu tỉ nhưng không có nghiệm nguyên.
:::

::: exercise exr:pidm-critical-tree {level=3}
Cho $T$ là một cây có ít nhất hai đỉnh, và $q$ là một đỉnh. Cho $u \neq q$ là một lá, với đỉnh kề $w$.

1. Chứng minh rằng một phép biến đổi cột và một phép biến đổi hàng biến $L_q(T)$ thành $(1) \oplus L_q(T - u)$.
2. Suy ra $K(T) = 0$, nên $T$ có đúng một cấu hình hồi quy. Chứng minh rằng cấu hình đó đặt $\deg v - 1$ chip lên mỗi $v \neq q$.
:::

::: exercise exr:pidm-recurrence-module {level=3}
Cho $f = x^d + c_{d-1}x^{d-1} + \dots + c_0$ trên một trường $k$.

1. Cho $u \in S_f$ là nghiệm với $u_0 = \dots = u_{d-2} = 0$ và $u_{d-1} = 1$. Chứng minh rằng $u, x \cdot u, \dots, x^{d-1} \cdot u$ là một cơ sở của $S_f$ trên $k$.
2. Suy ra rằng $g \mapsto g \cdot u$ cho một đẳng cấu $k[x]/(f) \cong S_f$ giữa các $k[x]$-môđun.
3. Suy ra rằng linh hóa tử của $S_f$ là $(f)$.
:::

::: exercise exr:pidm-hermite1851 {level=4 source=hermite1851}
Hermite đã đưa một hệ các dạng tuyến tính với hệ số nguyên về một hệ tam giác, và dạng của @def:pidm-hermite-form mang tên ông.

1. Chứng minh rằng số nhóm con chỉ số $N$ của $\mathbb{Z}^n$ bằng tổng của $d_2 d_3^2 \cdots d_n^{n-1}$ lấy trên các phân tích có thứ tự $N = d_1 d_2 \cdots d_n$ với các $d_i$ dương.
2. Kiểm tra rằng với $n = 2$, tổng này là tổng các ước của $N$, như trong @prop:snf-sublattice-count.
3. Chứng minh rằng $\mathbb{Z}^3$ có $1 + p + 2p^2 + p^3 + p^4$ nhóm con chỉ số $p^2$, số này bằng $35$ khi $p = 2$.
:::

::: exercise exr:pidm-sandpile {level=4 source=dhar1990}
Cho $G$ là một đồ thị liên thông với đỉnh hút $q$, và cho $\beta_v$ là số cạnh từ $v$ đến $q$.

1. Chứng minh rằng việc bắn mỗi đỉnh $v \neq q$ một lần biến $c$ thành $c - \beta$. Suy ra một cấu hình hồi quy $c$ là kết quả của phép ổn định hóa $c + \beta$.
2. Chứng minh rằng việc bắn một đỉnh không làm thay đổi lớp kề của $c$ trong $\mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$.
3. Trên $C_4$ với đỉnh hút $4$, chứng minh rằng $(1, 0, 1)$ là cấu hình hồi quy trong lớp kề của $0$, và rằng $c \mapsto c_1 + 2c_2 + 3c_3 \bmod 4$ ánh xạ bốn cấu hình hồi quy lên $\mathbb{Z}/4$.
4. Đọc chứng minh của @thm:pidm-recurrent-group trong [@biggs1999], và kiểm tra nó trên $K_3$ với đỉnh hút $3$.
:::
