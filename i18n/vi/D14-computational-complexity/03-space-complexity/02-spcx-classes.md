---
title: "Các lớp không gian"
source: content/D14-computational-complexity/03-space-complexity/02-spcx-classes.md
source_hash: "679fc84c"
translator: agent
reviewed_by: ""
---

Một máy theo @def:tihi-machine đọc đầu vào trên một băng riêng. Vì vậy ta có thể đếm các ô mà máy dùng để làm việc mà không tính đầu vào.

::: definition def:spcx-space (Không gian) {lean="none: Mathlib không đếm số ô của các máy như thế này"}
Cho $S \colon \mathbb{N} \to \mathbb{N}$ là một hàm với $S(n) \geq 1$. Ta nói một máy, có đoán hoặc không đoán, *dùng không gian* $S$ nếu với mỗi đầu vào có độ dài $n$ bất kỳ, mọi nhánh đều dừng và tới không quá $S(n)$ ô của các băng làm việc, tính chung cho tất cả các băng. Các ô của băng đầu vào không được tính. Nếu máy có một băng đầu ra, các ô của băng này cũng không được tính, vì máy không thể đọc lại chúng.

[[space-class|**Lớp không gian**]] $\mathrm{SPACE}(S)$ là lớp gồm mọi tập được một máy tất định quyết định trong không gian $c \, S$ với một hằng số $c$. Với các máy không tất định, lớp này là $\mathrm{NSPACE}(S)$.
:::

Một máy không tất định chấp nhận nếu ít nhất một trong các nhánh của máy chấp nhận (@def:tihi-ntime).

Một cận có thể nhỏ hơn $n$. Khi đó máy không thể chép lại đầu vào, nhưng máy vẫn có thể đọc toàn bộ đầu vào, bao nhiêu lần tùy ý. Trong một cận, $\log n$ được hiểu là ít nhất bằng $1$, như trong Chương 1.

::: example ex:spcx-two-blocks (Hai khối có cùng độ dài)
Đặt $A = \{ 0^a 1^a : a \geq 0 \}$. Máy $R$ đọc đầu vào một lần. Với mỗi chữ số $0$, máy viết một dấu lên băng làm việc, và ở mỗi chữ số $1$, máy lùi lại một dấu. Máy chấp nhận nếu đầu vào có đúng dạng và các dấu được dùng hết đúng lúc đầu vào kết thúc. Trên $0^a 1^a$, máy dùng $a + 1$ ô.

Một máy thứ hai $R'$ giữ số các chữ số $0$ ở dạng nhị phân. Máy này cộng $1$ với mỗi chữ số $0$ và trừ $1$ với mỗi chữ số $1$. Vậy máy tới không quá $\ell(n) + 2$ ô: các chữ số và một ô trống ở mỗi đầu. Ở đây $\ell(n)$ là số chữ số nhị phân của $n$ (@sec:tihi-clocks), với $\ell(0) = 1$. Vậy $A \in \mathrm{SPACE}(\log n)$, và $22$ ô là đủ khi $n = 10^6$.
:::

## Cấu hình

Một máy biết những gì tại một thời điểm? Tất cả nằm trong một *cấu hình*: trạng thái, nội dung của các băng làm việc và vị trí của mọi đầu đọc. Đầu vào không phải là một phần của cấu hình, vì đầu vào không thay đổi. Nếu máy có một băng đầu ra, nội dung và đầu đọc của băng này cũng không phải là một phần của cấu hình, vì máy không thể đọc lại chúng. Với một đầu vào $x$, các cấu hình là các đỉnh của một đồ thị có hướng, gọi là [[configuration-graph|**đồ thị cấu hình**]] của máy trên $x$. Có một cạnh từ $C$ tới $D$ nếu một bước dẫn từ $C$ tới $D$. Máy chấp nhận $x$ khi và chỉ khi đồ thị này có một đường đi từ cấu hình đầu tới một cấu hình chấp nhận. @fig:spcx-configurations cho thấy một phần của một đồ thị như vậy.

::: figure fig:spcx-configurations {fig=d14-spcx-configurations width=0.95}
Đồ thị cấu hình của máy $R$ trong @ex:spcx-two-blocks trên đầu vào $0011$. Mỗi hộp ghi trạng thái, vị trí của đầu đọc trên băng đầu vào, và băng làm việc với một khung quanh ô mà đầu đọc của băng này đang ở. Cấu hình cuối cùng chấp nhận. Các hộp màu xám là những cấu hình mà $R$ không bao giờ đi tới từ cấu hình đầu.
:::

::: lemma lem:spcx-configurations (Số cấu hình) {lean="none: Mathlib chưa có những máy như vậy"}
Với mỗi máy $M$ có một hằng số $c$ có các tính chất sau. Cho $x$ là một đầu vào có độ dài $n$ và cho $s \geq 1$.

1. Có không quá $(n + 2) \, 2^{cs}$ cấu hình xuất hiện trên những nhánh của $M$ trên $x$ mà tới không quá $s$ ô của các băng làm việc.
2. Nếu $M$ là máy tất định thì một nhánh của $M$ trên $x$ mà dừng và tới không quá $s$ ô không bao giờ lặp lại một cấu hình. Vậy nhánh đó có ít hơn $(n + 2) \, 2^{cs}$ bước.
3. Nếu một máy không tất định $M$ có một nhánh chấp nhận trên $x$ tới không quá $s$ ô, thì $M$ cũng có một nhánh như vậy với ít hơn $(n + 2) \, 2^{cs}$ bước.
:::

::: proof
1. Giả sử $M$ có $q$ trạng thái, $k$ băng làm việc và một bảng chữ cái gồm $g$ ký hiệu. Đầu đọc của băng đầu vào nằm trên một trong $n + 2$ ô $0, \dots, n + 1$. Trên một băng làm việc, mọi ô đã tới đều cách chỗ xuất phát của đầu đọc một khoảng nhỏ hơn $s$. Số các ô này ít hơn $2s$. Vậy băng có không quá $g^{2s}$ nội dung, và đầu đọc của băng có ít hơn $2s \leq 2^{2s}$ vị trí. Số cấu hình không vượt quá
$$ q \, (n + 2) \, \bigl( 2^{2s} g^{2s} \bigr)^k \leq (n + 2) \, 2^{cs} \qquad \text{với } c \geq \log q + 2k (1 + \log g) . $$

2. Trong một máy tất định, một cấu hình xác định mọi cấu hình sau đó. Nếu một cấu hình xuất hiện hai lần thì máy đi qua cùng những cấu hình đó lặp đi lặp lại, và máy không bao giờ dừng.

3. Nếu một cấu hình xuất hiện hai lần trên một nhánh chấp nhận, ta cắt bỏ phần nằm giữa hai chỗ đó. Phần còn lại vẫn là một nhánh chấp nhận. Nhánh này không tới ô nào mới, và nó ngắn hơn. Sau hữu hạn lần cắt, không còn cấu hình nào lặp lại.
:::

Với $S(n) \geq \log n$, thừa số $n + 2$ không vượt quá $2^{2 S(n) + 1}$, và khi đó tổng số cấu hình không vượt quá $2^{O(S(n))}$.

## Dừng một máy

Để dừng một máy đúng lúc, Chương 1 đã dùng một đồng hồ. Đối với không gian, máy phải biết mình được dùng bao nhiêu ô.

::: definition def:spcx-constructible (Hàm dựng được theo không gian) {lean="none: Mathlib chưa có những cận như vậy"}
Một hàm $S \colon \mathbb{N} \to \mathbb{N}$ với $S(n) \geq 1$ là một [[space-constructible-function|**hàm dựng được theo không gian**]] nếu có một máy tất định làm việc sau đây trên mỗi đầu vào $x$. Máy viết từ $1^{S(|x|)}$ lên băng làm việc thứ nhất, tới không quá $c \, S(|x|)$ ô với một hằng số $c$, và dừng.
:::

Chỉ cần tính $\operatorname{bin}(S(n))$ trong không gian $O(S(n))$ là đủ. Sau đó máy trừ $1$ khỏi cách viết nhị phân này cho đến khi được $0$, và mỗi lần như vậy máy viết một chữ số $1$. Chẳng hạn, một bộ đếm tìm $\operatorname{bin}(n)$ với $\ell(n)$ chữ số trong khi máy đọc đầu vào. Vậy $\ell(n)$ là dựng được theo không gian. Điều tương tự đúng cho $n^k$, cho $\ell(n)^k$ và cho $\lceil \sqrt n \, \rceil$, với $1$ thay cho $0$, vì những tính toán ngắn với $\operatorname{bin}(n)$ cho ta cách viết nhị phân của các số này. Ta cũng gọi $\log n$ là dựng được theo không gian và hiểu đó là $\ell(n)$, một hàm có cùng cấp.

Một máy có bộ nhớ nhỏ vẫn có thể chạy mãi mãi, khi máy lặp lại một cấu hình. Ta dừng máy bằng cách đếm số bước, vì số này có cách viết nhị phân ngắn.

::: lemma lem:spcx-stop (Dừng theo không gian) {lean="none: Mathlib không đếm số ô của các máy như thế này"}
Cho $S(n) \geq \log n$ là một hàm dựng được theo không gian, và cho $M$ là một máy bất kỳ, có đoán hoặc không đoán. Có một máy $M^S$ cùng loại, dùng không gian $O(S(n))$, nên mọi nhánh của máy đều dừng, với các tính chất sau. Nếu $M$ chấp nhận $x$ trên một nhánh tới không quá $S(|x|)$ ô thì $M^S$ chấp nhận $x$. Nếu không có nhánh nào của $M$ chấp nhận $x$ thì cũng không có nhánh nào của $M^S$ chấp nhận $x$.
:::

::: proof
*Các băng.* Máy $M^S$ có một băng cho mỗi băng làm việc của $M$, và một băng cho một bộ đếm. Trên mỗi băng dành cho $M$, trước hết máy đánh dấu các ô cách chỗ xuất phát một khoảng nhỏ hơn $S(n)$, trên một rãnh riêng. Trên băng cuối cùng, máy viết cách viết nhị phân của $2^{\ell(n + 2) + c S(n)}$, tức là một chữ số $1$ và $\ell(n + 2) + c \, S(n)$ chữ số $0$, trong đó $c$ là hằng số trong @lem:spcx-configurations. Tất cả những việc này cần $O(S(n))$ ô.

*Lần chạy.* Máy $M^S$ lặp lại hai hành động: trừ $1$ khỏi bộ đếm, và thực hiện một bước của $M$. Nếu $M$ dừng, $M^S$ đưa ra cùng câu trả lời. Nếu một đầu đọc rời khỏi các ô được đánh dấu, hoặc nếu bộ đếm bằng $0$, thì $M^S$ bác bỏ. Vậy mỗi nhánh đều dừng, và $M^S$ chỉ chấp nhận nếu một nhánh của $M$ chấp nhận.

*Máy tìm được các nhánh ngắn.* Nếu $M$ chấp nhận $x$ trên một nhánh với không quá $S(n)$ ô, thì theo @lem:spcx-configurations, $M$ cũng chấp nhận $x$ trên một nhánh như vậy với ít hơn $(n + 2) \, 2^{c S(n)}$ bước. Nhánh này ở lại trên các ô được đánh dấu, và bộ đếm không về tới $0$.
:::

Vậy với những cận $S$ như thế, điều kiện trong @def:spcx-space rằng mọi nhánh đều dừng không đòi hỏi gì thêm. Với các máy tất định, điều này đúng với mọi $S$ [@sipser1980].

## Thời gian và không gian

::: theorem thm:spcx-space-time (Thời gian và không gian) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $S$ là một hàm dựng được theo không gian.

1. Nếu $S(n) \geq n + 1$ thì $\mathrm{NTIME}(S) \subseteq \mathrm{SPACE}(S)$.
2. Nếu $S(n) \geq \log n$ thì $\mathrm{SPACE}(S) \subseteq \mathrm{NSPACE}(S) \subseteq \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, S})$.
:::

::: proof
1. Giả sử $N$ có $k$ băng làm việc và quyết định $A$ trong thời gian $c \, S(n)$. Một máy tất định đánh dấu $c \, S(n)$ ô và dùng chúng cho một từ gồm các lựa chọn. Máy đi qua mọi từ $b_1 \dots b_{c S(n)}$ trên $\{0, 1\}$, theo thứ tự của một bộ đếm nhị phân. Với mỗi từ, máy chạy $N$ từ đầu với các lựa chọn này, rồi xóa các băng của $N$. Máy chấp nhận nếu một trong các lần chạy này chấp nhận. Trong $c \, S(n)$ bước, $N$ tới không quá $k (c \, S(n) + 1)$ ô, và mỗi lần chạy lại dùng cùng những ô đó. Vậy không gian là $O(S(n))$.

2. Quan hệ bao hàm thứ nhất đúng vì một máy tất định là một máy không tất định có hai hàm chuyển bằng nhau. Với quan hệ bao hàm thứ hai, giả sử $N$ quyết định $A$ trong không gian $c_0 \, S(n)$. Ta viết một cấu hình của $N$ thành một từ trên $\{0, 1\}$ có một độ dài cố định $m = O(S(n))$. Từ này chứa trạng thái, cách viết nhị phân của vị trí đầu đọc trên băng đầu vào, và các ô được đánh dấu của các băng cùng với vị trí của các đầu đọc. Điều này làm được vì $S(n) \geq \log n$. Một máy tất định đánh dấu $m$ ô. Theo @lem:spcx-configurations, máy thực hiện việc đánh dấu này dừng sau $2^{O(S(n))}$ bước.

Bây giờ máy lập một danh sách gồm mọi cấu hình mà $N$ có thể đi tới trên $x$. Danh sách bắt đầu với cấu hình đầu. Mỗi mục có một dấu hiệu cho biết các cấu hình kế tiếp của nó đã có trong danh sách hay chưa. Máy lấy mục đầu tiên chưa có dấu hiệu này, đọc chữ cái của $x$ mà cấu hình này nhìn thấy, và tính một hoặc hai cấu hình kế tiếp. Máy thêm vào danh sách mỗi cấu hình chưa có trong đó. Khi mọi mục đều có dấu hiệu, máy chấp nhận nếu danh sách có một cấu hình chấp nhận.

Danh sách có không quá $2^m$ mục có độ dài $m + 1$. Với mỗi mục, máy đi qua danh sách và đi qua $x$ một số lần không đổi. Vậy thời gian là $O(2^m (2^m \, m + n + 2)) = 2^{O(S(n))}$, vì $n \leq 2^{S(n) + 1}$.
:::

::: definition def:spcx-classes (Các lớp L, NL và PSPACE) {lean="none: Mathlib chưa có các lớp không gian"}
[[complexity-class-l|**Lớp L**]] là $\mathrm{L} = \mathrm{SPACE}(\log n)$, và [[complexity-class-nl|**lớp NL**]] là $\mathrm{NL} = \mathrm{NSPACE}(\log n)$. [[complexity-class-pspace|**Lớp PSPACE**]] là
$$ \mathrm{PSPACE} = \bigcup_{k \geq 1} \mathrm{SPACE}(n^k) , \qquad \text{và} \quad \mathrm{NPSPACE} = \bigcup_{k \geq 1} \mathrm{NSPACE}(n^k) . $$
:::

Với $\mathrm{L}$ và $\mathrm{NL}$, định lý với $S(n) = \ell(n)$ cho thời gian $2^{O(\log n)} = n^{O(1)}$. Với $\mathrm{PSPACE}$, định lý cho thời gian $2^{O(n^k)}$. Vậy ta có một dãy bao hàm:
$$ \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP} . $$ {#eq:spcx-chain}

## Định lý phân cấp không gian

::: theorem thm:spcx-hierarchy (Phân cấp không gian) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $g$ là một hàm dựng được theo không gian với $g(n) \geq \log n$, và cho $f \colon \mathbb{N} \to \mathbb{N}$ là một hàm với $f(n) \geq 1$ và $f(n) = o(g(n))$. Khi đó $\mathrm{SPACE}(f) \subsetneq \mathrm{SPACE}(g)$.
:::

::: proof
Quan hệ bao hàm đúng vì $f(n) = O(g(n))$. Ta dựng một máy $D$ dùng không gian $O(g(n))$ và quyết định một tập $B \notin \mathrm{SPACE}(f)$.

*Máy.* Đầu vào là một từ $w$ có độ dài $n$. Máy $D$ đánh dấu $g(n)$ ô của băng làm việc thứ nhất. Trên các ô này, $D$ mô phỏng máy $M_w$ trên đầu vào $w$. Các ô được đánh dấu chứa trạng thái của $M_w$ và lần lượt các phần đã dùng của các băng làm việc của $M_w$, cùng với vị trí của các đầu đọc. Các trạng thái và các ký hiệu được viết thành những từ trên một bảng chữ cái cố định. Khi một phần đã dùng dài ra, $D$ dời các phần đứng sau phần đó. Bảng của $M_w$ không được chép lại, vì bảng này nằm ở đầu của $w$ trên băng đầu vào. Vậy đầu đọc của $D$ trên băng đầu vào đi đi lại lại giữa bảng và chữ cái mà $M_w$ đọc. Để làm việc này, $D$ giữ cách viết nhị phân của vị trí đầu đọc của $M_w$ trên băng đầu vào. Một băng nữa đếm số bước đã mô phỏng, ở dạng nhị phân.

1. Nếu $M_w$ dừng, $D$ đưa ra câu trả lời ngược lại.
2. Nếu phép mô phỏng cần nhiều hơn $g(n)$ ô được đánh dấu, $D$ bác bỏ.
3. Nếu bộ đếm đạt tới $(n + 2) \, 2^{g(n)}$, $D$ bác bỏ.

Hai bộ đếm cần không quá $\ell(n + 2) + \ell(n + 2) + g(n) + 1$ ô. Vậy $D$ dừng trên mọi đầu vào và dùng không gian $O(g(n))$, và $B \in \mathrm{SPACE}(g)$.

*Không có máy nào với ít không gian hơn quyết định $B$.* Giả sử $M$ quyết định $B$ trong không gian $c_0 \, f(n)$. Gọi $u$ là mô tả của máy này. Với mỗi $j \geq 0$, từ $w = u10^j$ là một mã của $M$ có độ dài $n = |u| + 1 + j$. Với mỗi ô của $M$, phép mô phỏng dùng cùng một số ký hiệu, và số này chỉ phụ thuộc vào $u$. Vậy phép mô phỏng cần không quá $c_u \, (f(n) + 1)$ ô, trong đó $c_u$ không phụ thuộc vào $j$. Và theo @lem:spcx-configurations, $M$ dừng trên $w$ sau ít hơn $(n + 2) \, 2^{c c_0 f(n)}$ bước. Vì $f(n) = o(g(n))$ và $g(n) \to \infty$, cả $c_u (f(n) + 1)$ và $c \, c_0 \, f(n)$ đều nhỏ hơn $g(n)$ với một $j$ nào đó. Với $j$ này, các trường hợp 2 và 3 không xảy ra, nên $D$ chấp nhận $w$ khi và chỉ khi $M$ bác bỏ $w$. Nhưng $D$ và $M$ quyết định cùng một tập, mâu thuẫn.
:::

::: corollary cor:spcx-l-pspace (L khác PSPACE) {lean="none: Mathlib chưa có các lớp không gian"}
Ta có $\mathrm{L} \subsetneq \mathrm{PSPACE}$. Ngoài ra, $\mathrm{SPACE}(n^a) \subsetneq \mathrm{SPACE}(n^b)$ với mọi số nguyên $1 \leq a < b$.
:::

::: proof
Ta có $\log n = o(n)$ và $n^a = o(n^b)$, và các hàm $n$ và $n^b$ là dựng được theo không gian, với $1$ thay cho $0$. Vậy $\mathrm{L} \subsetneq \mathrm{SPACE}(n) \subseteq \mathrm{PSPACE}$.
:::

Vậy ít nhất một quan hệ bao hàm giữa $\mathrm{L}$ và $\mathrm{PSPACE}$ trong @eq:spcx-chain là quan hệ bao hàm thực sự. Người ta chưa biết đó là quan hệ nào (@fig:spcx-classes).

Các chứng minh của mục này, của @thm:spcx-savitch và của @thm:spcx-immerman-szelepcsenyi chỉ dùng một máy qua các bước và các cấu hình của máy đó. Các chứng minh này vẫn đúng nếu mọi máy có cùng một lời sấm, khi các ô của băng dành cho câu hỏi được tính vào không gian. Ta nói một chứng minh như vậy *tương đối hóa được*. Các chứng minh của @thm:spcx-tqbf và @thm:spcx-williams, ở dạng hiện có, thì không. Trong các chứng minh đó, một bước phải chỉ phụ thuộc vào vài ô, nhưng một câu hỏi gửi tới lời sấm có thể dài. Cũng vì lý do này, ta chỉ dùng lời sấm với không gian đa thức trở lên.

::: check chk:spcx-classes
1. Một máy dùng không quá $10$ ô trên mọi đầu vào, và máy dừng trên mọi đầu vào. Chỉ ra rằng thời gian của máy là $O(n)$.
2. Trong chứng minh của @thm:spcx-hierarchy, vì sao $D$ phải đếm số bước của $M_w$?
3. Ta biết rằng $\mathrm{SPACE}(n) \neq \mathrm{SPACE}(n^2)$. Vì sao điều này không chứng tỏ rằng $\mathrm{P} \neq \mathrm{PSPACE}$?
:::
