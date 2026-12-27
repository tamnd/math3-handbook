---
title: "Các nhóm con Sylow abel"
source: content/A15-finite-group-theory/04-transfer/06-tnsf-abelian-sylow.md
source_hash: "d613b652"
translator: agent
reviewed_by: ""
---

Định lý Burnside có giả thiết rằng $P$ nằm trong tâm của chuẩn hóa tử $N = N_G(P)$ của nó. Bây giờ chỉ giả sử rằng $P$ là abel. Khi đó phép chuyển vẫn thấy được một phần của $P$, nhưng không thấy toàn bộ. Cái gì bị mất, và cái gì còn lại?

Trong $S_3 \times \mathbb{Z}/3$, 3-nhóm con Sylow là $P = A_3 \times \mathbb{Z}/3$. Một phần tử cấp 2 nghịch đảo nhân tử thứ nhất và giữ cố định nhân tử thứ hai. Nhân tử thứ nhất nằm trong nhóm con hoán tử, nên không đồng cấu nào đến một nhóm abel thấy được nó. Nhân tử thứ hai là một thương của nhóm. Định lý tiếp theo nói rằng mọi nhóm con Sylow abel là một tích của hai loại này.

::: theorem thm:tnsf-abelian-sylow (Phép chuyển đến một nhóm con Sylow abel) {lean="none: Mathlib có định lý nhóm con tiêu điểm là Subgroup.commutator_inf_eq_focalSubgroup, không có phát biểu với chuẩn hóa tử"}
Cho $P$ là một $p$-nhóm con Sylow abel của một nhóm hữu hạn $G$, cho $N = N_G(P)$, và cho $V : G \to P$ là phép chuyển. Khi đó:

1. $P \cap G' = P \cap N' = P \cap \ker V$;
2. $V(G) = P \cap Z(N)$;
3. $P = (P \cap G') \times (P \cap Z(N))$.
:::

::: proof
Cho $k = |G : P|$, một số nguyên tố cùng nhau với $p$. Ta tính $V$ trên $P$ bằng @lem:tnsf-evaluation. Bổ đề Burnside thay phép liên hợp trong $G$ bằng một phép liên hợp trong $N$.

*Trên $P$, phép chuyển là một ánh xạ lũy thừa modulo $N'$.* Cho $x \in P$. Khi đó $V(x)$ là một tích của các phần tử $s_j^{-1}x^{r_j}s_j$ trong $P$. Theo @lem:tnsf-burnside-fusion, có các $u_j \in N$ với $s_j^{-1}x^{r_j}s_j = u_j^{-1}x^{r_j}u_j$. Phần tử này sai khác $x^{r_j}$ một hoán tử của các phần tử của $N$, và hoán tử này nằm trong $P$. Vậy
$$
V(x) \in x^k\,(P \cap N') .
$$ {#eq:tnsf-power-mod}

*Phần 1.* Vì $P$ là abel, $G' \le \ker V$. Vậy ta có các bao hàm $P \cap N' \le P \cap G' \le P \cap \ker V$. Cho $x \in P$ với $V(x) = 1$. Theo @eq:tnsf-power-mod, $x^k \in P \cap N'$. Vì $k$ nguyên tố cùng nhau với cấp của $x$, phần tử $x$ là một lũy thừa của $x^k$. Vậy $x \in P \cap N'$, và ba nhóm bằng nhau.

*Các phần tử của ảnh giao hoán với các phần tử của $N$.* Cho $u \in N$ và $g \in G$, và cho $t_i$ là các phần tử đại diện với $gt_i = t_{i'}h_i$. Phép liên hợp bởi $u$ cho
$$
ugu^{-1} \cdot ut_iu^{-1} = ut_{i'}u^{-1} \cdot uh_iu^{-1} .
$$
Các phần tử $ut_iu^{-1}$ là các phần tử đại diện của các lớp kề của $uPu^{-1} = P$. Vậy $V(ugu^{-1}) = uV(g)u^{-1}$. Nhưng $V$ là một đồng cấu đến một nhóm abel, nên $V(ugu^{-1}) = V(g)$. Do đó $u$ giao hoán với $V(g)$, và $V(G) \le P \cap Z(N)$.

*Phần 2 và phần 3.* Cho $x \in P \cap Z(N)$. Khi đó các phần tử $u_j$ ở trên giao hoán với $x$, và $V(x)$ bằng đúng $x^k$. Ánh xạ lũy thừa là song ánh trên $P \cap Z(N)$. Vậy $V(P \cap Z(N)) = P \cap Z(N)$. Điều này chứng minh phần 2, và cũng cho $V(P) = P \cap Z(N)$. Nó cũng cho thấy rằng $P \cap Z(N)$ chỉ giao với $\ker V$ tại 1. Hạt nhân của $V$ trên $P$ là $P \cap G'$ theo phần 1. Vậy $|P| = |P \cap G'|\,|P \cap Z(N)|$. Hai nhóm con của nhóm abel $P$ có giao bằng 1 và có tích các cấp như vậy cho phần 3.
:::

Nhóm $P \cap G'$ được gọi là nhóm con tiêu điểm (focal subgroup) của $P$. Chương 5 tính nó cho mọi nhóm con Sylow. Trong trường hợp abel, phần 1 nói rằng có thể tính nó trong chuẩn hóa tử, thường là một nhóm nhỏ. @fig:tnsf-abelian cho thấy hai nhân tử với $S_3 \times \mathbb{Z}/3$.

::: figure fig:tnsf-abelian {fig=a15-tnsf-abelian width=0.8}
Bên trái: chín phần tử của 3-nhóm con Sylow $P$ của $S_3 \times \mathbb{Z}/3$. Trục ngang là phần tiêu điểm $P \cap G'$, và trục dọc là phần nằm trong tâm $P \cap Z(N)$. Một phần tử cấp 2 lấy đối xứng bức hình qua trục dọc. Bên phải: phép chuyển $V$ đến $P$ đưa mỗi hàng đến một điểm của trục dọc. Trên trục này nó là $x \mapsto x^2$, và vì thế hàng trên và hàng dưới đổi chỗ cho nhau.
:::

Nếu $P \le Z(N)$, thì $P \cap G' = 1$, và ta lại có @thm:tnsf-burnside. Với một $P$ cyclic, không có gì nằm giữa hai trường hợp cực đoan.

::: corollary cor:tnsf-cyclic-either (Các nhóm con Sylow cyclic) {lean="none: không có trong Mathlib dưới dạng này"}
Giả sử $p$-nhóm con Sylow $P$ của $G$ là cyclic. Khi đó $G$ có một $p$-phần bù chuẩn tắc, hoặc $P \le G'$.
:::

::: proof
Một $p$-nhóm cyclic không là tích trực tiếp của hai nhóm con khác 1, vì mỗi nhóm con ấy sẽ chứa nhóm con duy nhất cấp $p$. Vậy theo phần 3, một trong hai nhân tử bằng 1. Nếu $P \cap G' = 1$, thì $P \le Z(N)$, và ta áp dụng được @thm:tnsf-burnside. Nếu $P \cap Z(N) = 1$, thì $P \le G'$.
:::

::: example ex:tnsf-abelian (Hai chuẩn hóa tử)
Cho $G = A_5$ và $p = 2$. Khi đó $P = V_4$ và $N = A_4$. Ở đây $N' = V_4$ và $Z(N) = 1$. Vậy $P \le G'$, đúng như phải xảy ra trong một nhóm đơn.

Cho $G$ là một nhóm với $P \cong \mathbb{Z}/3 \times \mathbb{Z}/3$, và cho $N/C_G(P)$ có cấp 2. Phần tử cấp 2 tác động lên $P$ như một ánh xạ tuyến tính $\tau$ trên $\mathbb{F}_3$ với $\tau^2 = 1$. Nếu $\tau = -1$, thì $P \cap Z(N) = 1$, và $G$ không có thương nào cấp 3. Nếu $\tau$ có các trị riêng 1 và $-1$, thì $P \cap G'$ và $P \cap Z(N)$ là hai không gian riêng, mỗi không gian có cấp 3. Vậy $G$ có một nhóm con chuẩn tắc chỉ số 3. Ta không cần biết thêm điều gì khác về $G$.
:::

Với một nhóm con Sylow không abel, phần 1 có thể sai. Trong $S_4$, nhóm $P$ cấp 8 là chuẩn hóa tử của chính nó. Vậy $P \cap N' = P'$ có cấp 2. Nhưng $P \cap G' = P \cap A_4 = V_4$ có cấp 4. Đây là sự mất mát mà ta đã thấy trong @ex:tnsf-s4.

::: check chk:tnsf-abelian-sylow
1. Cho $G = S_5$ và $p = 5$. Tìm $N$, $N'$ và cả hai nhân tử của $P$.
2. Cho $P$ là abel, và cho $N/C_G(P)$ có cấp 2, với $p$ lẻ. Những phần tử nào nằm trong $P \cap G'$?
3. Cho $P$ là cyclic cấp $p^2$. $P \cap G'$ có thể có cấp $p$ không?
:::
