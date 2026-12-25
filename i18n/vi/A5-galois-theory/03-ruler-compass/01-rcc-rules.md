---
title: Luật chơi
source: content/A5-galois-theory/03-ruler-compass/01-rcc-rules.md
source_hash: "42e00eee"
translator: agent
reviewed_by: ""
---

S16 đã đặt ra các quy tắc dựng hình bằng thước và compa (@sec:cns-rules). Ta bắt đầu từ một số điểm cho trước. Mỗi bước vẽ một đường thẳng qua hai điểm ta đã có, hoặc một đường tròn có tâm là một điểm ta đã có và bán kính bằng khoảng cách giữa hai điểm ta đã có. Các điểm mới là các điểm mà hai trong số các đường thẳng và đường tròn đã vẽ cắt nhau. Thước không có vạch chia, và một phép dựng kết thúc sau hữu hạn bước.

## Điểm như số phức

Để dùng đại số, ta đặt mặt phẳng vào hệ tọa độ và đồng nhất điểm $(x, y)$ với số phức $x + iy$. Ta bắt đầu từ hai điểm 0 và 1. Chúng cố định một đơn vị độ dài và một hướng, và không có gì khác được cho.

::: definition def:rcc-constructible-number (Số dựng được)
Một số phức $z$ là một **số dựng được** khi có thể đi tới điểm $z$ từ các điểm 0 và 1 bằng hữu hạn bước dùng thước và compa. Một số thực là dựng được khi nó dựng được như một số phức.
:::

::: lean def:rcc-constructible-number
:::

Mặt phẳng cần một trục thứ hai, và ta vẽ được nó. Đường thẳng qua 0 và 1 là trục thực, và đường vuông góc với nó tại 0 là trục ảo (@prop:cns-perpendiculars). Đường tròn tâm 0 đi qua 1 cắt trục ảo tại $i$ và $-i$, nên $i$ là một số dựng được. Từ một điểm $z = x + iy$, ta hạ các đường vuông góc xuống hai trục. Chúng cho các điểm $x$ và $iy$, và đường tròn tâm 0 đi qua $iy$ cho $y$ trên trục thực. Để đi ngược từ $x$ và $y$ về $z$, ta vẽ các đường vuông góc tại $x$ và tại $iy$ và lấy giao điểm của chúng. Vậy:

::: proposition prop:rcc-coordinates (Tọa độ) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Một số phức $x + iy$ với $x, y \in \mathbb{R}$ là dựng được đúng khi các số thực $x$ và $y$ là dựng được. Một số thực dương là dựng được đúng khi nó là một độ dài dựng được theo nghĩa của S16 (@def:cns-constructible).
:::

Câu thứ hai đúng vì compa chuyển một độ dài từ bất kỳ chỗ nào tới đoạn thẳng xuất phát từ 0 dọc theo trục thực, và ngược lại. Từ đây trở đi, “dựng được” có nghĩa theo @def:rcc-constructible-number, cho cả số thực lẫn số phức.

## Một bước tạo ra được gì

@fig:rcc-moves cho thấy ba cách để có một điểm mới. Hai đường thẳng cắt nhau tại nhiều nhất một điểm. Một đường thẳng và một đường tròn cắt nhau tại nhiều nhất hai điểm, và hai đường tròn cũng vậy. Mục tiếp theo biến mỗi hình thành một phương trình và tìm bậc của nó.

::: figure fig:rcc-moves {fig=a5-rcc-moves width=0.95}
Ba cách để tạo ra một điểm mới. Trái: hai đường thẳng cắt nhau tại một điểm, điểm này là nghiệm của hai phương trình tuyến tính. Giữa: một đường thẳng và một đường tròn cắt nhau tại tối đa hai điểm, các điểm này là nghiệm của một phương trình bậc hai. Phải: hai đường tròn cắt nhau tại tối đa hai điểm; trừ hai phương trình của chúng cho nhau ta còn lại đường thẳng qua hai điểm đó, tức dây cung chung, nên trường hợp này lại là trường hợp ở giữa.
:::

## Ba bài toán

Với ngôn ngữ này, ba bài toán của người Hy Lạp [@heath1921v1, Chapter VII] trở thành các câu hỏi về từng số riêng lẻ.

1. Gấp đôi khối lập phương. Một khối lập phương cạnh 1 có thể tích 1, và một khối lập phương thể tích 2 có cạnh $\sqrt[3]{2}$. $\sqrt[3]{2}$ có dựng được không?
2. Chia ba góc. Một góc $\theta$ được cho bởi các điểm 0, 1 và $e^{i\theta}$. Để chia ba mọi góc, ta sẽ phải dựng $e^{i\theta/3}$ từ 0, 1 và $e^{i\theta}$. Với $\theta = 60^\circ$, điểm $e^{i\pi/3} = \frac12 + \frac{\sqrt 3}{2}i$ là dựng được. Vậy $e^{i\pi/9}$ có dựng được không, tức là $\cos 20^\circ$ có dựng được không?
3. Cầu phương hình tròn. Một hình tròn bán kính 1 có diện tích $\pi$, và một hình vuông cạnh $s$ có diện tích $s^2$. $\sqrt\pi$ có dựng được không?

Các câu hỏi này là về các điểm mà 0 và 1 sinh ra. Một phép dựng tổng quát có thể bắt đầu từ nhiều điểm hơn, chẳng hạn một góc $e^{i\theta}$. Lý thuyết của hai mục tiếp theo dùng được với mọi tập hữu hạn các điểm xuất phát, khi ta thay $\mathbb{Q}$ bằng trường sinh bởi các điểm xuất phát (@exr:rcc-trisect-criterion).

::: pitfall pit:rcc-approximate (Gần đúng không phải là chính xác)
Một phép dựng cho $\sqrt[3]{2}$ chính xác tới sáu chữ số thập phân không gấp đôi được khối lập phương. Câu hỏi là về các phép dựng chính xác, và câu trả lời là một định lý về các số chính xác. Mọi số thực đều là giới hạn của các số dựng được, vì các số hữu tỉ dựng được. Vậy không phép đo nào phân biệt được một phép dựng chính xác với một xấp xỉ tốt.
:::

::: check chk:rcc-rules
1. Chứng minh rằng $1 + i$ và $\frac12$ là dựng được.
2. Điểm $z$ là dựng được. Chứng minh rằng số phức liên hợp $\bar z$ của nó và $-z$ là dựng được.
3. Hai đường tròn có phương trình $x^2 + y^2 = 4$ và $(x - 2)^2 + y^2 = 4$. Trừ hai phương trình cho nhau và tìm dây cung chung. Hai đường tròn cắt nhau ở đâu?
:::
