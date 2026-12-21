---
title: Tính phi mâu thuẫn và độ mạnh của các lý thuyết kiểu
source: content/F7-type-theory/13-strength/index.md
source_hash: "4c6d738f"
translator: agent
reviewed_by: ""
---

Chương 3 đã chứng minh rằng phép tính có kiểu đơn giản không có chứng minh đóng nào của mệnh đề sai, và Chương 6 đã chứng minh điều tương tự cho Hệ F. Chương này chứng minh tính phi mâu thuẫn theo hai cách, bằng chuẩn hóa và bằng một mô hình trong các tập hợp. Sau đó chương đo độ mạnh của Lean so với lý thuyết tập hợp có các bản số không đạt tới được, và đặt các lý thuyết kiểu yếu hơn ở bên dưới nó. @fig:tstr-opening cho thấy chiếc thang này.

::: figure fig:tstr-opening {fig=f7-tstr-opening width=1.0}
Một chiếc thang các lý thuyết xếp theo độ mạnh phi mâu thuẫn, từ số học Heyting và số học Peano ở bậc thấp nhất tới ZFC với $n$ bản số không đạt tới được ở trên cùng. Mỗi bậc chứng minh tính phi mâu thuẫn của các bậc bên dưới nó, nhưng không chứng minh tính phi mâu thuẫn của chính nó. Các lý thuyết kiểu đứng bên cạnh các lý thuyết có cùng độ mạnh: Hệ T bên cạnh số học Peano, Hệ F bên cạnh số học bậc hai, và Lean với $n + 2$ vũ trụ ở trên ZFC với $n$ bản số không đạt tới được.
:::

Gói Go `examples/F7/tstr` tính mô hình tập hợp hữu hạn của phép tính có kiểu đơn giản. Nó cũng tìm chữ số của một hạng thức đóng có kiểu `Nat` trong nhân kiểm tra của Chương 9, hoặc tìm tiên đề làm nó dừng lại. Các khẳng định về Lean đã được kiểm tra bằng Lean 4.36.0 và Mathlib.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao một chứng minh tính phi mâu thuẫn cần một lý thuyết mạnh hơn;
- chứng minh tính phi mâu thuẫn từ chuẩn hóa, và chứng minh tính chính tắc;
- dựng mô hình tập hợp của phép tính có kiểu đơn giản và chứng minh tính đúng đắn của nó;
- nói các tiên đề của Lean phá vỡ điều gì và bảo toàn điều gì;
- đặt Lean, ZFC với các bản số không đạt tới được và lý thuyết kiểu Martin-Löf trên cùng một chiếc thang.

## Kiến thức cần có

Bạn cần định lý bất toàn thứ hai của Gödel (@thm:inc-second) từ F2, các định lý chuẩn hóa của các Chương 2, 6 và 9, các kiểu W (@def:indt-w-type), và ba tiên đề của Lean (@sec:lkern-axioms).
