---
title: "Ghi chú"
source: content/N16-ergodic-theory/02-recurrence/notes.md
source_hash: "dce06bb5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré chứng minh định lý này năm 1890 trong bài báo của ông về bài toán ba vật [@poincare1890]. Zermelo dùng nó để chống lại lý thuyết cơ học về nhiệt năm 1896, và Boltzmann trả lời trong cùng năm đó [@zermelo1896; @boltzmann1896]. Kac tìm ra thời gian quay lại trung bình năm 1947, cho các dãy dừng gồm các biến ngẫu nhiên [@kac1947]. Phép biến đổi cảm sinh có từ bài báo năm 1943 của Kakutani [@kakutani1943]. Halmos và Rokhlin nghiên cứu ánh xạ bảo toàn độ đo “tổng quát” năm 1944 và 1948 [@halmos1944; @rokhlin1948], và bổ đề về các tháp mang tên Rokhlin. Phân tích Hopf mang tên tác giả của một cuốn sách thuở đầu về lý thuyết ergodic, in năm 1937 [@hopf1937].

Van der Waerden chứng minh định lý của ông năm 1927 bằng một phép quy nạp kép trên các cách tô màu hữu hạn [@waerden1927]. Chứng minh bằng tính hồi quy là của Furstenberg và Weiss, trong một bài báo năm 1978 cũng xét nhiều ánh xạ giao hoán với nhau [@furstenbergweiss1978].

## Đi tiếp đến đâu

Các cột trên một tập trở lại trong Chương 6 với liên phân số. Chương 8 dùng các tháp cho entropy, và Chương 9 cho các đẳng cấu. Chương 11 chứng minh sự hồi quy bội khi có độ đo, và nhờ đó chứng minh định lý Szemerédi.

## Sách khác

[@petersen1983, Section 2.3] trình bày sự hồi quy khi có độ đo, và Mục 4.3 của sách đó trình bày định lý van der Waerden. [@einsiedler2011, Chapter 2] có sự hồi quy và tính ergodic trong cùng một chương. [@furstenberg1981, Chapters 1 and 2] là nguồn cho sự hồi quy trong các không gian compact và cách dùng nó cho các cách tô màu. Về các chứng minh bằng phép đếm, xem [@graham1990].

Mathlib có định lý Poincaré dưới tên `MeasureTheory.Conservative.ae_mem_imp_frequently_image_mem`, cho các ánh xạ không tiêu tán, cùng với `MeasureTheory.MeasurePreserving.conservative` cho các độ đo hữu hạn. @prop:prc-soon gần với `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem_of_measure_univ_lt_mul_measure`, và @thm:prc-vdw được suy ra từ `Combinatorics.exists_mono_homothetic_copy` [@mathlib2026].
