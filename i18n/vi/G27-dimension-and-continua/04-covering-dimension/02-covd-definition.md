---
title: "Cấp và chiều"
source: content/G27-dimension-and-continua/04-covering-dimension/02-covd-definition.md
source_hash: "bd77084e"
translator: agent
reviewed_by: ""
---

Cấp của một họ đếm xem có thể có bao nhiêu phần tử của họ cùng gặp nhau tại một điểm. Chiều phủ của một không gian chuẩn tắc là cấp nhỏ nhất mà các phủ mịn hơn của mọi phủ mở hữu hạn của không gian có thể đạt tới.

::: definition def:covd-order (Cấp của một họ) {lean="none: Mathlib has no order of a family of sets; exr:covd-order-lean states it with Finset"}
Cho $\mathcal{A} = (A_s)_{s \in S}$ là một họ được đánh chỉ số gồm các tập con của một tập $X$. **Cấp của một họ tập** $\mathcal{A}$, ký hiệu $\operatorname{ord}(\mathcal{A})$, là số nguyên $n$ lớn nhất sao cho có $n + 1$ phần tử với các chỉ số khác nhau có một điểm chung. Nói cách khác, $\bigcap_{s \in T} A_s \ne \varnothing$ với một $T \subseteq S$ nào đó có $\lvert T \rvert = n + 1$. Nếu không có $n$ lớn nhất như vậy thì $\operatorname{ord}(\mathcal{A}) = \infty$. Nếu $S = \varnothing$, hoặc nếu mọi phần tử đều rỗng, thì $\operatorname{ord}(\mathcal{A}) = -1$. Một họ tập được đánh chỉ số bởi chính nó.
:::

Như vậy $\operatorname{ord}(\mathcal{A}) \le n$ khi và chỉ khi mỗi điểm của $X$ nằm trong không quá $n + 1$ phần tử, hay tương đương, khi và chỉ khi mỗi $n + 2$ phần tử với các chỉ số khác nhau có giao rỗng. Một họ có cấp không quá $0$ là một họ gồm các tập đôi một rời nhau. Các tập nhỏ hơn cho một cấp nhỏ hơn hoặc bằng: nếu $B_s \subseteq A_s$ với mỗi $s$ thì $\operatorname{ord}(B_s) \le \operatorname{ord}(A_s)$. Với một phủ $\mathcal{U}$ gồm các tập khác rỗng, $\operatorname{ord}(\mathcal{U}) \le n$ khi và chỉ khi mỗi đơn hình của thần kinh $N(\mathcal{U})$ có không quá $n + 1$ đỉnh (@def:pcpt-nerve).

::: example ex:covd-three-intervals (Ba khoảng)
Phủ $I = [0, 1]$ bởi $U_1 = [0, \tfrac12)$, $U_2 = (\tfrac13, \tfrac56)$ và $U_3 = (\tfrac23, 1]$. Khi đó $U_1 \cap U_2 = (\tfrac13, \tfrac12)$ và $U_2 \cap U_3 = (\tfrac23, \tfrac56)$, còn $U_1 \cap U_3 = \varnothing$. Vậy không có điểm nào nằm trong ba tập, và có điểm nằm trong hai tập. Cấp của phủ là $1$ (@fig:covd-order (a)).
:::

::: example ex:covd-square-cover (Một phủ của hình vuông có cấp 2)
Cắt $[0, 1]^2$ thành năm viên gạch: $[0, \tfrac12] \times [0, \tfrac12]$ và $[\tfrac12, 1] \times [0, \tfrac12]$ ở hàng dưới, và $[0, \tfrac14] \times [\tfrac12, 1]$, $[\tfrac14, \tfrac34] \times [\tfrac12, 1]$ và $[\tfrac34, 1] \times [\tfrac12, 1]$ ở hàng trên. Thay mỗi viên gạch bằng tập các điểm của hình vuông có khoảng cách tới viên gạch đó theo chuẩn sup nhỏ hơn $\tfrac1{16}$. Năm tập mở này phủ hình vuông. Ba trong số chúng gặp nhau gần mỗi điểm $(\tfrac14, \tfrac12)$, $(\tfrac12, \tfrac12)$ và $(\tfrac34, \tfrac12)$. Bốn tập thì không thể gặp nhau. Hai viên gạch không chạm nhau có khoảng cách theo chuẩn sup ít nhất là $\tfrac14$, nên các tập mở của chúng rời nhau. Mỗi bốn viên trong năm viên gạch đều chứa hai viên không chạm nhau. Vậy cấp của phủ là $2$ (@fig:covd-order (b)).
:::

::: figure fig:covd-order {fig=g27-covd-order width=0.9}
(a) Ba khoảng mở phủ $[0, 1]$, với cấp $1$. (b) Năm viên gạch mở phủ hình vuông, với cấp $2$. Các chấm đánh dấu những điểm nằm trong ba viên gạch.
:::

## Chiều phủ

Nhắc lại rằng một phủ mịn hơn của một phủ $\mathcal{U}$ của $X$ là một phủ của $X$ mà mỗi phần tử của nó nằm trong một phần tử nào đó của $\mathcal{U}$ (@def:metz-refinement).

::: definition def:covd-dim (Chiều phủ) {lean="none: (new) Mathlib has no covering dimension of a topological space; Order.krullDim is the dimension of a preorder, compared in the notes"}
Cho $X$ là một không gian chuẩn tắc và $n \ge -1$ là một số nguyên. Ta viết $\dim X \le n$ khi mỗi phủ mở hữu hạn của $X$ có một phủ mịn hơn mở hữu hạn có cấp không quá $n$. Khi đó $\dim X = n$ khi $\dim X \le n$ và không có $\dim X \le n - 1$ (với $n = -1$, khi $\dim X \le -1$), và $\dim X = \infty$ khi không có $n$ nào để $\dim X \le n$. Số $\dim X \in \{ -1, 0, 1, \dots, \infty \}$ là **chiều phủ** của $X$. Trong sách này, $\dim$ chỉ được định nghĩa cho các không gian chuẩn tắc.
:::

Không gian rỗng có $\dim \varnothing = -1$: mỗi phủ của $\varnothing$ có họ rỗng làm một phủ mịn hơn, và cấp của họ này là $-1$. Một không gian khác rỗng có $\dim X \ge 0$, vì mỗi phủ của nó có một phần tử khác rỗng. Một phép đồng phôi $h \colon X \to Y$ chuyển các phủ mở hữu hạn, các phủ mịn hơn và các cấp của $X$ thành các đối tượng cùng loại của $Y$, nên $\dim X = \dim Y$ (@exr:covd-invariance).

Định nghĩa dùng các phủ hữu hạn và đòi hỏi các phủ mịn hơn hữu hạn. Hai bổ đề tiếp theo cho phép ta đổi phủ mịn hơn thành một phủ mở hoặc một phủ đóng có cùng tập chỉ số, và các chứng minh về sau cần điều này.

::: lemma lem:covd-swelling (Nới rộng một họ đóng hữu hạn) {lean="none: Mathlib has no order of a family; not yet tied"}
Cho $X$ là một không gian chuẩn tắc, cho $F_1, \dots, F_k$ là các tập đóng và $O_1, \dots, O_k$ là các tập mở với $F_j \subseteq O_j$. Khi đó có các tập mở $G_j$ với $F_j \subseteq G_j \subseteq \overline{G_j} \subseteq O_j$ sao cho với mỗi $T \subseteq \{ 1, \dots, k \}$, giao $\bigcap_{j \in T} \overline{G_j}$ là rỗng mỗi khi giao $\bigcap_{j \in T} F_j$ là rỗng. Đặc biệt, $\operatorname{ord}(\overline{G_j}) = \operatorname{ord}(F_j)$.
:::

::: proof
Ta thay lần lượt từng tập. Giả sử đã chọn được $G_1, \dots, G_{i-1}$, và họ $H = (\overline{G_1}, \dots, \overline{G_{i-1}}, F_i, \dots, F_k)$ có cùng các giao rỗng như họ $(F_1, \dots, F_k)$. Gọi $E$ là hợp của các tập $\bigcap_{j \in T} H_j$, lấy trên các tập $T \subseteq \{ 1, \dots, k \} \setminus \{ i \}$ mà giao $\bigcap_{j \in T} H_j$ không gặp $F_i = H_i$. Khi đó $E$ đóng, vì là một hợp hữu hạn của các tập đóng, và $E \cap F_i = \varnothing$. Theo phần 2 của @prop:sax-regular-nbhd, có một tập mở $G_i$ với $F_i \subseteq G_i \subseteq \overline{G_i} \subseteq O_i \setminus E$.

Thay $H_i = F_i$ bằng $\overline{G_i}$. Cho $T$ chứa $i$ với $\bigcap_{j \in T} H_j = \varnothing$. Khi đó $\bigcap_{j \in T \setminus \{ i \}} H_j$ không gặp $F_i$, nên nó nằm trong $E$, và do đó nó không gặp $\overline{G_i}$. Vậy giao trên $T$ vẫn rỗng. Các giao trên những tập $T$ không chứa $i$ không thay đổi, và các giao khác rỗng vẫn khác rỗng vì các tập lớn lên. Sau $k$ bước, họ $(\overline{G_j})$ có cùng các giao rỗng như họ $(F_j)$.
:::

::: lemma lem:covd-shrink-order (Năm dạng của $\dim X \le n$) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc và $n \ge -1$. Các điều sau là tương đương.

1. $\dim X \le n$.
2. Mỗi phủ mở hữu hạn của $X$ có một phủ mịn hơn mở có cấp không quá $n$.
3. Mỗi phủ mở hữu hạn $(U_1, \dots, U_k)$ của $X$ có một phủ co mở $(V_1, \dots, V_k)$ có cấp không quá $n$; nghĩa là các $V_i$ mở, chúng phủ $X$, và $\overline{V_i} \subseteq U_i$ (@def:pcpt-shrinking).
4. Mỗi phủ mở hữu hạn $(U_1, \dots, U_k)$ của $X$ có một phủ co đóng có cấp không quá $n$: các tập đóng $F_i \subseteq U_i$ phủ $X$.
5. Mỗi phủ mở hữu hạn của $X$ có một phủ mịn hơn đóng hữu hạn có cấp không quá $n$.
:::

::: proof
1 kéo theo 2 vì một phủ mịn hơn hữu hạn là một phủ mịn hơn.

2 kéo theo 3. Cho $\mathcal{V}$ là một phủ mịn hơn mở của $(U_1, \dots, U_k)$ có cấp không quá $n$. Với mỗi $V \in \mathcal{V}$, chọn $i(V)$ với $V \subseteq U_{i(V)}$, và đặt $V'_i = \bigcup \{ V \in \mathcal{V} : i(V) = i \}$. Các tập $V'_i$ mở, chúng phủ $X$, và $V'_i \subseteq U_i$. Nếu $x \in V'_i$ với mỗi $i$ trong một tập $T$, thì với mỗi $i \in T$ có một $V_i \ni x$ với $i(V_i) = i$. Các phần tử này của $\mathcal{V}$ khác nhau, nên $\lvert T \rvert \le n + 1$, và $\operatorname{ord}(V'_i) \le n$. Theo @lem:ury-shrinking, có một phủ mở $(V_i)$ với $\overline{V_i} \subseteq V'_i \subseteq U_i$, và cấp của nó không quá $n$ vì $V_i \subseteq V'_i$.

3 kéo theo 4. Lấy một phủ co mở $(V_i)$ có cấp không quá $n$, và theo @lem:ury-shrinking, lấy một phủ mở $(W_i)$ với $\overline{W_i} \subseteq V_i$. Các tập $F_i = \overline{W_i}$ đóng, chúng phủ $X$, $F_i \subseteq V_i \subseteq U_i$, và cấp của chúng không quá $\operatorname{ord}(V_i) \le n$.

4 kéo theo 5 vì một phủ co đóng là một phủ mịn hơn đóng hữu hạn.

5 kéo theo 1. Cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn và $F_1, \dots, F_m$ là một phủ mịn hơn đóng có cấp không quá $n$. Chọn $i(j)$ với $F_j \subseteq U_{i(j)}$. Theo @lem:covd-swelling với $O_j = U_{i(j)}$, có các tập mở $G_j$ với $F_j \subseteq G_j \subseteq U_{i(j)}$ và $\operatorname{ord}(G_j) \le \operatorname{ord}(\overline{G_j}) = \operatorname{ord}(F_j) \le n$. Các $G_j$ phủ $X$ vì các $F_j$ phủ $X$. Vậy $(G_j)$ là một phủ mịn hơn mở hữu hạn có cấp không quá $n$.
:::

Trong bước từ 3 sang 4, ta co phủ hai lần vì các bao đóng của một họ mở có thể có cấp lớn hơn cấp của họ. Hai tập rời nhau $(0, 1)$ và $(1, 2)$ có các bao đóng với điểm chung $1$.

## Tập Cantor và đoạn thẳng

::: example ex:covd-cantor (Tập Cantor có chiều 0)
Tập Cantor $C$ là một không gian mêtric compact, nên nó chuẩn tắc. Cho $\mathcal{U}$ là một phủ mở hữu hạn của $C$. Vì $C$ compact dãy (@thm:cpt-sequential-equivalence), $\mathcal{U}$ có một số Lebesgue $\lambda > 0$ (@thm:cpt-lebesgue-number). Chọn $k$ với $3^{-k} < \lambda$. Theo @prop:cpt-cantor-digits, bước dựng $C_k$ là hợp của $2^k$ đoạn rời nhau $I_w$ có độ dài $3^{-k}$. Các tập $C \cap I_w$ đóng trong $C$, đôi một rời nhau, và chúng phủ $C$. Mỗi tập này cũng mở trong $C$, vì phần bù của nó trong $C$ là hợp của hữu hạn tập đóng $C \cap I_{w'}$ còn lại. Nếu $a \in C \cap I_w$ thì $C \cap I_w$ nằm trong hình cầu $B(a, \lambda)$ của $C$, và hình cầu này nằm trong một phần tử của $\mathcal{U}$. Vậy các tập khác rỗng $C \cap I_w$ tạo thành một phủ mịn hơn mở hữu hạn có cấp $0$. Vì $C \ne \varnothing$, ta có $\dim C = 0$.
:::

::: example ex:covd-interval (Đoạn thẳng có chiều 1)
Cho $I = [0, 1]$, một không gian mêtric compact. Trước hết, $\dim I \le 1$. Cho $\mathcal{U}$ là một phủ mở hữu hạn có một số Lebesgue $\lambda$, và chọn $N$ với $1/N < \lambda$. Mỗi đoạn $J_k = [k/N, (k + 1)/N]$ với $0 \le k < N$ nằm trong một hình cầu $B(k/N, \lambda)$, nên nằm trong một phần tử của $\mathcal{U}$. Một điểm $x$ nằm trong $J_k$ chỉ khi $Nx - 1 \le k \le Nx$, và điều này đúng với không quá hai số nguyên liên tiếp $k$. Vậy $(J_k)$ là một phủ mịn hơn đóng hữu hạn có cấp không quá $1$, và phần 5 của @lem:covd-shrink-order cho $\dim I \le 1$.

Tiếp theo, $\dim I \ge 1$. Giả sử phủ $\{ [0, \tfrac23), (\tfrac13, 1] \}$ có một phủ mịn hơn mở hữu hạn $\mathcal{V}$ có cấp $0$, gồm các tập đôi một rời nhau, mà ta có thể giả thiết là khác rỗng. Phần bù của một phần tử $V$ là hợp của các phần tử còn lại, nên nó mở, và $V$ vừa mở vừa đóng. Đoạn thẳng liên thông (@thm:mcon-intervals), nên $V = I$ (@prop:tcon-clopen). Nhưng $I$ không nằm trong tập nào của phủ. Vậy $\dim I = 1$.
:::

Cùng chứng minh đó cho $\dim J = 1$ với mỗi đoạn đóng $J = [a, b]$ có $a < b$, vì $J$ đồng phôi với $I$.

## Các không gian con đóng

Một không gian con đóng $F$ của một không gian chuẩn tắc $X$ là chuẩn tắc. Các tập đóng rời nhau của $F$ đóng trong $X$, nên chúng nằm trong các tập mở rời nhau của $X$, và ta lấy giao các tập mở này với $F$.

::: proposition prop:covd-closed (Các không gian con đóng) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một không gian chuẩn tắc và $F \subseteq X$ là một không gian con đóng. Khi đó $\dim F \le \dim X$.
:::

::: proof
Nếu $\dim X = \infty$ thì không có gì để chứng minh. Cho $\dim X \le n$, và cho $(W_1, \dots, W_k)$ là một phủ mở hữu hạn của $F$. Chọn các tập mở $U_i$ của $X$ với $W_i = F \cap U_i$. Các tập $U_1, \dots, U_k, X \setminus F$ tạo thành một phủ mở hữu hạn của $X$, nên phủ này có một phủ mịn hơn mở hữu hạn $\mathcal{V}$ có cấp không quá $n$. Một phần tử $V$ gặp $F$ thì không nằm trong $X \setminus F$, nên nó nằm trong một $U_i$ nào đó, và $V \cap F \subseteq W_i$. Các tập $V \cap F$ với $V \in \mathcal{V}$ tạo thành một phủ mịn hơn mở hữu hạn của $(W_i)$, và cấp của chúng không quá $\operatorname{ord}(\mathcal{V}) \le n$. Vậy $\dim F \le n$.
:::

Chẳng hạn, mỗi tập con đóng của $C$ có chiều không quá $0$, và mỗi tập con đóng của $I$ có chiều không quá $1$. Với một tập con không đóng thì cần cẩn thận. Chiều của nó chỉ được định nghĩa khi nó chuẩn tắc, và @exr:covd-rationals chỉ ra rằng $\mathbb{Q}$ và $\mathbb{R} \setminus \mathbb{Q}$ đều có chiều $0$.

::: check chk:covd-definition
1. Cấp của họ $([0, 1], [1, 2], [2, 3])$ là bao nhiêu? Cấp của $([0, 1], [0, 1], [0, 1])$, một họ có ba chỉ số, là bao nhiêu?
2. Vì sao $\dim X \le -1$ chỉ đúng với $X = \varnothing$?
3. Trong chứng minh $\dim I \ge 1$, vì sao ta không thể dùng phủ $\{ I \}$ thay cho phủ kia?
:::
