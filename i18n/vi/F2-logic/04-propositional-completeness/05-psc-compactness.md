---
title: Tính compact
source: content/F2-logic/04-propositional-completeness/05-psc-compactness.md
source_hash: "f5450dc4"
translator: agent
reviewed_by: ""
---

Chương 1 đã hỏi liệu một tập công thức vô hạn có thể không thỏa được trong khi mỗi tập con hữu hạn của nó đều thỏa được hay không (@sec:plf-consequence). Câu trả lời là không, và nó suy ra từ hai định lý của chương này và một tính chất của các phép suy dẫn: một phép suy dẫn là hữu hạn, nên nó dùng hữu hạn giả thiết.

## Định lý compact

::: definition def:psc-finitely-satisfiable (Khả thỏa hữu hạn)
Một tập công thức $\Gamma$ là **khả thỏa hữu hạn** nếu mỗi tập con hữu hạn của $\Gamma$ đều thỏa được.
:::

::: lean def:psc-finitely-satisfiable
:::

Một tập thỏa được là khả thỏa hữu hạn, vì một phép gán thỏa $\Gamma$ thì thỏa mỗi tập con của $\Gamma$. Chiều đảo là nội dung của định lý.

::: theorem thm:psc-compactness (Tính compact)
1. Một tập công thức là thỏa được khi và chỉ khi nó khả thỏa hữu hạn.
2. Với mỗi tập công thức $\Gamma$ và mỗi công thức $\varphi$: $\Gamma \models \varphi$ khi và chỉ khi $\Gamma_0 \models \varphi$ với một tập con hữu hạn $\Gamma_0$ nào đó của $\Gamma$.
:::

::: proof
1. Cho $\Gamma$ khả thỏa hữu hạn. Mỗi tập con hữu hạn của $\Gamma$ thỏa được, nên nó phi mâu thuẫn theo @cor:psc-satisfiable-consistent. Theo phần 4 của @prop:psc-consistent-iff, $\Gamma$ phi mâu thuẫn, và theo @thm:psc-completeness nó thỏa được.
2. Nếu $\Gamma_0 \models \varphi$ với một $\Gamma_0 \subseteq \Gamma$ hữu hạn thì $\Gamma \models \varphi$, vì mỗi $v$ thỏa $\Gamma$ đều thỏa $\Gamma_0$. Ngược lại, cho $\Gamma \models \varphi$. Theo tính đầy đủ $\Gamma \vdash \varphi$, theo @prop:pnd-finite-assumptions $\Gamma_0 \vdash \varphi$ với một $\Gamma_0 \subseteq \Gamma$ hữu hạn, và theo tính đúng đắn $\Gamma_0 \models \varphi$.
:::

::: lean thm:psc-compactness
:::

**Định lý compact** là một phát biểu về chân trị. Nó không nhắc tới các phép suy dẫn, nhưng chứng minh của ta đi qua chúng, và kích thước hữu hạn của một phép suy dẫn là điều làm cho chứng minh chạy được. @sec:psc-konig cho một chứng minh thứ hai không dùng phép suy dẫn nào. Phần 2 nói rằng một hệ quả của một tập vô hạn luôn có một lý do hữu hạn. Phần 1 nói điều tương tự về tính không thỏa được: một tập không thỏa được có một tập con hữu hạn không thỏa được.

::: example ex:psc-chain (Một lý do hữu hạn)
Cho $\Gamma = \{p_0\} \cup \{p_n \to p_{n + 1} : n \in \mathbb{N}\}$. Khi đó $\Gamma \models p_5$, và tập con hữu hạn $\{p_0, p_0 \to p_1, \dots, p_4 \to p_5\}$ đã cho $p_5$. Thêm các công thức $\neg p_n \vee \neg p_{n + 1}$ với mọi $n$. Tập mới không thỏa được, và tập con hữu hạn $\{p_0, p_0 \to p_1, \neg p_0 \vee \neg p_1\}$ không thỏa được.
:::

Định lý mang tên của một tính chất của các không gian. Trang bị cho tập mọi phép gán, tức là các hàm từ các biến vào $\{0, 1\}$, một tôpô: các tập mở là các hợp của những tập phép gán thỏa một công thức. Với tôpô này, phần 1 nói rằng không gian là compact theo nghĩa của N3. Chương 8 chứng minh định lý compact cho logic bậc nhất, nơi nó có những hệ quả mạnh về kích thước của các mô hình.

## Dùng tính compact

Tính compact cho phép ta đi từ các đối tượng hữu hạn tới các đối tượng vô hạn. Phương pháp có ba bước.

1. Viết bài toán vô hạn thành một tập công thức $\Gamma$, với một biến cho mỗi câu hỏi có hoặc không cơ bản về đối tượng.
2. Chỉ ra rằng mỗi tập con hữu hạn của $\Gamma$ đều thỏa được. Một tập con hữu hạn nhắc tới hữu hạn biến, nên nó mô tả một phần hữu hạn của bài toán, phần mà ta giải bằng trường hợp hữu hạn.
3. Tính compact cho một phép gán thỏa $\Gamma$, và ta đọc lời giải vô hạn ra từ nó.

Các biến của Chương 1 là $p_0, p_1, \dots$. Một bài toán thường có các biến với hai chỉ số hoặc hơn, như $p_{i, c}$ cho một nước $i$ và một màu $c$. Một song ánh từ tập các cặp chỉ số vào $\mathbb{N}$, như trong F1, Chương 10, đổi tên chúng thành $p_0, p_1, \dots$, nên ta dùng các chỉ số kép một cách thoải mái.

::: example ex:psc-order (Mở rộng một thứ tự)
Cho $\leq$ là một [[partial-order|thứ tự bộ phận]] (@def:partial-order) trên một tập đếm được $X$. Ta chỉ ra rằng có một [[total-order|thứ tự toàn phần]] trên $X$ chứa nó. Lấy một biến $p_{x, y}$ cho mỗi cặp phần tử của $X$, đọc là “$x$ đứng trước hoặc bằng $y$”. Cho $\Gamma$ chứa, với mọi $x$, $y$, $z$ trong $X$:
$$ p_{x, x}, \qquad p_{x, y} \wedge p_{y, x} \to \bot \ (x \neq y), \qquad p_{x, y} \wedge p_{y, z} \to p_{x, z}, \qquad p_{x, y} \vee p_{y, x}, $$
và $p_{x, y}$ với mỗi cặp có $x \leq y$. Một phép gán thỏa $\Gamma$ định nghĩa một thứ tự toàn phần chứa $\leq$. Một tập con hữu hạn của $\Gamma$ nhắc tới một tập hữu hạn $Y \subseteq X$. Thứ tự $\leq$ thu hẹp trên $Y$ mở rộng được thành một thứ tự toàn phần trên $Y$, bằng cách đặt một phần tử cực tiểu của $Y$ lên đầu và lặp lại. Thứ tự toàn phần này trên $Y$ thỏa tập con. Theo tính compact, $\Gamma$ thỏa được. @exr:psc-order-extension yêu cầu các chi tiết.
:::

::: check chk:psc-compactness
1. Tập $\{p_0 \vee p_1, \neg p_0\} \cup \{p_n \to \neg p_{n + 1} : n \geq 1\}$ có thỏa được không? Nó có khả thỏa hữu hạn không?
2. Cho $\Gamma$ không thỏa được. $\Gamma$ có nhất thiết chứa một công thức đơn lẻ không thỏa được không?
3. Chứng minh của @thm:psc-compactness đã dùng việc một phép suy dẫn là hữu hạn ở đâu?
:::
