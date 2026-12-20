---
title: Lập luận cổ điển
source: content/F2-logic/03-propositional-deduction/05-pnd-classical.md
source_hash: "1c4ec5e1"
translator: agent
reviewed_by: ""
---

Các quy tắc của @sec:pnd-and-implies và @sec:pnd-or-negation không suy dẫn ra được mọi hằng đúng. Chúng cho $\neg \neg (p \vee \neg p)$, như ta sẽ thấy, nhưng không cho $p \vee \neg p$. Quy tắc còn thiếu là [[proof-by-contradiction|chứng minh bằng phản chứng]] của F1: để chứng minh $A$, hãy giả sử “không $A$” và suy dẫn ra một mâu thuẫn.

## Quy tắc RAA

Quy tắc **quy về vô lý** (reductio ad absurdum), gọi tắt là RAA, suy dẫn ra $\varphi$ từ một phép suy dẫn của $\bot$ từ giả thiết $\neg \varphi$, và rút bỏ giả thiết đó:
$$ \dfrac{\begin{matrix} [\neg \varphi]^{n} \\ \vdots \\ \bot \end{matrix}}{\varphi}\ \mathrm{RAA}^{n} $$
Hãy so sánh nó với ${\to}\mathrm{I}$ áp dụng cho cùng tiền đề: quy tắc đó cho $\neg \varphi \to \bot$, tức là $\neg \neg \varphi$. RAA đi thêm một bước, từ $\neg \neg \varphi$ tới $\varphi$. Quy tắc ${\bot}\mathrm{E}$ là trường hợp của RAA không rút bỏ gì. @fig:pnd-rule-chart đặt RAA ở hàng của $\bot$, nhưng nó không phải là quy tắc đưa vào cho phép nối nào.

::: proposition prop:pnd-excluded-middle (Luật bài trung)
Với mỗi công thức $\varphi$, $\vdash \varphi \vee \neg \varphi$.
:::

::: proof
Giả sử $[\neg (\varphi \vee \neg \varphi)]^1$. Từ $[\varphi]^2$ được $\varphi \vee \neg \varphi$ bằng ${\vee}\mathrm{I}$, và cùng với giả thiết 1 được $\bot$ bằng ${\to}\mathrm{E}$. Vậy được $\neg \varphi$ bằng ${\to}\mathrm{I}^2$, và $\varphi \vee \neg \varphi$ bằng ${\vee}\mathrm{I}$. Cùng với giả thiết 1 một lần nữa ta được $\bot$, và $\mathrm{RAA}^1$ cho $\varphi \vee \neg \varphi$. Cây bên trái của @fig:pnd-raa là phép suy dẫn này với $\varphi = p$.
:::

::: lean prop:pnd-excluded-middle
:::

::: figure fig:pnd-raa {fig=f2-pnd-raa width=0.95}
Hai cây có cùng phần trên, phần này suy dẫn $\bot$ từ giả thiết $\neg (p \vee \neg p)$. Bên trái: RAA kết thúc cây bằng $p \vee \neg p$. Bên phải: ${\to}\mathrm{I}$ kết thúc cây bằng $\neg \neg (p \vee \neg p)$. Cây bên phải không dùng RAA.
:::

::: proposition prop:pnd-double-negation (Phủ định kép)
Với mỗi công thức $\varphi$, $\vdash \neg \neg \varphi \to \varphi$.
:::

::: proof
$$ \dfrac{\dfrac{\dfrac{[\neg \neg \varphi]^1 \quad [\neg \varphi]^2}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^2}{\neg \neg \varphi \to \varphi}\ {\to}\mathrm{I}^1 $$
:::

::: lean prop:pnd-double-negation
:::

::: proposition prop:pnd-peirce (Luật Peirce)
Với mọi công thức $\varphi$ và $\psi$, $\vdash ((\varphi \to \psi) \to \varphi) \to \varphi$.
:::

::: proof
Giả sử $[(\varphi \to \psi) \to \varphi]^1$ và $[\neg \varphi]^2$. Từ $[\varphi]^3$ và $[\neg \varphi]^2$ được $\bot$, rồi $\psi$ bằng ${\bot}\mathrm{E}$, rồi $\varphi \to \psi$ bằng ${\to}\mathrm{I}^3$. Cùng với giả thiết 1, ${\to}\mathrm{E}$ cho $\varphi$, và cùng với giả thiết 2 nó cho $\bot$. Sau đó $\mathrm{RAA}^2$ cho $\varphi$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm:
$$ \dfrac{\dfrac{\dfrac{[\neg \varphi]^2 \quad \dfrac{[(\varphi \to \psi) \to \varphi]^1 \quad \dfrac{\dfrac{\dfrac{[\neg \varphi]^2 \quad [\varphi]^3}{\bot}\ {\to}\mathrm{E}}{\psi}\ {\bot}\mathrm{E}}{\varphi \to \psi}\ {\to}\mathrm{I}^3}{\varphi}\ {\to}\mathrm{E}}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^2}{((\varphi \to \psi) \to \varphi) \to \varphi}\ {\to}\mathrm{I}^1 $$
:::

::: lean prop:pnd-peirce
:::

Luật Peirce chỉ có phép nối $\to$, vậy mà phép suy dẫn vẫn cần $\bot$ và RAA. Chương 4 cho thấy mọi phép suy dẫn của nó đều dùng RAA.

## Logic trực giác

::: definition def:pnd-intuitionistic (Phép suy dẫn trực giác)
Một phép suy dẫn không dùng quy tắc RAA là trực giác. Ta viết $\Gamma \vdash_{\mathrm{i}} \varphi$ nếu có một phép suy dẫn trực giác của $\varphi$ mà các giả thiết mở có công thức nằm trong $\Gamma$. Hệ gồm chín quy tắc khác RAA là **logic trực giác**, và hệ có RAA là logic cổ điển.
:::

::: lean def:pnd-intuitionistic
:::

Mỗi phép suy dẫn trực giác là một phép suy dẫn, nên $\Gamma \vdash_{\mathrm{i}} \varphi$ kéo theo $\Gamma \vdash \varphi$. Các phép suy dẫn của @sec:pnd-and-implies và @sec:pnd-or-negation là trực giác, và cây bên phải của @fig:pnd-raa cũng vậy: $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$. Chiều ngược lại không đúng: $\nvdash_{\mathrm{i}} p \vee \neg p$, và $\nvdash_{\mathrm{i}} \neg \neg p \to p$. Đây là các sự kiện về mọi phép suy dẫn trực giác, và Chương 4 chứng minh chúng bằng một bảng với ba giá trị chân lý thay cho hai.

Tại sao lại có người từ bỏ RAA? Hãy đọc một phép suy dẫn như một phép dựng. Một phép suy dẫn trực giác của $\varphi \vee \psi$ không có giả thiết mở có thể được biến thành một phép suy dẫn của $\varphi$ hoặc của $\psi$, và nó cho biết là cái nào. Theo cùng cách đó, một phép suy dẫn của $\exists x\, P(x)$ trong logic của Chương 6 cho một $x$ với $P(x)$. RAA phá vỡ điều này. Phép suy dẫn của $p \vee \neg p$ trong @fig:pnd-raa không nói vế nào đúng; nó chỉ cho thấy rằng $\neg (p \vee \neg p)$ dẫn tới $\bot$. Trong toán học, một chứng minh bằng phản chứng rằng một đối tượng nào đó tồn tại có thể không cho cách nào để tìm ra nó.

Sự khác biệt này quan trọng trong Lean (F4). Logic riêng của Lean, khi không có tiên đề `Classical.choice`, là trực giác. Định lý `Classical.em : p ∨ ¬p` dùng tiên đề đó, và Lean đánh dấu mỗi định lý phụ thuộc vào nó. @sec:pnd-lean trình bày các quy tắc của chương này dưới dạng các hạng thức Lean. Định lý `Classical.not_not` của Lean nói rằng $\neg \neg p$ và $p$ tương đương, đối ứng của @prop:pnd-double-negation. Nhưng hai cái là những mệnh đề khác nhau: các định lý của Lean nói về các mệnh đề của Lean, còn các mệnh đề của chương này nói về các phép suy dẫn của công thức.

::: check chk:pnd-classical
1. Hãy suy dẫn $\vdash \neg \neg \neg \varphi \to \neg \varphi$ mà không dùng RAA.
2. Hãy suy dẫn $\neg \varphi \to \psi \vdash \neg \psi \to \varphi$. Bước nào cần RAA?
3. Một phép suy dẫn dùng ${\bot}\mathrm{E}$ nhưng không dùng RAA. Nó có là trực giác không?
:::
