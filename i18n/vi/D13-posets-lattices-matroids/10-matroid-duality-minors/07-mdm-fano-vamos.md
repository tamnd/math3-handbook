---
title: "Fano và Vámos"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/07-mdm-fano-vamos.md
source_hash: "86d39b40"
translator: agent
reviewed_by: ""
---

Chương 8 đã gặp ba matroid nhỏ có hạng 3 và 4: matroid Fano $F_7$, matroid không Fano $F_7^-$ và matroid Vámos $V_8$ (@def:mtd-fano, @def:mtd-vamos). Mục này tìm các trường mà trên đó hai matroid đầu biểu diễn được. Sau đó mục này chứng minh một bất đẳng thức về hạng mà mọi matroid biểu diễn được đều thỏa mãn, còn $V_8$ thì vi phạm.

## Matroid Fano và trường

Đánh số bảy cột của ma trận trong @def:mtd-fano từ $1$ đến $7$, sao cho $1 = (1,0,0)$, $2 = (0,1,0)$, $3 = (0,0,1)$, $4 = (1,1,0)$, $5 = (1,0,1)$, $6 = (0,1,1)$ và $7 = (1,1,1)$. Bảy đường của $F_7$ là
$$ 124, \quad 135, \quad 236, \quad 167, \quad 257, \quad 347, \quad 456 , $$
và $F_7^-$ có sáu đường đầu tiên trong số đó. Trong cả hai matroid, mỗi cặp là độc lập, các bộ ba phụ thuộc chính là các tập ba phần tử nằm trên các đường, và hạng bằng $3$. @fig:mdm-fano cho thấy bảy điểm và các đường của chúng.

::: proposition prop:mdm-fano (Fano và không Fano) {lean="none: Mathlib has no representable matroids and no Fano matroid at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường. Matroid Fano $F_7$ biểu diễn được trên $\mathbb{K}$ khi và chỉ khi $1 + 1 = 0$ trong $\mathbb{K}$. Matroid không Fano $F_7^-$ biểu diễn được trên $\mathbb{K}$ khi và chỉ khi $1 + 1 \neq 0$ trong $\mathbb{K}$.
:::

::: proof
Cho $M$ là $F_7$ hoặc $F_7^-$, và giả sử $M = M[A]$ trên $\mathbb{K}$. Tập $B = \{1, 2, 3\}$ là một cơ sở của $M$. Theo @prop:mdm-standard-form, ta có thể lấy $A = (I_3 \mid D)$, và cột của $e \notin B$ có phần tử khác không tại đúng các hàng thuộc $C(e, B) \setminus \{e\}$. Không bộ ba $\{i, j, 7\}$ nào với $i, j \le 3$ là một đường, nên $C(7, B) = \{1, 2, 3, 7\}$, và cột $7$ là $(p, q, s)$ với $p, q, s \neq 0$. Nhân bên trái $A$ với ma trận đường chéo có các phần tử $p^{-1}$, $q^{-1}$, $s^{-1}$, rồi nhân các cột $1, 2, 3$ với các số khác không để chúng trở lại thành vectơ đơn vị. Khi đó cột $7$ là $(1, 1, 1)$. Các đường $124$, $135$ và $236$ cho giá của các cột $4$, $5$, $6$. Sau khi nhân như vậy, các cột này là $(1, x, 0)$, $(1, 0, y)$ và $(0, 1, z)$ với $x, y, z \neq 0$. Các đường đi qua $7$ cho ba định thức:
$$ \det(3, 4, 7) = 1 - x , \qquad \det(2, 5, 7) = y - 1 , \qquad \det(1, 6, 7) = 1 - z . $$ {#eq:mdm-fano-dets}
Các bộ ba này phụ thuộc, nên $x = y = z = 1$. Bây giờ $A$ là ma trận của @def:mtd-fano, đọc trên $\mathbb{K}$. Ba cột cuối thỏa mãn
$$ (1, 1, 0) + (1, 0, 1) - (0, 1, 1) = (2, 0, 0) , $$
và $\det(4, 5, 6) = -2$. Bộ ba $456$ phụ thuộc trong $F_7$ và độc lập trong $F_7^-$. Vậy $F_7$ buộc $1 + 1 = 0$, còn $F_7^-$ buộc $1 + 1 \neq 0$.

Ngược lại, đọc ma trận của @def:mtd-fano trên $\mathbb{K}$. Hai cột khác nhau không bao giờ song song, vì giá của chúng khác nhau. Một bộ ba cột $u, v, w$ có định thức là một số nguyên $d = u \cdot (v \times w)$, trong đó $v \times w$ là tích có hướng. Các phần tử của $v \times w$ thuộc $\{-1, 0, 1\}$, và chúng không thể cùng khác không và cùng dấu: ba phần tử bằng $1$ đòi hỏi $v = w = (1, 1, 1)$, và khi đó $v \times w = 0$. Điều tương tự đúng với ba phần tử bằng $-1$. Vì $u$ có các phần tử $0$ và $1$, ta được $\lvert d \rvert \le 2$. Với sáu đường của $F_7^-$, một cột là tổng của hai cột kia trên các số nguyên, nên $d = 0$. Với $456$ ta có $d = -2$. Mỗi bộ ba khác độc lập trong $F_7$, tức là trên $\mathbb{F}_2$, nên $d$ lẻ, và $d = \pm 1$. Vậy trên $\mathbb{K}$, các bộ ba phụ thuộc là sáu đường và, khi $1 + 1 = 0$, cả $456$. Hạng bằng $3$, vì $B$ độc lập. Đây là $F_7$ khi $1 + 1 = 0$, và là $F_7^-$ trong trường hợp còn lại.
:::

::: figure fig:mdm-fano {fig=d13-mdm-fano width=0.6}
Bảy điểm với các tọa độ mà chứng minh của @prop:mdm-fano buộc phải có. Sáu đường thẳng là các bộ ba phụ thuộc trên mọi trường. Đường tròn nét đứt qua $4$, $5$ và $6$ là một bộ ba phụ thuộc khi và chỉ khi $1 + 1 = 0$, vì $(1, 1, 0) + (1, 0, 1) - (0, 1, 1) = (2, 0, 0)$.
:::

Nói riêng, $F_7$ là nhị phân và không biểu diễn được trên $\mathbb{F}_3$, còn $F_7^-$ biểu diễn được trên $\mathbb{F}_3$ và không là nhị phân. Theo phần 3 của @prop:mdm-representable-dual, một matroid có một minor đẳng cấu với $F_7$ và một minor khác đẳng cấu với $F_7^-$ thì không biểu diễn được trên trường nào.

## Bất đẳng thức Ingleton

Hàm hạng của mọi matroid thỏa mãn (R3) của @thm:mtd-rank. Hạng của các vectơ thỏa mãn thêm một bất đẳng thức nữa, cho bốn tập cùng lúc.

::: lemma lem:mdm-ingleton (Bất đẳng thức Ingleton) {lean="none: Mathlib has `Submodule.finrank_sup_add_finrank_inf_eq` but no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid biểu diễn được trên một trường nào đó, với hàm hạng $r$, và cho $A, B, C, D$ là các tập con của tập nền của nó. Khi đó
$$ \begin{aligned} & r(A) + r(B) + r(A \cup B \cup C) + r(A \cup B \cup D) + r(C \cup D) \\ & \quad \le r(A \cup B) + r(A \cup C) + r(A \cup D) + r(B \cup C) + r(B \cup D) . \end{aligned} $$ {#eq:mdm-ingleton}
Bất đẳng thức này là **bất đẳng thức Ingleton**.
:::

::: proof
Cho $M = M[A_0]$ trên $\mathbb{K}$, và với $X \subseteq E$, gọi $U_X$ là bao tuyến tính của các cột của $X$. Khi đó $r(X) = \dim U_X$ và $U_{X \cup Y} = U_X + U_Y$. Đặt $Z = U_A \cap U_B$. Ta dùng @thm:dimension-of-sum ba lần, dưới dạng $\dim (P + Q) + \dim (P \cap Q) = \dim P + \dim Q$.

Trước hết, $Z + U_C$ nằm trong $(U_A + U_C) \cap (U_B + U_C)$, và tổng của hai không gian này là $U_A + U_B + U_C$. Vậy
$$ \dim (U_A + U_C) + \dim (U_B + U_C) \ge \dim (U_A + U_B + U_C) + \dim (Z + U_C) . $$
Tương tự, với $D$ thay cho $C$, ta có
$$ \dim (U_A + U_D) + \dim (U_B + U_D) \ge \dim (U_A + U_B + U_D) + \dim (Z + U_D) . $$
Tiếp theo, $Z$ nằm trong $(Z + U_C) \cap (Z + U_D)$, và tổng của hai không gian này chứa $U_C + U_D$. Vậy $\dim (Z + U_C) + \dim (Z + U_D) \ge \dim (U_C + U_D) + \dim Z$. Cộng ba bất đẳng thức, rồi cộng $\dim (U_A + U_B)$ vào cả hai vế. Ở vế phải ta được $\dim Z + \dim (U_A + U_B) = \dim U_A + \dim U_B$. Đây chính là @eq:mdm-ingleton.
:::

Không phải mọi matroid đều thỏa mãn @eq:mdm-ingleton. Chương 8 đã hứa sẽ quay lại matroid Vámos ở đây.

::: theorem thm:mdm-vamos (Matroid Vámos vi phạm bất đẳng thức Ingleton) {lean="none: Mathlib has no Vámos matroid and no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Trong $V_8$, lấy $A = \{a, a'\}$, $B = \{b, b'\}$, $C = \{c, c'\}$ và $D = \{d, d'\}$. Vế trái của @eq:mdm-ingleton bằng $16$ và vế phải bằng $15$. Vậy $V_8$ không biểu diễn được trên trường nào.
:::

::: proof
Theo @prop:mtd-vamos, $V_8$ có hạng $4$, mọi tập có nhiều nhất ba phần tử đều độc lập, và các tập phụ thuộc có bốn phần tử là năm tập của @eq:mtd-vamos-planes. Vậy $r(A) = r(B) = 2$. Tập $cc'dd'$ là một cơ sở, nên $r(C \cup D) = 4$. Tập $aa'bc$ không thuộc @eq:mtd-vamos-planes, nên nó là một cơ sở, và $r(A \cup B \cup C) = 4$. Tương tự, $aa'bd$ là một cơ sở, và $r(A \cup B \cup D) = 4$. Vế trái bằng $2 + 2 + 4 + 4 + 4 = 16$. Năm hợp $A \cup B$, $A \cup C$, $A \cup D$, $B \cup C$ và $B \cup D$ chính là năm tập của @eq:mtd-vamos-planes. Mỗi tập đó phụ thuộc và có ba phần tử độc lập, nên có hạng $3$. Vế phải bằng $5 \cdot 3 = 15$. Theo @lem:mdm-ingleton, $V_8$ không biểu diễn được.
:::

@prop:mtd-vamos đã cho một chứng minh trực tiếp của khẳng định cuối. @eq:mdm-ingleton cho một phép thử chỉ cần đến hàm hạng. Với $V_8$, chương trình của chúng tôi đã thử mọi cách chọn $A, B, C, D$ trong số $16$ hợp của các cặp $aa'$, $bb'$, $cc'$, $dd'$. Bất đẳng thức sai với đúng bốn cách chọn: $\{A, B\} = \{aa', bb'\}$ và $\{C, D\} = \{cc', dd'\}$, theo mọi thứ tự.

::: check chk:mdm-fano-vamos

1. Trong chứng minh của @prop:mdm-fano, tính $\det(4, 5, 6)$ cho các cột $(1, x, 0)$, $(1, 0, y)$, $(0, 1, z)$ trước khi biết $x, y, z$.
2. $F_7^-$ có biểu diễn được trên $\mathbb{F}_5$ không? Trên $\mathbb{Q}$ thì sao?
3. Trong $V_8$, tính cả hai vế của @eq:mdm-ingleton với $A = cc'$, $B = dd'$, $C = aa'$, $D = bb'$.
:::
