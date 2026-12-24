---
title: Bài tập
source: content/F3-set-theory/03-well-orders-ordinals/exercises.md
source_hash: "762b63b9"
translator: agent
reviewed_by: ""
---

::: exercise exr:wo-which-orders {level=1}
Những thứ tự nào sau đây là thứ tự tốt? Với mỗi thứ tự không phải là thứ tự tốt, hãy đưa ra một tập con khác rỗng không có phần tử nhỏ nhất.

1. Tập $\{n^2 : n \in \mathbb{N}\}$ với thứ tự thông thường.
2. Tập $\{-\tfrac{1}{n} : n \ge 1\}$ với thứ tự thông thường của $\mathbb{Q}$.
3. Tập $\mathbb{N}$, được sắp sao cho các số chẵn đứng trước, theo thứ tự thông thường, rồi tới các số lẻ, theo thứ tự thông thường.
4. Tập $\mathbb{N} \times \mathbb{N}$ với $(m, n) < (m', n')$ khi $m + n < m' + n'$, hoặc $m + n = m' + n'$ và $m < m'$.
5. Tập $\mathbb{Z}$, được sắp thành $0, -1, 1, -2, 2, -3, 3, \dots$
6. Tập các xâu hữu hạn gồm các chữ cái a và b theo thứ tự từ điển, trong đó một xâu đứng trước mỗi xâu dài hơn bắt đầu bằng nó.
:::

::: exercise exr:wo-finite-types {level=1}
1. Hãy cho biết kiểu thứ tự của mỗi thứ tự tốt hữu hạn sau: $\{3, 7, 11\}$ với thứ tự thông thường; tập các tập con của $\{1, 2\}$ được sắp theo kích thước rồi theo thứ tự từ điển; thứ tự rỗng.
2. Chứng tỏ rằng $\mathbb{N}$ với thứ tự $1 < 2 < 3 < \dots < 0$ có kiểu $\omega + 1$. Hãy đưa ra đẳng cấu với $\omega + 1 = \omega \cup \{\omega\}$.
3. Chứng tỏ rằng thứ tự của phần 2 không đẳng cấu với $\mathbb{N}$ với thứ tự thông thường, mặc dù hai tập là như nhau.
:::

::: exercise exr:wo-successor-limit {level=1}
Với mỗi số thứ tự sau, hãy cho biết nó là $0$, một số thứ tự kế tiếp hay một số thứ tự giới hạn. Với mỗi số kế tiếp $\beta + 1$, hãy cho biết $\beta$.

1. $5$
2. $\omega$
3. $\omega + 1$
4. $\omega \cdot 2$, kiểu của $\{0, 1\} \times \mathbb{N}$
5. kiểu của $\{0, 1\} \times \mathbb{N}$ cùng thêm một điểm sau toàn bộ tập đó
6. $\omega^2$, kiểu của $\mathbb{N} \times \mathbb{N}$ với thứ tự từ điển
7. $\sup \{2, 4, 6\}$ và $\sup \{2n : n \in \omega\}$
:::

::: exercise exr:wo-segments-small {level=1}
1. Hãy liệt kê các đoạn đầu của $\omega + 1$. Những đoạn nào là thực sự, và những đoạn nào có dạng $(\omega + 1)_a$?
2. Trong $\{0, 1\} \times \mathbb{N}$, chứng tỏ rằng tập $\{0\} \times \mathbb{N}$ là một đoạn đầu, và viết nó thành đoạn dưới một điểm.
3. Chứng tỏ rằng một hợp các đoạn đầu của một thứ tự tuyến tính là một đoạn đầu, và một giao các đoạn đầu cũng vậy.
:::

::: exercise exr:wo-increasing {level=2}
Hãy chứng minh @lem:wo-increasing theo một cách thứ hai. Giả sử $f : W \to W$ tăng và $f(x) < x$ với một $x$ nào đó. Chứng tỏ rằng $x > f(x) > f(f(x)) > \dots$, và suy ra một mâu thuẫn từ phần 4 của @prop:wo-basic-facts. Sau đó chỉ ra bằng một ví dụ rằng bổ đề sai với các số hữu tỉ trong $[0, 1]$, một thứ tự có phần tử nhỏ nhất.
:::

::: exercise exr:wo-iso-unique {level=2}
Hãy chứng minh @prop:wo-iso-unique mà không dùng @lem:wo-increasing. Cho $f, g : A \to B$ là các đẳng cấu, và giả sử chúng khác nhau. Gọi $a$ là phần tử nhỏ nhất của $A$ với $f(a) \ne g(a)$, và giả sử $f(a) < g(a)$. Chứng tỏ rằng $f(a)$ không thuộc ảnh của $g$, và kết luận.
:::

::: exercise exr:wo-lex-not-iso {level=2}
Đặt $2 = \{0, 1\}$ với $0 < 1$. Xét các thứ tự từ điển trên $\omega \times 2$ và $2 \times \omega$.

1. Chứng tỏ rằng $\omega \times 2$ đẳng cấu với $\omega$, và đưa ra đẳng cấu đó.
2. Chứng tỏ rằng $2 \times \omega$ không đẳng cấu với $\omega$.
3. Hãy vẽ cả hai thứ tự thành các hàng điểm, như trong @fig:wo-opening.
:::

::: exercise exr:wo-transitive-ordinals {level=2}
1. Những tập nào sau đây là tập bắc cầu gồm các số thứ tự, và do đó là số thứ tự theo @prop:wo-sup: $\{0, 1, 2, \omega\}$, $\omega \cup \{\omega, \omega + 1\}$, $\{\alpha \in \omega + 1 : \alpha \ne 3\}$?
2. Chứng tỏ rằng $\alpha \cap \beta$ là một số thứ tự với các số thứ tự $\alpha$ và $\beta$, và $\alpha \cup \beta$ cũng vậy.
3. Hãy đưa ra một tập bắc cầu không phải là số thứ tự.
:::

::: exercise exr:wo-descending {level=2}
Cho $(L, <)$ là một thứ tự tuyến tính không có dãy giảm vô hạn $x_0 > x_1 > x_2 > \dots$ Chứng tỏ rằng $L$ là một thứ tự tốt. Hãy dùng dạng sau của tiên đề chọn: nếu $S \subseteq L$ khác rỗng và mỗi phần tử của $S$ có một phần tử của $S$ nằm dưới nó, thì có một hàm $g : S \to S$ với $g(x) < x$ với mỗi $x \in S$. Chương 7 phát biểu nguyên lý này, tiên đề chọn phụ thuộc, và chỉ ra cách nó suy ra từ tiên đề chọn.
:::

::: exercise exr:wo-compute-type {level=2 compute=true}
Hãy dùng gói `examples/F3/wellorder` hoặc chương trình của riêng bạn.

1. Hãy chạy @alg:wo-check trên quan hệ trên $\{0, 1, 2, 3, 4\}$ trong đó $x \mathrel{R} y$ khi $(3x \bmod 5) < (3y \bmod 5)$. Hãy cho biết danh sách nó trả về và kiểu thứ tự của mỗi đoạn.
2. Hãy làm cho quan hệ của phần 1 thất bại bằng cách thêm cặp $(4, 0)$. Vòng nào của thuật toán không tìm được phần tử nhỏ nhất?
3. Bằng @alg:wo-compare, hãy so sánh thứ tự của phần 1 với thứ tự $2 < 0 < 1$ trên $\{0, 1, 2\}$. Trường hợp nào xảy ra, và phép ghép là gì?
:::

::: exercise exr:wo-comparison {level=3}
Bài tập này cho một chứng minh thứ hai của @thm:wo-comparison, thông qua các số thứ tự.

1. Hãy chứng minh trực tiếp @prop:wo-ordinal-trichotomy. Chứng tỏ rằng $\gamma = \alpha \cap \beta$ là một số thứ tự. Nếu $\gamma \ne \alpha$, chứng tỏ rằng $\gamma$ là phần tử nhỏ nhất của $\alpha \setminus \gamma$, nên $\gamma \in \alpha$. Kết luận rằng $\gamma = \alpha$ hoặc $\gamma = \beta$, vì nếu không thì $\gamma \in \alpha \cap \beta = \gamma$.
2. Hãy kiểm tra rằng các chứng minh của @prop:wo-ordinal-elements, @prop:wo-sup và @thm:wo-ordinal-type chỉ dùng @thm:wo-comparison thông qua @prop:wo-ordinal-trichotomy.
3. Hãy suy ra @thm:wo-comparison từ @thm:wo-ordinal-type và phần 1.
:::

::: exercise exr:wo-embed-in-q {level=3}
Một thứ tự tuyến tính là *trù mật* nếu giữa hai phần tử có một phần tử thứ ba, và nó *không có điểm đầu mút* nếu nó không có phần tử nhỏ nhất và không có phần tử lớn nhất. Cho $A$ và $B$ là các thứ tự tuyến tính trù mật đếm được khác rỗng không có điểm đầu mút. Hãy chứng minh rằng $A \cong B$. Liệt kê $A$ thành $a_0, a_1, \dots$ và $B$ thành $b_0, b_1, \dots$, và dựng một đẳng cấu theo từng bước, như trong chứng minh của @thm:wo-countable-in-q. Ở các bước chẵn, hãy cho $a_i$ đầu tiên chưa được ghép một bạn ghép trong $B$; ở các bước lẻ, hãy cho $b_j$ đầu tiên chưa được ghép một bạn ghép trong $A$. Kết luận rằng $\mathbb{Q} \cong \mathbb{Q} \cap (0, 1)$.
:::

::: exercise exr:wo-bounded {level=3}
1. Cho $S$ là một tập các số thứ tự. Chứng tỏ rằng có một số thứ tự nhỏ nhất không thuộc $S$.
2. Chứng tỏ rằng một tập $S$ các số thứ tự đóng theo chiều đi xuống, theo nghĩa $\beta < \alpha \in S$ cho $\beta \in S$, là một số thứ tự.
3. Chứng tỏ rằng lớp mọi số thứ tự giới hạn không phải là một tập. Gợi ý: với mỗi số thứ tự $\alpha$, thứ tự $\alpha + 1$ nối tiếp bởi một bản sao của $\mathbb{N}$ có một kiểu thứ tự theo @thm:wo-ordinal-type. Chứng tỏ rằng kiểu này là một số thứ tự giới hạn nằm trên $\alpha$.
4. Chứng tỏ rằng lớp mọi số thứ tự kế tiếp không phải là một tập.
:::

::: exercise exr:wo-real-countable {level=3}
Cho $W \subseteq \mathbb{R}$ được sắp tốt bởi thứ tự thông thường của $\mathbb{R}$. Với mỗi $x \in W$ không phải là phần tử lớn nhất, gọi $x'$ là phần tử liền sau của nó trong $W$ (@prop:wo-basic-facts). Hãy chọn một số hữu tỉ $q_x$ với $x < q_x < x'$, theo một quy tắc không cần lựa chọn. Chứng tỏ rằng $x \mapsto q_x$ là đơn ánh, và kết luận rằng $W$ đếm được. Hãy suy ra rằng $\omega_1$ không phải là kiểu của bất kỳ tập con nào của $\mathbb{R}$.
:::

::: exercise exr:wo-order-preserving-type {level=3}
Cho $A$ và $B$ được sắp tốt, và cho $f : A \to B$ là ánh xạ tăng, không nhất thiết lên một đoạn đầu. Chứng tỏ rằng $\operatorname{type}(A) \le \operatorname{type}(B)$. Gợi ý: nếu không thì $B \cong A_a$ với một $a$ nào đó, và bạn được một ánh xạ tăng từ $A$ vào $A_a$. Kết luận rằng mỗi tập con của một số thứ tự $\alpha$ có kiểu thứ tự nhiều nhất là $\alpha$.
:::

::: exercise exr:wo-burali-forti-paper {level=4 source=buraliforti1897}
Hãy đọc bài báo năm 1897 của Burali-Forti trong bản dịch tiếng Anh của tuyển tập nguồn của van Heijenoort [@vanheijenoort1967], cùng phần giới thiệu của nó. Burali-Forti gọi thứ tự nào là một lớp được sắp hoàn hảo, và nó khác với thứ tự tốt của Cantor như thế nào? Ông đã kết luận gì từ lập luận của mình? Hãy so sánh kết luận của ông với @thm:wo-burali-forti, và dùng bài báo của Moore và Garciadiego [@moore1981] để cho biết lập luận này được biết đến như một nghịch lý như thế nào.
:::

::: exercise exr:wo-von-neumann-paper {level=4 source=vonneumann1923}
Hãy đọc bài báo năm 1923 của von Neumann về các số siêu hạn, bằng tiếng Đức hoặc trong bản dịch tiếng Anh của tuyển tập nguồn của van Heijenoort [@vanheijenoort1967]. Hãy phát biểu định nghĩa số thứ tự của ông, và so sánh nó với @def:wo-ordinal và với phần 1 của @prop:wo-ordinal-elements. Định lý nào của chương này nói rằng mỗi tập được sắp tốt có một số thứ tự, và vì sao chứng minh của nó cần tiên đề thay thế?
:::
