---
title: Lời giải
source: content/A1-linear-algebra/04-spaces/solutions.md
source_hash: "671d8301"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:axioms
1. Đường thẳng $y = 2x$ đóng: $(a, 2a) + (b, 2b) = (a + b, 2(a + b))$ và $c(a, 2a) = (ca, 2(ca))$. Đường thẳng $y = 2x + 1$ thì không: $(0, 1) + (0, 1) = (0, 2)$ nằm ngoài nó, và $0(0, 1) = (0, 0)$ cũng vậy.
2. Theo các quy tắc 1 và 4, $(-\mathbf{v}) + \mathbf{v} = \mathbf{v} + (-\mathbf{v}) = \mathbf{0}$. Vậy $\mathbf{v}$ cộng với $-\mathbf{v}$ cho $\mathbf{0}$, và phần 2 của @prop:zero-unique, áp dụng cho vectơ $-\mathbf{v}$, cho $\mathbf{v} = -(-\mathbf{v})$.
3. Các quy tắc 1, 2, 5, 6 và 7 đúng. Mỗi tổng $(x, y) \oplus \mathbf{z}$ có thành phần thứ hai bằng 0, nên không có vectơ không khi $y \neq 0$: các quy tắc 3 và 4 bị vi phạm. Quy tắc 8 cũng bị vi phạm: $(1 + 1)(0, 1) = (0, 2)$, trong khi $1(0, 1) \oplus 1(0, 1) = (0, 0)$.
:::

::: answer chk:examples
1. $2 - 2x + 2x^3 - 3x + 3x^2 = 2 - 5x + 3x^2 + 2x^3$, với danh sách hệ số $(2, -5, 3, 2)$.
2. Một hàm số trên $\{a, b\}$ chính là cặp giá trị $(f(a), f(b))$ của nó, và các phép toán tác động lên từng giá trị. Vậy $\mathcal{F}(S)$ thực chất là $\mathbb{R}^2$.
3. Với các hệ số $\alpha$ và $\beta$, hai số hạng đầu cho $0\alpha + 2\beta = 1$ và $\alpha + \beta = 3$, nên $\beta = \tfrac12$ và $\alpha = \tfrac52$. Cả hai vế đều tuân theo @eq:fibonacci-rule và trùng nhau ở hai số hạng đầu, nên chúng trùng nhau ở mọi số hạng.
:::

::: answer chk:subspaces
1. Mặt phẳng $x + y + z = 0$ là một không gian con, đó là không gian null của $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$. Mặt phẳng $x + y + z = 1$ không chứa $\mathbf{0}$. Tập $xyz = 0$ chứa $(1, 1, 0)$ và $(0, 0, 1)$ nhưng không chứa tổng $(1, 1, 1)$ của chúng.
2. Có. Ma trận không có vết bằng 0, vết của $A + B$ là $\operatorname{tr} A + \operatorname{tr} B$, và vết của $cA$ là $c \operatorname{tr} A$.
3. Điều kiện $p(0) = p(1)$ là phương trình thuần nhất $p(0) - p(1) = 0$, nên nó cho một không gian con. Điều kiện $p(0) = 1$ thì không: đa thức không vi phạm nó.
:::

::: answer chk:span
1. $a(1, 0, 1) + b(0, 1, 1) = (a, b, a + b)$. Với $a = 1$ và $b = 2$, vectơ này là $(1, 2, 3)$, nên câu trả lời là có.
2. Có. $a(1 + x) + b(1 - x) = (a + b) + (a - b)x$ bằng $c_0 + c_1x$ khi $a = \tfrac12(c_0 + c_1)$ và $b = \tfrac12(c_0 - c_1)$. Đặc biệt, $x = \tfrac12(1 + x) - \tfrac12(1 - x)$.
3. Các tổ hợp có dạng $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$, nên ba ma trận này sinh ra không gian các ma trận đối xứng cỡ $2 \times 2$.
:::

::: answer chk:column-null
1. $N(A)$ là đường thẳng $\operatorname{span}((-1, 1))$, tức là $y = -x$, và $C(A)$ là đường thẳng $\operatorname{span}((1, 1))$, tức là $y = x$.
2. $N(A) = \{\mathbf{0}\}$, vì $A\mathbf{x} = \mathbf{0}$ cho $\mathbf{x} = A^{-1}\mathbf{0} = \mathbf{0}$, và $C(A) = \mathbb{R}^n$, vì $\mathbf{x} = A^{-1}\mathbf{b}$ là nghiệm của $A\mathbf{x} = \mathbf{b}$ với mọi $\mathbf{b}$.
3. Không: $2 - 3 + 4 = 3 \neq 0$.
:::

::: answer chk:sums
1. Trục $x$ nằm trong mặt phẳng $z = 0$. Vậy $U + W = W$ và $U \cap W = U$. Tổng không phải là tổng trực tiếp, vì $U \cap W \neq \{\mathbf{0}\}$.
2. Mỗi $p$ bằng $p(0) + (p - p(0))$, tổng của một hằng số và một đa thức có giá trị 0 tại 0. Một hằng số $c$ có $c = 0$ tại 0 là đa thức không, nên $U \cap W = \{0\}$ và $\mathcal{P}_2 = U \oplus W$.
3. $(3, 1) = (x - y)(1, 0) + y(1, 1)$ với $x = 3$, $y = 1$: hai phần là $(2, 0)$ và $(1, 1)$.
:::

::: answer chk:fields
1. $(1, 1, 0) + (0, 1, 1) = (1, 0, 1)$ và $(1, 0, 1) + (1, 0, 1) = (0, 0, 0)$.
2. $\{000, 111\}$ là một không gian con: nó chứa $000$, và $111 + 111 = 000$. Tập $\{000, 100, 010\}$ thì không, vì $100 + 010 = 110$ không thuộc nó.
3. Dữ liệu được đặt vào các vị trí 3, 5, 6, 7 thành $0, 0, 0, 1$, và $c_1 = c_2 = c_4 = 1$, nên từ mã là $1101001$. Nếu bit 2 bị đổi, từ nhận được $1001001$ có chữ số 1 ở các vị trí 1, 4, 7, và hội chứng là cột 1 cộng cột 4 cộng cột 7, tức là $(0, 1, 0)$, số 2.
:::

## Bài tập

::: solution exr:which-subspaces
1. Là không gian con: đó là không gian null của $\begin{bmatrix} 1 & -2 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, đường thẳng sinh bởi $(2, 1, 0)$.
2. Không phải không gian con. Tập này là hợp của hai đường thẳng $y = x$ và $y = -x$, và $(1, 1) + (1, -1) = (2, 0)$ không nằm trên đường nào. Điều kiện 2 bị vi phạm.
3. Là không gian con: không gian null của $\begin{bmatrix} 1 & -1 & 3 \end{bmatrix}$.
4. Không phải không gian con. Tập này chứa $(1, 0)$ và $(0, -1)$ nhưng không chứa $(1, -1)$. Điều kiện 2 bị vi phạm; các điều kiện 1 và 3 đúng.
5. Là không gian con. Mỗi điều kiện là một phương trình tuyến tính thuần nhất theo các hệ số, nên mỗi điều kiện cho một không gian con, và tập đã cho là giao của chúng (@prop:sum-intersection).
:::

::: solution exr:span-membership
1. $a(1, 0, 1) + b(1, 1, 2) = (a + b, b, a + 2b)$. Với $(3, 1, 5)$, hai thành phần đầu cho $b = 1$, $a = 2$, khi đó $a + 2b = 4 \neq 5$, nên vectơ này không thuộc bao tuyến tính. Với $(1, 2, 3)$, chúng cho $b = 2$, $a = -1$, và $a + 2b = 3$: vectơ này thuộc bao tuyến tính, dưới dạng $-(1, 0, 1) + 2(1, 1, 2)$.
2. $a(1 + x) + b(x - x^2) + c(1 + x^2) = (a + c) + (a + b)x + (c - b)x^2$. Các phương trình $a + c = 2$, $a + b = 3$, $c - b = -1$ có nghiệm $a = t$, $b = 3 - t$, $c = 2 - t$ với mọi $t$. Vậy đa thức thuộc bao tuyến tính, chẳng hạn dưới dạng $3(x - x^2) + 2(1 + x^2)$ với $t = 0$. Các hệ số không duy nhất, vì $1 + x^2 = (1 + x) - (x - x^2)$; Chương 5 nghiên cứu hiện tượng này.
3. $(x, y) = \tfrac12(x + y)(1, 1) + \tfrac12(x - y)(1, -1)$.
:::

::: solution exr:axioms-check
1. Phép cộng, vectơ không và các vectơ đối là của $\mathbb{R}^2$, nên các quy tắc 1 đến 4 đúng, và quy tắc 5 đúng vì $1 \ge 0$. Quy tắc 7 đúng: cả hai vế bằng $\mathbf{0}$ khi $c < 0$. Quy tắc 6 bị vi phạm: $((-1)(-1)) \odot \mathbf{v} = \mathbf{v}$, nhưng $(-1) \odot ((-1) \odot \mathbf{v}) = \mathbf{0}$. Quy tắc 8 bị vi phạm: $(1 + (-1)) \odot \mathbf{v} = \mathbf{0}$, nhưng $1 \odot \mathbf{v} + (-1) \odot \mathbf{v} = \mathbf{v}$.
2. Vectơ không là 1, vì $x \oplus 1 = x$, và vectơ đối của $x$ là $1/x$, vì $x \oplus (1/x) = 1$. Tích $xy$ và lũy thừa $x^c$ của các số dương đều dương. Tám quy tắc chính là các luật $xy = yx$, $(xy)z = x(yz)$, $x \cdot 1 = x$, $x \cdot (1/x) = 1$, $x^1 = x$, $x^{cd} = (x^d)^c$, $(xy)^c = x^cy^c$ và $x^{c+d} = x^cx^d$. Tất cả đều đúng, nên $V$ là một không gian vectơ.
3. Vectơ không là $-1$, vì $x \oplus (-1) = x$, và vectơ đối của $x$ là $-x - 2$. Đặt $\varphi(x) = x + 1$. Khi đó $\varphi(x \oplus y) = \varphi(x) + \varphi(y)$ và $\varphi(c \odot x) = c\varphi(x)$, nên các phép toán mới chính là các phép toán thông thường sau khi tịnh tiến 1 đơn vị. Mỗi quy tắc suy ra từ quy tắc tương ứng của số thực; chẳng hạn $(c + d) \odot x = (c + d)x + c + d - 1 = (c \odot x) \oplus (d \odot x)$. Vậy đây là một không gian vectơ.
:::

::: solution exr:null-column-small
1. $\operatorname{rref}(A) = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$ và $\mathbf{s} = (-2, 1)$. $C(A)$ là đường thẳng qua $(1, 3)$, có phương trình $3b_1 - b_2 = 0$.
2. $A$ đã ở dạng rút gọn, với $x_3$ tự do và $\mathbf{s} = (1, -2, 1)$. Có hai phần tử trụ, nên $C(A) = \mathbb{R}^2$ và không có phương trình nào.
3. Cả hai cột đều có phần tử trụ, nên $N(A) = \{\mathbf{0}\}$ và không có nghiệm đặc biệt. Khử trên $[A \mid \mathbf{b}]$ để lại hàng cuối $0 = b_1 - 2b_2 + b_3$, là phương trình của mặt phẳng $C(A)$.
:::

::: solution exr:f2-arithmetic
1. $(1, 0, 1, 1) + (1, 1, 0, 1) = (0, 1, 1, 0)$. Bao tuyến tính là $\{0000, 1100, 0110, 1010\}$.
2. Phép cộng: $0 + a = a$, $1 + 1 = 2$, $1 + 2 = 0$, $2 + 2 = 1$. Phép nhân: $0a = 0$, $1a = a$, $2 \cdot 2 = 1$. Các nghịch đảo là $1^{-1} = 1$ và $2^{-1} = 2$. Các quy tắc còn lại đúng vì chúng đúng cho số nguyên và số dư của một tổng hay một tích chỉ phụ thuộc vào các số dư, giống như với $\mathbb{F}_2$.
3. Có $3^2 = 9$ vectơ. Mỗi đường thẳng qua gốc tọa độ có dạng $\{\mathbf{0}, \mathbf{v}, 2\mathbf{v}\}$ với hai vectơ khác không, và 8 vectơ khác không chia thành $8/2 = 4$ đường thẳng.
:::

::: solution exr:sum-intersection-small
1. $(x, y, z) = (x, y - z, 0) + z(0, 1, 1)$, nên $U + W = \mathbb{R}^3$. Một vectơ $t(0, 1, 1)$ thuộc $U$ phải có $t = 0$, nên $U \cap W = \{\mathbf{0}\}$, và $\mathbb{R}^3 = U \oplus W$.
2. $W'$ là mặt phẳng $x - y + z = 0$. $U + W' = \mathbb{R}^3$, vì nó chứa $U$ và $(0, 1, 1)$. $U \cap W'$ được cho bởi $z = 0$ và $x = y$, là đường thẳng sinh bởi $(1, 1, 0)$. Tổng này không phải là tổng trực tiếp.
:::

::: solution exr:null-column-space
1. Các bước $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - 3R_1$ và $R_3 \to R_3 - R_2$ cho $\operatorname{rref}(A) = \begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. Các nghiệm đặc biệt là $\mathbf{s}_1 = (-2, 1, 0, 0)$ và $\mathbf{s}_2 = (-3, 0, 2, 1)$, và $N(A) = \operatorname{span}(\mathbf{s}_1, \mathbf{s}_2)$.
2. $C(A) = \operatorname{span}((1, 2, 3), (0, 1, 1))$, bao tuyến tính của các cột trụ. Cũng các bước đó trên $[A \mid \mathbf{b}]$ để lại $0 = -b_1 - b_2 + b_3$, nên $C(A)$ là mặt phẳng $b_1 + b_2 - b_3 = 0$.
3. $(1, 3, 4)$ thỏa mãn, vì $1 + 3 - 4 = 0$, còn $(1, 3, 5)$ thì không. Với $(1, 3, 4)$, ma trận mở rộng sau khi rút gọn có cột cuối là $(1, 1, 0)$, nên thuật toán trả về $\mathbf{x} = (1, 0, 1, 0)$, và $A\mathbf{x} = \mathbf{a}_1 + \mathbf{a}_3 = (1, 3, 4)$. Mọi nghiệm có dạng $(1, 0, 1, 0) + c_1\mathbf{s}_1 + c_2\mathbf{s}_2$.
:::

::: solution exr:recurrence-subspace
1. Dãy không tuân theo quy tắc. Nếu $\mathbf{a}$ và $\mathbf{b}$ tuân theo quy tắc thì $a_{k+2} + b_{k+2} = (a_{k+1} + b_{k+1}) + 2(a_k + b_k)$ và $ca_{k+2} = ca_{k+1} + 2ca_k$. Vậy $W$ là không gian con theo @thm:subspace-test.
2. Quy tắc cho $(1, r, r^2, \dots)$ là $r^{k+2} = r^{k+1} + 2r^k$. Với $k = 0$, đó là $r^2 = r + 2$, nên $r = 2$ hoặc $r = -1$, và khi đó mỗi phương trình bằng phương trình đầu nhân với $r^k$.
3. Một dãy thuộc $W$ được xác định bởi $a_0$ và $a_1$, vì quy tắc cho lần lượt từng số hạng còn lại. Tổ hợp $\alpha(2^k) + \beta((-1)^k)$ có $a_0 = \alpha + \beta = 0$ và $a_1 = 2\alpha - \beta = 3$, nên $\alpha = 1$ và $\beta = -1$. Do đó $a_k = 2^k - (-1)^k$, cho dãy $0, 3, 3, 9, 15, \dots$
:::

::: solution exr:matrix-subspaces
Ký hiệu $E_{ij}$ là ma trận có phần tử 1 ở vị trí $(i, j)$ và 0 ở mọi vị trí khác.

1. Là không gian con, sinh bởi $E_{11}$, $E_{12} + E_{21}$ và $E_{22}$.
2. Là không gian con, vì vết bảo toàn tổng và bội. Nó được sinh bởi $E_{11} - E_{22}$, $E_{12}$ và $E_{21}$.
3. Là không gian con, sinh bởi $E_{11}$, $E_{12}$ và $E_{22}$.
4. Không phải không gian con: ma trận không không khả nghịch.
5. Không phải không gian con: $E_{12}^2 = 0$ và $E_{21}^2 = 0$, nhưng $(E_{12} + E_{21})^2 = I$.
6. Là không gian con: nếu $AB = BA$ và $A'B = BA'$ thì $(A + A')B = B(A + A')$ và $(cA)B = B(cA)$. Với $B = I + E_{12}$, điều kiện trở thành $AE_{12} = E_{12}A$, tức là $\begin{bmatrix} 0 & a_{11} \\ 0 & a_{21} \end{bmatrix} = \begin{bmatrix} a_{21} & a_{22} \\ 0 & 0 \end{bmatrix}$. Vậy $a_{21} = 0$ và $a_{11} = a_{22}$, và không gian con này được sinh bởi $I$ và $E_{12}$.
:::

::: solution exr:function-subspaces
1. Là không gian con: tại điểm 0 ta có $0 + 0 = 0$ và $c \cdot 0 = 0$.
2. Không phải không gian con: hàm số không vi phạm điều kiện.
3. Là không gian con: điều kiện là tuyến tính và hàm số không thỏa mãn nó.
4. Không phải không gian con: hàm hằng 1 thuộc tập này nhưng $-1$ nhân với nó thì không.
5. Là không gian con: tổng chỉ khác không tại những điểm mà $f$ hoặc $g$ khác không, và chỉ có hữu hạn điểm như vậy.
6. Không phải không gian con: hàm hằng 1 thuộc tập này, nhưng $2$ nhân với nó thì không.
:::

::: solution exr:even-odd
1. $f$ có phần chẵn $2x^2 + 5$ và phần lẻ $x^3 - x$. Với $g$, $g(-x) = 1/(1 + x)$, nên phần chẵn là $\tfrac12\left(\frac{1}{1 - x} + \frac{1}{1 + x}\right) = \frac{1}{1 - x^2}$ và phần lẻ là $\frac{x}{1 - x^2}$.
2. Với $p = a_0 + a_1x + \dots + a_nx^n$, ta có $p(x) - p(-x) = 2\sum_{k \text{ lẻ}} a_kx^k$. Vậy $p$ chẵn đúng khi các hệ số bậc lẻ của nó bằng 0, và khi đó nó là tổ hợp của các lũy thừa chẵn. Tương tự, các đa thức lẻ là các tổ hợp của các lũy thừa lẻ. Chỉ có 0 vừa chẵn vừa lẻ, và $p$ là tổng của các số hạng bậc chẵn và các số hạng bậc lẻ của nó, nên $\mathcal{P}_n$ là tổng trực tiếp.
3. Hai tập này là $N(P - I)$ và $N(P + I)$, nên chúng là các không gian con. Mỗi $\mathbf{v}$ bằng $\tfrac12(\mathbf{v} + P\mathbf{v}) + \tfrac12(\mathbf{v} - P\mathbf{v})$, và $P$ giữ nguyên phần thứ nhất và đổi dấu phần thứ hai, vì $P^2 = I$. Một vectơ có $P\mathbf{v} = \mathbf{v} = -\mathbf{v}$ thì bằng $\mathbf{0}$. Với $(1, 2, 3, 4)$, hai phần là $(2.5, 2.5, 2.5, 2.5)$ và $(-1.5, -0.5, 0.5, 1.5)$.
:::

::: solution exr:negatives-from-axioms
1. Giả sử $c\mathbf{v} = \mathbf{0}$ và $c \neq 0$. Khi đó $\mathbf{v} = 1\mathbf{v} = (c^{-1}c)\mathbf{v} = c^{-1}(c\mathbf{v}) = c^{-1}\mathbf{0} = \mathbf{0}$, theo các quy tắc 5, 6 và @prop:scalar-rules.
2. Theo quy tắc 8 và @prop:scalar-rules, $c\mathbf{v} + (-c)\mathbf{v} = (c + (-c))\mathbf{v} = 0\mathbf{v} = \mathbf{0}$, nên $(-c)\mathbf{v} = -(c\mathbf{v})$ theo phần 2 của @prop:zero-unique. Theo các quy tắc 7 và 4, $c\mathbf{v} + c(-\mathbf{v}) = c(\mathbf{v} + (-\mathbf{v})) = c\mathbf{0} = \mathbf{0}$, nên cũng có $c(-\mathbf{v}) = -(c\mathbf{v})$.
3. Cộng $-\mathbf{w}$ vào bên phải hai vế. Theo các quy tắc 2, 4 và 3, vế trái trở thành $\mathbf{u} + (\mathbf{w} + (-\mathbf{w})) = \mathbf{u} + \mathbf{0} = \mathbf{u}$, và vế phải trở thành $\mathbf{v}$.
4. Từ $c\mathbf{v} = d\mathbf{v}$, cộng $-(d\mathbf{v}) = (-d)\mathbf{v}$ vào hai vế: theo quy tắc 8, $(c - d)\mathbf{v} = \mathbf{0}$. Vì $\mathbf{v} \neq \mathbf{0}$, phần 1 cho $c - d = 0$.
:::

::: hint exr:union-of-two
Với câu 1, giả sử không không gian nào chứa không gian kia, và lấy $\mathbf{u}$ thuộc $U$ nhưng không thuộc $W$, $\mathbf{w}$ thuộc $W$ nhưng không thuộc $U$. $\mathbf{u} + \mathbf{w}$ có thể nằm ở đâu? Nếu nó nằm trong $U$ thì $\mathbf{w} = (\mathbf{u} + \mathbf{w}) - \mathbf{u}$ cũng vậy. Với câu 2, chính $V$ là một không gian con, nên áp dụng được câu 1. Với câu 3, hãy dùng @prop:sum-intersection. Thư viện Lean chứng minh các câu 1 và 2 dưới tên `Math3.A1.union_isSubspace_iff` và `Math3.A1.union_ne_univ`.
:::

::: hint exr:hamming-distance
Với câu 1, một vị trí của $\mathbf{u} + \mathbf{v}$ mang chữ số 1 đúng khi hai từ khác nhau ở vị trí đó. Với câu 2, một từ $\mathbf{e}_j$ có trọng số 1 cho $H\mathbf{e}_j$ bằng cột $j$, cột này khác không, và một từ $\mathbf{e}_i + \mathbf{e}_j$ có trọng số 2 cho tổng của hai cột khác nhau. Với câu 3, tổng của hai từ mã là một từ mã, vì mã là một không gian con. Có 1, 7, 7 và 1 từ mã có trọng số lần lượt là 0, 3, 4 và 7.
:::

::: hint exr:same-null-space
Với câu 1, nhân $EA\mathbf{x} = \mathbf{0}$ với $E^{-1}$, và nhớ lại từ Chương 3 rằng $\operatorname{rref}(A) = EA$ với $E$ là một tích các ma trận sơ cấp. Với câu 2, $AB\mathbf{x} = A(B\mathbf{x})$. Với câu 3, áp dụng câu 2 cho $(AB)B^{-1}$, và thử $A = I$ và $B = 0$. Với câu 4, $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ cho $\lVert A\mathbf{x} \rVert^2 = 0$.
:::

::: hint exr:subspaces-of-plane
Với câu 1, dùng điều kiện 3 của @thm:subspace-test. Với câu 2, ma trận có các cột $\mathbf{v}$ và $\mathbf{w}$ là khả nghịch, nên mỗi $\mathbf{b}$ là một tổ hợp của $\mathbf{v}$ và $\mathbf{w}$, và tổ hợp đó nằm trong $S$.
:::

::: hint exr:finite-union
Dùng quy nạp theo $k$. Nếu hai trong $k + 1$ vectơ, $\mathbf{w} + t\mathbf{u}$ và $\mathbf{w} + t'\mathbf{u}$, cùng nằm trong một $U_i$ thì hiệu $(t - t')\mathbf{u}$ của chúng cũng vậy, nên $\mathbf{u}$ thuộc $U_i$, và khi đó $\mathbf{w}$ thuộc $U_i$. Với $i = 1$, điều thứ nhất sai, còn với $i \ge 2$, điều thứ hai sai. Chứng minh cần $k + 1$ vô hướng khác nhau, mà $\mathbb{F}_2$ chỉ có hai. Trong $F^2$, mỗi đường thẳng qua gốc tọa độ chứa $q - 1$ trong số $q^2 - 1$ vectơ khác không, và mỗi vectơ khác không nằm trên một đường thẳng.
:::

::: hint exr:fibonacci-space
Với câu 2, hai số đó là các nghiệm của $r^2 = r + 1$, tức là $\varphi$ và $\psi$, và các hệ số được tìm từ $F_0 = 0$ và $F_1 = 1$. Với câu 3, một số `float64` giữ được khoảng 16 chữ số có nghĩa. Sai số tương đối của $\varphi^k / \sqrt5$ tính được luôn ở cỡ $10^{-16}$, nên sai số tuyệt đối của nó tăng theo $F_k$ và vượt quá $\tfrac12$ khi $F_k$ có khoảng 15 chữ số. Với hàm lũy thừa thông thường của thư viện, công thức sau khi làm tròn sai lần đầu tại $k = 71$, ở đó $F_{71} = 308061521170129$ còn công thức cho kết quả lớn hơn 1. Với câu 4, $\lvert \psi \rvert < 1$, nên $\psi^k$ dần tới 0.
:::
