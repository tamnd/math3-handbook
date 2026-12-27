---
title: "Một khoảng cách là một cận dưới"
source: content/D14-computational-complexity/12-hardness-of-approximation/03-inap-gaps.md
source_hash: "afd3ac0f"
translator: agent
reviewed_by: ""
---

## Khoảng cách đầu tiên

Một thể hiện của [[max-three-sat|**MAX-3SAT**]] là một danh sách gồm $m \geq 1$ mệnh đề tuyển, trong đó các mệnh đề tuyển có thể lặp lại. Mỗi mệnh đề tuyển có một, hai hoặc ba literal trên các biến khác nhau. Một nghiệm là một phép gán, và giá trị của phép gán là số mệnh đề tuyển được thỏa mãn.

::: theorem thm:inap-max-three-sat (MAX-3SAT không có sơ đồ) {lean="none: dựa trên định lý PCP, chưa có trong Mathlib"}
Cho $\varepsilon_0$ là một số hữu tỉ dương không vượt quá hằng số $\varepsilon$ của @cor:pcpg-max-three-sat. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào cho MAX-3SAT có tỉ số là một hằng số $\rho > 1 - \varepsilon_0$. Điều này cũng đúng nếu ta chỉ xét các thể hiện mà mỗi mệnh đề tuyển có đúng ba literal. Vậy MAX-3SAT không có sơ đồ xấp xỉ thời gian đa thức.
:::

::: proof
Giả sử $A$ là một thuật toán như vậy, cho $B \in \mathrm{NP}$, và gọi $x \mapsto \varphi_x$ là hàm của hệ quả đó ứng với $B$. Gọi $m$ là số mệnh đề tuyển của $\varphi_x$. Chạy $A$ trên $\varphi_x$, và trả lời “có” nếu phép gán tìm được thỏa mãn nhiều hơn $(1 - \varepsilon_0) m$ mệnh đề tuyển. Với $x \in B$, giá trị tối ưu là $m$, nên $A$ thỏa mãn ít nhất $\rho m > (1 - \varepsilon_0) m$ mệnh đề tuyển. Với $x \notin B$, không phép gán nào thỏa mãn nhiều hơn $(1 - \varepsilon_0) m$ mệnh đề tuyển. Vậy $B \in \mathrm{P}$. Một sơ đồ cho ta tỉ số $1 - \varepsilon_0/2$ khi lấy sai số cố định $\varepsilon_0/2$.
:::

Hằng số này rất nhỏ: $\varepsilon_0 < 10^{-7}$. Một phép gán ngẫu nhiên thỏa mãn trung bình tỉ lệ $\frac78$ các mệnh đề tuyển có ba literal (@exr:inap-random-assignment). Mục 12.7 phát biểu một định lý lấp kín khoảng trống rộng này.

::: example ex:inap-eight-clauses (Bảy trong tám)
Lấy ba biến $x, y, z$ và tất cả tám mệnh đề tuyển có ba literal trên các biến này, từ $x \vee y \vee z$ tới $\bar x \vee \bar y \vee \bar z$. Mỗi phép gán vi phạm đúng một mệnh đề tuyển: đó là mệnh đề tuyển mà cả ba literal đều sai. Vậy giá trị tối ưu là $7$ trên $8$, và mọi phép gán đều đạt giá trị này.
:::

## Các phép quy dẫn giữ được khoảng cách

::: definition def:inap-gap-reduction (Phép quy dẫn bảo toàn khoảng cách) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Cho $P$ là một bài toán tối ưu NP, và cho $c(x)$ và $s(x)$ là các số tính được từ thể hiện $x$ trong thời gian đa thức. Bài toán khoảng cách $\mathrm{Gap}_{c, s}(P)$ có các thể hiện “có” và các thể hiện “không” sau đây.

- Nếu $P$ là một bài toán cực đại hóa và $s \leq c$: “có” nếu $\mathrm{opt}(x) \geq c(x)$, và “không” nếu $\mathrm{opt}(x) < s(x)$.
- Nếu $P$ là một bài toán cực tiểu hóa và $s \geq c$: “có” nếu $\mathrm{opt}(x) \leq c(x)$, và “không” nếu $\mathrm{opt}(x) > s(x)$.

Một [[gap-preserving-reduction|**phép quy dẫn bảo toàn khoảng cách**]] từ một bài toán khoảng cách về một bài toán khoảng cách khác là một hàm $f$, tính được trong thời gian đa thức, đưa các thể hiện “có” tới các thể hiện “có” và các thể hiện “không” tới các thể hiện “không”.
:::

Một bài toán khoảng cách là một bài toán có hứa hẹn, và @def:pcpg-csp nói $\mathrm{NP}$-khó nghĩa là gì đối với một bài toán như vậy. Câu “việc phân biệt hai nhóm là $\mathrm{NP}$-khó” cũng có nghĩa như thế. Câu “việc xấp xỉ $P$ với tỉ số $\rho$ là $\mathrm{NP}$-khó” có nghĩa là một bài toán $\mathrm{Gap}_{c, s}(P)$ nào đó là $\mathrm{NP}$-khó, với $s \leq \rho c$ đối với một bài toán cực đại hóa và $s \geq \rho c$ đối với một bài toán cực tiểu hóa. Đối với một bài toán cực đại hóa, thừa số $F$ là tỉ số $1/F$.

Một phép quy dẫn bảo toàn khoảng cách không bảo đảm gì cho các thể hiện nằm giữa hai nhóm. Phép quy dẫn có thể thay đổi thương $s/c$, và có thể biến một bài toán cực đại hóa thành một bài toán cực tiểu hóa, như trong @fig:inap-gap. Nếu bài toán khoảng cách thứ nhất là $\mathrm{NP}$-khó, thì bài toán thứ hai cũng vậy.

::: figure fig:inap-gap {fig=d14-inap-gap width=1}
Từ một ngôn ngữ tới một khoảng cách cho MAX-3SAT, rồi từ đó tới tập độc lập và tới phủ đỉnh. Phần trống giữa hai nhóm vẫn còn. Đối với phủ đỉnh, các thể hiện “có” có các giá trị nhỏ.
:::

::: lemma lem:inap-gap (Một khoảng cách loại trừ một tỉ số) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Giả sử $\mathrm{Gap}_{c, s}(P)$ là $\mathrm{NP}$-khó, và $\mathrm{P} \neq \mathrm{NP}$. Khi đó $P$ không có thuật toán xấp xỉ nào với một tỉ số $\rho(x)$ sao cho $s(x) \leq \rho(x) c(x)$ với mọi $x$ nếu $P$ là một bài toán cực đại hóa, và $s(x) \geq \rho(x) c(x)$ với mọi $x$ nếu $P$ là một bài toán cực tiểu hóa.
:::

::: proof
Cho $P$ là một bài toán cực đại hóa, và giả sử $A$ là một thuật toán như vậy. Trên một thể hiện “có”, thuật toán tìm được một giá trị ít nhất là $\rho(x) c(x) \geq s(x)$. Trên một thể hiện “không”, mọi giá trị đều nhỏ hơn $s(x)$. Vậy ta so sánh giá trị tìm được với $s(x)$ và quyết định bài toán khoảng cách trong thời gian đa thức. Đối với cực tiểu hóa, hãy đảo chiều các bất đẳng thức.
:::

Để so sánh mọi sai số cùng một lúc, ta cần một dạng phép quy dẫn mạnh hơn. Dạng này còn chuyển mỗi nghiệm ngược trở lại.

::: definition def:inap-apx-hard (Phép L-quy dẫn, APX-khó) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Cho $P$ và $Q$ là các bài toán tối ưu NP. Một *phép L-quy dẫn* từ $P$ về $Q$ gồm hai hàm $f$, $g$ tính được trong thời gian đa thức và hai hằng số $\alpha, \beta > 0$. Với mỗi thể hiện $x$ của $P$, giá trị $f(x)$ là một thể hiện của $Q$. Với mỗi nghiệm chấp nhận được $y$ của $f(x)$, hai điều kiện sau đây đúng.

1. ta có $\mathrm{opt}_Q(f(x)) \leq \alpha \cdot \mathrm{opt}_P(x)$,
2. giá trị $g(x, y)$ là một nghiệm chấp nhận được của $x$, và $\bigl| c_P(x, g(x, y)) - \mathrm{opt}_P(x) \bigr| \leq \beta \cdot \bigl| c_Q(f(x), y) - \mathrm{opt}_Q(f(x)) \bigr|$.

Ta gọi $Q$ là [[apx-hard|**APX-khó**]] nếu có một phép L-quy dẫn từ MAX-3SAT về $Q$.
:::

Các sách khác định nghĩa APX-khó bằng những loại phép quy dẫn khác. Trong sách này, đó luôn là phép L-quy dẫn [@papadimitriouyannakakis1991]. Có thể hợp thành các phép L-quy dẫn: khi đó các hằng số được nhân với nhau (@exr:inap-compose).

::: lemma lem:inap-l-reduction (Các phép L-quy dẫn chuyển tỉ số ngược trở lại) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Cho $(f, g, \alpha, \beta)$ là một phép L-quy dẫn từ $P$ về $Q$. Giả sử $Q$ có một thuật toán xấp xỉ với tỉ số $1 + \varepsilon$ nếu $Q$ là một bài toán cực tiểu hóa, hoặc $1 - \varepsilon$ nếu $Q$ là một bài toán cực đại hóa. Khi đó $P$ có một thuật toán xấp xỉ với tỉ số $1 + \alpha\beta\varepsilon$ hoặc $1 - \alpha\beta\varepsilon$, nếu $\alpha\beta\varepsilon < 1$. Vậy nếu $\mathrm{P} \neq \mathrm{NP}$, thì một bài toán APX-khó không có thuật toán nào với sai số $\varepsilon < \varepsilon_0/(\alpha\beta)$, và không có sơ đồ.
:::

::: proof
Gọi $y$ là nghiệm của $f(x)$ mà thuật toán tìm được. Độ lệch của nghiệm này so với giá trị tối ưu nhiều nhất là $\varepsilon\, \mathrm{opt}_Q(f(x)) \leq \alpha\varepsilon\, \mathrm{opt}_P(x)$. Vậy độ lệch của $g(x, y)$ so với giá trị tối ưu của $x$ nhiều nhất là $\alpha\beta\varepsilon\, \mathrm{opt}_P(x)$. Với $P =$ MAX-3SAT và $\alpha\beta\varepsilon < \varepsilon_0$, điều này mâu thuẫn với @thm:inap-max-three-sat.
:::

## Bốn bài toán không có sơ đồ

::: theorem thm:inap-apx-hard (Bốn bài toán APX-khó) {lean="none: thư viện này không có các bài toán tối ưu với cận thời gian"}
Các bài toán sau đây là APX-khó.

1. MAX-3SAT cho các công thức mà mỗi biến có mặt trong nhiều nhất $193$ mệnh đề tuyển.
2. Tìm [[independent-set|tập độc lập]] lớn nhất trong các đồ thị mà mỗi bậc nhiều nhất là $194$.
3. Tìm [[vertex-cover|phủ đỉnh]] nhỏ nhất trong các đồ thị mà mỗi bậc nhiều nhất là $194$.
4. MAX-CUT trong các đồ thị không có khuyên và cạnh song song.
:::

::: proof
*Kế hoạch.* Ta dựng bốn phép L-quy dẫn. Trước hết ta thay mỗi biến bằng nhiều bản sao và buộc các bản sao với nhau bằng một đồ thị giãn nở. Sau đó ta dùng đồ thị của các literal. Một phủ đỉnh là phần bù của một tập độc lập. Cuối cùng ta viết “$|S|$ trừ đi số cạnh bên trong $S$” thành kích thước của một lát cắt. Các bước 2 đến 4 bắt đầu từ bài toán của một bước trước. Có thể hợp thành các phép L-quy dẫn (@exr:inap-compose), nên mỗi bài toán trong bốn bài toán nhận được một phép L-quy dẫn từ MAX-3SAT.

*Bước 1, ít lần xuất hiện.* Giả sử $\varphi$ có $m$ mệnh đề tuyển. Một phép gán và phép gán đối của nó cùng nhau thỏa mãn mỗi mệnh đề tuyển ít nhất một lần, nên $\mathrm{opt}(\varphi) \geq m/2$. Giả sử biến $x$ có mặt trong $k \geq 1$ mệnh đề tuyển. Thay biến này bằng $k$ bản sao, mỗi bản sao cho một mệnh đề tuyển trong số đó. Lấy đồ thị giãn nở $32$-chính quy $H_k$ của @cor:bppr-expander-every-size trên các bản sao. Với mỗi cạnh $x_i x_j$ của $H_k$ không phải là khuyên, viết ba lần hai mệnh đề tuyển
$$
\bar x_i \vee x_j, \qquad x_i \vee \bar x_j .
$$
Cả hai được thỏa mãn nếu $x_i = x_j$, và đúng một mệnh đề tuyển bị vi phạm nếu $x_i \neq x_j$. Công thức mới $\varphi'$ có $m$ mệnh đề tuyển cũ, bây giờ viết với các bản sao, và $E'$ mệnh đề tuyển mới. Một bản sao có mặt trong một mệnh đề tuyển cũ và trong nhiều nhất $3 \cdot 2 \cdot 32 = 192$ mệnh đề tuyển mới. Đồ thị $H_k$ có nhiều nhất $16k$ cạnh, và tổng của các số $k$ nhiều nhất là $3m$, nên $E' \leq 6 \cdot 16 \cdot 3m = 288m$.

Cho $y$ là một phép gán của $\varphi'$. Gán cho mọi bản sao của $x$ giá trị mà đa số các bản sao có, và gán một trong hai giá trị nếu hai số lượng bằng nhau. Gọi $S$ là tập các bản sao bị thay đổi, và giả sử $S \neq \emptyset$. Khi đó $|S| \leq k/2$. Theo @cor:bppr-edge-expansion với $\lambda(H_k) \leq 24 + 5\sqrt2$, có ít nhất
$$
\frac{32 - 24 - 5\sqrt2}{2}\, |S| > 0.46\, |S|
$$
cạnh đi ra khỏi $S$. Mỗi cạnh này trước đó có ba mệnh đề tuyển bị vi phạm, nên có hơn $|S|$ mệnh đề tuyển mới trở thành được thỏa mãn, và không có mệnh đề tuyển mới nào trở thành bị vi phạm. Có nhiều nhất $|S|$ mệnh đề tuyển cũ trở thành bị vi phạm. Vậy giá trị không giảm. Cuối cùng, mọi bản sao của cùng một biến đều có giá trị bằng nhau, và các giá trị chung này là một phép gán $g(y)$ của $\varphi$ với
$$
c(g(y)) + E' \geq c'(y) .
$$
Lấy $y$ là một phép gán tốt nhất, ta được $\mathrm{opt}(\varphi') \leq \mathrm{opt}(\varphi) + E'$. Đẳng thức xảy ra, vì có thể chép một phép gán của $\varphi$ sang các bản sao. Vậy $\mathrm{opt}(\varphi) - c(g(y)) \leq \mathrm{opt}(\varphi') - c'(y)$, và $\beta = 1$. Hơn nữa $\mathrm{opt}(\varphi') \leq 289m \leq 578\, \mathrm{opt}(\varphi)$, nên $\alpha = 578$.

*Bước 2, tập độc lập.* Cho $\varphi$ là một công thức như trong phần 1 với $m$ mệnh đề tuyển. Đồ thị $G_\varphi$ có một đỉnh cho mỗi cặp gồm một mệnh đề tuyển và một literal trong mệnh đề tuyển đó. Hai đỉnh được nối với nhau nếu chúng thuộc cùng một mệnh đề tuyển, hoặc nếu các literal của chúng là $x$ và $\bar x$ với một biến $x$ nào đó. Một đỉnh có nhiều nhất $2$ đỉnh kề trong mệnh đề tuyển của mình và nhiều nhất $192$ đỉnh kề khác.

Cho $S$ là một tập độc lập. Tập này không chứa hai literal đối nhau, nên có một phép gán làm cho mọi literal của tập đều đúng. Tập này có nhiều nhất một đỉnh trong mỗi mệnh đề tuyển, nên phép gán đó thỏa mãn ít nhất $|S|$ mệnh đề tuyển. Ngược lại, từ một phép gán có giá trị $k$, chọn một literal đúng trong mỗi mệnh đề tuyển được thỏa mãn. Ta được một tập độc lập có $k$ đỉnh. Vậy các giá trị tối ưu bằng nhau, và $\alpha = \beta = 1$.

*Bước 3, phủ đỉnh.* Dùng lại đồ thị $G_\varphi$ với tập đỉnh $V$. Theo @prop:npc-cover-independent, một tập $C$ là một phủ đỉnh khi và chỉ khi $V \setminus C$ là tập độc lập. Gọi $a$ là kích thước của một tập độc lập lớn nhất. Khi đó phủ đỉnh nhỏ nhất có $|V| - a$ đỉnh, và
$$
|C| - (|V| - a) = a - |V \setminus C| ,
$$
nên $\beta = 1$ theo bước 2. Ta có $|V| \leq 3m \leq 6\, \mathrm{opt}(\varphi)$ và $a = \mathrm{opt}(\varphi)$. Vậy $|V| - a \leq 5\, \mathrm{opt}(\varphi)$, và $\alpha = 5$.

*Bước 4, MAX-CUT.* Cho $G = (V, E)$ là một đồ thị như trong phần 2. Các đồ thị của bước 2 có $V \neq \emptyset$, vì $m \geq 1$. Gọi $a$ là kích thước của một tập độc lập lớn nhất, và đặt $d = 194$. Ký hiệu $d_u$ là bậc của $u$. Dựng một đồ thị $H$ từ $G$ với hai đỉnh mới $s$, $s'$.

- Nếu $d_u < 2$, thêm $2 - d_u$ cạnh $us$. Nếu $d_u > 2$, thêm $d_u - 2$ cạnh $us'$. Gọi $D$ là số tất cả các cạnh $us'$ này.
- Thêm $D$ cạnh $ss'$.

Lấy một lát cắt trong đó $s$ và $s'$ ở hai phía khác nhau, và gọi $S \subseteq V$ là tập các đỉnh cũ ở phía đối diện với $s$. Gọi $e(S)$ là số cạnh của $G$ bên trong $S$. Số cạnh của $G$ thuộc lát cắt là $\sum_{u \in S} d_u - 2e(S)$. Các cạnh $us$ bị cắt khi $u \in S$, và các cạnh $us'$ bị cắt khi $u \notin S$. Vậy lát cắt có
$$
D + \sum_{u \in S} (2 - d_u) + D + \sum_{u \in S} d_u - 2e(S) = 2D + 2\bigl(|S| - e(S)\bigr)
$$ {#eq:inap-cut-independent}
cạnh. Nếu $s$ và $s'$ ở cùng một phía, hãy chuyển $s'$ sang phía kia. Việc này làm mất nhiều nhất $D$ cạnh và được thêm $D$ cạnh, nên ta luôn có thể giả sử rằng hai đỉnh này ở hai phía khác nhau. Bỏ đi một đầu mút của mỗi cạnh bên trong $S$. Khi đó còn lại một tập độc lập có ít nhất $|S| - e(S)$ đỉnh. Vậy lát cắt lớn nhất của $H$ có $2D + 2a$ cạnh, và một lát cắt ít hơn $r$ cạnh cho ta một tập độc lập có ít nhất $a - r/2$ đỉnh.

Đồ thị $H$ có các cạnh song song. Thay mỗi cạnh $uv$ của $H$ bằng một đường đi $u, p, q, v$ với hai đỉnh mới. Ta được một đồ thị $H'$ không có cạnh song song. Nếu $u$ và $v$ ở hai phía khác nhau, thì nhiều nhất $3$ trong ba cạnh bị cắt, và có thể đạt được số này. Nếu $u$ và $v$ ở cùng một phía, thì nhiều nhất $2$ cạnh bị cắt, và cũng có thể đạt được số này. Vậy lát cắt lớn nhất của $H'$ lớn hơn lát cắt lớn nhất của $H$ là $2|E_H|$ cạnh. Một lát cắt của $H'$ kém giá trị tối ưu $r$ cạnh cho ta một lát cắt của $H$ kém giá trị tối ưu nhiều nhất $r$ cạnh. Kết hợp lại, ta được $\beta = \frac12$.

Còn phải so sánh các giá trị tối ưu. Có nhiều nhất $d|V|/2$ cạnh của $G$, nhiều nhất $d|V|$ cạnh nối $V$ với $s$ hoặc $s'$, và $D \leq d|V|$. Vậy $\mathrm{opt}(H') \leq 3|E_H| \leq \frac{15d}{2} |V|$. Lần lượt đưa từng đỉnh vào một tập, và mỗi lần bỏ đi các đỉnh kề. Ta được một tập độc lập có ít nhất $|V|/(d + 1)$ đỉnh. Vậy $\mathrm{opt}(H') \leq \frac{15d(d + 1)}{2}\, a$. Hằng số $\alpha = \frac{15d(d+1)}{2}$ lớn, nhưng là một hằng số.

*Các giá trị chính xác.* Giả sử $\varphi$ có $m$ mệnh đề tuyển, và lần lượt áp dụng các bước 1, 2 và 4. Khi đó lát cắt lớn nhất của $H'$ có $2D + 2(\mathrm{opt}(\varphi) + E') + 2|E_H|$ cạnh. Vậy $\varphi$ thỏa được khi và chỉ khi $H'$ có một lát cắt với $2D + 2(m + E') + 2|E_H|$ cạnh. Do đó dạng quyết định của MAX-CUT là $\mathrm{NP}$-đầy đủ.
:::

Với @ex:inap-eight-clauses, đồ thị $G_\varphi$ có $24$ đỉnh, và mỗi đỉnh có $2 + 4 = 6$ đỉnh kề. Các tập độc lập lớn nhất của đồ thị này có $7$ đỉnh, và các phủ đỉnh nhỏ nhất có $17$ đỉnh.

::: pitfall pit:inap-complement (Phần bù cần một giá trị tối ưu lớn)
Một phủ đỉnh là phần bù của một tập độc lập, nhưng nói chung điều này không chuyển được các tỉ số. Trong đồ thị đầy đủ có $n$ đỉnh, phủ đỉnh nhỏ nhất có $n - 1$ đỉnh, và cả $n$ đỉnh là một phủ gần như nhỏ bằng phủ đó. Phần bù của phủ này là tập độc lập rỗng, một tập vô dụng. Phép L-quy dẫn dùng được vì tập độc lập lớn nhất chiếm một tỉ lệ cố định của tất cả các đỉnh. Trong bước 3, điều này suy ra từ $\mathrm{opt}(\varphi) \geq m/2$ và $|V| \leq 3m$: có một tập độc lập chứa ít nhất một phần sáu số đỉnh.
:::

::: check chk:inap-gaps
1. Một họ đồ thị có các thể hiện “có” với một phủ đỉnh gồm nhiều nhất $\frac23 n$ đỉnh, còn trong các thể hiện “không”, mỗi phủ đỉnh có nhiều hơn $\frac34 n$ đỉnh. @lem:inap-gap loại trừ những tỉ số nào, nếu bài toán khoảng cách này là $\mathrm{NP}$-khó?
2. Trong bước 1, chứng minh dùng ở đâu việc mỗi cặp mệnh đề tuyển được viết ba lần?
3. Tính @eq:inap-cut-independent cho tam giác với $S = \{u\}$ và với $S = \{u, v\}$.
:::
