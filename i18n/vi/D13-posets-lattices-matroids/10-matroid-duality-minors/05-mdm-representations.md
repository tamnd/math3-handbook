---
title: "Matroid từ các vectơ"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/05-mdm-representations.md
source_hash: "7589d9f9"
translator: agent
reviewed_by: ""
---

Chương 8 đã xây dựng một matroid $M[A]$ từ các cột của một ma trận $A$ (@prop:mtd-vectors). Mục này đưa $A$ về một dạng chuẩn. Sau đó mục này chỉ ra rằng đối ngẫu và minor của các matroid như vậy cũng đến từ các vectơ, và tìm những matroid đầu tiên không đến từ các vectơ trên một trường cho trước.

::: definition def:mdm-representable (Matroid biểu diễn được) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường và $E$ là một tập hữu hạn. Một ma trận trên $\mathbb{K}$ có các cột đánh chỉ số bởi $E$ thì có một cột $a_e$ cho mỗi $e \in E$. Hai cột có thể bằng nhau, và một cột có thể bằng không. Một matroid $M$ trên $E$ là một **matroid biểu diễn được** trên $\mathbb{K}$ nếu $M = M[A]$ với một ma trận $A$ như vậy. Khi đó ma trận $A$ là một *biểu diễn* của $M$.
:::

Vậy các cột tạo thành một họ, và một tập $X \subseteq E$ là độc lập khi các cột $a_e$ với $e \in X$ độc lập tuyến tính như một họ. Nói riêng, một cột bằng không ứng với một phần tử khuyên, và hai cột khác không và bằng nhau ứng với hai phần tử song song. Một matroid đẳng cấu với một matroid biểu diễn được thì biểu diễn được, sau khi ta đổi tên các cột. Các sự kiện của A1 mà ta dùng ở đây đúng trên mọi trường, với cùng các chứng minh.

Ba cách thay đổi $A$ sau đây giữ nguyên $M[A]$. Thứ nhất, $M[PA] = M[A]$ với mỗi ma trận khả nghịch $P$, vì $\sum_e x_e a_e = 0$ khi và chỉ khi $\sum_e x_e P a_e = 0$. Theo @prop:row-operation-product, điều này bao gồm mọi phép biến đổi hàng. Thứ hai, ta có thể nhân một cột với một số khác không. Thứ ba, ta có thể xóa một hàng bằng không. Ma trận không có hàng nào cũng được phép: các cột của nó là vectơ không của $\mathbb{K}^0$, nên nó biểu diễn $U_{0,n}$.

## Dạng chuẩn

::: proposition prop:mdm-standard-form (Dạng chuẩn) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M = M[A]$ có hạng $r$, và cho $B$ là một cơ sở của $M$. Khi đó $M = M[A']$ với một ma trận $A'$ có $r$ hàng, trong đó các cột của $B$ là $r$ vectơ đơn vị. Xếp các cột của $B$ lên trước. Khi đó $A' = (I_r \mid D)$. Với $e \notin B$, cột của $e$ trong $D$ có một phần tử khác không ở hàng của $b \in B$ khi và chỉ khi $b \in C(e, B)$.
:::

::: proof
Cho $A$ có $m$ hàng. Các cột của $B$ độc lập tuyến tính. Theo @thm:basis-exists, ta mở rộng chúng thành một cơ sở của $\mathbb{K}^m$, và gọi $Q$ là ma trận khả nghịch có các cột là cơ sở này, với các cột của $B$ đứng trước (@thm:invertible-matrix). Khi đó $Q^{-1}$ gửi cột của phần tử thứ $i$ của $B$ tới vectơ đơn vị thứ $i$. Mỗi cột $a_e$ là một tổ hợp tuyến tính của các cột của $B$, vì $B$ là một cơ sở và $r(B \cup \{e\}) = r(B)$. Vậy $Q^{-1} a_e$ có các số không ở các hàng $r + 1, \dots, m$. Xóa các hàng này của $Q^{-1} A$. Theo ba cách thay đổi ở trên, ma trận nhận được $A'$ thỏa mãn $M[A'] = M$. Với $e \notin B$, gọi $d_e$ là cột của nó trong $D$. Khi đó $a'_e - \sum_{b \in B} d_{b,e} a'_b = 0$ là một hệ thức tuyến tính. Các cột của $B$ độc lập, nên mỗi hệ thức giữa các cột của $B \cup \{e\}$ là một bội của hệ thức này. Vậy các phần tử có hệ số khác không tạo thành một mạch. Theo @prop:mtd-fundamental, mạch này là $C(e, B)$.
:::

Nếu $r = 0$, thì $A'$ không có hàng nào. Nếu $r = \lvert E \rvert$, thì $A' = I_r$ và $D$ không có cột nào.

## Đối ngẫu và minor

::: proposition prop:mdm-representable-dual (Đối ngẫu và minor của các matroid biểu diễn được) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường, và cho $A$ là một ma trận trên $\mathbb{K}$ với $r$ hàng, các cột đánh chỉ số bởi $E$ và hạng $r$.

1. Cho $A^{*}$ là một ma trận có các cột đánh chỉ số bởi $E$, mà các hàng tạo thành một cơ sở của không gian null của $A$. Khi đó $M[A^{*}] = M[A]^{*}$.
2. Nếu $A = (I_r \mid D)$, với các cột của một cơ sở $B$ đứng trước, thì $A^{*} = (-D^{\mathsf{T}} \mid I_{\lvert E \rvert - r})$ có tính chất này, với cùng các nhãn cột.
3. Mỗi minor của $M[A]$ biểu diễn được trên $\mathbb{K}$. Vậy đối ngẫu và minor của các matroid biểu diễn được trên $\mathbb{K}$ đều biểu diễn được trên $\mathbb{K}$.
:::

::: proof
Phần 1. Cho $n = \lvert E \rvert$, và cho $A^{*}$ có $s$ hàng. Mỗi hàng của $A$ trực giao với mỗi hàng của $A^{*}$, theo nghĩa $\sum_e a_{ie} a^{*}_{je} = 0$. Vậy không gian hàng của $A$ nằm trong không gian null của $A^{*}$. Không gian null của $A$ có số chiều $n - r$ theo @thm:rank-nullity, nên $s = n - r$, và các hàng của $A^{*}$ độc lập. Lại theo @thm:rank-nullity, không gian null của $A^{*}$ có số chiều $n - s = r$. Đây là số chiều của không gian hàng của $A$, nên hai không gian này bằng nhau.

Cho $T \subseteq E$ và $S = E \setminus T$. Các cột của $A^{*}$ trong $T$ phụ thuộc khi và chỉ khi có một $y \in \mathbb{K}^E$ khác không sao cho $A^{*} y = 0$ và $y_e = 0$ với mọi $e \in S$. Theo bước thứ nhất, $y^{\mathsf{T}} = z^{\mathsf{T}} A$ với một vectơ $z \in \mathbb{K}^r$, và $y \neq 0$ khi và chỉ khi $z \neq 0$, vì các hàng của $A$ độc lập. Vậy $T$ phụ thuộc trong $M[A^{*}]$ khi và chỉ khi $z^{\mathsf{T}} A_S = 0$ với một $z \neq 0$ nào đó, trong đó $A_S$ gồm các cột của $S$. Điều này đúng khi và chỉ khi $A_S$ có hạng nhỏ hơn $r$, tức là khi $S$ không chứa cơ sở nào của $M[A]$. Theo phần 2 của @thm:mdm-dual, điều này đúng khi và chỉ khi $T$ phụ thuộc trong $M[A]^{*}$.

Phần 2. Các hàng của $A^{*}$ độc lập, nhờ khối $I_{n-r}$. Ta có $A (A^{*})^{\mathsf{T}} = -D + D = 0$, nên các hàng này nằm trong không gian null của $A$. Không gian đó có số chiều $n - r$ theo @thm:rank-nullity, nên các hàng của $A^{*}$ tạo thành một cơ sở của nó.

Phần 3. Xóa $T$ là xóa các cột của $T$. Với phép co, cho $W$ là bao tuyến tính của các cột của $T$ trong $V = \mathbb{K}^r$. Mở rộng một cơ sở của $W$ thành một cơ sở của $V$. Theo @prop:map-from-basis, có một ánh xạ tuyến tính $\pi : V \to \mathbb{K}^{k}$, với $k = r - \dim W$, gửi cơ sở của $W$ tới $0$ và gửi các vectơ cơ sở còn lại tới các vectơ đơn vị. Hạt nhân của nó là $W$. Với $X \subseteq E \setminus T$, cho $U_X$ là bao tuyến tính của các cột của $X \cup T$. Hạt nhân của $\pi$ trên $U_X$ là $W$, nên theo @thm:rank-nullity-maps ta có
$$ r(X \cup T) - r(T) = \dim U_X - \dim W = \dim \pi(U_X) . $$
Không gian $\pi(U_X)$ là bao tuyến tính của các vectơ $\pi(a_e)$ với $e \in X$. Vậy các cột $\pi(a_e)$, $e \in E \setminus T$, biểu diễn $M[A] / T$. Khi đó các minor biểu diễn được theo phần 3 của @prop:mdm-minors. Với đối ngẫu, trước hết đưa $A$ về dạng chuẩn, là một ma trận có hạng $r$.
:::

Với $r = 0$, ma trận $A$ không có hàng nào, không gian null của nó là $\mathbb{K}^E$, và $A^{*} = I_n$: đối ngẫu của $U_{0,n}$ là $U_{n,n}$. Với $r = n$, không gian null là $0$, và $A^{*}$ không có hàng nào. @fig:mdm-standard cho thấy hình dạng của $A$ và $A^{*}$ trong phần 2.

::: example ex:mdm-f3-dual (Một ma trận trên $\mathbb{F}_3$ và đối ngẫu của nó)
Trên $\mathbb{F}_3$, lấy các cột $1, \dots, 5$ và các ma trận
$$ A = \begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 2 \\ 0 & 0 & 1 & 0 & 1 \end{pmatrix} , \qquad A^{*} = \begin{pmatrix} 2 & 2 & 0 & 1 & 0 \\ 2 & 1 & 2 & 0 & 1 \end{pmatrix} . $$ {#eq:mdm-f3}
Ở đây $D$ có các cột $(1, 1, 0)$ và $(1, 2, 1)$, và $-D^{\mathsf{T}}$ có các hàng $(-1, -1, 0) = (2, 2, 0)$ và $(-1, -2, -1) = (2, 1, 2)$. Tập $\{1, 2, 4\}$ phụ thuộc trong $M[A]$, vì cột 4 là tổng của cột 1 và cột 2. Đó là tập phụ thuộc duy nhất gồm ba cột, nên $M[A]$ có $\binom{5}{3} - 1 = 9$ cơ sở. Phần bù $\{3, 5\}$ là cặp cột song song duy nhất của $A^{*}$, như phần 2 của @thm:mdm-dual dự đoán.
:::

::: figure fig:mdm-standard {fig=d13-mdm-standard width=0.7}
Hình dạng của hai ma trận. Bên trái: $A = (I_r \mid D)$ với $r$ hàng; các cột của cơ sở $B$ đứng trước. Bên phải: $A^{*} = (-D^{\mathsf{T}} \mid I_{n-r})$ với $n - r$ hàng và cùng thứ tự các cột. Các cột của $E \setminus B$ mang các vectơ đơn vị của $A^{*}$, nên $E \setminus B$ là một cơ sở của matroid đối ngẫu.
:::

## Đường thẳng trên một trường hữu hạn

Những matroid nào không biểu diễn được trên một trường cho trước? Các matroid đều hạng 2 cho câu trả lời đầu tiên.

::: proposition prop:mdm-line (Matroid đều hạng 2) {lean="none: Mathlib has no uniform matroids and no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường hữu hạn có $q$ phần tử, và cho $k \ge 2$. Khi đó $U_{2,k}$ biểu diễn được trên $\mathbb{K}$ khi và chỉ khi $k \le q + 1$.
:::

::: proof
Giả sử $U_{2,k} = M[A]$. Theo @prop:mdm-standard-form, ta có thể lấy $A$ có hai hàng. Không có cột nào bằng không, vì $U_{2,k}$ không có phần tử khuyên, và không có hai cột nào song song, vì mỗi cặp đều độc lập. Vậy $k$ cột sinh ra $k$ đường thẳng khác nhau qua $0$ trong $\mathbb{K}^2$. Mỗi vectơ khác không nằm trên đúng một đường thẳng như vậy, và mỗi đường thẳng chứa $q - 1$ vectơ khác không. Có $q^2 - 1$ vectơ khác không, nên có $(q^2 - 1)/(q - 1) = q + 1$ đường thẳng. Do đó $k \le q + 1$.

Ngược lại, $q + 1$ vectơ $(0, 1)$ và $(1, x)$ với $x \in \mathbb{K}$ nằm trên các đường thẳng khác nhau, nên hai vectơ bất kỳ trong số đó độc lập. Với $k \le q + 1$, $k$ vectơ bất kỳ trong số đó tạo thành một ma trận biểu diễn $U_{2,k}$.
:::

Với $q = 2$, cận là $3$, nên $U_{2,4}$ không biểu diễn được trên $\mathbb{F}_2$. Với $q = 3$, cận là $4$, nên $U_{2,5}$ không biểu diễn được trên $\mathbb{F}_3$. Theo phần 3 của @prop:mdm-representable-dual, một matroid có một minor đẳng cấu với $U_{2,4}$ thì không biểu diễn được trên $\mathbb{F}_2$. @sec:mdm-binary chỉ ra rằng đây là vật cản duy nhất trên $\mathbb{F}_2$.

::: check chk:mdm-representations

1. Ma trận $(1 \;\; 2 \;\; 0)$ trên $\mathbb{F}_3$ biểu diễn matroid nào? Viết dạng chuẩn của nó ứng với cơ sở $\{1\}$.
2. Dùng phần 2 của @prop:mdm-representable-dual để viết một biểu diễn của đối ngẫu của matroid trong câu 1. Phần tử nào là phần tử đối khuyên của matroid đối ngẫu?
3. Một matroid đẳng cấu với $U_{2,k}$ và biểu diễn được trên $\mathbb{F}_5$ có thể có bao nhiêu phần tử?
:::
