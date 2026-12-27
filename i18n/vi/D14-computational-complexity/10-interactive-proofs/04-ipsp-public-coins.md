---
title: "Đồng xu công khai"
source: content/D14-computational-complexity/10-interactive-proofs/04-ipsp-public-coins.md
source_hash: "c3e7ae3f"
translator: agent
reviewed_by: ""
---

## Arthur và Merlin

L. Babai đã đặt tên cho hai người chơi khi các đồng xu là công khai [@babai1985]. Vua Arthur tung các đồng xu và có thời gian đa thức. Phù thủy Merlin tính được mọi thứ, và có thể nói dối. Trong một [[public-coin-protocol|**giao thức với đồng xu công khai**]], mỗi thông điệp của Arthur gồm tất cả các đồng xu mà Arthur đã tung kể từ thông điệp trước của mình. Sau thông điệp cuối cùng, một máy tất định đọc đầu vào và mọi thông điệp rồi quyết định trong thời gian đa thức. Vậy Merlin biết mọi đồng xu đã qua của Arthur, và không biết đồng xu nào sắp tới.

Hai thứ tự của hai thông điệp cho hai lớp.

::: definition def:ipsp-am (MA và AM) {lean="none: Mathlib chưa có các lớp được định nghĩa bằng đồng xu"}
Cho $A$ là một tập, $q$ là một đa thức với $q(n) \geq 1$, và $D \in \mathrm{P}$. Với một đầu vào $x$ có độ dài $n$, cho $r$ có phân phối đều trong $\{0, 1\}^{q(n)}$, và cho $y$ chạy qua $\{0, 1\}^{q(n)}$.

1. Tập $A$ thuộc [[merlin-arthur-class|**lớp MA**]] nếu với một $q$ và một $D$ nào đó: với $x \in A$ có một $y$ thỏa mãn $\Pr_r[\langle x, r y \rangle \in D] \geq \frac23$, và với $x \notin A$ mỗi $y$ đều có $\Pr_r[\langle x, r y \rangle \in D] \leq \frac13$.
2. Tập $A$ thuộc [[arthur-merlin-class|**lớp AM**]] nếu với một $q$ và một $D$ nào đó: xác suất theo $r$ để có một $y$ với $\langle x, r y \rangle \in D$ ít nhất là $\frac23$ khi $x \in A$, và nhiều nhất là $\frac13$ khi $x \notin A$.
:::

Trong $\mathrm{MA}$, Merlin viết trước, rồi Arthur kiểm tra thông điệp bằng các đồng xu. Trong $\mathrm{AM}$, Arthur gửi các đồng xu trước, nên $y$ của Merlin có thể phụ thuộc vào $r$. Ta nói rằng $y$ là *tốt cho* $r$ nếu $\langle x, ry \rangle \in D$. Các từ $r$ và $y$ cũng có thể có hai độ dài đa thức khác nhau: viết thêm chữ cái vào từ ngắn hơn cho đủ độ dài, và cho $D$ bỏ qua các chữ cái viết thêm. Nếu Arthur bỏ qua các đồng xu của mình, ta được $\mathrm{NP} \subseteq \mathrm{MA}$, và nếu Arthur bỏ qua thông điệp của Merlin, ta được $\mathrm{BPP} \subseteq \mathrm{MA}$. Cả hai lớp đều là tập con của $\mathrm{IP}$. Với $\mathrm{AM}$, bộ kiểm chứng gửi các đồng xu của mình làm câu hỏi. Với $\mathrm{MA}$, bộ kiểm chứng đặt một câu hỏi rỗng rồi kiểm tra câu trả lời bằng các đồng xu của mình.

::: lemma lem:ipsp-votes (Sai số nhỏ) {lean="none: một mệnh đề về các lớp có đồng xu"}
Cho $s$ là một đa thức với $s(n) \geq 1$. Mỗi tập trong $\mathrm{MA}$ hoặc $\mathrm{AM}$ có một giao thức cùng loại với sai số nhiều nhất là $2^{-s(n)}$. Với $\mathrm{MA}$, độ dài của $y$ không thay đổi.
:::

::: proof
Arthur dùng $t = 18 s(n)$ từ độc lập $r_1, \dots, r_t$ gồm các kết quả tung và đếm phiếu. Trong $\mathrm{MA}$, cùng một $y$ được kiểm tra với cả $t$ từ. Trong $\mathrm{AM}$, Merlin trả lời bằng $y_1, \dots, y_t$, và phiếu thứ $i$ là “có” nếu $y_i$ tốt cho $r_i$. Merlin tốt nhất được phiếu “có” với đúng những $i$ mà có một từ tốt, và $t$ biến cố này là độc lập, vì biến cố thứ $i$ chỉ phụ thuộc vào $r_i$. Trong cả hai trường hợp, theo @thm:hoeffding, tỉ lệ phiếu “có” lệch khỏi kỳ vọng của tỉ lệ này từ $\frac16$ trở lên về phía sai với xác suất nhiều nhất là $e^{-2t/36} = e^{-s(n)}$. (Chấp nhận nếu tỉ lệ này lớn hơn $\frac12$.)
:::

## Thứ tự của các thông điệp

::: theorem thm:ipsp-am-pi-two (Babai) {lean="none: Mathlib chưa có các lớp như vậy và chưa có hệ phân cấp đa thức"}
Ta có $\mathrm{MA} \subseteq \mathrm{AM} \subseteq \Pi_2^p$.
:::

Ý tưởng cho bao hàm thứ nhất: một bên chứng minh gian dối có lợi hơn nếu thấy $r$ trước, nhưng chỉ có $2^{q}$ thông điệp, và một sai số nhỏ hơn $2^{-q}$ đủ để bù cho tất cả các thông điệp đó. Với bao hàm thứ hai, ta dùng các phép tịnh tiến của một tập, như trong @thm:bppr-sigma-two.

::: proof
*MA là tập con của AM.* Cho $A \in \mathrm{MA}$, và gọi $q = q(n)$ là độ dài của $y$. Theo @lem:ipsp-votes, có thể giả sử sai số nhiều nhất là $2^{-q-2}$. Bây giờ Arthur gửi các đồng xu $r$ trước. Với $x \in A$, từ $y$ của giao thức cũ tốt cho $r$ với xác suất ít nhất là $1 - 2^{-q-2} \geq \frac34$. Với $x \notin A$, mỗi $y$ cố định tốt cho $r$ với xác suất nhiều nhất là $2^{-q-2}$. Theo cận hợp trên tất cả $2^q$ từ, xác suất để có một $y$ nào đó tốt cho $r$ nhiều nhất là $\frac14$.

*AM là tập con của $\Pi_2^p$.* Cho $A \in \mathrm{AM}$ với một giao thức dùng $p = p(n) \geq 1$ đồng xu. Với $90p$ phiếu, giao thức có $m = 90p^2$ đồng xu, và sai số nhiều nhất là $e^{-5p} < \frac1m$, như trong @thm:bppr-sigma-two. Gọi $S_x \subseteq \{0, 1\}^m$ là tập các $r$ mà có một $y$ tốt cho $r$. Ta khẳng định rằng
$$ x \in A \iff \forall u_1, \dots, u_m \; \exists r, y_1, \dots, y_m : \; y_i \text{ tốt cho } r \oplus u_i \text{ với mọi } i \leq m , $$ {#eq:ipsp-pi-two}
trong đó mọi $u_i$ và $r$ có độ dài $m$. Phần sau các lượng từ được quyết định trong thời gian đa thức. Vậy khẳng định này cho $A \in \Pi_2^p$, sau khi mọi khối được đưa về cùng một độ dài (@prop:phie-rules).

Cho $x \in A$, và cho trước $u_1, \dots, u_m$. Với $r$ ngẫu nhiên, mỗi từ $r \oplus u_i$ có phân phối đều, nên từ này không thuộc $S_x$ với xác suất nhỏ hơn $\frac1m$. Theo cận hợp, có một $r$ sao cho cả $m$ từ $r \oplus u_i$ đều thuộc $S_x$. Lấy một $y_i$ tốt cho mỗi từ đó.

Cho $x \notin A$. Khi đó $S_x$ có ít hơn $\frac{2^m}{m}$ phần tử. Chọn ngẫu nhiên $u_1, \dots, u_m$. Với một $r$ cố định, cả $m$ từ $r \oplus u_i$ đều thuộc $S_x$ với xác suất nhỏ hơn $m^{-m}$. Có $2^m$ từ $r$, và $2^m m^{-m} < 1$. Vậy có $u_1, \dots, u_m$ sao cho không có $r$ nào mà mọi từ tịnh tiến của $r$ đều thuộc $S_x$, và vế phải của @eq:ipsp-pi-two sai.
:::

@fig:ipsp-classes cho thấy các lớp này cùng với $\mathrm{IP}$. Bằng cách thay đổi giao thức, ta đạt được tính đầy đủ với xác suất $1$ đối với $\mathrm{MA}$ (@exr:ipsp-perfect), và khi đó ta cũng suy ra $\mathrm{MA} \subseteq \Sigma_2^p$.

::: figure fig:ipsp-classes {fig=d14-ipsp-classes width=0.9}
Các lớp của chương này. Một đoạn thẳng đi từ một lớp lên một lớp chứa lớp đó. Mọi bao hàm này đều có chứng minh trong cuốn sách này.
:::

## Số vòng không đổi

Nhiều thông điệp hơn, chẳng hạn theo thứ tự AMAM, không cho thêm tập nào. Babai và S. Moran đã chứng minh điều này [@babaimoran1988].

::: theorem thm:ipsp-babai-moran (Babai, Moran) {lean="none: một mệnh đề về các trò chơi có đồng xu"}
Cho $k$ là một hằng số. Nếu một tập có một giao thức với đồng xu công khai và $k$ thông điệp, với xác suất $\frac23$ ở tính đầy đủ và sai số $\frac13$ ở tính đúng đắn, thì tập đó thuộc $\mathrm{AM}$.
:::

Ý tưởng là phép đổi chỗ giữa MA và AM, dùng ở bên trong một trò chơi dài hơn (@fig:ipsp-swap). Phần còn lại của trò chơi sau một phép đổi chỗ phải được chơi trong nhiều bản sao. Ở giữa một trò chơi ta không thể nói về sai số, nên ta làm việc với kỳ vọng của một điểm số.

::: figure fig:ipsp-swap {fig=d14-ipsp-swap width=1}
Một phép đổi chỗ. Trong thứ tự AMAM, thông điệp thứ hai và thông điệp thứ ba đổi chỗ cho nhau. Arthur gửi $l$ từ thay cho một từ, và Merlin chơi phần cuối $l$ lần. Các thông điệp cạnh nhau của cùng một người chơi trở thành một thông điệp.
:::

*Trò chơi có điểm số.* Khi một trò chơi kết thúc, một máy tất định tính từ $x$ và mọi thông điệp, trong thời gian đa thức, một số hữu tỉ giữa $0$ và $1$, gọi là *điểm số*. *Giá trị* của trò chơi là kỳ vọng của điểm số nếu Merlin chơi tốt nhất: đi ngược từ cuối, lấy trung bình theo các từ của Arthur và lấy giá trị lớn nhất theo các từ của Merlin. Một giao thức là một trò chơi với các điểm số $0$ và $1$, và giá trị của giao thức là xác suất chấp nhận lớn nhất.

::: lemma lem:ipsp-copies (Các trò chơi độc lập) {lean="none: một mệnh đề về các trò chơi có đồng xu"}
Chơi $l$ trò chơi cùng một lúc, với các đồng xu độc lập, và lấy điểm số là trung bình của $l$ điểm số. Khi đó giá trị là trung bình của $l$ giá trị. Vậy với $l$ bản sao của một trò chơi, giá trị này là giá trị của một bản sao.
:::

::: proof
Đi ngược từ cuối. Kỳ vọng của điểm số là một tổng gồm $l$ số hạng, và số hạng thứ $j$ chỉ phụ thuộc vào các thông điệp của trò chơi thứ $j$. Trung bình theo các từ độc lập được lấy trong từng số hạng. Khi lấy giá trị lớn nhất theo $(y^1, \dots, y^l)$ của một tổng mà số hạng thứ $j$ chỉ phụ thuộc vào $y^j$, ta được tổng của các giá trị lớn nhất. Vậy tổng giữ nguyên dạng này cho đến thông điệp đầu tiên.
:::

::: proof {of=thm:ipsp-babai-moran}
*Một phép đổi chỗ.* Xét một trò chơi trong đó Merlin gửi $y$ có $q$ chữ cái, sau đó Arthur gửi $r$, và tiếp theo là phần còn lại của trò chơi. Gọi $g(y, r) \in [0, 1]$ là giá trị của phần còn lại. Giá trị của cả trò chơi là $v = \max_y \mathbb{E}_r \, g(y, r)$. Trong trò chơi mới, Arthur gửi các từ độc lập $r^1, \dots, r^l$, rồi Merlin gửi một từ $y$, và sau đó hai người chơi phần còn lại $l$ lần cùng một lúc, bản sao thứ $j$ tiếp sau $y$ và $r^j$. Điểm số là trung bình. Theo @lem:ipsp-copies, giá trị mới là
$$ v' = \mathbb{E}_{r^1, \dots, r^l} \, \max_y \, \frac1l \sum_{j=1}^{l} g(y, r^j) . $$
Nếu Merlin dùng $y$ tốt nhất của trò chơi cũ, Merlin được kỳ vọng $v$. Vậy $v' \geq v$. Với một $y$ cố định, các số hạng $g(y, r^j)$ là độc lập, thuộc $[0, 1]$ và có kỳ vọng nhiều nhất là $v$. Theo @thm:hoeffding, trung bình của các số hạng này lớn hơn $v + \delta$ với xác suất nhiều nhất là $e^{-2 \delta^2 l}$. Theo cận hợp trên mọi $y$, và vì các điểm số nhiều nhất là $1$,
$$ v \leq v' \leq v + \delta + 2^q e^{-2 \delta^2 l} . $$ {#eq:ipsp-exchange}
Nếu có các thông điệp khác trước $y$, điều này đúng với mỗi giá trị của các thông điệp đó, và do đó đúng với các trung bình và các giá trị lớn nhất theo chúng.

*Mọi phép đổi chỗ.* Thêm các thông điệp rỗng sao cho thứ tự là AMAM...AM với $2j$ thông điệp, trong đó $j$ là một hằng số. Nếu $j \geq 2$, thì đổi chỗ thông điệp $2$ và thông điệp $3$. Bây giờ các thông điệp $1$ và $2$ là của Arthur, còn các thông điệp $3$ và $4$ là của Merlin. Gộp chúng lại theo từng người. Trò chơi mới có $2j - 2$ thông điệp. Sau $j - 1$ phép đổi chỗ, thứ tự là AM.

Trong mỗi phép đổi chỗ, gọi $q$ là độ dài hiện tại của thông điệp $2$, và đặt $\delta = \frac{1}{24j}$ và $l = 288 j^2 \, (q + \lceil \log 24j \rceil)$. Khi đó $2 \delta^2 l \geq q + \log 24j$, nên số hạng cuối cùng trong @eq:ipsp-exchange nhiều nhất là $\delta$. Tất cả các phép đổi chỗ cộng lại làm giá trị tăng nhiều nhất $(j - 1) \cdot 2\delta < \frac1{12}$. Vậy giá trị của trò chơi cuối cùng ít nhất là $\frac23$ với các từ thuộc tập, và nhiều nhất là $\frac13 + \frac1{12} = \frac5{12}$ với các từ không thuộc tập.

*Độ dài.* Nếu mọi thông điệp có nhiều nhất $L$ chữ cái, thì sau một phép đổi chỗ chúng có nhiều nhất $(l + 1) L$ chữ cái, và $l$ nhiều nhất là tuyến tính theo $L$. Vậy sau một số không đổi các phép đổi chỗ, độ dài vẫn là một đa thức theo $n$, và thời gian tính điểm số cũng vậy.

*Từ điểm số đến chấp nhận.* Chơi $80$ bản sao của trò chơi cuối cùng cùng một lúc, và chấp nhận nếu điểm số trung bình ít nhất là $\frac12$. Điểm số tốt nhất của bản sao thứ $i$ chỉ phụ thuộc vào từ của Arthur cho bản sao này. Vậy đó là $80$ số độc lập trong $[0, 1]$ với kỳ vọng $v$. Ở đây $v$ cách $\frac12$ ít nhất là $\frac1{12}$. Theo @thm:hoeffding, sai số nhiều nhất là $e^{-160/144} = 0.329\ldots < \frac13$.
:::

Số các phép đổi chỗ ở đây phải là một hằng số. Một phép đổi chỗ có thể bình phương độ dài của các thông điệp. Sau $\log n$ phép đổi chỗ, độ dài có thể là $n^{n}$, và Arthur không thể đọc được một thông điệp như vậy.

Các chứng minh của mục này tương đối hóa được: cho mỗi máy cùng một lời sấm.

::: check chk:ipsp-public-coins
1. Vì sao biểu quyết giữa $t$ bản sao của một giao thức $\mathrm{AM}$ vẫn có tác dụng, dù Merlin thấy cả $t$ từ gồm các kết quả tung trước khi trả lời?
2. Phần nào trong chứng minh của $\mathrm{MA} \subseteq \mathrm{AM}$ không còn đúng nếu sai số chỉ là $\frac13$?
3. Arthur và Merlin nói theo thứ tự nào sau phép đổi chỗ đầu tiên trong thứ tự MAMA?
:::
