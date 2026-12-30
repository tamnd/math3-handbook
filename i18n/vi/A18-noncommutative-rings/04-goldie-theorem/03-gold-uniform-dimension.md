---
title: "Chiều đều"
source: content/A18-noncommutative-rings/04-goldie-theorem/03-gold-uniform-dimension.md
source_hash: "c5935894"
translator: agent
reviewed_by: ""
---

Một không gian vectơ có số chiều vì mọi cơ sở của nó có cùng số phần tử. Một môđun không chứa tổng trực tiếp vô hạn nào có một loại số chiều yếu hơn: hai tổng trực tiếp cốt yếu bất kỳ, có các số hạng là môđun con đều, thì có cùng số số hạng.

## Tổng trực tiếp

Một họ $(V_i)_{i \in I}$ các môđun con của $M$ là độc lập, và tổng của nó là tổng trực tiếp, khi mỗi đẳng thức $v_{i_1} + \cdots + v_{i_k} = 0$ với $v_{i_j} \in V_{i_j}$ và các chỉ số khác nhau buộc mọi $v_{i_j} = 0$. Với một họ hữu hạn, điều này nghĩa là $V_j \cap \sum_{i \neq j} V_i = 0$ với mỗi $j$. Nếu tổng $V_1 \oplus \cdots \oplus V_k$ là tổng trực tiếp và $V \cap (V_1 \oplus \cdots \oplus V_k) = 0$, thì $V_1 \oplus \cdots \oplus V_k \oplus V$ là tổng trực tiếp. Ta nói $M$ chứa một tổng trực tiếp vô hạn khi $M$ có một họ độc lập các môđun con khác không đánh chỉ số bởi $\mathbb{N}$.

## Định lý

::: theorem thm:gold-uniform-dimension (Chiều đều) {lean="none: Mathlib has no uniform dimension"}
Cho $M$ là một môđun không chứa tổng trực tiếp vô hạn nào của các môđun con khác không.

1. Nếu $M \neq 0$, thì $M$ có một môđun con đều.
2. Có các môđun con đều $U_1, \ldots, U_n$ của $M$, với một $n \geq 0$ nào đó, sao cho $U_1 \oplus \cdots \oplus U_n \subseteq_e M$.
3. Cho $U_1 \oplus \cdots \oplus U_n \subseteq_e M$ với mỗi $U_i$ là môđun đều. Nếu $V_1 \oplus \cdots \oplus V_m$ là một tổng trực tiếp của các môđun con khác không của $M$, thì $m \leq n$.

Vậy số $n$ trong phần 2 như nhau với mọi cách chọn các $U_i$.
:::

Chứng minh phần 3 lần lượt đổi từng $V_j$ lấy một $U_i$, và @fig:gold-uniform vẽ một bước đổi.

::: proof
1. Giả sử $M \neq 0$ không có môđun con đều nào. Khi đó không môđun con khác không $B$ nào của $M$ là đều, nên $B$ có các môđun con khác không $A'$ và $B'$ với $A' \cap B' = 0$. Đặt $B_0 = M$. Chọn các môđun con khác không $A_1, B_1$ của $B_0$ với $A_1 \cap B_1 = 0$. Rồi chọn các môđun con khác không $A_2, B_2$ của $B_1$ với $A_2 \cap B_2 = 0$, và cứ tiếp tục như thế: với mỗi $k \geq 1$, ta chọn $A_{k+1}, B_{k+1} \subseteq B_k$ khác không với $A_{k+1} \cap B_{k+1} = 0$. Đây là vô hạn lần chọn, mỗi lần phụ thuộc vào lần trước. Với $j > k$, ta có $A_j \subseteq B_{j-1} \subseteq B_k$.

Ta chỉ ra rằng họ $(A_k)$ là độc lập. Cho $a_k + a_{k+1} + \cdots + a_j = 0$ với $a_i \in A_i$. Khi đó $a_k = -(a_{k+1} + \cdots + a_j)$ nằm trong $A_k \cap B_k = 0$. Quy nạp theo số số hạng, mọi $a_i$ bằng $0$. Vậy $M$ chứa tổng trực tiếp vô hạn $A_1 \oplus A_2 \oplus \cdots$, mâu thuẫn.

2. Nếu $M = 0$, lấy $n = 0$: tổng rỗng $0$ cốt yếu trong $0$. Cho $M \neq 0$. Theo phần 1, $M$ có một môđun con đều $U_1$. Giả sử đã chọn được các môđun con đều $U_1, \ldots, U_k$ có tổng trực tiếp $S_k$. Nếu $S_k \subseteq_e M$, ta dừng với $n = k$. Nếu không, có một môđun con khác không $N$ với $N \cap S_k = 0$. Môđun $N$ không chứa tổng trực tiếp vô hạn nào, vì $M$ không chứa, nên phần 1 cho một môđun con đều $U_{k+1}$ của $N$. Khi đó $U_{k+1} \cap S_k = 0$, và $S_{k+1} = S_k \oplus U_{k+1}$ là tổng trực tiếp. Nếu ta không bao giờ dừng, thì các $U_k$ đã chọn tạo thành một tổng trực tiếp vô hạn trong $M$. Vậy quá trình này dừng. Ở mỗi bước, nó chọn một $N$ và một $U_{k+1}$.

3. Trước hết là bước đổi. Cho $(X_1, \ldots, X_m)$ là một họ độc lập các môđun con khác không, và đặt $W = X_2 + \cdots + X_m$. Ta khẳng định rằng $W \cap U_i = 0$ với một $i$ nào đó. Giả sử không phải vậy. Khi đó $W \cap U_i$ là một môđun con khác không của môđun đều $U_i$, nên $W \cap U_i \subseteq_e U_i$ với mỗi $i$. Theo @prop:gold-essential-rules[4],
$$ (W \cap U_1) \oplus \cdots \oplus (W \cap U_n) \subseteq_e U_1 \oplus \cdots \oplus U_n , $$
và theo @prop:gold-essential-rules[1], vế trái cốt yếu trong $M$. Vế trái nằm trong $W$, nên $W \subseteq_e M$, cũng theo phần 1 đó. Nhưng $W \cap X_1 = 0$ và $X_1 \neq 0$, mâu thuẫn. Vậy có $i$ với $U_i \cap W = 0$, và khi đó $(U_i, X_2, \ldots, X_m)$ lại là một họ độc lập các môđun con khác không.

Bây giờ bắt đầu với $(V_1, \ldots, V_m)$. Giả sử sau $k - 1$ bước đổi, họ
$$ (U_{i_1}, \ldots, U_{i_{k-1}}, V_k, \ldots, V_m) $$
là độc lập. Áp dụng bước đổi cho họ này, với $V_k$ đóng vai trò của $X_1$. Bước đổi cho một chỉ số $i_k$ sao cho $U_{i_k}$ chỉ giao tổng của các phần tử còn lại của họ tại $0$. Tổng của các phần tử còn lại chứa mỗi $U_{i_j}$ với $j < k$, và $U_{i_j} \neq 0$. Vậy $U_{i_k} \neq U_{i_j}$, và $i_k$ khác $i_1, \ldots, i_{k-1}$. Thay $V_k$ bằng $U_{i_k}$. Sau $m$ bước đổi, ta có $m$ chỉ số khác nhau $i_1, \ldots, i_m$ trong $\{1, \ldots, n\}$, nên $m \leq n$.

Với khẳng định cuối, cho $U_1 \oplus \cdots \oplus U_n$ và $U'_1 \oplus \cdots \oplus U'_{n'}$ là hai tổng trực tiếp cốt yếu của các môđun con đều. Phần 3 với $V_j = U'_j$ cho $n' \leq n$, và khi đổi vai trò hai tổng, nó cho $n \leq n'$.
:::

::: figure fig:gold-uniform {fig=a18-gold-uniform width=0.9}
Các bước đổi trong phần 3 của @thm:gold-uniform-dimension, với $n = 3$ và $m = 2$. Tổng $W = V_2$ chỉ giao $U_3$ tại $0$, nên $V_1$ được đổi lấy $U_3$. Sau đó $U_3$ chỉ giao $U_1$ tại $0$, nên $V_2$ được đổi lấy $U_1$. Các chỉ số của những $U_i$ được đưa vào là khác nhau.
:::

Nếu $M$ không chứa tổng trực tiếp vô hạn nào của các môđun con khác không, thì **chiều đều** (uniform dimension) của $M$ là số $n$ của @thm:gold-uniform-dimension, ký hiệu $\operatorname{u.dim} M$. Trong trường hợp ngược lại, ta đặt $\operatorname{u.dim} M = \infty$. Vậy $\operatorname{u.dim} M = 0$ khi và chỉ khi $M = 0$, và $\operatorname{u.dim} M = 1$ khi và chỉ khi $M$ là đều. Phần 3 nói rằng $\operatorname{u.dim} M$ chặn trên số số hạng của mọi tổng trực tiếp các môđun con khác không của $M$.

Chứng minh không hề dùng một điều kiện dây chuyền nào trên các môđun con. Nó chỉ dùng sự kiện rằng không có tổng trực tiếp vô hạn nào của các môđun con khác không. Các phần 1 và 2 chọn vô hạn lần, mỗi lần sau lần trước; phần 3 không chọn lần nào.

## Ví dụ

::: example ex:gold-udim-examples (Một vài chiều đều)

1. Một không gian vectơ có số chiều $d$ có $\operatorname{u.dim} = d$: một môđun con là một không gian con, một không gian con đều là một đường thẳng, và một cơ sở cho một tổng trực tiếp cốt yếu của $d$ đường thẳng.
2. Với $n \geq 2$, viết $n = p_1^{k_1} \cdots p_s^{k_s}$ với các số nguyên tố khác nhau. Theo định lý phần dư Trung Hoa, $\mathbb{Z}/n \cong \mathbb{Z}/p_1^{k_1} \oplus \cdots \oplus \mathbb{Z}/p_s^{k_s}$, và mỗi hạng tử là đều. Vậy $\operatorname{u.dim} \mathbb{Z}/n = s$, số các ước nguyên tố khác nhau của $n$. Chẳng hạn $\operatorname{u.dim} \mathbb{Z}/60 = 3$.
3. $\operatorname{u.dim} M_2(\mathbb{Z}) = 2$, theo @ex:gold-columns.
4. Đại số Weyl $A_1(k)$ trên một trường $k$ là một miền Noether (@thm:weya-simple, @thm:weya-noetherian), và nó là một miền Ore trái theo @prop:oreq-noetherian-domain. Vậy với $R = A_1(k)$, ta có $Ra \cap Rb \neq 0$ với $a, b \in R$ khác không. Mỗi iđêan trái khác không chứa một $Ra \neq 0$ nào đó, nên $A_1(k)$ là đều, và $\operatorname{u.dim} A_1(k) = 1$.
5. Trong đại số tự do $R = k\langle a, b \rangle$, ta có $Ra \cap Rb = 0$ (@eq:oreq-free-no-multiple). Vậy chiều đều của nó ít nhất là $2$; @exr:gold-free-algebra chỉ ra rằng chiều đều đó bằng $\infty$.
6. Trong vành tam giác $T$ của @ex:prsr-triangular, với $(x, y, z)(a, b, c) = (xa, xb + yc, zc)$, iđêan trái $L_1 = \{(a, 0, 0)\}$ là một bản sao của $\mathbb{Z}$ và là đều. Iđêan trái $L_2 = \{(0, b, c)\}$ chứa $N = \{(0, b, 0)\}$. Nếu $(0, b, c) \neq 0$ nằm trong một iđêan trái $K \subseteq L_2$, thì $K$ chứa $(0, b, 0)$ nếu $c = 0$, và chứa $(0, 1, 0)(0, b, c) = (0, c, 0)$ nếu $c \neq 0$. Vậy $N \subseteq_e L_2$. Các iđêan trái nằm trong $N$ là các nhóm con của nó, vì $(x, y, z)(0, b, 0) = (0, xb, 0)$, nên $N$ là đều, và $L_2$ cũng vậy. Do đó $\operatorname{u.dim} T = 2$, với $T = L_1 \oplus L_2$.
:::

## Hai quy tắc

::: proposition prop:gold-dimension-rules (Quy tắc cho chiều đều) {lean="none: Mathlib has no uniform dimension"}
Cho $M$ là một môđun với $\operatorname{u.dim} M = n < \infty$.

1. Mỗi môđun con $N$ của $M$ có $\operatorname{u.dim} N \leq n$, và $N \subseteq_e M$ khi và chỉ khi $\operatorname{u.dim} N = n$.
2. Nếu $f \colon M \to M$ là một đồng cấu đơn ánh, thì $f(M) \subseteq_e M$.
:::

::: proof
1. Một tổng trực tiếp các môđun con của $N$ là một tổng trực tiếp trong $M$, nên $N$ không chứa tổng trực tiếp vô hạn nào. Theo @thm:gold-uniform-dimension[2], có $U_1 \oplus \cdots \oplus U_k \subseteq_e N$ với các môđun con đều $U_i$. Đây là $k$ môđun con khác không của $M$ có tổng trực tiếp, nên $k \leq n$ theo @thm:gold-uniform-dimension[3]. Nếu $N \subseteq_e M$, thì $U_1 \oplus \cdots \oplus U_k \subseteq_e M$ theo @prop:gold-essential-rules[1], và khẳng định cuối của @thm:gold-uniform-dimension cho $k = n$. Nếu $N$ không cốt yếu, thì có một $X$ khác không với $X \cap N = 0$. Nó có một môđun con đều $U$, và $U_1 \oplus \cdots \oplus U_k \oplus U$ là một tổng trực tiếp của $k + 1$ môđun con khác không của $M$. Vậy $k + 1 \leq n$, và $k < n$.
2. Ánh xạ $f$ là một đẳng cấu từ $M$ lên $f(M)$. Nó biến một tổng trực tiếp cốt yếu của $n$ môđun con đều của $M$ thành một tổng như vậy của $f(M)$, vì một đẳng cấu giữ nguyên các môđun con, các giao và các tổng. Vậy $\operatorname{u.dim} f(M) = n$, và $f(M) \subseteq_e M$ theo phần 1.
:::

Cả hai phần đều cần $\operatorname{u.dim} M < \infty$. Cho $M = \bigoplus_{k \geq 0} \mathbb{Z} e_k$, và cho $f(e_k) = e_{k+1}$. Khi đó $f$ là đơn ánh, và ảnh $\bigoplus_{k \geq 1} \mathbb{Z} e_k$ của nó chỉ giao $\mathbb{Z} e_0$ tại $0$. Vậy ảnh không cốt yếu, dù nó chứa một tổng trực tiếp vô hạn, như $M$.

::: check chk:gold-uniform-dimension

1. Tìm $\operatorname{u.dim}$ của $\mathbb{Z}/12 \oplus \mathbb{Z}$, xem như một $\mathbb{Z}$-môđun.
2. Cho một môđun con của $\mathbb{Z}^2$ có chiều đều $2$ và khác $\mathbb{Z}^2$. Vì sao nó cốt yếu?
3. $\mathbb{Q}$ có đều khi xem như một $\mathbb{Z}$-môđun không? $\mathbb{Q}^2$ thì sao?
:::
