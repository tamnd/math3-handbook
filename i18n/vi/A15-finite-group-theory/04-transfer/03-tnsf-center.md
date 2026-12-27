---
title: "Các nhóm con nằm trong tâm"
source: content/A15-finite-group-theory/04-transfer/03-tnsf-center.md
source_hash: "5f3655ec"
translator: agent
reviewed_by: ""
---

Các nhóm con dễ nhất đối với phép chuyển là các nhóm con nằm trong tâm. Khi đó các phần tử $s_j$ trong công thức của @lem:tnsf-evaluation biến mất, và còn lại một đồng cấu mà ta không ngờ tới: một ánh xạ lũy thừa trên một nhóm không nhất thiết là abel.

## Ánh xạ lũy thừa

::: theorem thm:tnsf-center (Phép chuyển đến một nhóm con nằm trong tâm) {lean="none: Mathlib có trường hợp toàn bộ tâm là MonoidHom.transfer_center_eq_pow"}
Cho $Z$ là một nhóm con nằm trong tâm của $G$ và có chỉ số hữu hạn $n$. Khi đó $V_{G \to Z}(g) = g^n$ với mọi $g \in G$. Vậy $g \mapsto g^n$ là một đồng cấu từ $G$ đến $Z$.
:::

::: proof
Cho $g \in G$, và lấy các số $r_j$ cùng các phần tử $s_j$ của @lem:tnsf-evaluation. Phần tử $z_j = s_j^{-1}g^{r_j}s_j$ nằm trong $Z$, nên nó giao hoán với $s_j$. Do đó $g^{r_j} = s_jz_js_j^{-1} = z_j$. Phép chuyển là tích của các $z_j = g^{r_j}$, và tổng của các $r_j$ bằng $n$.
:::

Trong $Q_8$, tâm có cấp 2 và chỉ số 4. Định lý nói rằng $g \mapsto g^4$ là một đồng cấu, và quả thật nó tầm thường. Ánh xạ $g \mapsto g^2$ cũng có giá trị trong tâm, nhưng nó không phải là một đồng cấu, vì $(ij)^2 = -1$ và $i^2j^2 = 1$. Số mũ $n$ không phải là một sự ngẫu nhiên của chứng minh.

::: corollary cor:tnsf-central-factor (Schur) {lean="none: một hệ quả của phép chuyển mà Mathlib không phát biểu"}
Cho $G$ là một nhóm hữu hạn với một nhóm con $Z$ nằm trong tâm sao cho $|Z|$ nguyên tố cùng nhau với $n = |G : Z|$. Khi đó $G = Z \times K$ với $K = \{g \in G : g^n = 1\}$.
:::

::: proof
Theo định lý, $g \mapsto g^n$ là một đồng cấu $G \to Z$ với hạt nhân $K$. Trên $Z$ nó là song ánh, vì $n$ nguyên tố cùng nhau với $|Z|$. Vậy $Z \cap K = 1$, và đồng cấu là toàn ánh. Do đó $|G : K| = |Z|$ và $G = ZK$. Cả hai nhóm con đều chuẩn tắc.
:::

Theo Chương 3, ta tìm được $K$ như một phần bù (@thm:schz-abelian). Ở đây ta được nó như một hạt nhân, và nhờ vậy ta thấy ngay rằng nó chuẩn tắc.

## Khi tâm có chỉ số hữu hạn

Nếu tâm lớn, ta chờ đợi rằng phần lớn các hoán tử là tầm thường. Với một nhóm vô hạn, điều này có thể được phát biểu chính xác.

::: theorem thm:tnsf-schur (Schur) {lean="none: Mathlib có cận Subgroup.card_commutator_le_of_finite_commutatorSet theo số các hoán tử"}
Cho $G$ là một nhóm có tâm với chỉ số hữu hạn $n$. Khi đó nhóm con hoán tử $G'$ hữu hạn, và $x^n = 1$ với mọi $x \in G'$.
:::

::: proof
Cho $Z = Z(G)$. Kế hoạch có hai bước. Thứ nhất, $G'$ được sinh bởi hữu hạn phần tử. Thứ hai, $G' \cap Z$ là một nhóm abel với hữu hạn phần tử sinh, trong đó mọi cấp đều là ước của $n$.

*Chỉ có hữu hạn hoán tử.* Nếu $z, z' \in Z$, thì $[xz, yz'] = [x, y]$. Vậy một hoán tử chỉ phụ thuộc vào hai lớp kề của $Z$, và có nhiều nhất $n^2$ hoán tử. Chúng sinh ra $G'$.

*Phần giao.* Cho $A = G' \cap Z$. Chỉ số của nó trong $G'$ nhiều nhất là $n$. Lấy một đồng cấu từ một nhóm tự do $F$ hạng hữu hạn lên $G'$. Nghịch ảnh của $A$ có chỉ số hữu hạn trong $F$, nên nó hữu hạn sinh theo @prop:pres-schreier-index. Do đó $A$ hữu hạn sinh.

*Các cấp.* Theo @thm:tnsf-center, ánh xạ $g \mapsto g^n$ là một đồng cấu từ $G$ đến nhóm abel $Z$. Nó tầm thường trên $G'$, nên $x^n = 1$ với mọi $x \in G'$. Nói riêng, $A$ là một nhóm abel với hữu hạn phần tử sinh, và cấp của mỗi phần tử sinh là ước của $n$. Vậy $A$ hữu hạn, và $|G'| = |G' : A|\,|A|$ cũng hữu hạn.
:::

::: example ex:tnsf-infinite (Ba nhóm vô hạn)
Cho $G$ là tích trực tiếp của $S_3$ và $\mathbb{Z}$. Tâm là $1 \times \mathbb{Z}$, chỉ số của nó là 6, và $G'$ có cấp 3.

Trong nhóm nhị diện vô hạn, tức là nhóm các ánh xạ $x \mapsto \pm x + b$ của $\mathbb{Z}$, tâm tầm thường và có chỉ số vô hạn. Nhóm con hoán tử gồm các ánh xạ $x \mapsto x + 2b$, và nó vô hạn.

Điều ngược lại của định lý là sai. Cho $U$ là không gian tất cả các dãy vô hạn trên $\mathbb{F}_p$ chỉ có hữu hạn phần tử khác 0. Cho $a \cdot b = \sum a_ib_i$. Trên tập $U \times U \times \mathbb{F}_p$, quy tắc
$$
(a, b, c)(a', b', c') = (a + a',\ b + b',\ c + c' + a \cdot b')
$$
cho một nhóm. Hoán tử của $(a, b, c)$ và $(a', b', c')$ là $(0, 0, a \cdot b' - a' \cdot b)$. Vậy $G'$ có cấp $p$. Một phần tử với $a \ne 0$ hoặc $b \ne 0$ không giao hoán với mọi phần tử khác, nên tâm là $0 \times 0 \times \mathbb{F}_p$, và nó có chỉ số vô hạn.
:::

## Bổ đề Gauss

Trong một nhóm abel, mọi nhóm con đều nằm trong tâm, nên phép chuyển là một ánh xạ lũy thừa. Định nghĩa tính chính ánh xạ ấy bằng các phần tử hiệu chỉnh. Khi làm cả hai phép tính cho các phần tử khả nghịch modulo một số nguyên tố, kết quả là một bổ đề nổi tiếng của lý thuyết số.

::: proposition prop:tnsf-gauss (Bổ đề Gauss) {lean="none: Mathlib có phát biểu này là ZMod.gauss_lemma, với ký hiệu Legendre và không có phép chuyển"}
Cho $p$ là một số nguyên tố lẻ, cho $S = \{1, 2, \dots, (p-1)/2\}$, và cho $a$ là một số nguyên không chia hết cho $p$. Gọi $m$ là số các phần tử $s \in S$ sao cho số dư của $as$ modulo $p$ lớn hơn $(p-1)/2$. Khi đó
$$
V_{\mathbb{F}_p^\times \to \{1, -1\}}(a) = a^{(p-1)/2} = (-1)^m \quad \text{trong } \mathbb{F}_p ,
$$ {#eq:tnsf-gauss}
và $a$ là một bình phương modulo $p$ khi và chỉ khi $m$ chẵn.
:::

::: proof
Cho $G = \mathbb{F}_p^\times$ và $H = \{1, -1\}$. Chỉ số của $H$ là $(p-1)/2$. Vậy @thm:tnsf-center cho $V_{G \to H}(a) = a^{(p-1)/2}$.

Bây giờ dùng định nghĩa. Mỗi lớp kề $\{s, -s\}$ có đúng một phần tử thuộc $S$, nên các phần tử của $S$ là các phần tử đại diện. Với $s \in S$, ta có $as = s' \cdot h$ với $s' \in S$ và $h = \pm 1$. Ở đây $h = -1$ đúng khi số dư của $as$ không thuộc $S$. Tích của các phần tử hiệu chỉnh là $(-1)^m$.

Còn phải chứng minh rằng $a$ là một bình phương khi và chỉ khi $a^{(p-1)/2} = 1$. Theo @prop:fab-field-cyclic, nhóm $G$ được sinh bởi một phần tử $w$, có cấp $p - 1$. Cho $a = w^k$. Khi đó $a^{(p-1)/2} = w^{k(p-1)/2}$ bằng 1 khi và chỉ khi $p - 1$ là ước của $k(p-1)/2$, tức là khi $k$ chẵn. Vì $p - 1$ chẵn, $w^k$ là một bình phương đúng khi $k$ chẵn.
:::

::: example ex:tnsf-gauss (Số 3 modulo 7)
Các phần tử đại diện là $S = \{1, 2, 3\}$. Các bội của 3 là
$$
3 \cdot 1 = 3, \qquad 3 \cdot 2 = 6 = 1 \cdot (-1), \qquad 3 \cdot 3 = 9 = 2 .
$$
Một trong ba phần tử hiệu chỉnh bằng $-1$, xem @fig:tnsf-gauss. Vậy $m = 1$, và 3 không phải là một bình phương modulo 7. Lũy thừa cho cùng kết quả: $3^3 = 27 = -1$ modulo 7. Với $a = 2$, các bội là 2, 4 và 6. Các số dư 4 và 6 lớn hơn 3. Vậy $m = 2$, và 2 là một bình phương. Quả thật $3^2 = 9 = 2$.
:::

::: figure fig:tnsf-gauss {fig=a15-tnsf-gauss width=0.85}
Sáu phần tử khả nghịch modulo 7, xếp thành ba cặp $\{s, -s\}$. Số ở trên của mỗi cặp là phần tử đại diện. Các mũi tên cho thấy phép nhân với 3 trên các phần tử đại diện. Hai mũi tên kết thúc tại một phần tử đại diện, còn mũi tên nét đứt kết thúc tại số 6 ở dưới, với phần tử hiệu chỉnh $-1$.
:::

Cách làm này cũng dùng được cho một số nguyên tố tổng quát. Với $a = 2$, số $m$ đếm các $s \in S$ thỏa mãn $2s > (p-1)/2$. Với $p = 8k + 1$, $8k + 3$, $8k + 5$ và $8k + 7$, số này lần lượt là $2k$, $2k + 1$, $2k + 1$ và $2k + 2$. Do đó nó chẵn khi và chỉ khi $p$ đồng dư với 1 hoặc 7 modulo 8. Vậy 2 là một bình phương modulo $p$ với đúng các số nguyên tố lẻ $p$ này.

::: check chk:tnsf-center
1. Tâm của $D_4$ có cấp 2. @thm:tnsf-center cho đồng cấu nào từ $D_4$ đến tâm của nó? $g \mapsto g^2$ có phải cũng là một đồng cấu không?
2. Dùng @prop:tnsf-gauss để xác định 5 có là một bình phương modulo 11 hay không.
3. Tìm một nhóm $G$ với $|G : Z(G)| = 4$. @thm:tnsf-schur nói gì về các phần tử của $G'$, và chúng có những cấp nào?
:::
