---
title: Nhân kiểm tra dùng để làm gì
source: content/F7-type-theory/12-lean-kernel/01-lkern-role.md
source_hash: "aa15ecf1"
translator: agent
reviewed_by: ""
---

F4 đặt sự tin cậy vào Lean ở một chỗ, [[proof-kernel|nhân kiểm tra]] (@def:tac-proof-kernel), và ở ba tiên đề (@def:tac-standard-axioms).

## Tiêu chuẩn de Bruijn

Một trợ lý chứng minh thỏa mãn [[de-bruijn-criterion|tiêu chuẩn de Bruijn]] khi một chương trình nhỏ, độc lập với phần còn lại của hệ thống, kiểm tra mỗi chứng minh mà hệ thống chấp nhận (@rem:tac-de-bruijn). Automath là hệ đầu tiên thỏa mãn nó [@debruijn1970]. Lean thỏa mãn nó nhờ nhân kiểm tra của mình. Các chiến thuật, bộ tinh chế và phần tự động hóa dựng một hạng thức, và nhân kiểm tra xét hạng thức đó. Vì vậy một lỗi trong một chiến thuật có thể làm một chứng minh thất bại, nhưng không thể biến một mệnh đề sai thành một định lý.

Tiêu chuẩn này là một phát biểu về kích thước. Tại thẻ `v4.36.0` của Lean, thư mục `src/kernel` chứa 7 556 dòng C++. Mã nguồn Lean của cùng bản phát hành, trong các thư viện `Init`, `Std` và `Lean`, chứa khoảng 700 000 dòng. Vậy nhân kiểm tra chiếm khoảng một phần trăm mã, và nó là phần duy nhất mà một chứng minh phải đi qua.

## Bộ tinh chế được phép làm gì

Giao diện giữa hai phần là một giá trị của kiểu `Lean.Declaration`, với bảy hàm tạo: `axiomDecl`, `defnDecl`, `thmDecl`, `opaqueDecl`, `quotDecl`, `mutualDefnDecl` và `inductDecl`. Hàm `addDecl` của bộ tinh chế trao một khai báo cho nhân kiểm tra. Nhân kiểm tra xét nó và trả về một môi trường mới, hoặc một lỗi nêu tên quy tắc đã thất bại (@fig:lkern-opening).

Trước thời điểm này, bộ tinh chế có thể làm bất cứ điều gì để tìm ra một hạng thức: giải các biến meta bằng phép hợp nhất, tìm kiếm các thể hiện, chạy các chiến thuật và `simp`, và chạy mã đã biên dịch. Không phần nào trong số này cần phải đúng, vì nhân kiểm tra bác bỏ một hạng thức không có kiểu đã nêu.

Bộ tinh chế không được đưa một khai báo vào môi trường mà không qua nhân kiểm tra. Có hai đường đi phá vỡ quy tắc này. Tùy chọn `debug.skipKernelTC` tắt phép kiểm tra, và phần mô tả của nó trong Lean cảnh báo rằng điều này “có thể làm tổn hại tính đúng đắn”. Một siêu chương trình cũng có thể gọi các hàm của môi trường bỏ qua nhân kiểm tra. Chiến thuật `native_decide` giữ quy tắc nhưng dời sự tin cậy đi: bộ tinh chế chạy mã đã biên dịch, và nhân kiểm tra chấp nhận câu trả lời của nó như một tiên đề mới (@sec:lkern-trust).

## Nhân kiểm tra biết những gì

Nhân kiểm tra không có ký pháp, không có đối số ngầm định, không có lớp kiểu, không có phép ép kiểu và không có chiến thuật. Nó biết các biểu thức và môi trường của @sec:lkern-expressions và các quy tắc cho kiểu quy nạp của Chương 9. Nó cũng biết bốn hằng của kiểu thương (@sec:lkern-quotients) và một vài cách tăng tốc cho số và xâu ký tự (@sec:lkern-checking). Nó không biết những tiên đề nào là chuẩn: `propext`, `Quot.sound` và `Classical.choice` là những tiên đề bình thường được khai báo trong `Init`.

Vậy nhân kiểm tra trả lời một câu hỏi: mỗi khai báo có định kiểu tốt trong môi trường đứng trước nó hay không? Mệnh đề có mang ý nghĩa như bạn nghĩ hay không, và nó dùng những tiên đề nào, là những câu hỏi khác. Lệnh `#print axioms` trả lời câu hỏi thứ hai (@sec:lkern-print-axioms).

::: check chk:lkern-role
1. Một chiến thuật của Mathlib có lỗi và trả về một hạng thức có kiểu sai. Phần nào của @fig:lkern-opening tìm ra lỗi đó?
2. Vì sao kích thước của nhân kiểm tra quan trọng hơn kích thước của bộ tinh chế?
:::
