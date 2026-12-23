---
title: "Đồng nhất thức MacWilliams"
source: content/D5-coding-theory/10-macwilliams/03-macw-identity.md
source_hash: "e2745ef8"
translator: agent
reviewed_by: ""
---

Mã đơn hình độ dài 7 có đa thức trọng số $x^7 + 7x^3y^4$, và mã đối ngẫu của nó, mã Hamming, có $x^7 + 7x^4y^3 + 7x^3y^4 + y^7$. Theo định lý sau, đa thức thứ nhất xác định đa thức thứ hai.

::: theorem thm:macw-identity (Đồng nhất thức MacWilliams)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$. Khi đó
$$ W_{C^{\perp}}(x, y) = \frac{1}{|C|} \, W_C\bigl( x + (q - 1)y, \; x - y \bigr) . $$ {#eq:macw-identity}
Đây là **đồng nhất thức MacWilliams**.
:::

::: proof
Cho $\chi$ là một đặc trưng cộng tính không tầm thường của $\mathbb{F}_q$, và đặt $f(v) = x^{n - \operatorname{wt}(v)} y^{\operatorname{wt}(v)}$ với $v \in \mathbb{F}_q^n$. Ta tính
$$ S = \sum_{u \in C} \sum_{v \in \mathbb{F}_q^n} \chi(u \cdot v) \, f(v) $$ {#eq:macw-double-sum}
theo hai cách. Trước hết lấy tổng theo $u$. Theo @prop:macw-code-sum, chỉ còn lại các từ $v \in C^{\perp}$, mỗi từ với thừa số $|C|$. Vậy $S = |C| \, W_{C^{\perp}}(x, y)$.

Bây giờ cố định $u$ và lấy tổng theo $v$. Đặt $g(0) = x$ và $g(b) = y$ với $b \ne 0$. Khi đó $f(v) = \prod_j g(v_j)$ và $\chi(u \cdot v) = \prod_j \chi(u_j v_j)$, nên
$$ \sum_{v \in \mathbb{F}_q^n} \chi(u \cdot v) f(v) = \prod_{j=1}^{n} \Bigl( \sum_{b \in \mathbb{F}_q} \chi(u_j b) \, g(b) \Bigr) = \bigl( x + (q - 1)y \bigr)^{n - \operatorname{wt}(u)} (x - y)^{\operatorname{wt}(u)} . $$ {#eq:macw-word-transform}
Ở đây thừa số bằng $x + (q - 1)y$ nếu $u_j = 0$. Nếu $u_j \ne 0$ thì $u_j b$ chạy khắp $\mathbb{F}_q$ cùng với $b$. Theo @prop:macw-character-sum, các giá trị $\chi(u_j b)$ với $b \ne 0$ có tổng bằng $-1$, và thừa số bằng $x - y$. Tổng theo $u \in C$ là $W_C(x + (q - 1)y, x - y)$.
:::

::: lean thm:macw-identity
:::

Với $C = \{0\}$, công thức cho $(x + (q - 1)y)^n$, là đa thức trọng số của toàn không gian. Áp dụng phép thế hai lần cho $(qx, qy)$, và $W_C(qx, qy) = q^n W_C(x, y)$. Điều này phù hợp với $(C^{\perp})^{\perp} = C$ và $|C| \, |C^{\perp}| = q^n$.

::: example ex:macw-hamming (Các mã Hamming)
Mọi từ khác không của mã đơn hình số chiều $r$ trên $\mathbb{F}_q$ đều có trọng số $q^{r-1}$ (@thm:hgol-simplex-weights). Vậy đa thức trọng số của $\operatorname{Ham}(r, q)$ là
$$ \frac{1}{q^r} \Bigl[ \bigl( x + (q-1)y \bigr)^n + (q^r - 1) \bigl( x + (q-1)y \bigr)^{n - q^{r-1}} (x - y)^{q^{r-1}} \Bigr] . $$ {#eq:macw-hamming}
Với $q = 2$ và $r = 3$, đặt $x = 1$. Hệ số của $y^3$ trong $(1 + y)^7$ là 35, và trong $(1 + y)^3 (1 - y)^4 = (1 - y^2)^3 (1 - y)$ là 3. Vậy $A_3 = (35 + 7 \cdot 3)/8 = 7$. @fig:macw-dual-pair cho trường hợp $r = 4$. Với $r = 7$, ta tìm được $A_3 = 2667$ mà không cần liệt kê $2^{120}$ từ.
:::

::: figure fig:macw-dual-pair {fig=d5-macw-dual-pair width=1}
Bên trái: mã đơn hình độ dài 15 có 15 từ trọng số 8 và từ 0. Bên phải: mã đối ngẫu của nó, mã Hamming $[15, 11, 3]$, có 2048 từ.
:::

## Các trọng số của mã Golay

Với một mã tự đối ngẫu, đồng nhất thức là một điều kiện lên chính $W_C$. Với các mã Golay mở rộng, nó chỉ để lại một khả năng, khả năng mà Mục 3.5 và 3.6 đã tìm ra bằng máy tính.

::: proposition prop:macw-golay-weights (Các trọng số của các mã Golay mở rộng)
Các số khác không của các phân bố trọng số như sau.

1. Với $\mathcal{G}_{24}$: $A_0 = A_{24} = 1$, $A_8 = A_{16} = 759$ và $A_{12} = 2576$.
2. Với $\mathcal{G}_{12}$: $A_0 = 1$, $A_6 = 264$, $A_9 = 440$ và $A_{12} = 24$.
:::

::: proof
1. Theo @thm:hgol-golay24, mã này tự đối ngẫu, và các trọng số của nó nằm trong $0, 8, 12, 16, 24$. Mọi trọng số đều chẵn, nên từ $11\dots1$ trực giao với mọi từ mã, và nó thuộc $\mathcal{G}_{24}$. Cộng với từ này biến các từ trọng số $i$ thành các từ trọng số $24 - i$. Vậy $A_{24} = 1$, và với $a = A_8 = A_{16}$ ta có $A_{12} = 4094 - 2a$. Đặt $x = 1$ trong đồng nhất thức, và so sánh các hệ số của $y^2$. Trong $(1 + y)^{24-i} (1 - y)^i$, hệ số này là $\frac{1}{2}((24 - 2i)^2 - 24)$, tức là $276, 20, -12, 20, 276$ với $i = 0, 8, 12, 16, 24$. Mã không có từ nào trọng số 2. Vậy $0 = 2 \cdot 276 + 2 \cdot 20a - 12(4094 - 2a) = 64a - 48576$, và $a = 759$.

2. Theo @prop:hgol-ternary-self-dual và @thm:hgol-ternary-perfect, mã này tự đối ngẫu, với các trọng số nằm trong $0, 6, 9, 12$. Nó có $3^6 = 729$ từ và không có từ nào trọng số 1 hay 2. Các hệ số của $y$ và $y^2$ trong $(1 + 2y)^{12-i} (1 - y)^i$ là $24, 6, -3, -12$ và $264, 3, -6, 66$ với $i = 0, 6, 9, 12$. Vậy
$$ \begin{aligned} A_6 + A_9 + A_{12} &= 728 , \\ 24 + 6A_6 - 3A_9 - 12A_{12} &= 0 , \\ 264 + 3A_6 - 6A_9 + 66A_{12} &= 0 . \end{aligned} $$ {#eq:macw-g12}
Định thức của hệ này bằng $-729$, nên hệ có một nghiệm duy nhất, và các số ở trên là nghiệm đó.
:::

::: lean prop:macw-golay-weights
:::

@exr:macw-golay-punctured tìm các trọng số của $\mathcal{G}_{23}$ và $\mathcal{G}_{11}$ theo cùng cách này.

::: check chk:macw-identity
1. Cho $C$ là mã lặp nhị phân độ dài $n$. Đồng nhất thức cho biết gì về $C^{\perp}$, và đó là mã nào?
2. Một mã tuyến tính nhị phân $C$ có $W_C = x^4 + 2x^2y^2 + y^4$. Tính $W_{C^{\perp}}$. Có nhất thiết $C$ tự đối ngẫu không?
3. Chứng minh của @thm:macw-identity dùng tính tuyến tính của $C$ ở đâu?
:::
