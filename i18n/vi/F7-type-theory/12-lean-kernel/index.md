---
title: Nhân kiểm tra của Lean và ba tiên đề của nó
source: content/F7-type-theory/12-lean-kernel/index.md
source_hash: "dd8273af"
translator: agent
reviewed_by: ""
---

F4 đã tin cậy Lean thông qua một nhân kiểm tra nhỏ và ba tiên đề, và Chương 9 đã dựng một nhân kiểm tra cho phép tính các cấu trúc quy nạp. Chương này đọc chính nhân kiểm tra của Lean 4: các biểu thức của nó, phép kiểm tra đẳng thức định nghĩa của nó và các kiểu thương của nó. Sau đó chương đọc ba tiên đề, chứng minh định lý Diaconescu và ý nghĩa của `#print axioms`, rồi liệt kê những gì một chứng minh đã được Lean kiểm tra vẫn đòi ta phải tin cậy. @fig:lkern-opening cho thấy đường đi của một khai báo qua Lean.

::: figure fig:lkern-opening {fig=f7-lkern-opening width=1.0}
Đường đi của một khai báo từ văn bản nguồn tới môi trường. Bộ phân tích cú pháp và bộ tinh chế, cùng với các chiến thuật và các lớp kiểu, dựng một khai báo không có biến meta nào, và nhân kiểm tra, được tô màu, xét nó. Các trình kiểm tra độc lập kiểm tra lại bản xuất của nó. Chỉ phần được tô màu là phải được tin cậy.
:::

Gói Go `examples/F7/lkern` đọc định dạng xuất của Lean 4, tính `#print axioms`, và kiểm tra một đoạn của một bản xuất bằng nhân kiểm tra của Chương 9. Mỗi khẳng định về Lean trong chương này đã được kiểm tra bằng Lean 4.36.0, và các khẳng định về Mathlib được kiểm tra với phiên bản mà math3-lean dùng.

## Mục tiêu

Sau chương này, bạn có thể:

- kể tên các hàm tạo của một biểu thức của nhân kiểm tra và các loại hằng của Lean;
- theo dõi phép kiểm tra đẳng thức định nghĩa của Lean, với phép mở ra lười theo độ cao;
- phát biểu η cho cấu trúc và tính không phân biệt chứng minh như các quy tắc của nhân kiểm tra, và nói các literal thay cho cái gì;
- đưa ra bốn hằng của kiểu thương, và lần theo tính ngoại diên của hàm trong nhân kiểm tra;
- chứng minh định lý Diaconescu, và đọc `Classical.em` từng dòng một;
- nói `#print axioms` tính cái gì, và chứng minh rằng danh sách tiên đề của nó là đủ;
- đọc định dạng xuất, và nói những gì một chứng minh đã được Lean kiểm tra vẫn đòi ta phải tin cậy.

## Kiến thức cần có

Từ F4 bạn cần nhân kiểm tra và sự tinh chế (@def:tac-proof-kernel, @def:tac-elaboration), các tiên đề chuẩn (@def:tac-standard-axioms), và các kiểu thương cùng với tính ngoại diên của hàm (@def:sfq-quotient-type, @prop:sfq-funext-from-quot). Từ Chương 1 bạn cần các chỉ số de Bruijn (@def:ulc-de-bruijn), và từ Chương 8 các hàm đệ quy nguyên thủy (@def:indt-recursor). Từ Chương 9 bạn cần môi trường toàn cục (@def:cic-environment) và nhân kiểm tra cùng với dạng chuẩn tắc đầu yếu và phép kiểm tra chuyển đổi của nó (@alg:cic-kernel, @alg:cic-whnf, @alg:cic-defeq). Từ Chương 10 bạn cần tính không phân biệt chứng minh (@prop:univ-irrelevance), và từ Chương 11 lý do Lean có tính duy nhất của chứng minh đồng nhất (@prop:idty-lean-uip).
