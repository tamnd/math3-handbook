---
title: Số thứ tự kế tiếp, số thứ tự giới hạn và nghịch lý Burali-Forti
source: content/F3-set-theory/03-well-orders-ordinals/06-wo-burali-forti.md
source_hash: "0af95dd5"
translator: agent
reviewed_by: ""
---

Mỗi số tự nhiên có một số tiếp theo. Mỗi số thứ tự cũng vậy, nên đường thẳng các số thứ tự không bao giờ dừng. Nhưng đường thẳng này cũng có những điểm như $\omega$, mà không có số thứ tự nào đứng ngay trước. Mục này chia các số thứ tự thành ba loại, rồi chỉ ra rằng các số thứ tự quá nhiều để tạo thành một tập.

## Số thứ tự kế tiếp

::: definition def:wo-successor (Số thứ tự kế tiếp)
*Số kế tiếp* của một số thứ tự $\alpha$ là $\alpha + 1 = \alpha \cup \{\alpha\}$. Một số thứ tự $\beta$ là một **số thứ tự kế tiếp** nếu $\beta = \alpha + 1$ với một số thứ tự $\alpha$ nào đó.
:::

::: lean def:wo-successor
:::

::: proposition prop:wo-successor-least (Số kế tiếp là số thứ tự tiếp theo)
Với mỗi số thứ tự $\alpha$, tập $\alpha + 1$ là một số thứ tự, $\alpha < \alpha + 1$, và không có số thứ tự $\beta$ nào với $\alpha < \beta < \alpha + 1$.
:::

::: proof
Tập $\alpha \cup \{\alpha\}$ là một tập các số thứ tự. Nó bắc cầu: các phần tử của một phần tử của $\alpha$ đều thuộc $\alpha$, và các phần tử của $\alpha$ thuộc $\alpha \cup \{\alpha\}$. Vậy nó là một số thứ tự theo @prop:wo-sup. Nó chứa $\alpha$, nên $\alpha < \alpha + 1$. Nếu $\beta \in \alpha + 1$ thì $\beta \in \alpha$ hoặc $\beta = \alpha$, tức là $\beta \le \alpha$. Vậy không có $\beta$ nào nằm thực sự giữa chúng.
:::

::: lean prop:wo-successor-least
:::

Với một số tự nhiên $n$, số kế tiếp $n \cup \{n\}$ là $n + 1$, như trong Chương 2. Số kế tiếp của $\omega$ là $\omega + 1$, số thứ tự của @ex:wo-order-types. Ánh xạ $\alpha \mapsto \alpha + 1$ là đơn ánh: $\alpha$ là phần tử lớn nhất của $\alpha + 1$, nên có thể đọc lại nó từ $\alpha + 1$.

## Số thứ tự giới hạn

::: definition def:wo-limit (Số thứ tự giới hạn)
Một **số thứ tự giới hạn** là một số thứ tự khác $0$ và không phải là số thứ tự kế tiếp.
:::

::: lean def:wo-limit
:::

::: proposition prop:wo-three-kinds (Không, kế tiếp hoặc giới hạn)
Mỗi số thứ tự $\alpha$ thuộc đúng một trong ba loại: $0$, số thứ tự kế tiếp, số thứ tự giới hạn. Hơn nữa:

1. $\alpha$ là số thứ tự kế tiếp khi và chỉ khi $\alpha$ có một phần tử lớn nhất $\beta$, và khi đó $\alpha = \beta + 1$;
2. $\alpha$ là số thứ tự giới hạn khi và chỉ khi $\alpha \ne 0$ và $\alpha = \sup \alpha$, tức là với mỗi $\beta < \alpha$ cũng có $\beta + 1 < \alpha$.
:::

::: proof
Ba loại không chồng lên nhau: $0$ không phải là số kế tiếp, vì $\alpha + 1$ chứa $\alpha$, và các số thứ tự giới hạn được định nghĩa là phần còn lại.

1. Phần tử lớn nhất của $\beta + 1$ là $\beta$. Ngược lại, cho $\beta$ là phần tử lớn nhất của $\alpha$. Khi đó mỗi phần tử của $\alpha$ đều $\le \beta$, nên $\alpha \subseteq \beta + 1$. Ngoài ra $\beta + 1 \subseteq \alpha$, vì $\beta \in \alpha$ và $\beta \subseteq \alpha$. Vậy $\alpha = \beta + 1$.
2. Cho $\alpha \ne 0$. Hợp $\sup \alpha = \bigcup \alpha$ là cận trên nhỏ nhất của các phần tử của $\alpha$, theo @prop:wo-sup. Nếu $\alpha$ có một phần tử lớn nhất $\beta$ thì $\sup \alpha = \beta \ne \alpha$. Nếu không, mỗi $\beta < \alpha$ có một $\gamma$ nào đó với $\beta < \gamma < \alpha$, nên $\beta + 1 \le \gamma < \alpha$; các phần tử của $\alpha$ không có cận trên nào nằm dưới $\alpha$, và $\sup \alpha = \alpha$.
:::

::: lean prop:wo-three-kinds
:::

::: example ex:wo-limits (Các số thứ tự giới hạn)
1. Số thứ tự giới hạn nhỏ nhất là $\omega$. Mỗi số tự nhiên là $0$ hoặc là một số kế tiếp, và $\omega$ không có phần tử lớn nhất. Đây là lý do cần tiên đề vô hạn: không có nó thì không nhất thiết có số thứ tự giới hạn nào.
2. Số thứ tự $\omega \cdot 2$ của @ex:wo-order-types là một số thứ tự giới hạn, và nó là số thứ tự giới hạn tiếp theo sau $\omega$. Giữa chúng là các số kế tiếp $\omega + 1, \omega + 2, \dots$
3. Số thứ tự $\omega^2$ là một số thứ tự giới hạn, và các số thứ tự $\omega \cdot m$ với $m \ge 1$ nằm dưới nó cũng vậy. Chúng là các điểm $(m, 0)$ của @fig:wo-lex-plane.
:::

@fig:wo-successor-limit vẽ ba loại này. Ba trường hợp này trở lại trong Chương 4: một phép quy nạp hay một phép đệ quy trên các số thứ tự xử lý $0$, các số kế tiếp và các số thứ tự giới hạn như những trường hợp riêng. Tại một số thứ tự giới hạn $\lambda$, giá trị được dựng từ mọi giá trị nằm dưới $\lambda$, thường là dưới dạng một cận trên đúng.

::: figure fig:wo-successor-limit {fig=f3-wo-successor-limit width=0.95}
Các số thứ tự tới $\omega \cdot 2 + 3$. Các điểm nhỏ là $0$ và các số thứ tự kế tiếp. Các vòng tròn là các số thứ tự giới hạn $\omega$ và $\omega \cdot 2$: mỗi bản sao của $\omega$ dồn dần về một vòng tròn, và không có điểm nào đứng ngay trước vòng tròn.
:::

## Nghịch lý Burali-Forti

Mỗi tập $S$ các số thứ tự có một cận trên đúng $\sup S$ theo @prop:wo-sup, và khi đó $\sup S + 1$ là một số thứ tự nằm trên mỗi phần tử của $S$. Vậy không có tập các số thứ tự nào có mọi số thứ tự làm phần tử.

::: theorem thm:wo-burali-forti (Burali-Forti)
Không có tập nào mà các phần tử của nó đúng là các số thứ tự. Mạnh hơn, không có tập nào chứa mọi số thứ tự.
:::

::: proof
Giả sử $\Omega$ là một tập chứa mọi số thứ tự. Theo tiên đề tách, tập $\mathrm{On} = \{x \in \Omega : x \text{ là một số thứ tự}\}$ tồn tại, và nó là tập của mọi số thứ tự. Nó bắc cầu, vì mỗi phần tử của một số thứ tự là một số thứ tự (@prop:wo-ordinal-elements). Theo @prop:wo-sup, chính nó là một số thứ tự. Vậy $\mathrm{On} \in \mathrm{On}$, mà không số thứ tự nào là phần tử của chính nó.
:::

::: lean thm:wo-burali-forti
:::

Lập luận dẫn tới mâu thuẫn này là **nghịch lý Burali-Forti**: các số thứ tự được sắp tốt, nên chúng có một kiểu thứ tự, và kiểu này là một số thứ tự. Số thứ tự này là số lớn nhất, vậy mà nó lại có một số kế tiếp. Trong lý thuyết tập hợp ngây thơ, nơi mỗi tính chất định nghĩa một tập, lập luận này là một mâu thuẫn. Trong ZFC nó là một định lý: tính chất “$x$ là một số thứ tự” không định nghĩa một tập. Nó định nghĩa một lớp (@def:zfc-class), lớp mọi số thứ tự. Ta viết lớp này là $\mathbf{Ord}$, và @fig:wo-burali-forti vẽ nó.

::: figure fig:wo-burali-forti {fig=f3-wo-burali-forti width=0.95}
Lớp $\mathbf{Ord}$ mọi số thứ tự dưới dạng một đường thẳng không có đầu bên phải. Một tập $S$ các số thứ tự, tô màu, có một cận trên đúng $\sup S$, và số thứ tự $\sup S + 1$ nằm trên mỗi phần tử của $S$. Đường thẳng tiếp tục vượt qua mỗi tập.
:::

Nghịch lý mang tên Cesare Burali-Forti, người có bài báo năm 1897 chứa một lập luận loại này. Phần ghi chú cuối chương kể bài báo đó đã chứng minh điều gì và lập luận này có được dạng hiện nay như thế nào.

::: proposition prop:wo-bounded (Tập các số thứ tự bị chặn)
Một lớp các số thứ tự là một tập khi và chỉ khi nó có một cận trên trong các số thứ tự.
:::

::: proof
Nếu một lớp $C$ các số thứ tự là một tập thì $\sup C$ là một cận trên theo @prop:wo-sup. Nếu $C$ có một cận trên $\beta$ thì mỗi phần tử của $C$ thuộc $\beta + 1$, và $C = \{x \in \beta + 1 : x \in C\}$ là một tập theo tiên đề tách.
:::

::: lean prop:wo-bounded
:::

Trong @sec:wo-countable ta dùng mệnh đề này để chỉ ra rằng các số thứ tự đếm được tạo thành một tập. Chương 6 dựng từ chúng số thứ tự đầu tiên không đếm được.

::: check chk:wo-burali-forti
1. $\omega + 3$ là số thứ tự kế tiếp hay số thứ tự giới hạn? Còn $\omega \cdot 2$ và $0$ thì sao?
2. Hãy đưa ra một số thứ tự nằm trên mỗi phần tử của $S = \{\omega + n : n \in \omega\}$. $\sup S$ có thuộc $S$ không?
3. Chứng minh của @thm:wo-burali-forti dùng tiên đề tách ở đâu?
:::
