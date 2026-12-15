---
title: Cho mỗi
source: content/S9-ratio-and-rate/01-ratio/01-for-every.md
source_hash: "a76f3ac6"
translator: agent
reviewed_by: ""
---

Leo xâu một chuỗi hạt để làm quà. Bạn ấy xâu 3 hạt sẫm màu, rồi 2 hạt sáng màu, rồi lại 3 hạt sẫm màu và 2 hạt sáng màu, và cứ thế tiếp tục. @fig:rat-beads cho thấy chuỗi hạt sau bốn lượt.

::: figure fig:rat-beads {fig=s9-rat-beads width=1}
Một chuỗi hạt theo mẫu 3 hạt sẫm, 2 hạt sáng. Mỗi dấu ngoặc nhọn đánh dấu một lượt của mẫu. Sau bốn lượt có 12 hạt sẫm và 8 hạt sáng.
:::

Có 12 hạt sẫm và 8 hạt sáng. Nhưng hai số 12 và 8 che mất cái mẫu. Cái mẫu nói nhiều hơn thế: trong mỗi lượt có 3 hạt sẫm cho mỗi 2 hạt sáng. Nếu Leo xâu mười lượt, chuỗi hạt có 30 hạt sẫm và 20 hạt sáng, và cái mẫu vẫn như cũ. Cụm từ “cho mỗi” mô tả một phép so sánh không thay đổi khi chuỗi hạt dài thêm.

## Tỉ số là gì

::: definition def:rat-ratio (Tỉ số) {lean="none: school language for a pair of quantities that come in groups; the hidden layer states the facts about the numbers"}
Hai đại lượng theo **tỉ số** $a : b$ khi cứ $a$ đơn vị của đại lượng thứ nhất thì có $b$ đơn vị của đại lượng thứ hai. Ở đây $a$ và $b$ là các số lớn hơn 0. Ta đọc $a : b$ là “$a$ so với $b$”. Các số $a$ và $b$ là các số hạng của tỉ số.
:::

Vậy các hạt theo tỉ số $3 : 2$, đọc là “3 so với 2”. Bột mì và trứng trong @fig:rat-opening cũng theo tỉ số $3 : 2$: 3 cốc bột mì cho mỗi 2 quả trứng. Hai tỉ số có cùng các số, nhưng chúng nói về những thứ khác nhau. Một tỉ số luôn thuộc về hai đại lượng có tên, theo một thứ tự cố định: hạt sẫm so với hạt sáng, hoặc cốc bột mì so với trứng.

Vì sao định nghĩa có chữ “đơn vị”? Vì một tỉ số so sánh những lượng mà ta đo hoặc đếm. Bột mì được đong bằng cốc, còn trứng được đếm từng quả. Với các hạt, đơn vị của mỗi đại lượng là một hạt.

::: example ex:rat-read-ratios (Tỉ số trong đời sống hằng ngày)
- Một lớp học có 2 giáo viên cho mỗi 25 học sinh. Tỉ số của giáo viên với học sinh là $2 : 25$.
- Một ấm trà được pha với 1 thìa lá trà cho mỗi 2 cốc nước. Tỉ số của số thìa trà với số cốc nước là $1 : 2$.
- Một chiếc xe đạp có đĩa trước 48 răng và đĩa sau 16 răng. Tỉ số của số răng đĩa trước với số răng đĩa sau là $48 : 16$.
- Một bản đồ có 1 cm trên giấy cho mỗi 500 m trên mặt đất. Tỉ số là 1 cm so với 500 m. Trong @sec:order-and-units bạn sẽ thấy cách viết tỉ số này với một đơn vị.
:::

## Những nhóm lặp lại

Ý chính của tỉ số là một nhóm lặp lại. Một mẻ theo công thức là nhóm gồm 3 cốc bột và 2 quả trứng. Một lượt hạt là nhóm gồm 3 hạt sẫm và 2 hạt sáng. Khi nhóm lặp lại, cả hai đại lượng đều tăng, và chúng tăng theo cùng một thừa số.

::: proposition prop:rat-groups (Các nhóm lặp lại)
Hai đại lượng theo tỉ số $a : b$. Nếu có $n$ nhóm trọn vẹn, thì có $n \times a$ đơn vị của đại lượng thứ nhất và $n \times b$ đơn vị của đại lượng thứ hai. Vậy cả hai đại lượng đều bằng $n$ lần các số hạng của tỉ số.
:::

::: proof
Mỗi nhóm có $a$ đơn vị của đại lượng thứ nhất. Với $n$ nhóm thì có $n$ nhóm $a$ đơn vị, và $n$ nhóm $a$ là $n \times a$. Tương tự, có $n$ nhóm $b$ đơn vị của đại lượng thứ hai, tức là $n \times b$. Cả hai tổng đều đến từ cùng một số $n$ nhóm, nên cả hai đại lượng đều bằng $n$ lần các số hạng.
:::

Đó là lý do cụm từ “cho mỗi” nói về phép nhân. Với 3 mẻ, cả bột mì và trứng đều được nhân với 3. Các lượng không tăng thêm cùng một số: bột mì tăng thêm 6 cốc còn trứng tăng thêm 4 quả. Chúng tăng theo cùng một thừa số.

Một mô hình thanh cho thấy rõ các nhóm. Trong @fig:rat-bars mỗi đại lượng là một thanh gồm các ô bằng nhau, với 3 ô cho bột mì và 2 ô cho trứng. Mọi ô đều có cùng cỡ. Trong hình (a) mỗi ô là 1, cho một mẻ. Trong hình (b) mỗi ô là 3, cho ba mẻ.

::: figure fig:rat-bars {fig=s9-rat-bars width=1}
Tỉ số $3 : 2$ dưới dạng các thanh gồm những ô bằng nhau. (a) Với một mẻ, mỗi ô là 1, nên các thanh là 3 cốc và 2 quả trứng. (b) Với ba mẻ, mỗi ô là 3, nên các thanh là 9 cốc và 6 quả trứng. Số ô vẫn giữ nguyên.
:::

::: example ex:rat-scale-batches (Bánh kếp của Mai)
Công thức của Mai dùng 3 cốc bột mì cho mỗi 2 quả trứng. Bạn ấy có 10 quả trứng. Bạn ấy cần bao nhiêu bột mì?

Bước 1. Tìm số nhóm. Một nhóm có 2 quả trứng, và $10 \div 2 = 5$, nên 10 quả trứng tạo thành 5 nhóm.

Bước 2. Nhân số hạng kia với số nhóm. Mỗi nhóm có 3 cốc, và $5 \times 3 = 15$.

Bước 3. Trả lời và thử lại. Mai cần 15 cốc bột mì. Thử lại: 5 mẻ có $5 \times 3 = 15$ cốc và $5 \times 2 = 10$ quả trứng.
:::

## Tỉ số hay hiệu?

Bạn có thể so sánh hai số theo hai cách. Một cái cây cao 12 m và một cái cột cao 4 m. Bạn có thể nói cái cây cao hơn cái cột 8 m. Đây là phép so sánh bằng hiệu, dùng phép trừ: $12 - 4 = 8$. Hoặc bạn có thể nói cái cây cao gấp 3 lần cái cột. Đây là phép so sánh bằng tỉ số, dùng phép chia: $12 \div 4 = 3$. Tỉ số của hai chiều cao là $12 : 4$, cũng là phép so sánh như $3 : 1$. @fig:rat-compare cho thấy cả hai phép so sánh.

::: figure fig:rat-compare {fig=s9-rat-compare width=1}
Hai cách so sánh một cái cây cao 12 m với một cái cột cao 4 m. (a) Bằng hiệu: ô nét đứt là 8 m mà cái cây cao hơn. (b) Bằng tỉ số: ba cái cột xếp vừa dọc theo cái cây.
:::

Cả hai phép so sánh đều đúng. Câu chuyện cho bạn biết nó cần phép so sánh nào. Một câu hỏi có “nhiều hơn bao nhiêu” hay “dài hơn bao nhiêu” hỏi về một hiệu. Một câu hỏi có “cho mỗi”, “gấp bao nhiêu lần” hay “bằng mấy phần” hỏi về một tỉ số. Một công thức nấu ăn luôn cần một tỉ số, vì nó phải dùng được cho mẻ có cỡ bất kỳ.

::: example ex:rat-not-a-ratio (Một hiệu không phải là tỉ số)
Mai 12 tuổi và em trai bạn ấy 4 tuổi. Mai nói: “Chị gấp ba lần tuổi em.” Hôm nay điều đó đúng. Sau 4 năm nữa Mai 16 tuổi và em trai 8 tuổi, và tỉ số tuổi của hai chị em là $16 : 8$, cũng như $2 : 1$. Tỉ số tuổi của hai chị em thay đổi theo từng năm. Hiệu thì không thay đổi: Mai luôn hơn em 8 tuổi. Vậy với tuổi, hiệu là phép so sánh giữ nguyên. Tuổi là một phản ví dụ cho một tỉ số giữ nguyên: tuổi không đến theo những nhóm lặp lại.
:::

::: pitfall pit:rat-add-same (Cộng ở chỗ câu chuyện cần nhân)
Leo muốn một chuỗi hạt dài hơn với cùng mẫu. Bạn ấy có một chuỗi gồm 3 hạt sẫm và 2 hạt sáng, và bạn ấy thêm 4 hạt mỗi màu. Bây giờ bạn ấy có 7 hạt sẫm và 6 hạt sáng. Đó không phải là mẫu “3 cho mỗi 2”. Trong mẫu, số hạt sẫm gấp một rưỡi số hạt sáng: $2 \times 1.5 = 3$. Nhưng $6 \times 1.5 = 9$, và Leo có 7 hạt sẫm, không phải 9. Để giữ một tỉ số, hãy nhân cả hai số hạng với cùng một số. Để kiểm tra một thay đổi, hãy hỏi: lượng mới có phải là một số nhóm trọn vẹn không?
:::

::: check chk:rat-for-every
1. Một đĩa hoa quả có 4 quả táo cho mỗi 3 quả lê. Viết tỉ số của táo với lê.
2. Một công thức nấu cơm dùng 2 cốc nước cho mỗi cốc gạo. Bạn cần bao nhiêu nước cho 4 cốc gạo?
3. Một chuỗi hạt có 3 hạt sẫm cho mỗi 2 hạt sáng. Chuỗi có 18 hạt sẫm. Chuỗi có bao nhiêu hạt sáng?
4. Mai nói: “Cặp của mình nặng hơn cặp của Leo 2 kg.” Đây là phép so sánh bằng tỉ số hay bằng hiệu?
:::
