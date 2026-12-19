---
title: Tóm tắt
source: content/F7-type-theory/05-system-f/summary.md
source_hash: "fcc98254"
translator: agent
reviewed_by: ""
---

- Hệ F thêm các biến kiểu, các kiểu $\forall X.A$, và các hạng thức $\Lambda X.M$ và $M\,[A]$ vào phép tính λ có kiểu đơn giản (@def:sysf-types, @def:sysf-typing). Một hạng thức phục vụ mọi kiểu (@fig:sysf-opening), và một bộ kiểm tra theo một quy tắc cho mỗi dạng hạng thức (@alg:sysf-check).
- Phép thế, tính bảo toàn kiểu qua rút gọn và định lý Church-Rosser đúng như trong Chương 2 (@prop:sysf-substitution, @thm:sysf-subject-reduction, @thm:sysf-church-rosser). Theo phong cách Curry, tính định kiểu được và việc kiểm tra kiểu là không quyết định được (@thm:sysf-wells).
- Hệ F mã hóa các giá trị chân lý, các số, các tích, các tổng, các danh sách và kiểu rỗng bằng những gì chúng làm (@def:sysf-encoding). Các hạng thức chuẩn đóng của các mã hóa là những hạng thức như mong đợi (@prop:sysf-booleans), số học hoạt động được (@prop:sysf-numerals), và hàm đứng trước định nghĩa được, với thời gian tuyến tính theo $n$ (@prop:sysf-predecessor, @fig:sysf-pred).
- Đọc như logic, Hệ F là logic mệnh đề bậc hai, và nó định nghĩa $\wedge$, $\vee$, $\bot$ và $\exists$ cùng các quy tắc của chúng (@prop:sysf-connectives).
- Lượng từ $\forall X$ chạy trên mọi kiểu, kể cả chính nó. Tính phi vị từ này loại trừ một mô hình trong các tập (@thm:sysf-reynolds); trong Lean nó chỉ được phép cho `Prop`.
- Diễn giải quan hệ của các kiểu cho định lý trừu tượng hóa: mọi hạng thức đều có quan hệ với chính nó (@def:sysf-relation, @lem:sysf-relation, @thm:sysf-abstraction, @fig:sysf-relation). Các định lý miễn phí của nó nói rằng một hạng thức có kiểu $\forall X.X \to X$ là hàm đồng nhất và một hạng thức có kiểu $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ giao hoán với $\mathrm{map}$ (@thm:sysf-identity, @prop:sysf-map, @fig:sysf-free-theorem), đó là hình vuông của một phép biến đổi tự nhiên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\forall X.A$ | kiểu của các hạng thức dùng được ở mọi kiểu $X$ | @sec:sysf-rules |
| $\Lambda X.M$ | phép trừu tượng hóa một hạng thức trên một biến kiểu | @sec:sysf-rules |
| $M\,[A]$ | phép áp dụng một hạng thức lên một kiểu | @sec:sysf-rules |
| $\operatorname{FTV}(A)$ | các biến kiểu tự do của một kiểu, hoặc của một ngữ cảnh | @sec:sysf-rules |
| $\lvert M \rvert$ | bản xóa kiểu của một hạng thức, với các kiểu bị bỏ đi | @sec:sysf-rules |
| $\mathrm{Bool}$, $\mathrm{Nat}$, $\mathrm{List}\,A$ | các giá trị chân lý, các số và các danh sách đã mã hóa | @sec:sysf-encodings |
| $A \times B$, $A + B$ | tích và tổng đã mã hóa | @sec:sysf-encodings |
| $\bot$ | kiểu rỗng, $\forall X.X$, của Hệ F | @sec:sysf-encodings |
| $\exists Y.A$ | lượng từ tồn tại đã mã hóa | @sec:sysf-logic |
| $R : B \leftrightarrow C$ | một quan hệ giữa các hạng thức đóng của hai kiểu | @sec:sysf-parametricity |
| $[\![A]\!]\rho$ | diễn giải quan hệ của một kiểu trong một môi trường | @sec:sysf-parametricity |
| $\rho_1 A$, $\rho_2 A$ | hai thể hiện của một kiểu dưới một môi trường | @sec:sysf-parametricity |
