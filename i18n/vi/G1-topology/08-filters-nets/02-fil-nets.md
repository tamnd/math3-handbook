---
title: Lưới
source: content/G1-topology/08-filters-nets/02-fil-nets.md
source_hash: "b7f36b9a"
translator: agent
reviewed_by: ""
---

Một dãy là một hàm trên $\mathbb{N}$, và giới hạn của nó chỉ phụ thuộc vào thứ tự của $\mathbb{N}$: các số hạng có chỉ số lớn phải nằm gần giới hạn. Một lưới giữ ý tưởng này và cho phép mọi tập chỉ số mà ở đó hai chỉ số luôn có một chỉ số chung đứng sau.

::: definition def:fil-directed-set (Tập định hướng)
Một **tập định hướng** là một tập khác rỗng $D$ với một quan hệ $\le$ phản xạ và bắc cầu, sao cho hai phần tử bất kỳ $d, e \in D$ có một cận trên: một $f \in D$ với $d \le f$ và $e \le f$.
:::

::: lean def:fil-directed-set
:::

Quan hệ này không nhất thiết phản đối xứng, và hai chỉ số không nhất thiết so sánh được. Sau đây là các tập định hướng.

- $\mathbb{N}$ với thứ tự của nó, và mỗi tập sắp thứ tự toàn phần, như $[0, \omega_1)$.
- Họ $\mathcal{N}(x)$ các lân cận của một điểm $x$, với $N \le M$ khi $M \subseteq N$. Tập $N \cap M$ là một cận trên của $N$ và $M$. Đây là thứ tự của @fig:fil-opening.
- Các tập con hữu hạn của một tập $I$, sắp theo quan hệ bao hàm. Hợp là một cận trên.
- Các phân hoạch có đánh dấu của $[a, b]$: các điểm $a = t_0 < t_1 < \dots < t_k = b$ với một điểm đánh dấu $s_i \in [t_{i-1}, t_i]$ trong mỗi khoảng. Một phân hoạch $Q$ đứng sau $P$ khi mỗi điểm của $P$ là một điểm của $Q$. Hai phân hoạch có hợp các điểm của chúng làm một cận trên, với các điểm đánh dấu tùy ý. Hai phân hoạch có cùng các điểm và khác điểm đánh dấu thì mỗi phân hoạch đứng sau phân hoạch kia, nên thứ tự này không phản đối xứng.
- Tích $D \times E$ của hai tập định hướng, với $(d, e) \le (d', e')$ khi $d \le d'$ và $e \le e'$.

@fig:fil-directed vẽ ba trong số chúng.

::: figure fig:fil-directed {fig=g1-fil-directed width=1.0}
Ba tập định hướng. (a) Các số tự nhiên, một xích. (b) Các tập con của $\{ 1, 2, 3 \}$ sắp theo quan hệ bao hàm; các tập $\{ 1 \}$ và $\{ 2 \}$ không so sánh được, và $\{ 1, 2 \}$ là một cận trên của cả hai. (c) Ba phân hoạch của $[0, 1]$; hai phân hoạch phía trên không so sánh được, và phân hoạch thấp nhất, có các điểm của cả hai, đứng sau mỗi phân hoạch đó.
:::

::: definition def:fil-net (Lưới)
Một **lưới** trong một không gian $X$ là một hàm $x \colon D \to X$ từ một tập định hướng $D$. Ta viết $x_d$ thay cho $x(d)$ và $(x_d)_{d \in D}$ cho lưới. Lưới *cuối cùng nằm trong* một tập $A$ khi có một $d_0 \in D$ với $x_d \in A$ với mọi $d \ge d_0$. Nó *thường xuyên nằm trong* $A$ khi với mỗi $d_0$ có một $d \ge d_0$ với $x_d \in A$.
:::

::: lean def:fil-net
:::

Một lưới cuối cùng nằm trong $A$ và cuối cùng nằm trong $B$ thì cuối cùng nằm trong $A \cap B$: nếu $d_1$ dùng được cho $A$ và $d_2$ dùng được cho $B$ thì một cận trên của $d_1$ và $d_2$ dùng được cho cả hai. Bước này dùng các cận trên của một tập định hướng, và các chứng minh dưới đây dùng nó lặp đi lặp lại.

::: definition def:fil-net-limit (Giới hạn của lưới)
Một lưới $(x_d)_{d \in D}$ trong $X$ *hội tụ* tới $x \in X$, viết là $x_d \to x$, khi nó cuối cùng nằm trong mỗi lân cận của $x$. Khi đó $x$ là một *giới hạn* của lưới.
:::

::: lean def:fil-net-limit
:::

Với $D = \mathbb{N}$, đây là sự hội tụ của dãy (@def:tsp-convergence). Họ $(\alpha)_{\alpha < \omega_1}$, với $x_\alpha = \alpha$, là một lưới trong $[0, \omega_1]$ có chỉ số trong $[0, \omega_1)$. Nó hội tụ tới $\omega_1$: một lân cận của $\omega_1$ chứa một khoảng $(\gamma, \omega_1]$, và $x_\alpha$ nằm trong khoảng đó với mỗi $\alpha \ge \gamma + 1$.

Hai lưới đến từ giải tích. Cho $f \colon [a, b] \to \mathbb{R}$ liên tục. Tổng Riemann $\sum_i f(s_i)(t_i - t_{i-1})$ của một phân hoạch có đánh dấu là một lưới có chỉ số là các phân hoạch có đánh dấu, và nó hội tụ tới $\int_a^b f$ (@exr:fil-riemann). Cho $(a_i)_{i \in I}$ là các số thực. Tổng riêng $\sum_{i \in K} a_i$ là một lưới có chỉ số là các tập hữu hạn $K \subseteq I$. Với $I = \mathbb{N}$, lưới này hội tụ khi và chỉ khi chuỗi $\sum a_n$ hội tụ tuyệt đối. Các giới hạn này đã dẫn E. H. Moore và H. L. Smith tới khái niệm lưới năm 1922 [@moore1922].

## Bao đóng, tính liên tục và giới hạn

Định lý đầu tiên sửa @thm:sax-sequence-lemma cho mỗi không gian.

::: theorem thm:fil-closure-nets (Bao đóng qua lưới)
Cho $A \subseteq X$. Một điểm $x$ nằm trong $\overline{A}$ khi và chỉ khi có một lưới gồm các điểm của $A$ hội tụ tới $x$.
:::

::: proof
Cho $x \in \overline{A}$. Mỗi $N \in \mathcal{N}(x)$ chứa một tập mở quanh $x$, và tập này gặp $A$ theo @prop:tsp-closure-limit-points. Chọn một điểm $x_N \in N \cap A$ cho mỗi $N$. Ta được một lưới có chỉ số trong $\mathcal{N}(x)$. Nếu $N_0$ là một lân cận của $x$ và $N \ge N_0$ thì $x_N \in N \subseteq N_0$. Vậy $x_N \to x$.

Ngược lại, cho $x_d \to x$ với mỗi $x_d \in A$. Mỗi tập mở quanh $x$ chứa một $x_d$ nào đó, nên nó gặp $A$, và $x \in \overline{A}$.
:::

::: lean thm:fil-closure-nets
:::

Chứng minh chọn một điểm trong mỗi lân cận, nên nó dùng tiên đề chọn. Trong $[0, \omega_1]$, lưới $(\alpha)_{\alpha < \omega_1}$ ở trên đi tới $\omega_1$ mà không cần phép chọn nào, và trong $\mathbb{R}_c$, @exr:fil-cocountable-net cho một lưới trong $[0, 1]$ hội tụ tới $2$.

::: theorem thm:fil-continuity-nets (Tính liên tục qua lưới)
Một ánh xạ $f \colon X \to Y$ liên tục tại $x$ khi và chỉ khi $f(x_d) \to f(x)$ với mỗi lưới $(x_d)$ với $x_d \to x$. Vậy $f$ liên tục khi và chỉ khi nó giữ nguyên giới hạn của mọi lưới.
:::

::: proof
Cho $f$ liên tục tại $x$, cho $x_d \to x$, và cho $V$ là một lân cận của $f(x)$. Có một lân cận $U$ của $x$ với $f(U) \subseteq V$, lưới cuối cùng nằm trong $U$, và do đó $f(x_d)$ cuối cùng nằm trong $V$.

Cho $f$ không liên tục tại $x$. Khi đó có một lân cận $V$ của $f(x)$ với $f(N) \not\subseteq V$ với mỗi $N \in \mathcal{N}(x)$. Chọn $x_N \in N$ với $f(x_N) \notin V$. Như trong @thm:fil-closure-nets, $x_N \to x$, và $f(x_N)$ không bao giờ nằm trong $V$. Khẳng định cuối suy ra từ @thm:tmap-equivalent-forms, vì $f$ liên tục khi nó liên tục tại mỗi điểm.
:::

::: lean thm:fil-continuity-nets
:::

::: theorem thm:fil-hausdorff-nets (Tính chất Hausdorff qua lưới)
Một không gian $X$ là một không gian Hausdorff khi và chỉ khi mỗi lưới trong $X$ có nhiều nhất một giới hạn.
:::

::: proof
@exr:fil-unique-limit chứng minh rằng trong một không gian Hausdorff, một lưới có nhiều nhất một giới hạn. Ngược lại, cho $x \ne y$ là hai điểm mà không có hai tập mở rời nhau nào tách chúng. Khi đó $N \cap M$ khác rỗng với $N \in \mathcal{N}(x)$ và $M \in \mathcal{N}(y)$, vì $N$ và $M$ chứa các tập mở quanh $x$ và $y$. Lấy chỉ số của một lưới trong tập định hướng $\mathcal{N}(x) \times \mathcal{N}(y)$, và chọn $z_{(N, M)} \in N \cap M$. Với một lân cận $N_0$ của $x$, mỗi chỉ số $(N, M) \ge (N_0, X)$ có $z_{(N, M)} \in N \subseteq N_0$. Vậy $z \to x$, tương tự $z \to y$, và lưới có hai giới hạn.
:::

::: lean thm:fil-hausdorff-nets
:::

Dãy không kiểm tra được tính chất Hausdorff. Trong $\mathbb{R}_c$, một dãy có nhiều nhất một giới hạn, vì nó là hằng kể từ một chỉ số nào đó. Nhưng hai tập mở khác rỗng của $\mathbb{R}_c$ có phần bù đếm được, nên chúng gặp nhau, và $\mathbb{R}_c$ không phải là một không gian Hausdorff.

## Lưới con và điểm tụ

Một dãy có các dãy con. Một lưới có các lưới con, và chỉ số của chúng có thể lấy từ một tập định hướng mới.

::: definition def:fil-subnet (Lưới con)
Cho $(x_d)_{d \in D}$ là một lưới. Một lưới $(y_e)_{e \in E}$ là một **lưới con** của nó khi $y_e = x_{\varphi(e)}$ với một ánh xạ $\varphi \colon E \to D$ có tính chất sau: với mỗi $d_0 \in D$ có một $e_0 \in E$ với $\varphi(e) \ge d_0$ với mọi $e \ge e_0$.
:::

::: lean def:fil-subnet
:::

Ánh xạ $\varphi$ không nhất thiết đơn ánh hay tăng. Nó chỉ cần đưa các chỉ số của $E$ đi xa trong $D$. Một dãy con là một lưới con, với $E = \mathbb{N}$ và $\varphi(k) = n_k$. Một lưới con của một dãy không nhất thiết là một dãy con, như @fig:fil-subnet cho thấy. Một lưới con của một lưới hội tụ tới $x$ thì hội tụ tới $x$. Nếu lưới nằm trong $N$ với $d \ge d_0$ thì lưới con nằm trong $N$ với $e \ge e_0$.

::: figure fig:fil-subnet {fig=g1-fil-subnet width=1.0}
(a) Dãy $x_n = (-1)^n (1 + 1/n)$, dãy này không có giới hạn. (b) Lưới con $y_t = x_{2 \lfloor t \rfloor}$, có chỉ số là các số thực $t \ge 1$ với thứ tự của chúng. Ánh xạ $\varphi(t) = 2 \lfloor t \rfloor$ có $\varphi(t) \ge n$ với $t \ge n$. Lưới con hội tụ tới $1$, đường nét đứt, và nó không phải là một dãy con, vì tập chỉ số của nó không phải là $\mathbb{N}$.
:::

::: definition def:fil-cluster-point (Điểm tụ của lưới)
Một điểm $x$ là một **điểm tụ** của một lưới khi lưới thường xuyên nằm trong mỗi lân cận của $x$.
:::

::: lean def:fil-cluster-point
:::

Một giới hạn là một điểm tụ. Dãy của @fig:fil-subnet có hai điểm tụ $1$ và $-1$, và không có giới hạn.

::: theorem thm:fil-cluster-subnet (Điểm tụ và lưới con)
Một điểm $x$ là một điểm tụ của một lưới $(x_d)_{d \in D}$ khi và chỉ khi có một lưới con của lưới đó hội tụ tới $x$.
:::

::: proof
Cho $x$ là một điểm tụ. Cho $E$ là tập các cặp $(d, N)$ với $d \in D$, $N \in \mathcal{N}(x)$ và $x_d \in N$. Đặt $(d, N) \le (d', N')$ khi $d \le d'$ và $N' \subseteq N$. Tập $E$ là định hướng. Cho $(d_1, N_1)$ và $(d_2, N_2)$ thuộc $E$, cho $d_3$ là một cận trên của $d_1$ và $d_2$, và đặt $N = N_1 \cap N_2$. Lưới thường xuyên nằm trong $N$, nên có một $d \ge d_3$ với $x_d \in N$, và $(d, N)$ là một cận trên trong $E$.

Đặt $\varphi(d, N) = d$. Với $d_0 \in D$, cặp $(d_0, X)$ thuộc $E$, và mỗi $(d, N) \ge (d_0, X)$ có $\varphi(d, N) \ge d_0$. Vậy $y_{(d, N)} = x_d$ là một lưới con. Cho $N_0 \in \mathcal{N}(x)$. Có một $d$ với $x_d \in N_0$, và mỗi $(d', N') \ge (d, N_0)$ có $x_{d'} \in N' \subseteq N_0$. Vậy lưới con hội tụ tới $x$.

Ngược lại, cho một lưới con $(x_{\varphi(e)})_{e \in E}$ hội tụ tới $x$. Cho $N \in \mathcal{N}(x)$ và $d_0 \in D$. Có một $e_1$ với $\varphi(e) \ge d_0$ khi $e \ge e_1$, và có một $e_2$ với $x_{\varphi(e)} \in N$ khi $e \ge e_2$. Một cận trên $e$ của $e_1$ và $e_2$ cho chỉ số $d = \varphi(e) \ge d_0$ với $x_d \in N$.
:::

::: lean thm:fil-cluster-subnet
:::

Với dãy, định lý này sai. Dãy của @exr:tcpt-not-sequential có một điểm tụ, vì nó nằm trong một không gian compact (@thm:fil-compact-nets), và nó không có dãy con hội tụ nào. Lưới con mà chứng minh dựng ra có tập chỉ số $E$, và tập này có thể lớn hơn $\mathbb{N}$ rất nhiều.

::: check chk:fil-nets
1. Tập các khoảng mở chứa $0$, sắp theo quan hệ bao hàm ngược, có phải là một tập định hướng không? Nó có được sắp thứ tự toàn phần không?
2. Cho $x_n = n$ trong $\mathbb{R}$ với $n \ge 1$. Với số thực $t \ge 1$, $y_t = x_{\lfloor t \rfloor}$ có phải là một lưới con không? Nó có hội tụ không?
3. Trong chứng minh của @thm:fil-cluster-subnet, tại sao $(d_0, X)$ thuộc $E$ với mỗi $d_0$?
:::
