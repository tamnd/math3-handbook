---
title: "Môđun con cốt yếu và môđun đều"
source: content/A18-noncommutative-rings/04-goldie-theorem/02-gold-essential.md
source_hash: "3045f8b9"
translator: agent
reviewed_by: ""
---

Một môđun con là cốt yếu khi nó có giao khác không với mọi môđun con khác không. Một môđun là đều khi mọi môđun con khác không của nó cốt yếu. Hai khái niệm này đo một môđun ở xa một tổng trực tiếp đến mức nào.

## Môđun con cốt yếu

::: definition def:gold-essential (Môđun con cốt yếu) {lean="none: Mathlib has no essential submodules"}
Cho $M$ là một môđun. Một môđun con $E$ của $M$ là một **môđun con cốt yếu** của $M$ khi $E \cap N \neq 0$ với mọi môđun con khác không $N$ của $M$. Khi đó ta viết $E \subseteq_e M$. Một iđêan trái của $R$ là cốt yếu khi nó cốt yếu trong $R$, với $R$ được xem là môđun trái.
:::

Mỗi môđun con khác không $N$ chứa một môđun con $Rx$ với $x \neq 0$. Vậy $E \subseteq_e M$ khi và chỉ khi $Rx \cap E \neq 0$ với mọi $x \neq 0$ trong $M$, tức là khi mỗi $x \neq 0$ có một bội $rx \neq 0$ nằm trong $E$. Môđun $M$ luôn cốt yếu trong chính nó. Nếu $M \neq 0$, thì $0$ không cốt yếu trong $M$. Nếu $M = 0$, thì không có môđun con khác không nào để kiểm tra, và $0$ cốt yếu trong $0$.

::: example ex:gold-essential-z
Mỗi nhóm con khác không $n\mathbb{Z}$ của $\mathbb{Z}$ là cốt yếu, vì với $m \neq 0$, số $nm \neq 0$ nằm trong $n\mathbb{Z} \cap m\mathbb{Z}$. Trong $\mathbb{Z}^2$, nhóm con $\mathbb{Z}(1, 1)$ không cốt yếu: nó chỉ giao $\mathbb{Z}(1, -1)$ tại $0$. Một nhóm con $W$ có hạng $2$ của $\mathbb{Z}^2$ có chỉ số hữu hạn $d$, nên $d w \in W$ với mọi $w$. Do đó $W$ có giao khác không với mọi nhóm con khác không, và $W \subseteq_e \mathbb{Z}^2$.
:::

Cùng phép thử đó quyết định những iđêan trái nào của $M_2(\mathbb{Z})$ là cốt yếu. Với một nhóm con $W$ của $\mathbb{Z}^2$, đặt
$$ L_W = \{ A \in M_2(\mathbb{Z}) : \text{cả hai hàng của } A \text{ nằm trong } W \} . $$ {#eq:gold-lw}

::: example ex:gold-left-ideals-m2z
Ta khẳng định rằng mỗi iđêan trái $L$ của $R = M_2(\mathbb{Z})$ bằng $L_W$ với đúng một nhóm con $W$ của $\mathbb{Z}^2$, và rằng $L_W \subseteq_e R$ khi và chỉ khi $W$ có hạng $2$.

Các hàng của một ma trận $XA$ là các tổ hợp nguyên của các hàng của $A$, nên $L_W$ là một iđêan trái. Cho $L$ là một iđêan trái, và gọi $W$ là tập các hàng của các ma trận trong $L$. Ma trận $E_{ik} A$ có hàng $i$ là hàng $k$ của $A$, và hàng còn lại bằng $0$. Nếu $w$ là một hàng của $A \in L$ và $w'$ là một hàng của $A' \in L$, thì với $k$ và $k'$ thích hợp, $E_{1k} A + E_{1k'} A'$ nằm trong $L$ và có hàng đầu là $w + w'$. Vậy $W$ là một nhóm con, và $L \subseteq L_W$. Ngược lại, mỗi ma trận của $L_W$ là tổng của hai ma trận $E_{ik} A$ với $A \in L$, nên nó nằm trong $L$. Do đó $L = L_W$, và $W$ được xác định bởi $L$ như tập các hàng của nó.

Xét các hàng, ta thấy $L_W \cap L_{W'} = L_{W \cap W'}$. Nếu $W$ có hạng $2$, thì theo @ex:gold-essential-z, $W$ có giao khác không với mọi $W'$ khác không, nên $L_W$ có giao khác không với mọi iđêan trái khác không. Nếu $W$ có hạng không quá $1$, thì có $w' \neq 0$ với $W \cap \mathbb{Z} w' = 0$, và $L_W \cap L_{\mathbb{Z} w'} = 0$.
:::

@fig:gold-essential vẽ một nhóm con cốt yếu của $\mathbb{Z}^2$ và điểm đầu tiên mà nó gặp trên mỗi đường thẳng trong ba đường thẳng, bên cạnh một nhóm con không cốt yếu.

::: figure fig:gold-essential {fig=a18-gold-essential width=0.9}
Bên trái: nhóm con $W$ gồm các điểm $(x, y)$ với $x \equiv y \pmod 3$ gặp mỗi đường thẳng $\mathbb{Z}(1, 0)$, $\mathbb{Z}(0, 1)$ và $\mathbb{Z}(1, -1)$ tại một điểm khác không. Bên phải: đường thẳng $\mathbb{Z}(1, 1)$ chỉ gặp đường thẳng $\mathbb{Z}(1, -1)$ tại $0$, nên nó không cốt yếu.
:::

## Phần bù

::: proposition prop:gold-complement (Phần bù) {lean="none: Mathlib has no essential submodules"}
Cho $N$ là một môđun con của một môđun $M$. Khi đó $M$ có một môđun con $C$ tối đại trong số các môđun con $C'$ với $N \cap C' = 0$. Với mỗi $C$ như vậy, tổng $N + C$ là tổng trực tiếp và $N \oplus C \subseteq_e M$.
:::

::: proof
Gọi $\mathcal{S}$ là tập các môđun con $C'$ của $M$ với $N \cap C' = 0$, sắp thứ tự theo bao hàm. Tập này chứa $0$. Hợp của một xích trong $\mathcal{S}$ là một môđun con, và nó giao $N$ tại $0$, vì mỗi phần tử của hợp nằm trong một phần tử nào đó của xích. Theo [[zorns-lemma|bổ đề Zorn]] (A2, @thm:fld-zorn), $\mathcal{S}$ có một phần tử tối đại $C$.

Tổng $N + C$ là tổng trực tiếp vì $N \cap C = 0$. Giả sử một môđun con $X \neq 0$ thỏa $X \cap (N \oplus C) = 0$. Ta chỉ ra rằng $(C + X) \cap N = 0$. Cho $n = c + x$ với $n \in N$, $c \in C$, $x \in X$. Khi đó $x = n - c$ nằm trong $X \cap (N \oplus C) = 0$, nên $n = c \in N \cap C = 0$. Hơn nữa $C + X \neq C$, vì $X \neq 0$ và $X \cap C = 0$. Vậy $C + X$ nằm trong $\mathcal{S}$ và lớn hơn $C$, mâu thuẫn. Do đó $N \oplus C$ có giao khác không với mọi môđun con khác không.
:::

Một môđun con $C$ như trong @prop:gold-complement là một phần bù của $N$. Phần bù không nhất thiết duy nhất, và $N \oplus C$ không nhất thiết bằng $M$ (@chk:gold-essential). Chứng minh dùng bổ đề Zorn, nên nó chọn ra một $C$.

## Quy tắc cho các môđun con cốt yếu

::: proposition prop:gold-essential-rules (Quy tắc cho các môđun con cốt yếu) {lean="none: Mathlib has no essential submodules"}
Cho $M$ là một môđun.

1. Nếu $E \subseteq F$ là các môđun con của $M$, thì $E \subseteq_e M$ khi và chỉ khi $E \subseteq_e F$ và $F \subseteq_e M$.
2. Nếu $E \subseteq_e M$ và $E' \subseteq_e M$, thì $E \cap E' \subseteq_e M$.
3. Nếu $f \colon M' \to M$ là một đồng cấu môđun và $E \subseteq_e M$, thì $f^{-1}(E) \subseteq_e M'$. Đặc biệt, nếu $E$ là một iđêan trái cốt yếu của $R$ và $r \in R$, thì iđêan trái $\{ s \in R : sr \in E \}$ là cốt yếu.
4. Nếu $M = M_1 \oplus \cdots \oplus M_k$ và $E_i \subseteq_e M_i$ với mỗi $i$, thì $E_1 \oplus \cdots \oplus E_k \subseteq_e M$.
:::

::: proof
1. Cho $E \subseteq_e M$. Một môđun con khác không $N$ của $F$ là một môđun con khác không của $M$, nên $N \cap E \neq 0$, và $E \subseteq_e F$. Với một môđun con khác không $N$ của $M$, môđun $N \cap F$ chứa $N \cap E \neq 0$, nên $F \subseteq_e M$. Ngược lại, cho $E \subseteq_e F \subseteq_e M$ và $N \neq 0$. Khi đó $N \cap F$ là một môđun con khác không của $F$, nên $N \cap E = (N \cap F) \cap E \neq 0$.
2. Với $N \neq 0$, môđun con $N \cap E$ khác $0$, nên $(N \cap E) \cap E' \neq 0$.
3. Cho $N'$ là một môđun con khác không của $M'$. Nếu $f(N') = 0$, thì $N' \subseteq f^{-1}(E)$, và $N' \cap f^{-1}(E) = N' \neq 0$. Nếu không, $f(N')$ là một môđun con khác không của $M$, nên nó có một phần tử $f(x) \neq 0$ nằm trong $E$, với $x \in N'$. Khi đó $x \neq 0$ nằm trong $N' \cap f^{-1}(E)$. Với khẳng định thứ hai, áp dụng điều này cho đồng cấu môđun trái $s \mapsto sr$ từ $R$ vào $R$: nghịch ảnh của $E$ là $\{ s : sr \in E \}$.
4. Gọi $p_i \colon M \to M_i$ là phép chiếu. Theo phần 3, $p_i^{-1}(E_i) = M_1 \oplus \cdots \oplus E_i \oplus \cdots \oplus M_k$ cốt yếu trong $M$. Giao của $k$ môđun con này là $E_1 \oplus \cdots \oplus E_k$, và nó cốt yếu theo phần 2.
:::

## Môđun đều

::: definition def:gold-uniform (Môđun đều) {lean="none: Mathlib has no uniform modules"}
Một môđun $U$ là một **môđun đều** khi $U \neq 0$ và $A \cap B \neq 0$ với hai môđun con khác không bất kỳ $A$ và $B$ của $U$.
:::

Vậy $U$ đều khi và chỉ khi $U \neq 0$ và mọi môđun con khác không của $U$ cốt yếu trong $U$. Một môđun con khác không của một môđun đều là đều. Các môđun $\mathbb{Z}$ và $\mathbb{Q}$ là đều trên $\mathbb{Z}$. Môđun $\mathbb{Z}/p^k$ với một số nguyên tố $p$ và $k \geq 1$ cũng vậy, vì các nhóm con khác không của nó tạo thành một xích. Nhóm $\mathbb{Z}/6$ không đều: $2\mathbb{Z}/6 \cap 3\mathbb{Z}/6 = 0$. Một miền giao hoán $D$ là đều trên chính nó, vì $0 \neq ab \in aD \cap bD$ với $a, b \neq 0$.

::: example ex:gold-columns
Trong $R = M_2(\mathbb{Z})$, đặt $L_1 = L_{\mathbb{Z}(1,0)}$ và $L_2 = L_{\mathbb{Z}(0,1)}$, tức là tập các ma trận bằng $0$ ngoài cột thứ nhất và tập các ma trận bằng $0$ ngoài cột thứ hai. Theo @ex:gold-left-ideals-m2z, các iđêan trái nằm trong $L_1$ là các $L_{n\mathbb{Z}(1,0)}$ với $n \geq 0$, và hai iđêan trái như vậy với $n, m \neq 0$ giao nhau theo $L_{nm\mathbb{Z}(1,0)} \neq 0$. Vậy $L_1$ là đều, và $L_2$ cũng vậy. Hơn nữa $R = L_1 \oplus L_2$.
:::

::: check chk:gold-essential

1. $6\mathbb{Z}$ có cốt yếu trong $\mathbb{Z}$ không? $\mathbb{Z} \oplus 0$ có cốt yếu trong $\mathbb{Z}^2$ không?
2. Chỉ ra rằng $\mathbb{Z}/9$ là đều còn $\mathbb{Z}/10$ thì không.
3. Chỉ ra rằng $\mathbb{Z}(1, 0)$ và $\mathbb{Z}(1, -1)$ cùng là phần bù của $N = \mathbb{Z}(1, 1)$ trong $\mathbb{Z}^2$. $N \oplus \mathbb{Z}(1, -1)$ có bằng $\mathbb{Z}^2$ không?
:::
