---
title: "Các định lý tổng"
source: content/G27-dimension-and-continua/04-covering-dimension/03-covd-sums.md
source_hash: "83a5be0f"
translator: agent
reviewed_by: ""
---

Một không gian chuẩn tắc là hợp đếm được của các tập đóng có chiều không quá $n$ thì có chiều không quá $n$. Chứng minh thay đổi một phủ trên từng tập đóng một.

## Một tập đóng

::: lemma lem:covd-step (Thay đổi một phủ trên một tập đóng) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc, cho $F \subseteq X$ là một tập đóng với $\dim F \le n$, và cho $(U_s)_{s \in S}$ là một phủ mở của $X$ mà chỉ có hữu hạn phần tử của nó gặp $F$. Khi đó có một phủ mở $(W_s)_{s \in S}$ của $X$ sao cho $W_s \subseteq U_s$, $W_s \setminus F = U_s \setminus F$ với mỗi $s$, và $\operatorname{ord}(F \cap W_s)_{s \in S} \le n$.
:::

::: proof
Cho $S_0$ là tập hữu hạn gồm các $s$ có $U_s \cap F \ne \varnothing$. Các tập $F \cap U_s$ với $s \in S_0$ tạo thành một phủ mở hữu hạn của không gian chuẩn tắc $F$. Theo phần 3 của @lem:covd-shrink-order, phủ này có một phủ co mở $(V_s)_{s \in S_0}$ trong $F$ có cấp không quá $n$. Đặt $V_s = \varnothing$ với $s \notin S_0$. Mỗi $V_s$ mở trong $F$, nên $V_s = F \cap O_s$ với một tập mở $O_s$ của $X$, và ta có thể thay $O_s$ bằng $O_s \cap U_s$, vì $V_s \subseteq U_s$. Đặt
$$ W_s = (U_s \setminus F) \cup V_s = U_s \cap \big( (X \setminus F) \cup O_s \big) . $$
Hai vế bằng nhau: vế phải là $(U_s \setminus F) \cup O_s$, và $O_s$ là hợp của $V_s = O_s \cap F$ và $O_s \setminus F \subseteq U_s \setminus F$. Vậy $W_s$ mở, $W_s \subseteq U_s$, $W_s \setminus F = U_s \setminus F$ và $F \cap W_s = V_s$. Một điểm nằm ngoài $F$ nằm trong một $U_s \setminus F$ nào đó, và một điểm của $F$ nằm trong một $V_s$ nào đó, nên các $W_s$ phủ $X$. Cuối cùng, $\operatorname{ord}(F \cap W_s) = \operatorname{ord}(V_s) \le n$, vì các phần tử rỗng không làm thay đổi cấp.
:::

## Các hợp đếm được

::: theorem thm:covd-countable-sum (Định lý tổng đếm được) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một không gian chuẩn tắc với $X = \bigcup_{m \ge 1} F_m$, trong đó mỗi $F_m$ đóng và $\dim F_m \le n$. Khi đó $\dim X \le n$.
:::

Kế hoạch chứng minh: áp dụng @lem:covd-step lần lượt cho $F_1, F_2, \dots$, và co phủ một chút ở mỗi bước. Trên $F_m$, cấp được cố định ở bước $m$. Các giao của các bao đóng qua mọi bước tạo thành một phủ mịn hơn đóng có cấp không quá $n$.

::: proof
Cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn của $X$, và đặt $U^0_i = U_i$. Giả sử phủ mở $(U^{m-1}_i)_{i \le k}$ đã được định nghĩa. Áp dụng @lem:covd-step cho $F_m$ và phủ này, một phủ chỉ có hữu hạn phần tử. Bổ đề cho một phủ mở $(W_i)$ với $W_i \subseteq U^{m-1}_i$ và $\operatorname{ord}(F_m \cap W_i) \le n$. Theo @lem:ury-shrinking, có một phủ mở $(U^m_i)$ với $\overline{U^m_i} \subseteq W_i$. Khi đó, với mỗi $m \ge 1$:

1. $\overline{U^m_i} \subseteq U^{m-1}_i$ với mỗi $i$;
2. $\operatorname{ord}(F_m \cap \overline{U^m_i})_{i \le k} \le n$, vì $F_m \cap \overline{U^m_i} \subseteq F_m \cap W_i$.

Đặt $K_i = \bigcap_{m \ge 1} \overline{U^m_i}$. Tập này đóng, và $K_i \subseteq \overline{U^1_i} \subseteq U_i$.

Các tập $K_i$ phủ $X$. Cho $x \in X$ và $J_m = \{ i : x \in \overline{U^m_i} \}$. Mỗi $J_m$ khác rỗng, vì các tập $U^m_i$ phủ $X$. Theo điều kiện 1, $\overline{U^{m+1}_i} \subseteq U^m_i \subseteq \overline{U^m_i}$, nên $J_{m+1} \subseteq J_m$. Một dãy giảm các tập con khác rỗng của tập hữu hạn $\{ 1, \dots, k \}$ là hằng kể từ một lúc nào đó, nên có một $i$ nằm trong mọi $J_m$, và $x \in K_i$.

Cấp của $(K_i)$ không quá $n$. Cho $x \in X$, và chọn $m$ với $x \in F_m$. Nếu $x \in K_i$ thì $x \in F_m \cap \overline{U^m_i}$. Theo điều kiện 2, điều này đúng với không quá $n + 1$ chỉ số $i$.

Vậy $(K_i)$ là một phủ mịn hơn đóng hữu hạn của $(U_i)$ có cấp không quá $n$, và phần 5 của @lem:covd-shrink-order cho $\dim X \le n$.
:::

Một hợp hữu hạn là một hợp đếm được trong đó tập cuối cùng được lặp lại. Vậy $\dim (F_1 \cup \dots \cup F_r) \le n$ khi các $F_j$ đóng với $\dim F_j \le n$.

::: example ex:covd-line (Đường thẳng thực)
Đường thẳng $\mathbb{R}$ là một không gian mêtric, nên nó chuẩn tắc. Nó là hợp của các đoạn đóng $[k, k + 1]$ với $k \in \mathbb{Z}$, và mỗi đoạn có chiều $1$ (@ex:covd-interval). Vậy $\dim \mathbb{R} \le 1$. Không gian con đóng $[0, 1]$ có chiều $1$, nên $\dim \mathbb{R} \ge 1$ theo @prop:covd-closed. Vậy $\dim \mathbb{R} = 1$.
:::

Các tập phải đóng. Đường thẳng là hợp của $\mathbb{Q}$ và $\mathbb{R} \setminus \mathbb{Q}$, và cả hai đều có chiều $0$ (@exr:covd-rationals). Theo định lý, $\mathbb{R} \setminus \mathbb{Q}$ không phải là một hợp đếm được của các tập đóng của $\mathbb{R}$. Thật vậy, các tập như vậy sẽ đóng trong $\mathbb{R} \setminus \mathbb{Q}$, nên có chiều không quá $0$ theo @prop:covd-closed. Cùng với các điểm của $\mathbb{Q}$, chúng sẽ viết $\mathbb{R}$ thành một hợp đếm được của các tập đóng có chiều không quá $0$, và khi đó $\dim \mathbb{R} \le 0$.

## Các hợp hữu hạn địa phương

Với một hợp vô hạn, ta cần tính hữu hạn địa phương, và ta thay đổi phủ theo một thứ tự tốt trên các tập đóng.

::: lemma lem:covd-locfin-shrink (Co phủ theo một phủ đóng hữu hạn địa phương) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc, và cho $(F_t)_{t \in T}$ là một phủ đóng hữu hạn địa phương của $X$ sao cho $\dim F_t \le n$ với mỗi $t$. Cho $(U_s)_{s \in S}$ là một phủ mở của $X$ sao cho mỗi $F_t$ chỉ gặp hữu hạn tập $U_s$. Khi đó có một phủ mở $(V_s)_{s \in S}$ của $X$ sao cho $V_s \subseteq U_s$ với mỗi $s$ và $\operatorname{ord}(V_s) \le n$.
:::

Kế hoạch chứng minh: sắp thứ tự tốt các tập đóng và áp dụng @lem:covd-step lần lượt cho chúng, bằng đệ quy siêu hạn. Tính hữu hạn địa phương giữ cho các tập vẫn mở và họ vẫn là một phủ ở các bước giới hạn.

::: proof
Theo định lý sắp thứ tự tốt (@thm:cho-well-ordering), ta viết các tập đóng thành $F_\alpha$ với các số thứ tự $\alpha < \xi$. Ta dựng các phủ mở $(U_{\alpha, s})_{s \in S}$ với $\alpha < \xi$ sao cho, với $U_{-1, s} = U_s$ và với mọi $-1 \le \beta < \alpha$:

1. $U_{\alpha, s} \subseteq U_{\beta, s}$;
2. $\operatorname{ord}(F_\alpha \cap U_{\alpha, s})_{s \in S} \le n$;
3. $U_{\beta, s} \setminus U_{\alpha, s} \subseteq \bigcup_{\beta < \gamma \le \alpha} F_\gamma$.

Ở đây $-1$ là một ký hiệu được đặt dưới mọi số thứ tự. Cho $\alpha_0 \le \xi$, và giả sử các phủ với $\alpha < \alpha_0$ đã được dựng. Đặt $U'_s = \bigcap_{-1 \le \alpha < \alpha_0} U_{\alpha, s}$.

Khẳng định: các tập $U'_s$ mở và phủ $X$. Cho $x \in X$, và cho $O$ là một lân cận mở của $x$ chỉ gặp $F_\gamma$ với $\gamma$ trong một tập hữu hạn $\Gamma$. Nếu không có $\gamma \in \Gamma$ nào nhỏ hơn $\alpha_0$, đặt $\alpha_1 = -1$; trái lại, cho $\alpha_1$ là phần tử $\gamma \in \Gamma$ lớn nhất nằm dưới $\alpha_0$. Với $\alpha_1 < \alpha < \alpha_0$, điều kiện 3 cho $U_{\alpha_1, s} \setminus U_{\alpha, s} \subseteq \bigcup_{\alpha_1 < \gamma \le \alpha} F_\gamma$, và tập này không gặp $O$. Cùng với điều kiện 1, điều này cho $O \cap U'_s = O \cap U_{\alpha_1, s}$ với mỗi $s$. Vậy gần $x$, tập $U'_s$ trùng với một tập mở, và $x$ nằm trong một $U_{\alpha_1, s}$ nào đó, nên nằm trong một $U'_s$ nào đó. Vì $x$ tùy ý, khẳng định đúng.

Nếu $\alpha_0 < \xi$ thì $F_{\alpha_0}$ chỉ gặp hữu hạn tập $U'_s \subseteq U_s$. Áp dụng @lem:covd-step cho $F_{\alpha_0}$ và $(U'_s)$, ta được một phủ mở $(U_{\alpha_0, s})$ với $U_{\alpha_0, s} \subseteq U'_s$, với $U'_s \setminus U_{\alpha_0, s} \subseteq F_{\alpha_0}$, và thỏa điều kiện 2 cho $\alpha_0$. Điều kiện 1 đúng vì $U'_s \subseteq U_{\beta, s}$. Với điều kiện 3, cho $\beta < \alpha_0$. Một điểm của $U_{\beta, s} \setminus U'_s$ nằm ngoài một $U_{\alpha, s}$ nào đó với $\beta < \alpha < \alpha_0$, nên theo điều kiện 3 cho $\alpha$, nó nằm trong một $F_\gamma$ nào đó với $\beta < \gamma \le \alpha$. Một điểm của $U'_s \setminus U_{\alpha_0, s}$ nằm trong $F_{\alpha_0}$.

Với $\alpha_0 = \xi$, khẳng định nói rằng các tập $V_s = \bigcap_{-1 \le \alpha < \xi} U_{\alpha, s}$ tạo thành một phủ mở của $X$, và $V_s \subseteq U_s$. Cho $x \in X$, và chọn $\alpha$ với $x \in F_\alpha$. Nếu $x \in V_s$ thì $x \in F_\alpha \cap U_{\alpha, s}$, và theo điều kiện 2, điều này đúng với không quá $n + 1$ chỉ số $s$. Vậy $\operatorname{ord}(V_s) \le n$.
:::

::: corollary cor:covd-locfin-sum (Định lý tổng hữu hạn địa phương) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc có một phủ đóng hữu hạn địa phương $(F_t)_{t \in T}$ sao cho $\dim F_t \le n$ với mỗi $t$. Khi đó $\dim X \le n$.
:::

::: proof
Một phủ mở hữu hạn có hữu hạn phần tử, nên mỗi $F_t$ chỉ gặp hữu hạn phần tử của nó. @lem:covd-locfin-shrink cho một phủ mịn hơn mở có cùng tập chỉ số hữu hạn và có cấp không quá $n$.
:::

Chẳng hạn, một không gian mêtric có một phủ đóng hữu hạn địa phương bởi các tập đồng phôi với $[0, 1]$ thì có chiều không quá $1$.

::: check chk:covd-sums
1. Trong chứng minh của @thm:covd-countable-sum, vì sao ta lấy các bao đóng $\overline{U^m_i}$ chứ không lấy các tập mở $U^m_i$ để tạo $K_i$?
2. Chứng minh của @lem:covd-locfin-shrink dùng tính hữu hạn địa phương của phủ $(F_t)$ ở đâu?
3. Cho $X = \{ 0 \} \cup \{ 1/m : m \ge 1 \}$. Viết $X$ thành một hợp đếm được của các tập đóng có chiều $0$. Họ các tập này có hữu hạn địa phương không?
:::
