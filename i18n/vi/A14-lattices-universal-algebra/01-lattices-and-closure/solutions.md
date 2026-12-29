---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/solutions.md
source_hash: "0f2da1e4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ltc-opening

1. Không gian con nhỏ nhất chứa cả hai đường thẳng là mặt phẳng $\mathbb{R}^2$, vì $(x, y) = (x, 0) + (0, y)$. Không gian con lớn nhất nằm trong cả hai đường thẳng là không gian không, vì hai đường thẳng chỉ gặp nhau tại $0$.
2. Các tập đóng là $\varnothing$, $\{3\}$, $\{1, 3\}$, $\{2, 3\}$ và $\{1, 2, 3\}$. Tập đóng nhỏ nhất chứa $1$ là $\{1, 3\}$. Tập đóng nhỏ nhất chứa $1$ và $2$ là $\{1, 2, 3\}$.
3. Phép liên hợp bởi $(1\,2\,3)$ giữ cố định $\{e\}$, $S_3$ và nhóm con $\langle (1\,2\,3) \rangle$, nhóm con này chứa $(1\,2\,3)$. Nó biến mỗi nhóm con cấp $2$ thành một nhóm con khác cùng cấp: nó biến $\langle (1\,2) \rangle$ thành $\langle (2\,3) \rangle$. Vậy các điểm bất động là $\{e\}$, $\langle (1\,2\,3) \rangle$ và $S_3$.
:::

::: answer chk:ltc-two-definitions

1. $10 \vee 12 = 60$ và $10 \wedge 12 = 2$. Khi đó $4 \vee 6 = 12$, và $12 \wedge 10 = 2$.
2. Với $a = b = 1$, $a + ab = 2 \ne 1$. Các luật giao hoán và các luật kết hợp đúng với $+$ và với $\cdot$. Cả hai luật hấp thu đều không đúng, vì cũng có $1 \cdot (1 + 1) = 2 \ne 1$.
3. Phép hội nối các khối cùng gặp một khối chung: kết quả là $\{1, 2\}\{3, 4\}$. Phép giao có các khối là các phần giao khác rỗng của các khối: kết quả là $\{1\}\{2, 3\}\{4\}$.
:::

::: answer chk:ltc-maps-ideals

1. Có ba ánh xạ: ánh xạ đồng nhất, ánh xạ hằng $0$ và ánh xạ hằng $1$. Ánh xạ đổi chỗ $0$ và $1$ không bảo toàn thứ tự. Cả ba ánh xạ đều là đồng cấu dàn: một ánh xạ hằng $c$ có $c = c \vee c = c \wedge c$.
2. $\mathord{\downarrow} 12 = \{1, 2, 3, 4, 6, 12\}$ và $\mathord{\uparrow} 12 = \{12, 60\}$.
3. Nếu $I \subseteq J$ thì $I \cup J = J$ là một iđêan. Các iđêan $\mathord{\downarrow} 4$ và $\mathord{\downarrow} 6$ có hợp là $\{1, 2, 3, 4, 6\}$, tập này chứa $4$ và $6$ nhưng không chứa $4 \vee 6 = 12$.
:::

::: answer chk:ltc-complete

1. Tập rỗng có hội là $0$. Một tập con hữu hạn khác rỗng của $\mathbb{N}$ có hội là phần tử lớn nhất của nó. Một tập vô hạn hoặc chứa $\infty$ không có cận trên nào khác $\infty$, nên hội của nó là $\infty$. Theo @prop:ltc-all-joins, xích này là một dàn đầy đủ. Với một tập vô hạn $S \subseteq \mathbb{N}$, $\bigvee S = \infty$.
2. Hội là $\gcd(4, 6, 10)\mathbb{Z} = 2\mathbb{Z}$, và giao là $4\mathbb{Z} \cap 6\mathbb{Z} \cap 10\mathbb{Z} = 60\mathbb{Z}$.
3. Hội là bao đóng của hợp, $\{1/n : n \ge 1\} \cup \{0\}$.
:::

::: answer chk:ltc-knaster-tarski

1. Các ánh xạ là $(f(0), f(1), f(2)) = (1, 1, 1)$, $(1, 1, 2)$ và $(1, 2, 2)$. Các tập $\{x : f(x) \le x\}$ của chúng là $\{1, 2\}$, $\{1, 2\}$ và $\{2\}$, nên các điểm bất động nhỏ nhất là $1$, $1$ và $2$. Phép lặp cho $0, 1, 1$ với hai ánh xạ đầu và $0, 1, 2, 2$ với ánh xạ thứ ba.
2. $\operatorname{Fix} f$ là tập các tập con chứa $1$. Nó là một dàn con, vì hợp và giao của hai tập chứa $1$ đều chứa $1$.
3. Một tập $X$ với $f(X) \subseteq X$ chứa $1$ và đóng đối với phép nhân đôi, nên nó chứa mỗi lũy thừa của $2$. Tập $P = \{1, 2, 4, 8, \dots\}$ có $f(P) = P$, nên nó là điểm bất động nhỏ nhất. Nếu $f(X) = X$ thì một số lẻ khác $1$ không nằm trong $X$, và một số chẵn $x \ne 0$ nằm trong $X$ khi và chỉ khi $x/2$ nằm trong tập đó. Vậy $X \setminus \{0\} = P$. Tập $P \cup \{0\}$ là một điểm bất động, vì $0 = 2 \cdot 0$, và nó là điểm bất động lớn nhất.
:::

::: answer chk:ltc-closure-operators

1. $A \subseteq A \cup \{1\}$; nếu $A \subseteq B$ thì $A \cup \{1\} \subseteq B \cup \{1\}$; và $(A \cup \{1\}) \cup \{1\} = A \cup \{1\}$. Các tập đóng là $\{1\}$, $\{1, 2\}$, $\{1, 3\}$ và $\{1, 2, 3\}$.
2. Họ thứ nhất không là hệ tập đóng: $\{1\} \cap \{2\} = \varnothing$ không thuộc họ. Họ thứ hai là một hệ tập đóng: nó chứa $\{1, 2, 3\}$, và giao của hai thành viên khác nhau là $\{1\}$ hoặc thành viên nhỏ hơn trong hai thành viên đó.
3. $\langle \{4\} \rangle \vee \langle \{6\} \rangle = 4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$. Hợp $4\mathbb{Z} \cup 6\mathbb{Z}$ không là nhóm con, vì $4 + 6 = 10$ không nằm trong nó.
:::

::: answer chk:ltc-algebraic

1. $\{0, 1, 2\}$ là hữu hạn, nên nó là compact. Tập các số chẵn là vô hạn, nên nó không là compact.
2. $12\mathbb{Z} \vee 18\mathbb{Z} = 6\mathbb{Z}$ và $12\mathbb{Z} \wedge 18\mathbb{Z} = 36\mathbb{Z}$.
3. Mỗi $n \in \mathbb{N}$ là compact. Cho $n \le \bigvee S$. Nếu $n = 0$, lấy $T = \varnothing$. Nếu $n > 0$ thì $S$ chứa một phần tử $s \ge n$, và $T = \{s\}$ thỏa mãn. Phần tử $\infty$ không là compact: nó là hội của $\mathbb{N}$, và mỗi tập con hữu hạn của $\mathbb{N}$ có hội hữu hạn. Dàn này là dàn đại số: $n = \bigvee \{n\}$, và $\infty = \bigvee \mathbb{N}$.
:::

::: answer chk:ltc-polarities

1. $A^{\to}$ là tập các $y$ khác mỗi phần tử của $A$, tức là phần bù $X \setminus A$. Tương tự, $B^{\gets} = X \setminus B$. Vậy $A^{\to\gets} = A$, và mỗi tập con là tập đóng. Ánh xạ $A \mapsto X \setminus A$ là song ánh của phần 5 của @thm:ltc-polarity.
2. Bội chung nhỏ nhất của $6$ và $10$ là $30$, nên bao đóng là tập các ước của $30$: $\{1, 2, 3, 5, 6, 10, 15, 30\}$.
3. $\varnothing^u = P$ và $P^l = \{0\}$, nên $\varnothing^{ul} = \{0\}$, và $\varnothing$ không là lát cắt. Các lát cắt là $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$, và $\operatorname{DM}(P)$ là một xích có ba phần tử, đẳng cấu với $P$. Điều này phù hợp với phần 5 của @prop:ltc-macneille, vì một xích hữu hạn là một dàn đầy đủ.
:::

::: answer chk:ltc-next

1. Xích là $\varnothing$, $\{a\}$, $\{a, b\}$, $\{a, b\}$. Điểm bất động nhỏ nhất là $\{a, b\}$, tức là các trạng thái mà một lần chạy từ $a$ có thể đạt tới.
2. $G(X)$ là tập các trạng thái có một bước vào $X$. Bắt đầu từ $S$: $G(S) = \{a, b, c\}$, vì $d$ không có bước nào. Khi đó $G(\{a, b, c\}) = \{a, b\}$, vì bước duy nhất từ $c$ đi tới $d$. Tiếp theo, $G(\{a, b\}) = \{a, b\}$. Vậy điểm bất động lớn nhất là $\{a, b\}$, tức là các trạng thái bắt đầu một lần chạy vô hạn.
3. $\{2\} \wedge \{3\} = \varnothing$, nên phần tử thứ nhất là $\{1\}$. $\{1\} \vee \{2\} = X$ và $\{1\} \vee \{3\} = X$, nên phần tử thứ hai là $X$. Hai phần tử khác nhau, nên luật đối ngẫu cũng không đúng.
:::

## Bài tập

::: solution exr:ltc-divisors-join
$6 \vee 10 = 30$, $6 \wedge 10 = 2$, $4 \vee 6 = 12$ và $15 \wedge 20 = 5$.

Điều kiện $a \wedge b = 1$ nói rằng $a$ và $b$ không có ước nguyên tố chung. Khi đó bội chung nhỏ nhất là $ab$, nên $a \vee b = 60$ nói rằng $ab = 60$. Các lũy thừa nguyên tố của $60 = 4 \cdot 3 \cdot 5$ phải được chia giữa $a$ và $b$. Điều này cho bốn cặp $\{1, 60\}$, $\{3, 20\}$, $\{4, 15\}$ và $\{5, 12\}$.
:::

::: solution exr:ltc-union-subgroups
Nếu $H \subseteq K$ thì $H \cup K = K$ là một nhóm con, và tương tự nếu $K \subseteq H$. Bây giờ giả sử không nhóm nào chứa nhóm kia. Lấy $h \in H \setminus K$ và $k \in K \setminus H$. Nếu $hk \in H$ thì $k = h^{-1}(hk) \in H$, điều này sai. Nếu $hk \in K$ thì $h = (hk)k^{-1} \in K$, điều này sai. Vậy $hk \notin H \cup K$, và $H \cup K$ không là nhóm con.

Hội $H \vee K$ là nhóm con nhỏ nhất chứa $H \cup K$. Nó bằng $H \cup K$ khi và chỉ khi $H \cup K$ là một nhóm con, tức là khi $H$ và $K$ so sánh được.
:::

::: solution exr:ltc-finite-complete
Cho $L$ là một dàn hữu hạn. Một dàn thì khác rỗng, nên đặt $L = \{l_1, \dots, l_k\}$. Phần tử $l_1 \wedge \dots \wedge l_k$ nằm dưới mỗi phần tử, nên nó là phần tử nhỏ nhất, và nó là hội của $\varnothing$. Một tập con khác rỗng $\{s_1, \dots, s_n\}$ có hội là $s_1 \vee \dots \vee s_n$: bằng quy nạp theo $n$, phần tử này là một cận trên, và nó nằm dưới mỗi cận trên. Vậy mỗi tập con của $L$ có một hội, và $L$ là đầy đủ theo @prop:ltc-all-joins.
:::

::: solution exr:ltc-order-bijection
Phần tử $(0, 0)$ nằm dưới cả bốn phần tử, nên ảnh của nó nằm dưới cả bốn ảnh, tức là $0, 1, 2, 3$. Vậy $(0, 0) \mapsto 0$. Tương tự, $(1, 1) \mapsto 3$. Các phần tử $(0, 1)$ và $(1, 0)$ đi tới $1$ và $2$, theo thứ tự nào cũng được. Cả hai cách chọn đều bảo toàn thứ tự, vì $(0, 1)$ và $(1, 0)$ không so sánh được. Vậy có hai song ánh bảo toàn thứ tự. Trong mỗi song ánh, $(0, 1) \vee (1, 0) = (1, 1)$ đi tới $3$, nhưng hội của các ảnh $1$ và $2$ là $2$. Vậy không song ánh nào là một đẳng cấu dàn. Theo @prop:ltc-order-iso, ánh xạ ngược không bảo toàn thứ tự.
:::

::: solution exr:ltc-closed-sets
Giao của các tập đóng là tập đóng, và giao của họ rỗng là $T$, và tập này là tập đóng. Vậy các tập đóng tạo thành một hệ tập đóng trên $T$. Theo G1, toán tử bao đóng của nó là $A \mapsto \overline{A}$ (@def:tsp-closure). Phần 4 của @thm:ltc-closure-correspondence cho dàn đầy đủ, với các giao $\bigcap \mathcal{S}$ và các hội $\overline{\bigcup \mathcal{S}}$. Hợp của hữu hạn tập đóng là tập đóng, nên nó là bao đóng của chính nó, và hội là hợp.

Trong $\mathbb{R}$, hợp của các tập $[1/n, 1]$ là $(0, 1]$. Bao đóng của nó là $[0, 1]$: tập $[0, 1]$ là tập đóng và chứa $(0, 1]$, và mỗi lân cận của $0$ đều gặp $(0, 1]$. Vậy hội là $[0, 1]$, còn hợp là $(0, 1]$.
:::

::: solution exr:ltc-equivalence-relations
Cho $\mathcal{E}$ là một họ các quan hệ tương đương trên $X$, và cho $\rho = \bigcap \mathcal{E}$, với $\rho = X \times X$ khi $\mathcal{E}$ rỗng. Mỗi thành viên chứa mỗi cặp $(x, x)$, nên $\rho$ cũng vậy. Nếu $(x, y) \in \rho$ thì $(y, x)$ nằm trong mỗi thành viên, nên nằm trong $\rho$. Nếu $(x, y), (y, z) \in \rho$ thì $(x, z)$ nằm trong mỗi thành viên, nên nằm trong $\rho$. Vậy $\rho$ là một quan hệ tương đương, và các quan hệ tương đương tạo thành một hệ tập đóng trên $X \times X$. Theo phần 4 của @thm:ltc-closure-correspondence, chúng tạo thành một dàn đầy đủ, và hội của $\theta$ và $\varphi$ là quan hệ tương đương nhỏ nhất chứa $\theta \cup \varphi$.

Cho $\sigma$ là tập các cặp được nối bởi một dãy trong $\theta \cup \varphi$. Dãy với $n = 0$ cho $(x, x) \in \sigma$. Dãy đảo ngược cho tính đối xứng, vì $\theta \cup \varphi$ đối xứng. Hai dãy, dãy này nối tiếp dãy kia, cho tính bắc cầu. Dãy với $n = 1$ cho $\theta \cup \varphi \subseteq \sigma$. Vậy $\sigma$ là một quan hệ tương đương chứa $\theta \cup \varphi$. Nếu một quan hệ tương đương $\tau$ chứa $\theta \cup \varphi$ thì theo tính bắc cầu và quy nạp theo $n$, nó chứa mỗi cặp được nối bởi một dãy có độ dài $n$. Vậy $\sigma \subseteq \tau$, và $\sigma = \theta \vee \varphi$.
:::

::: solution exr:ltc-fixed-not-sublattice
Cho $A \subseteq B$. Nếu $A$ có ít nhất hai phần tử thì $B$ cũng vậy, và $f(A) = A \subseteq B = f(B)$. Trong trường hợp còn lại, $f(A) = \varnothing \subseteq f(B)$. Vậy $f$ bảo toàn thứ tự. Các điểm bất động của nó là $\varnothing$, $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ và $\{1, 2, 3\}$. Giao của $\{1, 2\}$ và $\{1, 3\}$ trong $\mathcal{P}(\{1, 2, 3\})$ là $\{1\}$, không là điểm bất động. Vậy $\operatorname{Fix} f$ không là dàn con. Trong $\operatorname{Fix} f$, giao của hai tập này là $\varnothing$, điểm bất động duy nhất nằm dưới cả hai.

Với phần thứ hai, cho $g(a) = a$ và $g(b) = b$. Khi đó $a \wedge b \le g(a \wedge b)$. Ngoài ra $a \wedge b \le a$ cho $g(a \wedge b) \le g(a) = a$, và tương tự $g(a \wedge b) \le b$. Vậy $g(a \wedge b) \le a \wedge b$, và $g(a \wedge b) = a \wedge b$.
:::

::: solution exr:ltc-compact-subgroups
Toán tử nhóm con là đại số, như @sec:ltc-algebraic chỉ ra. Theo phần 1 của @thm:ltc-algebraic-lattice, các phần tử compact của $\operatorname{Sub}(G)$ là các nhóm con $\langle F \rangle$ với $F$ hữu hạn, tức là các nhóm con hữu hạn sinh.

Trong $\mathbb{Q}$, cho $F = \{a_1/b_1, \dots, a_n/b_n\}$ với $b_i > 0$, và đặt $b = b_1 b_2 \cdots b_n$. Khi đó $a_i/b_i = (a_i b/b_i) \cdot (1/b)$ với $a_i b/b_i \in \mathbb{Z}$, nên $\langle F \rangle \subseteq \langle \{1/b\} \rangle$. Ánh xạ $m \mapsto m/b$ là một đẳng cấu từ $\mathbb{Z}$ lên $\langle \{1/b\} \rangle$. Theo @thm:cos-subgroups-of-z, mỗi nhóm con của $\mathbb{Z}$ là $c\mathbb{Z} = \langle \{c\} \rangle$, nên mỗi nhóm con của $\langle \{1/b\} \rangle$ là $\langle \{c/b\} \rangle$. Vậy $\langle F \rangle = \langle \{q\} \rangle$ với một $q \in \mathbb{Q}$ nào đó.
:::

::: solution exr:ltc-unit-interval
Tập rỗng có hội là $0$. Một tập khác rỗng $S \subseteq [0, 1]$ bị chặn trên bởi $1$, nên nó có cận trên đúng trong $\mathbb{R}$ (@def:reals-complete-field), và cận trên đúng này nằm trong $[0, 1]$. Theo @prop:ltc-all-joins, $[0, 1]$ là một dàn đầy đủ.

Phần tử $0$ là compact, như trong mỗi dàn đầy đủ. Cho $0 < a \le 1$, và cho $S = \{a - a/n : n \ge 1\}$. Với $b < a$, tồn tại $n$ sao cho $a/n < a - b$ (@thm:reals-archimedean), nên $b$ không là cận trên của $S$, và $\bigvee S = a$. Một tập hữu hạn $T \subseteq S$ có hội là $\max T < a$, hoặc $0 < a$ nếu $T$ rỗng. Vậy $a$ không là compact. Hội của các phần tử compact là $0$, nên không có $a > 0$ nào là hội của các phần tử compact, và $[0, 1]$ không là dàn đại số.
:::

::: solution exr:ltc-count-closure
Bài kiểm thử của gói làm việc này với chương trình của @sec:ltc-closure-operators. Nó tìm ra $1$, $2$, $7$ và $61$ hệ tập đóng với $n = 0, 1, 2, 3$, và $2480$ với $n = 4$. Để đếm trực tiếp các toán tử bao đóng, liệt kê các ánh xạ $C$ với $A \subseteq C(A)$. Mỗi $C(A)$ là $A$ thêm một số điểm khác, nên với $n = 3$ có $2^{12} = 4096$ ánh xạ như vậy. Kiểm tra hai điều kiện còn lại để lại $1$, $2$, $7$ và $61$ ánh xạ với $n = 0, 1, 2, 3$, như phần 3 của @thm:ltc-closure-correspondence dự đoán. Với $n = 4$, chương trình kiểm tra $2^{16}$ họ tập con, và nó mất ít hơn một giây.
:::

::: solution exr:ltc-antichain-completion
Cho $n \ge 2$. Trong một phản xích, $\varnothing^u = P$, $\{a\}^u = \{a\}$, và $A^u = \varnothing$ khi $A$ có ít nhất hai phần tử; các cận dưới cũng như vậy. Vậy $\varnothing^{ul} = P^l = \varnothing$, vì không có phần tử nào nằm dưới hai phần tử khác nhau. Tiếp theo, $\{a\}^{ul} = \{a\}$. Một tập $A$ có ít nhất hai phần tử có $A^{ul} = \varnothing^l = P$, nên nó là lát cắt chỉ khi $A = P$. Các lát cắt là $\varnothing$, $n$ tập $\{a\}$ và $P$. Đây là $n + 2$ tập khác nhau, vì $P$ có ít nhất hai phần tử.

Khi $n = 1$, tức $P = \{p\}$, tập $\varnothing$ có $\varnothing^{ul} = P^l = P$, nên nó không là lát cắt, và $\operatorname{DM}(P) = \{P\}$ có một phần tử. Với $n = 0$, tập con duy nhất là $\varnothing = P$, đó là một lát cắt, và $\operatorname{DM}(P)$ có một phần tử.
:::

::: hint exr:ltc-schroder-bernstein
Vì $g$ là đơn ánh, $g(B \setminus f(X)) = g(B) \setminus g(f(X))$. Với điểm bất động nhỏ nhất $M$, chứng minh bằng quy nạp rằng $\Phi^n(\varnothing) = C_0 \cup \dots \cup C_{n-1}$ với $n \ge 1$. Mỗi $\Phi^n(\varnothing)$ nằm trong $M$, như trong @sec:ltc-knaster-tarski, nên $C \subseteq M$. Sau đó kiểm tra rằng $\Phi(C) = C$.
:::

::: hint exr:ltc-finite-algebraic
Với phần thứ nhất, mỗi tập con của một tập hữu hạn là hữu hạn; dùng @eq:ltc-algebraic. Với phần thứ hai, cho $k \le \bigvee S$, và xét các hội của các tập con hữu hạn của $S$. Tiên đề chọn phụ thuộc cho một hội tối đại $m$ trong số đó. Chứng minh rằng $m$ nằm trên mỗi phần tử của $S$. Với chiều ngược lại, chứng minh rằng hội của một dãy tăng ngặt không là compact.
:::

::: hint exr:ltc-transfinite
1. Dùng quy nạp siêu hạn theo $\beta$ (@thm:tfr-induction). Tại một số kế tiếp $\gamma + 1$, trước hết chứng minh rằng $x_\gamma \le f(x_\gamma)$. Cùng phép quy nạp đó chứng minh rằng $x_\alpha \le a$ với mọi điểm bất động $a$. 2. Nếu $x_{\alpha + 1} \ne x_\alpha$ với mỗi $\alpha$ thì $\alpha \mapsto x_\alpha$ là đơn ánh. Thu hẹp nó về số Hartogs của $L$. 3. Kết hợp bước 1 và bước 2.
:::

::: hint exr:ltc-davis
1. Tại một số giới hạn $\xi$, các hội của các tập trước đó tạo thành một xích được sắp tốt. Hội của xích này là hội của $\{s_\eta : \eta < \xi\}$. 2. Một phần tử nhỏ nhất của $U$ sẽ là hội của $W$. 3. Sắp thứ tự các xích sắp tốt đối ngẫu trong $U$ theo quan hệ mở rộng xuống dưới, và dùng bổ đề Zorn. Bước 2 chứng minh rằng một xích tối đại không có phần tử nào của $U$ nằm dưới nó. 4. Nếu $x \notin U$ thì $f(x) \not\le x$. Nếu $x \in U$ thì $x \not\le f(x)$. 5. Dùng @thm:ltc-knaster-tarski. Davis trình bày chứng minh đầy đủ [@davis1955, Theorem 2, p. 313].
:::

::: solution exr:ltc-lean-lfp
Nửa thứ nhất là `OrderHom.isFixedPt_lfp`, vì trong Mathlib một điểm bất động là một chứng minh của $f(x) = x$. Nửa thứ hai là `OrderHom.lfp_le`, bổ đề này nhận chứng minh của $f(a) \le a$. Lời giải đã được kiểm tra với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.

```lean
import Mathlib.Order.FixedPoints

example {α : Type*} [CompleteLattice α] (f : α →o α) :
    f (OrderHom.lfp f) = OrderHom.lfp f ∧ ∀ a, f a ≤ a → OrderHom.lfp f ≤ a :=
  ⟨OrderHom.isFixedPt_lfp f, fun _ ha => OrderHom.lfp_le f ha⟩
```
:::
