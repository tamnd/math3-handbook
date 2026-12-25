---
title: "Thời gian không tất định"
source: content/D14-computational-complexity/01-time-hierarchy/06-tihi-ntime.md
source_hash: "d4a1feb4"
translator: agent
reviewed_by: ""
---

D12 đã định nghĩa $\mathrm{NP}$ bằng các chứng chỉ. Các máy biết đoán cũng cho đúng lớp đó.

::: definition def:tihi-ntime (Thời gian không tất định) {lean="none: Mathlib chưa có thời gian không tất định"}
Một *máy không tất định* $N$ là một máy như trong @def:tihi-machine với hai hàm chuyển $\delta_0$ và $\delta_1$. Ở mỗi bước máy có thể dùng hàm nào cũng được. Một từ $b_1 b_2 \dots b_t$ trên $\{0, 1\}$ cố định các lựa chọn của $t$ bước đầu tiên. Mỗi dãy lựa chọn cho một *nhánh* của $N$ trên $x$, và nhánh này kết thúc khi $N$ dừng. Ở một bước mà $\delta_0$ và $\delta_1$ cho kết quả như nhau, cả hai lựa chọn cho cùng một nhánh. Máy $N$ *chấp nhận* $x$ nếu có ít nhất một nhánh dừng ở $q_{\mathrm{acc}}$.

Máy $N$ quyết định $A$ *trong thời gian* $T$ nếu mỗi nhánh trên mỗi đầu vào có độ dài $n$ dừng sau không quá $T(n)$ bước, và $N$ chấp nhận đúng các từ $x \in A$. [[ntime-class|**Lớp NTIME**]]$(T)$ là lớp mọi tập mà một máy không tất định quyết định trong thời gian $c \, T$ với một hằng số $c$. Ngoài ra, đặt $\mathrm{NE} = \bigcup_{c \geq 1} \mathrm{NTIME}(2^{cn})$ và $\mathrm{NEXP} = \bigcup_{k \geq 1} \mathrm{NTIME}(2^{n^k})$.
:::

Mô tả của một máy không tất định liệt kê cả hai bảng. Mã và số thứ tự được hiểu như trong @sec:tihi-machines, và $N_\alpha$ và $N_i$ là các máy không tất định có mã $\alpha$ và có số thứ tự $i$.

Trường hợp $\delta_0 = \delta_1$ cho $\mathrm{DTIME}(T) \subseteq \mathrm{NTIME}(T)$. Nếu $T$ dựng được theo thời gian, một máy tất định có thể thử lần lượt mọi từ lựa chọn có độ dài $c \, T(n)$. Vậy $\mathrm{NTIME}(T) \subseteq \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, T})$.

::: proposition prop:tihi-np (NP bằng cách đoán) {lean="none: Mathlib chưa có lớp NP"}
Ta có $\mathrm{NP} = \bigcup_{k \geq 1} \mathrm{NTIME}(n^k)$.
:::

::: proof
Cho $V$ là một bộ kiểm chứng cho $A$ với đa thức $p$ (@def:npc-verifier). Một máy không tất định đếm tới $p(n)$ trên một đồng hồ và trong khi đó đoán một từ $y$ có độ dài không quá $p(n)$. Sau đó nó chạy $V$ trên $(x, y)$. Mỗi nhánh mất thời gian đa thức, và có một nhánh chấp nhận khi và chỉ khi $x$ có một chứng chỉ. Ngược lại, giả sử $N$ quyết định $A$ trong thời gian đa thức. Từ lựa chọn của một nhánh chấp nhận là một chứng chỉ, và bộ kiểm chứng chạy $N$ theo từ này.
:::

Hai câu trả lời không đối xứng với nhau. Một nhánh chấp nhận là đủ để $N$ chấp nhận, nhưng $N$ chỉ bác bỏ khi mọi nhánh đều bác bỏ.

## Đoán một bản ghi rồi kiểm tra

Với các máy tất định, việc chỉ dùng hai băng tốn một thừa số $\log T$. Một máy biết đoán không phải trả giá này. Nó đoán một bản ghi đầy đủ của một lần chạy, rồi kiểm tra bản ghi này lần lượt cho từng băng.

::: lemma lem:tihi-two-tape-ntime (Hai băng là đủ để đoán) {lean="none: Mathlib chưa có những máy như vậy"}
1. Với mỗi máy không tất định $N$ có một hằng số $c$ và một máy không tất định $N'$ có hai băng làm việc chấp nhận đúng những từ mà $N$ chấp nhận. Nếu $N$ chấp nhận $x$ trên một nhánh có $t$ bước, thì $N'$ chấp nhận $x$ trên một nhánh có không quá $c \, (t + 1)$ bước.
2. Có một máy không tất định $V$ với một số băng làm việc cố định chấp nhận $\langle \alpha, x \rangle$ khi và chỉ khi $\alpha$ là một mã của một máy không tất định $N_\alpha$ chấp nhận $x$. Có một hằng số $c$, và với mỗi mô tả $u$ có một hằng số $c_u$ dùng chung cho mọi mã $\alpha = u10^j$, như sau. Nếu $N_\alpha$ chấp nhận $x$ trên một nhánh có $t$ bước, thì $V$ chấp nhận $\langle \alpha, x \rangle$ trên một nhánh có không quá $c \, |\alpha| + c_u (t + 1)$ bước.
:::

::: proof
1. Giả sử $N$ có $k$ băng làm việc. Với một bước của $N$, một *mục ghi* gồm trạng thái, $k + 1$ ký hiệu dưới các đầu đọc, và lựa chọn $0$ hoặc $1$.

*Đoán.* Nếu trạng thái bắt đầu là $q_{\mathrm{acc}}$, thì $N'$ chấp nhận ngay. Nếu không, nó đoán một dãy hữu hạn các mục ghi và viết chúng lên băng thứ nhất, mỗi ô một mục ghi. Nó dùng trạng thái của mình để kiểm tra rằng $\delta_0$ hoặc $\delta_1$ dẫn từ mỗi mục ghi tới trạng thái của mục ghi tiếp theo. Mục ghi đầu tiên phải có trạng thái bắt đầu, và mục ghi cuối cùng phải dẫn tới $q_{\mathrm{acc}}$.

*Kiểm tra các băng làm việc.* Với mỗi $j = 1, \dots, k$, máy đi qua bản ghi từ đầu. Băng thứ hai đóng vai băng làm việc thứ $j$ của $N$, trên một rãnh riêng vẫn còn trống. Với mỗi mục ghi, $N'$ so sánh ký hiệu dưới đầu đọc thứ hai của nó với ký hiệu đã đoán cho băng $j$. Nếu hai ký hiệu khác nhau, nhánh này bác bỏ. Nếu không, máy viết và dịch như mục ghi nói.

*Kiểm tra băng đầu vào.* Máy $N'$ đi qua bản ghi một lần nữa, dịch đầu đọc của chính nó trên băng đầu vào như các mục ghi nói, và so sánh các chữ cái.

Nếu mọi phép kiểm tra đều thành công, thì mỗi mục ghi có đúng các ký hiệu mà $N$ thấy ở bước đó, nên bản ghi là một nhánh chấp nhận của $N$. Ngược lại, bản ghi của một nhánh chấp nhận vượt qua mọi phép kiểm tra. Việc đoán, mỗi phép kiểm tra và mỗi lần quay về trên băng thứ nhất mất không quá $t + 1$ bước, tổng cộng không quá $(2k + 4)(t + 1)$.

2. Máy $V$ làm như vậy, nhưng một mục ghi là một từ, và $V$ tra các bước trong $u$ trên một băng thứ ba. Các ô của băng được mô phỏng là các bản ghi ngắn trên băng thứ hai, như trong chứng minh của @cor:tihi-universal. Một băng thứ tư đếm các băng $j$ và đo các bản ghi ngắn này. Trong phép kiểm tra băng đầu vào còn một điểm nữa. Máy $V$ đọc $x$ bên trong đầu vào của chính nó, và chữ cái ở bên trái $x$ không phải là ký hiệu trống. Vì vậy một đầu đọc trên một rãnh vẫn còn trống của băng thứ hai dịch cùng với đầu đọc của băng đầu vào, và một dấu trên rãnh này chỉ ra ô $0$ của $x$. Khi đầu đọc này ở trên dấu đó, $V$ coi ký hiệu là ký hiệu trống, và một bước dịch sang trái không có tác dụng. Vậy chi phí của mỗi bước của $N_\alpha$ chỉ phụ thuộc vào $u$. Việc tìm hai phần của đầu vào mất $O(|\alpha|)$ bước.
:::

Các máy $N'$ và $V$ có những nhánh mà trên đó việc đoán không bao giờ kết thúc. Một đồng hồ như trong @lem:tihi-clock loại bỏ những nhánh này.

## Vì sao đường chéo không dùng trực tiếp được

Cho $V$ thay chỗ của $U$ trong chứng minh của @thm:tihi-time-hierarchy. Máy đường chéo phải chấp nhận $w$ nếu không nhánh nào của $N_w$ chấp nhận $w$. Một lần đoán có thể xác nhận rằng có một nhánh chấp nhận, nhưng không xác nhận được rằng không nhánh nào chấp nhận. Nếu mỗi nhánh đổi câu trả lời của nó, thì máy chấp nhận mỗi khi có một nhánh bác bỏ, và đó là một tập khác. Việc thử mọi nhánh mất thời gian $2^{O(f(n))}$, lớn hơn $g(n)$ rất nhiều.

S. A. Cook tìm ra cách đầu tiên để tránh khó khăn này vào năm 1973 [@cook1973a]. Chứng minh dưới đây là của L. Fortnow và R. Santhanam [@fortnowsanthanam2011]. Máy đường chéo của chứng minh này chép cách trả lời của $N_i$ từ các từ dài hơn sang các từ ngắn hơn, và nó chỉ làm ngược lại trên những từ dài nhất. Những từ này chứa các lựa chọn của một nhánh, nên trên những từ đó máy có đủ thời gian.

::: theorem thm:tihi-ntime-hierarchy (Phân cấp cho thời gian không tất định) {lean="none: Mathlib chưa có thời gian không tất định"}
Giả sử $f$ và $g$ dựng được theo thời gian, $f$ không giảm, và $f(n + 1) = o(g(n))$. Khi đó $\mathrm{NTIME}(f) \subsetneq \mathrm{NTIME}(g)$.
:::

Chứng minh dùng các từ có dạng
$$ x = 1^i \, 0 \, 1^m \, 0 \, w \qquad (i \geq 1, \ m \geq 1, \ w \in \{0, 1\}^*) . $$ {#eq:tihi-lazy-word}
Số $i$ chọn máy không tất định $N_i$ có mã là từ thứ $i$, số $m$ làm cho từ dài ra, và $w$ là một danh sách các lựa chọn. Gọi $y = 1^i 0 1^m 0$ là *gốc* của $x$, gọi $h = i + m + 2$ là độ dài của gốc, và đặt $L = i \cdot f(h)$. Các từ $yw$ với $|w| \leq L$ tạo thành một cây nhị phân có chiều cao $L$, như trong @fig:tihi-lazy. Các lá là mọi từ lựa chọn cho $L$ bước của $N_i$ trên gốc.

::: figure fig:tihi-lazy {fig=d14-tihi-lazy width=0.9}
Cây các từ $yw$ phía dưới một gốc $y$, ở đây với $L = 3$. Ở một từ bên trong cây, tập $B$ trả lời “có” khi và chỉ khi máy $N_i$ chấp nhận cả hai từ ngay dưới từ đó. Ở một lá $yw$, tập $B$ trả lời “có” khi và chỉ khi nhánh của $N_i$ trên gốc $y$ với các lựa chọn $w$ không chấp nhận. Nếu $N_i$ quyết định $B$, thì gốc trả lời “có” khi và chỉ khi mọi lá trả lời “có”, tức là khi và chỉ khi $N_i$ bác bỏ gốc.
:::

::: proof
Vì $f$ không giảm, ta có $f(n) \leq f(n + 1) = o(g(n))$. Vậy $\mathrm{NTIME}(f) \subseteq \mathrm{NTIME}(g)$. Ta dựng một tập $B$ thuộc lớp thứ hai mà không thuộc lớp thứ nhất.

*Máy $D$.* Trên một đầu vào $x$ có độ dài $n$, trước hết máy không tất định $D$ tính $\operatorname{bin}(g(n))$ và cho một đồng hồ chạy. Sau $g(n)$ bước của công việc dưới đây, mỗi nhánh chưa dừng sẽ bác bỏ.

1. Nếu $x$ không có dạng @eq:tihi-lazy-word, bác bỏ. Nếu có, tìm $i$, $m$ và $w$, mã $\alpha$ của $N_i$, độ dài $h$ của gốc, và số $L = i \cdot f(h)$.
2. Nếu $|w| < L$, chạy $V$ trên $\langle \alpha, x0 \rangle$, rồi chạy $V$ trên $\langle \alpha, x1 \rangle$. Chấp nhận nếu cả hai lần chạy đều chấp nhận.
3. Nếu $|w| \geq L$, chép gốc $y$ sang một băng làm việc, với một ô trống được đánh dấu ở mỗi phía, và dùng băng này làm băng đầu vào của $N_i$. Các dấu chặn đầu đọc lại như hai đầu của băng đầu vào. Đoán bản ghi của nhánh của $N_i$ trên $y$ trong đó các lựa chọn là các chữ cái của $w$. Bản ghi kết thúc khi $N_i$ dừng hoặc khi $w$ đã dùng hết. Kiểm tra bản ghi như trong chứng minh của @lem:tihi-two-tape-ntime. Nếu một phép kiểm tra thất bại, bác bỏ. Nếu bản ghi đúng, chấp nhận nếu bản ghi không kết thúc ở $q_{\mathrm{acc}}$, và bác bỏ nếu nó kết thúc ở đó.

Gọi $B$ là tập các từ mà $D$ chấp nhận. Đồng hồ nằm trong $D$, nên $B \in \mathrm{NTIME}(g)$, dù các máy $N_i$ làm gì. Trong Bước 3 có đúng một bản ghi là đúng với $y$ và $w$ cho trước. Vậy đúng một nhánh của $D$ vượt qua các phép kiểm tra, và nhánh này có thể cho câu trả lời ngược lại.

*Có đủ thời gian không?* Cố định $i$, và cho $c$ là một hằng số. Ta khẳng định rằng đồng hồ đủ dài với mọi $m$ từ một $m_0$ nào đó trở đi và mọi $w$ với $|w| \leq L$. Với Bước 2, ta chỉ khẳng định điều này nếu $N_i$ chấp nhận mỗi từ $x0$ và $x1$ trên một nhánh có không quá $c \, f(n + 1)$ bước.

- *Bước 1.* Các số $i$, $m$ và $|w|$ được đếm trong $O(n)$ bước. Việc tính giá trị $f(h)$ mất $O(f(h))$ bước, và $f(h) \leq f(n + 1)$ vì $h \leq n$ và $f$ không giảm. Phép nhân với $i$ và phép so sánh với $|w|$ đều ngắn. Tất cả là $O(n + f(n + 1))$.
- *Bước 2.* Các từ $x0$ và $x1$ có độ dài $n + 1$. Theo @lem:tihi-two-tape-ntime, hai nhánh chấp nhận của $V$ mất $O(f(n + 1))$ bước, vì $i$ cố định.
- *Bước 3.* Việc chép $y$ mất $O(n)$ bước. Bản ghi có không quá $n$ mục ghi, và việc kiểm tra mỗi mục ghi tốn không quá một hằng số, vì $i$ cố định. Tổng là $O(n)$.

Ta có $f(n + 1) \geq n + 2$, nên cả ba chi phí đều là $O(f(n + 1)) = o(g(n))$, với các hằng số chỉ phụ thuộc vào $i$ và $c$. Vì $n \geq m$, điều này chứng minh khẳng định.

*Không máy nào quyết định $B$ trong thời gian $O(f)$.* Giả sử có một máy không tất định $N$ quyết định $B$ và mỗi nhánh của $N$ trên mỗi từ có độ dài $n$ có không quá $c \, f(n)$ bước. Máy $N$ có vô hạn số thứ tự $i$, vì mã của nó có thể có bao nhiêu chữ số không ở cuối cũng được. Lấy một $i \geq c$ với $N_i = N$, rồi lấy $m \geq m_0$ ứng với $i$ và $c$ này. Đặt $y = 1^i 0 1^m 0$, $h = |y|$ và $L = i \cdot f(h)$. Thời gian là đủ, nên $D$ làm đúng những gì các bước nói:

- với $|w| < L$, ta có $yw \in B$ khi và chỉ khi $yw0 \in B$ và $yw1 \in B$, vì $N$ quyết định $B$;
- với $|w| = L$, ta có $yw \in B$ khi và chỉ khi nhánh của $N$ trên $y$ với các lựa chọn $w$ không chấp nhận.

Theo khẳng định thứ nhất với $|w| = L - 1, L - 2, \dots, 0$, gốc $y$ thuộc $B$ khi và chỉ khi mọi từ $yw$ với $|w| = L$ thuộc $B$. Theo khẳng định thứ hai, điều này có nghĩa là không nhánh nào của $N$ trên $y$ chấp nhận trong vòng $L$ bước. Nhưng $L \geq c \, f(h)$, nên mỗi nhánh của $N$ trên $y$ dừng trong vòng $L$ bước. Vậy $y \in B$ khi và chỉ khi $N$ không chấp nhận $y$. Nhưng $N$ quyết định $B$, mâu thuẫn.
:::

Ở đây có hai đồng hồ. Máy $D$ dừng sau $g(|x|)$ bước, trong đó $x$ là đầu vào của chính nó, còn $L$ chặn lần chạy của $N_i$ trên gốc ngắn hơn. Điều kiện $f(n+1) = o(g(n))$ đến từ Bước 2. Điều kiện này không có lôgarit, vì $V$ tốn ít thời gian hơn $U$.

::: example ex:tihi-lazy (Cây với $f(n) = n^2$)
Cho $f(n) = n^2$ và $g(n) = n^3$. Với $i = m = 1$, gốc là $1010$ với $h = 4$, và $L = 1 \cdot 4^2 = 16$. Vậy cây có $2^{16} = 65\,536$ lá, có độ dài $20$. Với $i = 3$ và $m = 4$, gốc là $1110\,11110$ với $h = 9$, và $L = 3 \cdot 9^2 = 243$. Các lá có độ dài $252$, nên mỗi lá có chỗ cho toàn bộ một nhánh của $N_3$ trên gốc.
:::

::: corollary cor:tihi-np-nexp (NP khác NEXP) {lean="none: Mathlib chưa có thời gian không tất định"}
Ta có $\mathrm{NP} \subsetneq \mathrm{NEXP}$. Chính xác hơn, $\mathrm{NTIME}(2^n) \subsetneq \mathrm{NTIME}(4^n)$.
:::

::: proof
Cả hai cận đều dựng được theo thời gian, và $2^{n+1} = o(4^n)$. Vậy @thm:tihi-ntime-hierarchy tách hai lớp này. Theo @prop:tihi-np ta có $\mathrm{NP} \subseteq \mathrm{NTIME}(2^n)$, và $\mathrm{NTIME}(4^n) \subseteq \mathrm{NEXP}$.
:::

Chứng minh này cũng tương đối hóa được: $D$ chạy các máy khác và kiểm tra các bản ghi.

::: check chk:tihi-ntime
1. Một máy đoán một từ $y$ với $|y| = |x|$, mỗi lần đoán một chữ cái, và so sánh từ này với $x$. Máy có bao nhiêu nhánh trên một đầu vào có độ dài $n$? Bao nhiêu nhánh chấp nhận?
2. Vì sao $f$ phải dựng được theo thời gian trong @thm:tihi-ntime-hierarchy, mà không cần như vậy trong @thm:tihi-time-hierarchy?
3. Trong @ex:tihi-lazy, các lá dài bao nhiêu với $i = 2$ và $m = 1$?
:::
