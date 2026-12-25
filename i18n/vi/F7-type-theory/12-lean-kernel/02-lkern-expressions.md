---
title: Biểu thức và môi trường
source: content/F7-type-theory/12-lean-kernel/02-lkern-expressions.md
source_hash: "8ea15c11"
translator: agent
reviewed_by: ""
---

Nhân kiểm tra đọc các hạng thức ở một dạng duy nhất, kiểu `Lean.Expr`, và một môi trường cho các hằng ý nghĩa của chúng.

## Biểu thức của nhân kiểm tra

::: definition def:lkern-expression (Biểu thức của nhân kiểm tra)
Một **biểu thức của nhân kiểm tra** của Lean 4 là một giá trị của kiểu `Lean.Expr`, được dựng bởi mười hai hàm tạo:

1. `bvar i`, biến buộc có chỉ số de Bruijn $i$;
2. `fvar x`, một biến tự do, thay cho một giả thiết của ngữ cảnh cục bộ;
3. `mvar m`, một biến meta, một chỗ trống mà bộ tinh chế còn phải điền;
4. `sort u`, loại $\mathrm{Sort}\,u$ với một cấp $u$;
5. `const c us`, hằng có tên $c$ cùng một danh sách $us$ các cấp;
6. `app f a`, phép áp dụng $f$ vào $a$;
7. `lam x A b bi`, λ-hạng thức $\lambda x{:}A.\,b$, với một tên ràng buộc $x$ và thông tin ràng buộc $bi$;
8. `forallE x A B bi`, kiểu Π $\Pi x{:}A.\,B$;
9. `letE x A v b nd`, định nghĩa cục bộ $\mathrm{let}\ x : A := v;\ b$;
10. `lit l`, một literal: một số tự nhiên `natVal n` hoặc một xâu `strVal s`;
11. `mdata d e`, biểu thức $e$ với siêu dữ liệu $d$;
12. `proj S i e`, trường số $i$, đếm từ 0, của $e$, một hạng thức của cấu trúc $S$.

Một cấp là `zero`, `succ u`, `max u v`, `imax u v`, một tham số `param p`, hoặc một biến meta cấp.
:::

::: lean def:lkern-expression
:::

Thông tin ràng buộc của `lam` và `forallE`, cho biết đối số là tường minh, ngầm định hay là một thể hiện, là dành cho bộ tinh chế. Nhân kiểm tra bỏ qua nó, cũng như bỏ qua cờ `nd` của `letE` và siêu dữ liệu của `mdata`.

Nhân kiểm tra không chấp nhận biến meta nào. Trước khi kiểm tra một khai báo, nó xét xem kiểu và giá trị có chứa `mvar` hay `fvar` không, và nếu có thì nó từ chối khai báo. Các biến tự do chỉ xuất hiện bên trong bộ kiểm tra. Khi đi vào dưới toán tử ràng buộc của $\lambda x{:}A.\,b$, nó thay `bvar 0` trong $b$ bằng một `fvar` mới có kiểu $A$. Đây là cách locally nameless của Chương 1: các biến buộc là các số (@def:ulc-de-bruijn), còn các biến tự do có tên, nên không thể xảy ra hiện tượng bắt biến. Tên $x$ trong `lam x A b bi` chỉ được giữ lại để in ra.

`fun (f : N → N) (x : N) => f (f x)` là giá trị của định nghĩa `twice` trong một tệp nhỏ, tệp mà @sec:lkern-print-axioms xuất ra. Trong giá trị này mỗi `f` là `bvar 1` và `x` là `bvar 0`, vì một chỉ số de Bruijn đếm các toán tử ràng buộc nằm giữa một biến và toán tử ràng buộc của chính nó. @fig:lkern-expr vẽ cây này, cây mà `lkern -tree twice` in ra. Mũi tên `N → N` là một kiểu Π có phần thân không dùng biến của nó, với một tên ràng buộc do bộ tinh chế tự đặt ra.

::: figure fig:lkern-expr {fig=f7-lkern-expr width=1.0}
Biểu thức của nhân kiểm tra của `fun (f : N → N) (x : N) => f (f x)` dưới dạng một cây. Mỗi nút là một hàm tạo của `Lean.Expr`. Kiểu `N → N` của `f` là một nút `forallE`. Mỗi biến buộc có màu của toán tử ràng buộc của nó, với tên được ghi bên dưới toán tử ấy.
:::

Bộ tinh chế viết tường minh ký pháp, các lớp kiểu và các cấp của mỗi hằng, và mỗi số viết trong mã nguồn trở thành một phép áp dụng `OfNat.ofNat` vào một literal (@exr:lkern-expr-succ).

## Môi trường

::: definition def:lkern-environment (Môi trường của Lean)
[[typing-environment|Môi trường toàn cục]] của nhân kiểm tra ánh xạ các tên tới các hằng. Mỗi hằng có một tên, một danh sách các tham số cấp và một kiểu, và thuộc một trong tám loại:

1. một tiên đề, không có giá trị;
2. một định nghĩa, có một giá trị và một gợi ý rút gọn: `opaque`, `abbrev`, hoặc `regular h` với một độ cao $h$;
3. một định lý, có một giá trị;
4. một hằng mờ, có một giá trị mà nhân kiểm tra không bao giờ mở ra;
5. một trong bốn hằng của kiểu thương (@def:lkern-quot);
6. một kiểu quy nạp, cùng các tham số, các chỉ số và các hàm tạo của nó;
7. một hàm tạo, cùng kiểu quy nạp của nó và số trường của nó;
8. một hàm đệ quy nguyên thủy, cùng các quy tắc tính toán của nó.

Một khai báo chỉ được dùng các hằng đã có trong môi trường, trừ các kiểu và các hàm tạo của cùng một khối quy nạp tương hỗ, và mỗi tên chỉ được khai báo một lần.
:::

::: lean def:lkern-environment
:::

Đây là môi trường toàn cục của @def:cic-environment, với nhiều loại hơn. Nhân kiểm tra xét rằng kiểu của một định lý là một mệnh đề, và nó xử lý một định lý như thể có gợi ý `opaque`, nên phép kiểm tra của @sec:lkern-checking mở nó ra sau cùng. Một hằng mờ được kiểm tra như một định nghĩa, nhưng nó đi vào môi trường như một tiên đề có một nhân chứng đã biết, nên giá trị của nó không bao giờ được mở ra.

Nhân kiểm tra không tin cậy các gợi ý: một gợi ý chỉ sắp thứ tự việc mở ra trong @sec:lkern-checking, và mã nguồn của Lean nói rằng các gợi ý “chỉ ảnh hưởng đến hiệu năng”. Bộ tinh chế cho một định nghĩa độ cao bằng một cộng với độ cao lớn nhất của một định nghĩa thông thường trong giá trị của nó. Vậy trong tệp nhỏ ở trên, `twice` có độ cao 1, và `two := twice s z` có độ cao 2.

::: check chk:lkern-expressions
1. Hãy viết biểu thức của nhân kiểm tra của `fun (a b : Prop) => a` với các chỉ số de Bruijn.
2. Một chiến thuật để lại một biến meta trong một hạng thức chứng minh. Nhân kiểm tra làm gì với khai báo đó?
:::
