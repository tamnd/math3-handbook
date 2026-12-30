---
title: "Các sắp xếp"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/02-har-arrangements.md
source_hash: "e0b0b2c4"
translator: agent
reviewed_by: ""
---

Mục này ấn định các từ dùng cho những tập hữu hạn các siêu phẳng trên một trường. Trong cả chương, $\mathbb{K}$ là một trường và $n \ge 0$ là một số nguyên. Phép khử, hạng của một ma trận và các kết quả của A1 về hệ phương trình tuyến tính đúng trên mọi trường (@sec:other-fields). Các chứng minh của A1 về cơ sở, số chiều và định thức cũng chỉ dùng các quy tắc của một trường. Chúng ta dùng tất cả các kết quả này trên $\mathbb{K}$.

## Siêu phẳng

Với $a, x \in \mathbb{K}^n$, viết $a \cdot x = a_1 x_1 + \dots + a_n x_n$. Một *không gian con afin* của $\mathbb{K}^n$ là một tập $v + V = \{ v + w : w \in V \}$, trong đó $v \in \mathbb{K}^n$ và $V$ là một không gian con. Tập này xác định $V$, vì không gian con đó gồm mọi hiệu của hai điểm thuộc tập này, và *số chiều* của nó là $\dim V$. Cho $A$ là một ma trận $m \times n$ có hạng $\rho$, và giả sử $A x = b$ có nghiệm. Theo @thm:solution-structure và @thm:rank-nullity, các nghiệm lập thành một không gian con afin có số chiều $n - \rho$.

Một *siêu phẳng* của $\mathbb{K}^n$ là một tập $H = \{ x \in \mathbb{K}^n : a \cdot x = b \}$ với $a \neq 0$ và $b \in \mathbb{K}$, và $a$ là một *vectơ pháp tuyến* của $H$. Cho $u_1, \dots, u_n$ là cơ sở chính tắc của $\mathbb{K}^n$. Nếu $a_i \neq 0$ thì $(b / a_i) u_i \in H$, nên $H$ là một không gian con afin có số chiều $n - 1$. Toàn bộ không gian $\mathbb{K}^n$ không phải là một siêu phẳng, vì $a \neq 0$. Với $n = 0$, không gian $\mathbb{K}^0 = \{0\}$ không có siêu phẳng nào. Với $n = 1$, các siêu phẳng là các điểm $\{b / a\}$ của $\mathbb{K}$.

::: lemma lem:har-same-hyperplane (Hai siêu phẳng) {lean="none: Mathlib has `AffineSubspace` but no hyperplanes given by one equation; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $H = \{ a \cdot x = b \}$ và $H' = \{ a' \cdot x = b' \}$ là hai siêu phẳng của $\mathbb{K}^n$.

1. Nếu $H \subseteq H'$, thì $(a', b') = c \, (a, b)$ với một $c \neq 0$ nào đó trong $\mathbb{K}$, và $H = H'$.
2. Nếu $H \cap H' = \emptyset$, thì $a' = c \, a$ với một $c \neq 0$ nào đó.
3. Nếu $a'$ không phải là một bội của $a$, thì $H \cap H'$ là một không gian con afin có số chiều $n - 2$.
:::

::: proof
Cho $A$ là ma trận $2 \times n$ có hai hàng $a$ và $a'$. Khi đó $H \cap H'$ là tập nghiệm của $A x = (b, b')$. Hạng của $A$ là $1$ hoặc $2$.

1. Ở đây $H \cap H' = H$ khác rỗng và có số chiều $n - 1 = n - \operatorname{rank} A$, nên $\operatorname{rank} A = 1$. Theo @thm:row-rank-column-rank, không gian hàng có số chiều $1$, nên $a' = c \, a$ với $c \neq 0$. Với $x \in H$, ta được $b' = a' \cdot x = c \, (a \cdot x) = c \, b$. Khi đó $a' \cdot x = b'$ có nghĩa là $c \, (a \cdot x - b) = 0$, nên $H' = H$.
2. Nếu $\operatorname{rank} A = 2$, thì $[A \mid (b, b')]$ cũng có hạng $2$, vì nó có hai hàng. Theo @cor:consistency, hệ có nghiệm. Vì vậy, nếu giao rỗng thì $\operatorname{rank} A = 1$, và $a' = c \, a$ như ở phần 1.
3. Ở đây $\operatorname{rank} A = 2$, hệ có nghiệm như ở phần 2, và tập nghiệm có số chiều $n - 2$.
:::

Vậy một siêu phẳng xác định phương trình của nó, sai khác một nhân tử khác không. Hai siêu phẳng là *song song* nếu các vectơ pháp tuyến của chúng là bội của nhau. Cho $H$ và $H'$ song song và có một điểm chung $x$. Khi đó $a' = c \, a$ cho $b' = a' \cdot x = c \, b$, nên $H = H'$. Vậy hai siêu phẳng khác nhau hoặc song song và không có điểm chung, hoặc cắt nhau theo một không gian con afin có số chiều $n - 2$, theo phần 3 của bổ đề.

## Sắp xếp

::: definition def:har-arrangement (Sắp xếp siêu phẳng) {lean="none: Mathlib has `AffineSubspace` and `Module.finrank` but no hyperplane arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Một **sắp xếp siêu phẳng** trong $\mathbb{K}^n$ là một tập hữu hạn $\mathcal{A}$ gồm các siêu phẳng của $\mathbb{K}^n$. Với mỗi $H \in \mathcal{A}$, cố định một phương trình $a_H \cdot x = b_H$. Với $\mathcal{B} \subseteq \mathcal{A}$, gọi $\bigcap \mathcal{B}$ là giao của các siêu phẳng thuộc $\mathcal{B}$, trong đó $\bigcap \emptyset = \mathbb{K}^n$, và gọi $\operatorname{rank} \mathcal{B}$ là số chiều của bao tuyến tính của các vectơ $a_H$ với $H \in \mathcal{B}$. *Hạng* của $\mathcal{A}$ là $\operatorname{rank} \mathcal{A}$. Một tập $\mathcal{B} \subseteq \mathcal{A}$ là một *tập con tâm* nếu $\bigcap \mathcal{B} \neq \emptyset$. Sắp xếp $\mathcal{A}$ là một **sắp xếp tâm** nếu chính $\mathcal{A}$ là tập con tâm, và là một **sắp xếp cốt yếu** nếu $\operatorname{rank} \mathcal{A} = n$.
:::

Theo @lem:har-same-hyperplane, hạng không phụ thuộc vào các phương trình được chọn. Cho $A_{\mathcal{B}}$ là ma trận có các hàng $a_H$ với $H \in \mathcal{B}$, và cho $b_{\mathcal{B}}$ là cột gồm các số $b_H$. Khi đó $\bigcap \mathcal{B}$ là tập nghiệm của $A_{\mathcal{B}} x = b_{\mathcal{B}}$, và $\operatorname{rank} \mathcal{B} = \operatorname{rank} A_{\mathcal{B}}$ theo @thm:row-rank-column-rank. Theo @cor:consistency, $\mathcal{B}$ là tập con tâm khi và chỉ khi $\operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}] = \operatorname{rank} A_{\mathcal{B}}$, và khi đó
$$ \dim \bigcap \mathcal{B} = n - \operatorname{rank} \mathcal{B} . $$ {#eq:har-dim}

*Sắp xếp rỗng* $\emptyset$ trong $\mathbb{K}^n$ có hạng $0$. Nó là sắp xếp tâm, vì $\bigcap \emptyset = \mathbb{K}^n$, và nó chỉ cốt yếu khi $n = 0$. Sắp xếp duy nhất trong $\mathbb{K}^0$ là sắp xếp rỗng. Một sắp xếp trong $\mathbb{K}^1$ là một tập hữu hạn các điểm. Nó là sắp xếp tâm khi nó có nhiều nhất một điểm, và cốt yếu khi nó khác rỗng.

Ba đường thẳng của trường hợp 1 trong @sec:har-opening lập thành một sắp xếp cốt yếu không phải là sắp xếp tâm. Trong trường hợp 2, sắp xếp vừa là sắp xếp tâm vừa cốt yếu, còn trong trường hợp 3, nó cốt yếu nhưng không phải là sắp xếp tâm. Trong trường hợp 4, nó có hạng $1$, nên nó không phải là sắp xếp tâm và cũng không cốt yếu. Các *siêu phẳng tọa độ* $x_i = 0$ với $1 \le i \le n$ lập thành một sắp xếp tâm và cốt yếu trong $\mathbb{K}^n$.

## Vị trí tổng quát và tích

::: definition def:har-general-position (Vị trí tổng quát) {lean="none: Mathlib has `AffineIndependent` but no arrangements in general position; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Một sắp xếp $\mathcal{A}$ trong $\mathbb{K}^n$ là một **sắp xếp ở vị trí tổng quát** nếu mỗi $\mathcal{B} \subseteq \mathcal{A}$ có $\lvert \mathcal{B} \rvert \le n$ đều có giao $\bigcap \mathcal{B}$ khác rỗng với số chiều $n - \lvert \mathcal{B} \rvert$, và mỗi $\mathcal{B} \subseteq \mathcal{A}$ có $\lvert \mathcal{B} \rvert \ge n + 1$ đều thỏa mãn $\bigcap \mathcal{B} = \emptyset$.
:::

Theo @eq:har-dim, điều kiện thứ nhất nói rằng mọi tập gồm nhiều nhất $n$ vectơ pháp tuyến của $\mathcal{A}$ đều độc lập tuyến tính. Khi đó một tập $\mathcal{B}$ như vậy là tập con tâm theo @cor:consistency, vì $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ chỉ có $\lvert \mathcal{B} \rvert$ hàng. Sắp xếp rỗng và mọi sắp xếp chỉ có một siêu phẳng đều ở vị trí tổng quát. Các đường thẳng trong mặt phẳng ở vị trí tổng quát khi không có hai đường thẳng nào song song và không có ba đường thẳng nào đi qua cùng một điểm, như trong trường hợp 1 của @sec:har-opening. Với $m \ge 1$, các đường thẳng $y = kx + k^2$ trong $\mathbb{R}^2$, trong đó $k = 1, \dots, m$, là một ví dụ. Hai đường thẳng ứng với $k \neq l$ cắt nhau tại điểm $(-(k + l), -kl)$, và một đường thẳng thứ ba $y = jx + j^2$ chỉ đi qua điểm này nếu $(j - k)(j - l) = 0$.

Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$ và $\mathcal{B}$ là một sắp xếp trong $\mathbb{K}^{n'}$. *Tích* $\mathcal{A} \times \mathcal{B}$ của chúng là sắp xếp trong $\mathbb{K}^{n + n'}$ gồm các siêu phẳng $H \times \mathbb{K}^{n'}$ với $H \in \mathcal{A}$ và $\mathbb{K}^n \times H'$ với $H' \in \mathcal{B}$. Chẳng hạn, các siêu phẳng tọa độ của $\mathbb{K}^n$ lập thành tích của $n$ bản của sắp xếp $\{\{0\}\}$ trong $\mathbb{K}^1$.

## Đưa một sắp xếp về dạng cốt yếu

Một sắp xếp có hạng $r < n$ có một hướng mà dọc theo đó không có gì thay đổi. Trong trường hợp 4 của @sec:har-opening, ba đường thẳng $x = 0$, $x = 1$, $x = 2$ không phụ thuộc vào $y$, và sắp xếp là ba điểm $0, 1, 2$ của đường thẳng $\mathbb{R}$, nhân với $\mathbb{R}$. Mệnh đề sau làm điều này cho mọi sắp xếp và mọi trường.

::: proposition prop:har-essential (Dạng cốt yếu) {lean="none: Mathlib has `Submodule.IsCompl` and `Module.finrank` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$ có hạng $r$, và cho $W = \{ w \in \mathbb{K}^n : a_H \cdot w = 0 \text{ với mọi } H \in \mathcal{A} \}$. Khi đó $\dim W = n - r$. Cho $U$ là một không gian con sao cho $U + W = \mathbb{K}^n$ và $U \cap W = \{0\}$, và cho $\varphi : \mathbb{K}^r \to U$ là một song ánh tuyến tính. Với $H \in \mathcal{A}$, đặt $H^{e} = \varphi^{-1}(H \cap U)$.

1. Mỗi $H^{e}$ là một siêu phẳng của $\mathbb{K}^r$, và $H \mapsto H^{e}$ là đơn ánh. Vậy $\mathcal{A}^{e} = \{ H^{e} : H \in \mathcal{A} \}$ là một sắp xếp trong $\mathbb{K}^r$ có $\lvert \mathcal{A} \rvert$ siêu phẳng.
2. Sắp xếp $\mathcal{A}^{e}$ là cốt yếu.
3. Với $\mathcal{B} \subseteq \mathcal{A}$, đặt $\mathcal{B}^{e} = \{ H^{e} : H \in \mathcal{B} \}$. Khi đó $\bigcap \mathcal{B} \neq \emptyset$ khi và chỉ khi $\bigcap \mathcal{B}^{e} \neq \emptyset$, và trong trường hợp này $\dim \bigcap \mathcal{B}^{e} = \dim \bigcap \mathcal{B} - (n - r)$. Ánh xạ $x \mapsto \varphi^{-1}(x \cap U)$ là một song ánh từ họ các tập $\bigcap \mathcal{B}$ khác rỗng lên họ các tập $\bigcap \mathcal{B}^{e}$ khác rỗng, và $x \subseteq y$ khi và chỉ khi $\varphi^{-1}(x \cap U) \subseteq \varphi^{-1}(y \cap U)$.
:::

Một không gian con $U$ như vậy tồn tại. Thật vậy, mở rộng một cơ sở của $W$ thành một cơ sở của $\mathbb{K}^n$ (@thm:basis-exists), và lấy $U$ là bao tuyến tính của các vectơ được thêm vào. Ta gọi $\mathcal{A}^{e}$ là một *dạng cốt yếu* của $\mathcal{A}$.

::: proof
Không gian $W$ là không gian null của $A_{\mathcal{A}}$, và ma trận này có hạng $r$, nên $\dim W = n - r$ theo @thm:rank-nullity. Theo @thm:dimension-of-sum, $\dim U = r$.

Bước 1. Cho $x = \bigcap \mathcal{B}$ khác rỗng. Theo @thm:solution-structure, $x = v + V$, trong đó $V$ là không gian null của $A_{\mathcal{B}}$, và $W \subseteq V$. Vậy $x + W = x$. Mỗi $y \in x$ có dạng $y = u + w$ với $u \in U$ và $w \in W$, và $u = y - w \in x$. Do đó $x \cap U \neq \emptyset$ và $x = (x \cap U) + W$. Nói riêng, $x$ được xác định bởi $x \cap U$, và $x \subseteq y$ khi và chỉ khi $x \cap U \subseteq y \cap U$, với $x$ và $y$ là các tập khác rỗng thuộc loại này.

Bước 2. Lấy $u \in x \cap U$. Khi đó $x \cap U = u + (V \cap U)$. Mỗi $v' \in V$ có dạng $u' + w'$ với $u' \in U$, $w' \in W$, và $u' = v' - w' \in V$. Vậy $V = (V \cap U) + W$ với $(V \cap U) \cap W = \{0\}$, và $\dim (V \cap U) = \dim V - (n - r)$ theo @thm:dimension-of-sum. Song ánh $\varphi^{-1}$ giữ nguyên số chiều.

Bước 3. Vì $\varphi$ là một song ánh lên $U$, ta được $\varphi^{-1}(\bigcap \mathcal{B} \cap U) = \bigcap \mathcal{B}^{e}$. Cùng với các bước 1 và 2, điều này chứng minh phần 3.

Bước 4. Với $H \in \mathcal{A}$, ta có $H^{e} = \{ y \in \mathbb{K}^r : a_H \cdot \varphi(y) = b_H \} = \{ y : a'_H \cdot y = b_H \}$, trong đó $a'_H = (a_H \cdot \varphi(u_1), \dots, a_H \cdot \varphi(u_r))$ và $u_1, \dots, u_r$ là cơ sở chính tắc của $\mathbb{K}^r$. Theo bước 2, $H^{e}$ có số chiều $r - 1$. Nếu $a'_H = 0$, tập này sẽ rỗng hoặc bằng cả $\mathbb{K}^r$, nên $a'_H \neq 0$ và $H^{e}$ là một siêu phẳng. Theo bước 1, $H^{e}$ xác định $H$. Điều này chứng minh phần 1.

Bước 5. Ánh xạ $f(a) = (a \cdot \varphi(u_1), \dots, a \cdot \varphi(u_r))$ là tuyến tính, và nó biến bao tuyến tính $S$ của các vectơ $a_H$ thành bao tuyến tính của các vectơ $a'_H$. Cho $a \in S$ với $f(a) = 0$. Khi đó $a \cdot u = 0$ với $u \in U$, và $a \cdot w = 0$ với $w \in W$, vì $a$ là một tổ hợp của các $a_H$. Vậy $a \cdot y = 0$ với mọi $y \in U + W = \mathbb{K}^n$, và $a = 0$. Do đó $f$ là đơn ánh trên $S$, các vectơ $a'_H$ sinh ra một không gian có số chiều $r$, và $\mathcal{A}^{e}$ là cốt yếu.
:::

Dạng cốt yếu phụ thuộc vào $U$ và $\varphi$, nhưng theo phần 3, thứ tự của các giao của nó thì không. Với trường hợp 4 của @sec:har-opening, lấy $U = \{ (s, 0) \}$ và $\varphi(s) = (s, 0)$. Khi đó $\mathcal{A}^{e}$ là tập gồm các điểm $0, 1, 2$ của $\mathbb{R}$. Nếu $r = n$, thì $W = \{0\}$ và $U = \mathbb{K}^n$. Nếu $\mathcal{A}$ rỗng, thì $r = 0$ và $\mathcal{A}^{e}$ là sắp xếp rỗng trong $\mathbb{K}^0$.

::: check chk:har-arrangements

1. Tìm hạng của $\{ \{0\}, \{1\} \}$ trong $\mathbb{K}^1$. Nó có phải là sắp xếp tâm không? Nó có cốt yếu không?
2. Những phương trình nào trong các phương trình $x + y = 1$, $2x + 2y = 2$ và $x + y = 2$ xác định cùng một đường thẳng của $\mathbb{Q}^2$? Sắp xếp của ba phương trình này có bao nhiêu đường thẳng?
3. Cho $\mathcal{A}$ gồm $x_1 = x_2$ và $x_2 = x_3$ trong $\mathbb{K}^3$. Tìm $W$, một không gian con $U$ và một dạng cốt yếu của $\mathcal{A}$.
:::
