---
title: "Các cách sắp xếp: hoán vị và n!"
source: content/S21-counting-and-probability/02-lining-up/index.md
source_hash: "8189baac"
translator: agent
reviewed_by: ""
---

Mười người khách đến dự một bữa tối. Chủ nhà xếp mười cái ghế thành một hàng ở một bên của một cái bàn dài. Các vị khách có thể ngồi theo bao nhiêu thứ tự khác nhau? Trước khi tính, hãy đoán thử: đáp án có lớn hơn một triệu không?

::: figure fig:pmn-opening {fig=s21-pmn-opening width=0.85}
Các thứ tự của ba người khách $A$, $B$ và $C$ trên ba cái ghế. Ghế thứ nhất có 3 phương án, ghế thứ hai có 2 phương án và ghế cuối có 1 phương án. 6 lá cho 6 thứ tự.
:::

Hãy bắt đầu với ba người khách, như ở @fig:pmn-opening. Ghế thứ nhất có 3 phương án. Với mỗi phương án, còn 2 người khách cho ghế thứ hai, và sau đó còn 1 người khách cho ghế cuối. Vậy có $3 \cdot 2 \cdot 1 = 6$ thứ tự. Với mười người khách, cùng lập luận đó cho $10 \cdot 9 \cdot 8 \cdots 2 \cdot 1 = 3\,628\,800$ thứ tự. Nếu các vị khách đổi thứ tự mỗi phút một lần, cả ngày lẫn đêm, họ cần gần 7 năm để ngồi theo mọi thứ tự.

::: note {for=teachers}
Cả chương là một ứng dụng của quy tắc nhân ở Chương 1, @thm:mpr-product và @cor:mpr-steps, trong đó số phương án giảm đi một ở mỗi bước. @sec:pmn-orders đếm các thứ tự của mọi phần tử của một tập hợp. @sec:pmn-factorial đưa ra giai thừa, giải thích vì sao $0! = 1$, và xét một khối người ngồi cạnh nhau. @sec:pmn-some đếm các danh sách gồm một số phần tử. @sec:pmn-repeats đếm các từ tạo từ những chữ cái lặp lại, như BANANA, bằng cách đánh nhãn các chữ cái giống nhau. @sec:pmn-circle đếm các cách xếp chỗ ở một bàn tròn bằng cách cố định một người. Ý tưởng của @sec:pmn-repeats, đếm mỗi đối tượng nhiều lần rồi chia, là ý tưởng của Chương 3. Hãy dành thời gian cho nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. đếm các thứ tự của $n$ đồ vật khác nhau và tính toán với giai thừa $n!$;
2. đếm các danh sách gồm $k$ đồ vật khác nhau chọn từ $n$ đồ vật, có thứ tự;
3. đếm các từ tạo từ những chữ cái lặp lại;
4. đếm các cách xếp chỗ cho nhiều người quanh một bàn tròn;
5. dùng khối cho những đồ vật phải ở cạnh nhau, và nói được khi nào phải chia một số đếm.

## Những gì bạn cần

Từ Chương 1, bạn cần [[multiplication-principle]] cho nhiều bước, @cor:mpr-steps, [[addition-principle]], và [[letter-string|xâu]]. Các danh sách theo thứ tự từ điển, từ @sec:mpr-lists, giúp bạn kiểm tra một số đếm trên một trường hợp nhỏ.
