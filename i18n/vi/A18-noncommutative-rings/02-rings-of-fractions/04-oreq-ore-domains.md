---
title: "Miền Ore"
source: content/A18-noncommutative-rings/02-rings-of-fractions/04-oreq-ore-domains.md
source_hash: "056174ed"
translator: agent
reviewed_by: ""
---

Một miền là một vành $R$ có $1 \neq 0$ và không có [[zero-divisor|ước của không]]: $a b = 0$ kéo theo $a = 0$ hoặc $b = 0$. Với một miền, ta có thể lấy mọi phần tử khác không làm mẫu số. Mục này cho biết khi nào kết quả là một vành chia, và chỉ ra rằng mọi miền Noether trái đều thỏa điều đó.

## Định lý Ore

::: definition def:oreq-ore-domain (Miền Ore) {lean="none: the tie to OreLocalization.OreSet is planned in math3-lean and not written yet"}
Cho $R$ là một miền.

1. $R$ là một **miền Ore** trái nếu $R a \cap R b \neq 0$ với mọi $a, b \in R$ khác không. $R$ là một miền Ore phải nếu $a R \cap b R \neq 0$ với mọi $a, b$ khác không.
2. Một **vành chia các thương** trái của $R$ là một vành chia $D$ cùng với một đồng cấu vành đơn ánh $\varphi : R \to D$. Ta đòi hỏi mọi phần tử của $D$ đều có dạng $\varphi(s)^{-1} \varphi(r)$ với $r, s \in R$ nào đó, $s \neq 0$.
:::

Vậy $R$ là Ore trái khi hai phần tử khác không bất kỳ có một bội chung trái khác không $x a = y b$. Một miền giao hoán là Ore trái và phải, vì $b a = a b \neq 0$. Đại số tự do $k\langle a, b \rangle$ không phải là Ore trái, theo @eq:oreq-free-no-multiple.

::: theorem thm:oreq-ore (Định lý Ore) {lean="none: the tie to oreSetOfNoZeroDivisors is planned in math3-lean and not written yet"}
Một miền $R$ có một vành chia các thương trái khi và chỉ khi $R$ là một miền Ore trái. Khi đó vành chia này là vành $S^{-1} R$ với $S = R \setminus \{0\}$, và nó là duy nhất: hai vành như vậy đẳng cấu với nhau qua đúng một đẳng cấu giao hoán với các ánh xạ từ $R$.
:::

::: proof
Cho $R$ là một miền Ore trái và $S = R \setminus \{0\}$. Vì $R$ là một miền, $1 \in S$ và $S$ đóng với phép nhân. Cho $r \in R$ và $s \in S$. Nếu $r = 0$, thì $1 \cdot r = 0 \cdot s$. Nếu $r \neq 0$, thì $R r \cap R s \neq 0$ cho $s' r = r' s \neq 0$, và $s' \neq 0$. Vậy $S$ thỏa điều kiện Ore trái. Nếu $r s = 0$ với $s \neq 0$, thì $r = 0$ và $1 \cdot r = 0$, nên $S$ thuận nghịch trái. Theo @thm:oreq-localization, vành $\varphi : R \to D = S^{-1} R$ tồn tại. Hạt nhân của nó là tập các $r$ có $s r = 0$ với một $s \neq 0$ nào đó, tức là $0$. Vậy $\varphi$ là đơn ánh, và $1 = \varphi(1) \neq 0$ trong $D$. Cho $q = \varphi(s)^{-1} \varphi(r)$ khác không. Khi đó $r \neq 0$, nên $\varphi(r)$ khả nghịch, và $\varphi(r)^{-1} \varphi(s)$ là nghịch đảo hai phía của $q$. Do đó $D$ là một vành chia các thương trái.

Ngược lại, cho $\varphi : R \to D$ là một vành chia các thương trái, và cho $a, b \in R$ khác không. Viết $\varphi(a) \varphi(b)^{-1} = \varphi(s)^{-1} \varphi(r)$ với $s \neq 0$. Khi đó $\varphi(s a) = \varphi(r b)$, nên $s a = r b$, vì $\varphi$ là đơn ánh. Phần tử này khác không, vì $R$ là một miền. Vậy $R a \cap R b \neq 0$.

Về tính duy nhất, một vành chia các thương trái thỏa ba điều kiện của @def:oreq-left-fractions với $S = R \setminus \{0\}$. Mỗi $\varphi(s)$ khác không, nên khả nghịch, và mọi phần tử đều là một thương trái. Hạt nhân là $0$, tức là tập các $r$ có $s r = 0$ với một $s \neq 0$ nào đó. Phần 3 của @thm:oreq-localization cho đẳng cấu.
:::

Với một miền Ore trái $R$, ta gọi vành này là vành chia các thương trái của $R$. Trong trường hợp giao hoán, nó là trường các thương (@def:idom-field-of-fractions). Ta viết $s^{-1} r$ cho $\varphi(s)^{-1} \varphi(r)$ và xem $R$ là một vành con của $D$. Trong $D$, một thương phải $a b^{-1}$ là một thương trái: đây là bước $s a = r b$ của chứng minh, đọc theo chiều ngược lại.

## Miền Noether là miền Ore

::: proposition prop:oreq-noetherian-domain (Miền Noether là miền Ore) {lean="none: the tie to the Ore set of a Noetherian domain is planned in math3-lean and not written yet"}
Một miền Noether trái là một miền Ore trái.
:::

::: proof
Cho $R$ là một miền có các phần tử khác không $a, b$ với $R a \cap R b = 0$. Ta chỉ ra rằng $R$ không phải là Noether trái.

Trước hết ta chứng minh bằng quy nạp theo $n$: nếu $\sum_{i=0}^{n} r_i a b^i = 0$, thì mọi $r_i a b^i = 0$. Với $n = 0$, không có gì phải chứng minh. Với $n \geq 1$,
$$ r_0 a = - \Big( \sum_{i=1}^{n} r_i a b^{i-1} \Big) b \in R a \cap R b = 0 . $$
Vậy $r_0 a = 0$, và $\big( \sum_{i=1}^{n} r_i a b^{i-1} \big) b = 0$. Vì $b \neq 0$ và $R$ là một miền, $\sum_{i=1}^{n} r_i a b^{i-1} = 0$. Theo giả thiết quy nạp, $r_i a b^{i-1} = 0$, nên $r_i a b^i = 0$ với mọi $i \geq 1$. Do đó tổng $R a + R a b + R a b^2 + \cdots$ là tổng trực tiếp.

Đặt $L_n = R a + R a b + \cdots + R a b^n$. Phần tử $a b^{n+1}$ của $L_{n+1}$ khác không. Nó không thuộc $L_n$, vì tổng là trực tiếp. Vậy $L_0 \subsetneq L_1 \subsetneq L_2 \subsetneq \cdots$ là một dây chuyền các iđêan trái không dừng, và $R$ không phải là Noether trái (@sec:weya-noetherian).
:::

@fig:oreq-chain vẽ tổng trực tiếp này. Phép nhân bên phải với $b$ biến mỗi hạng tử $R a b^i$ lên hạng tử tiếp theo, và $R a \cap R b = 0$ giữ cho chúng tách rời nhau.

::: figure fig:oreq-chain {fig=a18-oreq-chain width=0.9}
Các hạng tử $R a b^i$ trong chứng minh của @prop:oreq-noetherian-domain. Các mũi tên là phép nhân bên phải với $b$. Các thanh bên dưới chỉ các iđêan trái $L_0 \subsetneq L_1 \subsetneq L_2 \subsetneq L_3$, và mỗi thanh thêm một hạng tử mới.
:::

Ảnh gương của mệnh đề đúng với cùng chứng minh đó trong $R^{\mathrm{op}}$: một miền Noether phải là một miền Ore phải. Đại số Weyl $A_n(k)$ là một miền (@thm:weya-simple) và là một vành Noether (@thm:weya-noetherian). Vậy nó là một miền Ore trái và phải, và @sec:oreq-weyl-division-ring nghiên cứu vành chia các thương của nó.

Chiều ngược lại của mệnh đề không đúng. Vành đa thức trên $k$ theo các biến $x_1, x_2, \dots$ là một miền giao hoán, nên nó là Ore trái. Nó không phải là Noether: dây chuyền $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ không dừng.

::: check chk:oreq-ore-domains

1. Chỉ ra rằng một vành chia là một miền Ore trái và là vành chia các thương trái của chính nó.
2. Cho $R$ là một miền Ore trái và cho $a, b, c \in R$ khác không. Chỉ ra rằng $R a \cap R b \cap R c \neq 0$.
3. Vì sao chứng minh của @prop:oreq-noetherian-domain chỉ ra rằng $k\langle a, b \rangle$ không phải là Noether trái?
:::
