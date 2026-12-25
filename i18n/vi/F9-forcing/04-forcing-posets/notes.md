---
title: "Ghi chú"
source: content/F9-forcing/04-forcing-posets/notes.md
source_hash: "7e40f36b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Cohen tìm ra phương pháp forcing năm 1963 [@cohen1963; @cohen1964]. Ông bắt đầu với một mô hình đếm được và dựng một dãy các điều kiện hữu hạn ngày càng mạnh, dãy này quyết định mỗi phát biểu về tập mới. Cùng năm đó, Robert Solovay nhận ra rằng phương pháp này dùng được cho mọi thứ tự bộ phận có các phần tử không tương thích và các tập trù mật. Sau đó ông dùng các bộ lọc generic, một ý tưởng được ghi nhận là của Azriel Lévy [@kanamori2008]. Joseph Shoenfield trình bày phương pháp forcing dưới dạng này tại một hội nghị ở Los Angeles năm 1967 [@shoenfield1971], và hầu hết các cuốn sách làm theo ông.

Bổ đề của Helena Rasiowa và Roman Sikorski có trước đó. Bổ đề này đến từ chứng minh của hai người cho định lý đầy đủ của logic năm 1950 [@rasiowasikorski1950]. Năm 1965, Solovay nghĩ đến việc dùng các phần tử của một đại số Boole đầy đủ làm giá trị của các phát biểu. Dana Scott chỉ ra rằng đại số này là đại số các tập mở chính quy, và hai người cùng phát triển phương pháp này [@kanamori2008; @scott1967]. Petr Vopěnka và nhóm seminar của ông ở Praha phát triển một cách tiếp cận tương tự [@kanamori2008].

## Đi tiếp từ đây

Chương 5 đặt tên cho các phần tử của mở rộng $M[G]$ và chứng minh rằng mỗi phát biểu đúng về $G$ được bảo đảm bởi một $p \in G$. Chương 6 dùng $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ để chỉ ra rằng giả thuyết continuum có thể sai. Chương 8 ghép các poset bằng tích và dùng $\operatorname{Fn}(I, J, \kappa)$ với $\kappa$ lớn hơn. Mục 9.2 đòi hỏi một bộ lọc gặp tất cả các tập của một họ không đếm được các tập trù mật.

## Sách khác

Các cuốn sách [@kunen2011, Chapters III and IV] và [@jech2003, Chapter 14] trình bày cùng các chủ đề này, và cuốn của Jech viết nhiều hơn về đại số Boole. Cuốn sách [@weaver2014] là một cuốn nhập môn ngắn dành cho các nhà toán học thuộc những ngành khác.

Mathlib có bổ đề của Rasiowa và Sikorski dưới tên `Order.idealOfCofinals` cùng với `Order.cofinal_meets_idealOfCofinals`, và có các phần tử với $\neg \neg a = a$ của một đại số Heyting dưới tên `Heyting.Regular` [@mathlib2026].
