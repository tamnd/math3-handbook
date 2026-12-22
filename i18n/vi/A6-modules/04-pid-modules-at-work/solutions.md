---
title: Lời giải
source: content/A6-modules/04-pid-modules-at-work/solutions.md
source_hash: "e512fa7f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pidm-by-hand
1. $\operatorname{diag}(2, 12)$, với $P = \begin{pmatrix} 1 & 1 \\ 3 & 2 \end{pmatrix}$ và $Q = \begin{pmatrix} -1 & 3 \\ 1 & -2 \end{pmatrix}$. Cả hai đều có định thức $-1$, và $P \operatorname{diag}(4, 6) Q = \operatorname{diag}(2, 12)$.
2. Ước chung lớn nhất của các phần tử là $\Delta_1 = 2$. Các định thức con cấp $2 \times 2$ là $4$, $8$ và $8$, nên $\Delta_2 = 4$ và $d_2 = 4/2 = 2$. Dạng chuẩn là $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}$.
3. Có. Các phần tử trên đường chéo đều monic và $x - 1$ chia hết $(x - 1)^2$.
:::

::: answer chk:pidm-abelian
1. Dùng $e_3 = -e_1 - e_2$. Khi đó $6e_3 = 0$ cho $6e_1 + 6e_2 = 0$, tức là $2e_2 = 0$, vì $6e_1 = 0$ và $4e_2 = 0$. Vậy nhóm là $\langle e_1, e_2 \mid 2e_1, 2e_2 \rangle = \mathbb{Z}/2 \oplus \mathbb{Z}/2$, và dạng chuẩn Smith của ma trận quan hệ cỡ $3 \times 4$ là $\operatorname{diag}(1, 2, 2)$ kèm thêm một cột số không.
2. $(16)$, $(2, 8)$, $(4, 4)$, $(2, 2, 4)$ và $(2, 2, 2, 2)$, mỗi nhóm ứng với một phân hoạch của $4$.
3. Các phần tử có cấp chia hết $2$ lập thành $(\mathbb{Z}/2)^3$, nên có $7$ phần tử cấp $2$. Chỉ có $\mathbb{Z}/30$ có phần tử cấp $5$, và nó có $4$ phần tử như vậy.
:::

::: answer chk:pidm-hermite
1. Hàng $(6, 4) - (4, 6) = (2, -2)$ và $(4, 6) - 2(2, -2) = (0, 10)$ sinh ra cùng một nhóm con. Rút gọn $-2$ theo môđun $10$: $\begin{pmatrix} 2 & 8 \\ 0 & 10 \end{pmatrix}$.
2. Có. $(3, 4) - 3(1, 2) = (0, -2)$, và $(1, 2) + (0, -2) = (1, 0)$, nên cả hai cặp có cùng dạng Hermite $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$.
3. Chia cho $2$: $2x + 3y = 5$, với nghiệm $(1, 1)$ và hạt nhân sinh bởi $(3, -2)$. Vậy $x = 1 + 3t$, $y = 1 - 2t$, $t \in \mathbb{Z}$.
:::

::: answer chk:pidm-critical
1. Với các đỉnh $1, 2, 3$ xếp thành một hàng và $q = 3$, ma trận $L_q = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$ có định thức $1$, nên $K = 0$.
2. $L_q = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, với định thức $3$. Cả hai đỉnh đều có bậc $2$, nên các cấu hình ổn định là $(0, 0)$, $(1, 0)$, $(0, 1)$ và $(1, 1)$. Phép thử cộng thêm $(1, 1)$. Từ $(1, 1)$ ta được $(2, 2)$, rồi $(0, 3)$, rồi $(1, 1)$, và mỗi đỉnh bắn một lần. Từ $(0, 1)$ ta được $(1, 2)$, $(2, 0)$, $(0, 1)$. Trường hợp $(1, 0)$ cũng vậy, còn $(0, 0)$ cho $(1, 1)$, là cấu hình ổn định. Vậy có $3$ cấu hình hồi quy, đúng bằng $|K(K_3)| = 3$.
3. Bắn $v$ làm $c$ thay đổi một lượng $-Le_v$, nên bắn mọi đỉnh làm nó thay đổi một lượng $-L\mathbf{1} = 0$, vì tổng mỗi hàng của $L$ bằng $0$.
:::

::: answer chk:pidm-canonical
1. $xI - J_2(5) = \begin{pmatrix} x - 5 & -1 \\ 0 & x - 5 \end{pmatrix}$ có $\Delta_1 = 1$ và $\Delta_2 = (x - 5)^2$, nên dạng chuẩn của nó là $\operatorname{diag}(1, (x - 5)^2)$. Ma trận $xI - 5I = \operatorname{diag}(x - 5, x - 5)$ đã ở dạng Smith. Hai dạng chuẩn khác nhau, nên hai ma trận không đồng dạng.
2. Dạng hữu tỉ là $C(x) \oplus C(x^2) = (0) \oplus \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, và dạng Jordan là $J_1(0) \oplus J_2(0)$.
3. Không. Các nhân tử bất biến theo thứ tự thì chia hết nhau, mà $x - 1$ không chia hết $(x - 2)^2$.
:::

::: answer chk:pidm-recurrences
1. $x^2 - 6x + 9 = (x - 3)^2$, nên $a_n = (c_0 + c_1n)3^n$. Khi đó $c_0 = 1$ và $3(1 + c_1) = 6$, nên $a_n = (1 + n)3^n$.
2. Phương trình là $(D - 1)^3g = 0$, với cơ sở $e^t$, $te^t$, $t^2e^t$.
3. Các tổ hợp của $e^t$ và $te^t$.
:::

::: answer chk:pidm-beyond
1. $r = xy + y^2$ và $s = -x^2$.
2. Không, và có. Một phần tử sinh của $(2, x)$ sẽ chia hết $2$ và $x$, nên nó phải là $\pm 1$, nhưng mọi phần tử của $(2, x)$ đều có hệ số tự do chẵn. Vậy iđêan này không phải là iđêan chính, và chứng minh của @prop:pidm-xy-not-free vẫn đúng trong miền $\mathbb{Z}[x]$.
3. Với $a = p/2^m$ và $b = r/2^n$ khác không, $2^mr \cdot a = pr = 2^np \cdot b \neq 0$. Vậy hai nhóm con khác không bất kỳ đều giao nhau, và $\mathbb{Z}[\tfrac12]$ không phân tích được. Nó không cyclic, vì $\mathbb{Z}c$ không chứa $c/2$.
:::

## Bài tập

::: solution exr:pidm-smith-three
Trừ hai lần cột $1$ khỏi cột $2$ và cột $3$, rồi cộng $3$ lần hàng $1$ vào hàng $2$ và trừ $5$ lần hàng $1$ khỏi hàng $3$. Ta được $(2) \oplus \begin{pmatrix} 18 & 24 \\ -24 & -36 \end{pmatrix}$. Trong khối này, trừ cột $1$ khỏi cột $2$ rồi đổi chỗ hai cột: $\begin{pmatrix} 6 & 18 \\ -12 & -24 \end{pmatrix}$. Trừ $3$ lần cột $1$ khỏi cột $2$ và cộng hai lần hàng $1$ vào hàng $2$: $\operatorname{diag}(6, 12)$. Vậy dạng chuẩn là $\operatorname{diag}(2, 6, 12)$. Kiểm tra bằng định thức con: mọi phần tử đều chẵn và có phần tử bằng $2$, nên $\Delta_1 = 2$; ước chung lớn nhất của các định thức con cấp $2 \times 2$ là $\Delta_2 = 12 = 2 \cdot 6$; và $|\det| = 144 = 2 \cdot 6 \cdot 12$. Nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/12$, có cấp $144$.
:::

::: solution exr:pidm-order-72
1. $72 = 2^3 \cdot 3^2$. Các phân hoạch $3$, $2 + 1$, $1 + 1 + 1$ của số mũ của $2$ và $2$, $1 + 1$ của số mũ của $3$ cho $(72)$, $(2, 36)$, $(2, 2, 18)$, $(3, 24)$, $(6, 12)$, $(2, 6, 6)$.
2. $\mathbb{Z}/4 \oplus \mathbb{Z}/18 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/9$, tức là $(2, 36)$. Nhóm $\mathbb{Z}/6 \oplus \mathbb{Z}/12$ là $(6, 12)$.
3. Một nhóm có $s$ nhân tử bất biến chẵn thì có $2^s - 1$ phần tử cấp $2$, và một nhóm có $t$ nhân tử chia hết cho $3$ thì có $3^t - 1$ phần tử cấp $3$. Theo thứ tự ở phần 1, số phần tử cấp $2$ là $1, 3, 7, 1, 3, 7$, và số phần tử cấp $3$ là $2, 2, 2, 8, 8, 8$.
:::

::: solution exr:pidm-relations-two
Ma trận quan hệ $\begin{pmatrix} 2 & 6 \\ 4 & 2 \end{pmatrix}$, với mỗi quan hệ một cột, có $\Delta_1 = 2$ và $|\det| = 20$, nên dạng chuẩn của nó là $\operatorname{diag}(2, 10)$ và nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

::: solution exr:pidm-hermite-two
Hàng $2$ trừ hàng $1$ là $(1, -1, -3)$, và hàng $1$ trừ $3$ lần hàng này là $(0, 9, 18)$. Cộng $(0, 9, 18)$ vào $(1, -1, -3)$ để phần tử nằm trên phần tử trụ $9$ thuộc $[0, 9)$: $H = \begin{pmatrix} 1 & 8 & 15 \\ 0 & 9 & 18 \end{pmatrix}$. Nếu $(1, 2, 3) = a(1, 8, 15) + b(0, 9, 18)$, thì $a = 1$ và $9b = -6$, phương trình này không có nghiệm nguyên. Vậy $(1, 2, 3)$ không thuộc nhóm con đó.
:::

::: solution exr:pidm-cycle-four
1. Các đỉnh $1, 2, 3$ có bậc $2$, nên các cấu hình ổn định là tám vectơ trong $\{0, 1\}^3$.
2. Phép thử cộng thêm $\beta = (1, 0, 1)$. Từ $(0, 1, 1)$: $(1, 1, 2)$; đỉnh $3$ bắn, được $(1, 2, 0)$; đỉnh $2$ bắn, được $(2, 0, 1)$; đỉnh $1$ bắn, được $(0, 1, 1)$. Mỗi đỉnh bắn một lần, nên $(0, 1, 1)$ là hồi quy. Từ $(1, 0, 0)$: $(2, 0, 1)$, rồi $(0, 1, 1)$, và các đỉnh $2, 3$ không bao giờ bắn. Từ $(0, 1, 0)$: $(1, 1, 1)$, là cấu hình ổn định. Cả hai cấu hình này đều không hồi quy.
3. Tương tự, $(1, 1, 1)$, $(0, 1, 1)$, $(1, 0, 1)$, $(1, 1, 0)$ là hồi quy, còn các cấu hình có hai hoặc ba đỉnh rỗng thì không.
:::

::: solution exr:pidm-integer-solutions
$6 + 10 - 15 = 1$, nên $(7, 7, -7)$ là một nghiệm. Nếu $6a + 10b + 15c = 0$, thì $5 \mid 6a$, nên $a = 5s$. Khi đó $6s + 2b + 3c = 0$, nên $c$ chẵn, $c = -2t$, và $b = 3t - 3s$. Vậy $(a, b, c) = s(5, -3, 0) + t(0, 3, -2)$, với $s, t$ duy nhất, và hai vectơ này là một cơ sở. Các nghiệm là $(7, 7, -7) + s(5, -3, 0) + t(0, 3, -2)$ với $s, t \in \mathbb{Z}$.
:::

::: solution exr:pidm-square-diagonal
1. Các bậc là $3, 2, 3, 2$, và $L_4 = \begin{pmatrix} 3 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 3 \end{pmatrix}$.
2. Đổi chỗ hàng $1$ và hàng $2$, cộng $3$ lần hàng $1$ mới vào hàng $2$ và trừ nó khỏi hàng $3$, rồi khử hàng $1$ bằng các phép biến đổi cột. Ta được $(-1) \oplus \begin{pmatrix} 5 & -4 \\ -3 & 4 \end{pmatrix}$. Cộng hàng $2$ vào hàng $1$ của khối: $\begin{pmatrix} 2 & 0 \\ -3 & 4 \end{pmatrix}$, rồi cộng hàng $1$ vào hàng $2$: $\begin{pmatrix} 2 & 0 \\ -1 & 4 \end{pmatrix}$. Đổi chỗ hai hàng, cộng hai lần hàng $1$ vào hàng $2$ và cộng $4$ lần cột $1$ vào cột $2$: $\operatorname{diag}(-1, 8)$. Sau khi chỉnh dấu, dạng chuẩn là $\operatorname{diag}(1, 1, 8)$, nên $K(G) \cong \mathbb{Z}/8$.
3. Có $3 \cdot 2 \cdot 3 = 18$ cấu hình ổn định. Phép thử cộng thêm $\beta = (1, 0, 1)$, và các cấu hình hồi quy là $(0, 1, 2)$, $(1, 0, 2)$, $(1, 1, 2)$, $(2, 0, 1)$, $(2, 0, 2)$, $(2, 1, 0)$, $(2, 1, 1)$, $(2, 1, 2)$. Các kiểm thử của `examples/A6/pidwork` đếm các cấu hình này.
:::

::: solution exr:pidm-jordan-four
1. Đa thức đặc trưng là tích $(x - 2)^2(x - 3)^2$, và đa thức tối tiểu là nhân tử cuối $(x - 2)(x - 3)^2$.
2. Dạng hữu tỉ là $C(x - 2) \oplus C(x^3 - 8x^2 + 21x - 18)$. Các ước sơ cấp là $x - 2$, $x - 2$, $(x - 3)^2$, nên dạng Jordan là $J_1(2) \oplus J_1(2) \oplus J_2(3)$.
3. $A - 2I$ bằng $0$ trên hai khối $J_1(2)$ và khả nghịch trên $J_2(3)$, nên hạng của nó là $2$. $A - 3I$ khả nghịch trên các khối ứng với $2$ và có hạng $1$ trên $J_2(3)$, nên hạng của nó là $3$.
:::

::: solution exr:pidm-repeated-root
$f = x^3 + x^2 - x - 1 = (x - 1)(x + 1)^2$. Theo @thm:pidm-recurrence, $a_n = c_0 + (c_1 + c_2n)(-1)^n$. Các giá trị đầu cho $c_0 + c_1 = 1$, $c_0 - c_1 - c_2 = 0$, $c_0 + c_1 + 2c_2 = 3$, nên $c_2 = 1$, $c_0 = 1$, $c_1 = 0$, và $a_n = 1 + n(-1)^n$: $1, 0, 3, -2, 5, \dots$ Hệ thức cho $a_3 = -3 + 0 + 1 = -2$.
:::

::: solution exr:pidm-system-ode
1. $\chi_A = x^2 - 4x + 4 = (x - 2)^2$ và $A - 2I = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix} \neq 0$, nên dạng Jordan là $J_2(2)$.
2. $m_A = (x - 2)^2$, nên các tọa độ là tổ hợp của $e^{2t}$ và $te^{2t}$.
3. $e^{tA} = e^{2t}(I + t(A - 2I))$, vì $(A - 2I)^2 = 0$. Vậy $x(t) = e^{2t}(1 - t, -t)$. Kiểm tra: $x' = e^{2t}(1 - 2t, -1 - 2t)$ và $Ax = e^{2t}\bigl((1 - t) - t, -(1 - t) - 3t\bigr)$, hai kết quả trùng nhau.
:::

::: solution exr:pidm-compute
Với $n = 3, \dots, 12$, chương trình cho các nhân tử bất biến $(4, 4)$, $(3, 15)$, $(11, 11)$, $(8, 40)$, $(29, 29)$, $(21, 105)$, $(76, 76)$, $(55, 275)$, $(199, 199)$, $(144, 720)$. Với $n$ lẻ, đó là $L_n, L_n$, và với $n$ chẵn, đó là $F_n, 5F_n$. Vậy $K(W_n) \cong (\mathbb{Z}/L_n)^2$ khi $n$ lẻ và $\mathbb{Z}/F_n \oplus \mathbb{Z}/5F_n$ khi $n$ chẵn, và trong cả hai trường hợp cấp của nhóm là $L_{2n} - 2$. Biggs đã chứng minh điều này với mọi $n$ [@biggs1999].
:::

::: solution exr:pidm-lean
Áp dụng `ZMod.chineseRemainder` với $m = 2$ và $n = 3$. Lean rút gọn `2 * 3` thành `6`, và `decide` chứng minh rằng $2$ và $3$ nguyên tố cùng nhau.

```lean
example : ZMod 6 ≃+* ZMod 2 × ZMod 3 :=
  ZMod.chineseRemainder (m := 2) (n := 3) (by decide)
```
:::

::: solution exr:pidm-hermite-count
1. Một nhóm con $\Lambda$ có chỉ số $N$ là tự do hạng $3$ (@thm:snf-submodule-free), và ma trận của một cơ sở có $|\det| = N$ (@prop:fab-index-det). Theo @thm:pidm-hermite, mọi ma trận như vậy của $\Lambda$ có chung một dạng Hermite $H$, và $\Lambda$ được sinh bởi các hàng của nó. Ở đây $H$ là ma trận tam giác trên với đường chéo dương $d_1, d_2, d_3$, nên $\det H = d_1d_2d_3 = N$.
2. Phía trên phần tử trụ $d_j$ có $j - 1$ phần tử, mỗi phần tử thuộc $[0, d_j)$. Với $N = p$, các đường chéo $(p, 1, 1)$, $(1, p, 1)$, $(1, 1, p)$ cho $1$, $p$ và $p^2$ ma trận.
3. Đó là $\{x : x_1 \text{ chẵn}\}$ và sáu nhóm con $\{x : x_3 \equiv ax_1 + bx_2 \pmod 2\}$ và $\{x : x_2 \equiv ax_1 \pmod 2\}$, mỗi nhóm ứng với một cặp $(a, b)$ và một giá trị $a$. Gộp lại, chúng là hạt nhân của bảy ánh xạ khác không $\mathbb{Z}^3 \to \mathbb{Z}/2$.
:::

::: solution exr:pidm-local-global
Một nghiệm nguyên là một nghiệm theo môđun mọi $N$. Ngược lại, gọi $D = PAQ$ là dạng Smith và $c = Pb$. Vì $P$ và $Q$ khả nghịch theo môđun $N$, phương trình $Ax \equiv b$ có nghiệm theo môđun $N$ khi và chỉ khi $Dy \equiv c$ có nghiệm. Nếu $Ax = b$ không có nghiệm nguyên, thì @thm:pidm-integer-systems cho một $i \leq r$ với $d_i \nmid c_i$, hoặc một $i > r$ với $c_i \neq 0$. Trong trường hợp đầu, hàng $i$ theo môđun $N = d_i$ có dạng $0 \equiv c_i$, điều này sai. Trong trường hợp sau, lấy $N = |c_i| + 1$, và hàng $i$ có dạng $0 \equiv c_i$, điều này cũng sai. Phương trình $2x = 1$ có nghiệm hữu tỉ $\tfrac12$, không có nghiệm nguyên, và không có nghiệm theo môđun $2$.
:::

::: solution exr:pidm-critical-tree
1. Hàng $u$ của $L_q$ có $1$ ở vị trí $u$ và, nếu $w \neq q$, có $-1$ ở vị trí $w$. Nếu $w = q$, hàng và cột $u$ đã là $(1)$ và các số không. Nếu $w \neq q$, cộng cột $u$ vào cột $w$, rồi cộng hàng $u$ vào hàng $w$. Hàng và cột $u$ trở thành $(1)$ và các số không, và phần tử ở vị trí $(w, w)$ trở thành $\deg w - 1$, tức là bậc của $w$ trong $T - u$. Phần còn lại là $L_q(T - u)$.
2. Quy nạp theo số đỉnh, $L_q(T)$ có dạng Smith là $I$: với cây có một cạnh, $L_q = (1)$. Vậy $K(T) = 0$ và, theo @thm:pidm-recurrent-group, $T$ có một cấu hình hồi quy. Cấu hình $m$ với $m_v = \deg v - 1$ là hồi quy. Sau khi cộng thêm $\beta$, các đỉnh bắn theo thứ tự khoảng cách đến $q$, bắt đầu từ các đỉnh kề của $q$. Thật vậy, mỗi đỉnh nhận một chip từ đỉnh kề gần $q$ hơn nó và khi đó có $\deg v$ chip. Mỗi đỉnh bắn một lần.
:::

::: solution exr:pidm-recurrence-module
1. $(x^j \cdot u)_i = u_{i+j}$. Với $i, j < d$, giá trị này bằng $0$ khi $i + j < d - 1$ và bằng $1$ khi $i + j = d - 1$. Vậy ma trận cỡ $d \times d$ gồm $d$ số hạng đầu của $u, x \cdot u, \dots, x^{d-1} \cdot u$ có các số $1$ trên đường chéo phụ và các số $0$ ở phía trên đường chéo đó, nên định thức của nó là $\pm 1$ và nó khả nghịch. Một dãy trong $S_f$ được xác định bởi $d$ số hạng đầu của nó, nên $d$ vectơ này là một cơ sở.
2. Ánh xạ $g \mapsto g \cdot u$ là $k[x]$-tuyến tính và, theo phần 1, là toàn ánh lên $S_f$. Nó triệt tiêu $f$, vì $u \in S_f$, nên nó phân tích qua $k[x]/(f)$. Cả hai không gian đều có số chiều $d$, nên ánh xạ $k[x]/(f) \to S_f$ là một đẳng cấu.
3. Linh hóa tử của $k[x]/(f)$ là $(f)$.
:::

::: solution exr:pidm-hermite1851
1. Như trong @exr:pidm-hermite-count, các nhóm con có chỉ số $N$ tương ứng với các dạng Hermite cỡ $n \times n$ có đường chéo $d_1, \dots, d_n$ và $d_1 \cdots d_n = N$. Cột $j$ có $j - 1$ phần tử tự do phía trên phần tử trụ, mỗi phần tử có $d_j$ giá trị. Vậy đường chéo $(d_1, \dots, d_n)$ cho $d_2 d_3^2 \cdots d_n^{n-1}$ dạng.
2. Với $n = 2$, tổng là $\sum_{d_1d_2 = N} d_2 = \sigma(N)$.
3. Các đường chéo có tích $p^2$ là $(p^2, 1, 1)$, $(1, p^2, 1)$, $(1, 1, p^2)$, $(p, p, 1)$, $(p, 1, p)$, $(1, p, p)$, với số dạng tương ứng $1$, $p^2$, $p^4$, $p$, $p^2$, $p \cdot p^2$. Tổng là $1 + p + 2p^2 + p^3 + p^4$, và $1 + 2 + 8 + 8 + 16 = 35$.
:::

::: solution exr:pidm-sandpile
1. Đỉnh $v$ mất $\deg v$ chip và nhận một chip từ mỗi đỉnh kề khác $q$, tức là nhận $\deg v - \beta_v$ chip. Vậy $c$ trở thành $c - \beta$. Nếu $c$ là hồi quy, phép ổn định hóa của $c + \beta$ bắn mỗi đỉnh một lần và kết thúc ở $c + \beta - \beta = c$.
2. Bắn $v \neq q$ trừ cột $v$ của $L_q$ khỏi $c$; chip gửi đến $q$ không nằm trong $c$.
3. Cấu hình $(1, 0, 1)$ có một đỉnh rỗng, nên nó là hồi quy theo @exr:pidm-cycle-four, và $(1, 0, 1) = L_q(1, 1, 1)$. Ánh xạ $\varphi(c) = c_1 + 2c_2 + 3c_3$ triệt tiêu các cột $(2, -1, 0)$, $(-1, 2, -1)$, $(0, -1, 2)$ theo môđun $4$, và nó nhận các giá trị $0, 1, 2, 3$ tại $(1, 0, 1)$, $(0, 1, 1)$, $(1, 1, 1)$, $(1, 1, 0)$.
4. Trên $K_3$, ánh xạ $c \mapsto c_1 + 2c_2 \bmod 3$ triệt tiêu các cột của $L_q$, và nó nhận các giá trị $0, 2, 1$ tại các cấu hình hồi quy $(1, 1)$, $(0, 1)$, $(1, 0)$ của @chk:pidm-critical, mỗi cấu hình nằm trong một lớp kề.
:::
