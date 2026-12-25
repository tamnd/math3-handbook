---
title: "Không gian lôgarit"
source: content/D14-computational-complexity/03-space-complexity/03-spcx-log-space.md
source_hash: "7fbe0594"
translator: agent
reviewed_by: ""
---

Để so sánh các bài toán bên trong $\mathrm{P}$, các phép quy dẫn của D12 quá mạnh. Một máy chạy trong thời gian đa thức có thể tự giải mỗi bài toán trong $\mathrm{P}$ và đưa ra một câu trả lời cố định. Vì vậy ở đây các phép quy dẫn chỉ được phép dùng ít tài nguyên hơn: không gian lôgarit.

::: definition def:spcx-log-reduction (Phép quy dẫn không gian lôgarit) {lean="none: Mathlib chưa có các lớp không gian"}
Ta nói một hàm $f \colon \{0, 1\}^* \to \{0, 1\}^*$ là *tính được trong không gian lôgarit* nếu một máy tất định có băng đầu ra tính hàm đó trong không gian $O(\log n)$. Ta nói một tập $A$ *quy dẫn được về* $B$ *trong không gian lôgarit*, viết là $A \le_{\ell} B$, nếu có một hàm $f$ như vậy với
$$ x \in A \iff f(x) \in B \qquad \text{với mọi } x . $$
Hàm $f$ là một [[log-space-reduction|**phép quy dẫn không gian lôgarit**]]. Một tập $B$ là *NL-đầy đủ* nếu $B \in \mathrm{NL}$ và $A \le_{\ell} B$ với mỗi $A \in \mathrm{NL}$.
:::

Theo @lem:spcx-configurations, máy cho hàm $f$ dừng, và số bước không vượt quá một đa thức theo $|x|$. Vậy $|f(x)|$ không vượt quá một đa thức theo $|x|$, và từ $A \le_{\ell} B$ suy ra $A \le_p B$.

## Hợp thành

Đối với thời gian đa thức, ta lập hợp thành của hai phép quy dẫn theo cách đơn giản: viết $f(x)$ lên một băng, rồi tính $g(f(x))$. Trong không gian lôgarit, cách này thất bại, vì $f(x)$ có thể dài hơn bộ nhớ.

::: proposition prop:spcx-log-composition (Hợp thành trong không gian lôgarit) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $f$ và $g$ là hai hàm tính được trong không gian lôgarit. Khi đó hàm $x \mapsto g(f(x))$ cũng vậy. Do đó quan hệ $\le_{\ell}$ có tính bắc cầu. Nếu $A \le_{\ell} B$ và $B \in \mathrm{L}$ thì $A \in \mathrm{L}$, và điều này cũng đúng với $\mathrm{NL}$ thay cho $\mathrm{L}$.
:::

::: proof
Giả sử máy $F$ tính $f$ và máy $G$ tính $g$. Một máy mới $H$ có đầu vào $x$ và mô phỏng $G$ trên đầu vào $f(x)$, nhưng $H$ không bao giờ viết đầu vào này ra.

*Các băng.* Máy $H$ có các băng làm việc của $F$ và của $G$, cùng hai bộ đếm. Bộ đếm thứ nhất chứa vị trí $i$ của đầu đọc của $G$ trên từ $f(x)$, ở dạng nhị phân. Bộ đếm thứ hai đếm các chữ cái mà $F$ đưa ra.

*Một bước của $G$.* Máy $H$ cần chữ cái ở vị trí $i$ của $f(x)$. Nếu $i = 0$ thì đó là ký hiệu trống. Nếu $i \geq 1$ thì $H$ xóa các băng của $F$ và chạy $F$ trên $x$ từ đầu. Máy $H$ không viết các chữ cái của đầu ra, nhưng đếm chúng. Khi chữ cái thứ $i$ xuất hiện, $H$ giữ chữ cái này trong trạng thái của mình và dừng $F$. Nếu $F$ dừng trước đó thì $i = |f(x)| + 1$, và chữ cái cần tìm là ký hiệu trống. Trong trường hợp này, một lần di chuyển sang phải của $G$ không có tác dụng gì. Bây giờ $H$ thực hiện bước của $G$ và thay đổi $i$ nhiều nhất là $1$ đơn vị.

*Phép đếm.* Máy $F$ cần $O(\log n)$ ô. Ta có $|f(x)| \leq p(n)$ với một đa thức $p$, nên $G$ cần $O(\log p(n)) = O(\log n)$ ô. Hai bộ đếm có không quá $\ell(p(n) + 1) = O(\log n)$ chữ số. Mọi lần chạy của $G$ đều dừng, nên $H$ dừng.

Nếu $f$ và $g$ là các phép quy dẫn thì hợp thành của chúng cũng là một phép quy dẫn, và $\le_{\ell}$ có tính bắc cầu. Với khẳng định cuối cùng, cho $G$ là một máy quyết định $B$ thay vì tính $g$. Máy này có thể là không tất định, còn $F$ luôn là tất định. Khi đó mỗi nhánh của $H$ đi theo một nhánh của $G$ trên $f(x)$.
:::

Máy $H$ tính lại $f(x)$ cho mỗi bước của $G$. Sự đánh đổi này xuất hiện trong cả chương: tính lại một giá trị thay vì lưu giữ nó.

::: pitfall pit:spcx-output (Đầu ra không phải là bộ nhớ)
Các ô của băng đầu ra không được tính, vì máy không thể đọc những gì mình đã viết.
:::

## Chứng chỉ được đọc một lần

Một tập trong $\mathrm{NL}$ có các chứng chỉ, như trong $\mathrm{NP}$, nhưng bộ kiểm chứng phải đọc chúng theo một cách đặc biệt.

::: proposition prop:spcx-read-once (Chứng chỉ cho NL) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $A \subseteq \{0, 1\}^*$. Tập $A$ thuộc $\mathrm{NL}$ khi và chỉ khi có một đa thức $p$ và một máy tất định $V$ với các tính chất sau. Máy $V$ có thêm một băng, băng này chứa một từ $y$ mà $V$ chỉ có thể đọc, với một đầu đọc không bao giờ di chuyển sang trái. Với mọi $x$ và $y$ thỏa mãn $|y| \leq p(|x|)$, máy $V$ dùng không gian $O(\log |x|)$ và dừng, và
$$ x \in A \iff V \text{ chấp nhận } (x, y) \text{ với một } y \text{ nào đó thỏa mãn } |y| \leq p(|x|) . $$
:::

::: proof
Giả sử $N$ quyết định $A$ trong không gian lôgarit. Một nhánh của $N$ có không quá $p(n)$ bước, với một đa thức $p$. Gọi $y$ là từ gồm các lựa chọn của nhánh đó. Máy $V$ mô phỏng $N$ và đọc một chữ cái của $y$ cho mỗi bước. Nếu từ này kết thúc quá sớm, $V$ bác bỏ.

Ngược lại, cho trước $V$. Một máy không tất định $N$ mô phỏng $V$. Máy $N$ đoán mỗi chữ cái của $y$ vào lúc $V$ di chuyển đầu đọc tới chữ cái đó, và $N$ chỉ giữ chữ cái này trong trạng thái của mình. Máy $N$ cũng có thể đoán rằng từ kết thúc tại đây, và khi đó mọi chữ cái về sau là ký hiệu trống. Một bộ đếm bảo đảm rằng $|y| \leq p(n)$. Máy $V$ không bao giờ trở lại một chữ cái cũ, nên $N$ không cần nhớ chữ cái đó.
:::

Nếu $V$ được di chuyển đầu đọc trên $y$ theo cả hai chiều thì các chứng chỉ cho đúng lớp $\mathrm{NP}$. Một máy $V$ như vậy vẫn chạy trong thời gian đa thức, nên các tập này thuộc $\mathrm{NP}$. Ngược lại, giả sử $N$ quyết định $A$ trong thời gian đa thức. Gọi $y$ là danh sách các cấu hình của một nhánh chấp nhận, tất cả được viết với cùng một độ dài. Một máy có vài bộ đếm đi đi lại lại giữa các cấu hình kề nhau và so sánh chúng từng ô một. Vậy máy này kiểm tra danh sách trong không gian lôgarit.

Nhưng nếu số lượt đọc từ trái sang phải là cố định thì ta không được thêm gì. Máy $N$ có thể đoán các cấu hình của $V$ giữa các lượt đọc, chạy mọi lượt đọc cùng một lúc, và kiểm tra các phép đoán của mình ở cuối. Một bộ đếm số bước làm cho mọi nhánh dừng.

## Bài toán đường đi

Cho $G$ là một đồ thị có hướng với các đỉnh $1, \dots, m$. Ta viết $G$ thành một từ gồm $1^m 0$ rồi $m^2$ phần tử của bảng của đồ thị, trong đó phần tử ứng với $(u, v)$ là $1$ nếu có một cạnh từ $u$ tới $v$. [[directed-path-problem|**Bài toán đường đi trong đồ thị có hướng**]] là tập
$$ \mathrm{PATH} = \{ \langle G, s, t \rangle : \text{có một đường đi từ } s \text{ tới } t \text{ trong } G \} . $$

::: theorem thm:spcx-path-nl-complete (PATH là NL-đầy đủ) {lean="none: Mathlib chưa có các lớp không gian"}
Tập $\mathrm{PATH}$ là NL-đầy đủ.
:::

::: proof
*Tập này thuộc $\mathrm{NL}$.* Nếu có một đường đi từ $s$ tới $t$ thì cũng có một đường đi với ít hơn $m$ cạnh. Một máy không tất định giữ số hiệu của một đỉnh $v$ và một bộ đếm số bước. Máy bắt đầu với $v = s$. Chừng nào $v \neq t$, máy đoán một đỉnh $w$, kiểm tra trong bảng rằng có một cạnh từ $v$ tới $w$, đặt $w$ vào chỗ của $v$, và cộng $1$ vào bộ đếm. Máy bác bỏ nếu không có cạnh như vậy hoặc nếu bộ đếm đạt tới $m$. Máy chấp nhận nếu $v = t$. Các số có không quá $\ell(m)$ chữ số, và $m \leq n$.

*Mọi tập trong $\mathrm{NL}$ quy dẫn được về tập này.* Giả sử $N$ quyết định $A$ trong không gian $c \, \ell(n)$. Ta sửa $N$ để máy chỉ có đúng một cấu hình chấp nhận. Máy giữ một dấu trong mỗi ô đã tới, và trước khi chấp nhận, máy xóa tất cả các ô này và đưa mọi đầu đọc trở về chỗ xuất phát. Trên một đầu vào $x$ có độ dài $n$, ta viết mỗi cấu hình thành một từ có cùng một độ dài $L = O(\log n)$, như trong chứng minh của @thm:spcx-space-time. Đồ thị $G_x$ có một đỉnh cho mỗi từ trong $2^L$ từ có độ dài $L$. Có một cạnh từ $C$ tới $D$ nếu $C$ và $D$ là các cấu hình và một bước của $N$ trên $x$ dẫn từ $C$ tới $D$. Gọi $s$ là cấu hình đầu và $t$ là cấu hình chấp nhận. Khi đó $N$ chấp nhận $x$ khi và chỉ khi $G_x$ có một đường đi từ $s$ tới $t$.

Một máy viết $\langle G_x, s, t \rangle$ trong không gian lôgarit. Trước hết máy đánh dấu $L$ ô và viết $2^L$ chữ số một nhờ một bộ đếm, rồi viết một chữ số $0$. Sau đó, với hai bộ đếm có $L$ chữ số, máy đi qua mọi cặp $(C, D)$. Với mỗi cặp, máy đọc trong $C$ vị trí $i$ của đầu đọc trên băng đầu vào, tìm chữ cái $x_i$ trên băng đầu vào, và so sánh $D$ với một hoặc hai cấu hình kế tiếp của $C$. Máy viết $1$ hoặc $0$. Cuối cùng máy viết $s$ và $t$.
:::

::: example ex:spcx-reduction-size (Kích thước của đồ thị)
Lấy máy $R'$ trong @ex:spcx-two-blocks và các đầu vào có $n = 1000$ chữ cái. Vị trí của đầu đọc trên băng đầu vào cần $10$ chữ số, trạng thái cần $3$ chữ số, và $12$ ô của băng làm việc cần $36$ chữ số, với $3$ chữ số cho một ký hiệu và dấu hiệu của đầu đọc. Vậy $L \leq 49$, và đồ thị có $2^{49} \approx 5.6 \cdot 10^{14}$ đỉnh, hầu hết không có cạnh nào.
:::

Vậy $\mathrm{L} = \mathrm{NL}$ khi và chỉ khi $\mathrm{PATH} \in \mathrm{L}$, theo @prop:spcx-log-composition. Phương pháp Savitch cho mê cung giải $\mathrm{PATH}$ trong không gian $O(\log^2 n)$. Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết cách nào để giải bài toán này trong không gian $o(\log^2 n)$. Đối với đồ thị vô hướng, không gian lôgarit là đủ. Đây là một định lý của O. Reingold [@reingold2008], và Chương 5 sẽ trở lại định lý này.

::: check chk:spcx-log-space
1. Máy $G$ thực hiện $10^4$ bước trên $f(x)$. Máy $H$ trong @prop:spcx-log-composition khởi động $F$ bao nhiêu lần?
2. Chỉ ra rằng các máy $\mathrm{L}$ có thể tính bảng của một đồ thị từ một danh sách các cạnh của đồ thị đó.
3. Phần nào trong chứng minh rằng $\mathrm{PATH} \in \mathrm{NL}$ bị hỏng nếu không có bộ đếm số bước?
:::
