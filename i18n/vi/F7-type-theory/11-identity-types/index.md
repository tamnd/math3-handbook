---
title: Kiểu đồng nhất và một cái nhìn về tính đơn trị
source: content/F7-type-theory/11-identity-types/index.md
source_hash: "9c28fd4e"
translator: agent
reviewed_by: ""
---

Chương 8 đã khai báo đẳng thức như một họ quy nạp với một hàm tạo, và Chương 9 đã kiểm tra nó trong một nhân kiểm tra. Chương này hỏi một chứng minh của $a = b$ là gì, và đưa ra hai câu trả lời. Trong Lean, một chứng minh của một phương trình không mang nội dung gì: một phương trình là một mệnh đề, và hai chứng minh bất kỳ của nó đều bằng nhau. Trong lý thuyết kiểu của Martin-Löf, một chứng minh của một phương trình có thể mang thông tin, và hình ảnh đúng là một đường giữa hai điểm của một không gian. @fig:idty-opening cho thấy hình ảnh này.

::: figure fig:idty-opening {fig=f7-idty-opening width=1.0}
Hai điểm $a$ và $b$ của một không gian có một lỗ thủng, và hai đường $p$ và $q$ từ $a$ tới $b$. Mỗi đường là một chứng minh của $\mathrm{Id}_A(a, b)$. Bên trái, hai đường đi vòng qua cùng một phía của lỗ thủng, và một đồng luân, vẽ thành dải tô bóng, chuyển $p$ thành $q$: nó là một chứng minh của $\mathrm{Id}_{\mathrm{Id}_A(a, b)}(p, q)$. Bên phải, hai đường đi vòng qua hai phía khác nhau, và không có đồng luân nào nối chúng.
:::

Chương này phát biểu các quy tắc của kiểu đồng nhất cùng hàm khử J của nó, chứng minh bằng quy nạp đường rằng các đường lập thành một grupoit, và di chuyển các hạng thức dọc theo các đường bằng phép vận chuyển. Sau đó chương hỏi liệu hai chứng minh bất kỳ của một phương trình có bằng nhau không. Các quy tắc không quyết định câu hỏi này, và một mô hình của Hofmann và Streicher cho thấy điều đó. Tính ngoại diên của hàm cũng không được quyết định. Phần cuối đọc các kiểu như các không gian, định nghĩa các tương đương, và phát biểu tiên đề đơn trị của Voevodsky, tiên đề nói rằng các kiểu tương đương thì bằng nhau. Tính đơn trị mâu thuẫn với Lean, và chương chứng minh điều này trong Lean. Gói Go `examples/F7/idty` thêm kiểu đồng nhất vào nhân kiểm tra của Chương 9 và kiểm tra các chứng minh của các luật grupoit bằng quy nạp đường.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu các quy tắc của kiểu đồng nhất, với J và quy tắc tính toán của nó, và dùng quy nạp đường;
- chứng minh các luật grupoit của các đường, và tính phép vận chuyển dọc một đường;
- phát biểu tính duy nhất của chứng minh đồng nhất và tiên đề K, chứng minh rằng chúng tương đương, và nói vì sao các quy tắc không chứng minh được chúng;
- nói tính ngoại diên của hàm thêm vào điều gì và Lean có được nó từ đâu;
- định nghĩa các kiểu co rút được, các mệnh đề, các tập và các ánh xạ khả nghịch hai phía, và phát biểu tiên đề đơn trị;
- chứng minh rằng tính đơn trị mâu thuẫn với Lean, và nói Mathlib dùng gì thay cho nó.

## Kiến thức cần có

Từ F4 bạn cần đẳng thức trong Lean và phép viết lại như một phép khử (@prop:tac-rw-is-eq-rec), cùng tính ngoại diên của hàm suy ra từ các kiểu thương (@prop:sfq-funext-from-quot). Từ Chương 7 bạn cần các kiểu Π (@def:dept-pi), các kiểu Σ (@def:dept-sigma) và phép chuyển đổi (@def:dept-conversion). Từ Chương 8 bạn cần các hàm đệ quy nguyên thủy (@def:indt-recursor) và các họ quy nạp (@def:indt-family). Từ Chương 9 bạn cần các quy tắc của phép tính (@def:cic-judgement) và nhân kiểm tra của nó (@alg:cic-kernel).
