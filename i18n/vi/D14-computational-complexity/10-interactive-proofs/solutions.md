---
title: "Lời giải"
source: content/D14-computational-complexity/10-interactive-proofs/solutions.md
source_hash: "6ac0061e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ipsp-opening
1. Thông điệp chính là $G_0$ hoặc $G_1$. Hai đồ thị khác nhau khi xem như các tập cạnh, nên tôi so sánh thông điệp với cả hai và luôn biết đồng xu. Bạn chấp nhận một khẳng định sai.
2. Bước “đến từ đồ thị thứ nhất và từ đồ thị thứ hai với cùng một xác suất”. Bây giờ mỗi đồ thị chỉ dẫn đến một thông điệp, và nếu hai thông điệp khác nhau, tôi biết đồng xu.
3. Hai đồ thị. Mỗi thứ tự mới của các tên lại cho đồ thị đầy đủ, và điều đó cũng đúng với đồ thị không có cạnh.
:::

::: answer chk:ipsp-protocols
1. Trong Phần 1 có một hàm $P$, và hàm này nhận $x$ làm một đối số. Đó là một hàm chứ không phải một máy. Định nghĩa chỉ nói về các xác suất, và bộ kiểm chứng nhận các câu trả lời dưới dạng các thông điệp.
2. Cận cho lần chạy $i$ đúng với mọi giá trị cố định của các đồng xu trong các lần chạy trước. Với các đồng xu cố định, bên chứng minh là một trong các bên chứng minh ở Phần 2 của @def:ipsp-class, dù có biết các đồng xu này hay không.
3. Câu hỏi $0$ chỉ đến từ $00$ và cho $1$. Câu hỏi $2$ chỉ đến từ $11$ và cho $1$. Câu hỏi $1$ đến từ $01$ và $10$, và một trong hai từ này là đúng. Giá trị lại là $\frac34$.
:::

::: answer chk:ipsp-non-isomorphism
1. Hoán vị $\pi$ tác động lên các đỉnh của cả hai đồ thị, và trong chứng minh của tính đúng đắn, $\pi \circ \sigma$ phải là một hoán vị của cùng tập đó.
2. Có. Hai cặp $(b, \pi)$ là độc lập. Với các thông điệp $H_1, H_2$ cho trước, mỗi giá trị trong bốn giá trị của hai đồng xu vẫn có xác suất $\frac14$. Vậy một câu trả lời cho cả hai câu hỏi đúng với xác suất $\frac14$.
3. Đồ thị $H$ vẫn độc lập với $b$. Bên chứng minh luôn nói $1$ và đúng với xác suất $\frac34$. Không có cách trả lời nào khác tốt hơn.
:::

::: answer chk:ipsp-public-coins
1. Phiếu thứ $i$ chỉ có thể là “có” nếu có một từ tốt cho $r_i$, và điều kiện này chỉ phụ thuộc vào $r_i$. Merlin không thể dùng $r_2$ để tìm một từ tốt cho $r_1$.
2. Cận hợp. Với sai số $\frac13$, cận này cho $\frac13 \cdot 2^q$, và số này không nhỏ hơn $1$ với $q \geq 2$.
3. Với các thông điệp rỗng, thứ tự là A MA MA M, tức là AMAMAM. Phép đổi chỗ các thông điệp $2$ và $3$ cho AMAM, trong đó thông điệp thứ nhất của Merlin gồm thông điệp thứ nhất của Merlin trong trò chơi và $l$ bản sao của thông điệp thứ hai.
:::

::: answer chk:ipsp-set-size
1. Arthur có thể tính $\sigma(H)$ và so sánh với $H$. Arthur không biết cách nhanh nào để tìm một song ánh từ $G_i$ tới $H$, nên Merlin gửi song ánh đó.
2. Ta có $2^2 < 5 \leq 2^3$, nên $k = 4$ và $p = \frac{5}{16}$. Các cận là $\frac{15}{64}$ và $\frac{5}{32}$.
3. Ở bước thứ hai. Kết quả của @thm:ipsp-babai-moran nói về các giao thức với đồng xu công khai, nên ở đó cần giao thức cho $\mathrm{GNI}$ từ @cor:ipsp-gni-am, chứ không phải giao thức của @thm:ipsp-gni.
:::

::: answer chk:ipsp-sum-check
1. Tại các điểm có $2 + x - x^2 = 53$. Theo môđun $101$, đó là $46$ và $56$. Đa thức hằng có tổng các giá trị tại $0$ và $1$ là $53 + 53 = 106 = 5$, nên qua được phép kiểm tra đầu tiên.
2. Một đa thức có nhiều hệ số hơn có thể trùng với đa thức đúng tại nhiều điểm hơn. Một đa thức bậc $p - 1$ có thể nhận các giá trị tùy ý cho trước tại mọi điểm của $\mathbb{F}_p$.
3. Phép kiểm tra thứ nhất, vì $105 > 2^3$. Nếu không có bước này, khẳng định $4 + 101$ sẽ được chấp nhận theo môđun $101$, nhưng không được chấp nhận theo môđun một số nguyên tố khác.
:::

::: answer chk:ipsp-shamir
1. Giá trị của dãy là $0$ hoặc $1$ trong các số nguyên và trong mỗi trường $\mathbb{F}_p$. Một khẳng định sai nói $1$ thay cho $0$, và hai số này khác nhau theo môđun mỗi số nguyên tố. Một số đếm sai có thể đúng theo môđun một vài số nguyên tố.
2. Các giá trị tại $0$ và $1$ là $1$ và $1$, nên $\Lambda_x$ cho đa thức hằng $1$. Tại $x = 2$, giá trị trước đó là $1 - 2 + 4 = 3$, và bây giờ là $1$.
3. Dãy là $\forall_x \Lambda_x \exists_y \Lambda_x \Lambda_y$. Điểm cho $x$ được chọn ở vòng 1 và thay đổi ở các vòng 2 và 4.
:::

::: answer chk:ipsp-consequences
1. Nếu Merlin thấy các đồng xu, Merlin có thể chọn cho mỗi từ gồm các kết quả tung một mạch làm cho $V$ chấp nhận. Khi đó các mạch cho các đồng xu khác nhau là các bên chứng minh khác nhau, và cận cho một bên chứng minh không áp dụng được.
2. Ở bước cuối cùng. Ta so sánh các cuộc trao đổi với hai lời sấm khi các câu trả lời của bên chứng minh là như nhau. Nếu bên chứng minh thay đổi, các câu hỏi cũng có thể thay đổi.
3. Có. Ta có $\overline{L_A} \in \mathrm{NP}^A$ (thêm các từ không có dạng $1^n$), và @prop:ipsp-deterministic đúng với một lời sấm.
:::

::: answer chk:ipsp-many-provers
1. Bộ kiểm chứng có thể bỏ qua mọi bên chứng minh trừ một bên.
2. Ít nhất một trong hai bên đã không theo hàm chung cho câu hỏi này. Vậy khi đó một bộ kiểm chứng sẽ bác bỏ.
3. Có $12 + 4 = 16$ mục, một mục cho mỗi bản sao của đường đi và một mục cho mỗi bản sao của hình sao.
:::

::: answer chk:ipsp-link-zero-knowledge
1. Bộ kiểm chứng chọn $b$ và $\pi$ rồi tính $H = \pi(G_b)$. Với một từ thuộc tập, câu trả lời của bên chứng minh trung thực là $b$, nên bộ kiểm chứng viết $b$ làm câu trả lời.
2. Bên chứng minh tạo $H$ từ đồ thị mà đồng xu chọn, với một hoán vị ngẫu nhiên mà mình biết. Khi đó bên này luôn đưa ra được song ánh, ngay cả với hai đồ thị không đẳng cấu.
:::

## Bài tập

::: solution exr:ipsp-three-graphs
Như trong @thm:ipsp-gni, phân phối của $H$ là như nhau đối với các chỉ số của các đồ thị đẳng cấu.

Nếu đúng hai đồ thị đẳng cấu, thì bên chứng minh thấy được $H$ có thuộc về đồ thị thứ ba hay không. Đồ thị thứ ba được chọn với xác suất $\frac13$, và khi đó câu trả lời đúng. Nếu không, hai chỉ số còn lại có khả năng như nhau, và câu trả lời đúng với xác suất $\frac12$. Gộp lại, ta được $\frac13 + \frac23 \cdot \frac12 = \frac23$. Nếu cả ba đẳng cấu, cơ hội là $\frac13$.

Vậy sai số của một lần chạy là $\frac23$. Với các đồng xu mới trong mỗi lần chạy, $t$ lần chạy có sai số $\bigl( \frac23 \bigr)^t$. Số này là $\frac49$ với $t = 2$ và là $\frac{8}{27} < \frac13$ với $t = 3$. Ba lần chạy là đủ.
:::

::: solution exr:ipsp-few-coins
Merlin gửi một chứng chỉ $y$, được viết thêm cho đủ độ dài $q(n)$, còn Arthur kiểm tra chứng chỉ này và bỏ qua $r$. Với $x \in A$, từ $y$ đúng được chấp nhận với xác suất $1$, và với $x \notin A$, mỗi $y$ được chấp nhận với xác suất $0$.

Với phần thứ hai, đặt $k = \lfloor c \log n \rfloor$. Có $2^k \leq n^c$ từ $u \in \{0, 1\}^k$. Với $y$ cho trước, một máy tất định chạy phép kiểm tra cho mọi $u$, với các số $0$ viết tiếp theo sau, và đếm xem có bao nhiêu từ được chấp nhận. Tỉ lệ của các $u$ này đúng bằng xác suất theo $r$. Vậy $y$ là một chứng chỉ: chấp nhận nếu tỉ lệ này ít nhất là $\frac23$. Việc này cần $n^c$ lần chạy, mỗi lần mất thời gian đa thức.
:::

::: solution exr:ipsp-product
Theo @prop:ipsp-repeat, có các bộ kiểm chứng $V_A$ và $V_B$ với sai số nhiều nhất là $\frac18$. Bộ kiểm chứng mới chạy $V_A$ rồi chạy $V_B$ với các đồng xu mới, và viết tên của bộ kiểm chứng đang chạy vào trước mỗi câu hỏi. Bên chứng minh trung thực lần lượt đóng vai cả hai bên chứng minh trung thực.

*Giao.* Chấp nhận nếu cả hai chấp nhận. Với $x \in A \cap B$, xác suất để ít nhất một trong hai bác bỏ nhiều nhất là $\frac18 + \frac18 = \frac14$. Với $x \notin A$, lần chạy của $V_A$ chấp nhận với xác suất nhiều nhất là $\frac18$. Với $x \notin B$, cố định các đồng xu của $V_A$. Khi đó bên chứng minh trong lần chạy thứ hai là một hàm cố định, và $V_B$ chấp nhận với xác suất nhiều nhất là $\frac18$.

*Hợp.* Chấp nhận nếu ít nhất một trong hai chấp nhận. Với $x \in A \cup B$, một trong hai lần chạy chấp nhận với xác suất ít nhất là $\frac78$. Với $x \notin A \cup B$, mỗi lần chạy chấp nhận với xác suất nhiều nhất là $\frac18$, dù trước đó đã xảy ra điều gì. Vậy xác suất để ít nhất một lần chạy chấp nhận nhiều nhất là $\frac14$.
:::

::: solution exr:ipsp-clause
Theo dạng thứ hai của quy tắc cho $\lor$, mệnh đề tuyển này chỉ sai nếu mọi literal của mệnh đề đều sai:
$$ 1 - (1 - x_1) \, x_2 \, (1 - x_3) = 1 - x_2 + x_1 x_2 + x_2 x_3 - x_1 x_2 x_3 . $$
Tổng trên hình lập phương là $8 - 1 = 7$: chỉ điểm $(0, 1, 0)$ làm cho mệnh đề tuyển này sai. Với $x_1 \lor x_1$, quy tắc cho $2x_1 - x_1^2$. Đa thức này có các giá trị đúng tại $0$ và $1$, nhưng có bậc $2$. Vì vậy trước hết ta bỏ các literal lặp lại.
:::

::: solution exr:ipsp-colours
Người bạn cầm mỗi tay một quả bóng và cho bạn xem. Người đó giấu tay sau lưng, tung một đồng xu, đổi chỗ hai quả bóng hoặc không, rồi lại cho bạn xem. Bạn nói hai quả bóng đã bị đổi chỗ hay chưa. Sau $20$ vòng với các đồng xu mới, người đó tin bạn nếu mọi câu trả lời đều đúng. Nếu hai quả bóng giống nhau, hình ảnh bạn thấy sẽ không phụ thuộc vào đồng xu, nên mỗi câu trả lời sẽ đúng với xác suất $\frac12$, và $2^{-20} < 10^{-6}$.

Hai quả bóng là hai đồ thị, và đồng xu là đồng xu. Hoán vị tương ứng với việc đôi tay không để lộ dấu vết nào khác của việc đổi chỗ. Cuối cùng, người đó biết rằng hai quả bóng khác nhau. Người đó không biết quả nào màu đỏ, và không thể thuyết phục một người thứ ba.
:::

::: solution exr:ipsp-one-sided
(a) Theo @prop:ipsp-in-pspace, tập này thuộc $\mathrm{PSPACE}$, và theo @thm:ipsp-shamir, tập này có một giao thức với tính đầy đủ có xác suất $1$.

(b) Một chứng chỉ cho $x$ là một từ $r$ gồm các kết quả tung cùng với một danh sách các câu trả lời sao cho $V$ chấp nhận với các đồng xu và các câu trả lời này. Một máy tất định kiểm tra chứng chỉ trong thời gian đa thức. Với $x \in A$, có một chứng chỉ như vậy, vì xác suất $\frac23$ khác $0$. Với $x \notin A$, không có chứng chỉ nào. Thật vậy, giả sử $r$ và $a_1, \dots, a_j$ là một chứng chỉ. Khi đó bên chứng minh luôn đưa ra $a_i$ làm câu trả lời thứ $i$ sẽ làm cho $V$ chấp nhận với từ $r$, tức là với một xác suất dương.
:::

::: solution exr:ipsp-gap
Mỗi tập trong $\mathrm{MA}$ thuộc lớp mới, với $a = \frac13$ và $s = 3$. Với chiều ngược lại, Merlin gửi một $y$. Arthur kiểm tra từ này bằng $t = 4 s(n)^2$ từ độc lập $r_1, \dots, r_t$ và chấp nhận nếu tỉ lệ các phép kiểm tra chấp nhận ít nhất là $a(n) + \frac{1}{2s(n)}$. Kỳ vọng của tỉ lệ này là kỳ vọng của một phép kiểm tra. Nếu kết quả sai, thì tỉ lệ này lệch khỏi kỳ vọng ít nhất $\frac{1}{2s(n)}$ về phía sai. Theo @thm:hoeffding, việc này có xác suất nhiều nhất là
$$ e^{-2t / (4 s(n)^2)} = e^{-2} = 0.135\ldots < \frac13 . $$
Số $t$ là một đa thức, và $a(n)$ được tính trong thời gian đa thức.
:::

::: solution exr:ipsp-conp-am
Theo @thm:ipsp-babai-moran với $k = 100$, tập này thuộc $\mathrm{AM}$. Tập này là đầy đủ cho $\mathrm{coNP}$: với $B \in \mathrm{coNP}$, một phép quy dẫn từ $\overline{B}$ về $\mathrm{3SAT}$ đưa các từ của $B$ tới các công thức không có phép gán thỏa mãn. Arthur có thể tính phép quy dẫn trước, nên $\mathrm{coNP} \subseteq \mathrm{AM}$. Bước thứ hai và bước thứ ba trong chứng minh của @thm:ipsp-gi-not-complete chỉ dùng bao hàm này. Hai bước đó cho $\Sigma_2^p \subseteq \mathrm{AM} \subseteq \Pi_2^p$ và $\mathrm{PH} = \Sigma_2^p$.

Giao thức kiểm tra tổng cho một công thức có $n$ biến có $n$ vòng. Với $n > 50$, giao thức có nhiều hơn $100$ thông điệp, và không hằng số nào chặn được số thông điệp.
:::

::: solution exr:ipsp-triangles
Với các từ $u, v$ có độ dài $l$, đặt $a(u, v)$ bằng $1$ nếu $uv$ là một cạnh và bằng $0$ trong trường hợp còn lại. Với $u \in \{0, 1\}^l$, đặt $\chi_u(x) = \prod_{i} \bigl( u_i x_i + (1 - u_i)(1 - x_i) \bigr)$. Đa thức này có giá trị $1$ tại $x = u$ và $0$ tại các từ khác. Đa thức
$$ f(x, y) = \sum_{u, v} a(u, v) \, \chi_u(x) \, \chi_v(y) $$
có bậc nhiều nhất là $1$ theo mỗi biến, và $f = a$ trên các từ. Đặt $g(x, y, z) = f(x, y) f(y, z) f(x, z)$. Mỗi biến xuất hiện trong hai thừa số, nên bậc nhiều nhất là $2$. Tổng trên $\{0, 1\}^{3l}$ đếm các danh sách $(x, y, z)$ gồm ba đỉnh tạo thành một tam giác. Mỗi tam giác được đếm $6$ lần.

Tổng này nhiều nhất là $n^3$. Lấy số nguyên tố nhỏ nhất $p > \max(n^3, 36l)$. Bên chứng minh gửi tổng $c$, và bộ kiểm chứng bác bỏ nếu $c > n^3$ hoặc nếu $c$ không chia hết cho $6$. Vậy một khẳng định sai thì cũng sai theo môđun $p$. Theo @thm:ipsp-sum-check, sai số nhiều nhất là $2 \cdot \frac{3l \cdot 2}{p} \leq \frac13$, với thừa số $2$ dành cho các điểm lấy từ đồng xu.

Bên chứng minh gửi mỗi đa thức bằng các giá trị của đa thức đó tại ba điểm. Muốn vậy, với mỗi thông điệp, bên này cộng nhiều nhất $\frac32 n^3$ giá trị của $g$. Bộ kiểm chứng cần $g$ tại một điểm $(r, r', r'')$. Bộ kiểm chứng tính $3n$ số $\chi_u(r)$, $\chi_u(r')$, $\chi_u(r'')$ bằng $O(nl)$ phép toán, rồi tính ba tổng theo $n^2$ cặp $u, v$.
:::

::: solution exr:ipsp-three-values
Trong vòng $i$, bộ kiểm chứng kiểm tra $\tilde{s}_i(0) + \tilde{s}_i(1) + \tilde{s}_i(2) = c_{i-1}$. Phần còn lại giữ nguyên. Chứng minh của tính đúng đắn chỉ dùng hai tính chất: một khẳng định sai qua được phép kiểm tra thì có $\tilde{s}_i \neq s_i$, và hai đa thức như vậy trùng nhau tại không quá $d$ điểm. Vậy sai số vẫn nhiều nhất là $\frac{nd}{p}$.

Số các điểm có $g(x) = 1$ chính là tổng, tính trong các số nguyên, và nhiều nhất là $3^n$. Với $p > 3^n$, một khẳng định $c \leq 3^n$ là đúng nếu khẳng định đó đúng theo môđun $p$. Với $p$ nhỏ hơn, ta dùng một vài số nguyên tố có tích lớn hơn $3^n$, như trong @thm:ipsp-sharp-sat.
:::

::: solution exr:ipsp-prover-power
Câu trả lời thứ nhất là số phép gán thỏa mãn, một giá trị của một hàm trong $\mathrm{\#P}$. Các câu trả lời khác là các đa thức $s_i$ theo môđun một số nguyên tố $p \leq 128 N^3$, được cho bởi $d + 1$ giá trị tại các điểm $X = 0, \dots, d$ (với $d < p$). Từ các giá trị này, một máy tính ra các hệ số trong thời gian đa thức.

Vậy ta xét $s_i(X)$ với $p$, $r_1, \dots, r_{i-1}$ và $X$ cố định. Với một từ $w$ gồm các giá trị cho $x_{i+1}, \dots, x_n$ và với mệnh đề tuyển thứ $j$, gọi $v_j(w) \in \{0, \dots, p - 1\}$ là số dư của đa thức của mệnh đề tuyển thứ $j$ tại điểm $(r_1, \dots, r_{i-1}, X, w)$. Số nguyên
$$ T = \sum_{w} \prod_{j=1}^{m} v_j(w) $$
có số dư $s_i(X)$ theo môđun $p$. Số này đếm tất cả các danh sách $(w, e_1, \dots, e_m)$ gồm các số nguyên thỏa mãn $0 \leq e_j < v_j(w)$ với mọi $j$. Một danh sách như vậy có độ dài đa thức và được kiểm tra trong thời gian đa thức. Vậy $T$ là một giá trị của một hàm trong $\mathrm{\#P}$, với đầu vào chứa $\varphi$, $p$, $X$ và các điểm. Máy hỏi $T$ rồi rút gọn theo môđun $p$. Tổng cộng máy hỏi hai hàm trong $\mathrm{\#P}$. Một hàm có thêm một bit trong đầu vào để chọn một trong hai hàm đó cũng thuộc $\mathrm{\#P}$.
:::

::: solution exr:ipsp-degree
(a) Đa thức $x_1$ không chứa $x_n$, nên $\forall_n x_1 = x_1 \cdot x_1 = x_1^2$. Mỗi toán tử lại bình phương một lần nữa. Sau $n - 1$ toán tử, kết quả là $x_1^{2^{n-1}}$.

(b) Ta có $\forall_n x_1 = x_1^2$ và $\Lambda_1 x_1^2 = (1 - x_1) \cdot 0 + x_1 \cdot 1 = x_1$. Vậy sau mỗi cặp $\Lambda_1 \forall_i$, kết quả lại là $x_1$.

(c) Trong vòng cho $x_1$, đa thức có thể có bậc $2^{n-1} \geq p$. Khi đó cận cho xác suất để hai đa thức khác nhau trùng nhau tại một điểm ngẫu nhiên là $\frac{2^{n-1}}{p} \geq 1$. Quả thật, hai đa thức khác nhau có thể trùng nhau tại mọi điểm của $\mathbb{F}_p$, chẳng hạn $x^p$ và $x$. Bên chứng minh cũng sẽ phải gửi $2^{n-1} + 1$ hệ số.
:::

::: solution exr:ipsp-np-bpp
Giả sử một máy không tất định $N$ với lời sấm $B \in \mathrm{BPP}$ quyết định $A$ trong thời gian $t = t(n)$, trong đó $t(n) \geq 1$ là một đa thức. Vậy $N$ thực hiện nhiều nhất $t$ lựa chọn và đặt nhiều nhất $t$ câu hỏi, mỗi câu có nhiều nhất $t$ chữ cái. Cho $M$ là một máy có đồng xu cho $B$ với sai số nhiều nhất là $\frac13$.

Merlin gửi các lựa chọn $y$ của $N$. Arthur theo $N$ trên $x$ dọc theo đường này. Arthur tự trả lời mỗi câu hỏi đặt cho $B$: Arthur chạy $M$ tất cả $18 \, (1 + \lceil \log 3t \rceil)$ lần với các đồng xu mới và lấy kết quả của đa số. Theo @thm:hoeffding, với khoảng cách $\frac16$ tới $\frac12$, một câu trả lời sai với xác suất nhiều nhất là $e^{-\lceil \log 3t \rceil - 1} \leq \frac{1}{3t}$. Arthur chấp nhận nếu đường này chấp nhận.

Với $y$ cố định, xét lần chạy của $N$ dọc theo $y$ với các câu trả lời đúng của $B$. Các câu hỏi của lần chạy này là cố định. Nếu các câu trả lời của Arthur cho nhiều nhất $t$ câu hỏi này đều đúng, thì Arthur theo đúng lần chạy này. Vậy Arthur đi lệch khỏi lần chạy này với xác suất nhiều nhất là $\frac13$. Với $x \in A$, có một $y$ dẫn đến chấp nhận với lời sấm $B$, và Arthur chấp nhận $y$ đó với xác suất ít nhất là $\frac23$. Với $x \notin A$, không có $y$ nào như vậy, và Arthur chấp nhận mỗi $y$ với xác suất nhiều nhất là $\frac13$. Mọi đồng xu đều có thể được tung sau thông điệp của Merlin.
:::

::: solution exr:ipsp-perfect
Cho $A \in \mathrm{MA}$ với $p = p(n) \geq 1$ đồng xu. Lấy $120p$ phiếu cho cùng một $y$. Việc này cần $m = 120p^2$ đồng xu, và như trong @lem:ipsp-votes, sai số nhiều nhất là $e^{-2 \cdot 120p / 36} = e^{-20p/3}$. Ta khẳng định rằng
$$ e^{-20p/3} \leq \frac{1}{360 p^2} = \frac{1}{3m} . $$
Với $p = 1$, đây là $0.0012\ldots \leq 0.0027\ldots$. Từ $p$ đến $p + 1$, tích $360 p^2 e^{-20p/3}$ được nhân với một thừa số nhiều nhất là $4 e^{-20/3} < 1$.

Với $x$ và $y$ cho trước, gọi $S_y \subseteq \{0, 1\}^m$ là tập các từ gồm các kết quả tung làm cho $y$ được chấp nhận. Trong giao thức mới, Merlin gửi $y$ và các từ $u_1, \dots, u_m$ có độ dài $m$. Arthur chọn $r \in \{0, 1\}^m$ và chấp nhận nếu $r \oplus u_i \in S_y$ với một $i$ nào đó.

*Các từ thuộc tập.* Lấy $y$ tốt nhất. Một từ gồm các kết quả tung không thuộc $S_y$ với xác suất nhiều nhất là $\frac{1}{3m} < \frac1m$. Theo phép tính thứ nhất trong chứng minh của @thm:bppr-sigma-two, có $u_1, \dots, u_m$ sao cho với mỗi $r$ có một $i$ với $r \oplus u_i \in S_y$. Vậy Arthur chấp nhận với xác suất $1$.

*Các từ không thuộc tập.* Với mỗi $y$ và mọi $u_1, \dots, u_m$, mỗi từ $r \oplus u_i$ có phân phối đều và thuộc $S_y$ với xác suất nhiều nhất là $\frac{1}{3m}$. Cận hợp cho nhiều nhất là $m \cdot \frac{1}{3m} = \frac13$.

*Mức.* Bây giờ $x \in A$ khi và chỉ khi có $y, u_1, \dots, u_m$ sao cho Arthur chấp nhận với mọi $r$. Với các từ không thuộc tập, ít nhất hai phần ba số các $r$ là phản ví dụ. Phép kiểm tra mất thời gian đa thức. Sau khi mọi khối được đưa về cùng một độ dài, đây là dạng của $\Sigma_2^p$ trong @def:phie-hierarchy.
:::

::: solution exr:ipsp-no-toda
Mỗi tập trong $\mathrm{PH}$ thuộc $\Sigma_k^p$ với một $k \geq 1$ nào đó.

(a) Theo @thm:phie-sigma-sat, một phép quy dẫn đưa $x$ tới một công thức có lượng từ $\Phi$ với $k$ khối, đúng khi và chỉ khi $x \in A$. Phần lõi $\varphi$ của công thức này là một hội của các mệnh đề tuyển hoặc một tuyển của các số hạng. Bỏ các literal lặp lại, các mệnh đề tuyển luôn đúng, và các số hạng không bao giờ đúng. Nếu $\varphi$ là hội của $m$ mệnh đề tuyển, thì $\hat\varphi$ có bậc nhiều nhất là $m$ theo mỗi biến. Nếu $\varphi$ là tuyển của $m$ số hạng với các đa thức $t_1, \dots, t_m$, đặt $\hat\varphi = 1 - (1 - t_1) \cdots (1 - t_m)$, cũng có bậc nhiều nhất là $m$. Bộ kiểm chứng tính được $\hat\varphi$ tại một điểm. Với số nguyên tố của @thm:ipsp-shamir, giao thức của @lem:ipsp-shen chứng minh rằng $\Phi$ đúng. Chứng minh không hề dùng việc $k$ là một hằng số, nhưng một hằng số $k$ là tất cả những gì ta cần. Ở đây không xuất hiện máy nào chạy trong không gian đa thức, cũng không xuất hiện các cấu hình của máy như vậy.

(b) Dùng @thm:shrp-ph-parity với $a = 3$. Định lý này cho $B \in \mathrm{\oplus P}$ và một đa thức $r$. Theo @def:shrp-parity, có một hàm $f \in \mathrm{\#P}$ sao cho $z \in B$ khi và chỉ khi $f(z)$ là lẻ. Bộ kiểm chứng chọn ngẫu nhiên $w \in \{0, 1\}^{r(|x|)}$, gửi đi, và tính một 3-CNF $\varphi$ có đúng $f(\langle x, w \rangle)$ phép gán thỏa mãn (@thm:shrp-sharp-sat). Bên chứng minh gửi số này và chứng minh số này bằng giao thức của @thm:ipsp-sharp-sat, chạy hai lần liên tiếp. Bộ kiểm chứng chấp nhận nếu cả hai chứng minh được chấp nhận và số này là lẻ.

Từ $w$ là xấu, nghĩa là $x \in A \iff \langle x, w \rangle \in B$ không đúng, với xác suất nhiều nhất là $\frac18$. Với $x \in A$, bên chứng minh trung thực thành công với mỗi $w$ tốt, tức là với xác suất ít nhất là $\frac78$. Với $x \notin A$ và một $w$ tốt, số đúng là chẵn. Vậy bên chứng minh phải chứng minh một số sai, và việc này thành công với xác suất nhiều nhất là $\frac19$. Gộp lại, sai số nhiều nhất là $\frac18 + \frac19 < \frac13$.
:::

::: solution exr:ipsp-upper
*Phần 1.* Bên chứng minh trả lời bằng một phần tử $y \in S$ có $h(y) = h(r)$. Nếu $r$ là phần tử duy nhất như vậy, câu trả lời là đúng. Với $y \neq r$, phương trình $h(y) = h(r)$ nói rằng $a_i \cdot (y + r) = 0$ với mọi $i \leq k$. Từ $y + r$ có một chữ cái $1$, nên mỗi $a_i$ thỏa mãn phương trình này với xác suất $\frac12$, và gộp lại ta được $2^{-k}$. Ánh xạ $h$ độc lập với $r$. Theo cận hợp, xác suất để có một $y$ khác như vậy nhiều nhất là $\frac{|S| - 1}{2^k} < \frac{K}{4K} = \frac14$.

*Phần 2.* Cố định $h$. Câu trả lời của bên chứng minh là một hàm của $h$ và $z = h(r)$. Có nhiều nhất $2^k$ giá trị $z$, nên có nhiều nhất $2^k$ câu trả lời khác nhau. Bộ kiểm chứng chỉ chấp nhận nếu $r$ là một trong các câu trả lời đó. Vì $r$ có phân phối đều trong $S$ và độc lập với $h$, việc này có xác suất nhiều nhất là $\frac{2^k}{|S|}$, với mỗi $h$. Theo cách chọn $k$, ta có $2^k < 8K$. Với $|S| \geq 32K$, xác suất này nhỏ hơn $\frac{8K}{32K} = \frac14$. Vậy giao thức phân biệt được $|S| \leq K$ với $|S| \geq 32K$, với các sai số nhiều nhất là $\frac14$.

*Phần 3.* Bên chứng minh trả lời $r$ và luôn đúng, với mỗi $S$. Vậy ở đây bí mật là cần thiết cho chứng minh. Bộ kiểm chứng cũng không được lấy $r$ từ bên chứng minh.
:::

::: solution exr:ipsp-liar
(a) Bên chứng minh gian dối thắng $3889$ lần. Hàm kiểm thử `TestLiar` trong `examples/D14/interactive` lặp lại phép thử này.

(b) Giả sử khẳng định trước một vòng có bậc $d$ là sai. Khẳng định này trở thành đúng với xác suất nhiều nhất là $\frac{d}{101}$, như trong chứng minh của @thm:ipsp-sum-check. Vậy khẳng định vẫn sai sau cả ba vòng với xác suất ít nhất là $\frac{99}{101} \cdot \frac{100}{101} \cdot \frac{100}{101}$. Một bên chứng minh gian dối có thể đạt được các cận này. Trong mỗi vòng, bên này cộng vào đa thức đúng một bội của $e(X) = (X - z_1) \cdots (X - z_d)$ với các $z_i$ khác nhau và $e(0) + e(1) \neq 0$, với thừa số làm cho phép kiểm tra đạt. Với $d = 2$, lấy $z = 0$ và $2$, và với $d = 1$, lấy $z = 0$. Sau một khẳng định đúng, bên này trung thực. Vậy xác suất lớn nhất là
$$ 1 - \frac{99 \cdot 100 \cdot 100}{101^3} = \frac{40\,301}{1\,030\,301} = 0.0391\ldots . $$
Chương trình cho $0.0389$. Chương trình chọn ngẫu nhiên các nghiệm của mình, và đôi khi hai nghiệm bằng nhau.

(c) Ta cần $p \geq 4000$. Số $4000$ không phải là số nguyên tố, và $4001$ là số nguyên tố: số này không có ước nguyên tố nào từ $61$ trở xuống, và $67^2 > 4001$. Vậy $p = 4001$.
:::

::: solution exr:ipsp-lean
Hiệu $t - s$ khác không, vì hai đa thức bằng nhau có các tổng bằng nhau. Mỗi điểm mà tại đó hai đa thức trùng nhau là một nghiệm của $t - s$, và một đa thức khác không thì có số nghiệm không vượt quá bậc của đa thức đó.

```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

theorem one_round {F : Type*} [Field F] [Fintype F] [DecidableEq F] (s t : F[X]) (d : ℕ)
    (hs : s.natDegree ≤ d) (ht : t.natDegree ≤ d)
    (h : t.eval 0 + t.eval 1 ≠ s.eval 0 + s.eval 1) :
    (Finset.univ.filter fun r => t.eval r = s.eval r).card ≤ d := by
  have hne : t - s ≠ 0 := fun h0 => h (by rw [sub_eq_zero.1 h0])
  calc (Finset.univ.filter fun r => t.eval r = s.eval r).card
      ≤ (t - s).roots.toFinset.card := Finset.card_le_card fun r hr => by
        simpa [hne, sub_eq_zero] using hr
    _ ≤ (t - s).roots.card := Multiset.toFinset_card_le _
    _ ≤ (t - s).natDegree := card_roots' _
    _ ≤ d := (natDegree_sub_le t s).trans (max_le ht hs)
```
:::
