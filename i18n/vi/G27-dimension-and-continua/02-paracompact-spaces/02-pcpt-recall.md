---
title: "Nhắc lại về không gian paracompact"
source: content/G27-dimension-and-continua/02-paracompact-spaces/02-pcpt-recall.md
source_hash: "1e1ceb9d"
translator: agent
reviewed_by: ""
---

Mục này tập hợp những gì G1 đã chứng minh về các không gian paracompact, và bổ sung ba loại họ cùng một bổ đề về việc co một phủ.

## Những gì G1 đã chứng minh

Một không gian là [[paracompact-space|paracompact]] khi mỗi phủ mở có một phủ mịn hơn mở [[locally-finite-family|hữu hạn địa phương]] (@def:metz-paracompact). Định nghĩa không đòi hỏi tiên đề tách nào, và chương này giữ nguyên như vậy. Mỗi kết quả dưới đây nêu rõ tiên đề mà nó cần. Một phủ mịn hơn của một phủ cũng là một phủ (@def:metz-refinement), và các tập của nó không nhất thiết mở, trừ khi ta nói rõ.

Bốn kết quả của G1 gánh phần lớn công việc:

1. Bao đóng của các tập của một họ hữu hạn địa phương tạo thành một họ hữu hạn địa phương, và hợp của một họ hữu hạn địa phương các tập đóng là đóng (@lem:metz-closure-union).
2. Mọi không gian khả mêtric là paracompact (@thm:metz-stone).
3. Một không gian Hausdorff paracompact là chuẩn tắc (@thm:metz-paracompact-normal).
4. Mỗi phủ mở của một không gian Hausdorff paracompact có một [[partition-of-unity|phân hoạch đơn vị]] phụ thuộc nó (@thm:metz-partition).

Các không gian chính quy và chuẩn tắc là $T_1$, như trong G1 (@def:sax-regular, @def:sax-normal). Vậy “chính quy” và “chuẩn tắc” bao gồm cả điều kiện các điểm là tập đóng.

## Ba loại họ

::: definition def:pcpt-families (Họ hữu hạn điểm, họ rời rạc và họ σ-rời rạc) {lean="none: Mathlib has LocallyFinite but not these three conditions; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $(A_i)_{i \in I}$ là một họ các tập con của một không gian $X$.

1. Nó là một **họ hữu hạn điểm** khi mỗi điểm của $X$ nằm trong $A_i$ chỉ với hữu hạn $i$.
2. Nó là một **họ rời rạc** khi mỗi điểm của $X$ có một lân cận giao $A_i$ với nhiều nhất một $i$.
3. Nó là một **họ σ-rời rạc** khi nó là hợp của đếm được họ rời rạc.
:::

Một họ rời rạc là hữu hạn địa phương, và một họ hữu hạn địa phương là hữu hạn điểm. Một họ σ-rời rạc là [[sigma-locally-finite|σ-hữu hạn địa phương]] (@def:metz-sigma-locally-finite). Trong $\mathbb{R}$, các đoạn $[2n, 2n + 1]$ với $n \in \mathbb{Z}$ tạo thành một họ rời rạc. Các khoảng $(n - 1, n + 1)$ tạo thành một họ hữu hạn địa phương nhưng không rời rạc, vì mỗi lân cận của điểm $n$ giao ba khoảng trong số đó. Các khoảng $(0, 1/n)$ với $n \ge 1$ tạo thành một họ hữu hạn điểm trong $\mathbb{R}$, nhưng họ này không hữu hạn địa phương tại $0$. Mỗi họ đếm được là σ-rời rạc, vì một họ chỉ gồm một tập thì rời rạc.

## Co một phủ

Trong một không gian chuẩn tắc, một tập đóng có các lân cận đóng nằm trong mỗi tập mở chứa nó (@prop:sax-regular-nbhd). Bổ đề tiếp theo làm điều này cho tất cả các tập của một phủ cùng một lúc.

::: definition def:pcpt-shrinking (Phủ co) {lean="none: Mathlib has shrinkings as ShrinkingLemma.PartialRefinement inside a proof, not as a definition; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $(U_s)_{s \in S}$ là một phủ của một không gian $X$. Một **phủ co** của nó là một phủ $(V_s)_{s \in S}$ của $X$ có cùng tập chỉ số và thỏa $\overline{V_s} \subseteq U_s$ với mỗi $s$. Đó là một phủ co mở khi mỗi $V_s$ mở.
:::

Chương 7 của G1 đã tìm các phủ co mở của các phủ mở hữu hạn của một không gian chuẩn tắc (@lem:ury-shrinking), bằng cách thay từng tập một. Với một phủ vô hạn ta thay tất cả các tập, và bổ đề Zorn thay cho phép quy nạp.

::: proposition prop:pcpt-shrinking (Bổ đề co phủ) {lean="none: Mathlib has it as exists_iUnion_eq_closure_subset; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $X$ là một không gian chuẩn tắc. Mỗi phủ mở hữu hạn điểm $(U_s)_{s \in S}$ của $X$ có một phủ co mở.
:::

::: proof
Một phủ co bộ phận là một cặp $(T, V)$ gồm một tập $T \subseteq S$ và các tập mở $V_t$ với $t \in T$, thỏa $\overline{V_t} \subseteq U_t$, sao cho các tập $V_t$ với $t \in T$ cùng các tập $U_s$ với $s \notin T$ phủ $X$. Ta sắp thứ tự các phủ co bộ phận theo quan hệ mở rộng: $(T, V) \le (T', V')$ khi $T \subseteq T'$ và $V'_t = V_t$ với $t \in T$. Cặp $(\emptyset, \cdot)$ là một phủ co bộ phận.

Cho $\{ (T_k, V^k) \}$ là một xích. Đặt $T = \bigcup_k T_k$, và cho $V_t = V^k_t$ với một $k$ bất kỳ sao cho $t \in T_k$; vì ta có một xích nên tập này không phụ thuộc $k$. Tính hữu hạn điểm được dùng ở đây. Cho $x \in X$, và cho $F$ là tập hữu hạn gồm các $s$ với $x \in U_s$. Nếu có $s \in F$ không nằm trong $T$, thì $x \in U_s$ với $s \notin T$. Nếu không, $F \subseteq T$, và vì $F$ hữu hạn và các $T_k$ tạo thành một xích, $F \subseteq T_k$ với một $k$ nào đó. Vì $(T_k, V^k)$ là một phủ co bộ phận, ta có $x \in V^k_t$ với một $t \in T_k$ nào đó, hoặc $x \in U_s$ với một $s \notin T_k$ nào đó. Trường hợp thứ hai sẽ đặt $s$ vào $F \subseteq T_k$, nên trường hợp thứ nhất xảy ra, và $x \in V_t$. Vậy $(T, V)$ là một phủ co bộ phận và là một cận trên của xích.

Theo [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn), có một phủ co bộ phận tối đại $(T, V)$. Giả sử có $s_0 \in S$ không nằm trong $T$. Tập
$$ A = X \setminus \Bigl( \bigcup_{t \in T} V_t \cup \bigcup_{s \notin T, \, s \ne s_0} U_s \Bigr) $$
là đóng, và $A \subseteq U_{s_0}$ vì phủ co bộ phận phủ $X$. Theo tính chuẩn tắc, có một tập mở $W$ với $A \subseteq W \subseteq \overline{W} \subseteq U_{s_0}$ (@prop:sax-regular-nbhd). Khi đó $T \cup \{ s_0 \}$ với $V_{s_0} = W$ là một phủ co bộ phận lớn hơn. Điều này mâu thuẫn với tính tối đại, nên $T = S$, và $(V_s)$ là một phủ co mở.
:::

Không có tính hữu hạn điểm, hợp của một xích có thể không phủ. Trong $\mathbb{R}$, lấy các tập $U_n = (-\infty, n)$ với $n \in \mathbb{N}$, và lấy xích mà bước $k$ của nó thay $U_0, \dots, U_k$ bằng $\emptyset$; mỗi bước phủ $\mathbb{R}$, nhưng hợp của xích không phủ điểm nào.

Một phủ hữu hạn địa phương là hữu hạn điểm. Vậy theo định lý Dieudonné, bổ đề áp dụng được cho mỗi phủ mở hữu hạn địa phương của một không gian Hausdorff paracompact. Mục 2.4 dùng nó ở dạng này.

::: check chk:pcpt-recall
1. Hãy cho một phủ mở hữu hạn điểm của $(0, 1)$ không hữu hạn địa phương trong $(0, 1)$, hoặc chỉ ra rằng không có phủ nào như vậy.
2. Một họ rời rạc gồm các tập mở khác rỗng trong một không gian compact có hữu hạn không?
3. Hãy tìm một phủ co mở của phủ của $\mathbb{R}$ bởi các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$.
:::
