---
title: "Không gian con và số chiều"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/03-vebl-dimension.md
source_hash: "5c39001d"
translator: agent
reviewed_by: ""
---

Bây giờ ba tiên đề về điểm và đường thẳng phải cho ta các mặt phẳng, các khối ba chiều và mọi thứ còn lại. Trong một không gian vectơ, số chiều là số vectơ trong một cơ sở. Ta không có vectơ nào, nhưng ta vẫn có thể nói khi nào một tập điểm sinh ra mọi thứ và khi nào không thể bỏ đi điểm nào của tập đó. Các quy tắc giống như trong đại số tuyến tính, với một bổ đề thay cho mọi phép tính.

Trong cả mục này, $\mathcal{P}$ là một không gian xạ ảnh tổng hợp.

::: definition def:vebl-subspace (Không gian con, siêu phẳng) {lean="none: Mathlib has Projectivization.Subspace for the space of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Một **không gian con của không gian xạ ảnh tổng hợp** $\mathcal{P}$ là một tập điểm $U$ sao cho với hai điểm khác nhau bất kỳ $A, B$ của $U$, toàn bộ đường thẳng $AB$ nằm trong $U$. Một siêu phẳng là một không gian con $H \ne \mathcal{P}$ sao cho không có không gian con nào nằm thực sự giữa $H$ và $\mathcal{P}$.
:::

Tập rỗng, một điểm, một đường thẳng và $\mathcal{P}$ là các không gian con. Giao của các không gian con là một không gian con. Vậy với mỗi tập điểm $S$, có một không gian con nhỏ nhất chứa $S$. Ta viết không gian con này là $\langle S \rangle$, viết $\langle U, P \rangle$ cho $\langle U \cup \{P\} \rangle$, và viết $\langle U, W \rangle$ cho $\langle U \cup W \rangle$. Một không gian con cùng với các đường thẳng của nó thỏa V1, V2 và V3, nên bản thân nó là một không gian xạ ảnh tổng hợp.

## Thêm một điểm

::: lemma lem:vebl-join (Không gian nối là hợp của các đường thẳng) {lean="none: this library has not stated it yet"}
Cho $U$ và $W$ là các không gian con khác rỗng của $\mathcal{P}$, và cho $P$ là một điểm không thuộc $U$.

1. $\langle U, P \rangle$ là hợp của các đường thẳng $PX$ với $X \in U$.
2. Nếu $Q \in \langle U, P \rangle$ không thuộc $U$, thì $P \in \langle U, Q \rangle$, và $\langle U, Q \rangle = \langle U, P \rangle$.
3. Mỗi điểm của $\langle U, W \rangle$ không thuộc $U$ và không thuộc $W$ nằm trên một đường thẳng $XY$ với $X \in U$ và $Y \in W$.
:::

::: proof
*Phần 1.* Cho $M$ là hợp của các đường thẳng $PX$. Mỗi không gian con chứa $U$ và $P$ đều chứa $M$. Vậy ta phải chỉ ra rằng $M$ là một không gian con. Cho $A \ne B$ là các điểm của $M$, và cho $G$ nằm trên $AB$. Ta có thể giả sử rằng $G$ không phải là $A$ và không phải là $B$. Cho $A$ nằm trên $PX$ và $B$ nằm trên $PY$ với $X, Y \in U$. Nếu $A$ hoặc $B$ là $P$, hoặc nếu $X = Y$, thì $AB$ là một trong các đường thẳng $PX$, $PY$, nên $G \in M$. Nếu $AB$ là đường thẳng $XY$, thì $G \in U$, và $U$ nằm trong $M$.

Còn lại trường hợp $A, B \ne P$, $X \ne Y$ và $AB \ne XY$, như trong @fig:vebl-join. Điểm $P$ không nằm trên $XY$, vì $XY$ nằm trong $U$. Vậy $P, X, Y$ không cùng nằm trên một đường thẳng, và $PX \ne PY$. Theo @lem:vebl-triangle cho tam giác $PXY$, đường thẳng $AB$ cắt $XY$ tại một điểm $Z$, và $Z \in U$. Ít nhất một trong hai điều $A \ne X$ và $B \ne Y$ đúng. Do tính đối xứng, ta có thể giả sử $A \ne X$. Khi đó $A$ không nằm trên $XY$. Nếu $Z = X$, thì $AB$ chứa $A$ và $X$, nên nó là đường thẳng $PX$, và $B$ nằm trên $PX$ và trên $PY$. Khi đó $B = P$, và điều này đã bị loại trừ. Vậy $A, X, Z$ không cùng nằm trên một đường thẳng. Điểm $P$ nằm trên cạnh $AX$, và $G$ nằm trên cạnh $AZ$, và cả hai điểm đều khác $A$. Theo @lem:vebl-triangle, đường thẳng $PG$ cắt $XZ = XY$ tại một điểm $X'$ của $U$. Vậy $G$ nằm trên đường thẳng $PX'$, và $G \in M$.

*Phần 2.* Theo phần 1, điểm $Q$ nằm trên một đường thẳng $PX$ với $X \in U$, và $Q \ne X$. Vậy $P$ nằm trên đường thẳng $QX$, và đường thẳng này nằm trong $\langle U, Q \rangle$. Vậy mỗi không gian con trong hai không gian con chứa không gian con kia.

*Phần 3.* Cho $M$ là hợp của $U$, $W$ và các đường thẳng $XY$ với $X \in U$, $Y \in W$ và $X \ne Y$. Với $S \subseteq W$, xét $\langle U \cup S \rangle$. Hợp của các không gian con này trên mọi tập hữu hạn $S$ là một không gian con, vì hai điểm bất kỳ của hợp này cùng nằm trong một không gian con trong số đó. Vậy hợp này là $\langle U, W \rangle$. Ta chỉ ra bằng quy nạp theo số điểm của $S$ rằng $\langle U \cup S \rangle \subseteq M$. Với $S = \emptyset$, điều này rõ ràng từ định nghĩa của $M$.

Cho $S = S' \cup \{Y_1\}$, cho $U' = \langle U \cup S' \rangle \subseteq M$, và cho $G \in \langle U', Y_1 \rangle$. Nếu $Y_1 \in U'$ hoặc $G = Y_1$, thì $G \in M$. Nếu không, theo phần 1, $G$ nằm trên một đường thẳng $Y_1 Z$ với $Z \in U'$. Nếu $Z \in U$ hoặc $Z \in W$, thì $G \in M$. Nếu không, $Z$ nằm trên một đường thẳng $X Y$ với $X \in U$ và $Y \in W$. Nếu $Y = Y_1$, thì $G$ nằm trên đường thẳng $X Y_1$. Cho $Y \ne Y_1$, và cho $m$ là đường thẳng $Y Y_1$, đường thẳng này nằm trong $W$. Điểm $G$ thuộc $\langle m, X \rangle$. Nếu $X \in m$, thì $G \in W$. Nếu không, theo phần 1, điểm $G$ nằm trên một đường thẳng $X Y'$ với $Y' \in m$. Vậy $G \in M$.
:::

::: figure fig:vebl-join {fig=g25-vebl-join width=0.72}
Một điểm $G$ của một đường thẳng $AB$, trong đó $A$ nằm trên $PX$ và $B$ nằm trên $PY$. Tiên đề Veblen-Young được dùng hai lần. Trước hết, $AB$ cắt $XY$ tại $Z$. Sau đó, đường thẳng $PG$ cắt $XY$ tại $X'$. Vậy $G$ nằm trên một đường thẳng đi từ $P$ tới một điểm của $U$.
:::

## Cơ sở

Một tập điểm $I$ là độc lập nếu không có điểm $P$ nào của $I$ thuộc $\langle I \setminus \{P\} \rangle$. Một cơ sở của một không gian con $U$ là một tập độc lập $I$ với $\langle I \rangle = U$. Ta dùng thêm một sự kiện, như trong phần 3 của bổ đề: một điểm của $\langle S \rangle$ đã thuộc $\langle S_0 \rangle$ với một tập con hữu hạn $S_0$ nào đó của $S$.

::: theorem thm:vebl-basis (Cơ sở của một không gian con) {lean="none: this library has not stated it yet"}
Cho $U$ là một không gian con của $\mathcal{P}$.

1. Mỗi tập điểm độc lập của $U$ nằm trong một cơ sở của $U$.
2. Nếu $U$ có một cơ sở với $n$ điểm, thì mỗi tập độc lập trong $U$ có nhiều nhất $n$ điểm, và mỗi cơ sở của $U$ có đúng $n$ điểm.
:::

::: proof
*Một điểm ở ngoài.* Cho $I$ là một tập độc lập và cho $P$ là một điểm không thuộc $\langle I \rangle$. Khi đó $I \cup \{P\}$ là độc lập. Giả sử rằng tập này không độc lập. Điểm $P$ không thuộc $\langle I \rangle$, nên có một $Q \in I$ thuộc $\langle J, P \rangle$ với $J = I \setminus \{Q\}$. Vì $I$ là độc lập, $Q$ không thuộc $\langle J \rangle$. Nếu $J$ rỗng, thì $Q = P$, và điều này sai. Nếu không, phần 2 của @lem:vebl-join cho $P \in \langle J, Q \rangle = \langle I \rangle$. Đây là một mâu thuẫn.

*Phần 1.* Cho $I$ là một tập độc lập trong $U$. Xét các tập điểm độc lập của $U$ chứa $I$, được sắp thứ tự theo quan hệ bao hàm. Hợp của một xích các tập như vậy là độc lập. Nếu không, một điểm $P$ của hợp thuộc không gian con sinh bởi hữu hạn điểm khác của hợp, và mọi điểm này nằm trong một phần tử của xích. Theo bổ đề Zorn (@thm:fld-zorn), có một tập tối đại $B$. Nếu $\langle B \rangle \ne U$, thì ta có thể thêm một điểm của $U$ không thuộc $\langle B \rangle$, trái với tính tối đại. Vậy $B$ là một cơ sở.

*Phần 2.* Cho $B$ là một cơ sở với $n$ điểm, và cho $P_1, \dots, P_k$ là các điểm khác nhau của một tập độc lập trong $U$. Ta chỉ ra với $j = 0, 1, \dots, k$ rằng $j \le n$ và rằng $P_1, \dots, P_j$ cùng với $n - j$ điểm nào đó của $B$ sinh ra $U$. Điều này đúng với $j = 0$. Giả sử điều này đúng với $j < k$, với các điểm $B_1, \dots, B_{n - j}$ của $B$. Điểm $P_{j + 1}$ không thuộc $\langle P_1, \dots, P_j \rangle$, nhưng nó thuộc $U$. Vậy $n - j \ge 1$, và có một chỉ số đầu tiên $i$ với $P_{j + 1} \in \langle P_1, \dots, P_j, B_1, \dots, B_i \rangle$. Vì $i$ là chỉ số đầu tiên, $P_{j + 1}$ không thuộc $\langle P_1, \dots, P_j, B_1, \dots, B_{i - 1} \rangle$, nên $B_i$ cũng không thuộc không gian con này. Theo phần 2 của @lem:vebl-join, điểm $B_i$ thuộc $\langle P_1, \dots, P_j, B_1, \dots, B_{i - 1}, P_{j + 1} \rangle$. Vậy ta có thể bỏ $B_i$ khi ta thêm $P_{j + 1}$. Đây là mệnh đề với $j + 1$.

Vậy $k \le n$. Cho $B'$ là một cơ sở khác. Cơ sở này có nhiều nhất $n$ điểm, và khi đổi vai trò, số điểm của $B$ không vượt quá số điểm của $B'$. Vậy $B'$ có $n$ điểm.
:::

Trong bước với chỉ số $i$, tập trước $B_i$ có thể rỗng. Điều này xảy ra với $j = 0$ và $i = 1$. Khi đó $P_1 = B_1$, và khẳng định cũng đúng.

Vậy ta có thể định nghĩa số chiều. Số chiều bằng số điểm trong một cơ sở trừ đi một. Ta viết $\dim U = n - 1$ nếu $U$ có một cơ sở với $n$ điểm, và $\dim U = \infty$ nếu $U$ không có cơ sở hữu hạn nào. Tập rỗng có số chiều $-1$, một điểm có số chiều $0$, và một đường thẳng có số chiều $1$. Một không gian con có số chiều $2$ được gọi là một mặt phẳng của $\mathcal{P}$. Theo định lý, một không gian con $U \subseteq W$ có số chiều hữu hạn thỏa $\dim U \le \dim W$, và đẳng thức chỉ xảy ra khi $U = W$. Nếu $P$ không thuộc $U$, thì $\dim \langle U, P \rangle = \dim U + 1$.

::: proposition prop:vebl-linear-dimension (Các không gian con của không gian của một không gian vectơ) {lean="none: Mathlib has the bijection as Projectivization.Subspace and submodules; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Cho $V$ là một không gian vectơ phải trên một vành chia. Nếu $V'$ là một không gian con tuyến tính của $V$, thì các điểm của nó tạo thành một không gian con của $\mathbf{P}(V)$, và mỗi không gian con của $\mathbf{P}(V)$ đến từ đúng một $V'$. Nếu $\dim V' = n$ hữu hạn, thì không gian con đó có số chiều $n - 1$.
:::

::: proof
Đường thẳng qua hai điểm của $V'$ nằm trong $V'$. Vậy các điểm của $V'$ tạo thành một không gian con. Ngược lại, cho $U$ là một không gian con của $\mathbf{P}(V)$, và cho $V'$ là tập các vectơ $v$ với $v = 0$ hoặc $[v] \in U$. Tập này chứa mọi bội của các phần tử của nó. Nếu $[u]$ và $[v]$ là các điểm khác nhau của $U$, thì $[u + v]$ nằm trên đường thẳng của chúng, nên $u + v \in V'$. Nếu hai điểm này bằng nhau, thì $u + v$ là một bội của $u$. Vậy $V'$ là một không gian con tuyến tính. Điều này cho một song ánh giữa các không gian con của $\mathbf{P}(V)$ và các không gian con tuyến tính của $V$, và song ánh này bảo toàn quan hệ bao hàm. Vậy không gian con nhỏ nhất chứa các điểm $[v_i]$ nào đó ứng với không gian con tuyến tính nhỏ nhất chứa các vectơ $v_i$. Nói cách khác, các điểm $[v_i]$ sinh ra $U$ khi và chỉ khi các vectơ $v_i$ sinh ra $V'$. Vậy các cơ sở tương ứng với các cơ sở, với cùng số phần tử.
:::

Vậy chữ $n$ trong $\mathbf{P}^n(D)$ là số chiều theo nghĩa của mục này.

## Không gian nối và giao

::: theorem thm:vebl-dimension-formula (Số chiều của không gian nối và của giao) {lean="none: this library has not stated it yet"}
Cho $U$ và $W$ là các không gian con của $\mathcal{P}$ có số chiều hữu hạn. Khi đó
$$ \dim U + \dim W = \dim \langle U, W \rangle + \dim (U \cap W) . $$ {#eq:vebl-dimension}
:::

::: proof
Nếu một trong hai không gian con là rỗng, thì hai vế bằng nhau. Cho $U$ và $W$ khác rỗng. Lấy một cơ sở $C$ của $U \cap W$. Theo @thm:vebl-basis, có các tập hữu hạn $A$ và $B$ sao cho $C \cup A$ là một cơ sở của $U$ và $C \cup B$ là một cơ sở của $W$, trong đó $A$ và $B$ không có điểm nào trong $C$. Tập $C \cup A \cup B$ sinh ra $\langle U, W \rangle$. Ta chỉ ra rằng tập này độc lập và rằng $A$ và $B$ không có điểm chung. Khi đó vế trái của @eq:vebl-dimension là $(|C| + |A| - 1) + (|C| + |B| - 1)$, và vế phải là $(|C| + |A| + |B| - 1) + (|C| - 1)$. Hai số này bằng nhau.

Cho $B = \{B_1, \dots, B_r\}$, và thêm lần lượt các điểm này vào $C \cup A$. Theo bước đầu tiên trong chứng minh của @thm:vebl-basis, chỉ cần chỉ ra rằng $B_j$ không thuộc $\langle U, W' \rangle$, trong đó $W' = \langle C, B_1, \dots, B_{j - 1} \rangle$. Giả sử rằng $B_j$ thuộc không gian con này. Tập $C \cup B$ là độc lập, nên $B_j$ không thuộc $W'$. Ngoài ra $B_j$ không thuộc $U$, vì nếu không thì nó thuộc $U \cap W = \langle C \rangle \subseteq W'$. Nếu $W'$ rỗng, thì $\langle U, W' \rangle = U$, và ta có một mâu thuẫn. Nếu không, phần 3 của @lem:vebl-join cho $X \in U$ và $Y \in W'$ sao cho $B_j$ nằm trên $XY$. Các điểm $B_j$ và $Y$ là các điểm khác nhau của $W$, nên đường thẳng $B_j Y$ nằm trong $W$, và $X \in W$. Vậy $X \in U \cap W = \langle C \rangle \subseteq W'$. Khi đó đường thẳng $XY$ nằm trong $W'$, và $B_j$ cũng vậy. Đây là một mâu thuẫn.
:::

::: example ex:vebl-two-planes (Hai mặt phẳng có một điểm chung)
Trong một không gian có số chiều $3$, hai mặt phẳng khác nhau cắt nhau theo một đường thẳng, vì $2 + 2 = 3 + 1$. Trong số chiều $4$, hai mặt phẳng có thể chỉ cắt nhau tại một điểm, vì $2 + 2 = 4 + 0$. Lấy trong $\mathbf{P}^4(\mathbb{F}_2)$ mặt phẳng sinh bởi $e_1, e_2, e_3$ và mặt phẳng sinh bởi $e_3, e_4, e_5$. Một vectơ thuộc cả hai mặt phẳng chỉ có chữ số thứ ba khác $0$. Vậy điểm chung là $e_3$. Chương trình kiểm tra mọi cặp không gian con của $\mathbf{P}^4(\mathbb{F}_2)$. Không gian này có $31$ điểm, $155$ đường thẳng, $155$ mặt phẳng và $31$ không gian con có số chiều $3$, và @eq:vebl-dimension đúng với mỗi cặp.
:::

Hai hệ quả được dùng liên tục. Hai đường thẳng khác nhau trong một mặt phẳng cắt nhau, vì $1 + 1 = 2 + 0$. Vậy theo @prop:vebl-plane, mỗi mặt phẳng của $\mathcal{P}$ là một mặt phẳng xạ ảnh theo nghĩa của Chương 1. Và ba điểm không cùng nằm trên một đường thẳng thì nằm trong đúng một mặt phẳng.

::: proposition prop:vebl-hyperplane (Siêu phẳng) {lean="none: this library has not stated it yet"}
Cho $H$ là một siêu phẳng của $\mathcal{P}$.

1. Mỗi đường thẳng có một điểm trong $H$. Nếu đường thẳng đó không nằm trong $H$, thì nó có đúng một điểm trong $H$.
2. Nếu $E$ là một mặt phẳng không nằm trong $H$, thì $E \cap H$ là một đường thẳng.
3. Nếu $\mathcal{P}$ có số chiều hữu hạn $d$, thì các siêu phẳng là các không gian con có số chiều $d - 1$.
:::

::: proof
*Phần 1.* Cho $m$ là một đường thẳng không nằm trong $H$, và cho $P$ là một điểm của $m$ không thuộc $H$. Khi đó $\langle H, P \rangle = \mathcal{P}$. Siêu phẳng $H$ không rỗng, vì $\mathcal{P}$ có hai điểm và $\{P\}$ là một không gian con nằm thực sự giữa $\emptyset$ và $\mathcal{P}$. Cho $Q \ne P$ là một điểm khác của $m$. Theo @lem:vebl-join, điểm $Q$ nằm trên một đường thẳng $PX$ với $X \in H$. Đường thẳng này là $m$. Nếu có hai điểm trong $H$, thì đường thẳng này sẽ nằm trong $H$.

*Phần 2.* Tập $E \cap H$ là một không gian con của $E$ và không phải là toàn bộ $E$. Vậy số chiều của tập này nhiều nhất là $1$. Nếu tập này là một điểm hoặc rỗng, thì một đường thẳng nào đó của mặt phẳng $E$ không cắt tập này, trái với phần 1. Vậy tập này là một đường thẳng.

*Phần 3.* Cho $U \ne \mathcal{P}$ là một không gian con, và cho $P$ là một điểm không thuộc $U$. Khi đó $\dim \langle U, P \rangle = \dim U + 1$. Nếu $\dim U = d - 1$, thì $\langle U, P \rangle = \mathcal{P}$ với mỗi điểm $P$ như vậy, nên $U$ là một siêu phẳng. Nếu $U$ là một siêu phẳng, thì $\langle U, P \rangle = \mathcal{P}$, nên $\dim U = d - 1$.
:::

::: check chk:vebl-dimension
1. Hai mặt phẳng của $\mathbf{P}^5(\mathbb{R})$ có thể không có điểm chung nào không? Cho một ví dụ hoặc một lý do.
2. Cho $U$ là một đường thẳng và $W$ là một mặt phẳng trong một không gian có số chiều $4$. $U \cap W$ và $\langle U, W \rangle$ có thể có những số chiều nào?
3. Trong phần 1 của @lem:vebl-join, ở đâu ta dùng điều kiện $P$ không thuộc $U$?
:::
