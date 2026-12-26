---
title: "Từ máy đến mạch"
source: content/D14-computational-complexity/06-circuits/03-ckts-machines.md
source_hash: "bfe151a4"
translator: agent
reviewed_by: ""
---

## Máy nhiều băng

@lem:ckts-table biến $t$ bước thành $O(t^2)$ cổng, mặc dù mỗi bước chỉ thay đổi các ô nằm dưới các đầu đọc. Thời gian biểu của @sec:npcr-short giúp ta tránh sao chép tất cả các ô khác.

::: theorem thm:ckts-from-machines (Từ máy đến mạch) {lean="none: Mathlib chưa có máy nhiều băng và chưa có mạch Boole"}
Cho $T(n) \geq n + 1$ và $A \in \mathrm{DTIME}(T)$. Khi đó $A$ được quyết định bởi một họ mạch có $O(T(n) \log T(n))$ cổng.
:::

Ở đây $\log m$ được hiểu là ít nhất bằng $1$, như trong @def:tihi-dtime.

::: proof
Một máy quyết định $A$ trong thời gian $c \, T$ là một máy không tất định với $\delta_0 = \delta_1$. Gọi $Z$ là máy mà @lem:npcr-timetable cho từ máy đó. Cố định $n$, và gọi $L$ là số bước của $Z$ trong $c \, T(n)$ vòng đầu tiên. Khi đó $L = O(T(n) \log T(n))$, và sau $L$ bước, trạng thái của $Z$ chứa câu trả lời. Với $s = 1, \dots, L + 1$, gọi $K_s$ là ảnh tức thời của $Z$ trước bước $s$, được mã hóa bằng $w$ bit: trạng thái và các ký hiệu dưới các đầu đọc.

Vị trí của các đầu đọc trước bước $s$ chỉ phụ thuộc vào $n$ và $s$. Với $i = 1, 2$, gọi $p_i(s) < s$ là bước cuối cùng trước $s$ mà đầu đọc của băng làm việc $i$ ở trên cùng một ô như ở bước $s$. Khi đó $K_s$ là một hàm của không quá $3w + 1$ bit:

1. trạng thái là một hàm của $K_{s-1}$;
2. ký hiệu làm việc thứ $i$ là ký hiệu mà $Z$ đã ghi vào ô đó ở bước $p_i(s)$, nên ký hiệu này là một hàm của $K_{p_i(s)}$; nếu không có bước nào như vậy thì đó là ký hiệu trống;
3. ký hiệu đầu vào là một chữ cái $x_j$ với $j$ cố định, hoặc là ký hiệu trống.

Ảnh tức thời $K_1$ là một hàm của $x_1$, hoặc là hằng nếu $n = 0$. Vậy có một hằng số $b$ sao cho không quá $b$ cổng tính được $K_s$ từ các ảnh tức thời trước đó và đầu vào. Thêm không quá $b$ cổng nữa đọc câu trả lời trong $K_{L+1}$. Mạch có không quá $b (L + 2)$ cổng.
:::

Định lý không đòi hỏi $T$ dựng được, vì các mạch chỉ cần tồn tại. Một máy viết ra các mạch thì phải biết $T(n)$.

::: example ex:ckts-snapshots (Một máy có ba bước)
Một máy chấp nhận một từ $x$ có độ dài $3$ khi và chỉ khi $x_2 = 1$ và $x_1 = x_3$. Ở bước $1$, máy ghi $x_1$ vào băng làm việc và chuyển đầu đọc của băng làm việc sang phải. Ở bước $2$, máy giữ $x_2$ trong trạng thái và chuyển đầu đọc của băng làm việc trở lại. Ở bước $3$, máy thấy $x_3$ và chữ cái $x_1$ đã ghi, rồi quyết định.

Vậy $K_3$ cần trạng thái từ $K_2$, cần ký hiệu làm việc từ $K_1$, vì $p(3) = 1$, và cần chữ cái $x_3$ (@fig:ckts-snapshots). Các ảnh tức thời chứa nhiều thông tin không cần đến ở đây, và cả mạch rút lại còn hai cổng: $x_2 \wedge (x_1 \leftrightarrow x_3)$.
:::

::: figure fig:ckts-snapshots {fig=d14-ckts-snapshots width=0.85}
Mạch của máy trong @ex:ckts-snapshots. Mỗi ảnh tức thời được tính từ ảnh ngay trước nó, từ ảnh cuối cùng trước đó mà đầu đọc của băng làm việc cũng ở trên ô ấy, và từ một chữ cái của đầu vào.
:::

::: corollary cor:ckts-lower-bound (Cận dưới cho mạch tách được các lớp) {lean="none: Mathlib chưa có mạch Boole"}
Ta có $\mathrm{P} \subseteq \mathrm{P/poly}$. Nếu có một tập trong $\mathrm{NP}$ không thuộc $\mathrm{P/poly}$, thì $\mathrm{P} \neq \mathrm{NP}$.
:::

Theo @prop:ckts-closure, ta có thể lấy $\mathrm{SAT}$ làm tập này. Với mỗi $n$, hàm “công thức $x$ có độ dài $n$ có thỏa được không” là một đối tượng hữu hạn, không có máy và không có thời gian. Đó là một lý do để người ta tìm các cận dưới cho mạch.

## Bài toán giá trị của mạch

::: definition def:ckts-cvp (Bài toán giá trị của mạch, P-đầy đủ) {lean="none: Mathlib chưa có mạch Boole và chưa có các lớp không gian"}
[[circuit-value-problem|**Bài toán giá trị của mạch**]] $\mathrm{CVP}$ là tập tất cả các từ $\langle C, x \rangle$ sao cho $C$ là mã của một mạch với $|x|$ đầu vào và một đầu ra, và $C(x) = 1$. Một tập $B$ là [[p-complete-problem|**P-đầy đủ**]] nếu $B \in \mathrm{P}$ và $A \leq_{\ell} B$ với mỗi $A \in \mathrm{P}$.
:::

Các phép quy dẫn ở đây chạy trong không gian lôgarit (@def:spcx-log-reduction), vì nếu dùng $\leq_p$ thì mỗi tập trong $\mathrm{P}$ khác với $\emptyset$ và $\{0, 1\}^*$ đều sẽ là đầy đủ.

::: theorem thm:ckts-cvp (Bài toán giá trị của mạch là P-đầy đủ) {lean="none: Mathlib chưa có mạch Boole và chưa có các lớp không gian"}
Bài toán $\mathrm{CVP}$ là P-đầy đủ. Vậy $\mathrm{CVP} \in \mathrm{L}$ khi và chỉ khi $\mathrm{P} = \mathrm{L}$, và $\mathrm{CVP} \in \mathrm{NL}$ khi và chỉ khi $\mathrm{P} = \mathrm{NL}$.
:::

::: proof
Một máy Turing tính được giá trị của một mạch, lần lượt từng cổng, trong thời gian đa thức, nên $\mathrm{CVP} \in \mathrm{P}$. Cho $A \in \mathrm{P}$. Một máy một băng của F5 quyết định $A$ trong không quá $t = n^k + k$ bước trên các từ có độ dài $n$. Phép quy dẫn đưa $x$ tới $\langle C_{n,t}, x \rangle$ với mạch của @lem:ckts-table. Mã được tính trong không gian $O(\log (n + t)) = O(\log n)$, trong đó các bộ đếm tới $n$ và tới $t$ thay cho các từ $1^n$ và $1^t$. Sau đó máy chép $x$. Khẳng định cuối cùng được suy ra từ @prop:spcx-log-composition, vì $\mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{P}$.
:::

Chứng minh cố ý dùng mạch lớn hơn. Với mạch nhỏ hơn, nhờ thời gian biểu ta tính được mỗi cổng trong thời gian đa thức theo $\log T$. Điều đó không cho cận $O(\log T)$ đối với không gian. Trong bảng, số thứ tự của một cổng là một biểu thức đơn giản theo hàng và cột của cổng đó.

## Một bộ sinh thay cho các đồng xu

Một máy có đồng xu nhận một từ $x$ và một từ ngẫu nhiên $r$. Ta muốn thay $r$ bằng $G(u)$, trong đó *hạt giống* $u$ ngắn đến mức ta có thể thử mọi hạt giống. Máy phải không phân biệt được hai trường hợp. Với $x$ cố định, ánh xạ $r \mapsto M(x, r)$ là một mạch, và mạch này phụ thuộc vào $x$ như phụ thuộc vào một lời khuyên. Vậy ta đòi hỏi rằng không mạch nhỏ nào phân biệt được hai trường hợp.

::: proposition prop:ckts-generator (Một bộ sinh loại bỏ các đồng xu) {lean="none: Mathlib chưa có mạch Boole và chưa có các máy tung đồng xu"}
Cho $c, n_0 \geq 1$ là các số nguyên, và với mỗi $n \geq 1$ cho $G_n \colon \{0, 1\}^{s(n)} \to \{0, 1\}^n$ là một hàm. Giả sử:

1. ta có $s(n) \leq c \log n + c$, và một máy Turing tính được $1^{s(n)}$ từ $1^n$, và tính được $G_n(u)$ từ $1^n$ và $u$, trong thời gian đa thức theo $n$;
2. với mỗi $n \geq n_0$ và mỗi mạch $C$ với $n$ đầu vào và không quá $n$ cổng, ta có
$$ \Bigl| \Pr_{u} \bigl[ C(G_n(u)) = 1 \bigr] - \Pr_{r} \bigl[ C(r) = 1 \bigr] \Bigr| \leq \frac{1}{10} , $$ {#eq:ckts-generator}
trong đó $u$ được chọn theo phân phối đều trong $\{0, 1\}^{s(n)}$ và $r$ được chọn theo phân phối đều trong $\{0, 1\}^n$.

Khi đó $\mathrm{BPP} = \mathrm{P}$.
:::

::: proof
Cho $A \in \mathrm{BPP}$, với một máy $M$ dùng $p(n)$ đồng xu (@def:bppr-machine, @def:bppr-classes). Tập tất cả các từ $\langle x, r \rangle$ sao cho $|r| = p(|x|)$ và $M(x, r)$ chấp nhận là một tập thuộc $\mathrm{P}$. Vậy theo @lem:ckts-table có một đa thức $q$ sao cho với $|x| = n$, một mạch có không quá $q(n)$ cổng tính được câu trả lời $M(x, r)$ từ $x$ và $r$. Cố định $x$, tức là thay các đầu vào ứng với $x$ bằng các hằng. Ta được một mạch có không quá $q(n)$ cổng và có các đầu vào $r$.

Đặt $m = \max(q(n), p(n), n_0, 1)$. Ta coi mạch này là một mạch với $m$ đầu vào, chỉ dùng $p(n)$ đầu vào đầu tiên và bỏ qua các đầu vào khác. Mạch có không quá $m$ cổng, nên @eq:ckts-generator đúng cho mạch này khi thay $n$ bằng $m$. Một máy tất định duyệt qua mọi hạt giống $u \in \{0, 1\}^{s(m)}$. Với mỗi hạt giống, máy chạy $M(x, r)$, trong đó $r$ gồm $p(n)$ chữ cái đầu tiên của $G_m(u)$. Máy chấp nhận nếu hơn một nửa số lần chạy chấp nhận.

Nếu $x \in A$, thì ít nhất $\frac23$ số từ $r$ dẫn tới chấp nhận, nên ít nhất $\frac23 - \frac1{10} = \frac{17}{30} > \frac12$ số hạt giống dẫn tới chấp nhận. Nếu $x \notin A$, thì phần các hạt giống dẫn tới chấp nhận không vượt quá $\frac13 + \frac1{10} = \frac{13}{30} < \frac12$. Số hạt giống là đa thức theo $m$, và $m$ là đa thức theo $n$. Vậy $A \in \mathrm{P}$.
:::

Các mạch trong điều kiện chỉ được có không quá $n$ cổng. Như vậy là đủ, vì ta có thể dùng một từ dài hơn từ mà $M$ cần.

Những bộ sinh như vậy đến từ đâu? N. Nisan và A. Wigderson tìm ra rằng chỉ một hàm khó là đủ. Lấy $n$ tập con của tập các chữ cái của hạt giống, sao cho hai tập bất kỳ chỉ có ít chữ cái chung. Chữ cái thứ $i$ của $G_n(u)$ là giá trị của hàm khó tại các chữ cái của $u$ nằm trong tập con thứ $i$. Đó là [[nisan-wigderson-generator|**bộ sinh Nisan-Wigderson**]]. Chúng tôi phát biểu định lý mà không chứng minh [@nisanwigderson1994].

::: theorem thm:ckts-nisan-wigderson (Nisan và Wigderson) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Cho $A \in \mathrm{E}$ và $\varepsilon > 0$. Giả sử với mọi $n$ đủ lớn, mỗi mạch với $n$ đầu vào và không quá $2^{\varepsilon n}$ cổng trả lời đúng câu hỏi “$x \in A$” cho không quá $\bigl( \frac12 + 2^{-\varepsilon n} \bigr) 2^n$ từ $x$ có độ dài $n$. Khi đó có một bộ sinh với các tính chất của @prop:ckts-generator. Vậy $\mathrm{BPP} = \mathrm{P}$.
:::

Ở đây hàm khó trên phần lớn các đầu vào. R. Impagliazzo và Wigderson thay điều kiện này bằng một điều kiện về đầu vào xấu nhất [@impagliazzowigderson1997].

::: theorem thm:ckts-impagliazzo-wigderson (Impagliazzo và Wigderson) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Cho $A \in \mathrm{E}$ và $\varepsilon > 0$. Giả sử với mọi $n$ đủ lớn, mỗi mạch quyết định $A$ cho các từ có độ dài $n$ đều có nhiều hơn $2^{\varepsilon n}$ cổng. Khi đó $\mathrm{BPP} = \mathrm{P}$.
:::

Cụm từ “với mọi $n$ đủ lớn” là quan trọng. Nếu điều kiện chỉ đúng với vô hạn số $n$, thì ta chỉ biết rằng bộ sinh là tốt cho vô hạn độ dài, và không thể dùng @prop:ckts-generator cho các độ dài khác. Cuốn sách này không chứng minh điều kiện đó cho bất kỳ tập nào trong $\mathrm{E}$. Mục tiếp theo chỉ cho thấy rằng phần lớn các hàm cần nhiều cổng như vậy.

::: check chk:ckts-machines
1. Trong @ex:ckts-snapshots, mỗi ảnh tức thời $K_1$, $K_2$ và $K_3$ phụ thuộc vào những chữ cái nào?
2. Vì sao chứng minh của @prop:ckts-generator không còn đúng nếu thay $\frac{1}{10}$ bằng $\frac16$? Những hằng số nào dùng được nếu trước hết ta làm cho xác suất sai của $M$ nhỏ đi?
3. Một bộ sinh có $s(n) = 3 \log n$ với $n$ là lũy thừa của $2$. Máy của @prop:ckts-generator chạy bao nhiêu lần với $m = 1024$?
:::
