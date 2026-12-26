---
title: "Mạch và lời khuyên"
source: content/D14-computational-complexity/06-circuits/02-ckts-classes.md
source_hash: "35041134"
translator: agent
reviewed_by: ""
---

## Mạch

::: definition def:ckts-circuit (Mạch Boole) {lean="none: Mathlib chưa có mạch Boole"}
Cho $n \geq 0$. Một [[boolean-circuit|**mạch Boole**]] $C$ với $n$ đầu vào là một dãy hữu hạn các *cổng* $g_1, \dots, g_s$ cùng với một danh sách các *đầu ra*. Các *nút* của mạch là các hằng $0$ và $1$, các đầu vào $x_1, \dots, x_n$ và các cổng. Mỗi cổng $g_i$ có một *loại*, là một trong $16$ hàm $\{0, 1\}^2 \to \{0, 1\}$, và một cặp có thứ tự gồm hai nút, mỗi nút là một hằng, một đầu vào hoặc một cổng $g_j$ với $j < i$. Hai nút này có thể bằng nhau. Các đầu ra là các nút. Nếu không nói gì thêm, mạch có một đầu ra.

Với $x \in \{0, 1\}^n$, mỗi nút có một *giá trị*. Một hằng có giá trị của chính nó, và đầu vào $x_i$ có giá trị là chữ cái thứ $i$ của $x$. Một cổng áp dụng loại của nó vào các giá trị của hai nút của nó. Giá trị $C(x)$ là giá trị của đầu ra.

1. [[circuit-size|**Cỡ của mạch**]] là số cổng $s$ của mạch đó. *Cỡ của một hàm* $f \colon \{0, 1\}^n \to \{0, 1\}$ là cỡ nhỏ nhất của một mạch có $C(x) = f(x)$ với mọi $x$.
2. Các hằng và các đầu vào có độ sâu $0$. Một cổng có độ sâu $1 + \max(d, d')$, nếu hai nút của nó có các độ sâu $d$ và $d'$. [[circuit-depth|**Độ sâu của mạch**]] là độ sâu lớn nhất của một nút.
:::

Các hằng, các đầu vào và các bản sao của giá trị là miễn phí. Một phép phủ định là một cổng và có giá là $1$, nhưng cổng tiếp theo thường có thể chứa luôn phép phủ định đó: biểu thức $a \wedge \neg b$ là một cổng. Đây là cách đo của @sec:ckts-opening, và mọi cận trong chương dùng cách đo này. Nếu chỉ dùng các cổng $\wedge$, $\vee$ và $\neg$, thì cỡ tăng lên không quá $4$ lần, vì chẳng hạn $a \oplus b = (a \vee b) \wedge \neg (a \wedge b)$.

Các công thức của @sec:npcr-short được đo bằng số mệnh đề tuyển. Một cổng nói rằng $u = o(a, b)$ với ba bit. Đó là một danh sách không quá bốn mệnh đề tuyển có ba literal, mỗi mệnh đề ứng với một giá trị của $(a, b)$. Vậy một mạch có $s$ cổng cho một công thức có không quá $4s + 1$ mệnh đề tuyển. Với $x$ cố định, công thức này thỏa được khi và chỉ khi $C(x) = 1$.

*Mã.* Một mạch được viết thành một từ: với mỗi cổng, ta viết loại của cổng và các số nhị phân của hai nút của nó, rồi sau cùng viết các đầu ra. Ta chèn thêm ký hiệu vào những từ này, sao cho với $n$ và $s$ cố định, mọi mạch với $n$ đầu vào, một đầu ra và không quá $s$ cổng có mã cùng một độ dài. Độ dài này là $O((s + 1) \log (n + s + 2))$. Ta quy ước rằng một từ có độ dài này mà không phải là mã thì ứng với mạch luôn cho $0$. Vậy “có một mạch với không quá $s$ cổng” là một lượng từ chạy trên các từ có cùng một độ dài. Từ $x$ và một mã, một máy Turing tính được $C(x)$ trong thời gian đa thức, lần lượt từng cổng.

## Một mạch cho mỗi độ dài

::: definition def:ckts-p-poly (Lớp P/poly) {lean="none: Mathlib chưa có mạch Boole"}
Một *họ mạch* là một dãy $C_0, C_1, C_2, \dots$, trong đó $C_n$ có $n$ đầu vào. Họ này *quyết định* tập $A \subseteq \{0, 1\}^*$ nếu với mọi $n$ và mọi từ $x$ có độ dài $n$, ta có $C_n(x) = 1$ khi và chỉ khi $x \in A$. Họ có *cỡ đa thức* nếu có một số $k$ sao cho $C_n$ có không quá $n^k + k$ cổng với mọi $n$. [[p-poly-class|**Lớp P/poly**]], viết là $\mathrm{P/poly}$, là lớp tất cả các tập được quyết định bởi một họ mạch có cỡ đa thức.
:::

Định nghĩa không hỏi làm sao tìm được $C_n$. Tên gọi đến từ một cách mô tả thứ hai, trong đó một máy nhận được một sự trợ giúp chỉ phụ thuộc vào độ dài của đầu vào.

::: theorem thm:ckts-advice (Mạch và lời khuyên) {lean="none: Mathlib chưa có mạch Boole"}
Với một tập $A \subseteq \{0, 1\}^*$, các phát biểu sau tương đương.

1. Ta có $A \in \mathrm{P/poly}$.
2. Có một tập $D \in \mathrm{P}$, một đa thức $q$ và các từ $a_0, a_1, a_2, \dots$ với $|a_n| \leq q(n)$ sao cho $x \in A \iff \langle x, a_{|x|} \rangle \in D$ với mọi từ $x$.
:::

Từ $a_n$ là [[advice-string|**lời khuyên**]] cho độ dài $n$. Khi thay $\mathrm{P}$ bằng một lớp $\mathcal{C}$, Điều kiện 2 định nghĩa lớp $\mathcal{C}/\mathrm{poly}$. Định lý cần những mạch mô phỏng một máy. Ta cắt lần chạy của máy thành những khối nhỏ giống hệt nhau.

::: lemma lem:ckts-table (Mạch của một bảng) {lean="none: Mathlib chưa có mạch Boole"}
Cho $M$ là một máy một băng của F5. Có một hằng số $c$ sao cho với mọi $n \geq 0$ và $t \geq 1$ có một mạch $C_{n,t}$ với $n$ đầu vào và không quá $c \, t^2$ cổng. Mạch này có $C_{n,t}(x) = 1$ khi và chỉ khi $M$ dừng trên $x$ sau không quá $t$ bước với một ký hiệu $1$ dưới đầu đọc. Một máy Turing tính được một mã của $C_{n,t}$ từ $1^n$ và $1^t$ trong không gian $O(\log (n + t))$.
:::

::: proof
Như trong chứng minh của @thm:phie-alternation, gọi $R(i, j)$ là ký hiệu trên ô $j$ của băng sau $i$ bước, cùng với trạng thái nếu đầu đọc ở trên ô này. Một lần chạy đã dừng thì giữ nguyên. Với $1 \leq i \leq t$ và $|j| \leq t$ ta có
$$ R(i, j) = F \big( R(i - 1, j - 1), R(i - 1, j), R(i - 1, j + 1) \big) $$
với một hàm $F$ chỉ phụ thuộc vào $M$. Trong $t$ bước, đầu đọc không rời khỏi các ô $-t, \dots, t$ của băng, nên ta có thể thay những phần tử của bảng nằm ngoài phạm vi này bằng ký hiệu trống.

Ta mã hóa mỗi phần tử của bảng bằng $w$ bit, với một hằng số $w$. Mỗi hàm của $m$ bit có một mạch: hỏi lần lượt từng bit, và ghép hai trường hợp bằng $(v \wedge a) \vee (\neg v \wedge b)$. Vậy có một hằng số $b$ sao cho một khối gồm $b$ cổng tính được $F$. Mạch có một khối cho mỗi cặp $(i, j)$ với $i \geq 1$. Ở hàng $0$, một phần tử phụ thuộc vào không quá một chữ cái của $x$, nên mỗi bit của nó là $0$, $1$, một đầu vào hoặc phủ định của một đầu vào. Cuối cùng, với mỗi phần tử của hàng $t$, một khối kiểm tra xem đầu đọc có ở đó, trong một trạng thái dừng, trên một ký hiệu $1$ hay không. Sau đó $2t$ cổng $\vee$ nối $2t + 1$ kết quả lại. Tất cả có $O(t^2)$ cổng.

Ta sắp các khối theo $i$ rồi theo $j$, và cho mọi khối cùng loại có cùng một cỡ. Khi đó số thứ tự của một cổng là một biểu thức tường minh theo $i$, $j$ và vị trí của cổng trong khối. Một máy viết mã này chỉ cần các bộ đếm cho $i$, $j$ và vị trí, và nó tính với những số có $O(\log (n + t))$ chữ số.
:::

::: proof (của @thm:ckts-advice)
*Từ mạch đến lời khuyên.* Giả sử $C_n$ có không quá $n^k + k$ cổng, và gọi $a_n$ là mã của mạch đó. Gọi $D$ là tập tất cả các từ $\langle x, a \rangle$ sao cho $a$ là mã của một mạch với $|x|$ đầu vào và mạch này có giá trị $1$ tại $x$. Tập này thuộc $\mathrm{P}$.

*Từ lời khuyên đến mạch.* Trước hết ta chèn thêm ký hiệu vào lời khuyên: thay $a_n$ bằng $a_n 1 0^{q(n) - |a_n|}$, và để $D$ bỏ qua phần cuối. Bây giờ $a_n$ có độ dài $q(n) + 1$, và $\langle x, a_n \rangle$ có độ dài $m = 2n + q(n) + 3$, chỉ phụ thuộc vào $n$. Một máy một băng quyết định $D$ trong không quá $m^k + k$ bước, với một số $k \geq 1$ nào đó. Lấy mạch $C_{m,t}$ của @lem:ckts-table với $t = m^k + k$. Mỗi chữ cái của $\langle x, a_n \rangle$ là một chữ cái của $x$ hoặc không phụ thuộc vào $x$. Vậy ta thay mỗi đầu vào của $C_{m,t}$ bằng một đầu vào $x_i$ hoặc bằng một hằng. Việc này không tốn cổng nào, và cỡ $c \, t^2$ bị chặn bởi một đa thức theo $n$.
:::

Lời khuyên có thể là từ rỗng, nên $\mathrm{P} \subseteq \mathrm{P/poly}$. Chiều ngược lại sai theo một nghĩa mạnh.

::: proposition prop:ckts-tally (Tập đơn ký hiệu) {lean="none: Mathlib chưa có mạch Boole"}
Mỗi tập đơn ký hiệu đều thuộc $\mathrm{P/poly}$. Nói riêng, $\mathrm{P/poly}$ chứa những tập mà không máy nào quyết định được.
:::

::: proof
Cho $U$ là một tập đơn ký hiệu. Nếu $1^n \in U$, gọi $C_n$ là hội của tất cả các đầu vào. Mạch này có $n - 1$ cổng với $n \geq 1$, và với $n = 0$ nó là hằng $1$. Nếu $1^n \notin U$, gọi $C_n$ là hằng $0$. Họ này quyết định $U$.

Bây giờ gọi $U$ là tập tất cả các từ $1^m$ sao cho máy có số hiệu $m$ dừng trên từ rỗng. Nếu một máy quyết định $U$, thì máy đó giải được bài toán dừng (@thm:halt-halting). Thật vậy, từ một máy và một từ $w$, ta tính được một máy làm trên từ rỗng đúng những gì máy thứ nhất làm trên $w$ (@thm:halt-smn).
:::

Vậy một cận dưới cho mạch là một phát biểu mạnh hơn một cận dưới cho máy: cận đó còn đúng cả khi mỗi độ dài được dùng một ý tưởng mới. Quy tắc tiếp theo cho phép ta nói về $\mathrm{SAT}$ thay cho toàn bộ $\mathrm{NP}$.

::: proposition prop:ckts-closure (Phép quy dẫn) {lean="none: Mathlib chưa có mạch Boole"}
Nếu $A \leq_p B$ và $B \in \mathrm{P/poly}$, thì $A \in \mathrm{P/poly}$. Vậy $\mathrm{NP} \subseteq \mathrm{P/poly}$ khi và chỉ khi $\mathrm{SAT} \in \mathrm{P/poly}$.
:::

::: proof
Giả sử một máy Turing tính phép quy dẫn $f$ trong không quá $r(n)$ bước trên các từ có độ dài $n$, với một đa thức $r$. Khi đó $|f(x)| \leq r(|x|)$. Giả sử $B$ có các lời khuyên $b_0, b_1, \dots$ như trong @thm:ckts-advice. Lời khuyên cho $A$ và độ dài $n$ là danh sách $b_0, b_1, \dots, b_{r(n)}$. Độ dài của danh sách này là đa thức theo $n$. Một máy Turing tính $f(x)$, lấy từ $b_{|f(x)|}$ trong danh sách và dùng máy cho $B$. Khẳng định thứ hai được suy ra, vì $\mathrm{SAT}$ là NP-đầy đủ.
:::

::: check chk:ckts-classes
1. Vì sao lời khuyên trong @thm:ckts-advice phụ thuộc vào $|x|$ mà không phụ thuộc vào $x$? Ta sẽ được những tập nào nếu lời khuyên được phép phụ thuộc vào $x$?
2. Đưa ra các mạch cho các độ dài $0$, $1$ và $2$ trong một họ mạch quyết định tập các từ có số chữ số $0$ bằng số chữ số $1$.
3. Trong @lem:ckts-table, cận $c \, t^2$ không chứa $n$. Điều gì xảy ra với các chữ cái của $x$ nếu $n > t + 1$?
:::
