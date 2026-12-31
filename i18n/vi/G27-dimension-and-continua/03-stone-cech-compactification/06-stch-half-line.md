---
title: "Phần dư của nửa đường thẳng"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/06-stch-half-line.md
source_hash: "9f6a6b6b"
translator: agent
reviewed_by: ""
---

Phần dư của $\beta \mathbb{N}$ vỡ ra thành các mảnh vừa mở vừa đóng. Phần dư của nửa đường thẳng $[0, \infty)$ thì liên thông, và nó là một không gian compact liên thông lớn mà không mêtric nào mô tả được.

Trong mục này, $H = [0, \infty)$ và $H^* = \beta H \setminus H$. Một continuum Hausdorff là một không gian Hausdorff compact liên thông khác rỗng.

::: lemma lem:stch-nested (Các continuum lồng nhau) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $C_1 \supseteq C_2 \supseteq \dots$ là các tập con compact, liên thông, khác rỗng của một không gian Hausdorff. Khi đó $K = \bigcap_n C_n$ compact, liên thông và khác rỗng.
:::

::: proof
Tập $K$ đóng trong không gian compact $C_1$, nên nó compact, và theo @thm:tcpt-fip, nó khác rỗng. Giả sử $K = A \cup B$ với $A, B$ rời nhau, đóng và khác rỗng. Không gian $C_1$ chuẩn tắc (@thm:sax-compact-normal), nên có các tập mở rời nhau $U \supseteq A$ và $V \supseteq B$ của $C_1$. Các tập compact $C_n \setminus (U \cup V)$ giảm dần và có giao rỗng, nên theo @thm:tcpt-fip, có một $C_m$ nằm trong $U \cup V$. Khi đó $C_m \cap U$ và $C_m \cap V$ là hai tập mở rời nhau của $C_m$ phủ $C_m$, và chúng chứa $A$ và $B$. Điều này sai, vì $C_m$ liên thông.
:::

::: proposition prop:stch-half-line (Phần dư của nửa đường thẳng) {lean="none: Mathlib has StoneCech and IsConnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. $H^*$ là một continuum Hausdorff, và $H^* = \bigcap_{n \ge 1} \overline{[n, \infty)}$.
2. $H^*$ chứa một không gian con đóng đồng phôi với $\mathbb{N}^*$.
3. $\lvert H^* \rvert = 2^{\mathfrak{c}}$, và $H^*$ không khả mêtric.
:::

::: proof
1. Theo @prop:stch-order, phần 3, $H$ mở trong $\beta H$, nên $H^*$ compact. Nó khác rỗng, vì $H$ không compact. Vì $\beta H = [0, n] \cup \overline{[n, \infty)}$ nên $H^* \subseteq \overline{[n, \infty)}$. Một điểm $t \in H$ nằm trong tập mở $[0, n)$ của $\beta H$ khi $n > t$, và tập này không giao $[n, \infty)$. Vậy $H^* = \bigcap_n \overline{[n, \infty)}$. Mỗi tập $\overline{[n, \infty)}$ compact, và liên thông theo @thm:tcon-closure, nên ta áp dụng được @lem:stch-nested (@fig:stch-half-line).

2. Tập $\mathbb{N}$ đóng trong không gian chuẩn tắc $H$. Theo @cor:stch-closure-beta, $\overline{\mathbb{N}}$ là một compact hóa Stone-Čech của $\mathbb{N}$. Vì $\overline{\mathbb{N}} \cap H = \mathbb{N}$ nên phần dư của nó là $\overline{\mathbb{N}} \cap H^*$, một tập đóng của $H^*$. Phép đồng phôi của @thm:tych-stone-cech lên mô hình của @thm:tych-beta-n giữ nguyên mỗi điểm của $\mathbb{N}$, nên nó ánh xạ phần dư này lên $\mathbb{N}^*$.

3. Theo phần 2 và @thm:stch-beta-n-size, $\lvert H^* \rvert \ge 2^{\mathfrak{c}}$. Theo @thm:stch-z-construction, một điểm của $\beta H$ là một họ các tập đóng của $H$, và $H$ có $\mathfrak{c}$ tập đóng, vì mỗi tập mở là một hợp của các khoảng có đầu mút hữu tỉ. Vậy $\lvert \beta H \rvert \le 2^{\mathfrak{c}}$. Giả sử $H^*$, và do đó $\mathbb{N}^*$, có một mêtric $d$. Cho $p \in \mathbb{N}^*$. Điểm này không cô lập (@thm:stch-beta-n-size), nên có các điểm $x_k \in \mathbb{N}^* \setminus \{ p \}$ với $d(x_k, p) < 1/k$. Khi đó $x_k \to p$ và dãy này không hằng kể từ một chỉ số nào, trái với @prop:stch-no-sequences.
:::

::: figure fig:stch-half-line {fig=g27-stch-half-line width=0.9}
Các tập của @prop:stch-half-line, phần 1: nửa đường thẳng $H$ và, ở đầu bên phải của nó, phần dư $H^*$. Các khung lồng nhau là bao đóng của $[1, \infty)$, $[2, \infty)$ và $[3, \infty)$ trong $\beta H$. Mỗi bao đóng liên thông, và giao của chúng là $H^*$.
:::

Một continuum là không phân tích được khi nó không phải là hợp của hai continuum con thực sự. Bellamy đã chứng minh rằng $H^*$ không phân tích được [@bellamy1971]; ta không chứng minh điều này. Chương về các continuum không phân tích được, ở phần sau của cuốn sách này, cho các ví dụ là không gian mêtric, chẳng hạn quai xô [buckethandle].

::: check chk:stch-half-line
1. Chỉ ra rằng $\mathbb{N}^*$ không liên thông. Hãy dùng các tập $\hat{A}$ với $A$ là tập các số chẵn và tập các số lẻ.
2. Trong chứng minh của phần 1, vì sao $[0, n)$ mở trong $\beta H$?
3. Chỉ ra rằng phần dư của compact hóa Stone-Čech của $[0, 1)$ là một continuum Hausdorff.
:::
