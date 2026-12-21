---
title: "Phép tính λ không định kiểu"
source: content/F7-type-theory/01-untyped-lambda/index.md
source_hash: "bc2edb81"
translator: agent
reviewed_by: ""
---

Trong F4 mọi hàm đều được viết bằng `fun`, và Lean tính toán với nó: `(fun x => x ^ 2 + 1) 3` cho `10`. Các quy tắc của phép tính toán đó là gì, khi các số, các kiểu và mọi đặc điểm khác bị bỏ đi? Chương này trả lời bằng phép tính λ không định kiểu của Church. Các hạng thức của nó là các biến, các phép áp dụng $M N$ và các hàm $\lambda x.M$, và nó có một quy tắc tính toán: $(\lambda x.M) N$ trở thành $M$ với $N$ đặt vào chỗ $x$. @fig:ulc-opening cho thấy quy tắc này hoạt động trên hạng thức $(\lambda x.xx)((\lambda y.y)z)$. Hạng thức có hai chỗ mà quy tắc áp dụng được, nên nó có thể tính theo hai cách; nhưng mọi cách đều kết thúc tại cùng một hạng thức $zz$.

::: figure fig:ulc-opening {fig=f7-ulc-opening width=1.0}
Đồ thị rút gọn của $(\lambda x.xx)((\lambda y.y)z)$. Mỗi hộp là một hạng thức mà hạng thức trên cùng đạt tới, và mỗi mũi tên là một bước của quy tắc. Một số đường đi mất hai bước và một số mất ba bước, nhưng mọi đường đi đều kết thúc tại $zz$, hạng thức duy nhất không có bước nào đi ra.
:::

Chương này định nghĩa các hạng thức cùng các biến tự do và ràng buộc của chúng, và phép đổi tên các biến ràng buộc làm cho hai hạng thức là như nhau. Nó định nghĩa phép thế với phép đổi tên ngăn một biến tự do bị bắt, rồi viết cùng các hạng thức đó bằng chỉ số de Bruijn, các số thay cho các biến ràng buộc, đó là cách Lean và mọi chương trình của tập này lưu trữ chúng. Nó định nghĩa phép rút gọn β và phép rút gọn η, và các hạng thức có và không có dạng chuẩn tắc. Định lý chính là định lý Church-Rosser: hai phép rút gọn của một hạng thức luôn có thể được nối lại, nên một hạng thức có nhiều nhất một dạng chuẩn tắc. Chứng minh dùng khai triển đầy đủ $M^*$ của một hạng thức, phép co mọi redex của nó cùng một lúc. Các mục cuối so sánh thứ tự co các redex, và nói vì sao một phép tính trong đó mọi hạng thức đều có thể được áp dụng cho chính nó không thể dùng làm một logic. Gói Go `examples/F7/ulc` phân tích cú pháp các hạng thức, dịch chúng sang chỉ số, thực hiện phép thế, rút gọn với một vết được in ra và tính $M^*$, để mọi phép rút gọn trong văn bản đều có thể được kiểm tra trên máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- đọc và viết các λ-hạng thức thuần, vẽ chúng thành cây, và tìm các biến tự do của chúng;
- quyết định hai hạng thức có tương đương α hay không, và thế một hạng thức cho một biến với phép đổi tên tránh bắt biến;
- dịch một hạng thức sang chỉ số de Bruijn và ngược lại, và dịch chuyển và thế trên các chỉ số;
- rút gọn một hạng thức bằng β và bằng η, tìm dạng chuẩn tắc của nó khi nó có, và đưa ra các hạng thức chuẩn hóa yếu nhưng không chuẩn hóa mạnh;
- chứng minh định lý Church-Rosser bằng phép rút gọn song song và khai triển đầy đủ, và kết luận rằng dạng chuẩn tắc là duy nhất;
- chạy thứ tự chuẩn tắc và thứ tự áp dụng trên một hạng thức, và nói vì sao thứ tự chuẩn tắc tìm được một dạng chuẩn tắc khi thứ tự áp dụng không tìm được.

## Kiến thức cần có

Từ F1 bạn cần các biến ràng buộc (@sec:for-all-there-exists), hàm (@def:function), quan hệ, và chứng minh bằng quy nạp. Từ F2 bạn cần các lần xuất hiện tự do của một biến và phép thế một hạng thức cho một biến trong một công thức, với điều kiện hạng thức đó thế được (@def:fol-term-substitution, @def:fol-substitutable, @fig:fol-capture). Từ F4 bạn cần các hàm trong Lean viết bằng `fun` và kiểu của chúng (@sec:typ-functions), đẳng thức định nghĩa (@def:typ-definitional-equality), và nhân kiểm tra của Lean (@def:tac-proof-kernel). Bạn không cần F5: chương về phép tính λ của nó dùng phép tính này như một mô hình tính toán, và mục Liên kết ở cuối chương này nói hai chương gặp nhau ở đâu.
