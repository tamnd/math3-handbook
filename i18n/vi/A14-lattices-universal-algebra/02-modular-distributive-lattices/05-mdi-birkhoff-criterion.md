---
title: "Tiêu chuẩn Birkhoff"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/05-mdi-birkhoff-criterion.md
source_hash: "dd03d907"
translator: agent
reviewed_by: ""
---

Một dàn phân phối là môđula, nên nó không có dàn con nào đẳng cấu với $N_5$. Nó cũng không có dàn con nào đẳng cấu với $M_3$, vì $M_3$ không phân phối và một dàn con của một dàn phân phối là phân phối. Tiêu chuẩn Birkhoff nói rằng hai dàn này là các vật cản duy nhất.

::: theorem thm:mdi-birkhoff-criterion (Tiêu chuẩn Birkhoff) {lean="none: Mathlib at commit fc4f59e577f does not have this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn là phân phối khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$ hoặc với $M_3$.
:::

Chứng minh có bốn bước.

1. Theo @thm:mdi-dedekind, ta có thể giả sử rằng $L$ môđula, và ta lấy $x, y, z$ vi phạm @eq:mdi-d1.
2. Lập hội $d$ của ba giao từng cặp và giao $e$ của ba hội từng cặp, và chứng minh $d < e$.
3. Chuyển $x$, $y$ và $z$ vào đoạn $[d, e]$ bằng $t \mapsto (t \wedge e) \vee d$.
4. Dùng luật môđula để chứng minh rằng ba phần tử mới có giao từng cặp là $d$ và hội từng cặp là $e$.

::: proof
Cho $L$ không có dàn con nào đẳng cấu với $N_5$ hoặc $M_3$, và giả sử rằng $L$ không phân phối. Theo @thm:mdi-dedekind, $L$ môđula. Lấy $x, y, z$ với $x \wedge (y \vee z) \ne (x \wedge y) \vee (x \wedge z)$, và đặt
$$ \begin{aligned} d &= (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \\ e &= (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . \end{aligned} $$
Mỗi giao trong ba giao nằm dưới mỗi hội trong ba hội, nên $d \le e$. Vì $x \le x \vee y$ và $x \le z \vee x$, ta được $x \wedge e = x \wedge (y \vee z)$. Vì $u = (x \wedge y) \vee (x \wedge z)$ nằm dưới $x$, luật môđula cho $x \wedge d = x \wedge (u \vee (y \wedge z)) = u \vee (x \wedge y \wedge z) = u$. Vậy $x \wedge d \ne x \wedge e$, và $d < e$.

Đặt $x' = (x \wedge e) \vee d$, và định nghĩa $y'$ và $z'$ theo cùng cách. Chúng nằm trong $[d, e]$. Vì $d \le e$, luật môđula cho $x' = (x \vee d) \wedge e$, và $x \vee d = x \vee (y \wedge z)$. Vậy $x' = (x \vee (y \wedge z)) \wedge e$ và $y' = (y \vee (z \wedge x)) \wedge e$. Các phần tử $d$ và $e$ đối xứng theo $x$, $y$, $z$, nên chỉ cần tính $x' \wedge y'$. Luật môđula với $z \wedge x \le x$ cho $x \wedge (y \vee (z \wedge x)) = (x \wedge y) \vee (z \wedge x)$. Sau đó luật môđula với $y \wedge z \le y \vee (z \wedge x)$ cho
$$ \begin{aligned} (x \vee (y \wedge z)) \wedge (y \vee (z \wedge x)) &= (y \wedge z) \vee (x \wedge (y \vee (z \wedge x))) \\ &= (y \wedge z) \vee (x \wedge y) \vee (z \wedge x) = d . \end{aligned} $$
Vậy $x' \wedge y' = d \wedge e = d$. Tương tự, hai phần tử bất kỳ trong $x'$, $y'$, $z'$ có giao là $d$.

Với các hội, ta dùng tính đối ngẫu. Dàn đối ngẫu là môđula, và trong đó $d$ và $e$ đổi vai trò cho nhau. Trong dàn đối ngẫu, công thức $(x \wedge e) \vee d$ cho $(x \vee d) \wedge e$, và đây là $x'$. Vậy đối ngẫu của phép tính ở trên cho thấy hai phần tử bất kỳ trong $x'$, $y'$, $z'$ có hội là $e$.

Bây giờ ta chứng minh năm phần tử này đôi một khác nhau. Nếu $x' = y'$, thì $d = x' \wedge y' = x' = x' \vee y' = e$, điều này sai. Nếu $x' = d$, thì $y' = x' \vee y' = e$ và tương tự $z' = e$, nên $y' = z'$, điều này sai; đối ngẫu, $x' \ne e$. Vậy $\{d, x', y', z', e\}$ là một dàn con đẳng cấu với $M_3$, trái với giả thiết.
:::

Chứng minh này theo cách của Burris và Sankappanavar [@burrissankappanavar1981, Theorem I.3.6]. Trong các không gian con của $\mathbb{F}_2^3$ ở @ex:mdi-subspaces, lấy ba đường thẳng $x$, $y$, $z$ trong một mặt phẳng. Khi đó $d = 0$ và $e$ là mặt phẳng đó, và chứng minh trả lại ba đường thẳng. Ba đường thẳng sinh ra toàn bộ không gian thì thỏa mãn @eq:mdi-d1, nên chứng minh không áp dụng cho chúng.

## Giản ước và phần bù

::: proposition prop:mdi-cancellation (Luật giản ước) {lean="none: Mathlib at commit fc4f59e577f has IsCompl.right_unique, the uniqueness of complements in a distributive lattice, not this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn $L$ là phân phối khi và chỉ khi, với mọi $x, y, z \in L$, các đẳng thức $x \wedge y = x \wedge z$ và $x \vee y = x \vee z$ kéo theo $y = z$. Vậy trong một dàn phân phối bị chặn, mỗi phần tử có nhiều nhất một phần bù.
:::

::: proof
Cho $L$ phân phối, với $x \wedge y = x \wedge z$ và $x \vee y = x \vee z$. Khi đó
$$ y = y \wedge (x \vee y) = y \wedge (x \vee z) = (x \wedge y) \vee (y \wedge z) , $$
và cùng phép tính đó, với $y$ và $z$ đổi chỗ cho nhau, cho $z = (x \wedge z) \vee (y \wedge z)$. Hai vế phải bằng nhau, nên $y = z$. Ngược lại, luật giản ước không đúng trong $N_5$, vì $c \wedge a = c \wedge b$ và $c \vee a = c \vee b$ với $a \ne b$, và không đúng trong $M_3$, vì $a \wedge b = a \wedge c$ và $a \vee b = a \vee c$ với $b \ne c$. Nếu $L$ không phân phối, thì theo @thm:mdi-birkhoff-criterion nó có một trong hai dàn đó làm dàn con, và luật giản ước không đúng trong $L$.

Trong một dàn bị chặn, một phần bù của $x$ là một phần tử $y$ với $x \wedge y = 0$ và $x \vee y = 1$. Hai phần bù $y$ và $z$ của $x$ thỏa mãn giả thiết của luật giản ước, nên $y = z$.
:::

Trong $M_3$, nguyên tử $a$ có hai phần bù $b$ và $c$. Chương 3 nghiên cứu các đại số Boole, và @exr:mdi-boolean liên hệ các dàn phân phối bị chặn có phần bù với các đại số Boole của F2.

::: check chk:mdi-birkhoff-criterion

1. Trong các ước của $60$, tìm mọi phần bù của $4$, của $12$ và của $6$.
2. Dàn các nhóm con chuẩn tắc của $D_8$ có sáu phần tử. Tìm một bản sao của $M_3$ trong dàn đó.
:::
