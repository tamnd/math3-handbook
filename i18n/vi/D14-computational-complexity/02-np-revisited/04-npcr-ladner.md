---
title: "Định lý Ladner"
source: content/D14-computational-complexity/02-np-revisited/04-npcr-ladner.md
source_hash: "ec36db30"
translator: agent
reviewed_by: ""
---

Giả sử $\mathrm{P} \neq \mathrm{NP}$. Một tập trong $\mathrm{NP}$ không thuộc $\mathrm{P}$ và cũng không NP-đầy đủ được gọi là một [[np-intermediate|**tập NP-trung gian**]]. Năm 1975 R. E. Ladner chứng minh rằng có những tập như vậy [@ladner1975].

Việc chèn thêm ký hiệu có thể thay đổi độ khó của một tập. Nếu ta viết $2^n$ chữ số một vào sau mỗi công thức có $n$ chữ cái, thì có đủ thời gian để thử mọi phép gán, và tập đã chèn thuộc $\mathrm{P}$. Nếu ta chỉ viết $n^5$ chữ số một, thì tập đã chèn vẫn là NP-đầy đủ. Ta muốn một lượng chèn thêm nằm giữa hai lượng này, sao cho tập nhận được không có tính chất nào trong hai tính chất ấy. Một hàm tìm ra lượng đó bằng cách nhìn vào chính tập này trong khi tập còn đang được dựng.

::: theorem thm:npcr-ladner (Ladner) {lean="none: chưa có trong Mathlib"}
Nếu $\mathrm{P} \neq \mathrm{NP}$, thì có một tập NP-trung gian.
:::

Đây là [[ladner-theorem|**định lý Ladner**]]. Để chứng minh, ta chèn thêm $n^{H(n)}$ chữ số một vào sau mỗi công thức $\varphi$ có $n = |\varphi| \geq 1$ chữ cái:
$$ S = \{ \varphi \, 0 \, 1^{n^{H(n)}} : \varphi \in \mathrm{SAT}, \ |\varphi| = n \} . $$ {#eq:npcr-ladner-set}
Chừng nào $H(n)$ còn giữ nguyên, phần chèn thêm là đa thức. Khi $H$ tăng, phần chèn thêm vượt qua mọi đa thức. Hàm $H$ theo dõi các máy $P_1, P_2, \dots$ của @prop:tihi-clocked-list, các máy này quyết định đúng các tập trong $\mathrm{P}$. Hàm $H$ tăng $1$ mỗi khi máy tiếp theo đã mắc một lỗi trên $S$.

## Hàm H

Hãy hình dung một tiến trình $\Pi$ không bao giờ kết thúc. Tiến trình này làm việc theo các giai đoạn $i = 1, 2, 3, \dots$ Trong giai đoạn $i$, nó duyệt qua mọi từ $w$, xếp theo độ dài, và so sánh hai câu trả lời: $P_i$ có chấp nhận $w$ không, và có $w \in S$ không? Nếu hai câu trả lời khác nhau, giai đoạn $i$ kết thúc và giai đoạn $i + 1$ bắt đầu. Để có câu trả lời thứ hai, $\Pi$ tìm chữ số $0$ cuối cùng trong $w$, lấy từ $\varphi$ đứng trước chữ số đó, tính $H(|\varphi|)$ theo định nghĩa dưới đây, đếm các chữ số một, và thử mọi phép gán cho $\varphi$. Một câu hỏi về một giá trị trước đó của $H$ được tính là một bước của $\Pi$. Ta định nghĩa
$$ H(n) = \text{giai đoạn mà } \Pi \text{ đang ở sau } n \text{ bước.} $$ {#eq:npcr-ladner-h}

Đây không phải là một vòng luẩn quẩn, mặc dù $\Pi$ tính $S$ còn $S$ được định nghĩa bằng $H$. Lý do là $\Pi$ trước hết phải viết $w$ ra. Trong $n$ bước đầu tiên, tiến trình chỉ viết được các từ $w$ với $|w| \leq n$, nên nó chỉ hỏi $H(k)$ với $k < n$. Vậy các giá trị $H(0), H(1), H(2), \dots$ được định nghĩa lần lượt, giá trị này sau giá trị kia.

::: lemma lem:npcr-ladner-h (Các tính chất của H) {lean="none: chưa có trong Mathlib"}
1. Hàm $H$ không giảm, và $H(0) = 1$.
2. Có một máy tính $H(n)$ từ $1^n$ trong thời gian đa thức theo $n$.
3. Ta có $S \in \mathrm{NP}$.
4. Hàm $H$ bị chặn khi và chỉ khi $S \in \mathrm{P}$.
:::

::: proof
1. Số thứ tự giai đoạn của $\Pi$ không bao giờ giảm.

2. Tính $H(0), H(1), \dots, H(n)$ theo thứ tự này và giữ các giá trị trong một bảng. Để có $H(k)$, thực hiện $k$ bước của $\Pi$. Khi $\Pi$ cần một giá trị trước đó của $H$, ta lấy giá trị ấy từ bảng. Vậy $k$ bước này được mô phỏng trong thời gian đa thức theo $k$ và theo kích thước của bảng. Tổng theo các $k \leq n$ là đa thức theo $n$.

3. Cho $w$, ta tìm chữ số $0$ cuối cùng, từ $\varphi$ đứng trước nó và số $e$ các chữ số một đứng sau nó. Tính $h = H(|\varphi|)$ và so sánh $e$ với $|\varphi|^h$, trong đó phép nhân dừng ngay khi kết quả vượt quá $e$. Sau đó đoán một phép gán cho $\varphi$ và kiểm tra phép gán này. Tất cả mất thời gian đa thức theo $|w|$.

4. Nếu $H$ bị chặn, thì $\Pi$ ở lại mãi trong một giai đoạn $i$ nào đó. Vậy $P_i$ và $S$ khớp nhau trên mọi từ, và $S \in \mathrm{P}$. Ngược lại, giả sử $S \in \mathrm{P}$. Khi đó có một $P_i$ quyết định $S$. Vậy giai đoạn $i$ không bao giờ kết thúc nếu $\Pi$ tới được giai đoạn này, và $H(n) \leq i$ với mọi $n$.
:::

::: proof (của @thm:npcr-ladner)
Giả sử $\mathrm{P} \neq \mathrm{NP}$. Ta đã biết rằng $S \in \mathrm{NP}$, và ta loại trừ hai trường hợp.

*Trường hợp 1: $S \in \mathrm{P}$.* Khi đó $H$ bị chặn và không giảm. Vậy có $h$ và $n_0$ sao cho $H(n) = h$ với mọi $n \geq n_0$. Hàm đưa $\varphi$ tới $\varphi \, 0 \, 1^{|\varphi|^h}$ tính được trong thời gian đa thức. Với $|\varphi| \geq n_0$, giá trị của hàm này thuộc $S$ khi và chỉ khi $\varphi \in \mathrm{SAT}$, còn một bảng chứa câu trả lời cho hữu hạn công thức ngắn hơn. Vậy $\mathrm{SAT} \in \mathrm{P}$, mâu thuẫn.

*Trường hợp 2: $S$ là NP-đầy đủ.* Khi đó $S \notin \mathrm{P}$, vì $\mathrm{P} \neq \mathrm{NP}$. Theo bổ đề, $H$ không bị chặn, và vì $H$ không giảm nên $H$ tiến tới vô cùng. Có một phép quy dẫn $f$ từ $\mathrm{SAT}$ về $S$ mất thời gian đa thức, nên $|f(\varphi)| \leq n^k + k$ với một $k \geq 1$ và mọi $\varphi$, trong đó $n = |\varphi|$.

Ta dùng $f$ để làm cho các công thức ngắn đi. Cho $\varphi$, ta tính $f(\varphi)$ và kiểm tra xem từ này có dạng $\psi \, 0 \, 1^{m^{H(m)}}$ với $m = |\psi| \geq 1$ hay không. Nếu không, thì $\varphi \notin \mathrm{SAT}$. Nếu có, thì $\varphi \in \mathrm{SAT}$ khi và chỉ khi $\psi \in \mathrm{SAT}$. Từ $\psi$ dài bao nhiêu? Lấy $m_0 \geq 2$ sao cho $H(m) \geq 2k$ với mọi $m \geq m_0$. Nếu $m \geq m_0$, thì $m^{2k} \leq m^{H(m)} < |f(\varphi)| \leq n^k + k$. Từ đó $m < n$ với mọi $n \geq n_1$, trong đó $n_1 \geq m_0$ là một hằng số, vì $n^{2k} < n^k + k$ sai khi $n$ lớn. Nếu $m < m_0$, thì cũng có $m < n$.

Vậy với $|\varphi| \geq n_1$, công thức $\psi$ ngắn hơn $\varphi$. Lặp lại bước này cho tới khi độ dài nhỏ hơn $n_1$, rồi tra trong một bảng hữu hạn. Có không quá $n$ vòng, trên các công thức có độ dài không vượt quá $n$. Vậy $\mathrm{SAT} \in \mathrm{P}$, mâu thuẫn.
:::

Nếu $\mathrm{P} = \mathrm{NP}$, tập $S$ vẫn tồn tại, nhưng tập này thuộc $\mathrm{P}$, và $H$ dừng lại ở một giá trị nào đó. Chứng minh tương đối hóa được, vì nó chỉ chạy các máy và thử các phép gán, hoặc thử các nhánh của một máy đặt ở chỗ của $\mathrm{SAT}$.

::: example ex:npcr-ladner (Các bước nhảy đầu tiên của H trong một mô hình nhỏ)
Vị trí thực sự của các bước nhảy quá lớn, không tính được. Vì vậy ta lấy một mô hình có các xâu đối xứng ở chỗ của $\mathrm{SAT}$. Máy $P_i$ chấp nhận các từ $v \, 0 \, 1^{|v|}$ mà $v$ là một xâu đối xứng với $1 \leq |v| < i$, và không chấp nhận từ nào khác. Ta cho $\Pi$ mất $2^l$ bước để so sánh các câu trả lời với một từ có độ dài $l$.

*Giai đoạn 1.* Máy $P_1$ không chấp nhận từ nào. Từ đầu tiên của $S$ là $001$, vì $0$ là một xâu đối xứng và $1^{H(1)} = 1$. Các từ có không quá hai chữ cái tốn $1 + 4 + 16 = 21$ bước, và mỗi từ trong hai từ $000$ và $001$ tốn $8$ bước. Vậy giai đoạn $1$ kết thúc sau $37$ bước, và $H(37) = 2$.

*Giai đoạn $i$.* Chừng nào $i < 37$, lỗi đầu tiên của $P_i$ là ở từ $0^i \, 0 \, 1^i$. Đứng trước từ này là mọi từ ngắn hơn và $2^i - 1$ từ có cùng độ dài $2i + 1$. Vậy giai đoạn này mất
$$ \sum_{l=0}^{2i} 2^l \cdot 2^l + 2^i \cdot 2^{2i+1} = \frac{4^{2i+1} - 1}3 + 2^{3i+1} $$ {#eq:npcr-ladner-cost}
bước. Với $i = 1, 2, 3, 4$, đó là $37$, $469$, $6485$ và $95\,573$ bước. Vậy $H$ nhảy tại $n = 37$, $506$, $6991$ và $102\,564$, như trong @fig:npcr-ladner-steps.
:::

::: figure fig:npcr-ladner-steps {fig=d14-npcr-ladner-steps width=0.85}
Hàm $H$ trong mô hình của @ex:npcr-ladner. Trục cho $n$ có thang lôgarit.
:::

Cách dựng này còn cho nhiều hơn. Giữa hai tập quyết định được $A \le_p B$ với $B \not\le_p A$, trong đó $A$ không rỗng và không phải là tập mọi từ, có một tập thứ ba (@exr:npcr-density). Cũng có những tập trung gian không quy dẫn được về nhau (@exr:npcr-incomparable). Năm 1982 U. Schöning tìm ra một định lý tổng quát đứng sau tất cả các cách dựng này [@schoening1982], xem @exr:npcr-uniform-diagonal.

::: check chk:npcr-ladner
1. Những công thức nào ở trong $S$ với đúng $25$ chữ số một đứng sau, nếu $H(5) = 2$ và $H(25) = 3$?
2. Trong Trường hợp 2, vì sao biết rằng $f(\varphi)$ tính được trong thời gian đa thức và $H(m) \geq 1$ thì chưa đủ?
3. Giả sử $P_1$ tình cờ quyết định $S$. Khi đó $H$ là gì?
:::
