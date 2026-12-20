---
title: Phép suy dẫn là cây
source: content/F2-logic/03-propositional-deduction/02-pnd-trees.md
source_hash: "63503cbb"
translator: agent
reviewed_by: ""
---

Mục này cố định hình dạng của một chứng minh. Một chứng minh là một cây các công thức. Các lá của nó là các giả thiết, gốc của nó ở dưới cùng là kết luận, và mỗi nút trong suy ra bằng một quy tắc từ các nút ngay phía trên nó. Một số quy tắc gỡ một giả thiết khỏi danh sách những gì chứng minh phụ thuộc vào, và các nhãn ghi lại mỗi quy tắc như vậy gỡ giả thiết nào.

## Quy tắc

::: definition def:pnd-rule (Quy tắc suy luận)
Một **quy tắc suy luận** là một lược đồ
$$ \dfrac{\varphi_1 \quad \dots \quad \varphi_k}{\varphi} $$
trong đó các công thức $\varphi_1, \dots, \varphi_k$ là các tiền đề và $\varphi$ là kết luận. Các chữ cái trong một quy tắc đại diện cho các công thức bất kỳ, và mỗi cách chọn công thức cho chúng cho một thể hiện của quy tắc. Một quy tắc có thể rút bỏ một giả thiết trong một tiền đề: khi đó nó chỉ ra một công thức $\psi$ cho tiền đề đó, được viết là $[\psi]$ phía trên tiền đề, với các dấu chấm dọc ở giữa.
:::

Hệ của chương này là **suy diễn tự nhiên**. Các quy tắc của nó là mười quy tắc của @fig:pnd-rule-chart, và @sec:pnd-and-implies, @sec:pnd-or-negation và @sec:pnd-classical giải thích chúng theo từng phép nối một. Với mỗi phép nối có các quy tắc đưa nó vào, ở cột trái, và các quy tắc dùng nó, ở cột phải. Chẳng hạn, quy tắc ${\to}\mathrm{I}$ được đọc là: nếu bạn đã suy dẫn ra $\psi$ từ giả thiết $\varphi$, bạn có thể kết luận $\varphi \to \psi$, và giả thiết $\varphi$ không còn cần đến nữa.

::: figure fig:pnd-rule-chart {fig=f2-pnd-rule-chart width=0.95}
Các quy tắc của suy diễn tự nhiên. Các quy tắc ${\to}\mathrm{I}$, ${\vee}\mathrm{E}$ và RAA rút bỏ giả thiết, được viết trong ngoặc vuông kèm một nhãn. Dưới mỗi phép gán làm cho các tiền đề đúng thì kết luận đúng, trong đó một tiền đề nằm dưới một giả thiết được rút bỏ $[\alpha]$ được tính là $\alpha \to$ tiền đề. Chương trình của hình kiểm tra điều này cho cả tám phép gán cho $\varphi$, $\psi$ và $\chi$.
:::

Các công thức là các công thức của @def:plf-formula, với một quy ước. Trong chương này $\neg \varphi$ thay cho $\varphi \to \bot$, nên phép phủ định không cần quy tắc riêng (@sec:pnd-or-negation).

## Phép suy dẫn

Một phép suy dẫn phải ghi lại, với mỗi giả thiết, liệu một quy tắc phía dưới nó đã rút bỏ nó hay chưa. Ta viết một nhãn, một số tự nhiên, bên cạnh mỗi giả thiết và bên cạnh mỗi quy tắc có rút bỏ. Một quy tắc có nhãn $n$ rút bỏ các giả thiết có nhãn $n$ phía trên nó trong tiền đề mà quy tắc chỉ ra. Nhãn $0$ dành cho các giả thiết vẫn mở.

::: definition def:pnd-derivation (Phép suy dẫn)
Các **phép suy dẫn** của suy diễn tự nhiên, cùng với kết luận và tập các giả thiết mở của mỗi phép, được định nghĩa bằng quy nạp.

1. Với mỗi công thức $\varphi$ và mỗi số tự nhiên $n$, cây chỉ có một nút $\varphi$ với nhãn $n$ là một phép suy dẫn. Kết luận của nó là $\varphi$, và tập các giả thiết mở của nó là $\{(\varphi, n)\}$.
2. Cho $\dfrac{\varphi_1 \ \dots \ \varphi_k}{\varphi}$ là một thể hiện của một quy tắc, và cho $D_i$ là một phép suy dẫn có kết luận $\varphi_i$ và các giả thiết mở $A_i$, với $i = 1, \dots, k$. Nếu quy tắc có rút bỏ, hãy chọn cho nó một nhãn $n \geq 1$, hai nhãn với ${\vee}\mathrm{E}$. Giả sử rằng với mỗi tiền đề $i$ mà trong đó quy tắc rút bỏ $\psi$ với nhãn $n$, mỗi cặp $(\chi, n)$ trong $A_i$ có $\chi = \psi$. Khi đó cây có gốc $\varphi$, có quy tắc và nhãn của nó dưới một vạch ngang, và có các cây con $D_1, \dots, D_k$ phía trên vạch, là một phép suy dẫn. Kết luận của nó là $\varphi$. Các giả thiết mở của nó là các cặp của $A_1 \cup \dots \cup A_k$, trừ các cặp $(\psi, n)$ của mỗi tiền đề $i$ mà trong đó quy tắc rút bỏ $\psi$ với nhãn $n$.
:::

::: definition def:pnd-open-assumption (Giả thiết mở và giả thiết được rút bỏ)
Các lá của một phép suy dẫn là các giả thiết của nó. Một giả thiết là **được rút bỏ** nếu một quy tắc phía dưới nó gỡ cặp của nó ở bước 2 của @def:pnd-derivation, và là mở trong trường hợp ngược lại. Ta viết một giả thiết được rút bỏ $\varphi$ với nhãn $n$ là $[\varphi]^n$, và một giả thiết mở là $\varphi$.
:::

Điều kiện ở bước 2 loại trừ một lỗi: một quy tắc có nhãn $n$ không thể gặp một giả thiết mở có nhãn $n$ với một công thức khác. Điều kiện này cho phép hai điều có thể trông lạ. Một quy tắc có thể rút bỏ nhiều giả thiết cùng lúc, nếu chúng mang cùng công thức và cùng nhãn. Và một quy tắc có thể không rút bỏ gì, nếu không có giả thiết nào với nhãn của nó còn mở trong tiền đề đó. Cả hai đều xảy ra trong @fig:pnd-discharge.

::: figure fig:pnd-discharge {fig=f2-pnd-discharge width=0.95}
Bên trái: giả thiết $p$ có nhãn 1, và quy tắc ${\to}\mathrm{I}^1$ rút bỏ nó. Giả thiết $q$ không có quy tắc nào mang nhãn của nó ở phía dưới, nên nó vẫn mở, và cây suy dẫn ra $p \to (p \wedge q)$ từ $q$. Bên phải: quy tắc ${\to}\mathrm{I}^2$ không rút bỏ gì, vì không có giả thiết nào mang nhãn 2, và ${\to}\mathrm{I}^1$ rút bỏ $p$. Cây không có giả thiết mở nào.
:::

## Tính suy dẫn được

::: definition def:pnd-derivable (Suy dẫn được)
Cho $\Gamma$ là một tập công thức và $\varphi$ là một công thức. Khi đó $\varphi$ là **suy dẫn được** từ $\Gamma$, viết là $\Gamma \vdash \varphi$, nếu có một phép suy dẫn có kết luận $\varphi$ mà các giả thiết mở đều có công thức nằm trong $\Gamma$. Ta viết $\vdash \varphi$ khi $\Gamma$ rỗng, và $\varphi_1, \dots, \varphi_m \vdash \varphi$ thay cho $\{\varphi_1, \dots, \varphi_m\} \vdash \varphi$.
:::

::: lean def:pnd-derivable
:::

Tập $\Gamma$ có thể vô hạn, và phép suy dẫn không nhất thiết dùng hết nó. Ký hiệu $\vdash$ được đọc là “suy dẫn ra” hoặc “chứng minh”. Nó là đối ứng của $\models$ của @def:plf-consequence: $\Gamma \models \varphi$ nói về các phép gán chân trị, còn $\Gamma \vdash \varphi$ nói về các cây. Chương 4 chứng minh rằng hai quan hệ này bằng nhau.

::: example ex:pnd-discharge (Đọc hai cây)
Trong cây bên trái của @fig:pnd-discharge, các giả thiết mở là $\{(q, 0)\}$, nên $q \vdash p \to (p \wedge q)$. Phép suy dẫn ở bước 2 cho ${\wedge}\mathrm{I}$ có các giả thiết mở $\{(p, 1), (q, 0)\}$, và quy tắc ${\to}\mathrm{I}$ với nhãn 1 rút bỏ $p$ trong tiền đề của nó. Cặp $(p, 1)$ có công thức $p$, đúng như điều kiện đòi hỏi. Trong cây bên phải, $\vdash p \to (q \to p)$. Quy tắc ${\to}\mathrm{I}^2$ không rút bỏ gì, và cặp $(p, 1)$ đi tới quy tắc dưới cùng ${\to}\mathrm{I}^1$, quy tắc này rút bỏ $p$. Nếu lá có nhãn 2, quy tắc ${\to}\mathrm{I}^2$, vốn rút bỏ $q$, sẽ gặp cặp $(p, 2)$ với $p \ne q$, và cây sẽ không phải là một phép suy dẫn.
:::

Cây của @fig:pnd-opening có tập giả thiết mở $\emptyset$, nên $\vdash (p \to q) \to (\neg q \to \neg p)$. Nếu ta cắt bỏ bước cuối của nó, cây còn lại có giả thiết mở $(p \to q, 3)$, nên $p \to q \vdash \neg q \to \neg p$. Cùng cây đó cho thấy một mệnh đề về mỗi công thức: ta có thể thay $p$ và $q$ bằng các công thức bất kỳ $\varphi$ và $\psi$, vì mỗi bước vẫn là một thể hiện của quy tắc của nó. Vậy $\vdash (\varphi \to \psi) \to (\neg \psi \to \neg \varphi)$ với mọi công thức $\varphi$ và $\psi$.

::: check chk:pnd-trees
1. Cây một nút $p$ với nhãn 0 có là một phép suy dẫn không? Nó cho thấy điều gì?
2. Cây $\dfrac{p \quad q}{p \wedge q}\ {\wedge}\mathrm{I}$ có nhãn 0 ở cả hai lá. Nó cho thấy những mệnh đề $\Gamma \vdash p \wedge q$ nào?
3. Trong cây bên trái của @fig:pnd-discharge, hãy gán cho lá $q$ nhãn 1. Kết quả có là một phép suy dẫn không?
:::
