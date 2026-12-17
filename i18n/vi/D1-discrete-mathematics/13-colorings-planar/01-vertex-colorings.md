---
title: Tô màu đỉnh và sắc số
source: content/D1-discrete-mathematics/13-colorings-planar/01-vertex-colorings.md
source_hash: "a95e23ef"
translator: agent
reviewed_by: ""
---

Một trường học tổ chức sáu kỳ thi trong một tuần: toán, vật lý, hóa học, sinh học, lịch sử và mỹ thuật. Hai kỳ thi có chung một học sinh không thể diễn ra cùng lúc. Môn toán có chung học sinh với mỗi môn trong năm môn kia. Quanh năm môn kia có một vòng xung đột: vật lý với hóa học, hóa học với sinh học, sinh học với lịch sử, lịch sử với mỹ thuật, và mỹ thuật với vật lý. Trường cần bao nhiêu ca thi?

Hãy lập một đồ thị với một đỉnh cho mỗi kỳ thi và một cạnh cho mỗi xung đột. Một kế hoạch cho tuần thi cho mỗi đỉnh một ca, và hai đầu mút của mỗi cạnh phải nhận các ca khác nhau. Đây là một cách tô màu đồ thị, với các ca là các màu. Ta trả lời câu hỏi này trong @ex:col-wheel.

## Tô màu

::: definition def:coloring (Tô màu)
Cho $G$ là một đồ thị với tập đỉnh $V$, và cho $k \ge 1$ là một số nguyên. Một **cách tô màu** $G$ bằng $k$ màu, hay một cách tô $k$ màu, là một hàm $c \colon V \to \{1, \dots, k\}$ sao cho $c(u) \ne c(v)$ với mỗi cạnh $uv$ của $G$. Đồ thị $G$ là tô được bằng $k$ màu nếu nó có một cách tô $k$ màu. Với mỗi màu $i$, tập $c^{-1}(i)$ các đỉnh có màu $i$ là một lớp màu.
:::

Một số sách gọi một cách tô màu theo nghĩa của ta là một cách tô màu đúng, và coi mọi hàm $V \to \{1, \dots, k\}$ là một cách tô màu. Trong chương này mọi cách tô màu đều là tô màu đúng. Một cách tô $k$ màu không cần dùng hết $k$ màu, nên một đồ thị tô được bằng $k$ màu cũng tô được bằng $(k+1)$ màu.

Một đồ thị có $n$ đỉnh tô được bằng $n$ màu, vì ta có thể cho mỗi đỉnh một màu riêng. Vậy số $k$ nhỏ nhất trong định nghĩa sau tồn tại.

::: definition def:chromatic-number (Sắc số)
**Sắc số** $\chi(G)$ của một đồ thị $G$ có ít nhất một đỉnh là số $k$ nhỏ nhất sao cho $G$ tô được bằng $k$ màu.
:::

Để chứng minh $\chi(G) = k$ bạn phải làm hai việc. Bạn đưa ra một cách tô bằng $k$ màu, điều này cho thấy $\chi(G) \le k$. Sau đó bạn chứng minh rằng không có cách tô nào bằng $k - 1$ màu, điều này cho thấy $\chi(G) \ge k$. Nửa đầu là một ví dụ duy nhất. Nửa sau là một khẳng định về mọi cách tô màu, và nó cần một lập luận.

::: example ex:col-first-values (Những sắc số đầu tiên)
1. Đồ thị đầy đủ $K_n$ có $\chi(K_n) = n$. Hai đỉnh bất kỳ được nối bởi một cạnh, nên chúng cần các màu khác nhau, và $n$ màu là đủ.
2. Một đồ thị có ít nhất một đỉnh và không có cạnh nào có sắc số 1: một màu dùng được cho mọi đỉnh.
3. Một đồ thị có ít nhất một cạnh có sắc số ít nhất 2, vì hai đầu mút của cạnh đó có màu khác nhau.
4. Bản đồ của @fig:map-coloring có sắc số 4. Hình cho một cách tô bằng bốn màu, và chú thích nêu một vật cản đối với ba màu, mà ta giải thích trong @ex:col-wheel.
:::

::: example ex:col-not-coloring (Một hàm không phải là cách tô màu)
Đánh số các đỉnh của chu trình $C_4$ là $1, 2, 3, 4$ theo vòng, và cho chúng các màu $1, 1, 2, 2$. Đây là một hàm từ tập đỉnh vào $\{1, 2\}$, nhưng nó không phải là một cách tô màu: cạnh từ đỉnh 1 tới đỉnh 2 có cả hai đầu mút màu 1. Các màu $1, 2, 1, 2$ cho một cách tô 2 màu, nên $\chi(C_4) = 2$.
:::

## Clique và tập độc lập

Hai loại tập đỉnh dưới đây cho những cận dưới đầu tiên của sắc số.

::: definition def:col-clique-independent (Clique và tập độc lập)
Cho $G$ là một đồ thị. Một tập $S$ các đỉnh là một **clique** nếu hai đỉnh bất kỳ của $S$ được nối bởi một cạnh. Nó là một **tập độc lập** nếu không có hai đỉnh nào của $S$ được nối bởi một cạnh. **Số clique** $\omega(G)$ là cỡ lớn nhất của một clique, và **số độc lập** $\alpha(G)$ là cỡ lớn nhất của một tập độc lập.
:::

Mỗi lớp màu của một cách tô màu là một tập độc lập, vì một cạnh bên trong một lớp sẽ có hai đầu mút cùng màu. Vậy một cách tô bằng $k$ màu cũng chính là một phân hoạch tập đỉnh thành $k$ tập độc lập, trong đó ta cho phép các phần rỗng.

::: proposition prop:col-lower-bounds (Hai cận dưới)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh. Khi đó
$$ \chi(G) \ge \omega(G) \qquad \text{và} \qquad \chi(G) \ge \frac{n}{\alpha(G)} . $$ {#eq:col-lower-bounds}
:::

::: proof
Cho $c$ là một cách tô màu bằng $k = \chi(G)$ màu. Các đỉnh của một clique $S$ có màu đôi một khác nhau, nên $c$ là đơn ánh trên $S$ và $\lvert S \rvert \le k$. Điều này đúng với một clique lớn nhất, nên $\omega(G) \le k$. Với cận thứ hai, $k$ lớp màu là các tập độc lập, nên mỗi lớp có nhiều nhất $\alpha(G)$ đỉnh. Chúng phân hoạch tập đỉnh, nên $n \le k \, \alpha(G)$.
:::

::: lean prop:col-lower-bounds
:::

::: example ex:col-wheel (Các kỳ thi của trường)
Đồ thị các kỳ thi là bánh xe $W_5$: một tâm, môn toán, được nối với năm đỉnh của một chu trình $C_5$. Một tam giác là một clique, và $W_5$ không có clique cỡ 4. Vậy $\omega(W_5) = 3$, và cận thứ nhất cho $\chi(W_5) \ge 3$.

Ta có thể làm tốt hơn. Trong $C_5$ một tập độc lập có nhiều nhất 2 đỉnh, vì ba đỉnh bất kỳ của một chu trình độ dài 5 luôn có hai đỉnh kề nhau. Vậy $\alpha(C_5) = 2$ và theo @eq:col-lower-bounds chu trình $C_5$ cần ít nhất $5/2$ màu, tức là 3 màu. Tâm được nối với cả năm đỉnh của chu trình, nên nó cần một màu mà chu trình không dùng. Do đó $\chi(W_5) \ge 4$. Bốn màu là đủ: tô chu trình bằng $1, 2, 1, 2, 3$ và tô tâm bằng 4. Trường cần bốn ca thi.
:::

Nước có màu 4 trong @fig:map-coloring cũng là tâm của một bánh xe $W_5$ theo cách đó. Năm nước láng giềng của nó tạo thành một chu trình độ dài 5, và vì thế bản đồ cần bốn màu.

Một đồ thị $H$ là đồ thị con của $G$ không cần nhiều màu hơn $G$: một cách tô màu $G$, thu hẹp về các đỉnh của $H$, là một cách tô màu $H$. Vậy $\chi(H) \le \chi(G)$. Đây là cách ta đã dùng chu trình bên trong bánh xe. Trong Lean với Mathlib, `SimpleGraph.Colorable.mono` phát biểu điều này cho tính tô màu được.

::: pitfall pit:col-clique-not-enough (Sắc số lớn không cần clique lớn)
Ta dễ nghĩ rằng một đồ thị cần nhiều màu chỉ vì nó có một clique lớn. Bánh xe $W_5$ cho thấy điều này sai: $\omega(W_5) = 3$ nhưng $\chi(W_5) = 4$. Khoảng cách này có thể lớn tùy ý. Trong @exr:col-mycielski bạn dựng các đồ thị không có tam giác nào, tức là có $\omega = 2$, và có sắc số bất kỳ mà bạn muốn.
:::

::: check chk:col-colorings
1. Tìm $\chi(C_6)$, với một cách tô màu và một lập luận cho cận dưới.
2. Tìm $\omega$ và $\alpha$ của đồ thị hai phía đầy đủ $K_{3,4}$.
3. Một đồ thị có 10 đỉnh và số độc lập bằng 3. @prop:col-lower-bounds cho biết gì về sắc số của nó?
:::
