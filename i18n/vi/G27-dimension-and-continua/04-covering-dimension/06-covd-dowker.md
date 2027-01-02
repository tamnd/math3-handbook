---
title: "Các không gian paracompact"
source: content/G27-dimension-and-continua/04-covering-dimension/06-covd-dowker.md
source_hash: "a15b8c07"
translator: agent
reviewed_by: ""
---

Định nghĩa của $\dim$ chỉ dùng các phủ hữu hạn. Trong một không gian paracompact, cùng một cận cho cấp đúng với mọi phủ mở. Dowker đã chứng minh điều này, và trước hết là cho các phủ hữu hạn địa phương của các không gian chuẩn tắc.

## Các phủ hữu hạn địa phương

Một họ hữu hạn địa phương thì hữu hạn điểm, nên một phủ mở hữu hạn địa phương của một không gian chuẩn tắc có một phủ co mở (@prop:pcpt-shrinking). Định lý dưới đây thêm một cận cho cấp.

::: theorem thm:covd-dowker-normal (Định lý Dowker cho các không gian chuẩn tắc) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $X$ là một không gian chuẩn tắc và $n \ge -1$. Các điều sau là tương đương.

1. $\dim X \le n$.
2. Mỗi phủ mở hữu hạn địa phương của $X$ có một phủ co mở có cấp không quá $n$.
3. Mỗi phủ mở hữu hạn địa phương của $X$ có một phủ mịn hơn mở có cấp không quá $n$.
:::

::: proof
1 kéo theo 2. Cho $\dim X \le n$ và cho $(U_s)_{s \in S}$ là một phủ mở hữu hạn địa phương. Cho $\mathcal{T}$ là tập các tập con hữu hạn khác rỗng của $S$, và với $T \in \mathcal{T}$, đặt
$$ F_T = \bigcap_{s \in T} \overline{U_s} \ \cap \bigcap_{s \in S \setminus T} (X \setminus U_s) . $$
Ta kiểm tra bốn điều.

1. Mỗi $F_T$ đóng, vì là một giao của các tập đóng, nên $\dim F_T \le n$ theo @prop:covd-closed.
2. Các tập $F_T$ phủ $X$. Cho $x \in X$ và $T(x) = \{ s : x \in U_s \}$. Tập này hữu hạn vì phủ hữu hạn địa phương, và khác rỗng vì đây là một phủ. Khi đó $x \in U_s \subseteq \overline{U_s}$ với $s \in T(x)$ và $x \notin U_s$ với $s \notin T(x)$, nên $x \in F_{T(x)}$.
3. Mỗi $F_T$ chỉ gặp $U_s$ với $s \in T$, vì $F_T \subseteq X \setminus U_s$ với $s \notin T$.
4. Họ $(F_T)_{T \in \mathcal{T}}$ hữu hạn địa phương. Cho $x \in X$, và cho $O$ là một lân cận mở của $x$ chỉ gặp $U_s$ với $s$ trong một tập hữu hạn $S_0$. Với $s \notin S_0$, tập mở $O$ không gặp $U_s$, nên nó không gặp $\overline{U_s}$. Nếu $O$ gặp $F_T$ thì $O$ gặp $\overline{U_s}$ với mỗi $s \in T$, nên $T \subseteq S_0$. Có hữu hạn tập $T$ như vậy.

Theo @lem:covd-locfin-shrink, áp dụng cho phủ đóng $(F_T)$ và phủ mở $(U_s)$, có một phủ mở $(V'_s)_{s \in S}$ với $V'_s \subseteq U_s$ và $\operatorname{ord}(V'_s) \le n$. Phủ này hữu hạn điểm, nên @prop:pcpt-shrinking cho một phủ co mở $(V_s)$ của nó. Khi đó $\overline{V_s} \subseteq V'_s \subseteq U_s$, và $\operatorname{ord}(V_s) \le \operatorname{ord}(V'_s) \le n$.

2 kéo theo 3, vì một phủ co là một phủ mịn hơn.

3 kéo theo 1. Một phủ mở hữu hạn thì hữu hạn địa phương. Vậy mỗi phủ mở hữu hạn có một phủ mịn hơn mở có cấp không quá $n$, và phần 2 của @lem:covd-shrink-order cho $\dim X \le n$.
:::

Phát biểu và chứng minh này theo [@engelking1978, Theorem 3.2.1], nơi các tập đóng $F_T$ xuất hiện dưới cùng dạng. Phần việc chính nằm trong @lem:covd-locfin-shrink, bổ đề thay đổi phủ trên từng tập đóng $F_T$ một.

## Định lý Dowker cho các không gian paracompact

::: theorem thm:covd-dowker (Định lý Dowker) {lean="none: Mathlib has ParacompactSpace but no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một không gian Hausdorff paracompact và $n \ge -1$. Các điều sau là tương đương.

1. $\dim X \le n$.
2. Mỗi phủ mở của $X$ có một phủ co mở hữu hạn địa phương có cấp không quá $n$.
3. Mỗi phủ mở của $X$ có một phủ mịn hơn mở có cấp không quá $n$.
:::

Kế hoạch chứng minh: theo định lý Dieudonné, không gian là chuẩn tắc. Lấy một phủ mịn hơn mở hữu hạn địa phương của phủ đã cho. Với mỗi phần tử của phủ mịn hơn này, chọn một tập của phủ đã cho chứa nó, rồi nhóm các phần tử theo cách chọn đó. Phủ sau khi nhóm là hữu hạn địa phương, và @thm:covd-dowker-normal co nó.

::: proof
Theo @thm:metz-paracompact-normal, không gian $X$ chuẩn tắc, nên $\dim X$ được định nghĩa.

1 kéo theo 2. Cho $\dim X \le n$, và cho $(U_s)_{s \in S}$ là một phủ mở. Cho $(W_t)_{t \in T}$ là một phủ mịn hơn mở hữu hạn địa phương (@def:metz-paracompact). Với mỗi $t$, chọn $s(t) \in S$ với $W_t \subseteq U_{s(t)}$, và đặt
$$ W'_s = \bigcup \{ W_t : s(t) = s \} \qquad (s \in S) . $$
Các tập $W'_s$ mở, chúng phủ $X$, và $W'_s \subseteq U_s$. Họ $(W'_s)_{s \in S}$ hữu hạn địa phương. Thật vậy, cho $O$ là một lân cận của một điểm, chỉ gặp $W_t$ với $t$ trong một tập hữu hạn $T_0$. Nếu $O$ gặp $W'_s$ thì $O$ gặp một $W_t$ nào đó với $s(t) = s$, nên $s \in s(T_0)$, một tập hữu hạn. Theo @thm:covd-dowker-normal, phủ $(W'_s)$ có một phủ co mở $(V_s)_{s \in S}$ có cấp không quá $n$. Khi đó $\overline{V_s} \subseteq W'_s \subseteq U_s$, nên $(V_s)$ là một phủ co của $(U_s)$. Phủ này hữu hạn địa phương vì $V_s \subseteq W'_s$.

2 kéo theo 3, vì một phủ co là một phủ mịn hơn.

3 kéo theo 1. Như trong @thm:covd-dowker-normal, phần 2 của @lem:covd-shrink-order áp dụng được cho các phủ mở hữu hạn.
:::

Theo định lý Stone (@thm:metz-stone), mỗi không gian mêtric hóa được là paracompact, nên định lý đúng với mọi không gian mêtric. Đường thẳng Sorgenfrey là paracompact (@ex:pcpt-sorgenfrey), và @exr:pcpt-sorgenfrey-disjoint cho mỗi phủ mở của nó một phủ mịn hơn gồm các tập mở đôi một rời nhau, với cấp $0$. Vậy $\dim \mathbb{R}_{\ell} = 0$ theo phần 3 của định lý. @exr:covd-sorgenfrey chứng minh điều này từ định nghĩa.

Không thể bỏ tính paracompact khỏi phép kéo theo từ 1 sang 3. Một phủ có cấp hữu hạn thì hữu hạn điểm, nên một không gian có tính chất 3 có một phủ mịn hơn mở hữu hạn điểm cho mỗi phủ mở. Engelking ghi chú rằng có những không gian chuẩn tắc không có tính chất này, và rằng 1 và 3 không tương đương với mọi không gian chuẩn tắc [@engelking1978, Section 3.2].

## Định lý Ostrand

Một họ có cấp $0$ là một họ gồm các tập đôi một rời nhau. Hợp của $n + 1$ họ như vậy có cấp không quá $n$, vì một điểm nằm trong không quá một tập của mỗi họ. Điều ngược lại đúng sau khi thay đổi phủ.

::: remark rem:covd-ostrand (Định lý Ostrand)
Cho $X$ là một không gian chuẩn tắc và $n \ge 0$. Khi đó $\dim X \le n$ khi và chỉ khi với mỗi phủ mở hữu hạn địa phương $(U_s)_{s \in S}$ của $X$, có $n + 1$ họ tập mở $\mathcal{V}_i = (V_{i, s})_{s \in S}$, $i = 1, \dots, n + 1$, có ba tính chất [@engelking1978, Theorem 3.2.4]. Mỗi $\mathcal{V}_i$ có cấp không quá $0$, $V_{i, s} \subseteq U_s$, và tất cả các tập $V_{i, s}$ cùng nhau phủ $X$. Phần ghi chú của Engelking ghi công định lý cho Ostrand, người đầu tiên chứng minh nó cho các không gian mêtric hóa được [@engelking1978, notes to Section 3.2], [@ostrand1965]. Tên bài báo đó gắn định lý với bài toán thứ mười ba của Hilbert. @exr:covd-ostrand chứng minh định lý cho các phủ hữu hạn.
:::

Các viên gạch của bức tường trong @fig:covd-opening được tô ba màu sao cho các viên gạch cùng màu không chạm nhau. Lấy các viên gạch có chiều rộng $1$, với các hàng bắt đầu tại các điểm của $\mathbb{Z}$ và của $\mathbb{Z} + \tfrac12$. Tô viên gạch bắt đầu tại $x = a$ bằng màu $2a \bmod 3$, và một viên gạch bị cắt ở đầu bức tường được tính theo điểm bắt đầu của viên gạch nguyên. Mỗi màu là một họ có cấp $0$, và ba họ phủ bức tường, như định lý Ostrand dự báo với $n = 2$.

::: check chk:covd-dowker
1. Trong chứng minh của @thm:covd-dowker-normal, cho $X = \mathbb{R}$ và $U_k = (k - 1, k + 1)$ với $k \in \mathbb{Z}$. Những tập $F_T$ nào khác rỗng?
2. Vì sao họ sau khi nhóm $(W'_s)$ trong chứng minh của @thm:covd-dowker là hữu hạn địa phương, trong khi họ $(U_s)$ không nhất thiết như vậy?
3. Chứng minh của @thm:covd-dowker-normal dùng ở đâu việc phủ hữu hạn địa phương, chứ không chỉ hữu hạn điểm?
:::
