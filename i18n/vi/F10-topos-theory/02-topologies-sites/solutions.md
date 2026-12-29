---
title: "Lời giải"
source: content/F10-topos-theory/02-topologies-sites/solutions.md
source_hash: "0ba76cbb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gtop-opening
1. Không. Điểm $2$ không nằm trong khoảng nào. Giao của hai khoảng là rỗng, nên hàm $0$ trên $(0, 2)$ và hàm $1$ trên $(2, 4)$ bằng nhau trên giao ấy. Không có hàm liên tục nào trên $(0, 4)$ có hạn chế là cả hai hàm ấy.
2. $C(\varnothing)$ có một phần tử, là hàm rỗng. Nó là phần tử dán duy nhất của họ rỗng.
3. $(-2) \cdot 4 + 1 \cdot 9 = 1$. Trong $\mathbb{Q}$, ta có $\mathbb{Z}[1/4] = \mathbb{Z}[1/2]$, vì $1/2 = 2/4$, và $\mathbb{Z}[1/9] = \mathbb{Z}[1/3]$. Vậy các vành và phép dán là như nhau.
4. Không. Iđêan $(2, 6) = (2)$ không phải là $\mathbb{Z}$. Số $1/2$ nằm trong cả hai vành.
:::

::: answer chk:gtop-sieve-calculus
1. $\langle q \rangle = {\downarrow} q$. Nó là $\top_p$ khi và chỉ khi $q = p$.
2. $e^* \langle e \rangle = \{ g : e g \in \{e\} \} = \{1, e\} = \top$, và $e^* \varnothing = \varnothing$. Với $S = \langle e \rangle$: $(ee)^* S = e^* S = \top$ và $e^*(e^* S) = e^* \top = \top$.
3. Các thành viên của $S$ nằm trong $23$ là $\varnothing$, $2$ và $3$. Vậy kéo lùi là $\langle 2, 3 \rangle$, và nó không chứa chính $23$.
4. $(x \cdot f) \cdot g = x \cdot (f g)$, và đây là thành viên của họ tại $f g$.
:::

::: answer chk:gtop-topologies
1. Theo @prop:gtop-sieve-pullback, từ $f \in S$ ta có $f^* S = \top_d$, và sàng này phủ theo tính cực đại.
2. Tập rỗng có các sàng $\varnothing$ và $\{\varnothing\}$. Cả hai sàng đều có hợp là $\varnothing$, nên cả hai đều phủ.
3. Một sàng $S$ trên $01$ là trù mật dưới $01$ nếu mỗi từ bắt đầu bằng $01$ có thể kéo dài thành một từ trong $S$. Ví dụ, $\langle 010, 011 \rangle$ là trù mật. Sàng rỗng không trù mật, vì $01$ không có phần kéo dài nào trong nó.
4. Các sàng khác rỗng $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$.
:::

::: answer chk:gtop-bases
1. Có. $\langle F \rangle = \top_c$ có nghĩa là $1_c = f_i u$ với một $i$ và một $u$ nào đó. Tiên đề 1: $1_c = f f^{-1}$. Tiên đề 2: với $g \colon d \to c$, hãy lấy $(1_d)$, vì $g = f_i (u g)$. Tiên đề 3: từ $1_c = f_i u$ và $1_{c_i} = g_{ij} v$ ta có $1_c = f_i g_{ij} v u$. Một sàng chứa một họ như vậy là $\top_c$, nên $K$ sinh ra tôpô tầm thường.
2. Có. Với tiên đề 2, hãy lấy họ rỗng. Họ rỗng nằm trong $K(c)$, và mỗi sàng đều chứa nó, nên $K$ sinh ra tôpô lớn nhất.
3. Sàng sinh bởi các khoảng $(1/n, 1)$ với $n \ge 2$. Không. Tập $(0, 1)$ là tập mở trong $[0, 1]$, và cùng sàng ấy chỉ phủ nó trong tôpô phủ mở.
:::

::: answer chk:gtop-frames
1. $\neg a = 0$, vì $0$ là phần tử $x$ duy nhất với $x \wedge a = 0$. Khi đó $\neg\neg a = \neg 0 = 1$. Các phần tử chính quy là $0$ và $1$.
2. $\neg U$ là phần trong của $\{0\}$, tức là $\varnothing$. Vậy $\neg\neg U = \mathbb{R}$.
3. Nó chỉ dùng rằng $s \le \bigvee R$ với $s = \bigvee s^* R$, và rằng phép lấy hợp $\bigvee$ là đơn điệu.
:::

::: answer chk:gtop-sheaves
1. Một họ tương thích trên $\{i\}$ là một phần tử $y \in P(0)$ bất kỳ, và một phần tử dán là một phần tử $x \in P(1)$ với $x \cdot i = y$. Vậy các bó là các tiền bó mà ánh xạ $x \mapsto x \cdot i$ là một song ánh $P(1) \to P(0)$.
2. $\mathsf{y}(E)$ có hai đỉnh $s$ và $t$ và một cạnh $1_E$ từ $s$ tới $t$. Nó không phải là một bó, vì ở đây một bó có bốn cạnh. Nó là tách, vì nó có nhiều nhất một cạnh từ mỗi đỉnh tới mỗi đỉnh.
3. Chứng minh chỉ biết rằng $x \cdot f$ và $x_f$ bằng nhau sau mỗi $h_k$. Để kết luận rằng chúng bằng nhau, nó cần $P$ là tách đối với $(h_k)_k$.
:::

::: answer chk:gtop-canonical
1. Theo @ex:gtop-canonical, $S$ phủ $p$ trong tôpô chính tắc khi $r = \sup (S \cap {\downarrow} r)$ với mỗi $r \le p$. Trên $0$, sàng rỗng thỏa mãn điều này, vì $\sup \varnothing = 0$. Trên $1$, chỉ $\top_1$ thỏa mãn điều này. Vậy tôpô chính tắc có $J(0) = \{\varnothing, \top_0\}$ và $J(1) = \{\top_1\}$. Các tôpô dưới chính tắc là tôpô này và tôpô tầm thường.
2. Có. Cận trên nhỏ nhất của $\varnothing$ là $0$, và mỗi $\mathsf{y}(q)$ có đúng một phần tử tại $0$.
3. Tôpô lớn nhất chứa mọi sàng. Theo @ex:gtop-sheaf-small, nó là dưới chính tắc khi và chỉ khi mỗi $\mathsf{y}(c)$ có một phần tử tại mỗi giai đoạn. Điều này có nghĩa là giữa hai vật bất kỳ có đúng một mũi tên.
:::

::: answer chk:gtop-zariski
1. Iđêan $(2)$ không phải là $\mathbb{Z}$.
2. Các ánh xạ tới $\mathbb{Z}[1/6]$ là các phép bao hàm vào $\mathbb{Q}$. Vậy $a_2$ tương thích với $5/2$ chỉ khi $a_2 = 5/2$ trong $\mathbb{Q}$. Nhưng $5/2 \notin \mathbb{Z}[1/3]$, nên không có $a_2$ nào tương thích với nó.
3. $f + (1 - f) = 1$, nên $(f, 1 - f) = R$.
:::

::: answer chk:gtop-lattice
1. $X = \varnothing$ cho tôpô lớn nhất, và $X = P$ cho tôpô tầm thường.
2. $X = \{0\}$, tập các phần tử tối tiểu. Các sàng phủ $2$ là $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$.
3. $J_{\{0\}}$ và $J_{\{1\}}$. Trong hợp của chúng, $\{0\}$ phủ $2$ theo $J_{\{0\}}$. Kéo lùi của $R = \varnothing$ theo $0 \le 2$ là $\varnothing$, và nó phủ $0$ theo $J_{\{1\}}$. Vậy tính bắc cầu sẽ làm cho $\varnothing$ phủ $2$, nhưng $\varnothing$ không phủ $2$ trong tôpô nào trong hai tôpô ấy.
:::

::: solution exr:gtop-one-point
Các sàng trên phần tử $p$ là $\varnothing$ và $\top_p$. Theo tính cực đại, một tôpô chứa $\top_p$. Cả $\{\top_p\}$ và $\{\varnothing, \top_p\}$ đều là tôpô, theo @ex:gtop-extremes. Với tôpô thứ nhất, mỗi tập là một bó. Với tôpô thứ hai, các bó là các tập có một phần tử, theo @ex:gtop-sheaf-small. Điều này khớp với @thm:gtop-finite-poset: có $2^1$ tôpô.
:::

::: solution exr:gtop-all-cover
Mỗi $\varnothing$ đều phủ, nên một bó có đúng một phần tử tại mỗi giai đoạn, theo @ex:gtop-sheaf-small. Ngược lại, cho $P$ có một phần tử tại mỗi giai đoạn. Trên mỗi sàng có một họ, và phần tử duy nhất của $P(c)$ là một phần tử dán của họ ấy, vì $x \cdot f$ là phần tử duy nhất của $P(d)$. Vậy $P$ là một bó. Giữa hai tiền bó như vậy có đúng một ánh xạ theo mỗi chiều, và các hợp thành là các ánh xạ đồng nhất.
:::

::: solution exr:gtop-graph-sieve
Các mũi tên đi vào $E$ là $s$, $t$ và $1_E$. Sàng $\langle s, 1_E \rangle$ chứa $1_E$, nên nó là $\top_E$ và chứa mọi mũi tên đi vào $E$. Sàng $\langle s, t \rangle$ là $\{s, t\}$, vì $s 1_V = s$ và $t 1_V = t$, và nó không chứa $1_E$.
:::

::: solution exr:gtop-group-atomic
Cho $S$ là một sàng trên $c$ chứa $f \colon d \to c$. Với mỗi $g \colon e \to c$ ta có $g = f (f^{-1} g) \in S$. Vậy $S = \top_c$. Điều kiện hình vuông đúng: với $f \colon d \to c$ và $g \colon e \to c$, hãy lấy $h = 1_d$ và $k = g^{-1} f$, vì $f 1_d = g (g^{-1} f)$. Vậy tôpô nguyên tử tồn tại, và các sàng phủ duy nhất của nó là các sàng cực đại. Một nhóm là một grupoit có một vật, như trong @ex:gtop-atomic.
:::

::: solution exr:gtop-chain-three
Cho $J$ là một tôpô trên $[3]$. Theo @prop:gtop-saturation, $J(p)$ đóng đối với các sàng lớn hơn và đối với phép giao, nên nó là tập các sàng chứa thành viên nhỏ nhất $S_p$ của nó. Tính ổn định cho $S_q \subseteq S_p \cap {\downarrow} q$ với $q \le p$.

Cho $p \in \{1, 2\}$ với $p \notin S_p$, và cho $T = S_{p-1}$, một sàng trên $p$. Với $s \in S_p$ ta có $s \le p - 1$, và $T \cap {\downarrow} s \supseteq S_s$ theo tính ổn định. Vậy $T$ phủ $p$ theo tính bắc cầu, và $S_p \subseteq S_{p-1}$. Cùng với $S_{p-1} \subseteq S_p$, điều này cho $S_p = S_{p-1}$. Vậy $S_p$ hoặc là $\top_p$, hoặc là $S_{p-1}$.

Bây giờ $S_0$ là $\varnothing$ hoặc $\top_0$, và mỗi sàng $S_1$ và $S_2$ có hai lựa chọn. Cho $X = \{p : S_p = \top_p\}$. Bằng quy nạp theo $p$, $S_p$ là sàng mà $X \cap {\downarrow} p$ sinh ra, nên $J = J_X$. Ngược lại, mỗi $J_X$ là một tôpô. Tính cực đại và tính ổn định đúng, vì $X \cap {\downarrow} p \cap {\downarrow} q = X \cap {\downarrow} q$. Với tính bắc cầu, cho $S$ phủ $p$ và cho $R$ phủ một cách địa phương trên $S$. Mỗi $x \in X \cap {\downarrow} p$ nằm trong $S$, và kéo lùi của $R$ theo $x$ chứa $x$, nên $x \in R$. $8$ tập con cho $8$ tôpô khác nhau. Ví dụ, $X = \{0, 2\}$ cho $S_0 = \{0\}$, $S_1 = \{0\}$ và $S_2 = \top_2$.
:::

::: solution exr:gtop-graph-topologies
Các sàng trên $V$ là $\varnothing$ và $\top_V$. Các sàng trên $E$ là $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ và $\top_E$. Với một sàng $S$ trên $E$, kéo lùi $s^* S$ là $\top_V$ nếu $s \in S$ và là $\varnothing$ nếu không, và $t$ cũng như vậy.

*Trường hợp $J(V) = \{\top_V\}$.* Nếu $S \in J(E)$, thì tính ổn định cho $s, t \in S$, nên $J(E) \subseteq \{\{s, t\}, \top_E\}$. Cả hai lựa chọn đều cho tôpô. Với $\{s, t\}$, tính bắc cầu đúng: nếu $s^* R$ và $t^* R$ phủ $V$, thì $s, t \in R$, và $R \supseteq \{s, t\}$.

*Trường hợp $J(V) = \{\varnothing, \top_V\}$.* Nếu $\{s, t\} \in J(E)$, thì tính bắc cầu với $R = \varnothing$ cho $\varnothing \in J(E)$, vì $s^* \varnothing = t^* \varnothing = \varnothing$ phủ $V$. Khi đó mọi sàng đều phủ. Nếu $\{s, t\} \notin J(E)$, thì $\{s\}$, $\{t\}$ và $\varnothing$ cũng không phủ, theo @prop:gtop-saturation, và $J(E) = \{\top_E\}$. Đây là một tôpô: sàng phủ duy nhất của $E$ là $\top_E$, và tính bắc cầu tại $E$ được thỏa mãn khi lấy $f = 1_E$.

Vậy có bốn tôpô. Với tôpô 1, mọi đồ thị đều là bó, và Mục 2.6 tính các bó với tôpô 2. Với tôpô 3, sàng rỗng trên $V$ buộc phải có đúng một đỉnh, và $E$ không có điều kiện nào. Với tôpô 4, một bó có một phần tử tại mỗi giai đoạn.
:::

::: solution exr:gtop-idempotent
Các sàng là $\varnothing$, $\{e\}$ và $\top$. Một tôpô chứa $\top$ và đóng đối với các sàng lớn hơn. Vậy nó là $\{\top\}$, $\{\{e\}, \top\}$ hoặc tập cả ba sàng. Tôpô thứ nhất là tôpô tầm thường, tôpô thứ hai là tôpô nguyên tử của @ex:gtop-atomic, và tôpô thứ ba là tôpô lớn nhất. Các bó lần lượt là mọi tập có một phần tử lũy đẳng $e$ tác động lên, các tập mà trên đó $e$ là ánh xạ đồng nhất (@ex:gtop-sheaf-small), và các tập có một phần tử.
:::

::: solution exr:gtop-plane-bases
Ta xét các đĩa; các hình vuông được xét giống như vậy. Tiên đề 1: đẳng cấu duy nhất đi vào $U$ là $1_U$, và $(U) \in K_1(U)$. Tiên đề 2: cho $F \in K_1(U)$ và $V \subseteq U$. Nếu $F = (U)$, hãy lấy $(V)$. Nếu không, hãy lấy mọi đĩa mở trong $V$ nằm trong một thành viên của $F$. Mỗi $x \in V$ nằm trong một thành viên $W$ của $F$, và $W \cap V$ là tập mở, nên nó chứa một đĩa quanh $x$. Vậy các đĩa này phủ $V$. Tiên đề 3: cho $(U_i) \in K_1(U)$, và với mỗi $i$ hãy chọn $F_i \in K_1(U_i)$. Nếu $(U_i) = (U)$, thì họ hợp thành là họ đã chọn trong $K_1(U)$. Nếu không, mỗi $U_i$ là một đĩa, và mỗi $F_i$ là một họ các đĩa có hợp là $U_i$. Vậy họ hợp thành gồm các đĩa có hợp là $U$.

Mỗi họ trong $K_1$ là một phủ mở, nên tôpô của $K_1$ nằm dưới tôpô phủ mở. Ngược lại, nếu $\bigcup S = U$, thì các đĩa nằm trong các thành viên của $S$ thuộc $S$ và phủ $U$, theo lập luận của tiên đề 2. Vậy $S$ chứa một họ của $K_1(U)$.
:::

::: solution exr:gtop-slice
Một mũi tên đi vào $(d, f)$ là $g \colon (e, f g) \to (d, f)$, cho bởi $g \colon e \to d$. Vậy các sàng trên $(d, f)$ tương ứng với các sàng trên $d$. Kéo lùi theo $g$ tương ứng với $g^*$. Qua tương ứng này, ba tiên đề với $J_c$ là các tiên đề với $J$.

Cho $J$ là tôpô chính tắc. Lấy $(e, h)$, và cho $T \in J(d)$ là một sàng trên $(d, f)$. Một họ tương thích cho $\mathsf{y}(e, h)$ trên $T$ là một họ $u_g \colon \operatorname{dom} g \to e$ với $h u_g = f g$ và $u_{gk} = u_g k$. Theo @thm:gtop-canonical, $T$ là một sàng đối giới hạn trong $\mathcal{C}$, nên có đúng một $u \colon d \to e$ với $u g = u_g$. Cả $h u$ và $f$ đều thỏa mãn $(h u) g = f g$ với mỗi $g \in T$. Các mũi tên $f g$ tạo thành một họ tương thích cho $\mathsf{y}(c)$, nên theo tính duy nhất ta có $h u = f$. Do đó $u$ là một mũi tên của $\mathcal{C}/c$, và nó là phần tử dán duy nhất.
:::

::: solution exr:gtop-finite-joins
Tính cực đại: $\{a\}$ có hợp là $a$. Tính ổn định: cho $s_1, \dots, s_n \in S$ có hợp là $a$, và cho $b \le a$. Các phần tử $s_i \wedge b$ nằm trong $S$ và nằm dưới $b$, và $\bigvee_i (s_i \wedge b) = b \wedge a = b$ theo tính phân phối. Với $n = 0$, $a$ là phần tử nhỏ nhất, và $b$ cũng vậy. Tính bắc cầu: cho $s_1, \dots, s_n \in S$ có hợp là $a$, và cho mỗi $s_i^* R$ phủ $s_i$. Hãy chọn hữu hạn phần tử $r_{ij} \in R$ nằm dưới $s_i$ có hợp là $s_i$. Các phần tử $r_{ij}$ có hợp là $a$.

Nếu $L$ hữu hạn, thì mỗi sàng là hữu hạn và $L$ là một khung, nên hai tôpô trùng nhau. Trong $\mathsf{Open}(\mathbb{R})$, sàng các tập con của các khoảng $(-n, n)$ có hợp là $\mathbb{R}$. Nó không chứa họ hữu hạn nào có hợp là $\mathbb{R}$.
:::

::: solution exr:gtop-bounded
Hạn chế của một hàm bị chặn vẫn là hàm bị chặn, nên $B$ là một tiền bó. Nếu hai hàm bị chặn trên $U$ bằng nhau trên mỗi thành viên của một phủ, thì chúng bằng nhau tại mỗi điểm, nên $B$ là tách. Sàng $S$ các tập mở nằm trong một khoảng $(-n, n)$ nào đó phủ $\mathbb{R}$. Các hạn chế của $x \mapsto x$ lên các thành viên của $S$ là bị chặn và tạo thành một họ tương thích. Một phần tử dán sẽ là một hàm bị chặn bằng $x$ trên mỗi $(-n, n)$, và hàm như vậy không tồn tại.
:::

::: solution exr:gtop-units
Cho $B = \mathbb{Z}[x_1, x_2]/(x_1 x_2 - 1)$, một vật của $\mathsf{CRing}_{\mathrm{fp}}$. Hãy áp dụng @prop:pring-universal hai lần, cho $\mathbb{Z}[x_1]$ và sau đó cho $\mathbb{Z}[x_1][x_2]$. Các đồng cấu vành $\mathbb{Z}[x_1, x_2] \to R$ là các cặp $(a, b)$ phần tử của $R$. Theo @prop:rquo-universal, các đồng cấu phân tích qua $B$ là các cặp với $a b = 1$. Một cặp như vậy là một phần tử khả nghịch $a$ cùng với $b = a^{-1}$. Một đồng cấu vành $\varphi \colon R \to R'$ đưa cặp ấy tới $(\varphi(a), \varphi(b))$, nên song ánh này là tự nhiên, và $U \cong \mathsf{y}(B)$. Theo @thm:gtop-zariski-subcanonical, $U$ là một bó. @prop:yon-ring-units biểu diễn các phần tử khả nghịch bởi $\mathbb{Z}[x, x^{-1}]$, và vành này đẳng cấu với $B$.
:::

::: solution exr:gtop-idempotent-ring
Vì $e + (1 - e) = 1$, iđêan $(e, 1 - e)$ là $R$, và hai vành ấy phủ $R$. Bây giờ $e(1 - e) = e - e^2 = 0$, và $R[1/0] = R[x]/(-1)$ là vành không. Trong @lem:gtop-zariski-glue, điều kiện với $i \ne j$ là một đẳng thức trong vành không, nên nó luôn đúng. Với $i = j$, hai ánh xạ $g_{ii}$ và $h_{ii}$ bằng nhau, vì một ánh xạ đi ra từ $A_i$ được xác định bởi hợp thành của nó với $u_i$. Vậy mỗi cặp $(a_1, a_2)$ dán thành đúng một $r$. Do đó $r \mapsto (u_1(r), u_2(r))$ là một đồng cấu vành song ánh $R \to R[1/e] \times R[1/(1 - e)]$.
:::

::: solution exr:gtop-lean-intersection
Chứng minh đi theo chứng minh của phần 2 của @prop:gtop-saturation. Tính bắc cầu theo $R$ đưa mục tiêu về các kéo lùi theo các thành viên $f$ của $R$. Với một $f$ như vậy, kéo lùi của $R \sqcap S$ là $\top \sqcap f^* S = f^* S$, và sàng này phủ theo tính ổn định.

```lean
import Mathlib.CategoryTheory.Sites.Grothendieck

open CategoryTheory

example {C : Type*} [Category C] (J : GrothendieckTopology C) {X : C}
    {R S : Sieve X} (hR : R ∈ J X) (hS : S ∈ J X) : R ⊓ S ∈ J X := by
  apply J.transitive hR
  intro Y f hf
  have h : (R ⊓ S).pullback f = S.pullback f := by
    rw [Sieve.pullback_inter, Sieve.pullback_eq_top_of_mem R hf, top_inf_eq]
  rw [h]
  exact J.pullback_stable f hS
```

Bổ đề `Sieve.pullback_inter` nói rằng kéo lùi bảo toàn phép giao, và `Sieve.pullback_eq_top_of_mem` nói rằng kéo lùi theo một thành viên là sàng cực đại. Mathlib phát biểu chính kết quả này dưới tên `GrothendieckTopology.intersection_covering`, với một chứng minh có cùng dạng. Chúng tôi đã kiểm tra tệp này với Lean và Mathlib trên máy thử của chúng tôi.
:::

::: solution exr:gtop-omega
Xích này thỏa mãn điều kiện hình vuông (@ex:gtop-atomic), nên các sàng khác rỗng tạo thành một tôpô theo @prop:gtop-atomic. Giả sử tôpô ấy là $J_X$. Sàng ${\downarrow} n \setminus \{n\}$ khác rỗng, nên nó phủ $n$, và do đó $n \notin X$. Vậy $X = \varnothing$, và khi đó $\varnothing$ phủ mỗi $n$, điều này sai.

Với ví dụ thứ hai, cho $J(0) = \{\top_0\}$ và cho $J(n)$ là các sàng khác rỗng với $n \ge 1$. Một sàng khác rỗng trên $n$ chứa mọi số $k \ge k_0$ với một $k_0$ nào đó, nên các kéo lùi của nó khác rỗng. Các kéo lùi đi tới các $n$ lớn hơn, nên tính ổn định đúng. Tại $0$, tính bắc cầu được thỏa mãn khi lấy $f = 1_0$. Tại $n \ge 1$, một sàng phủ một cách địa phương trên một sàng khác rỗng thì khác rỗng. Nếu $J = J_X$, thì lập luận ở trên cho $n \notin X$ với $n \ge 1$. Khi đó $X \cap {\downarrow} 1 = \varnothing$, nên $\varnothing$ phủ $1$, điều này sai.
:::

::: solution exr:gtop-frame-iff
Nếu $L$ là một khung, hãy dùng @prop:gtop-join-topology. Ngược lại, giả sử các sàng $S$ trên $a$ với $\bigvee S = a$ tạo thành một tôpô. Cho $a \in L$ và $(b_i)$ là một họ, và cho $p = \bigvee_i b_i$ và $q = a \wedge p$. Sàng $S$ các phần tử nằm dưới một $b_i$ nào đó có hợp là $p$, nên nó phủ $p$. Theo tính ổn định, $S \cap {\downarrow} q$ phủ $q$. Mỗi thành viên của nó nằm dưới $a$ và dưới một $b_i$ nào đó, nên nằm dưới $a \wedge b_i$. Do đó $q \le \bigvee_i (a \wedge b_i)$. Bất đẳng thức còn lại đúng trong mỗi dàn. Trong $M_3$, tính ổn định không đúng: sàng ${\downarrow} b \cup {\downarrow} c$ phủ $1$, và kéo lùi của nó theo $a \le 1$ là $\{0\}$, có hợp là $0 \ne a$.
:::

::: solution exr:gtop-finset
*Một phủ chính tắc là toàn ánh đồng thời.* Cho $S$ phủ $c$, và giả sử $z \in c$ không nằm trong ảnh của thành viên nào của $S$. Lấy một tập $e$ có hai phần tử, và hai ánh xạ $u, u' \colon c \to e$ bằng nhau ở ngoài $z$ và khác nhau tại $z$. Khi đó $u g = u' g$ với mỗi $g \in S$, nên họ $(u g)_g$ cho $\mathsf{y}(e)$ có hai phần tử dán. Điều này sai.

*Một sàng toàn ánh đồng thời là phủ chính tắc.* Trước hết, kéo lùi $f^* S$ theo $f \colon d \to c$ là toàn ánh đồng thời. Với $y \in d$ ta có $f(y) = h(w)$ với một $h \in S$. Cho $k$ là ánh xạ từ một tập một phần tử tới $d$ có giá trị $y$. Khi đó $f k$ phân tích qua $h$, nên $k \in f^* S$. Thứ hai, một sàng toàn ánh đồng thời $T$ trên $d$ là một sàng đối giới hạn. Cho $(u_g)$ là một họ tương thích. Định nghĩa $u(y) = u_g(w)$ khi $g(w) = y$. Giả sử cũng có $g'(w') = y$. Cho $k$ và $k'$ là các ánh xạ từ một tập một phần tử có giá trị $w$ và $w'$. Khi đó $g k = g' k'$, và tại điểm $\ast$ của tập một phần tử ta có $u_g(w) = (u_g k)(\ast) = u_{gk}(\ast) = u_{g'k'}(\ast) = (u_{g'} k')(\ast) = u_{g'}(w')$. Do đó $u$ được định nghĩa tốt, $u g = u_g$, và $u$ là duy nhất vì $T$ là toàn ánh đồng thời. Theo @thm:gtop-canonical, $S$ là phủ trong tôpô chính tắc.
:::

::: solution exr:gtop-frame-of-topologies
1. Trong một dàn đầy đủ, $J \wedge J_k \le J$ và $J \wedge J_k \le J_k \le \bigvee_k J_k$ với mỗi $k$, nên $L \le J \wedge \bigvee_k J_k$.
2. *Tính cực đại.* $f^* \top = \top$, và $\top \cup T = \top \in L(d)$. *Tính ổn định.* Với $S \in Q(c)$, $g \colon e \to c$ và $f \colon d \to e$, ta có $f^*(g^* S) = (g f)^* S$, nên $g^* S \in Q(e)$. *Tính bắc cầu.* Cho $S \in Q(c)$, và cho $R$ là một sàng với $h^* R \in Q$ với mỗi $h \in S$. Cố định $f \colon d \to c$ và $T \in J(d)$, và cho $W = f^* S \cup T$, một sàng nằm trong $L(d)$. Với $g \in T$, ta có $g^*(f^* R \cup T) = \top$. Với $g \in f^* S$, ta có $f g \in S$ và $g^* T \in J$, nên $g^*(f^* R \cup T) = (f g)^* R \cup g^* T \in L$, theo @prop:gtop-sieve-pullback và tính chất của $(fg)^* R$ với mũi tên đồng nhất. Theo tính bắc cầu của $L$ trên $W$, ta có $f^* R \cup T \in L(d)$. Vậy $R \in Q(c)$. *Mỗi $J_k \le Q$.* Nếu $S \in J_k(c)$, thì $f^* S \cup T$ chứa $f^* S \in J_k(d)$ và chứa $T \in J(d)$, nên nó nằm trong $(J \wedge J_k)(d) \subseteq L(d)$.
3. Theo bước 2, $\bigvee_k J_k \le Q$. Cho $S \in J(c)$ và $S \in Q(c)$. Lấy $f = 1_c$ và $T = S$: khi đó $S = S \cup S \in L(c)$.
:::
