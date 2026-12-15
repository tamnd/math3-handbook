---
title: "Chia các số có dấu"
source: content/S10-integers-and-rational-numbers/06-dividing-integers/index.md
source_hash: "49e83aa4"
translator: agent
reviewed_by: ""
---

Vào một buổi tối mùa đông, nhiệt độ ở một làng trên núi giảm đều. Trong 3 giờ nó giảm 12 độ. Mỗi giờ nó thay đổi bao nhiêu? Giảm 12 độ là một sự thay đổi $-12$. Ta cần một sự thay đổi mỗi giờ mà lấy 3 lần thì được $-12$. Vì $3 \times (-4) = -12$, sự thay đổi mỗi giờ là $-4$. Vậy $(-12) \div 3 = -4$. @fig:idv-opening cho thấy ba bước bằng nhau trên trục số.

::: figure fig:idv-opening {fig=s10-idv-opening width=0.8}
Nhiệt độ giảm 12 độ trong 3 giờ với tốc độ đều. Sự thay đổi $-12$ gồm ba sự thay đổi bằng nhau, mỗi sự thay đổi là $-4$, nên $(-12) \div 3 = -4$.
:::

Bây giờ hãy đặt câu hỏi thứ hai. Nhiệt độ tiếp tục giảm 4 độ mỗi giờ. Cần bao nhiêu giờ để nó giảm 20 độ? Ta cần số giờ $c$ sao cho $c \times (-4) = -20$. Đáp số là 5, nên $(-20) \div (-4) = 5$. Một số âm chia cho một số âm cho một số dương.

Chương này tìm mọi quy tắc chia các số có dấu. Bạn không phải học chúng như những điều mới. Phép chia làm ngược phép nhân, nên mỗi quy tắc chia đến từ một quy tắc nhân ở Chương 5. Chương này cũng giải thích vì sao không số nào chia được cho 0. Cuối chương, bạn dùng phép chia để tìm trung bình cộng của các nhiệt độ và các sự thay đổi, và trung bình cộng có thể là số âm.

::: note {for=teachers}
Chương này định nghĩa $a \div b$ là số $c$ sao cho $c \times b = a$, với $b$ khác 0. Khi đó mọi quy tắc đều đến từ Chương 5, và mọi thương đều kiểm tra được bằng cách nhân ngược lại. Hãy yêu cầu học sinh làm phép kiểm tra này mỗi lần, nói to nếu có thể. Quy tắc dấu của thương giống quy tắc dấu của tích, và một chứng minh ngắn cho thấy vì sao. Phép chia cho 0 có riêng một mục, vì nhiều người lớn nhớ câu “không được chia cho 0” mà không biết lý do. Lý do nằm trong một dòng: $c \times 0 = 0$ với mọi $c$. Các lỗi hay gặp là cho $(-18) \div (-6)$ dấu âm, viết $5 \div 0 = 0$, và bỏ dấu khi tìm trung bình cộng. Wu [@wu2020] trình bày phép chia các số có dấu theo cùng cách này.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm thương $a \div b$ là số $c$ sao cho $c \times b = a$, và kiểm tra một thương bằng cách nhân ngược lại;
- giải thích quy tắc dấu của thương từ quy tắc dấu của tích;
- chia các số nguyên và số thập phân với dấu bất kỳ;
- giải thích vì sao $a \div 0$ không có giá trị, với mọi số $a$;
- tìm trung bình cộng của một dãy nhiệt độ hay sự thay đổi có số âm, và tìm một giá trị còn thiếu từ trung bình cộng.

## Trước khi bắt đầu

Bạn cần các quy tắc nhân số có dấu ở Chương 5, [[opposite-number|số đối]] của một số ở Chương 2, và các quy tắc cộng ở Chương 3. Bạn cũng cần phép chia số tự nhiên và số thập phân, và trung bình cộng của một dãy số, từ những cuốn sách trước.
