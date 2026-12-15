---
title: Phép hội và phép kéo theo
source: content/F2-logic/03-propositional-deduction/03-pnd-and-implies.md
source_hash: "f61c5ccd"
translator: agent
reviewed_by: ""
---

Mỗi quy tắc của @fig:pnd-rule-chart nói một chứng minh trong F1 dùng hoặc tạo ra một mệnh đề có một dạng nhất định như thế nào. Một quy tắc có một phép nối trong kết luận của nó, và dựng một công thức với phép nối đó từ các phần của nó, là một **quy tắc đưa vào** cho phép nối đó. Một quy tắc có phép nối trong một tiền đề, tiền đề chính, và rút ra một kết luận từ nó là một **quy tắc loại bỏ**. Mục này xét $\wedge$ và $\to$.

## Phép hội

Để chứng minh “$A$ và $B$”, hãy chứng minh $A$ và chứng minh $B$. Từ “$A$ và $B$” ta có thể dùng $A$, và có thể dùng $B$. Đây là ba quy tắc cho $\wedge$:
$$ \dfrac{\varphi \quad \psi}{\varphi \wedge \psi}\ {\wedge}\mathrm{I} \qquad \dfrac{\varphi \wedge \psi}{\varphi}\ {\wedge}\mathrm{E} \qquad \dfrac{\varphi \wedge \psi}{\psi}\ {\wedge}\mathrm{E} $$
Không quy tắc nào trong số đó rút bỏ một giả thiết.

::: example ex:pnd-and-commute (Phép hội giao hoán)
Từ một giả thiết duy nhất $p \wedge q$ ta suy dẫn ra $q \wedge p$:
$$ \dfrac{\dfrac{p \wedge q}{q}\ {\wedge}\mathrm{E} \qquad \dfrac{p \wedge q}{p}\ {\wedge}\mathrm{E}}{q \wedge p}\ {\wedge}\mathrm{I} $$
Giả thiết $p \wedge q$ xuất hiện hai lần, ở hai lá, và cả hai đều mở với nhãn 0. Vậy $p \wedge q \vdash q \wedge p$.
:::

## Phép kéo theo

Để chứng minh “nếu $A$ thì $B$” trong F1, ta giả sử $A$ và chứng minh $B$; sau đó, giả thiết $A$ không còn hiệu lực. Quy tắc ${\to}\mathrm{I}$ làm đúng như vậy, và nhãn cho biết nó gỡ giả thiết nào. Để dùng “nếu $A$ thì $B$”, ta chứng minh $A$ và kết luận $B$: đây là modus ponens của F1 ([[modus-ponens]]), quy tắc ${\to}\mathrm{E}$.
$$ \dfrac{\begin{matrix} [\varphi]^{n} \\ \vdots \\ \psi \end{matrix}}{\varphi \to \psi}\ {\to}\mathrm{I}^{n} \qquad \dfrac{\varphi \to \psi \quad \varphi}{\psi}\ {\to}\mathrm{E} $$
Trong ${\to}\mathrm{I}$, các dấu chấm thay cho một phép suy dẫn của $\psi$, và quy tắc rút bỏ mỗi giả thiết mở $\varphi$ có nhãn $n$ trong đó. Tiền đề của ${\to}\mathrm{I}$ có thể có các giả thiết mở khác, và chúng vẫn mở.

::: example ex:pnd-h1 (Tiên đề Hilbert thứ nhất)
Với mọi công thức $\varphi$ và $\psi$, $\vdash \varphi \to (\psi \to \varphi)$:
$$ \dfrac{\dfrac{[\varphi]^1}{\psi \to \varphi}\ {\to}\mathrm{I}^2}{\varphi \to (\psi \to \varphi)}\ {\to}\mathrm{I}^1 $$
Quy tắc ${\to}\mathrm{I}^2$ không rút bỏ giả thiết $\psi$ nào, vì không có giả thiết như vậy còn mở. Đây là cây bên phải của @fig:pnd-discharge với $\varphi$ và $\psi$ thay cho $p$ và $q$. Nó khớp với lập luận: giả sử $\varphi$; khi đó $\varphi$ đúng dưới mọi giả thiết thêm $\psi$.
:::

::: example ex:pnd-h2 (Tiên đề Hilbert thứ hai)
Với mọi công thức $\varphi$, $\psi$ và $\chi$, $\vdash (\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$. Giả sử $\varphi \to (\psi \to \chi)$ với nhãn 1, $\varphi \to \psi$ với nhãn 2, và $\varphi$ với nhãn 3. Ba bước ${\to}\mathrm{E}$ cho $\chi$:
$$ \dfrac{\dfrac{[\varphi \to (\psi \to \chi)]^1 \quad [\varphi]^3}{\psi \to \chi}\ {\to}\mathrm{E} \qquad \dfrac{[\varphi \to \psi]^2 \quad [\varphi]^3}{\psi}\ {\to}\mathrm{E}}{\chi}\ {\to}\mathrm{E} $$
Sau đó ${\to}\mathrm{I}^3$ cho $\varphi \to \chi$, ${\to}\mathrm{I}^2$ cho $(\varphi \to \psi) \to (\varphi \to \chi)$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm. Giả thiết $\varphi$ được dùng hai lần, ở hai lá có cùng nhãn, và ${\to}\mathrm{I}^3$ rút bỏ cả hai. @fig:pnd-checker trong @sec:pnd-checking vẽ toàn bộ cây.
:::

Hai công thức của @ex:pnd-h1 và @ex:pnd-h2 là hai tiên đề đầu tiên của hệ Hilbert của @sec:pnd-hilbert. Trong suy diễn tự nhiên chúng không phải là tiên đề mà là các công thức suy dẫn được, với các phép suy dẫn ngắn.

## Phép hội và phép kéo theo cùng nhau

::: example ex:pnd-curry (Hai tiền đề hay một phép hội)
Với mọi $\varphi$, $\psi$ và $\chi$, $\varphi \to (\psi \to \chi) \vdash (\varphi \wedge \psi) \to \chi$:
$$ \dfrac{\dfrac{\dfrac{\varphi \to (\psi \to \chi) \quad \dfrac{[\varphi \wedge \psi]^1}{\varphi}\ {\wedge}\mathrm{E}}{\psi \to \chi}\ {\to}\mathrm{E} \qquad \dfrac{[\varphi \wedge \psi]^1}{\psi}\ {\wedge}\mathrm{E}}{\chi}\ {\to}\mathrm{E}}{(\varphi \wedge \psi) \to \chi}\ {\to}\mathrm{I}^1 $$
Chiều ngược lại $(\varphi \wedge \psi) \to \chi \vdash \varphi \to (\psi \to \chi)$ là @chk:pnd-and-implies. Trong lập trình, bước chuyển từ dạng này sang dạng kia được gọi là currying.
:::

Làm sao ta tìm được một phép suy dẫn như vậy? Hãy làm từ dưới lên. Để suy dẫn một phép kéo theo $\alpha \to \beta$, hãy giả sử $\alpha$ với một nhãn mới và suy dẫn $\beta$. Để suy dẫn một phép hội, hãy suy dẫn cả hai phần. Khi mục tiêu là một nguyên tử hoặc $\bot$, hãy nhìn vào các giả thiết và dùng một quy tắc loại bỏ trên một trong số chúng. Trong @ex:pnd-curry mục tiêu $(\varphi \wedge \psi) \to \chi$ là một phép kéo theo, nên ta giả sử $\varphi \wedge \psi$. Mục tiêu $\chi$ là phần cuối của giả thiết $\varphi \to (\psi \to \chi)$, nên ta loại bỏ hai lần, và hai tiền đề $\varphi$ và $\psi$ đến từ $\varphi \wedge \psi$ bằng ${\wedge}\mathrm{E}$.

Một phép đưa vào được theo ngay sau bởi một phép loại bỏ của cùng phép nối là một đường vòng. Chẳng hạn, ${\wedge}\mathrm{I}$ trên các phép suy dẫn của $\varphi$ và $\psi$, theo sau bởi ${\wedge}\mathrm{E}$ về $\varphi$, trả lại đúng phép suy dẫn của $\varphi$ mà ta bắt đầu. Mỗi quy tắc loại bỏ lấy ra khỏi một công thức đúng những gì quy tắc đưa vào đã đặt vào, không hơn không kém. Các phép suy dẫn không có đường vòng được nghiên cứu trong lý thuyết chứng minh (F13), và chúng là điểm xuất phát của phép tính sequent của @sec:pnd-hilbert.

::: check chk:pnd-and-implies
1. Hãy suy dẫn $(\varphi \wedge \psi) \to \chi \vdash \varphi \to (\psi \to \chi)$.
2. Hãy suy dẫn $\vdash (\varphi \wedge \psi) \to \varphi$ và $\vdash \varphi \to (\varphi \wedge \varphi)$.
3. Những quy tắc nào của @fig:pnd-rule-chart là quy tắc loại bỏ, và tiền đề chính của mỗi quy tắc là gì?
:::
