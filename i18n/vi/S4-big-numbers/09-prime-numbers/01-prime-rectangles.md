---
title: Những số chỉ có một hình chữ nhật
source: content/S4-big-numbers/09-prime-numbers/01-prime-rectangles.md
source_hash: "aaa51f03"
translator: agent
reviewed_by: ""
---

Lấy 12 viên gạch và xếp thành một hình chữ nhật. Bạn có thể xếp 1 hàng 12 viên, 2 hàng 6 viên, hoặc 3 hàng 4 viên. Bạn cũng có thể xếp 4 hàng 3 viên, nhưng đó chính là hình chữ nhật 3 hàng 4 viên sau khi xoay một phần tư vòng, nên ta chỉ đếm nó một lần. @fig:prime-rect-12 vẽ ba hình chữ nhật đó.

::: figure fig:prime-rect-12 {fig=s4-prime-rect-12 width=1}
Ba hình chữ nhật của 12 viên gạch: 1 hàng 12 viên, 2 hàng 6 viên và 3 hàng 4 viên.
:::

## Hình chữ nhật và thừa số

Mỗi hình chữ nhật cho một phép nhân: $1 \times 12 = 12$, $2 \times 6 = 12$ và $3 \times 4 = 12$. Số hàng và số viên gạch trong một hàng là các thừa số của 12. Hãy nhớ lại từ S3 và Chương 8: một thừa số của 12 là một số tự nhiên chia hết 12, không có dư. Hai thừa số nhân với nhau bằng 12 tạo thành một cặp thừa số, và mỗi cặp thừa số là một hình chữ nhật.

Vậy các hình chữ nhật cho thấy mọi thừa số của 12: 1, 2, 3, 4, 6 và 12. Mỗi hình chữ nhật cho hai thừa số: số hàng và độ dài của một hàng. Các viên gạch cho thấy điều đó mà không cần làm phép chia nào.

::: example ex:prime-factors-18 (Các hình chữ nhật của 18)
Tìm mọi hình chữ nhật của 18 viên gạch, và mọi thừa số của 18.

*Đáp án.* Thử 1 hàng, 2 hàng, 3 hàng, và cứ thế tiếp tục. 1 hàng 18 viên được. 2 hàng 9 viên được, vì $2 \times 9 = 18$. 3 hàng 6 viên được. 4 hàng không được, vì $4 \times 4 = 16$ và $4 \times 5 = 20$. 5 hàng cũng không được. 6 hàng 3 viên là 3 hàng 6 viên sau khi xoay, nên ta có thể dừng lại. Các hình chữ nhật là $1 \times 18$, $2 \times 9$ và $3 \times 6$, và các thừa số là 1, 2, 3, 6, 9 và 18.
:::

## Chỉ một hình chữ nhật

Bây giờ hãy làm như vậy với mỗi số từ 1 đến 12. @fig:prime-table vẽ mọi hình chữ nhật.

::: figure fig:prime-table {fig=s4-prime-table width=1}
Các hình chữ nhật của 1 đến 12 viên gạch. Các số được tô màu 2, 3, 5, 7 và 11 chỉ xếp được một hình chữ nhật, là một hàng. Số 1 là một viên gạch.
:::

Có những số xếp được hai hoặc ba hình chữ nhật. Nhưng 2, 3, 5, 7 và 11 chỉ xếp được một: một hàng duy nhất. Các số này chỉ có hai thừa số là 1 và chính số đó. Bảy viên gạch chỉ có thể là 1 hàng 7 viên, nên các thừa số của 7 là 1 và 7.

Một **số nguyên tố** là một số tự nhiên có đúng hai thừa số: 1 và chính nó. Các viên gạch của nó chỉ xếp được một hình chữ nhật, là một hàng. Vậy 2, 3, 5, 7 và 11 là các số nguyên tố. Để cho gọn, ta thường nói “7 là nguyên tố” thay cho “7 là số nguyên tố”.

Một **hợp số** là một số tự nhiên lớn hơn 1 có nhiều hơn hai thừa số. Các viên gạch của nó xếp được một hình chữ nhật có từ 2 hàng trở lên. Vậy 4, 6, 8, 9, 10 và 12 là các hợp số. Một hợp số tách ra được thành tích của hai số nhỏ hơn, chẳng hạn $9 = 3 \times 3$. Một số nguyên tố không tách ra được theo cách này.

::: example ex:prime-sort (Số nguyên tố hay hợp số?)
13 là số nguyên tố hay hợp số? Còn 15 thì sao?

*Đáp án.* Với 13, thử 2 hàng, 3 hàng, 4 hàng, 5 hàng và 6 hàng. Lần nào cũng thừa gạch: $13 = 2 \times 6 + 1$, $13 = 3 \times 4 + 1$, và cứ thế. Rồi 7 hàng 2 viên cần 14 viên gạch, quá nhiều. Vậy với 7 hàng trở lên, mỗi hàng có 1 viên, và đó là hàng dài sau khi xoay. Vậy 13 chỉ xếp được 1 hàng 13 viên, và các thừa số của nó là 1 và 13. Nó là số nguyên tố. Với 15, 3 hàng 5 viên được, vì $3 \times 5 = 15$. Vậy 15 có các thừa số 1, 3, 5 và 15. Nó là hợp số.
:::

## Còn số 1 thì sao?

Một viên gạch cũng xếp được một hình chữ nhật: một hình vuông. Vậy 1 có phải là số nguyên tố không? Không. Số 1 chỉ có một thừa số, là chính số 1. Một số nguyên tố phải có đúng hai thừa số, là hai số khác nhau, và 1 không có hai thừa số đó. Vậy 1 không phải là số nguyên tố, và cũng không phải là hợp số. Nó đứng riêng một mình một loại.

::: pitfall pit:prime-one (1 không phải là số nguyên tố)
Kim nói rằng 1 là số nguyên tố, vì nó không có thừa số nào ngoài 1 và chính nó. Nhưng với số 1, “1 và chính nó” là cùng một số, nên 1 chỉ có một thừa số. Một số nguyên tố có đúng hai thừa số khác nhau. Số nguyên tố nhỏ nhất là 2.
:::

Vậy mỗi số tự nhiên lớn hơn 1 hoặc là số nguyên tố, hoặc là hợp số. Nó xếp được một hình chữ nhật, hoặc xếp được nhiều hơn.

::: check chk:prime-rectangles
1. Vẽ mọi hình chữ nhật của 10 viên gạch. Viết các thừa số của 10.
2. Trong các số sau, số nào là số nguyên tố: 4, 5, 9, 11?
3. Vì sao 1 không phải là số nguyên tố?
:::
