---
title: Lời giải
source: content/F3-set-theory/03-well-orders-ordinals/solutions.md
source_hash: "170428ed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wo-well-orders
1. Tập $\{1 - \tfrac{1}{n} : n \ge 1\} = \{0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots\}$ là một thứ tự tốt: $n \mapsto 1 - \tfrac{1}{n}$ tăng, nên tập này là một bản sao của $\mathbb{N} \setminus \{0\}$. Tập $\{\tfrac{1}{n} : n \ge 1\} = \{1, \tfrac{1}{2}, \tfrac{1}{3}, \dots\}$ thì không: toàn bộ tập không có phần tử nhỏ nhất.
2. Phần tử liền sau của $(0, 5)$ là $(0, 6)$. Các phần tử không có phần tử liền trước là $(0, 0)$, phần tử nhỏ nhất, và $(1, 0)$, phần tử có toàn bộ bản sao thứ nhất nằm dưới nó.
3. Ở vòng 1, phần tử $2$ là nhỏ nhất: $2 \mathrel{R} 0$ và $2 \mathrel{R} 1$, và không phần tử nào có quan hệ với 2. Sau đó $0$ là nhỏ nhất trong $\{0, 1\}$, rồi tới $1$. Danh sách là $2, 0, 1$, nên $R$ là một thứ tự tốt.
:::

::: answer chk:wo-segments
1. Có bốn đoạn: $\varnothing$, $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$. Ba đoạn đầu là $W_0$, $W_1$ và $W_2$. Đoạn cuối là toàn bộ thứ tự, không phải là đoạn thực sự.
2. Không. Ánh xạ này là một đẳng cấu từ $\mathbb{N}$ lên $\{1, 2, 3, \dots\}$, mà tập này không phải là một đoạn đầu, vì nó bỏ sót $0$. Điều này phù hợp với mệnh đề, vì dạng tổng quát của mệnh đề chỉ cấm các ánh xạ vào một đoạn $W_a$.
3. Đoạn dưới $\infty$ là $\mathbb{N}$. Nó không đẳng cấu với toàn bộ thứ tự, vì toàn bộ thứ tự có một phần tử lớn nhất còn $\mathbb{N}$ thì không.
:::

::: answer chk:wo-comparison
1. Trường hợp 2. Phép ghép là $n \mapsto (0, n)$ và $\infty \mapsto (1, 0)$, và $A$ đẳng cấu với đoạn của $B$ nằm dưới $b = (1, 1)$.
2. Theo bước 2: nếu $a \in D$ và $a' < a$ thì đẳng cấu từ $A_a$ lên $B_{f(a)}$ thu hẹp thành một đẳng cấu từ $A_{a'}$ lên một đoạn của $B$, nên $a' \in D$.
3. Các danh sách là $2, 0, 1$ và $1, 3, 0, 2$. Phép ghép là $f(2) = 1$, $f(0) = 3$, $f(1) = 0$. Vì $3 < 4$ nên đáp số là $A \cong B_2$, đoạn $\{1, 3, 0\}$ của $B$.
:::

::: answer chk:wo-ordinals
1. $\{0, 1, 3\}$ không phải, vì $2 \in 3$ và thiếu $2$. $\{0, 1, 2, 3\} = 4$ là một số thứ tự. $\{0, \{0\}, \{\{0\}\}\}$ là một tập bắc cầu, nhưng $0$ và $\{\{0\}\}$ không so sánh được theo $\in$, nên nó không phải là số thứ tự. $\omega \setminus \{0\}$ không bắc cầu, vì $0 \in 1$.
2. $\sup \{1, 4\} = 4$, $\sup \omega = \bigcup \omega = \omega$ và $\sup(\omega + 1) = \omega$.
3. Tập $\alpha \cap \beta$ là một tập các số thứ tự, và nó bắc cầu, vì là giao của các tập bắc cầu. Vậy nó là một số thứ tự theo @prop:wo-sup. Theo @prop:wo-ordinal-trichotomy, $\alpha \subseteq \beta$ hoặc $\beta \subseteq \alpha$, nên $\alpha \cap \beta$ là số nhỏ hơn trong hai số.
:::

::: answer chk:wo-order-types
1. Các kiểu là $4$ và $\omega + 1$. Tập $\{-n : n \in \mathbb{N}\}$ không được sắp tốt, nên nó không có kiểu thứ tự.
2. Đoạn đó là $\{0\} \times \mathbb{N}$ nối tiếp bởi $(1, 0)$, $(1, 1)$ và $(1, 2)$. Kiểu của nó là $\omega + 3$.
3. Các giá trị $F(a)$ là các số thứ tự, và chúng không nằm trong một tập cho trước: không có tập của mọi số thứ tự để tách chúng ra. Tiên đề thay thế gom các giá trị của $F$ trên tập $D$ thành một tập.
:::

::: answer chk:wo-burali-forti
1. $\omega + 3$ là số kế tiếp của $\omega + 2$. $\omega \cdot 2$ là một số thứ tự giới hạn. $0$ không thuộc loại nào trong hai loại này.
2. $\sup S = \bigcup S = \omega \cdot 2$, số nằm trên mỗi $\omega + n$ và không thuộc $S$. Bất kỳ số thứ tự nào $\ge \omega \cdot 2$ cũng được.
3. Ở bước tạo $\mathrm{On} = \{x \in \Omega : x \text{ là một số thứ tự}\}$ từ tập $\Omega$.
:::

::: answer chk:wo-countable
1. $f(3) = 0$. Với $a_1 = 0$, chỉ $U = \{0\}$ khác rỗng, nên $f(0) = -1$. Với $a_2 = 1$, $L = \{-1\}$ và $U = \{0\}$, nên $f(1) = -\tfrac{1}{2}$. Với $a_3 = 4$, $L = \{0, -1, -\tfrac{1}{2}\}$ và $U$ rỗng, nên $f(4) = 1$. Với $a_4 = 2$, $L = \{-1, -\tfrac{1}{2}\}$ và $U = \{0, 1\}$, nên $f(2) = -\tfrac{1}{4}$.
2. Điểm $(2, 1)$ là điểm 1 của bản sao trong $I_2 = [\tfrac{3}{4}, \tfrac{7}{8})$, tại $\tfrac{3}{4} + (1 - 2^{-1}) \cdot \tfrac{1}{8} = \tfrac{13}{16}$.
3. Có: $\omega + 5$ đếm được, nên nó thuộc $\omega_1$. Có: $\omega_1 + 1 = \omega_1 \cup \{\omega_1\}$.
:::

## Bài tập

::: solution exr:wo-which-orders
1. Có, vì đây là một tập con của $\mathbb{N}$; kiểu của nó là $\omega$.
2. Có: $-1 < -\tfrac{1}{2} < -\tfrac{1}{3} < \dots$, một bản sao của $\omega$.
3. Có, với kiểu $\omega \cdot 2$. Một tập con khác rỗng có một phần tử chẵn nhỏ nhất hoặc, nếu nó không có phần tử chẵn nào, một phần tử lẻ nhỏ nhất.
4. Có. Mỗi cặp chỉ có hữu hạn cặp nằm dưới nó, nên mỗi tập con khác rỗng có một phần tử nhỏ nhất: lấy một phần tử và xét hữu hạn phần tử nằm dưới nó. Kiểu của nó là $\omega$.
5. Có. Đây là $\mathbb{N}$ được liệt kê theo một cách mới, với kiểu $\omega$: mỗi phần tử có hữu hạn phần tử đứng trước nó.
6. Không. Tập $\{\mathrm{b}, \mathrm{ab}, \mathrm{aab}, \dots\}$ không có phần tử nhỏ nhất, vì $\mathrm{a}^{k+1}\mathrm{b}$ đứng trước $\mathrm{a}^k\mathrm{b}$.
:::

::: solution exr:wo-finite-types
1. Các kiểu là $3$, $4$ (thứ tự là $\varnothing, \{1\}, \{2\}, \{1, 2\}$) và $0$.
2. Ánh xạ $n \mapsto n - 1$ với $n \ge 1$, và $0 \mapsto \omega$. Đây là một song ánh lên $\omega \cup \{\omega\}$, và nó tăng: nó giữ nguyên thứ tự của các số dương, và nó đưa $0$, phần tử lớn nhất, tới phần tử lớn nhất $\omega$.
3. Thứ tự của phần 2 có một phần tử lớn nhất còn thứ tự thông thường thì không.
:::

::: solution exr:wo-successor-limit
1. Số kế tiếp của $4$.
2. Số thứ tự giới hạn.
3. Số kế tiếp của $\omega$.
4. Số thứ tự giới hạn.
5. Số kế tiếp của $\omega \cdot 2$.
6. Số thứ tự giới hạn.
7. $\sup \{2, 4, 6\} = 6$, số kế tiếp của $5$. $\sup \{2n : n \in \omega\} = \omega$, một số thứ tự giới hạn.
:::

::: solution exr:wo-segments-small
1. Các đoạn đầu là $\varnothing$, mỗi $n = \{0, \dots, n - 1\}$, $\omega$ và $\omega + 1$. Tất cả trừ $\omega + 1$ đều là đoạn thực sự. Theo @prop:wo-segments-are-wa, mỗi đoạn thực sự là đoạn dưới một điểm: $n = (\omega + 1)_n$ và $\omega = (\omega + 1)_\omega$.
2. Nếu $(i, m) < (0, n)$ thì $i = 0$, nên tập này đóng theo chiều đi xuống. Nó là đoạn dưới $(1, 0)$.
3. Nếu $y$ thuộc hợp và $x < y$ thì $y$ thuộc một trong các đoạn, nên $x$ cũng vậy. Nếu $y$ thuộc giao và $x < y$ thì $x$ thuộc mỗi đoạn.
:::

::: solution exr:wo-increasing
Nếu $f(x) < x$ thì $f(f(x)) < f(x)$, vì $f$ tăng, và bằng quy nạp $f^{n+1}(x) < f^n(x)$ với mỗi $n$. Vậy $x > f(x) > f(f(x)) > \dots$ là một dãy giảm vô hạn, điều mà phần 4 của @prop:wo-basic-facts cấm. Trên các số hữu tỉ trong $[0, 1]$, ánh xạ $f(x) = x / 2$ tăng và $f(\tfrac{1}{2}) = \tfrac{1}{4} < \tfrac{1}{2}$.
:::

::: solution exr:wo-iso-unique
Gọi $a$ là phần tử nhỏ nhất với $f(a) \ne g(a)$, và giả sử $f(a) < g(a)$. Giả sử $f(a) = g(c)$. Nếu $c < a$ thì $g(c) = f(c)$, nên $f(c) = f(a)$ và $c = a$, điều này sai. Nếu $c = a$ thì $f(a) = g(a)$, điều này sai. Nếu $c > a$ thì $g(c) > g(a) > f(a)$, điều này sai. Vậy $f(a)$ không thuộc ảnh của $g$, trong khi $g$ là toàn ánh lên $B$. Vậy $f = g$.
:::

::: solution exr:wo-lex-not-iso
1. Trong $\omega \times 2$, thứ tự là $(0, 0) < (0, 1) < (1, 0) < (1, 1) < \dots$, và $(n, i) \mapsto 2n + i$ là một đẳng cấu lên $\omega$.
2. Trong $2 \times \omega$, phần tử $(1, 0)$ có vô hạn phần tử nằm dưới nó. Trong $\omega$, mỗi phần tử có hữu hạn phần tử nằm dưới nó, và một đẳng cấu ánh xạ tập nằm dưới $x$ lên tập nằm dưới ảnh của $x$. Vậy hai thứ tự không đẳng cấu. Kiểu của $2 \times \omega$ là $\omega \cdot 2$.
3. Thứ tự thứ nhất là một hàng có kiểu $\omega$; thứ tự thứ hai là hai hàng như vậy, hàng này nối tiếp hàng kia, như hàng thứ ba của @fig:wo-opening.
:::

::: solution exr:wo-transitive-ordinals
1. $\{0, 1, 2, \omega\}$ không bắc cầu, vì $3 \in \omega$. Tập $\omega \cup \{\omega, \omega + 1\}$ bắc cầu, vì $\omega + 1 = \omega \cup \{\omega\}$ là một tập con của nó, và do đó nó là một số thứ tự, cụ thể là $\omega + 2$. Tập thứ ba không bắc cầu: $3 \in 4$ và thiếu $3$.
2. Cả hai đều là tập các số thứ tự. Nếu $y \in x \in \alpha \cap \beta$ thì $y \in \alpha$ và $y \in \beta$. Nếu $y \in x \in \alpha \cup \beta$ thì $y$ thuộc $\alpha$ hoặc thuộc $\beta$. Vậy cả hai tập đều bắc cầu, và cả hai đều là số thứ tự theo @prop:wo-sup.
3. Tập $\{0, 1, \{1\}\}$ bắc cầu, và $0$ và $\{1\}$ không so sánh được theo $\in$.
:::

::: solution exr:wo-descending
Giả sử $S \subseteq L$ khác rỗng và không có phần tử nhỏ nhất. Khi đó mỗi $x \in S$ có một $y \in S$ nào đó với $y < x$: nhờ tính so sánh được, một phần tử mà không có gì của $S$ nằm dưới nó sẽ là phần tử nhỏ nhất. Lấy $g$ như trong nguyên lý, và $x_0 \in S$, và đặt $x_{n+1} = g(x_n)$, bằng đệ quy theo $n$. Khi đó $x_0 > x_1 > x_2 > \dots$, điều bị loại trừ. Vậy $L$ là một thứ tự tốt.
:::

::: solution exr:wo-compute-type
1. Các giá trị $3x \bmod 5$ với $x = 0, \dots, 4$ là $0, 3, 1, 4, 2$. Danh sách là $0, 2, 4, 1, 3$, và các đoạn dưới những phần tử này có các kiểu $0, 1, 2, 3, 4$.
2. Bây giờ $4 \mathrel{R} 0$ và $0 \mathrel{R} 4$. Ở vòng 1 không phần tử nào là nhỏ nhất: $0$ không đạt vì $4 \mathrel{R} 0$, và mỗi phần tử khác không đạt vì nó không có quan hệ với $0$, trừ $4$, phần tử không có quan hệ với $2$.
3. Các danh sách là $0, 2, 4, 1, 3$ và $2, 0, 1$. Phép ghép là $0 \mapsto 2$, $2 \mapsto 0$, $4 \mapsto 1$, và thứ tự thứ hai hết trước. Vậy trường hợp là $+1$: thứ tự thứ hai đẳng cấu với đoạn $\{0, 2, 4\}$ của thứ tự thứ nhất, đoạn dưới $1$.
:::

::: solution exr:wo-comparison
1. Tập $\gamma = \alpha \cap \beta$ là một số thứ tự theo @exr:wo-transitive-ordinals. Giả sử $\gamma \ne \alpha$, và gọi $\delta$ là phần tử nhỏ nhất của $\alpha \setminus \gamma$. Nếu $\varepsilon \in \delta$ thì $\varepsilon \in \alpha$, và $\varepsilon \in \gamma$ theo cách chọn $\delta$. Nếu $\varepsilon \in \gamma$ thì $\varepsilon$ và $\delta$ là các phần tử của $\alpha$, nên chúng so sánh được; $\varepsilon = \delta$ và $\delta \in \varepsilon$ sẽ đặt $\delta$ vào $\gamma$, vì $\gamma$ bắc cầu. Vậy $\varepsilon \in \delta$. Do đó $\gamma = \delta \in \alpha$. Tương tự, $\gamma \ne \beta$ cho $\gamma \in \beta$. Nếu cả hai đều xảy ra thì $\gamma \in \alpha \cap \beta = \gamma$, điều này sai. Vậy $\gamma = \alpha$, tức là $\alpha \subseteq \beta$, hoặc $\gamma = \beta$. Cùng với phần thứ hai của chứng minh của @prop:wo-ordinal-trichotomy, điều này cho tính tam phân.
2. @prop:wo-ordinal-elements chỉ dùng các định nghĩa. @prop:wo-sup và @thm:wo-ordinal-type dùng tính so sánh được của các số thứ tự, tức là @prop:wo-ordinal-trichotomy, và các sự kiện của @sec:wo-segments.
3. Cho $A \cong \alpha$ và $B \cong \beta$ theo @thm:wo-ordinal-type. Nếu $\alpha = \beta$ thì $A \cong B$. Nếu $\alpha \in \beta$ thì $\alpha = \beta_\alpha$, và đẳng cấu từ $\beta$ lên $B$ ánh xạ nó lên một đoạn $B_b$, nên $A \cong B_b$. Trường hợp $\beta \in \alpha$ cũng vậy.
:::

::: solution exr:wo-embed-in-q
Dựng các song ánh tăng hữu hạn $f_0 \subseteq f_1 \subseteq \dots$ giữa các tập con hữu hạn của $A$ và $B$, với $f_0 = \varnothing$. Ở bước $2k + 1$, gọi $a$ là phần tử đầu tiên trong danh sách của $A$ không thuộc tập xác định của $f_{2k}$. Các phần tử của tập xác định nằm dưới $a$ đi tới một tập hữu hạn $L \subseteq B$, và các phần tử nằm trên $a$ đi tới một tập hữu hạn $U$, với $L$ nằm dưới $U$. Vì $B$ trù mật và không có điểm đầu mút, có $b \in B$ nằm trên $L$ và nằm dưới $U$; lấy $b$ đầu tiên như vậy trong danh sách của $B$, và thêm $(a, b)$. Bước $2k + 2$ làm tương tự từ $B$ sang $A$. Hợp của các $f_n$ tăng, nó được định nghĩa trên toàn bộ $A$ nhờ các bước lẻ, và nó là toàn ánh lên $B$ nhờ các bước chẵn. Các thứ tự $\mathbb{Q}$ và $\mathbb{Q} \cap (0, 1)$ đều đếm được, trù mật và không có điểm đầu mút, nên chúng đẳng cấu.
:::

::: solution exr:wo-bounded
1. Số thứ tự $\sup S + 1$ không thuộc $S$, nên tập $(\sup S + 2) \setminus S$ khác rỗng. Phần tử nhỏ nhất $\mu$ của nó không thuộc $S$. Một số thứ tự $\gamma < \mu$ thuộc $\sup S + 2$, và do đó nó thuộc $S$. Vậy $\mu$ là số thứ tự nhỏ nhất không thuộc $S$.
2. Tập này bắc cầu: nếu $\beta \in \alpha \in S$ thì $\beta < \alpha$, nên $\beta \in S$. Nó là một số thứ tự theo @prop:wo-sup.
3. Gọi $\gamma$ là kiểu của $\alpha + 1$ nối tiếp bởi một bản sao của $\mathbb{N}$. Thứ tự này không có phần tử lớn nhất, nên $\gamma$ là một số thứ tự giới hạn theo @prop:wo-three-kinds. Thứ tự $\alpha + 1$ là một đoạn đầu thực sự, nên $\alpha + 1 < \gamma$ theo @thm:wo-comparison. Nếu các số thứ tự giới hạn tạo thành một tập $L$ thì số thứ tự giới hạn nằm trên $\sup L$ sẽ vừa thuộc $L$ vừa nằm trên $\sup L$.
4. Nếu các số thứ tự kế tiếp tạo thành một tập thì nó sẽ chứa $\alpha + 1 > \alpha$ với mỗi $\alpha$, nên nó không có cận trên nào, trái với @prop:wo-bounded.
:::

::: solution exr:wo-real-countable
Cố định một danh sách $r_0, r_1, \dots$ của $\mathbb{Q}$, và gọi $q_x$ là số hữu tỉ đầu tiên trong danh sách nằm giữa $x$ và $x'$. Nếu $x < y$ trong $W$ thì $x' \le y$, nên $q_x < x' \le y < q_y$. Vậy $x \mapsto q_x$ là đơn ánh trên $W$ bỏ đi phần tử lớn nhất, nếu có, và $W$ đếm được. Số thứ tự $\omega_1$ không đếm được, nên nó không phải là kiểu của một tập con của $\mathbb{R}$.
:::

::: solution exr:wo-order-preserving-type
Nếu $\operatorname{type}(A) > \operatorname{type}(B)$ thì theo @thm:wo-comparison có một đẳng cấu $h : B \to A_a$ với một $a \in A$ nào đó. Khi đó $h \circ f : A \to A$ là ánh xạ tăng với giá trị trong $A_a$, trái với @prop:wo-no-segment-iso. Với một tập con $X$ của $\alpha$, ánh xạ bao hàm là ánh xạ tăng, nên $\operatorname{type}(X) \le \alpha$.
:::

::: solution exr:wo-burali-forti-paper
Phác thảo. Burali-Forti làm việc với cái mà ông gọi là các lớp được sắp hoàn hảo, một khái niệm mà ông cho là các tập được sắp tốt của Cantor nhưng thực ra lại khác [@moore1981]. Ông lập luận rằng các kiểu thứ tự của những lớp này không phải lúc nào cũng so sánh được, nên dạng tương tự của @prop:wo-ordinal-trichotomy không đúng. Mục đích của ông là một định lý về các kiểu, không phải một nghịch lý. Những người đọc về sau áp dụng lập luận của ông cho các thứ tự tốt của Cantor, nơi tính so sánh được đúng, và khi đó nó cho một mâu thuẫn trong lý thuyết tập hợp ngây thơ. Moore và Garciadiego lần theo sự thay đổi ý nghĩa này. Trong ZFC, lập luận chứng minh @thm:wo-burali-forti: các số thứ tự không tạo thành một tập.
:::

::: solution exr:wo-von-neumann-paper
Phác thảo. Các số thứ tự của von Neumann là các tập được sắp tốt trong đó mỗi phần tử là tập các phần tử đứng trước nó [@vonneumann1923]. Đây là phần 1 của @prop:wo-ordinal-elements, và với nó mỗi số thứ tự là tập các số thứ tự nhỏ hơn. Định lý nói rằng mỗi tập được sắp tốt đẳng cấu với một số thứ tự là @thm:wo-ordinal-type. Chứng minh của nó phải gom các số thứ tự của các đoạn $W_a$ thành một tập, và không có tập cho trước nào chứa tất cả chúng. Vậy tiên đề tách là không đủ, và cần một dạng của tiên đề thay thế, như @sec:wo-order-types giải thích.
:::
