---
title: Điều kiện dây chuyền cho môđun
source: content/A6-modules/09-length-krull-schmidt/01-flen-chains.md
source_hash: "8fbfb544"
translator: agent
reviewed_by: ""
---

Trong chương này, $R$ là một vành, không nhất thiết giao hoán, và môđun là một $R$-môđun trái. A4 đã nghiên cứu các điều kiện dây chuyền cho các iđêan của một vành giao hoán. Ở đây ta dùng chúng cho các môđun con của một môđun trên một vành bất kỳ.

## Hai điều kiện dây chuyền

Một môđun $M$ là Noether khi mỗi dây chuyền tăng các môđun con $N_1 \subseteq N_2 \subseteq \cdots$ đều dừng. Theo @thm:noeth-equivalent, điều này tương đương với: mỗi tập khác rỗng các môđun con có một phần tử tối đại, và mỗi môđun con đều hữu hạn sinh. Phép chứng minh của định lý đó không dùng giả thiết $R$ giao hoán, nên nó đúng cho các môđun trái trên một vành bất kỳ.

::: definition def:flen-artinian-module (Môđun Artin)
Một môđun $M$ là một **môđun Artin** khi mỗi dây chuyền giảm các môđun con
$$ N_1 \supseteq N_2 \supseteq N_3 \supseteq \cdots $$
đều dừng: có một $n$ với $N_m = N_n$ với mọi $m \geq n$.
:::

::: lean def:flen-artinian-module
:::

Cũng như với các dây chuyền tăng, $M$ là Artin đúng khi mỗi tập khác rỗng $S$ các môđun con có một phần tử tối tiểu. Nếu $S$ không có phần tử tối tiểu, chọn $N_1 \in S$, rồi $N_2 \in S$ với $N_2 \subsetneq N_1$, và cứ thế. Ta được một dây chuyền không dừng. Nếu mỗi tập khác rỗng $S$ có một phần tử tối tiểu, thì tập các $N_i$ của một dây chuyền có một phần tử tối tiểu $N_n$, và dây chuyền dừng tại $N_n$.

## Bốn ví dụ

1. Một môđun hữu hạn là Noether và Artin, vì một dây chuyền các môđun con chỉ có thể tăng lên hoặc giảm xuống $|M|$ lần.
2. Một không gian vectơ $V$ hữu hạn chiều trên một trường $k$ là Noether và Artin, vì một dây chuyền ngặt các không gian con làm thay đổi số chiều ở mỗi bước.
3. $\mathbb{Z}$-môđun $\mathbb{Z}$ là Noether, vì mỗi nhóm con $n\mathbb{Z}$ được sinh bởi một phần tử. Nó không là Artin: dây chuyền
$$ \mathbb{Z} \supset 2\mathbb{Z} \supset 4\mathbb{Z} \supset 8\mathbb{Z} \supset \cdots $$
không dừng.
4. Nhóm Prüfer $\mathbb{Z}(p^\infty)$ của @def:injf-prufer-group thì ngược lại.

::: proposition prop:flen-prufer (Nhóm Prüfer) {lean="none: chứng minh cần dãy các nhóm con của nhóm Prüfer, mà Lean chưa có"}
Cho $p$ là một số nguyên tố. $\mathbb{Z}$-môđun $\mathbb{Z}(p^\infty)$ là Artin và không là Noether.
:::

::: proof
Theo @prop:injf-prufer, các môđun con khác $\mathbb{Z}(p^\infty)$ là các $H_k \cong \mathbb{Z}/p^k$, và $H_0 \subset H_1 \subset H_2 \subset \cdots$. Dây chuyền này không dừng, nên $\mathbb{Z}(p^\infty)$ không là Noether. Cho $N_1 \supseteq N_2 \supseteq \cdots$ là một dây chuyền giảm. Nếu mọi $N_i$ đều là $\mathbb{Z}(p^\infty)$, nó dừng. Nếu không, một $N_i$ nào đó là một $H_k$. Khi đó mỗi $N_j$ về sau là một trong $k + 1$ nhóm $H_0, \dots, H_k$, nên dây chuyền chỉ có thể giảm xuống thêm nhiều nhất $k$ lần.
:::

@fig:flen-chains cho thấy hai dây chuyền. Trong $\mathbb{Z}$, ta có thể đi xuống mãi mãi, và trong $\mathbb{Z}(2^\infty)$, ta có thể đi lên mãi mãi. Mỗi $H_k$ là cyclic, nhưng $\mathbb{Z}(p^\infty)$ không hữu hạn sinh (@exr:flen-prufer-fg).

::: figure fig:flen-chains {fig=a6-flen-chains width=0.9}
Bên trái: dây chuyền giảm $\mathbb{Z} \supset 2\mathbb{Z} \supset 4\mathbb{Z} \supset \cdots$ trong $\mathbb{Z}$, không dừng. Bên phải: dây chuyền tăng $H_0 \subset H_1 \subset H_2 \subset \cdots$ trong $\mathbb{Z}(2^\infty)$, với $H_k$ là các bội của $1/2^k$ modulo $1$, được vẽ thành $2^k$ điểm trên đường tròn thứ $k$, đường tròn này đại diện cho $\mathbb{Q}/\mathbb{Z}$. Các điểm mới trong $H_k$ có màu nhấn.
:::

## Môđun con, thương và mở rộng

Cả hai điều kiện dây chuyền đều truyền sang các môđun con và các thương, và chúng được khôi phục từ hai đầu của một mở rộng. Phép chứng minh dựa trên một bổ đề về các môđun con.

::: lemma lem:flen-modular (Hai môđun con trùng nhau trên $N$)
Cho $N$, $A$ và $B$ là các môđun con của $M$ với $A \subseteq B$. Nếu $A \cap N = B \cap N$ và $A + N = B + N$, thì $A = B$.
:::

::: proof
Cho $b \in B$. Vì $b \in B + N = A + N$, ta có $b = a + n$ với $a \in A$ và $n \in N$. Khi đó $n = b - a$ thuộc $B$, vì $A \subseteq B$, nên $n \in B \cap N = A \cap N$. Vậy $b = a + n \in A$.
:::

::: lean lem:flen-modular
:::

::: proposition prop:flen-extension (Môđun con, thương và mở rộng)
Cho $N$ là một môđun con của $M$. Khi đó $M$ là Artin đúng khi $N$ và $M/N$ là Artin. Điều tương tự đúng cho tính Noether.
:::

::: proof
Một dây chuyền trong $N$ là một dây chuyền trong $M$. Một dây chuyền trong $M/N$ là ảnh của một dây chuyền các môđun con của $M$ chứa $N$, theo phép tương ứng của @thm:modh-isomorphism-theorems. Vậy nếu $M$ là Artin, thì $N$ và $M/N$ là Artin.

Bây giờ cho $N$ và $M/N$ là Artin, và cho $L_1 \supseteq L_2 \supseteq \cdots$ là một dây chuyền trong $M$. Các dây chuyền $L_i \cap N$ trong $N$ và $(L_i + N)/N$ trong $M/N$ dừng, nên có một $n$ với $L_m \cap N = L_n \cap N$ và $L_m + N = L_n + N$ với mọi $m \geq n$. Theo @lem:flen-modular với $A = L_m$ và $B = L_n$, ta có $L_m = L_n$. Với tính Noether, dùng các dây chuyền tăng và $A = L_n$, $B = L_m$.
:::

::: lean prop:flen-extension
:::

Vì $(M \oplus M')/M \cong M'$, tổng trực tiếp của hai môđun Artin là Artin. Theo quy nạp, $M^n$ cũng vậy với một $M$ Artin.

::: corollary cor:flen-finitely-generated (Môđun hữu hạn sinh)
Cho $R$ là Artin như một môđun trái trên chính nó. Khi đó mỗi $R$-môđun trái hữu hạn sinh đều là Artin. Điều tương tự đúng cho tính Noether.
:::

::: proof
Nếu $M$ được sinh bởi $m_1, \dots, m_n$, thì $(r_1, \dots, r_n) \mapsto \sum r_i m_i$ biến $R^n$ lên $M$. Vậy $M$ là một thương của $R^n$, môđun này là Artin theo @prop:flen-extension.
:::

::: lean cor:flen-finitely-generated
:::

Giả thiết hữu hạn sinh là cần thiết. Một trường $k$ là một vành Artin, nhưng $k$-môđun $k^{(\mathbb{N})}$ gồm các dãy hữu hạn không là Artin. Các không gian con $W_k$ gồm các dãy bằng $0$ ở $k$ vị trí đầu tiên giảm xuống mãi mãi.

::: check chk:flen-chains
1. $\mathbb{Z}$-môđun $\mathbb{Z} \oplus \mathbb{Z}/4$ có là Noether không? Nó có là Artin không?
2. Tìm một dây chuyền giảm trong $\mathbb{Z}(3^\infty) \oplus \mathbb{Z}$ không dừng, và một dây chuyền tăng như vậy.
3. Cho $V$ là một không gian vectơ vô hạn chiều trên $k$. Hãy cho một dây chuyền tăng và một dây chuyền giảm các không gian con không dừng.
:::
