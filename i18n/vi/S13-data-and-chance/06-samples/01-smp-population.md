---
title: Tổng thể và mẫu
source: content/S13-data-and-chance/06-samples/01-smp-population.md
source_hash: "b9e695d6"
translator: agent
reviewed_by: ""
---

Mỗi câu hỏi thống kê đều nói về một nhóm nào đó. Câu hỏi của thầy hiệu trưởng nói về cả 600 học sinh, nhưng Mai chỉ hỏi 40 bạn trong số đó. Ta cần tên gọi cho hai nhóm này.

## Cả nhóm và một phần của nó

::: definition def:smp-population (Tổng thể và mẫu) {lean="none: the school words for the whole group that a statistical question is about and for the part of it whose data are collected"}
**Tổng thể** của một câu hỏi thống kê là cả nhóm người hoặc vật mà câu hỏi nói về. Một **mẫu** là một phần của tổng thể mà ta thu thập dữ liệu. Một cuộc khảo sát mọi phần tử của tổng thể là một cuộc điều tra toàn bộ.
:::

Với câu hỏi của thầy hiệu trưởng, tổng thể là 600 học sinh của trường, và mẫu là 40 học sinh mà Mai hỏi. Các giá trị dữ liệu là số phút đọc sách của 40 học sinh đó.

Vì sao không hỏi tất cả mọi người? Một cuộc điều tra toàn bộ một tổng thể lớn tốn nhiều thời gian và tiền bạc. Đôi khi điều tra toàn bộ thậm chí không thể làm được. Để kiểm tra một viên pin dùng được bao lâu, nhà máy phải dùng hết nó. Nếu kiểm tra mọi viên pin, nhà máy sẽ không còn viên nào để bán. Vì vậy nhà máy kiểm tra một mẫu gồm các viên pin.

::: example ex:smp-name (Gọi tên tổng thể và mẫu)
1. Một thị trấn muốn biết có bao nhiêu gia đình nuôi chó. Thị trấn hỏi 200 trong số 8000 gia đình của mình. Tổng thể là 8000 gia đình, và mẫu là 200 gia đình được hỏi.
2. Kim muốn biết khối lượng trung bình của những quả táo trên cây của ông bạn ấy. Bạn ấy cân 15 quả táo. Tổng thể là tất cả các quả táo trên cây, và mẫu là 15 quả táo đó.
3. Một nhà máy làm 3000 chiếc bút mỗi ngày và kiểm tra 30 chiếc. Tổng thể là 3000 chiếc bút của ngày hôm đó, và mẫu là 30 chiếc bút được kiểm tra.
:::

::: example ex:smp-not-sample (Một phản ví dụ: một nhóm nằm ngoài tổng thể)
Anh họ của Mai học ở một trường khác, và Mai hỏi 40 học sinh ở đó về việc đọc sách. 40 học sinh này không phải là một mẫu cho câu hỏi của thầy hiệu trưởng. Các bạn ấy không thuộc tổng thể, tức học sinh trường của Mai. Câu trả lời của các bạn có thể thú vị, nhưng chúng mô tả một nhóm khác.
:::

## Từ mẫu đến tổng thể

Mai hỏi 40 học sinh của mình xem các bạn đến trường bằng cách nào, và 6 bạn đi xe đạp. Đó là $\tfrac{6}{40}$ của mẫu. Nếu mẫu giống tổng thể, thì khoảng cùng phân số đó của 600 học sinh đi xe đạp. Ta gọi một con số như vậy là một ước lượng.

::: example ex:smp-estimate (Ước lượng một số lượng)
Trong mẫu 40 học sinh của Mai, có 6 bạn đi xe đạp. Hãy ước lượng số học sinh của trường đi xe đạp.

Bước 1. Phân số của mẫu là $\dfrac{6}{40} = \dfrac{3}{20}$.

Bước 2. Lấy cùng phân số đó của tổng thể: $\dfrac{3}{20} \times 600 = 90$.

Bước 3. Viết câu trả lời thành một ước lượng: khoảng 90 trong 600 học sinh đi xe đạp.
:::

Mai có thể chắc chắn đến đâu về con số 90? Nếu không biết 40 học sinh được chọn thế nào, bạn ấy chỉ chắc chắn được rất ít.

::: proposition prop:smp-sure (Điều một mẫu cho biết chắc chắn)
Một tổng thể có $N$ phần tử, và một mẫu gồm $n$ phần tử trong đó có $a$ phần tử có một tính chất nào đó. Khi đó số phần tử của tổng thể có tính chất đó ít nhất là $a$ và nhiều nhất là $N - n + a$.
:::

::: proof
$a$ phần tử của mẫu có tính chất đó là các phần tử của tổng thể, nên tổng thể có ít nhất $a$ phần tử như vậy. $n - a$ phần tử của mẫu không có tính chất đó cũng là các phần tử của tổng thể. Vậy ít nhất $n - a$ phần tử của tổng thể không có tính chất đó. Các phần tử còn lại, nhiều nhất là $N - (n - a) = N - n + a$ phần tử, có thể có tính chất đó.
:::

Với mẫu của Mai, số học sinh đi xe đạp trong trường ít nhất là 6 và nhiều nhất là $600 - 40 + 6 = 566$. Các giới hạn này chắc chắn, nhưng gần như không nói lên điều gì. Ước lượng 90 có ích hơn nhiều, nhưng không chắc chắn. Nó chỉ tốt bằng cách chọn mẫu. Hai mục tiếp theo nói về cách chọn này.

::: pitfall pit:smp-exact (Một ước lượng không phải là một số đếm chính xác)
Ben báo cáo: “Đúng 90 học sinh trường mình đi xe đạp.” Con số 90 đến từ một mẫu, nên nó là một ước lượng. Một mẫu 40 học sinh khác có thể cho 5 hoặc 8 bạn đi xe đạp, và ước lượng là 75 hoặc 120. Hãy viết “khoảng 90”, và nhớ rằng con số thật có thể khác.
:::

::: check chk:smp-population
1. Một nhà máy làm 5000 bóng đèn mỗi ngày, và 50 bóng trong số đó được kiểm tra. Hãy gọi tên tổng thể và mẫu.
2. Vì sao nhà máy không kiểm tra mọi bóng đèn cho đến khi nó cháy?
3. Trong một mẫu gồm 50 học sinh của một trường có 800 học sinh, có 12 bạn đeo kính. Hãy ước lượng số học sinh của trường đeo kính.
4. Với câu 3, @prop:smp-sure cho biết điều gì?
:::
