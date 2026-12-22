---
title: "Bổ đề Artin-Rees"
source: content/A7-commutative-algebra/08-completion-artin-rees/04-acmp-artin-rees.md
source_hash: "e172cc1e"
translator: agent
reviewed_by: ""
---

Cho $N \subseteq M$. Tôpô mà $N$ thừa hưởng từ $M$ được cho bởi các môđun con $N \cap I^nM$. Đó có phải là tôpô $I$-adic của $N$ không? Luôn có $I^nN \subseteq N \cap I^nM$, nên ta tìm một bao hàm thức theo chiều ngược lại, với một độ dịch của chỉ số. Chứng minh gom mọi lũy thừa của $I$ vào một vành duy nhất.

## Đại số Rees

::: definition def:acmp-rees-algebra (Đại số Rees)
**Đại số Rees** của iđêan $I$ là vành con
$$ A[It] = \Big\{ \sum_{n} a_n t^n : a_n \in I^n \Big\} = A \oplus It \oplus I^2t^2 \oplus \cdots $$
của vành đa thức $A[t]$.
:::

::: lean def:acmp-rees-algebra
:::

Nó đóng với phép nhân, vì $I^m I^n \subseteq I^{m+n}$. Biến $t$ ghi lại lũy thừa của $I$ (@fig:acmp-rees). Phần tử $6t$ của $\mathbb{Z}[(2)t]$ nằm ở bậc $1$, còn $6 = 6t^0$ là một phần tử khác, ở bậc $0$. Phần tử $t$ không thuộc $\mathbb{Z}[(2)t]$, vì $1 \notin (2)$.

::: figure fig:acmp-rees {fig=a7-acmp-rees width=0.7}
Đại số Rees của $I = (2)$ trong $\mathbb{Z}$ vẽ thành một cột các thành phần phân bậc $I^nt^n$. Hàng $n$ đánh dấu các hệ số thuộc $I^n$ trong các số nguyên từ $-8$ đến $8$. Phép nhân với $2t$ đi từ mỗi hàng lên hàng kế tiếp.
:::

::: proposition prop:acmp-rees-noetherian (Đại số Rees là Noether)
Nếu $A$ là một vành Noether và $I$ là một iđêan của $A$, thì $A[It]$ là một vành Noether.
:::

::: proof
Đặt $I = (a_1, \dots, a_s)$. Mỗi phần tử của $I^n$ là một tổng các số hạng $a\, a_{i_1} \cdots a_{i_n}$ với $a \in A$. Vậy $A[It]$ được sinh như một $A$-đại số bởi $a_1t, \dots, a_st$, và ánh xạ $A[x_1, \dots, x_s] \to A[It]$ với $x_i \mapsto a_it$ là toàn ánh. Theo A4, @cor:noeth-polynomials, vành $A[x_1, \dots, x_s]$ và các vành thương của nó là Noether.
:::

::: lean prop:acmp-rees-noetherian
:::

Với một bộ lọc $(M_n)$ theo $I$ của $M$, cho $M^* = \bigoplus_{n \ge 0} M_nt^n$ là nhóm các tổng hữu hạn $\sum m_nt^n$ với $m_n \in M_n$. Nó là một môđun trên $A[It]$ qua $(at^i)(mt^n) = (am)\,t^{i+n}$, vì $I^iM_n \subseteq M_{i+n}$.

::: lemma lem:acmp-stable-finite (Ổn định nghĩa là hữu hạn sinh)
Cho $A$ là một vành Noether, $M$ là một $A$-môđun hữu hạn sinh và $(M_n)$ là một bộ lọc theo $I$ của $M$. Khi đó $(M_n)$ ổn định đúng khi $M^*$ là một $A[It]$-môđun hữu hạn sinh.
:::

::: proof
Mỗi $M_n$ là một $A$-môđun hữu hạn sinh, theo A4, @prop:noeth-fg-module. Nếu $IM_n = M_{n+1}$ với mọi $n \ge c$, thì $M_{n+c}t^{n+c} = (I^nt^n)(M_ct^c)$. Vậy các tập sinh hữu hạn của $M_0, M_1t, \dots, M_ct^c$ gộp lại sinh ra $M^*$.

Ngược lại, cho $M^*$ hữu hạn sinh. Các thành phần thuần nhất của các phần tử sinh cũng tạo thành một tập sinh hữu hạn, nên có một $c$ sao cho $M_0, \dots, M_ct^c$ sinh ra $M^*$. Với $n \ge c$, so sánh các số hạng bậc $n + 1$:
$$ M_{n+1} = \sum_{j=0}^{c} I^{n+1-j}M_j = I \sum_{j=0}^{c} I^{n-j}M_j \subseteq IM_n . $$
Vậy $M_{n+1} = IM_n$.
:::

::: lean lem:acmp-stable-finite
:::

## Bổ đề

::: theorem thm:acmp-artin-rees (Bổ đề Artin-Rees)
Cho $A$ là một vành Noether, $I$ là một iđêan, $M$ là một $A$-môđun hữu hạn sinh và $N \subseteq M$ là một môđun con. Khi đó bộ lọc $(N \cap I^nM)$ của $N$ là một bộ lọc $I$-ổn định. Vậy có một $c \ge 0$ sao cho
$$ N \cap I^nM = I^{n-c}(N \cap I^cM) \qquad \text{với mọi } n \ge c , $$ {#eq:acmp-artin-rees}
và nói riêng
$$ I^nN \subseteq N \cap I^nM \subseteq I^{n-c}N \qquad \text{với mọi } n \ge c . $$ {#eq:acmp-sandwich}
:::

::: proof
Bộ lọc $(I^nM)$ ổn định, nên $M^* = \bigoplus I^nM\,t^n$ là một $A[It]$-môđun hữu hạn sinh theo @lem:acmp-stable-finite. Đặt $N^* = \bigoplus (N \cap I^nM)\,t^n$. Nó đóng với tác động của $A[It]$, vì $I^i(N \cap I^nM) \subseteq N \cap I^{i+n}M$. Vậy nó là một môđun con của $M^*$. Theo @prop:acmp-rees-noetherian vành $A[It]$ là Noether, nên $N^*$ hữu hạn sinh (A4, @prop:noeth-fg-module). Theo @lem:acmp-stable-finite, lần này áp dụng cho môđun hữu hạn sinh $N$, bộ lọc $(N \cap I^nM)$ ổn định. Đây là @eq:acmp-artin-rees, và @eq:acmp-sandwich suy ra từ đó vì $N \cap I^cM \subseteq N$.
:::

::: lean thm:acmp-artin-rees
:::

Phát biểu này là **bổ đề Artin-Rees**. Theo @eq:acmp-sandwich, tôpô mà $N$ thừa hưởng từ $M$ là tôpô $I$-adic của $N$. Ta gọi số $c$ nhỏ nhất trong @eq:acmp-artin-rees là độ dịch.

::: example ex:acmp-artin-rees (Độ dịch cho một iđêan chính)
Cho $M = A = \mathbb{Z}$, $I = (2)$ và $N = (12)$. Khi đó $N \cap I^n = (12)$ với $n \le 2$, và $N \cap I^n = (3 \cdot 2^n) = I^{n-2}N$ với $n \ge 2$. Độ dịch là $c = 2$, tức số mũ của $2$ trong $12$ (@fig:acmp-artin-rees). Bây giờ cho $A = k[x_1, \dots, x_m]$, $I = (x_1, \dots, x_m)$ và $N = (f)$, trong đó $f \neq 0$ có các hạng tử bậc thấp nhất là bậc $d$. Các hạng tử bậc thấp nhất của một tích $gf$ là tích các hạng tử bậc thấp nhất, vì $A$ là một miền nguyên. Vậy với $n \ge d$, ta có $gf \in I^n$ đúng khi $g \in I^{n-d}$, và $N \cap I^n = I^{n-d}N$. Độ dịch là cấp của $f$ tại gốc tọa độ.
:::

::: figure fig:acmp-artin-rees {fig=a7-acmp-artin-rees width=0.8}
Hai bộ lọc của $N = (12)$ trong $\mathbb{Z}$ với $I = (2)$. Cột trái là bộ lọc cảm sinh $N \cap I^n$, và cột phải là bộ lọc $I^nN$. Từ $n = 2$ trở đi, mỗi phần tử ở cột trái bằng phần tử ở cột phải cao hơn hai bậc.
:::

Cả hai giả thiết đều cần thiết. Lấy $M = \mathbb{Q}$ trên $\mathbb{Z}$, $I = (2)$ và $N = \mathbb{Z}$. Khi đó $I^nM = \mathbb{Q}$, nên $N \cap I^nM = \mathbb{Z}$ với mọi $n$, và bộ lọc này không ổn định. Ở đây $M$ không hữu hạn sinh. Một vành không Noether xuất hiện trong @ex:acmp-roots-of-x.

::: check chk:acmp-artin-rees
1. Tìm độ dịch $c$ cho $N = (40)$ trong $\mathbb{Z}$ với $I = (2)$, và với $I = (5)$.
2. Cho $N = (y^2 - x^3)$ trong $A = k[x, y]$ và $I = (x, y)$. Viết $N \cap I^5$ thành một lũy thừa của $I$ nhân với $N$.
3. Những phần tử nào của $k[x][t]$ thuộc đại số Rees của $I = (x)$? Hãy viết nó thành một vành đa thức.
:::
