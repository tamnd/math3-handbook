---
title: "Tính chuẩn hóa mạnh của Hệ F"
source: content/F7-type-theory/06-girard-normalization/index.md
source_hash: "29a56d6c"
translator: agent
reviewed_by: ""
---

Chương 2 đã chứng minh bằng phương pháp của Tait rằng mọi phép rút gọn của một hạng thức có kiểu đơn giản đều dừng. Chương 5 để ngỏ cùng câu hỏi đó cho Hệ F, và ba kết quả ở đó chờ câu trả lời. Đó là: các hạng thức đóng của $\mathrm{Bool}$ là $\mathrm{true}$ và $\mathrm{false}$, kiểu $\forall X.X$ không có hạng thức đóng nào, và do đó logic mệnh đề bậc hai là phi mâu thuẫn. Chương này chứng minh định lý của Girard: mọi hạng thức của Hệ F đều chuẩn hóa mạnh. Chứng minh đi theo kế hoạch của Tait, với một thay đổi. Một kiểu được đọc như một tập các hạng thức có ba tính chất đóng, một ứng viên khả quy, và kiểu $\forall X.A$ được đọc như giao trên mọi ứng viên (@fig:girsn-opening).

::: figure fig:girsn-opening {fig=f7-girsn-opening width=1.0}
Kế hoạch của chương trong năm ô. Các ứng viên khả quy (@sec:girsn-candidates) cho cách diễn giải các kiểu (@sec:girsn-interpretation). Tính thích đáng đặt mỗi hạng thức có kiểu vào diễn giải của kiểu của nó, và do đó hạng thức đó chuẩn hóa mạnh (@sec:girsn-girard). Tính phi mâu thuẫn suy ra từ đó (@sec:girsn-consistency). Ô cuối cùng là cái giá: chứng minh lượng hóa trên mọi tập hạng thức, nên số học bậc hai không thực hiện được nó.
:::

Thay đổi này có cái giá của nó. Định nghĩa lượng hóa trên mọi tập hạng thức, nên chứng minh dùng nhiều toán học hơn những gì số học bậc hai cho, và theo định lý bất toàn thứ hai của Gödel nó không thể dùng ít hơn. Cùng sức mạnh đó thể hiện ở những gì Hệ F tính được: mọi hàm mà số học bậc hai chứng minh được là toàn phần, trong đó có hàm Ackermann-Péter. Gói Go `examples/F7/girsn` tính độ dài của phép rút gọn dài nhất của một hạng thức bằng một bảng ghi nhớ, và kiểm thử các điều kiện của một ứng viên trên các tập hạng thức hữu hạn. Lean phát biểu các điều kiện như các vị từ thuộc sort `Prop`, và tính phi vị từ của `Prop` cho phép chứng minh đi qua.

## Mục tiêu

Sau chương này, bạn có thể:

- nói vì sao định nghĩa tính khả quy của Tait không có trường hợp cho $\forall X.A$;
- phát biểu các điều kiện CR1, CR2 và CR3, kiểm tra chúng trên một tập hạng thức, và tìm ứng viên nhỏ nhất;
- định nghĩa diễn giải của một kiểu bằng các ứng viên và chứng minh tính chất thế của nó;
- chứng minh rằng mọi hạng thức của Hệ F đều chuẩn hóa mạnh, và suy ra tính phi mâu thuẫn của logic mệnh đề bậc hai;
- giải thích vì sao chứng minh không thể thực hiện trong số học bậc hai, và định nghĩa hàm Ackermann-Péter trong Hệ F;
- viết các điều kiện của một ứng viên trong Lean, và chỉ ra chỗ `Prop` là phi vị từ trong chúng.

## Kiến thức cần có

Từ Chương 2, bạn cần phương pháp của Tait (@sec:stlc-tait): các tập $\mathrm{Red}_A$, các điều kiện CR1 đến CR3 (@prop:stlc-reducible-sn) và bổ đề về các phép trừu tượng hóa (@lem:stlc-abstraction). Từ Chương 5, bạn cần các quy tắc của Hệ F theo phong cách Church và Curry (@def:sysf-typing), phép xóa kiểu, và các hạng thức chuẩn đóng của các mã hóa (@prop:sysf-booleans). Từ Chương 1, bạn cần các hạng thức chuẩn hóa mạnh và $\nu(M)$ (@def:ulc-normalizing). Từ F2, bạn cần định lý bất toàn thứ hai (@thm:inc-second), và từ F5, hàm Ackermann-Péter (@def:prec-ackermann).
