---
title: Lập kế hoạch cho một cuộc khảo sát
source: content/S13-data-and-chance/01-asking-questions/04-ask-plan.md
source_hash: "9a9d9309"
translator: agent
reviewed_by: ""
---

Mai quay lại gặp cô hiệu trưởng với biểu đồ cột của mình. Cô hiệu trưởng đọc nó và hỏi thêm. “Lớp em có 30 học sinh. Lớp B có 20 học sinh, và 10 bạn đi bộ. Lớp em có 12 bạn đi bộ. Vậy lớp em có nhiều học sinh đi bộ hơn phải không?” Mai thấy rằng câu trả lời phụ thuộc vào nghĩa của chữ “nhiều hơn”. Để trả lời những câu hỏi như vậy, Mai cần một kế hoạch trước khi thu thập dữ liệu.

## Bốn bước

::: definition def:ask-survey (Cuộc khảo sát) {lean="none: the school name for collecting data by asking the same questions to the members of a group"}
Một **cuộc khảo sát** thu thập dữ liệu bằng cách hỏi cùng những câu hỏi cho từng thành viên của một nhóm, hoặc cho một số thành viên. Các câu trả lời là các giá trị dữ liệu.
:::

Khảo sát là một cách thu thập dữ liệu. Ta cũng có thể đo, như chiều cao của các học sinh, hoặc quan sát và đếm, như số ô tô đi qua trường trong mười phút. Mỗi cuộc tìm hiểu dữ liệu đi theo bốn bước, ở @fig:ask-steps.

::: figure fig:ask-steps {fig=s13-ask-steps width=0.75}
Bốn bước của một cuộc tìm hiểu dữ liệu. Câu trả lời cho một câu hỏi thường dẫn đến một câu hỏi mới, và các bước lại bắt đầu.
:::

1. Đặt một câu hỏi thống kê, và nêu rõ nhóm và giá trị dữ liệu.
2. Thu thập dữ liệu, bằng khảo sát, bằng cách đo hoặc bằng cách đếm.
3. Biểu diễn dữ liệu, bằng một bảng và một biểu đồ.
4. Trả lời câu hỏi bằng lời, với những con số ủng hộ câu trả lời.

Chương này nói về hai bước đầu. Chương 2 biểu diễn dữ liệu bằng biểu đồ, và các chương 3 đến 5 mô tả dữ liệu bằng các con số.

## Các phương án trả lời tốt

Trong một cuộc khảo sát, ta thường đưa ra các phương án trả lời, để dễ đếm các câu trả lời. Các phương án tốt có hai tính chất. Chúng không chồng lên nhau, để không câu trả lời nào hợp với hai phương án. Và chúng bao hết mọi trường hợp, để câu trả lời nào cũng hợp với một phương án. Khi đó mỗi câu trả lời nằm trong đúng một phương án, và @prop:ask-total đúng: các tần số cộng lại bằng số người.

::: example ex:ask-options (Các phương án cho số phút đến trường)
Sam hỏi: “Bạn cần bao nhiêu phút để đến trường?”, với các phương án “dưới 10”, “10 đến 19”, “20 đến 29” và “30 trở lên”. Mỗi số phút là số tự nhiên hợp với đúng một phương án. Các phương án không chồng lên nhau, và phương án cuối nhận mọi thời gian dài.
:::

::: example ex:ask-bad-options (Một phản ví dụ: các phương án chồng lên nhau)
Ben đưa ra các phương án “0 đến 10 phút”, “10 đến 20 phút” và “20 đến 30 phút”. Một học sinh cần 10 phút hợp với hai phương án, và một học sinh cần 35 phút không hợp với phương án nào. Vậy một số học sinh đánh dấu hai ô và một số không đánh dấu ô nào, và tổng của bảng của Ben không bằng số học sinh.
:::

Lời của câu hỏi cũng quan trọng. “Bạn có đồng ý rằng ngày học quá dài không?” đẩy người ta về phía “có”. Một câu hỏi công bằng không gợi ý câu trả lời: “Ngày học quá dài, quá ngắn, hay vừa phải?”. Một câu hỏi cũng phải có một nghĩa. “Bạn có hay tập thể dục không?” có nghĩa khác nhau với những người khác nhau. “Tuần trước bạn đã tập thể dục bao nhiêu giờ?” chỉ có một nghĩa.

## So sánh các nhóm có cỡ khác nhau

Bây giờ hãy quay lại với Mai và cô hiệu trưởng. Trong @fig:ask-two-classes, các số đếm ở (a) nói rằng lớp A có nhiều học sinh đi bộ hơn. Các phần trăm ở (b) nói rằng một phần lớn hơn của lớp B đi bộ. Cả hai đều đúng. Các số đếm trả lời câu hỏi “bao nhiêu”, còn các phần trăm trả lời câu hỏi “phần nào”. Khi hai nhóm có cỡ khác nhau, câu hỏi “đi bộ phổ biến hơn ở đâu?” cần đến các phần.

::: figure fig:ask-two-classes {fig=s13-ask-two-classes width=0.95}
Hai lớp có cỡ khác nhau. (a) Các số đếm: 12 trong 30 học sinh của lớp A đi bộ, và 10 trong 20 học sinh của lớp B. (b) Các phần trăm: 40% của lớp A và 50% của lớp B đi bộ.
:::

Để so sánh hai phần, ta có thể viết cả hai dưới dạng phần trăm, hoặc dùng một quy tắc chỉ với số tự nhiên.

::: proposition prop:ask-compare (So sánh hai phần)
Giả sử $a$ trong $m$ thành viên của một nhóm và $b$ trong $n$ thành viên của một nhóm khác đưa ra một câu trả lời, với $m$ và $n$ lớn hơn 0. Khi đó $\tfrac{a}{m} < \tfrac{b}{n}$ khi và chỉ khi $a \times n < b \times m$.
:::

::: proof
Viết hai phân số với mẫu số chung $m \times n$: $\tfrac{a}{m} = \tfrac{a \times n}{m \times n}$ và $\tfrac{b}{n} = \tfrac{b \times m}{m \times n}$. Hai phân số có cùng một mẫu số dương được so sánh như các tử số của chúng. Vậy $\tfrac{a}{m} < \tfrac{b}{n}$ khi và chỉ khi $a \times n < b \times m$.
:::

Với hai lớp, $a = 12$, $m = 30$, $b = 10$ và $n = 20$. Khi đó $a \times n = 240$ và $b \times m = 300$. Vì $240 < 300$, phần đi bộ của lớp A nhỏ hơn.

::: example ex:ask-compare (Hai câu lạc bộ)
Trong câu lạc bộ cờ vua, 9 trong 24 thành viên là con gái. Trong câu lạc bộ âm nhạc, 13 trong 32 thành viên là con gái. Câu lạc bộ nào có phần con gái lớn hơn?

Bước 1. Gọi tên các số: $a = 9$, $m = 24$, $b = 13$, $n = 32$.

Bước 2. Nhân chéo: $a \times n = 9 \times 32 = 288$ và $b \times m = 13 \times 24 = 312$.

Bước 3. Vì $288 < 312$, @prop:ask-compare cho $\tfrac{9}{24} < \tfrac{13}{32}$. Câu lạc bộ âm nhạc có phần con gái lớn hơn.

Bước 4. Kiểm tra bằng phần trăm: $\tfrac{9}{24} = 37.5\%$ và $\tfrac{13}{32}$ khoảng 40.6%.
:::

::: pitfall pit:ask-counts (Số đếm của các nhóm có cỡ khác nhau)
Kim đọc được: “Năm ngoái thị trấn A có 300 vụ tai nạn giao thông, và thị trấn B có 150 vụ. Vậy đường sá của thị trấn A nguy hiểm hơn.” Nhưng thị trấn A có số người và số xe gấp bốn lần thị trấn B. Với lượng xe gấp bốn lần, cùng những con đường đó sẽ có khoảng 600 vụ tai nạn. Trước khi so sánh các số đếm, hãy hỏi: “Trên tổng số bao nhiêu?”.
:::

::: check chk:ask-plan
1. Hãy nêu bốn bước của một cuộc tìm hiểu dữ liệu.
2. Các phương án “1 hoặc 2 con vật”, “2 hoặc 3 con vật” và “nhiều hơn 3 con vật” sai ở đâu? Hãy viết các phương án tốt hơn.
3. Hãy viết lại câu hỏi “Bạn có nghĩ là đồ ăn ở căng tin dở không?” thành một câu hỏi công bằng.
4. Ở lớp C, 7 trong 25 học sinh đeo kính. Ở lớp D, 8 trong 30 học sinh đeo kính. Lớp nào có phần đeo kính lớn hơn?
:::
