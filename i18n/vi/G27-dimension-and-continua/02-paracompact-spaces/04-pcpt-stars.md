---
title: "Phủ mịn hơn hình sao"
source: content/G27-dimension-and-continua/02-paracompact-spaces/04-pcpt-stars.md
source_hash: "933526e6"
translator: agent
reviewed_by: ""
---

Một phủ mịn hơn hình sao thay một phủ bằng một phủ có các sao nhỏ. A. H. Stone đã chỉ ra rằng tính chất này đặc trưng cho các không gian Hausdorff paracompact trong số các không gian $T_1$.

## Sao

::: definition def:pcpt-star (Sao, phủ mịn hơn trọng tâm, phủ mịn hơn hình sao) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $\mathcal{U}$ là một phủ của một không gian $X$ và $A \subseteq X$. Sao của $A$ trong $\mathcal{U}$ là
$$ \operatorname{St}(A, \mathcal{U}) = \bigcup \{ U \in \mathcal{U} : U \cap A \ne \emptyset \} , $$
và $\operatorname{St}(x, \mathcal{U}) = \operatorname{St}(\{ x \}, \mathcal{U})$. Cho $\mathcal{V}$ là một phủ mịn hơn của $\mathcal{U}$.

1. Ta gọi $\mathcal{V}$ là một **phủ mịn hơn trọng tâm** của $\mathcal{U}$ khi các sao $\operatorname{St}(x, \mathcal{V})$ với $x \in X$ tạo thành một phủ mịn hơn của $\mathcal{U}$.
2. Ta gọi $\mathcal{V}$ là một **phủ mịn hơn hình sao** của $\mathcal{U}$ khi các sao $\operatorname{St}(V, \mathcal{V})$ với $V \in \mathcal{V}$ tạo thành một phủ mịn hơn của $\mathcal{U}$.
:::

Sao của một điểm là hợp của các tập chứa điểm đó (@fig:pcpt-stars). Sao của một tập mở trong một phủ mở là mở. Vì $\operatorname{St}(x, \mathcal{V}) \subseteq \operatorname{St}(V, \mathcal{V})$ với mỗi $V \ni x$, một phủ mịn hơn hình sao là một phủ mịn hơn trọng tâm.

::: figure fig:pcpt-stars {fig=g27-pcpt-stars width=0.85}
Một phủ của một phần mặt phẳng bởi các đĩa. Điểm $x$ nằm trong ba đĩa, và sao $\operatorname{St}(x, \mathcal{V})$ của nó là hợp của ba đĩa đó, được tô màu. Sao của một đĩa $V$ là hợp của các đĩa giao $V$, được vẽ đường viền.
:::

::: example ex:pcpt-star-line (Một phủ mịn hơn hình sao trên đường thẳng)
Cho $\mathcal{U}$ là phủ của $\mathbb{R}$ bởi các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$, và $\mathcal{V}$ là phủ bởi các khoảng $(j/4, j/4 + 1/2)$ với $j \in \mathbb{Z}$. Các tập của $\mathcal{V}$ giao $V = (a, a + 1/2)$ là các khoảng có đầu mút trái $b \in (a - 1/2, a + 1/2)$, nên $b$ chạy từ $a - 1/4$ đến $a + 1/4$ với bước $1/4$. Hợp của chúng là
$$ \operatorname{St}(V, \mathcal{V}) = (a - 1/4, a + 3/4) , $$
một khoảng có độ dài $1$. Đoạn $[a - 1/4, a + 3/4]$ chứa một số nguyên $n$, và khi đó $(a - 1/4, a + 3/4) \subseteq (n - 1, n + 1)$. Vậy $\mathcal{V}$ là một phủ mịn hơn hình sao của $\mathcal{U}$. Phủ bởi các khoảng $(j/2, j/2 + 1)$ thì không phải: sao của $(0, 1)$ là $(-1/2, 3/2)$, có độ dài $2$, và nó không nằm trong tập nào của $\mathcal{U}$.
:::

Hai bước trọng tâm tạo thành một bước hình sao.

::: lemma lem:pcpt-bary-star (Hai phủ mịn hơn trọng tâm) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Nếu $\mathcal{W}$ là một phủ mịn hơn trọng tâm của $\mathcal{V}$ và $\mathcal{V}$ là một phủ mịn hơn trọng tâm của $\mathcal{U}$, thì $\mathcal{W}$ là một phủ mịn hơn hình sao của $\mathcal{U}$.
:::

::: proof
Cho $W_0 \in \mathcal{W}$ khác rỗng, và cố định $y \in W_0$. Cho $W \in \mathcal{W}$ giao $W_0$, và chọn $z \in W \cap W_0$. Cả $W$ và $W_0$ đều chứa $z$, nên $W \cup W_0 \subseteq \operatorname{St}(z, \mathcal{W})$, và sao này nằm trong một tập $V \in \mathcal{V}$ nào đó. Tập $V$ này chứa $y$, nên $W \subseteq V \subseteq \operatorname{St}(y, \mathcal{V})$. Do đó $\operatorname{St}(W_0, \mathcal{W}) \subseteq \operatorname{St}(y, \mathcal{V})$, và tập này nằm trong một tập của $\mathcal{U}$.
:::

## Định lý Stone về phủ mịn hơn hình sao

Với @def:metz-paracompact, một không gian compact là paracompact. Một tập vô hạn với tôpô đối hữu hạn là compact và $T_1$, nhưng không Hausdorff. Một không gian $T_1$ trong đó mỗi phủ mở có một phủ mịn hơn hình sao mở thì Hausdorff, như chứng minh dưới đây cho thấy. Vậy định lý phải nêu tính Hausdorff trong điều kiện 1.

::: theorem thm:pcpt-stone-star (Định lý Stone về phủ mịn hơn hình sao) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $X$ là một không gian $T_1$. Các điều kiện sau là tương đương.

1. $X$ paracompact và Hausdorff.
2. Mỗi phủ mở của $X$ có một phủ mịn hơn trọng tâm mở.
3. Mỗi phủ mở của $X$ có một phủ mịn hơn hình sao mở.
:::

::: proof
*(1) ⇒ (2).* Theo @thm:metz-paracompact-normal, không gian $X$ chuẩn tắc. Cho $\mathcal{U}$ là một phủ mở, và cho $(V_s)_{s \in S}$ là một phủ mịn hơn mở hữu hạn địa phương. Phủ này hữu hạn điểm, nên @prop:pcpt-shrinking cho một phủ co mở, và bao đóng $F_s$ của các tập của phủ co này là các tập đóng thỏa $F_s \subseteq V_s$ và phủ $X$. Họ $(F_s)$ hữu hạn địa phương. Với $x \in X$, đặt
$$ W_x = \bigcap_{s : x \in F_s} V_s \ \setminus \bigcup_{s : x \notin F_s} F_s . $$
Giao này là một giao hữu hạn, lấy trên một tập chỉ số khác rỗng. Hợp là đóng theo @lem:metz-closure-union. Vậy $W_x$ mở, và $x \in W_x$.

Ta chỉ ra rằng $\{ W_x \}$ là một phủ mịn hơn trọng tâm của $\mathcal{U}$. Cho $y \in X$, và chọn $s$ với $y \in F_s$. Nếu $y \in W_x$ thì $y$ không nằm trong $F_t$ nào với $x \notin F_t$. Vì $y \in F_s$, điều này cho $x \in F_s$, và do đó $W_x \subseteq V_s$. Vậy $\operatorname{St}(y, \{ W_x \}) \subseteq V_s$, và $V_s$ nằm trong một tập của $\mathcal{U}$.

*(2) ⇒ (3).* Áp dụng (2) hai lần và dùng @lem:pcpt-bary-star.

*(3) ⇒ (1).* Trước hết, $X$ chuẩn tắc. Cho $A$ và $B$ là hai tập đóng rời nhau, và cho $\mathcal{W}$ là một phủ mịn hơn hình sao mở của phủ mở $\{ X \setminus A, X \setminus B \}$. Các tập mở $\operatorname{St}(A, \mathcal{W}) \supseteq A$ và $\operatorname{St}(B, \mathcal{W}) \supseteq B$ rời nhau. Nếu không, có $W_1 \in \mathcal{W}$ giao $A$ và $W_2$ giao $B$ sao cho $W_1$ giao $W_2$. Khi đó $\operatorname{St}(W_1, \mathcal{W}) \supseteq W_1 \cup W_2$ giao cả $A$ lẫn $B$, nên nó không nằm trong $X \setminus A$ và cũng không nằm trong $X \setminus B$. Các điểm là tập đóng, nên $X$ Hausdorff và chính quy.

Theo định lý Michael (@thm:pcpt-michael), bây giờ chỉ cần tìm một phủ mịn hơn mở σ-rời rạc của mỗi phủ mở $\mathcal{U}$. Ta đánh chỉ số phủ này thành $(U_\alpha)_{\alpha < \kappa}$ bằng các số thứ tự (@thm:cho-well-ordering). Theo (3), chọn các phủ mở $\mathcal{V}_1, \mathcal{V}_2, \dots$ sao cho $\mathcal{V}_1$ là một phủ mịn hơn hình sao của $\mathcal{U}$ và mỗi $\mathcal{V}_{n+1}$ là một phủ mịn hơn hình sao của $\mathcal{V}_n$. Viết $S_n(A) = \operatorname{St}(A, \mathcal{V}_n)$ và $S_n(x) = S_n(\{ x \})$. Ba sự kiện sau suy ra từ các định nghĩa:

1. $y \in S_n(x)$ khi và chỉ khi $x \in S_n(y)$.
2. $S_{n+1}(S_{n+1}(x)) \subseteq S_n(x)$. Vế trái là hợp của các sao $\operatorname{St}(W, \mathcal{V}_{n+1})$ trên các tập $W \ni x$ của $\mathcal{V}_{n+1}$. Mỗi sao như vậy nằm trong một tập của $\mathcal{V}_n$, và tập đó chứa $x$.
3. $S_{n+1}(x) \subseteq S_n(x)$, và $S_1(x)$ nằm trong một $U_\alpha$ nào đó.

Với $x \in X$, cho $\alpha(x)$ là $\alpha$ nhỏ nhất sao cho $S_m(x) \subseteq U_\alpha$ với một $m$ nào đó. Với $n \ge 1$ và $\alpha < \kappa$, đặt
$$ E_{\alpha, n} = \{ x : \alpha(x) = \alpha \text{ và } S_n(x) \subseteq U_\alpha \} , \qquad D_{\alpha, n} = \bigcup_{x \in E_{\alpha, n}} S_{n+3}(x) . $$
Mỗi $D_{\alpha, n}$ mở, và $D_{\alpha, n} \subseteq U_\alpha$ theo sự kiện 3. Mỗi $x$ nằm trong $E_{\alpha(x), n}$ với một $n$ nào đó, nên nằm trong $D_{\alpha(x), n}$. Vậy các tập $D_{\alpha, n}$ tạo thành một phủ mịn hơn mở của $\mathcal{U}$.

Cố định $n$. Ta chỉ ra rằng họ $(D_{\alpha, n})_{\alpha}$ rời rạc: tập mở $S_{n+3}(z)$ quanh một điểm $z$ bất kỳ giao $D_{\alpha, n}$ với nhiều nhất một $\alpha$. Giả sử nó giao $S_{n+3}(x)$ và $S_{n+3}(y)$ với $x \in E_{\alpha, n}$, $y \in E_{\beta, n}$ và $\alpha < \beta$. Theo các sự kiện 1 và 2, $x$ và $y$ nằm trong $S_{n+3}(S_{n+3}(z)) \subseteq S_{n+2}(z)$. Khi đó $z \in S_{n+2}(x)$, và $y \in S_{n+2}(S_{n+2}(x)) \subseteq S_{n+1}(x)$. Mỗi tập của $\mathcal{V}_{n+1}$ chứa $y$ đều giao $S_{n+1}(x)$, nên
$$ S_{n+1}(y) \subseteq S_{n+1}(S_{n+1}(x)) \subseteq S_n(x) \subseteq U_\alpha . $$
Điều này cho $\alpha(y) \le \alpha < \beta$, một mâu thuẫn. Vậy phủ mịn hơn là σ-rời rạc, và $X$ paracompact.
:::

::: corollary cor:pcpt-sigma-discrete (Phủ mịn hơn σ-rời rạc) {lean="none: Mathlib has no σ-discrete families; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Mỗi phủ mở của một không gian Hausdorff paracompact có một phủ mịn hơn mở σ-rời rạc.
:::

::: proof
Theo (1) ⇒ (3) của @thm:pcpt-stone-star, mỗi phủ mở của không gian này có một phủ mịn hơn hình sao mở. Từ các phủ mịn hơn đó, chứng minh của (3) ⇒ (1) dựng một phủ mịn hơn mở σ-rời rạc của phủ đã cho.
:::

::: check chk:pcpt-stars
1. Hãy tính $\operatorname{St}(0, \mathcal{V})$ với phủ $\mathcal{V}$ của @ex:pcpt-star-line.
2. Chỉ ra rằng tôpô đối hữu hạn trên $\mathbb{N}$ có một phủ mở không có phủ mịn hơn hình sao mở nào.
3. Trong chứng minh của (1) ⇒ (2), vì sao tập chỉ số của giao trong $W_x$ khác rỗng?
:::
