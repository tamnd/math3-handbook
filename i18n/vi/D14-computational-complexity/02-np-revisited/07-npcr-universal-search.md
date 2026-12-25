---
title: "Một thuật toán tốt như mọi thuật toán khác"
source: content/D14-computational-complexity/02-np-revisited/07-npcr-universal-search.md
source_hash: "efda5011"
translator: agent
reviewed_by: ""
---

Không ai biết thuật toán nhanh nhất tìm ra các phép gán thỏa mãn. Năm 1973, L. A. Levin nhận ra rằng ta vẫn có thể viết ra một thuật toán nhanh nhất, nếu bỏ qua một hằng số và một hệ số nhỏ [@levin1973]. Thuật toán này chạy mọi chương trình cùng một lúc và kiểm tra các câu trả lời của chúng. Một câu trả lời “có” hoặc “không” thì không kiểm tra được, nhưng một phép gán thì kiểm tra được. Vì vậy ta hỏi về phép gán.

::: theorem thm:npcr-levin-search (Tìm kiếm phổ dụng của Levin) {lean="none: chưa có trong Mathlib"}
Có một máy $W$ và một đa thức $q$ với các tính chất sau.

1. Nếu $W$ dừng trên một công thức $\varphi$, thì đầu ra của $W$ là một phép gán thỏa mãn của $\varphi$.
2. Với mỗi máy $A$ có một hằng số $c_A$ như sau. Cho $\varphi$ là một công thức thỏa được. Nếu $A$ dừng trên $\varphi$ sau $t \geq 2$ bước và đầu ra của $A$ là một phép gán thỏa mãn, thì $W$ dừng trên $\varphi$ sau không quá
$$ c_A \, (t \log t + q(|\varphi|)) $$ {#eq:npcr-levin-bound}
bước.
3. Nếu $\mathrm{P} = \mathrm{NP}$, thì có một đa thức $r$ sao cho $W$ dừng trên mỗi công thức thỏa được $\varphi$ sau không quá $r(|\varphi|)$ bước.
:::

Phương pháp này được gọi là [[universal-search|**tìm kiếm phổ dụng**]]. Hệ số $\log t$ là cái giá phải trả cho máy phổ dụng, vì máy này có một số băng cố định (@cor:tihi-universal).

::: proof
*Máy $W$.* Máy làm việc theo các giai đoạn $j = 1, 2, 3, \dots$ Trong giai đoạn $j$, máy đi qua mọi mã $\alpha$ của các máy với $1 \leq |\alpha| \leq j / 2$. Với mỗi mã, máy bắt đầu công việc sau đây lại từ đầu:

- viết $\langle \alpha, \varphi \rangle$ lên một băng;
- chạy trên từ này máy phổ dụng $U$ của @cor:tihi-universal, máy này có cùng đầu ra với máy có mã $\alpha$;
- nếu $U$ dừng và đầu ra là một từ có đúng một chữ cái cho mỗi biến của $\varphi$, kiểm tra xem từ đó có thỏa mãn $\varphi$ hay không.

Nếu phép kiểm tra thành công, $W$ viết phép gán ra rồi dừng. Một bộ đếm trên một băng riêng ngắt công việc sau $2^{j - 2|\alpha|}$ bước. Sau đó $W$ xóa các băng khác. Điều này chứng minh Phần 1.

*Chi phí của một giai đoạn.* Có $2^i$ từ có độ dài $i$. Vậy công việc trong giai đoạn $j$ mất không quá
$$ \sum_{1 \leq i \leq j/2} 2^i \cdot 2^{j - 2i} = 2^j \sum_{1 \leq i \leq j/2} 2^{-i} < 2^j $$ {#eq:npcr-levin-stage}
bước. Bộ đếm và việc xóa làm chi phí tăng thêm một hệ số hằng số. Việc liệt kê các mã và đặt bộ đếm cho từng mã mất $O(j \, 2^{j/2}) = O(2^j)$ bước. Vậy giai đoạn $j$ mất không quá $C \, 2^j$ bước, và các giai đoạn $1, \dots, j$ mất không quá $2C \, 2^j$ bước. Hằng số $C$ không phụ thuộc vào $\varphi$.

*Giai đoạn mà $A$ thành công.* Gọi $\alpha$ là một mã của $A$, và cho $\varphi$ và $t$ như trong Phần 2. Công việc cho $\alpha$ gồm $O(|\alpha| + |\varphi|)$ bước cho đầu vào, không quá $c |\alpha| + c_u (1 + t \log t)$ bước của $U$, và không quá $q(|\varphi|)$ bước cho phép kiểm tra. Tổng cộng, đó là không quá $\tau = c'_A \, (t \log t + q(|\varphi|))$ bước, nếu ta chọn $q$ sao cho $q(n) \geq n + 1$. Gọi $j \geq 2 |\alpha|$ là số nhỏ nhất sao cho $2^{j - 2|\alpha|} \geq \tau$. Khi đó $2^{j - 2 |\alpha|} < 2 \tau$, và $W$ dừng trong giai đoạn $j$ hoặc sớm hơn. Vậy $W$ mất không quá $2C \cdot 2^j \leq 4C \cdot 4^{|\alpha|} \cdot \tau$ bước. Điều này chứng minh Phần 2 với $c_A = 4C \cdot 4^{|\alpha|} \cdot c'_A$.

*Phần 3.* Giả sử $\mathrm{P} = \mathrm{NP}$. Khi đó có một máy $D$ quyết định $\mathrm{SAT}$ trong thời gian đa thức. Máy $A$ sau đây tìm ra một phép gán cho mỗi công thức thỏa được $\varphi$. Lần lượt với $i = 1, 2, \dots, m$, máy cho biến thứ $i$ giá trị $1$, bỏ các mệnh đề tuyển trở thành đúng và các literal trở thành sai, rồi hỏi $D$ xem phần còn lại có thỏa được hay không. Nếu câu trả lời là “không”, máy lấy giá trị $0$. Vậy phần còn lại luôn luôn thỏa được. Máy $A$ gọi $D$ không quá $m$ lần, trên các công thức không dài hơn $\varphi$. Vậy thời gian $t$ của $A$ là đa thức theo $|\varphi|$, và Phần 2 cho ta điều cần chứng minh.
:::

::: example ex:npcr-levin (Bốn chương trình)
Giả sử chỉ có các chương trình $A_1, A_2, A_3, A_4$, trong đó $A_i$ có một mã gồm $i$ chữ cái. Trên một công thức nào đó, $A_1$ không bao giờ dừng, còn $A_2$ dừng sớm với một phép gán sai. Chương trình $A_3$ cần $1000$ bước để có một phép gán thỏa mãn, và $A_4$ cần $20$ bước, tính cả phép kiểm tra. Trong giai đoạn $j$, chương trình $A_i$ được $2^{j - 2i}$ bước nếu $j \geq 2i$.

Chương trình $A_4$ cần $2^{j - 8} \geq 20$, nên nó thành công trong giai đoạn $13$, khi nó được $32$ bước. Chương trình $A_3$ cần $2^{j - 6} \geq 1000$, tức là phải đợi tới giai đoạn $16$. Cho tới lúc thành công, các chương trình đã được không quá $4095 + 1023 + 255 + 31 + 20 = 5424$ bước, chẳng hạn $2^{12} - 1 = 4095$ bước cho $A_1$. Số này gần với $20 \cdot 4^4 = 5120$. @fig:npcr-dovetail cho thấy thời gian được chia như thế nào.
:::

::: figure fig:npcr-dovetail {fig=d14-npcr-dovetail width=0.9}
Số bước mà bốn chương trình của @ex:npcr-levin được trong các giai đoạn từ $2$ tới $13$, trên một trục có thang lôgarit. Trong mỗi giai đoạn, một chương trình được một phần tư số bước của chương trình có mã ngắn hơn một chữ cái. Đường nét đứt cho thấy $20$ bước mà $A_4$ cần. Chương trình này thành công trong giai đoạn $13$.
:::

Vậy nếu $\mathrm{P} = \mathrm{NP}$, thì ngay bây giờ ta đã có một chương trình giải mọi công thức thỏa được trong thời gian đa thức, nhưng ta không biết đa thức $r$ của chương trình đó. Trên các công thức không thỏa được, $W$ không bao giờ dừng. Muốn có một đồng hồ, ta cần biết $r$.

::: pitfall pit:npcr-levin-constant (Hằng số không nhỏ)
Cận @eq:npcr-levin-bound giấu một hệ số $4^{|\alpha|}$. Nếu chương trình tốt nhất cho các công thức thường gặp có một mã gồm $1000$ chữ cái, thì cận này cho phép $W$ chậm hơn $4^{1000} > 10^{600}$ lần.
:::

Cách làm này cũng dùng được cho mỗi bài toán trong $\mathrm{NP}$, với bộ kiểm chứng của bài toán ở chỗ của phép kiểm tra. Chứng minh này tương đối hóa được, nếu $W$ và các máy $A$ dùng cùng một lời sấm và ta tìm các chứng chỉ cho một tập NP-đầy đủ đối với lời sấm này.

::: check chk:npcr-universal-search
1. Trong @ex:npcr-levin, giả sử $A_4$ cần $40$ bước. Phép tìm kiếm thành công trong giai đoạn nào?
2. Giả sử ta cho mỗi chương trình trong giai đoạn $j$ cùng một số bước, là $2^j$. Điều gì hỏng với @eq:npcr-levin-stage?
3. Giả sử $\mathrm{P} = \mathrm{NP}$ và có người cho ta biết đa thức $r$. Làm thế nào để quyết định $\mathrm{SAT}$ bằng $W$?
:::
