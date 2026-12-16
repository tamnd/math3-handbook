---
title: Lời giải
source: content/F3-set-theory/07-axiom-of-choice/solutions.md
source_hash: "6bb75ee0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cho-choice-functions
1. Gọi $f(X)$ là phần tử của $X$ có giá trị tuyệt đối nhỏ nhất, và lấy phần tử dương nếu có hai phần tử như thế.
2. Đặt $f((a, b)) = (a + b)/2$, trung điểm.
3. Nó chọn một điểm từ mỗi tập của một họ, như trong phần 1. Tiên đề không cần thiết: quy tắc “lấy căn $\sqrt{y} \ge 0$” cho hàm đó.
:::

::: answer chk:cho-well-ordering
1. $a_0 = 3$, $a_1 = 2$, $a_2 = 1$ và $a_3 = A$. Vậy $\theta = 3$, và thứ tự tốt là $3, 2, 1$.
2. Tập $\emptyset$ có thể là một phần tử của $A$, và khi đó nó không thể đánh dấu kết thúc. Không tập nào là phần tử của chính nó, theo tiên đề chính quy, nên $A \notin A$.
3. $a_n = n$ với mỗi $n$, và $a_\omega = A$. Vậy $\theta = \omega$.
:::

::: answer chk:cho-zorn
1. Các phần tử tối đại là $5$, $6$, $7$, $8$ và $9$. Tập $\{2, 4, 8\}$ là một xích.
2. Các xích hữu hạn có cận trên, còn các xích vô hạn thì không. Bổ đề Zorn cần một cận trên cho mỗi xích, và $\omega$ không có phần tử tối đại.
3. Xích gồm các tập $\{0, 1, \dots, n\}$ không có cận trên trong $P$, vì một cận trên chứa $\omega$.
:::

::: answer chk:cho-equivalence
1. Trong hai phần tử bất kỳ của xích, phần tử này chứa phần tử kia, nên chúng trùng nhau ở chỗ cả hai cùng xác định. Một tập các hàm trùng nhau trên các tập xác định chung của chúng có hợp là một hàm.
2. Nó cần các thứ tự tốt trên cả hai tập, nên nó cần định lý sắp thứ tự tốt, mệnh đề 2.
3. Gọi $f(X)$ là phần tử nhỏ nhất của $X$ trong thứ tự tốt.
:::

::: answer chk:cho-uses
1. Các điểm tối tiểu là $a$ và $b$. Thuật toán liệt kê $a$, $b$, $c$, $d$. Có $5$ mở rộng tuyến tính: $a b c d$, $a b d c$, $b a c d$, $b a d c$ và $b d a c$.
2. Các tập con hữu hạn của $\omega$ không tạo thành một họ có đặc trưng hữu hạn: mỗi tập con hữu hạn của $\omega$ thuộc họ, nhưng $\omega$ thì không. Các tập có nhiều nhất $3$ phần tử thì tạo thành một họ như thế.
3. Các xích $\emptyset \subseteq \{1\} \subseteq \{1, 2\} \subseteq \{1, 2, 3\}$ và $\emptyset \subseteq \{1\} \subseteq \{1, 3\} \subseteq \{1, 2, 3\}$.
:::

::: answer chk:cho-weak-forms
1. Chứng minh thứ nhất không cần tiên đề nào, bằng quy nạp theo $n$. Chứng minh thứ hai cần tiên đề chọn đếm được. Chứng minh thứ ba cần tiên đề chọn phụ thuộc, vì mỗi số hạng phụ thuộc vào số hạng trước.
2. Không. Ánh xạ $k \mapsto 2n + k$ với $k < 2$ liệt kê $A_n$ cho mỗi $n$ theo một quy tắc, nên không cần lần chọn nào.
3. Đặt $f(A_n) = \sqrt{n + 2}$, căn dương.
:::

## Bài tập

::: solution exr:cho-finite-families
1. $\{(\{1, 2\}, 1), (\{3\}, 3), (\{2, 5, 7\}, 2)\}$.
2. Có $2 \cdot 1 \cdot 3 = 6$ hàm chọn.
3. Có $k_1 k_2 \cdots k_n$ hàm chọn. Các tập rời nhau, nên tập giá trị của một hàm chọn là một tập đại diện, và mỗi tập đại diện là tập giá trị của đúng một hàm chọn. Vậy cũng có $k_1 k_2 \cdots k_n$ tập đại diện.
:::

::: solution exr:cho-maximal-small
1. Các phần tử tối đại là $6$, $7$, $8$, $9$ và $10$. Không có phần tử lớn nhất.
2. Các phần tử tối đại là $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$. Không có phần tử lớn nhất.
3. Không có phần tử tối đại nào, và không có phần tử lớn nhất.
:::

::: solution exr:cho-chains-bounds
1. Một cận trên chứa mỗi $n$, nên nó là $\omega$. Vậy $\omega$ là cận trên duy nhất, và là cận trên nhỏ nhất.
2. Mỗi $x$ với $\tfrac{1}{2} \le x < 1$ là một cận trên của $(0, \tfrac{1}{2})$. Xích $(0, 1)$ không có cận trên trong $(0, 1)$.
3. Với $x \in (0, 1)$, điểm $(x + 1)/2$ lớn hơn và thuộc $(0, 1)$. Giả thiết không thỏa là mỗi xích có một cận trên: xích $(0, 1)$ không có cận trên nào.
:::

::: solution exr:cho-forms-proof
Phần 2 kéo theo phần 1. Cho $\mathcal{F}$ là một tập gồm các tập khác rỗng, và đánh chỉ số nó bởi chính nó: $A_X = X$ với $X \in \mathcal{F}$. Một phần tử của $\prod_{X \in \mathcal{F}} X$ là một hàm $f$ trên $\mathcal{F}$ với $f(X) \in X$, tức là một hàm chọn.

Phần 3 kéo theo phần 2. Đặt $A = \{(i, a) : i \in I, a \in A_i\}$, và đặt $p(i, a) = i$. Mỗi $A_i$ khác rỗng, nên $p$ là một toàn ánh lên $I$. Cho $g$ là một nghịch đảo phải. Khi đó $g(i) = (i, a_i)$ với một $a_i \in A_i$ nào đó, và $i \mapsto a_i$ thuộc tích.
:::

::: solution exr:cho-independent-graph
1. Cho $P$ là tập các tập độc lập, được sắp theo quan hệ bao hàm. Nó chứa $\emptyset$. Cho $C$ là một xích khác rỗng, và đặt $U = \bigcup C$. Hai đỉnh của $U$ nằm trong các phần tử $X$ và $Y$ của $C$, và một trong hai tập này chứa tập kia. Vậy cả hai đỉnh nằm trong cùng một tập độc lập, và chúng không kề nhau. Vậy $U \in P$ là một cận trên của $C$. Bổ đề Zorn cho một phần tử tối đại.
2. Không có hai số chẵn nào kề nhau. Mỗi số lẻ $n$ kề với số chẵn $n - 1$, nên không thể thêm số lẻ nào. Tập $\{1, 4, 6, 8, 10, \dots\}$ là độc lập, và tối đại: $0$ và $2$ kề với $1$, $3$ và $5$ kề với $4$, và mỗi số lẻ $n \ge 7$ kề với $n - 1$.
:::

::: solution exr:cho-finite-extension
Cho $(A, \le)$ hữu hạn. Nếu $A$ rỗng, danh sách rỗng thỏa mãn. Nếu không, $A$ có một phần tử tối tiểu $m$: bắt đầu tại một điểm bất kỳ và đi xuống chừng nào còn đi được, quá trình này dừng vì $A$ hữu hạn. Theo quy nạp, $A \setminus \{m\}$ có một mở rộng tuyến tính $L$. Đặt $m$ trước $L$. Nếu $x < y$ thì $y \ne m$, vì $m$ tối tiểu. Nếu $x = m$ thì $x$ đứng đầu. Nếu không, $x$ đứng trước $y$ trong $L$.

Nếu $\le$ không toàn phần, lấy $a$ và $b$ không so sánh được. Thứ tự $M'$ của @thm:cho-szpilrajn với $a$ đứng trước $b$ là một thứ tự bộ phận (@exr:cho-szpilrajn-step), và nó có một mở rộng tuyến tính, với $a$ đứng trước $b$. Theo cùng cách đó, có một mở rộng với $b$ đứng trước $a$. Vậy có hai mở rộng tuyến tính.
:::

::: solution exr:cho-count-extensions
1. $1$, $2$, $6$, $24$, $120$. Mỗi cách sắp các điểm là một mở rộng, nên có $n!$ mở rộng.
2. $2$. Điểm $(0, 0)$ đứng đầu và $(1, 1)$ đứng cuối, còn $(0, 1)$ và $(1, 0)$ đứng theo thứ tự nào cũng được.
3. $48$.
4. $5$, như trong @fig:cho-szpilrajn và trong phép kiểm thử của gói.
:::

::: solution exr:cho-szpilrajn-step
$M'$ chứa $M$, nên nó phản xạ.

Tính phản đối xứng. Cho $(x, y)$ và $(y, x)$ thuộc $M'$. Nếu cả hai thuộc $M$ thì $x = y$. Nếu $(x, y)$ là cặp mới và $(y, x) \in M$ thì $b \mathrel{M} y \mathrel{M} x \mathrel{M} a$, nên $b \mathrel{M} a$, điều này sai. Nếu cả hai là cặp mới thì $b \mathrel{M} x$ và $x \mathrel{M} a$, nên lại có $b \mathrel{M} a$.

Tính bắc cầu. Cho $(x, y)$ và $(y, z)$ thuộc $M'$. Nếu cả hai thuộc $M$ thì $(x, z)$ cũng vậy. Nếu $(x, y)$ là cặp mới và $(y, z) \in M$ thì $x \mathrel{M} a$ và $b \mathrel{M} y \mathrel{M} z$, nên $(x, z)$ là cặp mới. Nếu $(x, y) \in M$ và $(y, z)$ là cặp mới thì $x \mathrel{M} y \mathrel{M} a$ và $b \mathrel{M} z$, nên $(x, z)$ là cặp mới. Nếu cả hai là cặp mới thì ta có $b \mathrel{M} y$ và $y \mathrel{M} a$, điều này sai.
:::

::: solution exr:cho-zorn-from-hausdorff
Cho $P$ là một thứ tự bộ phận trong đó mỗi xích có một cận trên. Theo nguyên lý cực đại Hausdorff, xích $\emptyset$ là tập con của một xích tối đại $C$. Cho $u$ là một cận trên của $C$. Nếu $u < v$ với một $v \in P$ nào đó, thì $c \le u < v$ với mỗi $c \in C$, nên $v \notin C$ và $C \cup \{v\}$ là một xích lớn hơn. Điều này sai, nên $u$ tối đại.
:::

::: solution exr:cho-comparability-choice
Cho $i \colon A \to \alpha$ là một đơn ánh vào một số thứ tự. Khi đó $a \prec b$ khi và chỉ khi $i(a) < i(b)$ là một thứ tự tốt trên $A$, một bản sao của một tập con của $\alpha$. Vậy mỗi tập có một thứ tự tốt, và chứng minh mệnh đề 2 kéo theo mệnh đề 1 của @thm:cho-equivalence cho một hàm chọn. @prop:cho-comparability so sánh $A$ với số thứ tự $h(A)$, và không có đơn ánh nào từ $h(A)$ vào $A$, nên có một đơn ánh từ $A$ vào $h(A)$. Chứng minh của @thm:crd-hartogs dùng tiên đề thay thế để gom các kiểu thứ tự của các tập con được sắp thứ tự tốt của $A$ vào tập $h(A)$.
:::

::: solution exr:cho-tukey-choice
Cho $\Phi$ là tập các hàm chọn bộ phận của $\mathcal{F}$. Một tập $g$ thuộc $\Phi$ khi và chỉ khi hai điều kiện được thỏa. Mỗi phần tử của $g$ là một cặp $(X, x)$ với $X \in \mathcal{F}$ và $x \in X$. Không có hai cặp nào của $g$ có cùng thành phần thứ nhất và khác thành phần thứ hai. Mỗi điều kiện nói về một hoặc hai phần tử của $g$, nên $g \in \Phi$ khi và chỉ khi mỗi tập con hữu hạn của $g$ thuộc $\Phi$. Và $\emptyset \in \Phi$. Theo bổ đề Tukey, $\Phi$ có một phần tử tối đại $g$. Như trong chứng minh 3 kéo theo 1 của @thm:cho-equivalence, $\operatorname{dom} g = \mathcal{F}$.
:::

::: solution exr:cho-dc-cc
Cho $S$ là tập các dãy hữu hạn $(a_0, \dots, a_{n-1})$ với $a_i \in A_i$, kể cả dãy rỗng. Đặt $s \mathrel{R} t$ khi $t$ mở rộng $s$ thêm một số hạng. Một dãy độ dài $n$ có một mở rộng, vì $A_n$ khác rỗng, và đó là một lần chọn. Theo $\mathsf{DC}$, có $s_0 \mathrel{R} s_1 \mathrel{R} \cdots$. Mỗi $s_{k+1}$ mở rộng $s_k$, nên hợp của các $s_k$ là một hàm $f$ trên $\omega$ với $f(n) \in A_n$. Với tập $\{A_n : n \in \omega\}$, đặt $c(X) = f(n)$ với $n$ nhỏ nhất sao cho $A_n = X$. Khi đó $c$ là một hàm chọn.
:::

::: solution exr:cho-total-order
1. Quan hệ bằng nhau trên $A$ là một thứ tự bộ phận. Theo @thm:cho-szpilrajn, nó có một mở rộng tuyến tính, tức là một thứ tự toàn phần trên $A$.
2. Một thứ tự toàn phần trong đó mỗi tập con khác rỗng có một phần tử nhỏ nhất là một thứ tự tốt, theo @def:wo-well-order. Hàm đó chỉ gọi tên các phần tử nhỏ nhất này.
3. Thứ tự toàn phần của phần 1 không nhất thiết có các phần tử nhỏ nhất. Trên $\mathbb{R}$, nó có thể là thứ tự thông thường, trong đó $(0, 1)$ không có phần tử nhỏ nhất. Chứng minh của @thm:cho-szpilrajn không kiểm soát được các phần tử nhỏ nhất.
:::

::: solution exr:cho-zermelo-proofs
Đây là một bài tập đọc. Hãy so sánh chỗ mỗi chứng minh đưa vào hàm chọn, những tập mà nó áp dụng hàm đó, và cách mỗi chứng minh kết luận rằng mỗi phần tử của tập nhận được một vị trí. Sau đó hãy so sánh với phép đệ quy của @thm:cho-well-ordering, nơi số Hartogs làm cho danh sách dừng.
:::

::: solution exr:cho-zorn-paper
Đây là một bài tập đọc. Hãy viết nguyên lý đó bằng các từ xích, cận trên và phần tử tối đại của Mục 7.3. Với mỗi ứng dụng, hãy tìm họ tập, xích, và hợp đóng vai trò cận trên. Chứng minh của bổ đề Tukey (@prop:cho-tukey), bổ đề mà Mục 7.5 dùng cho các cơ sở của không gian vectơ, là mẫu để làm theo.
:::

::: solution exr:cho-kuratowski-paper
Đây là một bài tập đọc. Hãy so sánh giả thiết của nguyên lý với “mỗi xích có một cận trên” trong bổ đề Zorn và với đặc trưng hữu hạn trong bổ đề Tukey. Hãy ghi nhận nguyên lý có trước nào được bài báo dùng cho chứng minh, và so sánh nó với chứng minh của @thm:cho-zorn.
:::

::: solution exr:cho-szpilrajn-paper
Đây là một bài tập đọc. Hãy tìm bước mà bài báo thêm một cặp điểm không so sánh được vào thứ tự, và so sánh thứ tự mà nó dựng với $M'$ trong @thm:cho-szpilrajn và @exr:cho-szpilrajn-step.
:::
