---
title: Định lý Cantor
source: content/F1-proofs/10-cardinality/06-cantor-theorem.md
source_hash: "930ea2f5"
translator: agent
reviewed_by: ""
---

Lập luận đường chéo không dùng điều gì đặc biệt của $\mathbb{N}$. Ở dạng tập hợp, nó lấy một danh sách $S_0, S_1, \dots$ các tập con của $\mathbb{N}$ và dựng tập $D$ gồm các $k$ với $k \notin S_k$. Thay danh sách bằng một hàm từ một tập $A$ bất kỳ tới tập lũy thừa của nó, và cùng tập $D$ đó lại xuất hiện. Kết quả là mỗi tập đều nhỏ hơn tập lũy thừa của nó.

## Định lý

::: theorem thm:cantor-power-set (Định lý Cantor)
Cho $A$ là một tập. Không có hàm $f \colon A \to \mathcal{P}(A)$ nào là toàn ánh.
:::

::: proof
Cho $f \colon A \to \mathcal{P}(A)$ là một hàm bất kỳ, và đặt
$$ D = \{x \in A \mid x \notin f(x)\} . $$
Khi đó $D$ là một tập con của $A$, nên $D \in \mathcal{P}(A)$. Giả sử $D = f(a)$ với một $a \in A$ nào đó. Nếu $a \in D$, thì theo định nghĩa của $D$, $a \notin f(a) = D$. Nếu $a \notin D$, thì $a \notin f(a)$, nên $a \in D$ theo định nghĩa của $D$. Cả hai trường hợp đều dẫn tới mâu thuẫn. Vậy $D$ không phải là một giá trị của $f$, và $f$ không là toàn ánh.
:::

::: lean thm:cantor-power-set
:::

@fig:cantor-set-d minh họa chứng minh cho một tập có bốn phần tử. Mỗi phần tử $x$ được gửi tới một tập con $f(x)$, và $x$ thuộc $D$ khi nó không nằm trong tập con của chính nó. Tập $D$ khác $f(x)$ ở phần tử $x$, với mỗi $x$.

::: figure fig:cantor-set-d {fig=f1-cantor-set-d width=0.8}
Một hàm $f$ từ $A = \{a, b, c, d\}$ tới $\mathcal{P}(A)$. Các phần tử được tô màu là những phần tử không nằm trong ảnh của chính nó: $b \notin \{c\}$ và $c \notin \varnothing$. Chúng tạo thành $D = \{b, c\}$, và không mũi tên nào kết thúc ở $D$.
:::

::: example ex:card-cantor-small (Tập D của một hàm nhỏ)
Cho $A = \{1, 2, 3\}$ và $f(1) = \{1, 2\}$, $f(2) = \{1, 3\}$, $f(3) = \{2\}$. Khi đó $1 \in f(1)$, $2 \notin f(2)$ và $3 \notin f(3)$, nên $D = \{2, 3\}$. Quả thật $D$ không trùng với giá trị nào trong ba giá trị. Với một tập hữu hạn, định lý không có gì bất ngờ, vì $A$ có $n$ phần tử và $\mathcal{P}(A)$ có $2^n > n$ phần tử (@prop:sets-power-set-size). Điểm mấu chốt là chứng minh không đếm, nên nó dùng được cho mọi tập.
:::

Hãy so sánh chứng minh này với nghịch lý Russell (@thm:russell). Tập $R$ của Russell là tập các tập $x$ với $x \notin x$, và câu hỏi “$R \in R$ không?” không có câu trả lời nhất quán. Tập $D$ của Cantor là tập các $x$ với $x \notin f(x)$, và câu hỏi “$D = f(a)$ không?” không có câu trả lời nhất quán. Russell tìm ra nghịch lý của mình năm 1901, khi ông đọc chứng minh của Cantor và áp dụng nó cho tập của mọi tập. Cùng lập luận đó chứng minh rằng không có tập của mọi tập (@exr:card-no-universal-set).

## So sánh cỡ

Các tập cùng lực lượng có cùng cỡ. Để nói một tập lớn không quá một tập khác, ta dùng đơn ánh.

::: definition def:card-at-most (Lớn không quá)
Ta viết $A \preceq B$ nếu có một hàm đơn ánh $A \to B$, và ta nói $A$ lớn không quá $B$. Ta viết $A \prec B$ nếu $A \preceq B$ và $A \not\approx B$, và nói $A$ nhỏ hơn $B$.
:::

::: lean def:card-at-most
:::

Quan hệ $\preceq$ phản xạ nhờ hàm đồng nhất, và bắc cầu theo @prop:comp-injective. Nếu $A \subseteq B$, thì $A \preceq B$ nhờ ánh xạ bao hàm $a \mapsto a$. Nếu $A \approx B$, thì $A \preceq B$. Theo @prop:countable-iff-injection, một tập $A$ đếm được khi và chỉ khi $A \preceq \mathbb{N}$. Với các tập hữu hạn, $A \preceq B$ nghĩa là $\lvert A \rvert \leq \lvert B \rvert$, theo @cor:card-pigeonhole.

::: corollary cor:card-power-larger (Mỗi tập nhỏ hơn tập lũy thừa của nó)
Với mỗi tập $A$, $A \prec \mathcal{P}(A)$.
:::

::: proof
Hàm $a \mapsto \{a\}$ từ $A$ tới $\mathcal{P}(A)$ là đơn ánh, vì $\{a\} = \{a'\}$ cho $a = a'$. Vậy $A \preceq \mathcal{P}(A)$. Một song ánh từ $A$ tới $\mathcal{P}(A)$ sẽ là toàn ánh, điều mà @thm:cantor-power-set loại trừ. Vậy $A \not\approx \mathcal{P}(A)$.
:::

::: lean cor:card-power-larger
:::

Áp dụng hệ quả này nhiều lần liên tiếp:
$$ \mathbb{N} \prec \mathcal{P}(\mathbb{N}) \prec \mathcal{P}(\mathcal{P}(\mathbb{N})) \prec \mathcal{P}(\mathcal{P}(\mathcal{P}(\mathbb{N}))) \prec \cdots $$
Theo tính bắc cầu của $\preceq$, mỗi tập của chuỗi này lớn không quá mỗi tập đứng sau nó. Nó có nhỏ hơn hẳn không? Từ $A \prec B$ và $B \prec C$, ta có $A \preceq C$, nhưng $A \approx C$ sẽ cho $C \preceq B$, qua $C \approx A \preceq B$. Khi đó định lý Schröder-Bernstein ở mục sau cho $B \approx C$, điều này sai. Vậy mỗi tập của chuỗi nhỏ hơn mỗi tập đứng sau nó, và có vô số cỡ khác nhau của các tập vô hạn. @fig:cardinal-ladder vẽ những bậc đầu tiên.

::: figure fig:cardinal-ladder {fig=f1-cardinal-ladder width=0.62}
Chiếc thang các cỡ. Bên dưới là các cỡ hữu hạn $0, 1, 2, \dots$. Phía trên chúng, các tập đếm được $\mathbb{N}$, $\mathbb{Z}$ và $\mathbb{Q}$ có chung một cỡ, còn $\mathcal{P}(\mathbb{N})$ và $\mathbb{R}$ có chung một cỡ lớn hơn (@ex:card-reals-power-set). Mỗi tập lũy thừa là một bậc đi lên, và chiếc thang không có bậc trên cùng.
:::

::: pitfall pit:card-power-set-map
Định lý Cantor nói rằng không có hàm nào từ $A$ tới $\mathcal{P}(A)$ là toàn ánh. Nó không nói rằng không có hàm nào từ $\mathcal{P}(A)$ tới $A$ là toàn ánh. Với $A$ khác rỗng, có nhiều toàn ánh từ $\mathcal{P}(A)$ tới $A$: cố định $a_0 \in A$, gửi mỗi $\{a\}$ tới $a$, và gửi mỗi tập con khác tới $a_0$.
:::

::: pitfall pit:card-prec-strict
$A \prec B$ có nghĩa mạnh hơn “có một đơn ánh từ $A$ tới $B$ không là toàn ánh”. Đơn ánh $n \mapsto n + 1$ từ $\mathbb{N}$ vào $\mathbb{N}$ không là toàn ánh, nhưng $\mathbb{N} \not\prec \mathbb{N}$. Để chứng minh $A \prec B$, bạn phải chỉ ra rằng hoàn toàn không có song ánh nào.
:::

::: check chk:card-cantor
1. Với $A = \{1, 2\}$ và $f(1) = \varnothing$, $f(2) = \{1, 2\}$, tìm $D$.
2. Cho $f \colon \mathbb{N} \to \mathcal{P}(\mathbb{N})$, $f(n) = \{0, 1, \dots, n\}$. Tìm $D$, và kiểm tra rằng nó không phải là giá trị nào của $f$.
3. Vì sao $\mathbb{N} \preceq \mathbb{Q}$?
:::
