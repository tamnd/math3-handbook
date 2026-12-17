---
title: "Số nguyên tố: những số không tách ra được"
source: content/S4-big-numbers/09-prime-numbers/index.md
source_hash: "60739878"
translator: agent
reviewed_by: ""
---

Lan và Ben giúp cô giáo lát các viên gạch vuông lên mặt bàn trong lớp. Mỗi mặt bàn phải là một hình chữ nhật đầy đủ, không có chỗ trống và không thừa viên gạch nào. Lan được 12 viên gạch. Bạn ấy xếp thành 3 hàng, mỗi hàng 4 viên, rồi thử 2 hàng, mỗi hàng 6 viên. Cả hai cách đều được. Ben được 7 viên gạch. Bạn ấy thử xếp 2 hàng, nhưng thừa một viên. Bạn ấy thử 3 hàng, và lại thừa một viên. Hãy nhìn @fig:prime-opening.

::: figure fig:prime-opening {fig=s4-prime-opening width=1}
Hai bộ gạch. (a) 12 viên gạch của Lan xếp được 3 hàng 4 viên, và cũng xếp được 2 hàng 6 viên. (b) 7 viên gạch của Ben chỉ xếp được một hàng dài 7 viên. Khi xếp 2 hàng 3 viên thì thừa một viên.
:::

“Số bảy là một số bướng bỉnh,” Ben nói. “Nó chỉ xếp được một hàng dài.” Kim đếm trên đầu ngón tay. “Vậy 5 cũng bướng bỉnh, và 11 cũng thế. Nhưng 12 thì không.” Những số nào bướng bỉnh, và vì sao? Trong chương này bạn sẽ tìm ra câu trả lời. Những số này có một cái tên: chúng là các số nguyên tố. Chúng là những viên gạch xây nên mọi số khác, như bạn sẽ thấy ở cuối chương.

## Mục tiêu

Trong chương này bạn học cách:

- tìm mọi hình chữ nhật mà một bộ gạch có thể xếp được, và nối chúng với các thừa số của số đó;
- nói khi nào một số là số nguyên tố và khi nào là hợp số, và biết vì sao 1 không phải là số nào trong hai loại đó;
- kiểm tra một số có phải là số nguyên tố không bằng cách thử chia nó cho các số nhỏ;
- biết rằng 2 là số nguyên tố chẵn duy nhất;
- tìm mọi số nguyên tố đến 100 bằng sàng Eratosthenes;
- tách một hợp số thành các số nguyên tố, từng bước một, chẳng hạn $60 = 2 \times 2 \times 3 \times 5$.

## Trước khi bắt đầu

Bạn biết bảng cửu chương (S3, Chương 5) và phép chia có dư (S3, Chương 6 và 7). Bạn biết rằng trong $3 \times 7 = 21$, các số 3 và 7 là thừa số của 21 (S3, Chương 4). Bạn biết xếp các viên sỏi thành hàng và cột (S3, Chương 2). Ở Chương 8, bạn đã tìm mọi thừa số của một số theo từng cặp, và bạn đã làm quen với các bội của một số. Chương này dùng lại những ý đó.

::: note {for=parents}
Một số nguyên tố có đúng hai thừa số: 1 và chính nó. Chương này xây dựng ý đó từ các hình chữ nhật xếp bằng gạch, nên trẻ thấy số nguyên tố là số chỉ xếp được một hình chữ nhật, tức là một hàng. Hai lỗi hay gặp là coi 1 là số nguyên tố và nghĩ rằng mọi số lẻ đều là số nguyên tố: 9, 15 và 21 là số lẻ nhưng không phải số nguyên tố. Sàng Eratosthenes tìm các số nguyên tố đến 100 bằng cách gạch bỏ các bội, và đây là một hoạt động hay cho một buổi chiều yên tĩnh với cây bút chì. Mục thứ tư tách các số thành tích các số nguyên tố; tên gọi của việc này, và chứng minh rằng các số nguyên tố đó luôn như nhau, có trong S10. Ở nhà, hãy hỏi trẻ: “Con có xếp được một hình chữ nhật bằng 15 đồng xu không? Bằng 13 đồng xu thì sao?”
:::
