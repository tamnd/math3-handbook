---
title: Quy nạp và đệ quy theo công thức
source: content/F2-logic/01-propositional-formulas/03-plf-induction.md
source_hash: "92455878"
translator: agent
reviewed_by: ""
---

Các chứng minh của mục trước đều đi theo cùng một cách: kiểm tra các công thức nguyên tử, rồi chỉ ra rằng khẳng định truyền từ $\psi$ sang $\neg \psi$ và từ $\psi$ và $\chi$ sang $(\psi \circ \chi)$. Mục này biến khuôn mẫu đó thành một nguyên lý chứng minh. Đi cùng với nó là một nguyên lý định nghĩa. Để định nghĩa một hàm trên mọi công thức, hãy cho giá trị của nó trên các công thức nguyên tử, và nói giá trị của $\neg \psi$ và $(\psi \circ \chi)$ đến từ giá trị của các phần như thế nào. Giá trị chân lý của một công thức trong @sec:plf-valuations là hàm đầu tiên mà ta định nghĩa theo cách này.

## Quy nạp theo công thức

::: theorem thm:plf-induction-formulas (Quy nạp theo công thức)
Cho $P$ là một tính chất của các công thức. Giả sử:

1. $P(\alpha)$ đúng với mỗi công thức nguyên tử $\alpha$;
2. với mỗi công thức $\psi$, nếu $P(\psi)$ thì $P(\neg \psi)$;
3. với mọi công thức $\psi$ và $\chi$ và mỗi phép nối hai ngôi $\circ$, nếu $P(\psi)$ và $P(\chi)$ thì $P((\psi \circ \chi))$.

Khi đó $P(\varphi)$ đúng với mỗi công thức $\varphi$.
:::

::: proof
Gọi $Q(n)$ là phát biểu rằng $P(\varphi)$ đúng với mỗi công thức $\varphi$ có độ dài $n$. Ta chứng minh $Q(n)$ với mọi $n \geq 1$ bằng quy nạp mạnh (@thm:strong-induction). Cho $\varphi$ có độ dài $n$, và giả sử $Q(m)$ với mọi $m < n$. Theo @lem:plf-forms, $\varphi$ là nguyên tử, hoặc $\neg \psi$, hoặc $(\psi \circ \chi)$, trong đó $\psi$ và $\chi$ ngắn hơn $\varphi$. Trong trường hợp thứ nhất, giả thiết 1 cho $P(\varphi)$. Trong các trường hợp còn lại, giả thiết quy nạp cho $P(\psi)$, và $P(\chi)$, và giả thiết 2 hoặc 3 cho $P(\varphi)$.
:::

::: lean thm:plf-induction-formulas
:::

Một chứng minh dùng định lý này là một chứng minh bằng **quy nạp theo công thức**. Giả thiết 1 là trường hợp cơ sở, và giả thiết 2 và 3 là các bước quy nạp, mỗi bước ứng với một cách dựng công thức. Chứng minh của @lem:plf-parenthesis-count là một chứng minh như vậy, được viết dưới dạng quy nạp theo độ dài.

::: example ex:plf-length (Độ dài của một công thức)
Cho $\varphi$ có $b$ lần xuất hiện của các phép nối hai ngôi và $m$ lần xuất hiện của $\neg$. Ta chứng minh rằng $\varphi$ có $b + 1$ lần xuất hiện của các công thức nguyên tử và có độ dài $4b + m + 1$.

Trường hợp cơ sở. Một công thức nguyên tử có $b = m = 0$, một lần xuất hiện nguyên tử và độ dài 1.

Bước cho $\neg$. Nếu $\psi$ có $b$ phép nối hai ngôi và $m$ phép phủ định thì $\neg \psi$ có $b$ và $m + 1$. Nó có cùng các lần xuất hiện nguyên tử như $\psi$, tức $b + 1$, và độ dài của nó là $(4b + m + 1) + 1 = 4b + (m + 1) + 1$.

Bước cho $\circ$. Cho $\psi$ có $b_1$ và $m_1$, và $\chi$ có $b_2$ và $m_2$. Khi đó $(\psi \circ \chi)$ có $b = b_1 + b_2 + 1$ và $m = m_1 + m_2$. Số lần xuất hiện nguyên tử của nó là $(b_1 + 1) + (b_2 + 1) = b + 1$, và độ dài của nó là $(4b_1 + m_1 + 1) + (4b_2 + m_2 + 1) + 3 = 4b + m + 1$.
:::

## Đệ quy theo công thức

Một định nghĩa đệ quy trên các công thức cho một giá trị ứng với mỗi công thức nguyên tử, và một quy tắc ứng với mỗi phép nối. Định lý đệ quy của F1 (@thm:recursion-theorem) làm điều tương tự cho các số tự nhiên, vốn được dựng từ 0 bằng một phép toán, phép lấy số kế tiếp. Các công thức được dựng từ nhiều công thức nguyên tử bằng năm phép toán, một phép có một đối số và bốn phép có hai đối số.

::: theorem thm:plf-recursion-formulas (Đệ quy theo công thức)
Cho $X$ là một tập hợp. Cho $a$ là một hàm từ các công thức nguyên tử vào $X$, cho $g_\neg \colon X \to X$, và với mỗi phép nối hai ngôi $\circ$, cho $g_\circ \colon X \times X \to X$. Khi đó có đúng một hàm $F$ từ các công thức vào $X$ sao cho, với mọi công thức $\psi$, $\chi$ và mỗi phép nối hai ngôi $\circ$,
$$ F(\alpha) = a(\alpha) \text{ với } \alpha \text{ nguyên tử}, \qquad F(\neg \psi) = g_\neg(F(\psi)), \qquad F((\psi \circ \chi)) = g_\circ(F(\psi), F(\chi)) . $$ {#eq:plf-recursion}
:::

::: proof
Tính duy nhất. Giả sử $F$ và $F'$ đều thỏa @eq:plf-recursion. Bằng quy nạp theo công thức, $F(\varphi) = F'(\varphi)$ với mỗi $\varphi$. Hai hàm trùng với $a$ trên các công thức nguyên tử. Nếu chúng trùng nhau trên $\psi$ và $\chi$, các phương trình cho cùng một giá trị với $\neg \psi$ và với $(\psi \circ \chi)$.

Sự tồn tại. Với mỗi $n \geq 1$, ta định nghĩa một hàm $F_n$ trên các công thức có độ dài nhiều nhất là $n$, thỏa @eq:plf-recursion trên các công thức đó, sao cho $F_{n}$ mở rộng $F_{n-1}$. Đặt $F_1 = a$, vì các công thức có độ dài 1 là các công thức nguyên tử. Khi đã có $F_{n-1}$, cho $\varphi$ có độ dài $n \geq 2$. Theo @thm:plf-unique-readability, $\varphi$ là $\neg \psi$ với đúng một $\psi$, hoặc $(\psi \circ \chi)$ với đúng một bộ ba $\psi$, $\circ$, $\chi$, và các phần này ngắn hơn $\varphi$. Vậy ta có thể đặt $F_n(\varphi) = g_\neg(F_{n-1}(\psi))$ trong trường hợp thứ nhất và $F_n(\varphi) = g_\circ(F_{n-1}(\psi), F_{n-1}(\chi))$ trong trường hợp thứ hai. Trên các công thức ngắn hơn, đặt $F_n = F_{n-1}$. Bây giờ định nghĩa $F(\varphi) = F_n(\varphi)$ với $n$ là độ dài của $\varphi$. Vì các $F_n$ mở rộng lẫn nhau, $F$ thỏa @eq:plf-recursion.
:::

::: lean thm:plf-recursion-formulas
:::

Tính đọc duy nhất được dùng một lần, trong chứng minh sự tồn tại, và đó là toàn bộ mấu chốt. Các phần của $\varphi$ phải là duy nhất, nếu không thì “giá trị của các phần” không có nghĩa. Ví dụ tiếp theo cho thấy điều gì hỏng khi thiếu nó.

::: example ex:plf-recursion-fails (Một phép đệ quy thất bại)
Hãy dựng các xâu không có dấu ngoặc: mỗi biến là một xâu như vậy, và nếu $\sigma$ và $\tau$ là các xâu như vậy thì $\sigma \wedge \tau$ và $\sigma \vee \tau$ cũng vậy. Thử định nghĩa một giá trị $F$ bởi $F(p) = 1$, $F(q) = 1$, $F(r) = 0$, $F(\sigma \wedge \tau) = \min(F(\sigma), F(\tau))$ và $F(\sigma \vee \tau) = \max(F(\sigma), F(\tau))$. Xâu $p \vee q \wedge r$ là $\sigma \vee \tau$ với $\sigma = p$ và $\tau = q \wedge r$, nên $F$ phải cho nó giá trị $\max(1, 0) = 1$. Nó cũng là $\sigma \wedge \tau$ với $\sigma = p \vee q$ và $\tau = r$, nên $F$ phải cho nó giá trị $\min(1, 0) = 0$. Không hàm nào thỏa cả hai phương trình.
:::

Một định nghĩa loại này là một định nghĩa bằng *đệ quy theo công thức*. Dưới đây là ba định nghĩa mà ta dùng suốt cuốn sách.

::: definition def:plf-subformula (Công thức con, độ dài, độ sâu, các biến)
Tập $\operatorname{Sub}(\varphi)$ các **công thức con** của $\varphi$ được định nghĩa bằng đệ quy:
$$ \operatorname{Sub}(\alpha) = \{\alpha\}, \quad \operatorname{Sub}(\neg \psi) = \{\neg \psi\} \cup \operatorname{Sub}(\psi), \quad \operatorname{Sub}((\psi \circ \chi)) = \{(\psi \circ \chi)\} \cup \operatorname{Sub}(\psi) \cup \operatorname{Sub}(\chi) . $$
*Độ sâu* $d(\varphi)$ được định nghĩa bởi $d(\alpha) = 0$, $d(\neg \psi) = d(\psi) + 1$ và $d((\psi \circ \chi)) = \max(d(\psi), d(\chi)) + 1$. Tập $\operatorname{var}(\varphi)$ các biến của $\varphi$ được định nghĩa bởi $\operatorname{var}(p) = \{p\}$, $\operatorname{var}(\bot) = \varnothing$, $\operatorname{var}(\neg \psi) = \operatorname{var}(\psi)$ và $\operatorname{var}((\psi \circ \chi)) = \operatorname{var}(\psi) \cup \operatorname{var}(\chi)$.
:::

::: lean def:plf-subformula
:::

Mỗi định nghĩa này là một trường hợp riêng của @thm:plf-recursion-formulas. Với $\operatorname{Sub}$, tập $X$ là tập mọi tập hữu hạn các công thức, và $g_\circ(A, B) = \{(\psi \circ \chi)\} \cup A \cup B$. Hàm $g_\circ$ này cũng phụ thuộc vào $\psi$ và $\chi$, và định lý với giá trị là các cặp bao quát trường hợp này (@exr:plf-recursion-parts). Trong cây, các công thức con của $\varphi$ là các xâu của các cây con, mỗi xâu ứng với một nút, và độ sâu là độ dài của đường đi dài nhất từ gốc tới một lá. Độ dài là số ký hiệu, như trước; theo @ex:plf-length, nó cũng được cho bởi một phép đệ quy.

::: example ex:plf-subformulas (Các công thức con của một công thức)
Cho $\varphi = (\neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q))$. Cây của nó trong @fig:plf-subformulas có 10 nút, và mỗi nút cho một công thức con. Mỗi biến $p$ và $q$ là nhãn của hai lá, nên $\varphi$ có 8 công thức con:
$$ \varphi, \quad \neg (p \wedge q), \quad (p \wedge q), \quad (\neg p \vee \neg q), \quad \neg p, \quad \neg q, \quad p, \quad q . $$
Độ sâu là 3, độ dài là 16, và $\operatorname{var}(\varphi) = \{p, q\}$.
:::

::: figure fig:plf-subformulas {fig=f2-plf-subformulas width=0.9}
Cây của $(\neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q))$, với mỗi nút được gán nhãn bằng công thức con mà cây con của nó cho. Cây con được tô bóng là công thức con $\neg (p \wedge q)$. Mỗi lá $p$ và $q$ xuất hiện hai lần, nên 10 nút cho 8 công thức con.
:::

Các chứng minh về các hàm được định nghĩa như vậy đi bằng quy nạp theo công thức. Chẳng hạn, nếu $\psi \in \operatorname{Sub}(\varphi)$ thì $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi)$. Cố định $\psi$ và chứng minh bằng quy nạp theo $\varphi$ khẳng định “$\psi \in \operatorname{Sub}(\varphi)$ kéo theo $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi)$”. Với $\varphi$ nguyên tử, $\psi = \varphi$. Với $\varphi = \neg \varphi_1$, hoặc $\psi = \varphi$, hoặc $\psi \in \operatorname{Sub}(\varphi_1)$; trong trường hợp thứ hai, giả thiết quy nạp cho $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi_1) \subseteq \operatorname{Sub}(\varphi)$. Trường hợp hai ngôi giống vậy.

Trong Lean, các phương trình của @eq:plf-recursion đúng theo định nghĩa đối với một kiểu quy nạp, như F4 giải thích. Với các xâu, định lý trên là điều làm cho chúng đúng.

::: check chk:plf-induction
1. Hãy liệt kê các công thức con của $((p \to q) \to (\neg p \vee r))$, và cho biết độ sâu và độ dài của nó.
2. Hãy kiểm tra @ex:plf-length trên $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
3. Hãy định nghĩa bằng đệ quy số $n(\varphi)$ các lần xuất hiện của $\neg$ trong $\varphi$.
:::
