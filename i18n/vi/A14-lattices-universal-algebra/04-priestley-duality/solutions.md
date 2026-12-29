---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/04-priestley-duality/solutions.md
source_hash: "148ec452"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prd-opening

1. Các phần tử bất khả quy đối với hội là $a$, $d$ và $1$. Vậy các lọc nguyên tố là $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} d \subseteq \mathord{\uparrow} a$, một xích có ba điểm. Các tập trên của nó là $\varnothing$, $\{\mathord{\uparrow} a\}$, $\{\mathord{\uparrow} d, \mathord{\uparrow} a\}$ và toàn bộ xích. Chúng lập thành một xích có bốn phần tử, một bản sao của dàn.
2. Các tập trên là $\varnothing$, $\{y\}$ và $X$, và $\{x\}$ không phải là một tập trên. Một phần bù của $\{y\}$ phải rời nhau với $\{y\}$, và hai tập phải có hợp là $X$, nên nó phải là $\{x\}$. Vậy $\{y\}$ không có phần bù.
:::

::: answer chk:prd-ordered-spaces

1. Đó là $\varnothing$ và các tập $[n, \omega]$ với $n \ge 0$. Một tập trên khác rỗng chứa một số là $[m, \omega]$, với $m$ là số nhỏ nhất như thế. Tập trên khác rỗng duy nhất còn lại là $\{\omega\}$, và tập này không mở.
2. Không, nó chứa $2$ và không chứa $3$. Tập $\{\omega\}$ không mở, vì mỗi tập mở chứa $\omega$ đều chứa các số.
:::

::: answer chk:prd-dual-space

1. Đồng cấu bị chặn duy nhất $\mathbf{2} \to \mathbf{2}$ là ánh xạ đồng nhất. Vậy $X(\mathbf{2})$ có một điểm, đó là ánh xạ đồng nhất, tức là lọc nguyên tố $\{1\}$.
2. Lọc duy nhất của nó là chính $L$, và lọc này không thực sự. Vậy $X(L) = \varnothing$, và $\operatorname{ClopUp} \varnothing = \{\varnothing\}$ có một phần tử, đúng như @thm:prd-recover (1) dự đoán.
:::

::: answer chk:prd-recover

1. Các tập trên vừa mở vừa đóng là $\varnothing$, $\{y\}$ và $X$. Vậy $\varepsilon(x) = \{X\}$ và $\varepsilon(y) = \{\{y\}, X\}$. Ở đây $\varepsilon(x) \subseteq \varepsilon(y)$, vì $x < y$.
2. Với một số $n$, tập $\widehat{n}$ hữu hạn, còn $N$ vô hạn. Tập $\widehat{\omega}$ chứa $\mathord{\uparrow} \omega$, còn $N$ thì không.
:::

::: answer chk:prd-maps

1. Ở đây $X(\mathbf{3}) = \{\mathord{\uparrow} a, \mathord{\uparrow} 1\}$, và $h^{-1}(\{a, 1\}) = h^{-1}(\{1\}) = \{1\}$. Vậy $h^*$ biến cả hai điểm thành điểm duy nhất của $X(\mathbf{2})$. Nó là toàn ánh, đúng như @thm:prd-maps (4) dự đoán với $h$ đơn ánh.
2. Các ước bất khả quy đối với hội là $2$, $4$ và $3$, tức là các lũy thừa của số nguyên tố, với $2 < 4$. Vậy $X(L) = \{\mathord{\uparrow} 2, \mathord{\uparrow} 4, \mathord{\uparrow} 3\}$ với tôpô rời rạc. Quan hệ ngặt duy nhất của nó là $\mathord{\uparrow} 4 \subsetneq \mathord{\uparrow} 2$.
:::

::: answer chk:prd-uses

1. Không gian này có các điểm $x = \mathord{\uparrow} 1 < y = \mathord{\uparrow} a$, và các tập trên đóng của nó là $\varnothing$, $\{y\}$ và $X$. Chúng cho các lọc $\mathbf{3}$, $\{a, 1\}$ và $\{1\}$, và đó là tất cả các lọc của $\mathbf{3}$.
2. Không gian $2^1$ có hai điểm $0 < 1$ và ba tập trên. Vậy dàn đó là $0 < s < 1$, có ba phần tử.
:::

::: answer chk:prd-heyting

1. Điểm $0$ có $\mathord{\downarrow} 0 \cap \{0, 1\} = \{0\}$. Các điểm $1$ và $2$ cho $\{0, 1\} \not\subseteq \{0\}$. Vậy đáp số là $\{0\}$.
2. Đó là phần trong của $(-\infty, 0]$, tức là $(-\infty, 0)$.
:::

::: answer chk:prd-spectral

1. Cả năm tập, vì mỗi tập con của một không gian hữu hạn đều compact.
2. Không. Cho $Y$ là một không gian phổ và Hausdorff, và cho $x \ne y$ trong $Y$. Theo @thm:tcpt-compact-closed, mỗi tập mở compact đều đóng. Có một tập mở compact nằm trong tập mở $Y \setminus \{y\}$ và chứa $x$. Tập này vừa mở vừa đóng, khác rỗng và khác $Y$, nên $Y$ không liên thông.
:::

::: answer chk:prd-next

1. Tính compact. Lớp này cũng chỉ đòi hỏi một tiền thứ tự, không đòi hỏi một thứ tự bộ phận.
2. @thm:prd-recover (2): mỗi không gian Priestley $X$ đồng phôi và đẳng cấu thứ tự với $X(\operatorname{ClopUp} X)$.
:::

## Bài tập

::: solution exr:prd-chain
Cho $L$ là $c_1 < c_2 < \dots < c_n$. Mỗi lọc thực sự của một xích đều là nguyên tố, như trong @ex:prd-omega-dual, và mỗi lọc của một dàn hữu hạn có dạng $\mathord{\uparrow} c_k$. Lọc đó thực sự khi và chỉ khi $k \ge 2$, nên có $n - 1$ lọc nguyên tố. Vì $\mathord{\uparrow} c_k \subseteq \mathord{\uparrow} c_l$ khi và chỉ khi $l \le k$, các lọc này lập thành một xích.
:::

::: solution exr:prd-square
Theo @sec:prd-opening, các lọc nguyên tố là $\mathord{\uparrow} b$ và $\mathord{\uparrow} c$, và không lọc nào chứa lọc kia. Không gian này rời rạc theo @prop:prd-finite, và mỗi tập con trong bốn tập con của nó là một tập trên vừa mở vừa đóng. Ánh xạ của @thm:prd-recover (1) cho $0 \mapsto \varnothing$, $b \mapsto \{\mathord{\uparrow} b\}$, $c \mapsto \{\mathord{\uparrow} c\}$ và $1 \mapsto X$. Nó là một song ánh bảo toàn thứ tự theo cả hai chiều, nên nó là một đẳng cấu.
:::

::: solution exr:prd-two-by-three
Các phần tử của $\mathbf{2} \times \mathbf{3}$ là các cặp $(i, c)$. Chỉ có $(0, 0)$ nằm dưới $(1, 0)$, và điều tương tự đúng với $(0, a)$. Các phần tử nằm dưới $(0, 1)$ là $(0, 0)$ và $(0, a)$, với hội là $(0, a)$. Vậy ba phần tử này bất khả quy đối với hội. Các phần tử còn lại thì không, vì $(0, 0)$ là phần tử nhỏ nhất, $(1, a) = (1, 0) \vee (0, a)$ và $(1, 1) = (1, 0) \vee (0, 1)$.

Theo @prop:prd-finite, $X(\mathbf{2} \times \mathbf{3})$ là không gian rời rạc gồm các điểm $u = \mathord{\uparrow} (1, 0)$, $x = \mathord{\uparrow} (0, 1)$ và $y = \mathord{\uparrow} (0, a)$. Quan hệ ngặt duy nhất của nó là $x < y$. Các tập trên của nó là $\varnothing$, $\{y\}$, $\{x, y\}$, $\{u\}$, $\{u, y\}$ và toàn bộ không gian. Mọi tập trên này đều vừa mở vừa đóng, và có sáu tập, mỗi tập ứng với một phần tử của $\mathbf{2} \times \mathbf{3}$.
:::

::: solution exr:prd-closed-order
Cho $x \not\le y$. Có một tập trên vừa mở vừa đóng $U$ chứa $x$ và không chứa $y$. Khi đó $U \times (X \setminus U)$ là một tập mở của $X \times X$ chứa $(x, y)$. Nếu $(x', y')$ nằm trong tập này, thì $x' \in U$ và $y' \notin U$, nên $x' \not\le y'$, vì $U$ là một tập trên. Vậy phần bù của thứ tự là mở.
:::

::: solution exr:prd-ideals
Đặt $\Theta(I) = \bigcup_{a \in I} \widehat{a}$ và $\Lambda(O) = \{a : \widehat{a} \subseteq O\}$. Mỗi $\Theta(I)$ là một tập trên mở, và $\Theta$ bảo toàn quan hệ bao hàm. Theo @thm:prd-dual-space (2), $\Lambda(O)$ chứa $0$, là một tập dưới, và đóng đối với phép hội, nên nó là một iđêan.

Theo @cor:prd-clopen-basis, một tập trên mở $O$ là hợp của các tập trên vừa mở vừa đóng nằm trong nó. Theo @thm:prd-recover (1), đó là các tập $\widehat{a}$ với $a \in \Lambda(O)$, nên $\Theta(\Lambda(O)) = O$.

Cho $I$ là một iđêan. Nếu $a \in I$, thì $\widehat{a} \subseteq \Theta(I)$, nên $I \subseteq \Lambda(\Theta(I))$. Cho $\widehat{b} \subseteq \Theta(I)$. Tập $\widehat{b}$ đóng, nên nó compact, và có hữu hạn tập $\widehat{a_1}, \dots, \widehat{a_n}$ với $a_i \in I$ phủ nó. Đặt $a = a_1 \vee \dots \vee a_n$, với $a = 0$ khi $n = 0$. Khi đó $a \in I$ và $\widehat{b} \subseteq \widehat{a}$. Theo @thm:prd-recover (1), $b \le a$, nên $b \in I$. Vậy $\Lambda(\Theta(I)) = I$, và $\Theta$ là một song ánh.
:::

::: solution exr:prd-onto
Cho $b \in M$, và đặt $A = h^*(\widehat{b})$ và $B = h^*(X(M) \setminus \widehat{b})$. Các tập $\widehat{b}$ và $X(M) \setminus \widehat{b}$ đóng trong một không gian compact, nên chúng compact (@thm:tcpt-closed-subset). Các ảnh $A$ và $B$ của chúng compact theo @thm:tcpt-image. Chúng đóng trong không gian Hausdorff $X(L)$ theo @thm:tcpt-compact-closed.

Cho $h^*(G) \in A$ và $h^*(G') \in B$, với $b \in G$ và $b \notin G'$. Nếu $h^*(G) \subseteq h^*(G')$, thì $G \subseteq G'$, vì $h^*$ là một phép nhúng thứ tự. Điều này cho $b \in G'$, vô lý. Vậy $h^*(G) \not\subseteq h^*(G')$.

Theo @thm:prd-recover (1), các tập trên vừa mở vừa đóng của $X(L)$ là các tập $\widehat{a}$. Vậy @lem:prd-separate cho một $a \in L$ với $A \subseteq \widehat{a}$ và $\widehat{a} \cap B = \varnothing$. Theo @thm:prd-maps (1), $G \in \widehat{h(a)}$ khi và chỉ khi $h^*(G) \in \widehat{a}$. Điều này đúng với $G \in \widehat{b}$ và sai với $G \notin \widehat{b}$. Vậy $\widehat{h(a)} = \widehat{b}$, và $h(a) = b$ theo @thm:prd-recover (1).
:::

::: solution exr:prd-finite-subsets
Hợp và giao của hai tập hữu hạn là hữu hạn. Hợp với $\mathbb{N}$ là $\mathbb{N}$, và giao với $\mathbb{N}$ là tập còn lại. Vậy $L$ là một dàn con của $\mathcal{P}(\mathbb{N})$ với phần tử nhỏ nhất $\varnothing$ và phần tử lớn nhất $\mathbb{N}$, và nó phân phối.

Với $n \in \mathbb{N}$, gọi $F_n$ là tập các $a \in L$ với $n \in a$. Nó là một lọc thực sự, và nó nguyên tố. Đặt $F_\infty = \{\mathbb{N}\}$. Nó là một lọc thực sự. Nó nguyên tố, vì hợp của hai tập hữu hạn không phải là $\mathbb{N}$.

Đây là tất cả các lọc nguyên tố. Cho $F$ là một lọc nguyên tố chứa một tập hữu hạn $a$. Khi đó $a \ne \varnothing$, và $a$ là hội của các điểm của nó. Vậy $\{n\} \in F$ với ít nhất một $n$, và $F_n \subseteq F$. Nếu $b \in F$ và $n \notin b$, thì $\{n\} \cap b = \varnothing$ nằm trong $F$, điều này sai. Vậy $F = F_n$. Một lọc nguyên tố không chứa tập hữu hạn nào là $F_\infty$.

Trong thứ tự này, $F_\infty$ nằm dưới mọi $F_n$, và $\{n\} \in F_n \setminus F_m$ với $m \ne n$. Vậy không có quan hệ nào khác. Với $a$ hữu hạn, tập $\widehat{a} = \{F_n : n \in a\}$ hữu hạn, và $\widehat{\mathbb{N}} = X(L)$. Vậy mỗi $F_n$ là một điểm cô lập. Các tập mở chứa $F_\infty$ chứa mọi $F_n$, trừ hữu hạn điểm. Vậy $X(L)$ là không gian $\mathbb{N}^*$ với $F_\infty$ là điểm ở vô cực. Các tập trên vừa mở vừa đóng là các tập hữu hạn gồm các điểm $F_n$ và $X(L)$, một bản sao của $L$.
:::

::: solution exr:prd-compute
Hàm `DistributiveLattices` của gói liệt kê các dàn phân phối có $n$ phần tử, sai khác một đẳng cấu. Phép thử `TestEightElements` chạy hàm này với $n = 8$. Nó tìm được $15$ dàn. Với mỗi dàn, `JoinSpace` dựng $J(L)$ với thứ tự đảo ngược, và `UpSetLattice` lập dàn các tập trên của nó. Sau đó `Isomorphic` kiểm tra rằng kết quả là $L$. Bảng sau đếm các dàn theo số phần tử của $J(L)$.

| $\lvert J(L) \rvert$ | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| số dàn | 1 | 2 | 6 | 5 | 1 |

Với $\lvert J(L) \rvert = 3$, tập sắp thứ tự $J(L)$ là một phản xích, và $L = 2^3$. Với $7$, nó là một xích, và $L$ là một xích. Hai tập sắp thứ tự có bốn phần tử là một xích có ba phần tử cùng với một điểm riêng rẽ, và tập sắp thứ tự $a < c$, $b < c$, $b < d$. Số phần tử của $J(L)$ là độ dài của xích dài nhất trong $L$. Một xích trong $L$ có nhiều nhất $8$ phần tử, nên độ dài đó nhiều nhất là $7$. Vì $L$ có nhiều nhất $2^{\lvert J(L) \rvert}$ phần tử, nên $\lvert J(L) \rvert \ge 3$.
:::

::: solution exr:prd-open-heyting
Các tập mở lập thành một dàn bị chặn với $\cup$ và $\cap$, với phần tử nhỏ nhất $\varnothing$ và phần tử lớn nhất $X$. Gọi $W$ là phần trong của $(X \setminus U) \cup V$. Tập này mở, và $U \cap W \subseteq U \cap ((X \setminus U) \cup V) \subseteq V$. Nếu $O$ mở và $U \cap O \subseteq V$, thì $O \subseteq (X \setminus U) \cup V$. Vì $O$ mở, $O \subseteq W$. Vậy $W$ là tập mở lớn nhất như thế.
:::

::: solution exr:prd-heyting-distributive
Trước hết, $c \le a \to b$ khi và chỉ khi $a \wedge c \le b$. Một chiều là định nghĩa. Với chiều còn lại, $a \wedge c \le a \wedge (a \to b) \le b$.

Đặt $d = (a \wedge b) \vee (a \wedge c)$. Vì $a \wedge b \le d$, ta có $b \le a \to d$, và tương tự $c \le a \to d$. Vậy $b \vee c \le a \to d$, và điều này cho $a \wedge (b \vee c) \le d$. Bất đẳng thức ngược lại đúng trong mỗi dàn. Vậy luật phân phối thứ nhất đúng.
:::

::: solution exr:prd-spec-z
(1) Các iđêan của $\mathbb{Z}$ là các tập $n\mathbb{Z}$ với $n \ge 0$, và các iđêan nguyên tố là $(0)$ và các $(p)$ với $p$ nguyên tố. Ta có $V((0))$ là toàn bộ không gian và $V((1)) = \varnothing$. Với $n \ge 2$, $V((n))$ là tập hữu hạn các $(p)$ với $p \mid n$. Mỗi tập hữu hạn các iđêan $(p_1), \dots, (p_k)$ là $V((p_1 \cdots p_k))$. Vậy các tập đóng là toàn bộ không gian và các tập hữu hạn gồm các iđêan $(p)$. Các phần bù của chúng là $\varnothing$ và các tập chứa $(0)$ và chỉ thiếu hữu hạn $(p)$.

(2) Cho $U$ là một tập mở khác rỗng và $\mathcal{W}$ là một phủ mở của $U$. Có một $W \in \mathcal{W}$ chứa $(0)$, và nó chỉ thiếu hữu hạn điểm của $U$. Thêm hữu hạn thành viên của $\mathcal{W}$ phủ các điểm này. Vậy mỗi tập mở đều compact. Do đó không gian này compact, và các tập mở compact của nó lập thành một cơ sở đóng đối với phép giao.

Một tập hữu hạn có từ hai điểm $(p) \ne (q)$ trở lên là hợp của $\{(p)\}$ và phần còn lại, cả hai đều đóng và thực sự. Vậy nó không bất khả quy. Tập $\{(p)\}$ đóng, nên nó là bao đóng của $(p)$, và không phải là bao đóng của điểm nào khác. Toàn bộ không gian là bất khả quy, vì hai tập hữu hạn không phủ được nó. Nó là bao đóng của $(0)$, vì nó là tập đóng duy nhất chứa $(0)$, và nó không phải là bao đóng của $(p)$ nào. Vậy không gian này là sober, và nó là không gian phổ.

(3) Cho không gian này tôpô của @thm:prd-spectral (2), sinh bởi các tập mở compact và các phần bù của chúng. Ở đây mỗi tập mở đều compact theo (2), nên các tập mở và các tập đóng sinh ra tôpô này. Vậy mỗi tập hữu hạn gồm các iđêan $(p)$ trở thành tập mở, và mỗi $(p)$ là một điểm cô lập. Tập đóng duy nhất chứa $(0)$ là toàn bộ không gian. Vậy các lân cận của $(0)$ là các tập mở chứa nó. Không gian này là compact hóa một điểm của tập rời rạc gồm các $(p)$, với $(0)$ ở vô cực. Bao đóng của $(0)$ là toàn bộ không gian, và bao đóng của $(p)$ là $\{(p)\}$. Vậy $(p) < (0)$ với mỗi số nguyên tố $p$, và không có quan hệ ngặt nào khác. Đây là không gian của @exr:prd-finite-subsets với thứ tự đảo ngược.
:::

::: solution exr:prd-generators
Cho $U$ là một tập trên vừa mở vừa đóng và $x \in U$. Cho $y \notin U$. Khi đó $x \not\le y$, vì $U$ là một tập trên. Vậy có một $s$ với $x(s) = 1$ và $y \notin e(s)$. Các tập mở $2^S \setminus e(s)$ với $x(s) = 1$ phủ tập compact $2^S \setminus U$. Vậy hữu hạn tập trong số chúng phủ tập đó, với $s$ chạy trong một tập hữu hạn $T_x$. Khi đó $x \in e(T_x) \subseteq U$, với $T_x = \varnothing$ khi $U = 2^S$.

Các tập mở $e(T_x)$ với $x \in U$ phủ tập compact $U$. Vậy $U$ là hợp của hữu hạn tập trong số chúng, và là hợp rỗng khi $U = \varnothing$. Trong $\operatorname{ClopUp} 2^S$, tập $e(T)$ là giao của các phần tử sinh $e(s)$ với $s \in T$. Một hợp hữu hạn là một hội hữu hạn. Cùng với @prop:prd-free, điều này chứng minh khẳng định cuối cùng.
:::

::: solution exr:prd-products
Cho $L \cong L_1 \times L_2$, với $0 \ne 1$ trong cả hai thừa số. Theo @thm:prd-maps, một đẳng cấu cho một phép đồng phôi và đẳng cấu thứ tự giữa các không gian đối ngẫu, nên ta có thể giả sử $L = L_1 \times L_2$. Đặt $d_1 = (1, 0)$ và $d_2 = (0, 1)$. Khi đó $d_1 \wedge d_2 = 0$ và $d_1 \vee d_2 = 1$. Vậy $\widehat{d_1}$ và $\widehat{d_2}$ là hai tập trên vừa mở vừa đóng rời nhau có hợp là $X(L)$. Chúng khác rỗng, vì $d_i \ne 0$ và $a \mapsto \widehat{a}$ là đơn ánh. Cho $F \in \widehat{d_1}$ và $G \in \widehat{d_2}$. Nếu $F \subseteq G$, thì $G \in \widehat{d_1}$, điều này sai. Tương tự, $G \subseteq F$ là sai.

Ngược lại, cho $X(L) = K_1 \cup K_2$ như trong phát biểu. Nếu $F \in K_1$ và $F \subseteq G$, thì $G \notin K_2$, nên $G \in K_1$. Vậy $K_1$ là một tập trên, và $K_2$ cũng vậy. Mỗi $K_i$ đóng, nên nó compact. Với thứ tự cảm sinh, nó là một không gian Priestley, vì $U \cap K_i$ là một tập trên vừa mở vừa đóng của $K_i$ với mỗi $U \in \operatorname{ClopUp} X(L)$. Ánh xạ $U \mapsto (U \cap K_1, U \cap K_2)$ là một đồng cấu bị chặn từ $\operatorname{ClopUp} X(L)$ vào $\operatorname{ClopUp} K_1 \times \operatorname{ClopUp} K_2$. Nó là đơn ánh, vì $U$ là hợp của hai phần đó.

Nó là toàn ánh. Cho $U_i$ là một tập trên vừa mở vừa đóng của $K_i$ với $i = 1, 2$. Vì $K_i$ vừa mở vừa đóng, $U_1 \cup U_2$ vừa mở vừa đóng trong $X(L)$. Nó là một tập trên, vì mỗi $K_i$ là một tập trên. Theo @thm:prd-recover (1), $L$ đẳng cấu với tích này. Mỗi thừa số có hai phần tử $\varnothing \ne K_i$.
:::

::: solution exr:prd-local-ring
Tập $R$ chứa $(0, 0)$ và $(1, 1)$, và nó đóng đối với phép cộng và phép lấy phần tử đối. Nó đóng đối với phép nhân, vì $aa' - bb' = a(a' - b') + (a - b)b'$. Vậy $R$ là một vành. Theo @ex:prd-two-point-spectrum, các phần tử khả nghịch của $S$ là các phần tử nằm ngoài $pS$; $0$ và $pS$ là các iđêan nguyên tố duy nhất của $S$.

(1) Cho $(a, b) \in R$. Vì $a - b \in pS$, ta có $a \in pS$ khi và chỉ khi $b \in pS$. Nếu $a \notin pS$, thì $a$ và $b$ là các phần tử khả nghịch của $S$, và $a^{-1} - b^{-1} = (b - a) a^{-1} b^{-1} \in pS$. Vậy $(a^{-1}, b^{-1})$ nằm trong $R$, và $(a, b)$ là một phần tử khả nghịch của $R$. Nếu $a \in pS$, thì $a$ không khả nghịch trong $S$, nên $(a, b)$ không khả nghịch trong $R$. Vậy các phần tử không khả nghịch lập thành $M = \{(a, b) \in R : a \in pS\}$, và đây là một iđêan vì $pS$ là một iđêan. Một iđêan thực sự không chứa phần tử khả nghịch nào, nên nó nằm trong $M$. Vậy $M$ là iđêan tối đại duy nhất.

(2) Iđêan $M$ là nguyên tố. Thật vậy, $(a, b)(a', b') \in M$ cho $aa' \in pS$, nên $a \in pS$ hoặc $a' \in pS$. Đặt $\pi_1(a, b) = a$ và $\pi_2(a, b) = b$. Các đồng cấu vành $R \to S$ này là toàn ánh, vì $(a, a) \in R$. Hạt nhân của chúng là
$$ P_1 = \{(0, b) : b \in pS\} , \quad P_2 = \{(a, 0) : a \in pS\} . $$
Hạt nhân của một đồng cấu lên miền nguyên $S$ là nguyên tố, nên $P_1$ và $P_2$ là nguyên tố. Cả hai đều nằm trong $M$. Ba iđêan này phân biệt, vì $(0, p) \in P_1 \setminus P_2$, $(p, 0) \in P_2 \setminus P_1$ và $(p, p) \in M \setminus (P_1 \cup P_2)$.

Cho $Q$ là một iđêan nguyên tố. Các phần tử $(p, 0)$ và $(0, p)$ nằm trong $R$, và tích $0$ của chúng nằm trong $Q$. Vậy $Q$ chứa một trong hai phần tử đó, chẳng hạn $(0, p)$; trường hợp kia là đối xứng. Cho $(0, b) \in P_1$, và viết $b = pb'$ với $b' \in S$. Khi đó $(0, b) = (0, p)(b', b') \in Q$, nên $P_1 \subseteq Q$.

Đặt $J = \pi_1(Q)$; đây là một iđêan của $S$, vì $\pi_1$ là toàn ánh. Nếu $\pi_1(r) = \pi_1(q)$ với $q \in Q$, thì $r - q \in P_1 \subseteq Q$, nên $r \in Q$. Vậy $Q = \pi_1^{-1}(J)$. Iđêan $J$ là nguyên tố. Nó không chứa $1$, vì $(1, 1) \notin Q$. Nếu $cc' \in J$, thì $(c, c)(c', c') \in Q$, nên $c \in J$ hoặc $c' \in J$. Vậy $J = 0$ và $Q = P_1$, hoặc $J = pS$ và $Q = M$. Do đó $P_1$, $P_2$ và $M$ là các iđêan nguyên tố duy nhất.

(3) Các tập đóng là các tập $V(I)$. Mỗi $V(I)$ là một tập trên đối với quan hệ bao hàm, vì một iđêan nguyên tố chứa một phần tử của $V(I)$ thì chứa $I$. Trong thứ tự này có $P_1 \subseteq M$ và $P_2 \subseteq M$, và không có quan hệ ngặt nào khác. Các tập trên của nó là $\varnothing$, $\{M\}$, $\{P_1, M\}$, $\{P_2, M\}$ và toàn bộ tập. Chúng là $V(R)$, $V(M)$, $V(P_1)$, $V(P_2)$ và $V(0)$, nên chúng là các tập đóng.

Các tập mở là các phần bù của chúng: $\varnothing$, $\{P_1, P_2\}$, $\{P_2\}$, $\{P_1\}$ và toàn bộ tập. Song ánh $M \mapsto x$, $P_1 \mapsto y$, $P_2 \mapsto z$ biến các tập này thành năm tập trên của @fig:prd-spectral. Vậy nó là một phép đồng phôi. Nó biến bao đóng $\{P_1, M\}$ của $P_1$ thành bao đóng $\{x, y\}$ của $y$.
:::

::: solution exr:prd-lean
Tập `Set.Ici x` gồm các phần tử nằm trên $x$ là một tập trên theo `IsUpperSet.Ici`. Mỗi tập đều vừa mở vừa đóng trong một không gian rời rạc theo `isClopen_discrete`. Tập đó chứa $x$, và không chứa $y$ theo giả thiết. Cùng một hạng thức với `Set.Ici _` cho một instance `PriestleySpace α`. Khi đó `exists_isClopen_upper_of_not_le` cho kết quả, vì bổ đề này chỉ cần `[Preorder α]` và `[PriestleySpace α]`. Mathlib chứng minh bổ đề trực tiếp từ lớp này, không cần lập luận tôpô nào. Lời giải đã được kiểm tra với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.

```lean
import Mathlib.Topology.Order.Priestley
import Mathlib.Topology.Clopen
import Mathlib.Order.Interval.Set.Basic

example {α : Type*} [PartialOrder α] [TopologicalSpace α] [DiscreteTopology α] {x y : α}
    (h : ¬x ≤ y) : ∃ U : Set α, IsClopen U ∧ IsUpperSet U ∧ x ∈ U ∧ y ∉ U :=
  ⟨Set.Ici x, isClopen_discrete _, IsUpperSet.Ici x, Set.self_mem_Ici, h⟩
```
:::
