---
title: Đại số hình học, một từ gây tranh cãi
source: content/F12-history-of-mathematics/03-greek-mathematics/06-eucl-geometric-algebra.md
source_hash: "6610c6c0"
translator: agent
reviewed_by: ""
---

Chương 1 đã phát biểu lại Elements II.5 thành ba phần và kể cuộc tranh luận về “đại số hình học” như Høyrup kể (@sec:srcm-restatement). Mục này đọc các văn bản mà cuộc tranh luận xoay quanh. Đó là phép áp diện tích (application of areas), mối liên hệ của nó với II.5, và chính những lời của Heath về Quyển II.

## Phép áp diện tích

Mệnh đề I.44 dựng, trên một đường thẳng cho trước và với một góc cho trước, một hình bình hành có diện tích bằng một tam giác cho trước. Trong ghi chú của mình về mệnh đề này, Heath đưa ra một đoạn văn của Proclus thuật lại lời Eudemus [@heath1908, vol. I, p. 343]. Theo Eudemus, những điều này “là cổ xưa và là những phát hiện của Nàng thơ của phái Pythagoras, ý tôi là phép áp diện tích”. Đoạn văn tiếp tục nêu tên hai biến thể, dạng vượt quá và dạng thiếu hụt. Nó nói rằng các nhà hình học về sau đã lấy ba tên gọi này cho ba [[conic-section|đường cônic]], parabol, đường hypebol và đường elip (p. 343). Nguồn này muộn. Proclus sống từ năm 410 tới năm 485 sau Công nguyên, còn Eudemus là một học trò của Aristotle, sớm hơn hơn bảy thế kỷ [@heath1908, vol. I, p. 29].

**Phép áp diện tích** là phép dựng, trên một đường thẳng cho trước, một hình chữ nhật hoặc một hình bình hành bằng một diện tích cho trước. Hình đó cũng có thể vượt quá đường thẳng, hoặc thiếu hụt so với nó, một hình có dạng cho trước. Heath đặt phương pháp này vào trong “điều mà người ta đã gọi một cách xác đáng là đại số hình học của người Hy Lạp”. Ông nói rằng việc áp một hình chữ nhật bằng một diện tích cho trước lên một đường thẳng cho trước “là cái tương đương hình học của phép chia đại số tích của hai đại lượng cho một đại lượng thứ ba” [@heath1908, vol. I, p. 347].

## Thiếu hụt một hình vuông

Elements VI.28 áp lên một đường thẳng cho trước một hình bình hành thiếu hụt một hình đồng dạng với một hình cho trước. Mệnh đề thêm một điều kiện: diện tích cho trước không được lớn hơn hình có dạng đó dựng trên nửa đường thẳng [@heath1908, vol. II, p. 260]. Heath tách riêng trường hợp phần thiếu là một hình vuông. Trường hợp đó “tương ứng với phương trình” $ax - x^2 = b^2$, và nó có thể được giải mà không cần Quyển VI, bằng II.5 (p. 265).

Trong trường hợp này bài toán như sau. Cho một đường thẳng $AB$ có độ dài $a$ và một hình vuông có cạnh $c$, tìm một điểm $D$ trên $AB$ sao cho hình chữ nhật có các cạnh $AD$ và $DB$ bằng hình vuông. Khi đó hình chữ nhật thiếu hụt so với toàn bộ đường thẳng một hình vuông dựng trên $DB$.

::: example ex:eucl-ii5 (Thiếu hụt một hình vuông, với II.5)
Cho $AB = 4$ và $c^2 = 3$. Gọi $C$ là trung điểm của $AB$, nên $CB = 2$. Với một điểm $D$ nằm giữa $C$ và $B$, II.5 nói rằng hình chữ nhật $AD \cdot DB$ cùng với hình vuông trên $CD$ bằng hình vuông trên $CB$. Vậy ta cần một điểm với $CD^2 = CB^2 - c^2 = 4 - 3 = 1$. Theo I.47, $CD$ là cạnh góc vuông còn lại của một tam giác vuông có cạnh huyền $CB$ và một cạnh góc vuông $c$. Vậy $CD = 1$, $AD = 3$ và $DB = 1$, và quả thật $3 \cdot 1 = 3$.

Bằng lời hiện đại, đặt $x = AD$. Bài toán là $x(a - x) = c^2$, và II.5 là đồng nhất thức
$$ x(a - x) + \left( x - \frac a2 \right)^2 = \left( \frac a2 \right)^2. $$ {#eq:eucl-ii5}
Vậy $x = a/2 \pm \sqrt{(a/2)^2 - c^2}$. Với $a = 4$ và $c^2 = 3$, các nghiệm là 3 và 1. Nghiệm thứ hai đặt $D$ giữa $A$ và $C$, và cho cùng hình chữ nhật đó với các cạnh đổi chỗ cho nhau.
:::

@fig:eucl-ii5 vẽ hình của II.5 cho các độ dài này. Phép dựng cần một tam giác vuông có cạnh huyền $a/2$ và cạnh góc vuông $c$, nên nó cần $c \le a/2$. Đây là điều kiện của VI.28 cho trường hợp một hình vuông. Trong công thức hiện đại, đó là điều kiện để số dưới dấu căn không âm. Hình vẽ cho một điểm $D$ ở một phía của $C$, còn công thức cho hai nghiệm. Khi $c > a/2$, công thức cho hai nghiệm phức, còn văn bản không cho phép dựng nào cả.

::: figure fig:eucl-ii5 {fig=f12-eucl-ii5 width=0.7}
Hình của II.5 với $AB = 4$ và $AD = 3$. $C$ là trung điểm của $AB$, và $CEFB$ là hình vuông trên $CB$ cùng với đường chéo $BE$ của nó. Hình chữ nhật $AKHD$ (viền nét đứt) có các cạnh $AD$ và $DH = DB$. Nó bằng gnomon có màu, và gnomon cùng với hình vuông nhỏ trên $LH = CD$ tạo nên hình vuông trên $CB$. Theo Heath [@heath1908, vol. I, p. 382].
:::

Các bước là các bước của [[completing-the-square|phương pháp hoàn thành bình phương]], và chúng là các bước của người chép trong @prop:meso-cut-and-paste. Sự giống nhau này đến từ một sự kế thừa hay từ một bài toán chung là một phần của cuộc tranh luận.

## Heath đã nói gì

Từ “đại số hình học” không bắt đầu từ Heath. Høyrup lần theo nó tới Zeuthen năm 1886, người dùng từ này vì các phương pháp Hy Lạp làm những chức năng tương tự như chức năng của đại số, không phải vì chúng là bản dịch của đại số [@hoyrup2017aims, pp. 132-133]. Heath tiếp nhận khái niệm này với cùng sự thận trọng (p. 134). Trong các ghi chú của ông về Quyển II, sau một danh sách các dạng đại số của II.1 tới II.10, ông viết [@heath1908, vol. I, pp. 372-373]:

> “Tuy nhiên, điều quan trọng là phải ghi nhớ rằng toàn bộ cách làm của Quyển II. là hình học; các hình chữ nhật và hình vuông được thể hiện trong các hình vẽ, và sự bằng nhau của những tổ hợp nhất định với những tổ hợp khác được chứng minh bằng chính các hình vẽ đó.”

Trước đó, trong cùng ghi chú, Heath nói rằng Quyển II đưa ra các chứng minh hình học của các công thức đại số. Høyrup lập luận rằng Unguru đã đọc câu này như một khẳng định về ý định của Euclid. Theo cách đọc của Høyrup, Heath chỉ khẳng định rằng các mệnh đề có thể được dùng theo cách này [@hoyrup2017aims, p. 151].

## Mỗi phía giải thích được gì

Cách đọc như đại số giải thích một số sự kiện về các văn bản. Van der Waerden viết rằng ông không tìm được bài toán hình học thú vị nào dẫn tới các mệnh đề như II.1 tới II.4 (p. 153). Freudenthal gọi II.5 và VI.28 là được tạo động cơ kém nếu xét như hình học, và coi chúng là những công cụ đại số bên trong hình học Hy Lạp (p. 154). Ông cũng chỉ ra rằng VI.28 được phát biểu như một bài toán cần giải, một bài toán bậc hai cho một đại lượng chứ không cho một số (p. 155).

Cách đọc như hình học giải thích những sự kiện khác. Các văn bản nói về các đường thẳng, các hình chữ nhật và các hình vuông, và chứng minh các khẳng định của chúng bằng hình vẽ, như chính Heath nói. Chúng không viết một phương trình. Một bài toán như VI.28 đi kèm một điều kiện để có thể giải và cho một hình, không cho một danh sách nghiệm. Unguru cho rằng đọc những văn bản như thế như đại số là “không thể chấp nhận được về mặt lịch sử” (p. 153).

Điều gì có thể quyết định giữa các cách đọc? Một văn bản Hy Lạp trong đó một nhà hình học phát biểu một trong các bài toán này bằng các số và giải nó bằng các bước của II.5 sẽ ủng hộ cách đọc như đại số. Một con đường truyền lại từ các thủ tục Babylon cổ của Chương 2 tới các nhà hình học Hy Lạp sẽ liên quan tới câu hỏi về sự kế thừa. Các văn bản trong mục này chỉ cho thấy rằng các mệnh đề có thể làm công việc của các công thức. Chúng không cho thấy rằng các tác giả của chúng đã nghĩ về chúng theo cách đó. Cuốn sách này dùng thuật ngữ “phép áp diện tích” cho phương pháp Hy Lạp, và chỉ dùng “đại số hình học” làm tên của một cách đọc hiện đại.

::: check chk:eucl-geometric-algebra

1. Giải $x(6 - x) = 5$ bằng các bước của @ex:eucl-ii5, và cho cả hai nghiệm.
2. Với $a = 4$, giá trị lớn nhất của $c$ để phép dựng làm được là bao nhiêu? Khi đó $D$ ở đâu?
3. Trong ghi chú của Heath ở p. 347, phép toán nào của đại số tương ứng với phép áp diện tích?
:::
