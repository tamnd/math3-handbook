---
title: "Có chia được cho ∂ không?"
source: content/A18-noncommutative-rings/02-rings-of-fractions/01-oreq-opening.md
source_hash: "ce62cf71"
translator: agent
reviewed_by: ""
---

Đại số Weyl $A_1(k)$ là một miền (@thm:weya-simple). Một miền giao hoán nằm trong trường các thương của nó, nên ta có thể hy vọng có một vành chia $D$ chứa $A_1(k)$. Trong $D$, các phần tử $x$ và $\partial$ có nghịch đảo, và $D$ chứa $x^{-1} \partial$ và $\partial^{-1} x$. Tổng của chúng bằng gì?

## Một mẫu số chung

Với các số, ta viết $\frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}$. Công thức này chuyển $b^{-1}$ qua $c$ và chuyển $d^{-1}$ qua $a$. Trong $D$ ta không làm vậy được, vì $x^{-1} \partial \neq \partial x^{-1}$. Vậy ta giữ mỗi mẫu số ở bên trái tử số của nó, và tìm một mẫu số chung cho cả hai thương.

Giả sử $w = c x = d \partial$ khác không, với $c$ và $d$ thuộc $A_1(k)$. Khi đó $w^{-1} c x = 1$, nên $x^{-1} = w^{-1} c$. Tương tự, $\partial^{-1} = w^{-1} d$. Do đó
$$ x^{-1} \partial + \partial^{-1} x = w^{-1} c \partial + w^{-1} d x = w^{-1} (c \partial + d x) . $$ {#eq:oreq-sum-plan}
Vậy tổng của hai thương trái là một thương trái, miễn là các mẫu số có một bội chung trái khác không $c x = d \partial$.

Trong $A_1(k)$ ta có $\partial x = x \partial + 1$ (@eq:weya-relations). Vậy
$$ (x \partial - 1) x = x (\partial x) - x = x (x \partial + 1) - x = x^2 \partial . $$ {#eq:oreq-common-multiple}
Như vậy $w = x^2 \partial$ là một bội chung trái, với $c = x \partial - 1$ và $d = x^2$, và @eq:oreq-sum-plan cho
$$ x^{-1} \partial + \partial^{-1} x = (x^2 \partial)^{-1} (x \partial^2 - \partial + x^3) . $$ {#eq:oreq-first-sum}
Nửa bên trái của @fig:oreq-opening vẽ đẳng thức này. Nó không phải là đẳng thức duy nhất: chương trình của chúng ta còn tìm được $\partial^2 x = (x \partial + 2) \partial$, và @sec:oreq-weyl-division-ring giải thích vì sao các đẳng thức như vậy luôn tồn tại.

Phép tính này đã giả sử rằng $D$ tồn tại. @sec:oreq-localization dựng các vành các thương trái từ những đẳng thức như vậy, mà không cần một vành chia cho trước, và @sec:oreq-weyl-division-ring áp dụng cách dựng đó cho $A_1(k)$.

## Hai chữ cái không có bội chung

Bây giờ cho $R = k\langle a, b \rangle$ là đại số tự do trên hai chữ cái (@def:talg-free-algebra). Các từ của nó tạo thành một cơ sở. Với $f \in R$, tích $f a$ là một tổ hợp tuyến tính của các từ tận cùng bằng $a$, và $g b$ là một tổ hợp tuyến tính của các từ tận cùng bằng $b$. Không có từ nào tận cùng bằng cả hai chữ cái. Vậy $f a = g b$ kéo theo $f a = 0 = g b$, và
$$ R a \cap R b = 0 . $$ {#eq:oreq-free-no-multiple}
Đây là nửa bên phải của @fig:oreq-opening.

@eq:oreq-free-no-multiple nói gì về các vành chia? Giả sử $R$ nằm trong một vành chia $D$. Nếu $b a^{-1} = s^{-1} r$ với $r, s \in R$ và $s \neq 0$, thì $s b = r a$ thuộc $R a \cap R b$. Vậy $s b = 0$, nên $s = 0$, điều này sai. Do đó $b a^{-1}$ không bao giờ là một thương trái của các phần tử của $R$. Tuy vậy, một vành chia $D$ như thế vẫn có thể tồn tại: @sec:oreq-free-embeds dựng một vành như vậy.

## Các câu hỏi của chương

Hai ví dụ này dẫn tới các câu hỏi của chương.

1. Những tập mẫu số nào cho một vành các thương trái? Câu trả lời là điều kiện Ore cùng với một điều kiện nữa, tính thuận nghịch (@sec:oreq-localization).
2. Những miền nào có vành chia các thương trái? Đó là các miền mà trong đó hai phần tử khác không bất kỳ có một bội chung trái khác không (@sec:oreq-ore-domains).
3. Những miền nào không có? Trên một trường, đó đúng là các miền chứa ẩn một đại số tự do theo một cách nhất định (@sec:oreq-jategaonkar).
4. Một miền không là miền Ore có thể nằm trong một vành chia không? Có (@sec:oreq-free-embeds). Có miền nào không nằm trong vành chia nào cả không? Lại có (@sec:oreq-malcev).

::: check chk:oreq-opening

1. Kiểm tra đẳng thức $\partial^2 x = (x \partial + 2) \partial$ trong $A_1(k)$.
2. Viết $x^{-1}$ và $\partial^{-1}$ thành các thương trái có mẫu số $x^2 \partial$.
3. Tìm một bội chung trái khác không của $a b$ và $b$ trong $k\langle a, b \rangle$.
:::
