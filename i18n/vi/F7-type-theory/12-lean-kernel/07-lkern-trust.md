---
title: Những gì vẫn có thể sai
source: content/F7-type-theory/12-lean-kernel/07-lkern-trust.md
source_hash: "1f3f0a5c"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn de Bruijn chuyển sự tin cậy từ toàn bộ Lean sang nhân kiểm tra và ba tiên đề, nhưng không loại bỏ nó.

## Lỗi trong nhân kiểm tra

Hai lỗi được tìm thấy trong nhân kiểm tra của Lean 4 vào tháng 7 năm 2026 cho thấy một lỗi của nhân kiểm tra trông như thế nào. Mỗi lỗi được sửa trong vòng một ngày sau khi được báo, và Lean 4.36.0 có cả hai bản sửa.

Trong issue 14484 của kho mã Lean 4, Hulin chỉ ra rằng nhân kiểm tra không xét giá trị của một khai báo `opaque` xem có biến tự do hay không, như nó làm với các định nghĩa và định lý. Một siêu chương trình có thể trước hết khiến nhân kiểm tra ghi lại một kiểu cho một biến tự do trong bộ nhớ đệm của nó, rồi thêm một hằng opaque có kiểu `False` mà giá trị là biến tự do đó. Bản sửa, pull request 14498, khiến nhân kiểm tra xét cả các giá trị opaque. Nó ghi chú rằng định dạng xuất không thể biểu diễn một biến tự do, nên các trình kiểm tra độc lập của @sec:lkern-print-axioms không bị ảnh hưởng.

Trong issue 14576, một chứng minh của `False` không dùng tiên đề nào được tìm thấy trong khi người ta kiểm tra một chứng minh được cho là của giả thuyết Collatz trong Lean. Nhân kiểm tra đã chấp nhận một phép chiếu mà cấu trúc của nó không khớp với giá trị mà nó chiếu, sau khi một kiểu quy nạp lồng với các tham số định kiểu sai đã được chấp nhận. Bản sửa, pull request 14577, khiến nhân kiểm tra xét các tham số của mỗi lần xuất hiện lồng, điều mà phép dịch các kiểu lồng (@def:indt-declaration) đã bỏ đi. Carneiro báo cáo một lỗi thứ ba, được tìm thấy trong khi ông viết `lean4lean` [@carneiro2024].

## Những lối đi vòng qua nhân kiểm tra

Thuộc tính `implemented_by` bảo trình biên dịch chạy một hàm thay cho một hàm khác. Nhân kiểm tra thấy định nghĩa, còn mã đã biên dịch chạy hàm kia, mà nhân kiểm tra không bao giờ so sánh với nó. Điều này chỉ quan trọng với một chứng minh khi chứng minh đó chạy mã đã biên dịch, như `native_decide` làm.

::: proposition prop:lkern-native-decide (`native_decide` thêm một tiên đề) {lean="none: phát biểu nói về các tiên đề mà một tactic thêm vào, điều mà một phát biểu trong Lean không diễn đạt được"}
Trong Lean 4.36.0, cho `c` là một định lý mà phát biểu $p$ của nó có một thể hiện `Decidable` và được chứng minh bằng `native_decide`. Chiến thuật này biên dịch `decide p`, chạy nó, và nếu kết quả là `true`, thêm tiên đề `c._native.native_decide.ax_1_1 : decide p = true` và chứng minh $p$ bằng `of_decide_eq_true` áp dụng vào tiên đề đó. Vậy `#print axioms c` liệt kê tiên đề này.
:::

::: proof
Ta đã kiểm tra điều này trong Lean 4.36.0. Với `theorem nd : (12345 : Nat) * 6789 = 83810205 := by native_decide`, `#print axioms nd` cho `[nd._native.native_decide.ax_1_1]`, tiên đề có kiểu `decide (12345 * 6789 = 83810205) = true`, và giá trị của `nd` là `of_decide_eq_true` áp dụng vào tiên đề.
:::

Với `implemented_by`, tiên đề có thể sai, và khi đó Lean 4.36.0 chấp nhận một chứng minh của `False` (@exr:lkern-native-decide). `#print axioms` của nó cho thấy tiên đề mới, và `checkaxioms` của math3-lean từ chối nó (@prop:m3l-axioms-check). Tài liệu tham khảo của Lean nói rằng các tiên đề này đánh dấu những chứng minh phụ thuộc vào toàn bộ trình biên dịch chứ không chỉ vào nhân kiểm tra [@leanreference2026].

Tiên đề `sorryAx : (α : Sort u) → Bool → α` cho một phần tử của mỗi kiểu. Bộ tinh chế đặt nó vào chỗ thiếu một chứng minh, sau từ `sorry` hoặc sau một lỗi. Lean cảnh báo rằng khai báo dùng `sorry`, và `#print axioms` liệt kê `sorryAx`. Đây là một tiên đề chứng minh được mọi thứ, và một chứng minh hoàn chỉnh không được dùng nó.

Một số lối đi không để lại tiên đề nào: tùy chọn `debug.skipKernelTC` của @sec:lkern-role, hàm `addDeclWithoutChecking`, vốn thêm một khai báo mà không kiểm tra gì, và một siêu chương trình thay đổi môi trường trong bộ nhớ. Chúng là lý do cho `leanchecker` và các trình kiểm tra bên ngoài của @sec:lkern-print-axioms, những công cụ kiểm tra lại kết quả trong một tiến trình mới hoặc từ bản xuất.

## Trình biên dịch và máy

Nhân kiểm tra của Lean là mã C++, được biên dịch bởi một trình biên dịch C++, với phần số học của @prop:lkern-nat-literals do thư viện GMP thực hiện. Một lỗi trong trình biên dịch, trong GMP hay trong phần cứng có thể khiến nhân kiểm tra chấp nhận một hạng thức sai. Các trình kiểm tra độc lập giảm sự tin cậy này giống như chúng giảm sự tin cậy vào mã: `nanoda` và `con-ron` được viết bằng Rust, nên chúng chạy qua một trình biên dịch khác. `con-leche` và `lean4lean` được viết bằng Lean, và dùng chung trình biên dịch của Lean. @fig:lkern-trust cho thấy các tầng.

::: figure fig:lkern-trust {fig=f7-lkern-trust width=1.0}
Các tầng tin cậy trong một chứng minh được Lean kiểm tra, từ phần cứng ở dưới cùng tới phát biểu ở trên cùng. Nhân kiểm tra và ba tiên đề, được tô bóng, là phần mà tiêu chuẩn de Bruijn yêu cầu ta tin cậy; bên dưới chúng là trình biên dịch C++, GMP, hệ điều hành và phần cứng. Các trình kiểm tra độc lập tạo thành một cột thứ hai bên cạnh nhân kiểm tra, với các trình biên dịch riêng của chúng. Cả hai cột đều cài đặt lý thuyết kiểu của Lean, tầng nằm trên chúng.
:::

## Lý thuyết kiểu

Cuối cùng, các quy tắc có thể sai: một nhân kiểm tra không có lỗi nào vẫn có thể chấp nhận một chứng minh của `False` nếu lý thuyết kiểu chứng minh được nó. Carneiro đã trình bày đầy đủ lý thuyết kiểu của Lean 3 và chứng minh điều sau [@carneiro2019].

::: theorem thm:lkern-carneiro (Lý thuyết kiểu của Lean, theo Carneiro) {lean="none: phát biểu cần mô hình tập hợp của Lean và tính không quyết định được của đẳng thức định nghĩa, những việc dài"}
Với lý thuyết kiểu của Lean 3, cùng với ba tiên đề:

1. Lean là phi mâu thuẫn nếu ZFC với $n$ bản số không đạt tới được là phi mâu thuẫn với mỗi $n$ (Hệ quả 6.8);
2. một hạng thức có một kiểu duy nhất, sai khác một đẳng thức định nghĩa (Định lý 4.1);
3. đẳng thức định nghĩa, và do đó phép kiểm tra kiểu, là không quyết định được;
4. phép kiểm tra mà nhân kiểm tra chạy là một phép thử quyết định được kéo theo đẳng thức định nghĩa, nhưng quan hệ mà nó quyết định không bắc cầu, và với quan hệ này, phép rút gọn không bảo toàn kiểu.
:::

Phần 1 được chứng minh bằng một mô hình trong tập hợp, mô hình của @thm:lkern-quot-sound, trong đó mỗi vũ trụ là một tập $V_\kappa$ với một bản số không đạt tới được $\kappa$ (@sec:univ-sizes).

Định lý này nói về Lean 3. Lean 4 đã thêm vào nhân kiểm tra η cho cấu trúc, các literal cùng phần số học của chúng, và các kiểu quy nạp lồng. Với Lean 4, `lean4lean` chứng minh một số phần của tính đúng đắn của nhân kiểm tra trong Lean [@carneiro2024], và `con-leche` phát biểu một định lý rằng không môi trường nào mà nó chấp nhận chứng minh được `False` (@sec:lkern-print-axioms).

::: check chk:lkern-trust
1. Vì sao `#print axioms` cho thấy một chứng minh bằng `native_decide` nhưng không cho thấy một chứng minh được thêm vào bằng `debug.skipKernelTC`?
2. Phần nào của @thm:lkern-carneiro nói rằng nhân kiểm tra có thể từ chối một hạng thức định kiểu tốt?
:::
