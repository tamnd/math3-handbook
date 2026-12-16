---
title: Chữ và số
source: content/S13-data-and-chance/01-asking-questions/02-ask-kinds.md
source_hash: "7487b9d4"
translator: agent
reviewed_by: ""
---

Mai lập một bảng về sáu học sinh của lớp mình, ở @fig:ask-kinds. Với mỗi học sinh, bạn ấy ghi cách đến trường, số phút đến trường, số anh chị em, tháng sinh và cỡ giày. Một số câu trả lời là chữ, như “xe buýt” hoặc “tháng Năm”. Những câu trả lời còn lại là số. Mai tìm được số trung bình cộng của số phút, nhưng không tìm được số trung bình cộng của các cách đến trường. Số trung bình cộng của “đi bộ” và “xe buýt” là gì? Loại dữ liệu quyết định ta có thể làm gì với chúng.

::: figure fig:ask-kinds {fig=s13-ask-kinds width=1}
Dữ liệu về sáu học sinh. Mỗi hàng là một học sinh, và mỗi cột là một câu hỏi. Hai cột được tô màu, cách đến trường và tháng sinh, chứa dữ liệu định tính. Các cột còn lại chứa dữ liệu định lượng.
:::

## Hai loại dữ liệu

::: definition def:ask-kinds (Dữ liệu định tính và dữ liệu định lượng) {lean="none: the school names for data whose values are names of groups and for data whose values are counts or measurements"}
Dữ liệu là **dữ liệu định tính** khi mỗi giá trị dữ liệu xếp một thành viên của nhóm vào một trong vài loại, như một màu, một tháng hoặc một cách đến trường. Dữ liệu là **dữ liệu định lượng** khi mỗi giá trị dữ liệu là một số dùng để đếm hoặc đo một thứ gì đó, như số con vật nuôi, một khoảng thời gian hoặc một độ dài.
:::

Trong bảng của Mai, cách đến trường và tháng sinh là dữ liệu định tính. Số phút đến trường, số anh chị em và cỡ giày là dữ liệu định lượng. Tên của các học sinh không phải là dữ liệu về một câu hỏi. Chúng chỉ để phân biệt các hàng.

Với dữ liệu định lượng, ta có thể tính toán. Ta có thể cộng các số phút, tìm số trung bình cộng của chúng, hoặc nói rằng Leo cần nhiều hơn Mai 13 phút. Với dữ liệu định tính, ta chỉ có thể đếm. Ta có thể nói rằng hai trong sáu học sinh đi xe buýt, và “đi bộ” phổ biến như “xe buýt” trong bảng này. Ta không thể cộng hai cách đến trường.

Dữ liệu định lượng có hai dạng. Một số đếm, như số anh chị em của một học sinh, luôn là một số tự nhiên. Một số đo, như một khoảng thời gian hoặc một độ dài, có thể là bất kỳ số nào trong một khoảng, và ta làm tròn nó đến một đơn vị mà ta chọn, như một phút hoặc một xăng-ti-mét.

::: example ex:ask-sort-data (Phân loại dữ liệu)
Hãy nói mỗi bộ dữ liệu là định tính hay định lượng.

1. Loại quả yêu thích của mỗi học sinh trong một lớp.
2. Khối lượng của mỗi quả táo trong một thùng, tính bằng gam.
3. Số bàn thắng trong mỗi trận của một mùa bóng đá.
4. Màu của mỗi chiếc ô tô trong một bãi đỗ xe.

Dữ liệu của 1 và 4 là định tính, vì mỗi giá trị là tên của một loại. Dữ liệu của 2 và 3 là định lượng. Các khối lượng là số đo, và các bàn thắng là số đếm.
:::

::: example ex:ask-numbers-names (Một phản ví dụ: những con số là tên)
Mỗi cầu thủ của một đội bóng đá có một số trên áo, như 7 hoặc 10. Những số này là dữ liệu định tính, dù chúng được viết bằng chữ số. Con số gọi tên cầu thủ và không đếm hay đo thứ gì cả. Số trung bình cộng của các số áo của một đội không có nghĩa gì: hai đội có thể có cùng các cầu thủ nhưng khác số áo. Số điện thoại, số tuyến xe buýt và số nhà cũng là những tên thuộc loại này.
:::

## Chọn loại dữ liệu

Cùng một câu hỏi có thể cho dữ liệu loại này hoặc loại kia, tùy cách ta hỏi. “Bạn đến trường bằng cách nào?” cho dữ liệu định tính. “Bạn cần bao nhiêu phút để đến trường?” cho dữ liệu định lượng. Đôi khi ta cố ý biến dữ liệu định lượng thành các loại, ví dụ “dưới 10 phút”, “10 đến 19 phút” và “20 phút trở lên”. Trong Chương 2, ta làm như vậy để vẽ một biểu đồ tần số ghép nhóm.

::: example ex:ask-plan-kind (Loại dữ liệu nào, và ta làm được gì?)
Sam hỏi từng học sinh trong lớp mình ba câu: “Bạn sinh vào tháng nào?”, “Tháng trước bạn đọc bao nhiêu cuốn sách?” và “Bạn cao bao nhiêu xăng-ti-mét?”. Hãy nói mỗi câu hỏi cho loại dữ liệu nào, và một việc mà Sam có thể làm với dữ liệu đó.

Bước 1. Tháng sinh là dữ liệu định tính. Sam có thể đếm số học sinh sinh vào mỗi tháng, và tìm tháng phổ biến nhất.

Bước 2. Số sách là dữ liệu định lượng, và là một số đếm. Sam có thể tìm tổng số sách và số trung bình cộng của mỗi học sinh.

Bước 3. Chiều cao là dữ liệu định lượng, và là một số đo. Sam có thể tìm học sinh cao nhất và học sinh thấp nhất, và hiệu chiều cao của hai bạn.
:::

::: pitfall pit:ask-mean-of-names (Số trung bình cộng của các loại)
Minh viết tháng sinh của các bạn mình dưới dạng số: tháng Một là 1, tháng Hai là 2, và cứ thế. Các bạn của Minh sinh vào tháng Một, tháng Hai và tháng Mười Hai, nên Minh có các số 1, 2 và 12, với số trung bình cộng là 5. Minh nói: “Tính trung bình, các bạn mình sinh vào tháng Năm.” Nhưng không bạn nào sinh gần tháng Năm, và tháng Mười Hai nằm ngay cạnh tháng Một. Các số 1 đến 12 chỉ gọi tên các tháng, nên số trung bình cộng của chúng không cho ta biết điều gì. Hãy đếm dữ liệu định tính, và đừng tính toán với chúng.
:::

::: check chk:ask-kinds
1. Cỡ giày của một học sinh là dữ liệu định tính hay định lượng? Hãng giày là dữ liệu định tính hay định lượng?
2. Hãy nêu một câu hỏi thống kê cho dữ liệu định tính và một câu hỏi cho dữ liệu định lượng, cả hai về con vật nuôi.
3. Leo cộng số nhà của các học sinh trong lớp mình rồi chia cho số học sinh. Vì sao câu trả lời của bạn ấy không có nghĩa gì?
4. “Số của tuyến xe buýt mà mỗi học sinh đi” là dữ liệu định tính hay định lượng?
:::
