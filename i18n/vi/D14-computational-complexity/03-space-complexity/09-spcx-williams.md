---
title: "Thời gian so với không gian"
source: content/D14-computational-complexity/03-space-complexity/09-spcx-williams.md
source_hash: "1c978dc2"
translator: agent
reviewed_by: ""
---

Trong $T$ bước, một máy có $k$ băng làm việc tới không quá $k(T + 1)$ ô. Vậy $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(T)$. Vào năm 1977, người ta đã tìm ra sự tiết kiệm đầu tiên.

::: theorem thm:spcx-hpv (Hopcroft, Paul và Valiant, chỉ phát biểu) {lean="none: Mathlib chưa có các lớp không gian"}
Nếu $T(n) \geq n$ là một hàm dựng được theo không gian thì $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(T / \log T)$ [@hopcroftpaulvaliant1977].
:::

Vào năm 2025, R. Williams chỉ ra rằng có thể đạt tới căn bậc hai, sai khác một thừa số lôgarit.

::: theorem thm:spcx-williams (Williams) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $T(n) \geq n$, và giả sử $\operatorname{bin}(T(n))$ tính được từ mỗi đầu vào có độ dài $n$ trong không gian $O(\sqrt{T(n) \log T(n)})$. Khi đó
$$ \mathrm{DTIME}(T) \subseteq \mathrm{SPACE}\bigl( \sqrt{T \log T} \bigr) . $$
:::

Chứng minh lấy từ [@williams2025]. Ta cắt thời gian thành các khoảng và cắt các băng thành các khối. Những gì xảy ra trong một khoảng chỉ phụ thuộc vào vài khoảng trước đó. Vậy tính toán là một cây, và @thm:spcx-cook-mertz tính giá trị của cây này.

## Khoảng thời gian và khối

Giả sử $M$ quyết định $A$ trong không quá $t = c \, T(n)$ bước, với một hằng số $c \geq 1$, và có $k \geq 1$ băng làm việc. Sau khi $M$ dừng, ta quy ước rằng cấu hình của $M$ giữ nguyên. Cho $b$ là một số nguyên dương sẽ được chọn sau. Ta cắt thời gian thành $B = \lceil t / b \rceil$ *khoảng*, mỗi khoảng $b$ bước. Ta cắt mỗi băng làm việc thành các *khối*, mỗi khối $b$ ô: khối $q$ gồm các ô $qb, qb + 1, \dots, qb + b - 1$, và mọi đầu đọc xuất phát ở ô $0$. Băng đầu vào không bị cắt.

Một đầu đọc có thể vượt qua ranh giới của một khối tại bất kỳ thời điểm nào, kể cả ở giữa một khoảng. Nhưng trong $b$ bước, đầu đọc di chuyển không quá $b$ ô. Giả sử đầu đọc của băng $j$ ở trong khối $q_j(i)$ lúc bắt đầu khoảng $i$. Khi đó trong suốt cả khoảng, đầu đọc ở trong một trong ba khối $q_j(i) - 1$, $q_j(i)$, $q_j(i) + 1$, như trong @fig:spcx-blocks. Lúc kết thúc khoảng, khối của đầu đọc là $q_j(i + 1) = q_j(i) + g_j(i)$ với $g_j(i) \in \{-1, 0, 1\}$.

::: figure fig:spcx-blocks {fig=d14-spcx-blocks width=0.95}
Đường đi của một đầu đọc trên một băng được cắt thành các khối gồm $b = 4$ ô. Thời gian đi từ trên xuống dưới, với bảy khoảng, mỗi khoảng $4$ bước. Một chấm đánh dấu lúc bắt đầu một khoảng. Trong suốt khoảng đó, đầu đọc không bao giờ rời khỏi ba khối được tô màu.
:::

Gọi *bản ghi* của khoảng $i$ là các dữ liệu sau đây lúc *kết thúc* khoảng $i$:

- trạng thái của $M$ và vị trí của mọi đầu đọc, kể cả đầu đọc trên băng đầu vào;
- với mỗi băng làm việc $j$, nội dung của ba khối $q_j(i) - 1$, $q_j(i)$, $q_j(i) + 1$.

Một vị trí là một số nguyên có giá trị tuyệt đối không vượt quá $t + n + 1$, nên bản ghi là một từ có độ dài $O(b + \log t)$.

Ta cần những dữ liệu nào để tính bản ghi của khoảng $i$? Trước hết là trạng thái và các vị trí lúc bắt đầu khoảng này. Chúng nằm trong bản ghi của $i - 1$. Tiếp theo là nội dung của ba khối của mỗi băng $j$ lúc bắt đầu khoảng này. Lấy một trong ba khối đó, khối $r = q_j(i) + e$ với $e \in \{-1, 0, 1\}$. Gọi $i' < i$ là khoảng cuối cùng trước $i$ có $|q_j(i') - r| \leq 1$. Sau $i'$ và trước $i$, đầu đọc không bao giờ ở trong khối $r$. Vậy nội dung của khối này nằm trong bản ghi của $i'$. Nếu không có $i'$ như vậy thì chưa có đầu đọc nào từng tới khối $r$, và mọi ô của khối này là ô trống. Cuối cùng, ta cần các chữ cái của đầu vào, và máy đọc các chữ cái này trên băng đầu vào của chính nó. Với tất cả những dữ liệu này, máy mô phỏng $b$ bước của $M$ và viết bản ghi mới.

Vậy bản ghi của $i$ là một hàm của không quá $3k + 1$ bản ghi trước đó. Khoảng $1$ không cần bản ghi nào khác.

::: example ex:spcx-blocks (Bảy khoảng)
Trong @fig:spcx-blocks, đầu đọc bắt đầu các khoảng $1, \dots, 7$ ở các khối $0, 0, 1, 2, 2, 1, 0$. Khoảng $7$ cần trạng thái từ $6$, các khối $0$ và $1$ từ $6$, và khối $-1$. Khoảng cuối cùng trước đó có khối $-1$ trong ba khối của mình là khoảng $2$. Vậy các con của $7$ là $6$ và $2$. Các con của $6$ là $5$ và $3$. Khoảng $4$ cần khối $3$, nhưng đầu đọc chưa từng tới khối này, nên khối này trống, và con duy nhất của $4$ là $3$. @fig:spcx-tree cho thấy cây này.
:::

::: figure fig:spcx-tree {fig=d14-spcx-tree width=0.85}
Cây của bảy khoảng trong @fig:spcx-blocks. Ở mỗi cạnh có ghi những gì mà đỉnh cha lấy từ đỉnh con: trạng thái cùng với các vị trí, hoặc số hiệu của các khối. Cùng một khoảng xuất hiện ở nhiều đỉnh, và bản ghi của khoảng đó được tính lại mỗi lần.
:::

## Chứng minh

::: proof (của @thm:spcx-williams)
*Cây.* Gốc là khoảng $B$. Các con của một đỉnh ứng với khoảng $i \geq 2$ là khoảng $i - 1$ và các khoảng $i'$ nói ở trên, một khoảng cho mỗi băng $j$ và mỗi $e$, nếu khoảng đó tồn tại. Những khoảng trùng nhau chỉ được lấy một lần. Một đỉnh ứng với khoảng $1$ là một lá. Dọc theo một cạnh, số thứ tự của khoảng giảm đi, nên chiều cao không vượt quá $B - 1$. Mỗi đỉnh có không quá $d = 3k + 1$ con, và mỗi giá trị là một bản ghi.

*Các độ dời chưa biết.* Để tìm các con, máy cần các số $q_j(i)$, nhưng máy không biết các số này trước khi tính toán. Tất cả các số này được suy ra từ bảng $G$ của các độ dời $g_j(i) \in \{-1, 0, 1\}$ với $1 \leq j \leq k$ và $1 \leq i < B$, vì $q_j(1) = 0$. Một bảng có $k(B - 1)$ phần tử, tức là $O(B)$ bit. Máy thử tất cả $3^{k(B-1)}$ bảng trong một vòng lặp, lần lượt từng bảng một trong cùng những ô đó. Máy không đoán, nên máy là tất định.

*Một bảng sai tự lộ ra.* Với một bảng $G$, ta định nghĩa cây bằng các số $q_j(i)$ mà $G$ cho. Ta thêm một giá trị đặc biệt $\bot$. Hàm $f_u$ của một đỉnh ứng với khoảng $i$ làm như sau:

- nếu giá trị của một con là $\bot$ hoặc không phải là một bản ghi có dạng đúng, thì giá trị là $\bot$;
- nếu có một $j$ mà đầu đọc của băng $j$ không ở trong khối $q_j(i)$ trong bản ghi của $i - 1$, thì giá trị là $\bot$;
- trong các trường hợp còn lại, hàm mô phỏng $b$ bước, từ trạng thái và các vị trí trong bản ghi của $i - 1$ và từ nội dung của các khối như ở trên;
- nếu $i < B$ và nếu có một $j$ mà lúc kết thúc, đầu đọc của băng $j$ không ở trong khối $q_j(i) + g_j(i)$, thì giá trị là $\bot$;
- trong trường hợp còn lại, giá trị là bản ghi mới.

Trong $b$ bước, không có đầu đọc nào rời khỏi ba khối của mình, nên $f_u$ được xác định với mọi từ, như @thm:spcx-cook-mertz đòi hỏi.

Một lá làm như vậy từ cấu hình đầu. Nếu $G$ là bảng của các độ dời thật thì bằng quy nạp theo $i$, mọi giá trị đều là các bản ghi đúng. Nếu $G$ không phải là bảng này, gọi $i$ là khoảng đầu tiên có một phần tử $g_j(i)$ sai. Cho đến khoảng này, các số $q_j$ là các số đúng, nên các bản ghi trước $i$ là đúng, và giá trị cho $i$ là $\bot$. Khoảng $i$ là một con của $i + 1$, khoảng $i + 1$ là một con của $i + 2$, và cứ thế tiếp tục. Vậy gốc có giá trị $\bot$.

Vậy có đúng một bảng cho ở gốc một giá trị khác $\bot$. Trạng thái trong giá trị này là trạng thái của $M$ sau $Bb \geq t$ bước, và máy đưa ra cùng câu trả lời như $M$.

*Không gian.* Theo @thm:spcx-cook-mertz, ta cần một máy $F$ cho các dữ liệu của cây. Bảng $G$ và các số $b$, $B$ nằm trên một băng riêng. Từ tên của một đỉnh, $F$ đi từ gốc xuống với một bộ đếm cho khoảng hiện tại. Ở mỗi đỉnh trên đường đi, $F$ tìm đỉnh con từ $G$ nhờ các bộ đếm cho các tổng và cho các khoảng, trong $O(\log t)$ ô. Để tính $f_u$, máy $F$ giữ $3k$ khối và mô phỏng $b$ bước, trong không gian $O(b + \log t)$. Vậy $\sigma = O(b + B + \log t)$. Các giá trị có độ dài $O(b + \log t)$, số $d$ là một hằng số, và $h \leq B$. Nếu $b \geq \log t$ thì toàn bộ không gian là
$$ O(b + B \log b + \sigma) = O\Bigl( b + \Bigl( \frac tb + 1 \Bigr) \log b \Bigr) . $$ {#eq:spcx-balance}

*Cách chọn $b$.* Gọi $b$ là số nguyên dương nhỏ nhất với $b^2 \geq t \, \ell(t)$. Vì $t \geq \ell(t)$, ta có $b \geq \ell(t) \geq \log t$. Ngoài ra $b \leq \sqrt{t \, \ell(t)} + 1$ và $t / b \leq \sqrt{t / \ell(t)}$, và $\log b = O(\log t)$. Vậy cả hai số hạng đều là $O(\sqrt{t \log t}) = O(\sqrt{T \log T})$, vì $t = c \, T(n)$. Theo giả thiết, máy tính $\operatorname{bin}(T(n))$ trong không gian cho phép, sau đó tính $t$, $b$ và $B$ với các số có $O(\log t)$ chữ số. Vị trí của đầu đọc trên băng đầu vào cần $\ell(n + 1) = O(\log t)$ ô, vì $T(n) \geq n$.
:::

Với $T = 10^{12}$ bước, $\sqrt{T \log T}$ vào khoảng $6.3 \cdot 10^6$. Vậy, sai khác một thừa số hằng, vài triệu ô là đủ.

Ta có thể bỏ giả thiết về $T$. Máy thử $t = 1, 2, 4, 8, \dots$, và mỗi lần xem trạng thái ở gốc có phải là một trạng thái mà ở đó $M$ dừng hay không. Giá trị $t$ cuối cùng nhỏ hơn $2c \, T(n)$.

## Hệ quả

::: corollary cor:spcx-williams-lower (Không gian tuyến tính cần thời gian gần như bậc hai) {lean="none: Mathlib chưa có các lớp không gian"}
Có một tập $A \in \mathrm{SPACE}(n)$ không thuộc $\mathrm{DTIME}(n^{2 - \varepsilon})$ với bất kỳ $\varepsilon > 0$ nào.
:::

::: proof
Đặt $f(n) = \lceil n / \ell(n) \rceil$, với $1$ thay cho $0$. Khi đó $f(n) = o(n)$. Hàm $n$ là dựng được theo không gian, nên theo @thm:spcx-hierarchy có một tập $A \in \mathrm{SPACE}(n)$ với $A \notin \mathrm{SPACE}(f)$.

Giả sử $A \in \mathrm{DTIME}(n^{2 - \varepsilon})$ với một $\varepsilon > 0$ nào đó. Một $\varepsilon$ nhỏ hơn cho một lớp lớn hơn, nên ta có thể lấy $\varepsilon < 1$ là số hữu tỉ. Khi đó $T(n) = \lceil n^{2 - \varepsilon} \rceil \geq n$, và $\operatorname{bin}(T(n))$ tính được trong không gian $O(\log n)$. Theo @thm:spcx-williams, tập $A$ thuộc $\mathrm{SPACE}(\sqrt{T \log T})$, và
$$ \sqrt{T \log T} = O\bigl( n^{1 - \varepsilon/2} \sqrt{\log n} \bigr) = O\Bigl( \frac n{\log n} \Bigr) . $$
Vậy $A \in \mathrm{SPACE}(f)$, mâu thuẫn.
:::

Nếu có thể thay số mũ $\frac12$ bằng mọi $\delta > 0$ thì bằng một lập luận tương tự ta sẽ suy ra $\mathrm{P} \neq \mathrm{PSPACE}$. Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết số mũ nào tốt hơn $\frac12$ cho các máy có nhiều băng.

::: check chk:spcx-williams
1. Giả sử các khối có độ dài $2b$ và các khoảng có độ dài $b$. Trong một khoảng, đầu đọc có thể tới bao nhiêu khối của một băng?
2. Vì sao vị trí của đầu đọc trên băng đầu vào có trong bản ghi, còn đầu vào thì không có phần nào trong đó?
3. Đặt $b = \sqrt T$ vào @eq:spcx-balance. Bạn được cận nào?
:::
