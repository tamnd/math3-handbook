---
title: "Bất biến Dehn"
source: content/G26-convex-geometry/12-valuations/03-vltn-dehn.md
source_hash: "59a19399"
translator: agent
reviewed_by: ""
---

Trong không gian, thể tích không quyết định được sự đồng dư cắt ghép. Dehn tìm ra một đại lượng thứ hai có tính cộng theo các mảnh của một cách cắt. Đại lượng này kết hợp độ dài của các cạnh với góc giữa các mặt, xét theo modulo các bội hữu tỉ của $\pi$.

## Góc tại các cạnh

Trong mục này, một khối đa diện là một đa diện lồi trong $\mathbb{R}^3$ có điểm trong. Mỗi cạnh $e$ của một khối đa diện $P$ có một độ dài $\ell(e)$ và một góc $\theta(e) \in (0, \pi)$, là góc bên trong $P$ giữa hai mặt tối đa tại $e$. Ta xem $\mathbb{R}$ là một không gian vectơ trên trường $\mathbb{Q}$, như trong @sec:other-fields.

Cho $V \subseteq \mathbb{R}$ là một không gian con trên $\mathbb{Q}$ có số chiều hữu hạn với $\pi \in V$, và cho $f: V \to \mathbb{Q}$ là một ánh xạ $\mathbb{Q}$-tuyến tính với $f(\pi) = 0$. Với một khối đa diện $P$ có mọi góc nằm trong $V$, **bất biến Dehn** là
$$ D_f(P) = \sum_{e} \ell(e) \, f(\theta(e)) , $$ {#eq:vltn-dehn}
trong đó tổng lấy trên các cạnh của $P$. Các phép dời hình, kể cả các phép đảo hướng, giữ nguyên độ dài và góc, nên $D_f(gP) = D_f(P)$.

Để so sánh $P$ với các mảnh của một cách cắt, tại mỗi điểm ta đo góc của $P$ quanh một đường thẳng. Gọi $d$ là một vectơ đơn vị, $D$ là hình tròn đơn vị trong $d^\perp$, và $Z = D + [-1, 1] d$ là một hình trụ có thể tích $2\pi$. Với một điểm $x$, đặt
$$ \alpha_P(x) = r^{-3} \operatorname{vol}\big( P \cap (x + rZ) \big) \quad \text{với các số đủ nhỏ } r > 0 . $$
Nếu $x \notin P$, thì $P$ không gặp một hình cầu quanh $x$, và $\alpha_P(x) = 0$. Cho $x \in P$. Theo @thm:pltp-facets, các bất đẳng thức của các mặt tối đa không chứa $x$ là bất đẳng thức ngặt tại $x$. Vì vậy gần $x$, tập $P$ trùng với $x + T$, trong đó $T$ là nón xác định bởi các bất đẳng thức của các mặt tối đa đi qua $x$. Vì $T$ là một nón, vế phải không phụ thuộc vào $r$ khi $r$ đủ nhỏ.

::: proposition prop:vltn-dehn-invariant (Bất biến Dehn có tính cộng) {lean="none: Mathlib không có bất biến Dehn"}
Cho $P_1, \dots, P_m$ là một cách cắt của một khối đa diện $P$, và cho $V$ chứa các góc của $P$ và của mọi $P_i$. Khi đó $D_f(P) = D_f(P_1) + \dots + D_f(P_m)$.
:::

::: proof
Biên của các mảnh có thể tích $0$, nên $\alpha_P(x) = \sum_i \alpha_{P_i}(x)$ với mỗi $x$ và mỗi hướng $d$.

Cố định một đường thẳng $L$ có hướng $d$, và một khối đa diện $Q$. Đánh dấu trên $L$ các đầu mút của các tập $L \cap F$ với mọi mặt $F$ của $Q$; có hữu hạn điểm như vậy. Gọi $s$ là một đoạn mở của $L$ nằm giữa hai điểm được đánh dấu liên tiếp. Nếu $s$ nằm trong $Q$, thì với mỗi $F$, đoạn $s$ nằm trong $F$ hoặc không gặp $F$, nên các mặt tối đa đi qua $x$ và nón $T$ là như nhau với mọi $x \in s$. Do đó $\alpha_Q$ không đổi trên $s$, với một giá trị $\alpha_Q(s)$. Gọi $F$ là mặt nhỏ nhất chứa $s$. Nếu $F$ là $Q$, thì $\alpha_Q(s) = 2\pi$. Nếu $F$ là một mặt tối đa, thì $T$ là một nửa không gian, và $\alpha_Q(s) = \pi$. Nếu $F$ là một cạnh, thì $F \subseteq L$, $T$ là một hình nêm có góc $\theta(F)$ quanh $L$, và $\alpha_Q(s) = \theta(F)$, vì hình nêm cắt $Z$ theo tích của một hình quạt của hình tròn với $[-1, 1]$. Nếu $s$ không gặp $Q$, thì $\alpha_Q(s) = 0$.

Ta có $f(0) = f(\pi) = f(2\pi) = 0$. Vì vậy tổng của $\ell(e) f(\theta(e))$ trên các cạnh của $Q$ nằm trên $L$ bằng $\sum_s |s| \, f(\alpha_Q(s))$, và điều này vẫn đúng khi ta đánh dấu thêm điểm. Đánh dấu trên $L$ các đầu mút như trên của $P$ và của mọi $P_i$. Vì $f$ là $\mathbb{Q}$-tuyến tính,
$$ \sum_s |s| \, f(\alpha_P(s)) = \sum_s |s| \, f\Big( \sum_i \alpha_{P_i}(s) \Big) = \sum_i \sum_s |s| \, f(\alpha_{P_i}(s)) . $$
Lấy tổng trên hữu hạn đường thẳng chứa một cạnh của $P$ hoặc của một $P_i$ nào đó. Mỗi cạnh nằm trên một trong các đường thẳng này, và khẳng định được chứng minh.
:::

Một tập đa diện ghép $A$ với một cách cắt $A_1, \dots, A_m$ nhận giá trị $D_f(A) = \sum_i D_f(A_i)$. Như trong chứng minh của @lem:vltn-transitive, hai cách cắt của $A$ có một cách cắt mịn chung, và theo @prop:vltn-dehn-invariant, cả hai tổng đều bằng tổng trên cách cắt mịn chung đó. Vậy $D_f(A)$ xác định tốt, và nếu $V$ chứa mọi góc xuất hiện thì $A \sim B$ kéo theo $D_f(A) = D_f(B)$.

## Định lý Dehn

Với một lăng trụ đứng có đáy là một đa giác lồi có $k$ đỉnh và có chiều cao $h$, các góc tại các cạnh thẳng đứng là các góc của đa giác, có tổng bằng $(k - 2)\pi$. Các góc còn lại bằng $\pi/2$. Vậy $D_f = h \, f((k - 2)\pi) + 2p \, f(\pi/2) = 0$, trong đó $p$ là chu vi của đa giác, vì $f(\pi/2) = f(\pi)/2 = 0$. Nói riêng, $D_f = 0$ với mỗi hộp.

::: lemma lem:vltn-arccos (Một góc vô tỉ) {lean="none: chứng minh là một phép tính ngắn với các số nguyên"}
Số $\arccos(1/3)/\pi$ là số vô tỉ.
:::

::: proof
Đặt $\theta = \arccos(1/3)$ và $a_k = 3^k \cos(k\theta)$. Khi đó $a_0 = a_1 = 1$, và đẳng thức $\cos((k + 1)\theta) + \cos((k - 1)\theta) = 2 \cos\theta \cos(k\theta)$ cho $a_{k+1} = 2a_k - 9a_{k-1}$. Vậy mọi $a_k$ là số nguyên và $a_k \equiv 2a_{k-1} \pmod 3$ với $k \ge 2$, nên $a_k \equiv 2^{k-1} \not\equiv 0 \pmod 3$ với $k \ge 1$. Nếu $\theta = p\pi/q$ với các số nguyên $p$ và $q \ge 1$, thì $\cos(q\theta) = \pm 1$ và $a_q = \pm 3^q \equiv 0 \pmod 3$, mâu thuẫn.
:::

Giá trị gần đúng là $\arccos(1/3)/\pi = 0.39183 \dots$. Hai mặt của một tứ diện đều tại một cạnh có các pháp tuyến ngoài với tích vô hướng $-1/3$, nên góc tại mỗi cạnh bằng $\arccos(1/3)$.

::: theorem thm:vltn-dehn (Định lý Dehn) {lean="none: Mathlib không có bất biến Dehn"}
Một tứ diện đều và một hình lập phương có cùng thể tích thì không đồng dư cắt ghép.
:::

::: proof
Giả sử chúng đồng dư cắt ghép, với các cách cắt cho trước. Đặt $\theta = \arccos(1/3)$ và gọi $V$ là không gian con trên $\mathbb{Q}$ sinh bởi $\pi$, $\theta$ và mọi góc của mọi mảnh. Theo @lem:vltn-arccos, $\pi$ và $\theta$ độc lập tuyến tính trên $\mathbb{Q}$. Theo @thm:basis-exists, ta mở rộng chúng thành một cơ sở của $V$, và ta định nghĩa $f$ bởi $f(\pi) = 0$, $f(\theta) = 1$ và $f = 0$ trên các vectơ còn lại của cơ sở. Một tứ diện đều có các cạnh dài $\ell$ có $D_f = 6\ell \ne 0$, còn hình lập phương có $D_f = 0$. Điều này mâu thuẫn với nhận xét sau @prop:vltn-dehn-invariant.
:::

Bát diện đều có góc $\pi - \theta$ tại mỗi cạnh trong $12$ cạnh của nó, nên với nó, $D_f = -12\ell f(\theta)$. Một tứ diện đều và một bát diện đều có cùng độ dài cạnh khớp được với nhau: các góc tại một cạnh chung có tổng bằng $\pi$.

::: example ex:vltn-hilbert-pair (Hai tứ diện cho Hilbert)
Đặt $T = \operatorname{conv}\{0, e_1, e_2, e_3\}$ và $O = \{x : 1 \ge x_1 \ge x_2 \ge x_3 \ge 0\} = \operatorname{conv}\{0, e_1, e_1 + e_2, e_1 + e_2 + e_3\}$, được vẽ trong @fig:vltn-tetrahedron. Cả hai có đáy là một tam giác vuông cân có hai cạnh góc vuông dài $1$ và có chiều cao $1$ trên đáy đó, nên chúng có đáy bằng nhau và chiều cao bằng nhau. Ba cạnh của $T$ tại $0$ có góc $\pi/2$. Ba cạnh còn lại có độ dài $\sqrt{2}$ và góc $\varphi = \arccos(1/\sqrt{3})$. Vì $\cos 2\varphi = -1/3$, ta có $2\varphi = \pi - \theta$ và $f(\varphi) = -f(\theta)/2$. Vậy $D_f(T) = -\frac{3\sqrt{2}}{2} f(\theta)$. Sáu góc của $O$ là $\pi/4$, $\pi/2$, $\pi/2$, $\pi/3$, $\pi/2$, $\pi/4$, đều là bội hữu tỉ của $\pi$, nên $D_f(O) = 0$. Phần `dehn` của chương trình tìm ra cùng các cạnh và các góc đó.

Với $f(\theta) = 1$ như trong chứng minh của @thm:vltn-dehn, $T$ và $O$ không đồng dư cắt ghép. Hilbert đòi hỏi nhiều hơn. Giả sử ta ghép thêm vào $T$ một số tứ diện $R_1, \dots, R_k$, và ghép thêm vào $O$ các bản sao đồng dư $R'_1, \dots, R'_k$, sao cho hai hợp là các tập đa diện ghép có cách cắt thành các mảnh này và đồng dư cắt ghép. Khi đó $D_f(T) + \sum D_f(R_i) = D_f(O) + \sum D_f(R'_i)$, và $D_f(R_i) = D_f(R'_i)$, nên $D_f(T) = D_f(O)$, điều này sai.
:::

::: figure fig:vltn-tetrahedron {fig=g26-vltn-tetrahedron width=0.9}
(a) Tứ diện $T$, với góc $\pi/2$ tại các cạnh đi qua $0$ và góc $\arccos(1/\sqrt{3})$ tại các cạnh còn lại. (b) Tứ diện $O$ gồm các điểm thỏa mãn $1 \ge x_1 \ge x_2 \ge x_3 \ge 0$, với các góc $\pi/4$, $\pi/3$ và $\pi/2$ của nó. Cả hai có cùng diện tích đáy $1/2$ và chiều cao $1$.
:::

Năm 1965, Sydler chứng minh rằng hai khối đa diện có cùng thể tích và cùng các bất biến Dehn, với mọi $f$, thì đồng dư cắt ghép [@sydler1965]. Jessen trình bày định lý này qua một đại số của các khối đa diện [@jessen1968]. Ta không chứng minh định lý này ở đây; @exr:vltn-sydler chứng minh một bước đầu tiên.

::: check chk:vltn-dehn

1. Tính $D_f$ của hộp $[0, 1] \times [0, 2] \times [0, 3]$ từ @eq:vltn-dehn.
2. Vì sao phải có $f(\pi) = 0$ thì @prop:vltn-dehn-invariant mới đúng? Hãy nghĩ đến một cách cắt hình lập phương bởi một mặt phẳng đi qua hai cạnh đối diện.
3. Chứng minh rằng $\arccos(-1/3) = \pi - \arccos(1/3)$, và tìm $D_f$ của một bát diện đều có các cạnh dài $2$.
:::
