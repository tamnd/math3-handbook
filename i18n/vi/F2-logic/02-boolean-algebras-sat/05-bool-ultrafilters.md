---
title: Lọc, siêu lọc và định lý Stone
source: content/F2-logic/02-boolean-algebras-sat/05-bool-ultrafilters.md
source_hash: "bb1df2ec"
translator: agent
reviewed_by: ""
---

Một đại số Boole vô hạn có thể không có nguyên tử nào, nên chứng minh của @thm:bool-finite-representation không mở rộng được. M. H. Stone chứng minh vào năm 1936 rằng mỗi đại số Boole đẳng cấu với một đại số tập hợp [@stone1936]. Chứng minh của ông thay các nguyên tử bằng các iđêan tối đại, còn ta dùng khái niệm đối ngẫu. Một nguyên tử $a$ của một đại số hữu hạn được xác định bởi tập các phần tử nằm trên nó, và các tập này có một mô tả có nghĩa trong mọi đại số Boole. Đó là các siêu lọc.

## Lọc

::: definition def:bool-filter (Lọc)
Một **lọc** của một đại số Boole $B$ là một tập con $F \subseteq B$ sao cho $1 \in F$; nếu $a, b \in F$ thì $a \wedge b \in F$; và nếu $a \in F$ và $a \leq b$ thì $b \in F$. Lọc là thực sự nếu $0 \notin F$.
:::

::: lean def:bool-filter
:::

Một lọc là một tập các phần tử “lớn”, và nó là thực sự khi nó không chứa mọi thứ. Ví dụ:

1. Với mỗi $a \in B$, tập $\{b : a \leq b\}$ là một lọc, gọi là lọc chính của $a$. Nó là thực sự khi $a \neq 0$.
2. Trong $\mathcal{P}(\mathbb{N})$, các tập đối hữu hạn tạo thành một lọc thực sự không phải là lọc chính.
3. Trong $\mathcal{L}_V$, với một tập công thức $\Gamma$, các lớp $[\varphi]$ với $\Gamma \models \varphi$ tạo thành một lọc. Lọc này là thực sự khi và chỉ khi $\Gamma$ thỏa được, theo @prop:plf-consequence-unsat.

Khái niệm đối ngẫu, với $0$, $\vee$ và “nằm dưới”, là iđêan.

Nếu $F$ là một lọc và $b \in B$ thì tập $\{c : u \wedge b \leq c \text{ với ít nhất một } u \in F\}$ là một lọc. Đó là lọc nhỏ nhất chứa $F$ và $b$, gọi là lọc sinh bởi $F$ và $b$. Nó là thực sự khi và chỉ khi $u \wedge b \neq 0$ với mọi $u \in F$.

## Siêu lọc

::: definition def:bool-ultrafilter (Siêu lọc)
Một **siêu lọc** của $B$ là một lọc thực sự $U$ không nằm trong lọc thực sự nào khác. Ta viết $\operatorname{Ult}(B)$ cho tập các siêu lọc của $B$.
:::

::: lean def:bool-ultrafilter
:::

Vậy một siêu lọc là một phần tử tối đại của tập các lọc thực sự, sắp thứ tự theo $\subseteq$. Trong một đại số Boole hữu hạn, các siêu lọc là các lọc chính của các nguyên tử (@fig:bool-ultrafilter).

::: figure fig:bool-ultrafilter {fig=f2-bool-ultrafilter width=0.55}
Hình lập phương $\mathcal{P}(\{a, b, c\})$ với siêu lọc gồm các tập chứa $a$ được đánh dấu. Đó là tập các phần tử nằm trên nguyên tử $\{a\}$, và nó chứa đúng một phần tử trong mỗi cặp gồm $A$ và phần bù của nó.
:::

::: proposition prop:bool-ultrafilter-char (Siêu lọc)
Với một lọc thực sự $U$ của $B$, các điều sau tương đương:

1. $U$ là một siêu lọc;
2. với mỗi $a \in B$, $a \in U$ hoặc $a' \in U$;
3. với mọi $a, b \in B$, nếu $a \vee b \in U$ thì $a \in U$ hoặc $b \in U$.
:::

::: proof
Ta chứng minh 1 và 2 tương đương; @exr:bool-ultrafilter-char thêm vào điều 3. Cho $U$ là một siêu lọc và $a \notin U$. Lọc sinh bởi $U$ và $a$ lớn hơn $U$, nên nó không thực sự, và $u \wedge a = 0$ với một $u \in U$ nào đó. Khi đó $u = u \wedge (a \vee a') = u \wedge a'$, nên $u \leq a'$ và $a' \in U$. Ngược lại, cho $U$ thỏa mãn 2, và cho $G \supseteq U$ là một lọc có một phần tử $a \in G \setminus U$. Khi đó $a' \in U \subseteq G$, nên $0 = a \wedge a' \in G$, và $G$ không thực sự.
:::

::: lean prop:bool-ultrafilter-char
:::

Siêu lọc là các đồng cấu vào $\mathbf{2}$ dưới một hình thức thứ hai. Nếu $g \colon B \to \mathbf{2}$ là một đồng cấu thì $\{a : g(a) = 1\}$ là một siêu lọc. Nếu $U$ là một siêu lọc thì hàm $g_U(a) = 1$ với $a \in U$ và $g_U(a) = 0$ trong trường hợp ngược lại là một đồng cấu: nó giữ $\wedge$ vì $U$ là một lọc, và giữ phần bù theo @prop:bool-ultrafilter-char. Với $\mathcal{L}_V$, điều này nói rằng các siêu lọc lại chính là các phép gán chân trị: $v$ cho siêu lọc gồm các lớp của các công thức mà $v$ thỏa.

## Bổ đề siêu lọc

::: lemma lem:bool-ultrafilter-exists (Bổ đề siêu lọc, trường hợp đếm được)
Cho $B$ là một đại số Boole đếm được. Mỗi lọc thực sự $F$ của $B$ nằm trong một siêu lọc.
:::

::: proof
Liệt kê các phần tử của $B$ thành $b_0, b_1, b_2, \dots$. Đặt $F_0 = F$. Cho một lọc thực sự $F_k$, gọi $F_{k+1}$ là lọc sinh bởi $F_k$ và $b_k$ nếu lọc này thực sự, và là lọc sinh bởi $F_k$ và $b_k'$ trong trường hợp ngược lại. Trong trường hợp đó lọc thứ hai là thực sự: nếu $u \wedge b_k = 0$ và $w \wedge b_k' = 0$ với $u, w \in F_k$ thì $u \leq b_k'$ và $w \leq b_k$, nên $u \wedge w \leq b_k' \wedge b_k = 0$ và $0 \in F_k$, điều này sai.

Gọi $U$ là hợp của xích $F_0 \subseteq F_1 \subseteq \dots$. Mỗi điều kiện của một lọc liên quan đến tối đa hai phần tử, và chúng nằm trong cùng một $F_k$, nên $U$ là một lọc, và $0 \notin U$. Với mỗi $k$, $b_k$ hoặc $b_k'$ nằm trong $F_{k+1} \subseteq U$. Theo @prop:bool-ultrafilter-char, $U$ là một siêu lọc.
:::

::: lean lem:bool-ultrafilter-exists
:::

Chứng minh đưa ra một quyết định cho mỗi phần tử, theo thứ tự của danh sách. Với một $B$ không đếm được, chẳng hạn $\mathcal{P}(\mathbb{N})$, không có danh sách nào như vậy. Bổ đề vẫn đúng, nhưng chứng minh của nó cần bổ đề Zorn, và mục Liên kết của chương này đưa ra chứng minh đó.

## Định lý biểu diễn Stone

::: theorem thm:bool-stone (Định lý biểu diễn Stone)
Cho $B$ là một đại số Boole trong đó mỗi lọc thực sự nằm trong một siêu lọc, chẳng hạn một đại số đếm được. Đặt $X = \operatorname{Ult}(B)$ và $s(a) = \{U \in X : a \in U\}$. Khi đó $s$ là một đồng cấu đơn ánh từ $B$ vào $\mathcal{P}(X)$. Vậy $B$ đẳng cấu với đại số Boole $s(B)$ gồm các tập con của $X$.
:::

::: proof
Với một siêu lọc $U$, $a \wedge b \in U$ khi và chỉ khi $a \in U$ và $b \in U$, vì $U$ là một lọc, nên $s(a \wedge b) = s(a) \cap s(b)$. Theo @prop:bool-ultrafilter-char, đúng một trong hai phần tử $a$ và $a'$ nằm trong $U$, nên $s(a') = X \setminus s(a)$. Vậy $s$ là một đồng cấu.

Cho $a \neq b$. Khi đó $a \not\leq b$ hoặc $b \not\leq a$; giả sử $a \not\leq b$. Khi đó $a \wedge b' \neq 0$, vì nếu không thì $a = a \wedge (b \vee b') = a \wedge b$. Lọc chính của $a \wedge b'$ là thực sự, nên nó nằm trong một siêu lọc $U$. Khi đó $a \in U$ và $b' \in U$, nên $b \notin U$. Vậy $U \in s(a) \setminus s(b)$, và $s(a) \neq s(b)$.
:::

::: lean thm:bool-stone
:::

Ánh xạ $s$ là **biểu diễn Stone** của $B$. Với $B$ hữu hạn, các siêu lọc là các lọc chính của các nguyên tử, và $s$ là ánh xạ $h$ của @thm:bool-finite-representation. Với $\mathcal{L}_V$, $X$ là tập các phép gán chân trị trên $V$ và $s([\varphi])$ là tập các phép gán thỏa $\varphi$. Vậy mỗi công thức được biểu diễn bởi tập các phép gán thỏa nó, và thứ tự $\models$ trở thành quan hệ bao hàm giữa các tập phép gán, như ở Chương 1.

::: check chk:bool-ultrafilters
1. Liệt kê các siêu lọc của $\mathcal{P}(\{a, b, c\})$.
2. $\{A \subseteq \{a, b, c\} : a \in A \text{ và } b \in A\}$ có phải là một lọc không? Có phải là một siêu lọc không?
3. Trong $\mathcal{L}_{\{p, q\}}$, siêu lọc nào ứng với phép gán $p = 1$, $q = 0$? Gọi tên nguyên tử mà nó chứa.
:::
