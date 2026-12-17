---
title: Mẫu ngẫu nhiên
source: content/S13-data-and-chance/06-samples/03-smp-random.md
source_hash: "168be7a5"
translator: agent
reviewed_by: ""
---

Mai nên chọn 40 học sinh của mình như thế nào? Mọi cách chọn thiên vị một số học sinh đều bị lệch. Vì vậy bạn ấy dùng một cách không thiên vị ai: bạn ấy để may rủi chọn.

## Chọn bằng may rủi

::: definition def:smp-random (Mẫu ngẫu nhiên) {lean="none: the school description of a random sample by a fair draw in which every group of the same size has the same chance, before probability is defined"}
Một **mẫu ngẫu nhiên** gồm $n$ phần tử được chọn bằng một cách cho mọi nhóm $n$ phần tử của tổng thể cùng một cơ hội được làm mẫu. Một cách như vậy là viết mỗi tên lên một tấm thẻ giống nhau, trộn kỹ các thẻ trong một cái hộp, và bốc $n$ thẻ mà không nhìn.
:::

Chương 7 nói chính xác “cùng một cơ hội” nghĩa là gì. Bây giờ, việc bốc thăm công bằng từ một cái hộp là mô hình của chúng ta.

Với 600 học sinh, làm thẻ thì chậm. Thay vào đó, Mai cho mỗi học sinh một số từ 001 đến 600 và dùng các chữ số ngẫu nhiên. Một bảng chữ số ngẫu nhiên liệt kê các chữ số được tạo ra bằng một cách dựa vào may rủi, như một vòng quay công bằng có mười phần. Máy tính cầm tay hoặc máy tính cũng có thể tạo ra số ngẫu nhiên. @fig:smp-digits cho thấy một phần của một bảng chữ số ngẫu nhiên, đọc theo từng nhóm ba chữ số.

::: figure fig:smp-digits {fig=s13-smp-digits width=0.85}
Một bảng các số ngẫu nhiên có ba chữ số. Đọc dọc theo các hàng, các số được tô màu là 10 số đầu tiên từ 001 đến 600 chưa xuất hiện trước đó.
:::

::: example ex:smp-digits (Chọn 10 trong 600 học sinh)
Dùng @fig:smp-digits để chọn một mẫu ngẫu nhiên gồm 10 trong 600 học sinh.

Bước 1. Cho mỗi học sinh một số từ 001 đến 600, chẳng hạn theo thứ tự trong danh sách của trường.

Bước 2. Đọc bảng dọc theo các hàng, mỗi lần ba chữ số: 482, 917, 056, 733, 482, 260, và cứ thế.

Bước 3. Giữ một số khi nó nằm từ 001 đến 600 và chưa xuất hiện trước đó. Bỏ qua 917 và 733, vì chúng quá lớn, và bỏ qua số 482 thứ hai. Về sau, bỏ qua 000.

Bước 4. 10 số đầu tiên được giữ là 482, 056, 260, 391, 004, 127, 573, 238, 341 và 519. Những học sinh mang các số này là mẫu.
:::

::: example ex:smp-not-random (Một phản ví dụ: gặp ai thì hỏi người đó)
Ben đi ngang qua sân trường vào giờ ra chơi và dừng 40 học sinh mà bạn ấy gặp. Bạn ấy nói rằng mình đã chọn các bạn đó “một cách ngẫu nhiên”. Nhưng những học sinh ở thư viện, trong lớp học hay ốm ở nhà thì không bao giờ được chọn, và Ben có thể dừng những bạn trông thân thiện. Một cách chọn không có kế hoạch không phải là một mẫu ngẫu nhiên. Một mẫu ngẫu nhiên cần một cách dựa vào may rủi, như thẻ hoặc chữ số ngẫu nhiên.
:::

## Ước lượng từ một mẫu ngẫu nhiên

Với một mẫu ngẫu nhiên, phân số của mẫu là một ước lượng tốt cho phân số của tổng thể, và số trung bình cộng của mẫu là một ước lượng tốt cho số trung bình cộng của tổng thể. Ước lượng không chắc chắn, nhưng nó không nghiêng về một phía. Ước lượng một số lượng cũng không bao giờ mâu thuẫn với những điều chắc chắn của @prop:smp-sure.

::: proposition prop:smp-estimate (Ước lượng nằm trong các giới hạn chắc chắn)
Một tổng thể có $N$ phần tử, và một mẫu gồm $n$ phần tử trong đó có $a$ phần tử có một tính chất nào đó. Khi đó ước lượng $\dfrac{a}{n} \times N$ nằm từ $a$ đến $N - n + a$.
:::

::: proof
Vì $N \geq n$, ta có $\dfrac{a}{n} \times N \geq \dfrac{a}{n} \times n = a$. Với giới hạn còn lại,
$$
(N - n + a) - \frac{a}{n} \times N = (N - n) - \frac{a}{n} \times (N - n) = (N - n) \times \left(1 - \frac{a}{n}\right).
$$
Cả hai thừa số đều không âm, vì $N \geq n$ và $a \leq n$. Vậy ước lượng không lớn hơn $N - n + a$.
:::

Ví dụ, mẫu ngẫu nhiên 40 học sinh của Mai có thời gian đọc sách trung bình là 72 phút, và 6 trong 40 bạn đi xe đạp. Bạn ấy báo với thầy hiệu trưởng: “Chúng em ước lượng rằng học sinh đọc sách khoảng 72 phút mỗi tuần, và khoảng 90 trong 600 học sinh đi xe đạp.”

::: pitfall pit:smp-random-exact (Một mẫu ngẫu nhiên không cho câu trả lời chính xác)
Bạn của Mai nói: “Mẫu của cậu là ngẫu nhiên, nên 90 là số học sinh đi xe đạp thật.” Điều này sai. Một mẫu ngẫu nhiên thì công bằng, nhưng vẫn có thể không may. Một mẫu ngẫu nhiên 40 học sinh khác sẽ cho một ước lượng khác. Mục tiếp theo cho thấy các ước lượng từ các mẫu ngẫu nhiên dao động bao nhiêu.
:::

::: check chk:smp-random
1. Hãy mô tả cách chọn một mẫu ngẫu nhiên gồm 5 học sinh từ một lớp 30 học sinh bằng thẻ.
2. Dùng @fig:smp-digits, bắt đầu từ đầu hàng thứ ba, để chọn 3 trong 600 học sinh.
3. Trong một mẫu ngẫu nhiên gồm 50 trong 1200 học sinh của một trường, có 9 bạn chơi cờ vua. Hãy ước lượng số học sinh chơi cờ vua của trường.
4. Leo chọn cứ mỗi tên thứ mười trong danh sách lớp, theo thứ tự bảng chữ cái. Hai học sinh đứng cạnh nhau trong danh sách có thể cùng nằm trong mẫu của bạn ấy không? Đó có phải một mẫu ngẫu nhiên theo định nghĩa của chúng ta không?
:::
