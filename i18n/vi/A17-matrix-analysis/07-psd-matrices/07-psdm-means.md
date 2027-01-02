---
title: Các trung bình của hai ma trận
source: content/A17-matrix-analysis/07-psd-matrices/07-psdm-means.md
source_hash: "35d872b8"
translator: agent
reviewed_by: ""
---

Với các số dương $a$ và $b$, trung bình điều hòa, trung bình nhân và trung bình cộng thỏa mãn
$$ \frac{2ab}{a + b} \le \sqrt{ab} \le \frac{a + b}{2} . $$
Với các ma trận, trung bình cộng $(A + B)/2$ là rõ ràng. Tích $AB$ không nhất thiết là ma trận Hermite, nên $\sqrt{AB}$ không cho một trung bình nhân. Mục này định nghĩa trung bình nhân và tổng song song của hai ma trận xác định dương, và chứng minh bất đẳng thức giữa ba trung bình.

## Trung bình nhân

::: definition def:psdm-geometric-mean (Trung bình nhân) {lean="none: Mathlib không có trung bình nhân của hai ma trận"}
Cho $A, B \in M_n$ là xác định dương. **Trung bình nhân của hai ma trận** $A$ và $B$ là
$$ A \mathbin{\#} B = A^{1/2}\bigl(A^{-1/2}BA^{-1/2}\bigr)^{1/2}A^{1/2} . $$ {#eq:psdm-geometric-mean}
:::

Với các số, $a \mathbin{\#} b = a^{1/2}(b/a)^{1/2}a^{1/2} = \sqrt{ab}$. Ngoài ra $A \mathbin{\#} A = A$, và $A \mathbin{\#} I = A^{1/2}$. Công thức không cho thấy $A \mathbin{\#} B = B \mathbin{\#} A$. Định lý tiếp theo cho một mô tả của $A \mathbin{\#} B$ trong đó tính đối xứng là rõ ràng.

::: theorem thm:psdm-geometric-mean (Trung bình nhân như một ma trận lớn nhất) {lean="none: Mathlib không có trung bình nhân của hai ma trận"}
Cho $A, B, A', B' \in M_n$ là xác định dương, và đặt $G = A \mathbin{\#} B$.

1. $G \succ 0$, và $\begin{pmatrix} A & G \\ G & B \end{pmatrix} \succeq 0$. Nếu $X \in H_n$ và $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$, thì $X \preceq G$.
2. $A \mathbin{\#} B = B \mathbin{\#} A$.
3. $T^*(A \mathbin{\#} B)T = (T^*AT) \mathbin{\#} (T^*BT)$ với mọi $T \in M_n$ khả nghịch.
4. Nếu $A \preceq A'$ và $B \preceq B'$, thì $A \mathbin{\#} B \preceq A' \mathbin{\#} B'$.
5. Với $0 \le t \le 1$, $(tA + (1 - t)A') \mathbin{\#} (tB + (1 - t)B') \succeq t(A \mathbin{\#} B) + (1 - t)(A' \mathbin{\#} B')$.
6. Nếu $AB = BA$, thì $A \mathbin{\#} B = A^{1/2}B^{1/2}$, và ma trận này là $(AB)^{1/2}$.
7. $\det(A \mathbin{\#} B) = (\det A \det B)^{1/2}$.
:::

::: proof
Phần 1. Đặt $C = A^{-1/2}BA^{-1/2}$. Ma trận này xác định dương theo @lem:psdm-basics, và $C^{1/2}$ và $G = A^{1/2}C^{1/2}A^{1/2}$ cũng vậy. Với $X \in H_n$ đặt $Y = A^{-1/2}XA^{-1/2}$. Phép tương đẳng với $A^{-1/2} \oplus A^{-1/2}$ cho
$$ \begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0 \iff \begin{pmatrix} I & Y \\ Y & C \end{pmatrix} \succeq 0 \iff Y^2 \preceq C , $$
trong đó bước thứ hai là phần 1 của @thm:psdm-block. Với $X = G$ ta được $Y = C^{1/2}$ và $Y^2 = C$, nên khẳng định thứ nhất đúng. Bây giờ cho $Y^2 \preceq C$. Khi đó $(Y^2)^{1/2} \preceq C^{1/2}$ theo @prop:psdm-root-monotone. Ma trận $(Y^2)^{1/2}$ có các vectơ riêng của $Y$ và các trị riêng $|y_i|$, trong đó $y_i$ là các trị riêng của $Y$. Vì $y_i \le |y_i|$, ta được $Y \preceq (Y^2)^{1/2} \preceq C^{1/2}$. Phần 1 của @prop:psdm-order-rules với $A^{1/2}$ cho $X \preceq A^{1/2}C^{1/2}A^{1/2} = G$.

Phần 2. Đổi chỗ hai nhóm tọa độ. Khi đó $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$ khi và chỉ khi $\begin{pmatrix} B & X \\ X & A \end{pmatrix} \succeq 0$. Vậy các cặp $(A, B)$ và $(B, A)$ có cùng các ma trận $X$ trong phần 1. Theo phần 1, cả $A \mathbin{\#} B$ và $B \mathbin{\#} A$ đều là ma trận lớn nhất trong số đó, và một thứ tự bộ phận có nhiều nhất một phần tử lớn nhất.

Phần 3. Phép tương đẳng với $T \oplus T$ cho thấy $X$ phù hợp với cặp $(A, B)$ trong phần 1 khi và chỉ khi $T^*XT$ phù hợp với cặp $(T^*AT, T^*BT)$. Ánh xạ $X \mapsto T^*XT$ là một song ánh của $H_n$, và nó bảo toàn thứ tự theo cả hai chiều theo @prop:psdm-order-rules. Vậy nó biến ma trận lớn nhất thành ma trận lớn nhất.

Phần 4. Cộng $(A' - A) \oplus (B' - B) \succeq 0$ vào ma trận của phần 1. Vậy $G$ phù hợp với cặp $(A', B')$, và $G \preceq A' \mathbin{\#} B'$.

Phần 5. Đặt $G' = A' \mathbin{\#} B'$. Tổng của $t$ lần ma trận của phần 1 và $1 - t$ lần cùng ma trận đó cho $(A', B')$ là nửa xác định dương. Nó có các khối góc $tA + (1 - t)A'$ và $tB + (1 - t)B'$ và khối $tG + (1 - t)G'$. Theo phần 1, khối này nhiều nhất bằng trung bình nhân của các khối góc.

Phần 6. Theo @thm:spec-commuting, các ma trận Hermite giao hoán với nhau có một cơ sở trực chuẩn chung gồm các vectơ riêng. Trong cơ sở này, $A$ và $B$ là $\operatorname{diag}(a_i)$ và $\operatorname{diag}(b_i)$, và mọi ma trận trong @eq:psdm-geometric-mean đều là ma trận đường chéo. Vậy $A \mathbin{\#} B = \operatorname{diag}(\sqrt{a_ib_i}) = A^{1/2}B^{1/2} = (AB)^{1/2}$.

Phần 7. $\det G = \det A \cdot (\det C)^{1/2}$ và $\det C = \det B/\det A$.
:::

::: example ex:psdm-geometric-mean (Tính tay một trung bình nhân)
Cho $A = \operatorname{diag}(1, 4)$ và $B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$. Khi đó $A^{-1/2} = \operatorname{diag}(1, \tfrac12)$ và
$$ C = A^{-1/2}BA^{-1/2} = \begin{pmatrix} 5 & 2 \\ 2 & \tfrac54 \end{pmatrix} , \qquad \det C = \tfrac94 , \quad \operatorname{tr} C = \tfrac{25}{4} . $$
Theo @lem:psdm-root-two, $\operatorname{tr} C + 2\sqrt{\det C} = \tfrac{37}{4}$ và
$$ C^{1/2} = \frac{2}{\sqrt{37}}\Bigl(C + \tfrac32 I\Bigr) = \frac{1}{\sqrt{37}}\begin{pmatrix} 13 & 4 \\ 4 & \tfrac{11}{2} \end{pmatrix} , \qquad A \mathbin{\#} B = \frac{1}{\sqrt{37}}\begin{pmatrix} 13 & 8 \\ 8 & 22 \end{pmatrix} . $$
Bước cuối nhân với $A^{1/2} = \operatorname{diag}(1, 2)$ ở cả hai phía. Kiểm tra phần 7: $\det(A \mathbin{\#} B) = (286 - 64)/37 = 6$, và $(\det A \det B)^{1/2} = (4 \cdot 9)^{1/2} = 6$.
:::

Trung bình nhân của các ma trận nửa xác định dương có thể được định nghĩa bằng một giới hạn. Với $A, B \succeq 0$ và $\varepsilon > 0$ đặt $G_\varepsilon = (A + \varepsilon I) \mathbin{\#} (B + \varepsilon I)$. Theo phần 4, $G_\varepsilon$ giảm khi $\varepsilon$ giảm, và $G_\varepsilon \succ 0$. Vậy với mỗi $x$, số $x^*G_\varepsilon x$ giảm và luôn ít nhất bằng $0$, nên nó có giới hạn khi $\varepsilon \to 0$. Khi đó đẳng thức $4y^*Gx = \sum_{k = 0}^{3} i^k(x + i^ky)^*G(x + i^ky)$ với $G$ Hermite cho giới hạn của mỗi phần tử. Giới hạn là nửa xác định dương, vì nón là đóng. Với $A, B \succ 0$ nó là $A \mathbin{\#} B$, vì nghịch đảo và căn bậc hai liên tục trên các ma trận xác định dương. Ta không dùng mở rộng này.

## Tổng song song

::: definition def:psdm-parallel-sum (Tổng song song) {lean="none: Mathlib không có tổng song song của các ma trận"}
Cho $A, B \in M_n$ là xác định dương. **Tổng song song** của chúng là $A : B = (A^{-1} + B^{-1})^{-1}$.
:::

Với các số, $a : b = ab/(a + b)$. Đây là điện trở tương đương của hai điện trở có giá trị $a$ và $b$ mắc song song, và điều này giải thích tên gọi. Trung bình điều hòa của $A$ và $B$ là $2(A : B)$. Tổng song song có tính đối xứng, $A : B = B : A$, và nó xác định dương.

::: proposition prop:psdm-parallel-sum (Tổng song song như một giá trị nhỏ nhất) {lean="none: Mathlib không có tổng song song của các ma trận"}
Cho $A, B, A', B' \in M_n$ là xác định dương.

1. $A : B = A - A(A + B)^{-1}A$, và với mọi $x \in \mathbb{C}^n$
$$ x^*(A : B)x = \min_{y + z = x} \bigl(y^*Ay + z^*Bz\bigr) . $$ {#eq:psdm-parallel-min}
Giá trị nhỏ nhất đạt được tại $y_0 = (A + B)^{-1}Bx$ và $z_0 = x - y_0$.
2. $A : B \preceq A$ và $A : B \preceq B$.
3. Nếu $A \preceq A'$ và $B \preceq B'$, thì $A : B \preceq A' : B'$.
4. Với $0 \le t \le 1$, $(tA + (1 - t)A') : (tB + (1 - t)B') \succeq t(A : B) + (1 - t)(A' : B')$.
:::

::: proof
Phần 1. Trước hết, $A - A(A + B)^{-1}A = A(A + B)^{-1}\bigl((A + B) - A\bigr) = A(A + B)^{-1}B$. Nghịch đảo của nó là $B^{-1}(A + B)A^{-1} = A^{-1} + B^{-1}$, nên nó bằng $A : B$. Theo tính đối xứng, cũng có $A : B = B - B(A + B)^{-1}B$. Với $y \in \mathbb{C}^n$ và $z = x - y$, khai triển và biến đổi thành bình phương đầy đủ:
$$ y^*Ay + z^*Bz = (y - y_0)^*(A + B)(y - y_0) + x^*\bigl(B - B(A + B)^{-1}B\bigr)x . $$
Số hạng thứ nhất ít nhất bằng $0$, và nó bằng $0$ với $y = y_0$. Số hạng thứ hai là $x^*(A : B)x$.

Phần 2. Lấy $y = x$ và $z = 0$ trong @eq:psdm-parallel-min. Khi đó $x^*(A : B)x \le x^*Ax$ với mọi $x$. Cách chọn $y = 0$ cho khẳng định thứ hai.

Phần 3. Với mỗi cách tách $x = y + z$, $y^*Ay + z^*Bz \le y^*A'y + z^*B'z$. Lấy giá trị nhỏ nhất trên mọi cách tách ở cả hai vế.

Phần 4. Với mỗi cách tách $x = y + z$, dạng của cặp trộn là $t(y^*Ay + z^*Bz) + (1 - t)(y^*A'y + z^*B'z)$. Theo phần 1, số này ít nhất bằng $t\,x^*(A : B)x + (1 - t)\,x^*(A' : B')x$. Lấy giá trị nhỏ nhất trên các cách tách.
:::

Công thức @eq:psdm-parallel-min là một nguyên lý của vật lý. Một dòng điện $x$ chia thành các dòng điện $y$ và $z$ qua hai điện trở. Nó chia sao cho công suất $y^2a + z^2b$ nhỏ nhất có thể. @fig:psdm-parallel cho thấy hai điện trở.

::: figure fig:psdm-parallel {fig=a17-psdm-parallel width=0.8}
Bên trái: hai điện trở có giá trị $a$ và $b$ mắc song song. Một dòng điện $x$ chia thành $y$ và $z = x - y$. Công suất $ay^2 + bz^2$ nhỏ nhất tại $y_0 = bx/(a + b)$, và ở đó nó bằng $x^2 \cdot ab/(a + b) = x^2(a : b)$. Bên phải: công suất với $a = 1$, $b = 2$ và $x = 1$. Giá trị nhỏ nhất $2/3$ của nó là điện trở tương đương $1 : 2$.
:::

## Ba trung bình

::: corollary cor:psdm-means (Trung bình điều hòa, trung bình nhân và trung bình cộng) {lean="none: Mathlib không có trung bình nhân của hai ma trận"}
Cho $A, B \in M_n$ là xác định dương. Khi đó
$$ 2(A : B) \preceq A \mathbin{\#} B \preceq \tfrac12(A + B) . $$ {#eq:psdm-means}
:::

::: proof
Đặt $G = A \mathbin{\#} B$. Với bất đẳng thức bên phải, thử ma trận nửa xác định dương của phần 1 của @thm:psdm-geometric-mean với vectơ $(x, -x)$:
$$ 0 \le x^*Ax - 2x^*Gx + x^*Bx . $$

Với bất đẳng thức bên trái, đặt $H = 2(A : B)$, $P = A^{-1}$ và $Q = B^{-1}$, để $H = 2(P + Q)^{-1}$. Theo phần 1 của @thm:psdm-geometric-mean và phần 1 của @thm:psdm-block, chỉ cần chỉ ra rằng $HA^{-1}H \preceq B$. Phép tương đẳng với $P + Q$ biến điều này thành khẳng định tương đương
$$ 4P \preceq (P + Q)Q^{-1}(P + Q) = PQ^{-1}P + 2P + Q . $$
Hiệu là $PQ^{-1}P - 2P + Q = Z^*Z$ với $Z = Q^{-1/2}P - Q^{1/2}$, ma trận này nửa xác định dương.
:::

Với các ma trận của @ex:psdm-geometric-mean, ba trung bình có thứ tự như các hình elip của chúng trong @fig:psdm-means cho thấy.

::: figure fig:psdm-means {fig=a17-psdm-means width=0.8}
Các hình elip $E(M)$ của $A = \operatorname{diag}(1, 4)$, của $B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ và của ba trung bình của chúng. Theo @prop:psdm-ellipsoids và @cor:psdm-means, hình elip của trung bình điều hòa $2(A : B)$ nằm bên trong hình elip của $A \mathbin{\#} B$, và hình elip này nằm bên trong hình elip của $\tfrac12(A + B)$.
:::

::: check chk:psdm-means
1. Tính $A \mathbin{\#} B$ với $A = \operatorname{diag}(1, 4)$ và $B = \operatorname{diag}(9, 1)$.
2. Tính $1 : 1$, và giải thích câu trả lời bằng hai điện trở bằng nhau.
3. Vì sao $A \mathbin{\#} A = A$? Dùng @eq:psdm-geometric-mean.
:::
