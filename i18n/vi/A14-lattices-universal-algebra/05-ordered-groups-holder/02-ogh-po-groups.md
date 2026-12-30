---
title: "Nhóm sắp thứ tự bộ phận"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/02-ogh-po-groups.md
source_hash: "3b905c17"
translator: agent
reviewed_by: ""
---

Trong chương này, ta viết các nhóm theo lối nhân, với phần tử đơn vị $1$, trừ khi nhóm là một nhóm các số. Ta viết $a < b$ khi $a \le b$ và $a \ne b$.

::: definition def:ogh-po-group (Nhóm sắp thứ tự bộ phận) {lean="none: Mathlib states this with PartialOrder, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một **nhóm sắp thứ tự bộ phận** là một [[group|nhóm]] $G$ với một [[partial-order|thứ tự bộ phận]] $\le$ sao cho $a \le b$ cho ta $ca \le cb$ và $ac \le bc$ với mọi $c \in G$. **Nón dương** của nó là tập hợp
$$ G^+ = \{ g \in G : 1 \le g \} . $$ {#eq:ogh-cone}
:::

Hai bất đẳng thức nhân được với nhau: nếu $a \le b$ và $c \le d$, thì $ac \le bc \le bd$. Các bất đẳng thức ngặt cũng còn đúng sau phép nhân. Nếu $a < b$, thì $ca \le cb$, và $ca \ne cb$ vì $x \mapsto cx$ là đơn ánh. Cũng như vậy, $ac < bc$.

Với một tập con $P$ của $G$, ta viết $P^{-1} = \{ p^{-1} : p \in P \}$ và $PP = \{ pq : p, q \in P \}$.

::: proposition prop:ogh-cone (Nón dương) {lean="none: Mathlib has PartialOrder.ofSubmonoid for abelian groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm.

1. Nếu $\le$ làm cho $G$ thành một nhóm sắp thứ tự bộ phận, thì $P = G^+$ thỏa mãn $PP \subseteq P$, $P \cap P^{-1} = \{1\}$ và $g P g^{-1} = P$ với mọi $g \in G$.
2. Cho $P \subseteq G$ thỏa mãn ba điều kiện này. Đặt $a \le_P b$ khi $a^{-1} b \in P$. Khi đó $\le_P$ làm cho $G$ thành một nhóm sắp thứ tự bộ phận có nón dương $P$.
3. Các ánh xạ của (1) và (2) là các song ánh ngược nhau. Chúng cho tương ứng các thứ tự làm cho $G$ thành một nhóm sắp thứ tự bộ phận với các tập con có ba điều kiện đó.
4. Thứ tự $\le_P$ là toàn phần khi và chỉ khi $P \cup P^{-1} = G$.
:::

::: proof
(1) Cho $1 \le p$ và $1 \le q$. Nhân bất đẳng thức thứ hai với $p$ ở bên trái: $p \le pq$. Vậy $1 \le pq$. Cho $p \in P \cap P^{-1}$. Khi đó $1 \le p$ và $1 \le p^{-1}$, và bất đẳng thức thứ hai cho $p \le 1$. Vậy $p = 1$ theo tính phản đối xứng, và $1 \in P$ theo tính phản xạ. Nếu $1 \le p$, thì $1 = g 1 g^{-1} \le g p g^{-1}$. Vậy $g P g^{-1} \subseteq P$ với mỗi $g$. Thay $g$ bằng $g^{-1}$, ta được $g^{-1} P g \subseteq P$, tức là $P \subseteq g P g^{-1}$.

(2) Tập $P \cap P^{-1} = \{1\}$ chứa $1$, nên $a^{-1} a = 1 \in P$ và $\le_P$ có tính phản xạ. Nếu $a^{-1} b \in P$ và $b^{-1} a \in P$, thì $a^{-1} b$ nằm trong $P \cap P^{-1}$, nên $a = b$. Nếu $a^{-1} b$ và $b^{-1} c$ nằm trong $P$, thì $a^{-1} c = (a^{-1} b)(b^{-1} c) \in PP \subseteq P$. Vậy $\le_P$ là một thứ tự bộ phận. Cho $a \le_P b$ và $c \in G$. Khi đó $(ca)^{-1}(cb) = a^{-1} b \in P$, và $(ac)^{-1}(bc) = c^{-1}(a^{-1} b) c \in c^{-1} P c = P$. Cuối cùng, $1 \le_P g$ khi và chỉ khi $g \in P$.

(3) Theo (2), nón của $\le_P$ là $P$. Ngược lại, bắt đầu từ thứ tự $\le$ của một nhóm sắp thứ tự bộ phận. Phép nhân với $a^{-1}$ ở bên trái, rồi nhân trở lại với $a$, cho thấy rằng $a \le b$ khi và chỉ khi $1 \le a^{-1} b$. Vậy $\le$ là thứ tự $\le_P$ với $P = G^+$.

(4) Cho $\le_P$ là toàn phần và $g \in G$. So sánh $1$ với $g$: hoặc $g \in P$ hoặc $g^{-1} \in P$. Ngược lại, cho $P \cup P^{-1} = G$ và $a, b \in G$. Khi đó $a^{-1} b \in P$ hoặc $b^{-1} a = (a^{-1} b)^{-1} \in P$, nên $a \le_P b$ hoặc $b \le_P a$.
:::

::: definition def:ogh-ordered-group (Nhóm sắp thứ tự) {lean="none: Mathlib states this with LinearOrder, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một **nhóm sắp thứ tự** là một nhóm sắp thứ tự bộ phận có thứ tự là một [[total-order|thứ tự toàn phần]].
:::

Trong một nhóm abel, $g P g^{-1} = P$ đúng với mọi $P$. Vậy các thứ tự của một nhóm abel tương ứng với các tập con $P$ thỏa mãn $PP \subseteq P$ và $P \cap P^{-1} = \{1\}$.

::: example ex:ogh-po-examples (Ba nhóm sắp thứ tự bộ phận)
(1) Sắp thứ tự $\mathbb{Z}^n$ theo tọa độ: $u \le v$ khi $u_i \le v_i$ với mỗi $i$. Nón dương là $\mathbb{N}^n$, trong đó $\mathbb{N} = \{0, 1, 2, \dots\}$. Với $n \ge 2$, thứ tự này không toàn phần, vì cả $(1, -1)$ lẫn $(-1, 1)$ đều không nằm trong $\mathbb{N}^n$.

(2) Thứ tự từ điển trên $\mathbb{Z} \times \mathbb{Z}$ có nón dương
$$ P = \{ (a, b) : a > 0 \} \cup \{ (0, b) : b \ge 0 \} . $$ {#eq:ogh-lex-cone}
Cho $(a, b)$ và $(a', b')$ nằm trong $P$. Khi đó $a + a' \ge 0$. Nếu $a + a' > 0$, thì tổng nằm trong $P$. Nếu không, $a = a' = 0$ và $b + b' \ge 0$. Vậy $P + P \subseteq P$. Nếu $(a, b) \in P$ và $(-a, -b) \in P$, thì $a \ge 0$ và $-a \ge 0$, nên $a = 0$, và khi đó $b = 0$ theo cùng cách. Với mỗi $(a, b)$, hoặc $(a, b)$ hoặc $(-a, -b)$ nằm trong $P$. Vậy đây là một nhóm sắp thứ tự, như @fig:ogh-cone cho thấy.

(3) Cho $X$ là một không gian tôpô và $C(X)$ là nhóm cộng các [[continuous-function|hàm liên tục]] $X \to \mathbb{R}$. Đặt $f \le g$ khi $f(t) \le g(t)$ với mọi $t \in X$. Nón dương là tập các hàm có giá trị $\ge 0$. Với $X = [0, 1]$, thứ tự này không toàn phần: cả $t \mapsto t - 1/2$ lẫn hàm đối của nó đều không $\ge 0$.
:::

::: example ex:ogh-affine (Một nhóm không abel)
Cho $\mathrm{Aff}$ là nhóm các ánh xạ $T_{a,b} \colon t \mapsto at + b$ của $\mathbb{R}$, trong đó $a > 0$, với phép toán là phép hợp thành. Khi đó $T_{a,b} T_{a',b'} = T_{aa', ab' + b}$ và $T_{a,b}^{-1} = T_{1/a, -b/a}$. Cho $P$ là tập các $T_{a,b}$ với $a > 1$, hoặc với $a = 1$ và $b \ge 0$. Công thức tích cho $PP \subseteq P$: $aa' > 1$ trừ khi $a = a' = 1$, và khi đó $ab' + b = b' + b \ge 0$. Nếu $T_{a,b}$ và nghịch đảo của nó nằm trong $P$, thì $a \ge 1$ và $1/a \ge 1$, nên $a = 1$, và khi đó $b \ge 0$ và $-b \ge 0$. Vậy $P \cap P^{-1} = \{T_{1,0}\}$, và $P \cup P^{-1} = \mathrm{Aff}$. Phép liên hợp giữ nguyên hệ số góc, và $T_{c,d} T_{1,b} T_{c,d}^{-1} = T_{1,cb}$ với $c > 0$. Vậy $gPg^{-1} = P$, và $\mathrm{Aff}$ là một nhóm sắp thứ tự không abel.
:::

::: figure fig:ogh-cone {fig=a14-ogh-cone width=0.6}
Nón dương của $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển: các điểm $(a, b)$ với $a > 0$ và các điểm $(0, b)$ với $b \ge 0$. Nón này và nón đối của nó giao nhau tại $(0, 0)$ và phủ $\mathbb{Z}^2$.
:::

::: check chk:ogh-po-groups

1. Chứng tỏ rằng $P = \{1\}$ thỏa mãn ba điều kiện của @prop:ogh-cone. Nó cho thứ tự nào?
2. Tập các $(a, b) \in \mathbb{Z}^2$ thỏa mãn $a + b \ge 0$ có phải là một nón dương không?
:::
