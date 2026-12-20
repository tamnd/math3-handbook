---
title: Phân tích nguyên sơ
source: content/A4-rings/11-noetherian-rings/07-noeth-primary.md
source_hash: "eaf07880"
translator: agent
reviewed_by: ""
---

## Iđêan nguyên sơ

Trong $\mathbb{Z}$, phân tích $360 = 2^3 \cdot 3^2 \cdot 5$ cho iđêan $(360)$ dưới dạng một giao
$$ (360) = (8) \cap (9) \cap (5) , $$
vì một số là bội của $360$ khi và chỉ khi nó là bội của $8$, của $9$ và của $5$. Các iđêan ở vế phải là lũy thừa của các iđêan nguyên tố. Trong một vành không phải là UFD, phân tích của các phần tử có thể không còn, nhưng phép giao vẫn tồn tại dưới một dạng mới. Các mảnh là các iđêan nguyên sơ.

::: definition def:noeth-primary (Iđêan nguyên sơ)
Một iđêan $Q \neq R$ của một vành $R$ là một **iđêan nguyên sơ** nếu $ab \in Q$ và $a \notin Q$ kéo theo $b^n \in Q$ với một $n \geq 1$ nào đó.
:::

::: lean def:noeth-primary
:::

Một iđêan nguyên tố là nguyên sơ, với $n = 1$. Nói cách khác, $Q$ là nguyên sơ khi và chỉ khi $Q \neq R$ và mọi ước của không của $R/Q$ đều lũy linh. Lớp của $b$ là một ước của không của $R/Q$ khi $ab \in Q$ với một $a \notin Q$ nào đó, và nó lũy linh khi $b^n \in Q$.

*Căn* của một iđêan $I$ là tập
$$ \sqrt{I} = \{ a \in R : a^n \in I \text{ với một số } n \geq 1 \} . $$
Nó chứa $I$. Chẳng hạn $\sqrt{(12)} = (6)$ trong $\mathbb{Z}$, và $\sqrt{(x^2, y)} = (x, y)$ trong $F[x, y]$.

::: proposition prop:noeth-primary-radical (Căn của một iđêan nguyên sơ)
Nếu $Q$ là một iđêan nguyên sơ, thì $\sqrt{Q}$ là một iđêan nguyên tố, và nó là iđêan nguyên tố nhỏ nhất chứa $Q$.
:::

::: proof
Đặt $P = \sqrt{Q}$. Nếu $a^m \in Q$ và $b^n \in Q$, thì mỗi hạng tử $\binom{m+n}{k} a^k b^{m+n-k}$ của $(a + b)^{m+n}$ có $k \geq m$ hoặc $m + n - k \geq n$, nên nó nằm trong $Q$. Do đó $a + b \in P$, và $(ra)^m = r^m a^m \in Q$ cho $ra \in P$. Ngoài ra $-a \in P$, nên $P$ là một iđêan. Nó khác $R$, vì $1 \notin Q$. Cho $ab \in P$ với $a \notin P$. Khi đó $a^n b^n \in Q$ với một $n$ nào đó, và $a^n \notin Q$. Vậy $(b^n)^k \in Q$ với một $k$ nào đó, vì $Q$ nguyên sơ, và $b \in P$. Vậy $P$ là nguyên tố. Một iđêan nguyên tố $P'$ chứa $Q$ thì chứa $P$: nếu $a^n \in Q \subseteq P'$, thì $a \in P'$.
:::

::: lean prop:noeth-primary-radical
:::

Nếu $\sqrt{Q} = P$, ta nói $Q$ là *$P$-nguyên sơ*. Trong $\mathbb{Z}$, các iđêan nguyên sơ là các iđêan của ví dụ mở đầu.

::: proposition prop:noeth-primary-z (Các iđêan nguyên sơ của các số nguyên)
Các iđêan nguyên sơ của $\mathbb{Z}$ là $(0)$ và các iđêan $(p^k)$ với $p$ nguyên tố và $k \geq 1$. Căn của $(p^k)$ là $(p)$.
:::

::: proof
Iđêan $(0)$ là nguyên tố. Cho $p$ nguyên tố và $k \geq 1$. Nếu $a \in \mathbb{Z}$ nguyên tố cùng nhau với $p$, thì lớp của $a$ là một phần tử khả nghịch của $\mathbb{Z}/p^k$. Vậy một ước của không của $\mathbb{Z}/p^k$ là lớp của một bội của $p$, và lũy thừa bậc $k$ của nó bằng $0$. Do đó $(p^k)$ là nguyên sơ, và căn của nó là $(p)$. Nếu $n > 1$ có hai ước nguyên tố khác nhau, viết $n = p^k m$ với $p \nmid m$ và $m > 1$. Khi đó $p^k m \in (n)$, nhưng $p^k \notin (n)$, và không lũy thừa nào của $m$ nằm trong $(n)$, vì $p$ không chia hết nó. Vậy $(n)$ không nguyên sơ. Iđêan $(1)$ không nguyên sơ theo định nghĩa.
:::

@fig:noeth-primary-z biểu diễn các iđêan này thành các cột, mỗi cột ứng với một số nguyên tố, và tìm ra $(360)$ bằng cách lấy một iđêan từ mỗi cột trong ba cột.

::: figure fig:noeth-primary-z {fig=a4-noeth-primary-z width=0.75}
Các iđêan nguyên sơ $(p^k)$ của $\mathbb{Z}$ với $p = 2, 3, 5, 7$. Mỗi cột là dây chuyền $(p) \supsetneq (p^2) \supsetneq (p^3) \supsetneq \cdots$, và mọi iđêan trong cột có căn là $(p)$ ở trên cùng. Các iđêan $(8)$, $(9)$ và $(5)$ được đánh dấu: giao của chúng là $(360)$.
:::

## Nguyên sơ không phải là lũy thừa của một iđêan nguyên tố

Trong $F[x, y]$, iđêan $Q = (x^2, y)$ là nguyên sơ. Thương $F[x, y]/Q$ là $F[x]/(x^2)$, và các phần tử của nó là $c + dx$ với $c, d \in F$. Nếu $c \neq 0$, thì $c + dx$ khả nghịch với nghịch đảo $c^{-1} - c^{-2} d x$. Vậy mọi ước của không đều có $c = 0$, và $(dx)^2 = 0$. Căn của $Q$ là iđêan tối đại $(x, y)$. Nhưng $Q$ không phải là lũy thừa của một iđêan nguyên tố. Một lũy thừa $P^k$ với $\sqrt{P^k} = (x, y)$ có $P = (x, y)$, và
$$ (x, y)^2 = (x^2, xy, y^2) \subsetneq (x^2, y) \subsetneq (x, y) , $$
nên $Q$ nằm thực sự giữa hai lũy thừa liên tiếp.

::: pitfall pit:noeth-prime-power (Lũy thừa của một iđêan nguyên tố không nhất thiết nguyên sơ)
Chiều ngược lại cũng sai. Cho $R = F[x, y, z]/(xy - z^2)$ và cho $P$ là iđêan nguyên tố sinh bởi các lớp của $x$ và $z$, với $R/P \cong F[y]$. Khi đó $xy = z^2 \in P^2$. Nhưng $x \notin P^2$, và không lũy thừa nào của $y$ nằm trong $P$, nên $P^2$ không nguyên sơ. Tuy vậy, một lũy thừa của một iđêan tối đại luôn nguyên sơ, và @exr:noeth-two-decompositions chứng minh điều này cho $(x, y)^2$.
:::

## Định lý Lasker-Noether

::: theorem thm:noeth-lasker-noether (Phân tích nguyên sơ)
Cho $R$ là một vành Noether. Mọi iđêan $I \neq R$ là giao của hữu hạn iđêan nguyên sơ:
$$ I = Q_1 \cap Q_2 \cap \cdots \cap Q_r . $$
:::

::: proof
Gọi một iđêan $J \neq R$ là *bất khả quy* nếu $J = K \cap L$ với các iđêan $K$ và $L$ buộc $J = K$ hoặc $J = L$. Ta chứng minh hai khẳng định.

Thứ nhất, mọi iđêan $I \neq R$ là giao của hữu hạn iđêan bất khả quy. Cho $\mathcal{S}$ là tập các iđêan $I \neq R$ không có tính chất này, và giả sử nó khác rỗng. Theo @thm:noeth-equivalent, nó có một phần tử tối đại $I$. Khi đó $I$ không bất khả quy, nên $I = K \cap L$ với $K \neq I$ và $L \neq I$. Cả hai đều chứa thực sự $I$, và không iđêan nào bằng $R$, vì $I = K \cap R$ sẽ cho $I = K$. Theo tính tối đại, $K$ và $L$ không nằm trong $\mathcal{S}$. Vậy mỗi iđêan là giao hữu hạn của các iđêan bất khả quy, và $I$ cũng vậy, mâu thuẫn.

Thứ hai, mọi iđêan bất khả quy $Q$ là nguyên sơ. Các iđêan của $\bar R = R/Q$ tương ứng với các iđêan của $R$ chứa $Q$, và phép tương ứng của @thm:rquo-correspondence giữ nguyên quan hệ bao hàm, nên nó giữ nguyên phép giao. Vậy iđêan không của $\bar R$ là bất khả quy, và $\bar R$ là vành Noether theo @prop:noeth-quotient. Ta chứng minh mọi ước của không $b$ của $\bar R$ đều lũy linh. Cho $ab = 0$ với $a \neq 0$. Các linh hóa tử $\operatorname{Ann}(b^k) = \{ r : r b^k = 0 \}$ là các iđêan, và chúng tạo thành một dây chuyền tăng. Dây chuyền này dừng, nên $\operatorname{Ann}(b^n) = \operatorname{Ann}(b^{n+1})$ với một $n$ nào đó. Cho $y \in (a) \cap (b^n)$, chẳng hạn $y = ra = s b^n$. Khi đó $yb = rab = 0$, nên $s b^{n+1} = 0$, và $s \in \operatorname{Ann}(b^{n+1}) = \operatorname{Ann}(b^n)$. Vậy $y = s b^n = 0$, và $(a) \cap (b^n) = 0$. Vì $0$ bất khả quy và $(a) \neq 0$, ta được $(b^n) = 0$. Vậy $b$ lũy linh, và $Q$ là nguyên sơ.
:::

::: lean thm:noeth-lasker-noether
:::

Lasker chứng minh định lý cho các vành đa thức năm 1905 [@lasker1905]. Noether tìm ra chứng minh này cho mọi vành có điều kiện dây chuyền năm 1921 [@noether1921].

Trong $\mathbb{Z}$, phép phân tích là phân tích của phần tử sinh, như trong ví dụ mở đầu. Trong $F[x, y]$, nó có thể nói nhiều hơn một phân tích. Iđêan $I = (x^2, xy)$ là
$$ (x^2, xy) = (x) \cap (x^2, y) , $$
và @fig:noeth-primary-xy kiểm tra điều này bằng các hình bậc thang. Iđêan $(x)$ là nguyên tố và $(x^2, y)$ là $(x, y)$-nguyên sơ. Một đơn thức nằm trong cả hai iđêan khi và chỉ khi nó là bội của $x^2$ hoặc của $xy$.

::: figure fig:noeth-primary-xy {fig=a4-noeth-primary-xy width=0.9}
Phân tích $(x^2, xy) = (x) \cap (x^2, y)$ trong $F[x, y]$, với đơn thức $x^a y^b$ là điểm $(a, b)$. Bên trái, các đơn thức của $(x)$. Ở giữa, các đơn thức của $(x^2, y)$. Bên phải, các đơn thức của $(x^2, xy)$, là các điểm nằm trong cả hai miền tô đậm.
:::

Phép phân tích không duy nhất. Cùng iđêan đó cũng bằng $(x) \cap (x^2, xy, y^2)$, theo @exr:noeth-two-decompositions. Trong cả hai, các căn là $(x)$ và $(x, y)$. A7 chứng minh rằng trong một phân tích ngắn nhất, các căn chỉ phụ thuộc vào $I$, còn các iđêan nguyên sơ thì không nhất thiết.

Các đa tạp cho thấy một cái bóng của điều này. Theo @prop:noeth-variety-operations, $V(x^2, xy) = V(x) \cup V(x^2, y)$, là trục $y$ cùng với gốc tọa độ. Gốc tọa độ nằm trên trục $y$, nên đa tạp không thấy được iđêan thứ hai. Phân tích của iđêan ghi lại nhiều hơn tập không điểm của nó.

::: check chk:noeth-primary
1. $(12)$ có phải là một iđêan nguyên sơ của $\mathbb{Z}$ không? Còn $(49)$ thì sao?
2. Viết $(72)$ thành giao của các iđêan nguyên sơ của $\mathbb{Z}$.
3. Tìm căn của $(x^3, y^2)$ trong $F[x, y]$, và xác định iđêan này có nguyên sơ hay không.
:::
