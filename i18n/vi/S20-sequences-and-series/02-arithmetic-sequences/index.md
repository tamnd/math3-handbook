---
title: "Cùng một bước: cấp số cộng"
source: content/S20-sequences-and-series/02-arithmetic-sequences/index.md
source_hash: "b35391d5"
translator: agent
reviewed_by: ""
---

Một nhà hát có 30 hàng ghế. Hàng 1, ở phía trước, có 20 ghế, và mỗi hàng có nhiều hơn hàng ngay phía trước nó 2 ghế. Hàng 30 có bao nhiêu ghế? Có hàng nào có đúng 50 ghế không? Có hàng nào có 51 ghế không?

::: figure fig:ari-opening {fig=s20-ari-opening width=1}
Năm hàng đầu của nhà hát, nhìn từ trên xuống. Mỗi hàng có nhiều hơn hàng ngay phía trước nó một ghế ở mỗi bên, nên các hàng có 20, 22, 24, 26 và 28 ghế.
:::

Bạn có thể đếm dần từng hàng: 20, 22, 24, và cứ thế, 29 lần. Nhưng có một cách ngắn hơn. Để đi từ hàng 1 tới hàng 30, ta bước 29 bước, và mỗi bước thêm 2 ghế. Vậy hàng 30 có $20 + 29 \cdot 2 = 78$ ghế. Trong chương này ta nghiên cứu các dãy số giống dãy này, trong đó mỗi số hạng bằng số hạng đứng trước cộng với cùng một số. Đó là các dãy số đơn giản nhất sau các dãy hằng, và chúng có ở khắp nơi: trong ghế ngồi, cầu thang, lịch, hàng rào và tiền tiết kiệm có lãi đơn.

::: note {for=teachers}
@sec:ari-same-step định nghĩa cấp số cộng bằng quy tắc bước của nó, kiểm tra nó bằng dãy hiệu, và lưu ý rằng một vài hiệu bằng nhau không chứng minh được điều gì. @sec:ari-nth-term chứng minh công thức $a_n = a_1 + (n - 1)d$ và dùng nó để tìm số hạng, kiểm tra các số, và đếm số số hạng của một danh sách. Số đếm $\frac{q - p}{d} + 1$ là chỗ chính mà học sinh hay đếm lệch một. @sec:ari-graphs chứng minh rằng một dãy số là cấp số cộng khi và chỉ khi $a_n = pn + q$, nên các điểm của nó nằm trên một đường thẳng có hệ số góc $d$. @sec:ari-middle chứng minh rằng mỗi số hạng là trung bình cộng của hai số hạng kề nó, và $a_m + a_n = a_p + a_q$ khi $m + n = p + q$. Điều cuối cùng này chuẩn bị cho các tổng của Chương 3. @sec:ari-uses áp dụng các ý tưởng vào cốc, lãi đơn, lịch và số dư. Mọi mệnh đề đều có chứng minh, và các chứng minh chỉ dùng đại số của S14 và S15.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. xác định một dãy số có phải là cấp số cộng không, và tìm công sai của nó;
2. tìm số hạng bất kỳ của một cấp số cộng từ số hạng đầu và công sai, hoặc từ hai số hạng của nó;
3. xác định một số có phải là một số hạng không, và đếm số số hạng của một danh sách như $13, 17, 21, \dots, 405$ mà không bị lệch một;
4. mô tả một cấp số cộng như một hàm số bậc nhất của $n$, và hiểu $d$ là hệ số góc của đồ thị của nó;
5. dùng tính chất mỗi số hạng là trung bình cộng của hai số hạng kề nó, và đặt các số vào giữa hai số để được một cấp số cộng;
6. mô hình hóa các chồng đồ vật, cầu thang, lịch và lãi đơn bằng cấp số cộng.

## Kiến thức cần có

Từ Chương 1, bạn cần [[number-sequence|dãy số]], các [[sequence-term|số hạng]] $a_1, a_2, a_3, \dots$ của chúng, công thức của [[nth-term|số hạng thứ n]], và [[difference-sequence|dãy hiệu]]. Từ S8, bạn cần [[step-rule|quy tắc bước]] và [[general-rule|quy tắc tổng quát]] của một quy luật, và [[mean|số trung bình cộng]] của hai số. Từ S14, bạn cần [[linear-function|hàm số bậc nhất]] $f(x) = mx + b$ và [[slope-of-line|hệ số góc]] của một đường thẳng. Từ S9, bạn cần [[simple-interest|lãi đơn]]. Từ S15, bạn cần giải phương trình bậc nhất và phương trình bậc hai.
