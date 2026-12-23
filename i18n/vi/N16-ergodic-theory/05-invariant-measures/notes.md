---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/05-invariant-measures/notes.md
source_hash: "e665543e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1937, Krylov và Bogolyubov chứng minh rằng một ánh xạ liên tục của một không gian mêtric compact có một độ đo bất biến [@krylov1937]. Oxtoby viết một bài tổng quan về lý thuyết này năm 1952 [@oxtoby1952].

Weyl chứng minh @thm:uqe-weyl-polynomial năm 1916 bằng các ước lượng tổng mũ [@weyl1916]. Furstenberg tìm ra @thm:uqe-furstenberg năm 1961, trong một bài báo cũng có một ánh xạ cực tiểu của xuyến với nhiều độ đo bất biến [@furstenberg1961]. Chứng minh định lý Weyl bằng các tích lệch nằm trong cuốn sách của ông [@furstenberg1981].

Dãy Thue-Morse đã ngầm có trong một bài báo của Prouhet từ năm 1851. Thue đưa nó ra năm 1906 trong một nghiên cứu về các từ không có sự lặp lại, và Morse tìm lại nó năm 1921 trong hình học của các mặt. Allouche và Shallit kể câu chuyện này [@allouche1999]. Morse và Hedlund biến phép dịch trên các dãy thành một đề tài riêng [@morse1938]. Michel nghiên cứu tính ergodic duy nhất của các phép thế nguyên thủy [@michel1976].

## Đi tiếp đến đâu

Chương 7 tìm phổ của các máy đếm cộng một có nhớ và của hệ Thue-Morse. Chương 8 so sánh các độ đo bất biến của một ánh xạ theo entropy của chúng. Chương 10 viết mỗi độ đo bất biến dưới dạng một trung bình của các độ đo ergodic. Tốc độ trong định lý Weyl thuộc về T19.

## Sách khác

Einsiedler và Ward trình bày đề tài này trong Chương 4 [@einsiedler2011], Walters trong Chương 6 [@walters1982] và Furstenberg trong Chương 3 [@furstenberg1981]. Chương 5 của cuốn sách của Queffélec viết về các hệ của các phép thế [@queffelec2010]. Kuipers và Niederreiter trình bày sự phân bố đều [@kuipers1974].

Mathlib có sự tồn tại của một độ đo bất biến dưới tên `exists_measurePreserving_probabilityMeasure`. Khẳng định của @thm:uqe-extreme về các điểm cực biên là `Ergodic.iff_mem_extremePoints`. Với một phép quay của một nhóm compact, `ergodic_mul_left_iff_denseRange_zpow` nói rằng nó là ergodic khi và chỉ khi các lũy thừa của phần tử ấy trù mật [@mathlib2026].
