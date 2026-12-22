---
title: "Kiểu phụ thuộc: Π, Σ và khối lập phương λ"
source: content/F7-type-theory/07-dependent-types/index.md
source_hash: "a081f921"
translator: agent
reviewed_by: ""
---

Trong Hệ F một kiểu có thể phụ thuộc vào một kiểu. Chương này cho phép một kiểu phụ thuộc vào một hạng thức. Kiểu $\mathrm{Vec}\,n$ của các vectơ có độ dài $n$ thay đổi theo $n$, và kiểu của phép nối tính ra độ dài của kết quả (@fig:dept-opening). Hai phép tạo kiểu mang sự phụ thuộc này: kiểu Π của các hàm có kiểu kết quả phụ thuộc vào đối số, và kiểu Σ của các cặp có kiểu thứ hai phụ thuộc vào phần thứ nhất.

::: figure fig:dept-opening {fig=f7-dept-opening width=1.0}
Nối một vectơ độ dài $2$ với một vectơ độ dài $3$. Kiểu của $\mathrm{append}$ là một kiểu Π trên hai độ dài, và kiểu kết quả $\mathrm{Vec}\,(n + m)$ của nó gọi tên chúng. Với $n = 2$ và $m = 3$ kiểu đó là $\mathrm{Vec}\,(2 + 3)$, và nó tính ra $\mathrm{Vec}\,5$.
:::

Barendregt đặt ba hướng phụ thuộc lên ba trục của một khối lập phương, với phép tính định kiểu đơn giản ở một đỉnh và phép tính các cấu trúc ở đỉnh đối diện. Một bộ kiểm tra cho kiểu phụ thuộc phải tính toán, vì $\mathrm{Vec}\,(2 + 3)$ và $\mathrm{Vec}\,5$ là cùng một kiểu. Gói Go `examples/F7/dept` là một bộ kiểm tra như vậy. Lean là ví dụ xuyên suốt, vì lõi của nó là một lý thuyết kiểu phụ thuộc.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các quy tắc cho kiểu Π và kiểu Σ, với mũi tên và $\forall$ là các trường hợp riêng của Π;
- giải thích vì sao `Exists` trong Lean không có phép chiếu thứ nhất;
- định nghĩa một hệ kiểu thuần, đặt một hệ vào khối lập phương λ, và chứng minh tính bảo toàn kiểu qua rút gọn;
- phát biểu phép tính các cấu trúc, và mã hóa logic bậc cao và đẳng thức Leibniz trong đó;
- kiểm tra các hạng thức bằng các quy tắc hai chiều và chuẩn hóa bằng tính giá trị;
- đọc một hạng thức Lean có các đối số ngầm định như một hạng thức của nhân kiểm tra.

## Kiến thức cần có

Từ F4 bạn cần kiểu hàm phụ thuộc (@def:typ-dependent-function-type), đẳng thức định nghĩa (@def:typ-definitional-equality) và mệnh đề là kiểu (@def:typ-propositions-as-types). Từ F2 bạn cần các quy tắc cho các lượng từ (@def:fnd-forall-rules). Từ Chương 2 bạn cần các quy tắc định kiểu và bổ đề sinh (@def:stlc-typing, @prop:stlc-generation). Từ Chương 5 bạn cần Hệ F (@def:sysf-typing). Chương 6 cho phương pháp đứng sau định lý chuẩn hóa của @sec:dept-coc (@thm:girsn-girard).
