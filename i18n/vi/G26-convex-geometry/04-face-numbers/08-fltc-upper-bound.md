---
title: "Định lý chặn trên"
source: content/G26-convex-geometry/04-face-numbers/08-fltc-upper-bound.md
source_hash: "5e981e24"
translator: agent
reviewed_by: ""
---

## Các mặt tối đa của một đa diện đơn

Hình lập phương có $h = (1, 3, 3, 1)$, và mỗi mặt tối đa trong $6$ mặt tối đa của nó là một hình vuông với $h = (1, 2, 1)$. Cộng các h-vectơ của các mặt tối đa lại, ta được các tổng $6$, $12$ và $6$. Các tổng này là $1 \cdot 3 + 3 \cdot 1$, $2 \cdot 3 + 2 \cdot 3$ và $3 \cdot 1 + 1 \cdot 3$, tức là $(k + 1) h_{k+1} + (d - k) h_k$ với $k = 0, 1, 2$. Bổ đề sau chứng minh quy tắc này cho mọi đa diện đơn, và nó cho một cận trên của h-vectơ.

Trong mục này, $P \subseteq \mathbb{R}^d$ là một đa diện đơn có số chiều $d \ge 2$ với $n$ mặt tối đa $F_j$ và một hàng $\langle a_j, x \rangle \le b_j$ cho mỗi mặt. Mỗi mặt tối đa $F$ là đa diện đơn: theo @lem:fltc-simple-vertex, phần 2, các mặt có số chiều $d - 2$ nằm trong $F$ tại một đỉnh $v$ là các tập $P_{\{j, j'\}}$ với $F = P_{\{j\}}$ và $j' \in I(v)$, $j' \ne j$, và có $d - 1$ tập như vậy. Một hàm tuyến tính tổng quát đối với $P$ cũng tổng quát đối với $F$, vì các cạnh của $F$ là các cạnh của $P$ (@lem:fltc-faces-of-face). Trong $\operatorname{aff} F$, hàm đó là một hàm afin, và một hằng số không làm thay đổi việc cạnh nào đi xuống.

::: lemma lem:fltc-facet-h (h-vectơ của các mặt tối đa) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện đơn có số chiều $d \ge 2$, và $0 \le k \le d - 1$.

1. Với mỗi mặt tối đa $F$, ta có $h_k(F) \le h_k(P)$.
2. Ta có $\sum_F h_k(F) = (k + 1) h_{k+1}(P) + (d - k) h_k(P)$, trong đó tổng lấy trên mọi mặt tối đa $F$.
:::

::: proof
Để chứng minh phần 2, cố định một hàm tuyến tính tổng quát $\ell$, và dùng nó cho $P$ và các mặt tối đa của $P$ (@thm:fltc-h-vector). Cho $v$ là một đỉnh với $\delta(v) = i$. Theo @lem:fltc-simple-vertex, $v$ nằm trong $d$ mặt tối đa $P_{\{j\}}$, $j \in I(v)$, và $P_{\{j\}}$ chứa mọi cạnh tại $v$ trừ $E_j$. Vậy trong $d - i$ mặt tối đa như vậy, $v$ có $i$ cạnh đi xuống, và trong $i$ mặt còn lại, nó có $i - 1$ cạnh đi xuống. Hãy đếm các cặp $(v, F)$ với $v \in F$ mà tại $v$ có $k$ cạnh của $F$ đi xuống. Các đỉnh có $\delta(v) = k + 1$ cho $(k + 1) h_{k+1}$ cặp, và các đỉnh có $\delta(v) = k$ cho $(d - k) h_k$ cặp.

Để chứng minh phần 1, cho $F = P_{\{1\}}$. Theo @lem:fltc-low-face, có một hàm tuyến tính tổng quát sao cho mỗi đỉnh của $F$ thấp hơn mỗi đỉnh nằm ngoài $F$. Tại một đỉnh $v$ của $F$, chỉ có một cạnh không nằm trong $F$, đó là cạnh $E_1$, và cạnh này đi tới một đỉnh nằm ngoài $F$, nên nó đi lên. Vậy số cạnh đi xuống tại $v$ trong $P$ bằng số cạnh đi xuống tại $v$ trong $F$. Do đó $h_k(F)$ đếm một phần của các đỉnh mà $h_k(P)$ đếm.
:::

Có $n$ mặt tối đa, nên phần 1 và phần 2 cho $(k + 1) h_{k+1} + (d - k) h_k \le n h_k$, tức là
$$ h_{k+1}(P) \le \frac{n - d + k}{k + 1} \, h_k(P), \qquad 0 \le k \le d - 1. $$
Với $h_0 = 1$, quy nạp theo $k$ cho $h_k(P) \le \binom{n - d - 1 + k}{k}$, vì $\binom{n - d + k}{k + 1} = \frac{n - d + k}{k + 1} \binom{n - d - 1 + k}{k}$. Với đa diện cực của $C(7, 4)$, có $n = 7$ mặt tối đa, các cận là $h_1 \le 3$ và $h_2 \le 6$, và $h = (1, 3, 6, 3, 1)$ đạt cả hai cận.

## Kéo một đỉnh ra

Một đa diện lồi bất kỳ không nhất thiết là đa diện đơn hình. Bổ đề sau dịch chuyển từng đỉnh một của nó và được một đa diện đơn hình có cùng số đỉnh và có số mặt ở mỗi số chiều không ít hơn. Cho $P \subseteq \mathbb{R}^d$ là một đa diện lồi có số chiều $d \ge 1$ với $0 \in \operatorname{int} P$ và một hàng $\langle a_j, x \rangle \le 1$ cho mỗi mặt tối đa $F_j$. Cho $v$ là một đỉnh. Với $F_j \not\ni v$ ta có $\langle a_j, v \rangle < 1$, nên có một $\varepsilon > 0$ với $(1 + \varepsilon) \langle a_j, v \rangle < 1$ với mọi $j$ như vậy. Đặt $v' = (1 + \varepsilon) v$ và $P' = \operatorname{conv}(P \cup \{v'\})$. Ta nói rằng $P'$ có được từ $P$ bằng cách *kéo* $v$ ra. Một đỉnh $u$ của một đa diện lồi $R$ có tính chất $\Pi(u)$ nếu mỗi mặt thực sự của $R$ chứa $u$ có dạng $\operatorname{conv}(H \cup \{u\})$ với $H$ là một mặt của $R$ và $u \notin \operatorname{aff} H$.

::: lemma lem:fltc-pulling (Kéo một đỉnh ra) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P'$ có được từ $P$ bằng cách kéo đỉnh $v$ ra như trên.

1. Các mặt của $P'$ là các mặt của $P$ không chứa $v$, điểm $\{v'\}$, $P'$, và các tập $\operatorname{conv}(H \cup \{v'\})$ sau đây. Ở đây $H \not\ni v$ là một mặt khác rỗng của $P$ mà $H$ và $v$ cùng nằm trong một mặt thực sự của $P$. Tập $\operatorname{conv}(H \cup \{v'\})$ có số chiều $\dim H + 1$.
2. Ta có $f_0(P') = f_0(P)$ và $f_k(P') \ge f_k(P)$ với mọi $k$.
3. Tính chất $\Pi(v')$ đúng trong $P'$. Nếu $u \ne v$ là một đỉnh của $P$ có $\Pi(u)$ trong $P$, thì $\Pi(u)$ đúng trong $P'$.
:::

::: proof
Kế hoạch:

1. Tìm $F(P', w)$ từ $h_P(w)$ và $\langle v', w \rangle$, như với @lem:fltc-stacking.
2. Ánh xạ một đối một các mặt của $P$ vào các mặt của $P'$ có cùng số chiều.
3. Kiểm tra $\Pi$ trên danh sách của phần 1.

Như trong chứng minh của @lem:fltc-stacking, $F(P', w)$ là $F(P, w)$, $\{v'\}$ hoặc $\operatorname{conv}(F(P, w) \cup \{v'\})$ khi $h_P(w)$ lần lượt lớn hơn, nhỏ hơn hoặc bằng $\langle v', w \rangle$, và $F(P', 0) = P'$. Cho $w \ne 0$ và $H = F(P, w)$.

Trong trường hợp thứ nhất, $v \notin H$. Thật vậy, $v$ nằm trên đoạn mở từ $0$ tới $v'$, nên một mặt của $P'$ chứa $v$ thì chứa $v' \notin P$, như với $y$ trong chứng minh của @lem:fltc-stacking. Trong trường hợp thứ ba, đặt $c = h_P(w) = \langle v', w \rangle > 0$. Khi đó $\langle w, v \rangle = c/(1 + \varepsilon) < c$, nên $v \notin H$. Lấy $x \in \operatorname{relint} H$, để có $I(x) = I(H)$ (@prop:pltp-faces, phần 2). Theo @lem:pltp-normal-cone, $w = \sum_{j \in I(H)} \mu_j a_j$ với các $\mu_j \ge 0$ không đồng thời bằng $0$. Khi đó $c = \langle w, x \rangle = \sum_j \mu_j$, và $\sum_j \mu_j (\langle a_j, v' \rangle - 1) = 0$. Một số hạng với $v \in F_j$ bằng $\mu_j \varepsilon$, và một số hạng với $v \notin F_j$ bằng $\mu_j ((1 + \varepsilon) \langle a_j, v \rangle - 1)$. Các số hạng với $\mu_j > 0$ khác $0$ và có tổng bằng $0$, nên một trong số chúng dương, và mặt tối đa $F_j \supseteq H$ của số hạng đó chứa $v$.

Ngược lại, cho $H \ne \varnothing$ là một mặt thực sự của $P$ với $v \notin H$, và $w = \sum_{j \in I(H)} \mu_j a_j$ với mọi $\mu_j > 0$. Khi đó $F(P, w) = H$ và $h_P(w) = \sum_j \mu_j$, như trong chứng minh của @lem:fltc-stacking, và
$$ h_P(w) - \langle v', w \rangle = \sum_{j \in I(H), \, v \notin F_j} \mu_j \bigl(1 - (1 + \varepsilon) \langle a_j, v \rangle\bigr) - \varepsilon \sum_{j \in I(H), \, v \in F_j} \mu_j . $$
Tổng thứ nhất có ít nhất một số hạng, vì $v \notin H = P_{I(H)}$. Các $\mu_j$ nhỏ trong tổng thứ hai cho trường hợp thứ nhất. Nếu $H$ và $v$ cùng nằm trong một mặt thực sự, thì theo @thm:pltp-facets, phần 3, có một mặt tối đa $F_j$ chứa cả hai, và tổng thứ hai có ít nhất một số hạng. Khi đó một cách chọn các $\mu_j$ này cho trường hợp thứ ba. Với $w = \sum_{j \in I(v)} a_j$, ta được trường hợp thứ hai. Cuối cùng $v' \notin \operatorname{aff} H$, vì $\langle a_j, v' \rangle < 1$ với một $j \in I(H)$ có $v \notin F_j$. Điều này chứng minh phần 1.

Để chứng minh phần 2, chú ý rằng các đỉnh của $P'$ là $v'$ và các đỉnh của $P$ khác $v$. Ta cho mỗi mặt $G \not\ni v$ ứng với $G$, cho $\{v\}$ ứng với $\{v'\}$, và cho $P$ ứng với $P'$. Cho $G \ni v$ là một mặt thực sự có số chiều $k \ge 1$. Có một mặt tối đa $H$ của $G$ không chứa $v$. Thật vậy, nếu mọi mặt tối đa của $G$ đều chứa $v$, thì @thm:pltp-facets, phần 1, áp dụng cho $G$, cho thấy $v + t(x - v) \in G$ với mọi $x \in G$ và $t \ge 1$, và $G$ không bị chặn, vì nó có một điểm $x \ne v$. Ta cho $G$ ứng với $\operatorname{conv}(H \cup \{v'\})$, có số chiều $k$. Mặt $H$ là bao lồi của các đỉnh của hình chóp này khác $v'$. Mỗi mặt $G'$ của $P$ chứa $H$ và $v$ thì chứa $G$: thật vậy, $G \cap G'$ là một mặt của $G$ (@lem:fltc-faces-of-face) chứa $H$ và chứa $v \notin H$. Theo @prop:pltp-faces, phần 3, $H$ có số chiều nhỏ hơn số chiều của mặt này, và khi đó mặt này không phải là mặt thực sự của $G$, nên nó bằng $G$. Vậy $G$ là mặt nhỏ nhất chứa $H$ và $v$, và ánh xạ này là đơn ánh.

Để chứng minh phần 3, ta thấy $\Pi(v')$ đúng theo phần 1, với $H = \varnothing$ cho $\{v'\}$. Cho $u \ne v$ có $\Pi(u)$ trong $P$, và cho $G'$ là một mặt thực sự của $P'$ với $u \in G'$. Nếu $G'$ là một mặt của $P$, thì $G' = \operatorname{conv}(H_1 \cup \{u\})$ như trong $P$, với $v \notin H_1 \subseteq G'$, và $H_1$ là một mặt của $P'$. Nếu không, $G' = \operatorname{conv}(H \cup \{v'\})$, và $u \in H$ vì $u \ne v'$ là một đỉnh của $G'$. Khi đó $H = \operatorname{conv}(H_1 \cup \{u\})$ với $u \notin \operatorname{aff} H_1$, và $G' = \operatorname{conv}(H_2 \cup \{u\})$ với $H_2 = \operatorname{conv}(H_1 \cup \{v'\})$, hoặc $H_2 = \{v'\}$ nếu $H_1 = \varnothing$. Theo phần 1, $H_2$ là một mặt của $P'$. Số chiều của nó là $\dim G' - 1$, nên $u \notin \operatorname{aff} H_2$.
:::

Hãy kéo mỗi đỉnh của $P$ ra một lần. Mỗi đa diện lồi mới chứa $P$, nên $0$ vẫn nằm bên trong. Cuối cùng mỗi đỉnh $u$ có tính chất $\Pi(u)$. Khi đó mỗi mặt thực sự $G$ là một đơn hình, bằng quy nạp theo $\dim G$: $G = \operatorname{conv}(H \cup \{u\})$ với một đỉnh $u$ của $G$, trong đó $H$ là một đơn hình và $u \notin \operatorname{aff} H$. Với hình lập phương, cách này cho $(8, 12, 6) \to (8, 18, 12)$, và với hình lập phương $4$ chiều nó cho $(16, 32, 24, 8) \to (16, 64, 96, 48)$.

## Định lý

Để phát biểu **định lý chặn trên**, đặt $e = \lfloor d/2 \rfloor$. Cho $n \ge d + 1$, và đặt $H_i = \binom{n - d - 1 + i}{i}$ khi $i \le e$, còn $H_i = H_{d-i} = \binom{n - i - 1}{d - i}$ khi $i > e$.

::: theorem thm:fltc-upper-bound (Định lý chặn trên) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 2$ với $n$ đỉnh. Khi đó $f_k(P) \le f_k(C(n, d))$ với $0 \le k \le d - 1$, và
$$ f_{j-1}(C(n, d)) = \sum_{i=0}^{j} \binom{d - i}{j - i} H_i, \qquad 1 \le j \le d. $$
:::

::: proof
Kế hoạch:

1. Đưa về một đa diện đơn hình $Q$ có $n$ đỉnh bằng cách kéo các đỉnh ra.
2. Chặn $h_i(Q)$ bởi $H_i$ nhờ @lem:fltc-facet-h và tính đối xứng.
3. Chứng minh rằng $h_i(C(n, d)) = H_i$.

Tịnh tiến $P$ sao cho $0 \in \operatorname{int} P$, và kéo mọi đỉnh của nó ra. Theo @lem:fltc-pulling, cách này cho một đa diện đơn hình $Q$ có $n$ đỉnh và $f_k(P) \le f_k(Q)$. Đa diện cực $Q^\circ$ là đa diện đơn có $n$ mặt tối đa (@prop:pltp-simple-simplicial), và $h(Q) = h(Q^\circ)$. Vậy $h_i(Q) \le \binom{n - d - 1 + i}{i}$ với mọi $i$. Với $i > e$, dùng $h_i = h_{d-i}$ (@thm:fltc-dehn-sommerville) và cận cho $d - i \le e$. Vậy $h_i(Q) \le H_i$ với mọi $i$. Theo @sec:fltc-h-vector, $f_{j-1}(Q) = \sum_{i \le j} \binom{d - i}{j - i} h_i(Q)$, và các hệ số không âm. Vậy $f_{j-1}(Q) \le \sum_{i \le j} \binom{d - i}{j - i} H_i$.

Đa diện $C(n, d)$ là đa diện đơn hình (@thm:fltc-gale), nên chỉ còn phải chứng minh $h_i(C(n, d)) = H_i$ với $i \le e$; tính đối xứng cho phần còn lại. Trong công thức của @sec:fltc-h-vector, ta có
$$ \sum_{i=0}^{d} h_i x^i = \sum_{j=0}^{d} f_{j-1} x^j (1 - x)^{d - j}, $$
sau khi thay $x$ bởi $1/x$ và nhân hai vế với $x^d$. Viết $A \equiv B$ nếu hai đa thức $A$ và $B$ có cùng các hệ số của $x^0, \dots, x^e$. Theo @prop:fltc-neighborly, $f_{j-1} = \binom{n}{j}$ với $j \le e$, và các số hạng với $j > e$ đều $\equiv 0$. Vậy với $m = n - d \ge 1$ và @thm:binomial-theorem,
$$ (1 - x)^m \sum_i h_i x^i \equiv \sum_{j \le e} \binom{n}{j} x^j (1 - x)^{n - j} \equiv \sum_{j=0}^{n} \binom{n}{j} x^j (1 - x)^{n - j} = 1 . $$
Đặt $T_m = \sum_{i \le e} \binom{m - 1 + i}{i} x^i$. Khi đó $(1 - x) T_1 \equiv 1$, và theo quy tắc Pascal (@def:binomial-coefficient), $(1 - x) T_{m+1} \equiv T_m$. Vậy bằng quy nạp theo $m$, ta có $(1 - x)^m T_m \equiv 1$. Nếu $(1 - x)^m D \equiv 0$ và $D \not\equiv 0$, thì hệ số thấp nhất của $D$ dưới $x^{e+1}$ vẫn còn lại trong tích, điều này sai. Vậy $\sum_i h_i x^i \equiv T_m$, tức là $h_i = \binom{n - d - 1 + i}{i} = H_i$ với $i \le e$.
:::

Với $C(8, 4)$, ta được $H = (1, 4, 10, 4, 1)$, $f_3 = 20$ và $f_2 = 4 + 3 \cdot 4 + 2 \cdot 10 + 4 = 40$. Với $j = d$, công thức cho số các mặt tối đa $\sum_i H_i$.

## g-định lý

Đặt $g_0 = 1$ và $g_i = h_i - h_{i-1}$ với $1 \le i \le e$. Với các số nguyên $k, m \ge 1$, có đúng một cách viết $m = \binom{a_k}{k} + \binom{a_{k-1}}{k-1} + \dots + \binom{a_i}{i}$ với $a_k > a_{k-1} > \dots > a_i \ge i \ge 1$. Đặt $\partial^k(m) = \binom{a_k - 1}{k - 1} + \dots + \binom{a_i - 1}{i - 1}$ và $\partial^k(0) = 0$. Một dãy $(m_0, m_1, \dots)$ các số nguyên không âm là một *dãy M* (M-sequence) nếu $m_0 = 1$ và $\partial^k(m_k) \le m_{k-1}$ với mọi $k \ge 2$. Với $C(7, 4)$, ta có $g = (1, 2, 3)$, và $3 = \binom{3}{2}$ cho $\partial^2(3) = \binom{2}{1} = 2 \le g_1$.

::: theorem thm:fltc-g-theorem (g-định lý) {lean="none: định lý này được phát biểu ở đây mà không chứng minh"}
Một vectơ $h = (h_0, \dots, h_d)$ gồm các số nguyên không âm là h-vectơ của một đa diện đơn hình có số chiều $d$ khi và chỉ khi $h_i = h_{d-i}$ với mọi $i$ và dãy $(g_0, \dots, g_e)$, nối tiếp bởi các số không, là một dãy M.
:::

Ta không chứng minh **g-định lý** ở đây. Đó là Định lý 17.3.7 trong [@billerabjorner2017], với các định nghĩa nằm trong các bảng thuật ngữ của Mục 17.1 và Mục 17.2 ở đó. Nguồn này nói rằng McMullen đã nêu nó thành giả thuyết, và Billera cùng Lee, và Stanley, đã chứng minh nó. Nguồn này cũng nói rằng vào năm 2017 người ta chưa biết điều kiện về $g$ có đúng cho mọi mặt cầu được tam giác phân hay không. Bản thảo [@adiprasito2018] của Adiprasito, từ năm 2018, tuyên bố một mô tả đầy đủ về số các mặt của các mặt cầu đồng điều hữu tỉ đơn hình, và do đó tuyên bố g-định lý cho chúng. Chúng tôi đã mở phiên bản 4 của bản thảo này, ngày 2 tháng 7 năm 2019. Bản thảo [@papadakispetrotou2020] của Papadakis và Petrotou, từ năm 2020, chứng minh một tính chất của các vành mặt (face ring) của mọi mặt cầu đơn hình trên các trường có đặc số $2$. Từ tính chất đó, họ có một chứng minh thứ hai của điều kiện về $g$ cho các mặt cầu đơn hình. Chúng tôi đã mở phiên bản 1 của bản thảo này, ngày 17 tháng 12 năm 2020.

::: check chk:fltc-upper-bound

1. Một đa diện đơn có số chiều $4$ có $8$ mặt tối đa. @lem:fltc-facet-h cho gì về $h_1$ và $h_2$?
2. Số cạnh lớn nhất của một đa diện lồi có số chiều $4$ với $9$ đỉnh là bao nhiêu?
3. Tìm $g$ với $h = (1, 4, 10, 4, 1)$, và kiểm tra điều kiện với $k = 2$.
:::
