---
title: "Độ sâu"
source: content/D14-computational-complexity/06-circuits/07-ckts-depth.md
source_hash: "8a3967b6"
translator: agent
reviewed_by: ""
---

Giả sử mỗi cổng là một bộ xử lý nhỏ và mọi cổng của một tầng làm việc cùng một lúc. Khi đó thời gian là độ sâu của mạch, và cỡ là số bộ xử lý. Những bài toán nào giải được với một độ sâu nhỏ hơn $n$ rất nhiều?

## Các họ mạch đều

Cho đến nay một họ mạch có thể chứa bất cứ thứ gì, kể cả thông tin không quyết định được. Để so sánh các mạch với các lớp máy, ta cần một máy dựng ra các mạch.

::: definition def:ckts-nc (Các lớp NC và AC) {lean="none: Mathlib chưa có mạch Boole"}
Một họ mạch $C_0, C_1, \dots$ là *đều theo không gian lôgarit* nếu một máy Turing tính được mã của $C_n$ từ $1^n$ trong không gian $O(\log n)$. Khi đó họ này có cỡ đa thức.

1. Với $i \geq 1$, gọi $\mathrm{NC}^i$ là lớp các tập được quyết định bởi một họ mạch đều theo không gian lôgarit có độ sâu $O((\log n)^i)$. Hợp $\mathrm{NC} = \bigcup_{i \geq 1} \mathrm{NC}^i$ là [[nc-class|**lớp NC**]].
2. Với $i \geq 0$, gọi $\mathrm{AC}^i$ là lớp ta nhận được nếu các cổng là $\neg$ và những cổng $\wedge$ và $\vee$ có số nút hữu hạn tùy ý, và độ sâu là $O((\log n)^i)$. Nói riêng, $\mathrm{AC}^0$ là [[ac-zero-class|**lớp AC⁰**]] gồm các tập có những mạch đều theo không gian lôgarit với độ sâu là hằng số và với các cổng như vậy.
:::

Như trước đây, $\log n$ ở đây được hiểu là ít nhất bằng $1$.

::: proposition prop:ckts-nc-ac (NC và AC) {lean="none: Mathlib chưa có mạch Boole"}
Ta có $\mathrm{NC}^i \subseteq \mathrm{AC}^i \subseteq \mathrm{NC}^{i+1}$ với $i \geq 1$, $\mathrm{AC}^0 \subseteq \mathrm{NC}^1$, và $\mathrm{NC} \subseteq \mathrm{P}$.
:::

::: proof
Mỗi cổng có hai đầu vào là một mạch có độ sâu không vượt quá $3$ với $\neg$, $\wedge$ và $\vee$. Ngược lại, trong một họ mạch của $\mathrm{AC}^i$, số nút của một cổng bị chặn bởi một đa thức. Ta thay cổng đó bằng một cây nhị phân cân bằng có độ sâu $O(\log n)$, nên độ sâu được nhân với một thừa số $O(\log n)$. Một máy thực hiện cả hai phép thay đổi này trong không gian lôgarit trong khi đọc mã. Theo @prop:spcx-log-composition, họ mạch mới là đều theo không gian lôgarit. Với quan hệ bao hàm cuối cùng, một máy viết mã của $C_{|x|}$ trong thời gian đa thức rồi tính giá trị của mạch này.
:::

::: example ex:ckts-parity-depth (Tính chẵn lẻ và phép cộng)
Một cây cân bằng gồm $n - 1$ cổng $\oplus$ tính hàm chẵn lẻ của $n \geq 1$ bit với độ sâu $\lceil \log n \rceil$. Vậy tập các từ có một số lẻ chữ số $1$ thuộc $\mathrm{NC}^1$. Mạch cho tổng của hai số trong @exr:ckts-adder có độ sâu tỉ lệ với $n$, vì mỗi số nhớ phải chờ số nhớ trước nó.
:::

## Giữa hai lớp mạch

::: theorem thm:ckts-nl-nc (Độ sâu nhỏ và không gian nhỏ) {lean="none: Mathlib chưa có mạch Boole và chưa có các lớp không gian"}
Ta có $\mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2$.
:::

Borodin tìm ra mối liên hệ này [@borodin1977]. Với quan hệ bao hàm thứ nhất, ta tính giá trị của một mạch mà không lưu mọi giá trị. Với quan hệ thứ ba, ta bình phương một ma trận.

::: proof
*Quan hệ $\mathrm{NC}^1 \subseteq \mathrm{L}$.* Cho các mạch $C_n$ có độ sâu không vượt quá $d = O(\log n)$. Một máy Turing tính giá trị của $C_n$ theo chiều sâu, bắt đầu từ đầu ra. Nếu lưu số thứ tự của mọi cổng trên đường đi tới nút hiện tại, thì cần $O(\log n)$ ô cho mỗi mức, tổng cộng $O(\log^2 n)$ ô. Thay vào đó, với mỗi mức, máy lưu một bit cho biết đường đi rẽ sang nút thứ nhất hay nút thứ hai. Nếu đường đi rẽ sang nút thứ hai, thì máy còn lưu giá trị của nút thứ nhất, lúc đó đã biết. Tất cả là $O(\log n)$ ô.

Để tìm nút hiện tại, máy bắt đầu từ đầu ra và đi theo các hướng đã lưu. Mỗi lúc máy chỉ giữ số thứ tự của một cổng. Mỗi khi cần một chữ cái trong mã của $C_n$, máy tính lại mã từ đầu và bỏ đi các chữ cái khác, như trong @prop:spcx-log-composition. Khi đã biết giá trị của một nút, máy lùi lại một mức. Nếu đường đi đã rẽ sang nút thứ nhất, máy lưu giá trị đó và chuyển sang nút thứ hai. Nếu đường đi đã rẽ sang nút thứ hai, thì bây giờ máy biết cả hai giá trị và tính giá trị của cổng.

*Quan hệ $\mathrm{NL} \subseteq \mathrm{AC}^1$.* Giả sử một máy không tất định $N$ quyết định $A$ trong không gian $O(\log n)$. Như trong chứng minh của @thm:spcx-path-nl-complete, $N$ có một cấu hình chấp nhận duy nhất, và các cấu hình của $N$ trên các từ có độ dài $n$ là những từ có cùng một độ dài $m = O(\log n)$. Vậy có $V = 2^m$ cấu hình có thể có, và số này là đa thức theo $n$. Một cấu hình chứa vị trí của đầu đọc trên băng đầu vào. Vậy với hai cấu hình $u, v$, phát biểu “từ $u$ tới được $v$ trong một bước” phụ thuộc vào không quá một chữ cái của $x$. Đặt $M_0[u, v]$ là $1$ nếu $u = v$, và là giá trị của phát biểu này trong trường hợp còn lại. Đó là một trong $0$, $1$, $x_i$ và $\neg x_i$. Với $j = 0, \dots, m - 1$, đặt
$$ M_{j+1}[u, v] = \bigvee_w \bigl( M_j[u, w] \wedge M_j[w, v] \bigr) . $$ {#eq:ckts-squaring}
Bằng quy nạp theo $j$, ta có $M_j[u, v] = 1$ khi và chỉ khi có một đường đi từ $u$ tới $v$ với không quá $2^j$ bước. Một đường đi ngắn nhất có ít hơn $V = 2^m$ bước. Vậy $N$ chấp nhận $x$ khi và chỉ khi $M_m[u_0, u_1] = 1$ với cấu hình đầu $u_0$ và cấu hình chấp nhận $u_1$.

Mỗi phép bình phương trong $m$ phép bình phương có độ sâu $2$, và các phép phủ định của đầu vào thêm $1$. Vậy độ sâu là $2m + 1 = O(\log n)$, và cỡ là đa thức. Số thứ tự của một cổng là một biểu thức tường minh theo $j$, $u$, $v$ và $w$, và việc kiểm tra một bước của $N$ là dễ. Vậy họ mạch này là đều theo không gian lôgarit. Các quan hệ bao hàm còn lại đã biết.
:::

::: example ex:ckts-squaring (Đường đi giữa tám đỉnh)
Cho một đồ thị có $8$ đỉnh bằng bảng của nó, với các số $1$ trên đường chéo. Ba phép bình phương cho mọi đường đi với không quá $8$ bước. Nếu các cạnh chỉ là $1 \to 2 \to \dots \to 8$, thì đỉnh $1$ đi tới được các đỉnh cho đến $2$, $3$, $5$ và $8$ lần lượt sau $0$, $1$, $2$ và $3$ phép bình phương (@fig:ckts-squaring).

Nếu mỗi cổng có hai đầu vào, thì một phần tử của một tích cần $8$ cổng $\wedge$ và $7$ cổng $\vee$ xếp thành một cây. Vậy một phép bình phương có $64 \cdot 15 = 960$ cổng với độ sâu $1 + 3 = 4$. Cả mạch có $2880$ cổng và độ sâu $12$.
:::

::: figure fig:ckts-squaring {fig=d14-ckts-squaring width=0.95}
Bốn bảng $M_0, M_1, M_2, M_3$ cho đường đi có tám đỉnh. Một ô vuông tô màu ở hàng $u$ và cột $v$ có nghĩa là từ $u$ đi tới được $v$ trong không quá $1$, $2$, $4$ hoặc $8$ bước.
:::

## Những bài toán khó song song hóa

::: proposition prop:ckts-p-complete (Các tập P-đầy đủ và NC) {lean="none: Mathlib chưa có mạch Boole"}
Nếu có một tập P-đầy đủ thuộc $\mathrm{NC}$, thì $\mathrm{P} = \mathrm{NC}$.
:::

::: proof
Cho $B$ là một tập P-đầy đủ với $B \in \mathrm{NC}$. Với mỗi $A \in \mathrm{P}$ ta có $A \leq_{\ell} B$, và $\mathrm{NC}$ đóng với các phép quy dẫn không gian lôgarit (@exr:ckts-nc-closed). Vậy $A \in \mathrm{NC}$.
:::

Vậy một chứng minh rằng một bài toán là P-đầy đủ là một dấu hiệu cho thấy các bộ xử lý song song không giúp được nhiều. Bài toán giá trị của mạch là ví dụ đầu tiên: việc tính giá trị của một mạch dường như phải làm lần lượt từng tầng. Không định lý nào của cuốn sách này cho biết $\mathrm{P} = \mathrm{NC}$ hay không, thậm chí cũng không cho biết $\mathrm{NC}^1 = \mathrm{NP}$ hay không.

::: check chk:ckts-depth
1. Khi tính giá trị của một mạch có độ sâu $d$ trong chứng minh của @thm:ckts-nl-nc, máy lưu nhiều nhất bao nhiêu bit cho đường đi?
2. Những phần tử $M_1[u, v]$ nào thay đổi trong @ex:ckts-squaring nếu ta bỏ cạnh $4 \to 5$?
3. Vì sao số mức của một mạch trong $\mathrm{NC}$ không chặn được thời gian của một máy có một bộ xử lý?
:::
