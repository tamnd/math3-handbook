---
title: Tóm tắt
source: content/F7-type-theory/12-lean-kernel/summary.md
source_hash: "f0a3de96"
translator: agent
reviewed_by: ""
---

- Nhân kiểm tra của Lean 4 chiếm khoảng một phần trăm mã của Lean, và mỗi khai báo đều phải đi qua nó (@fig:lkern-opening).
- Các biểu thức của nhân kiểm tra có mười hai hàm tạo, và một khai báo không được chứa biến meta nào và biến tự do nào (@def:lkern-expression, @fig:lkern-expr). Môi trường chứa tám loại hằng, và một định nghĩa mang một gợi ý cùng với độ cao của nó (@def:lkern-environment).
- Dạng chuẩn tắc đầu yếu dùng các bước β, ζ, ι, bước chiếu và bước δ cùng với số học trên các literal (@def:lkern-whnf). Phép kiểm tra đẳng thức định nghĩa có mười một bước (@def:lkern-defeq, @fig:lkern-defeq), trong đó có η cho cấu trúc và tính không phân biệt chứng minh (@prop:lkern-eta-structure, @prop:lkern-proof-irrelevance), và nó mở ra theo độ cao (@fig:lkern-lazy).
- Các literal của `Nat` và `String` thay cho các hạng thức dựng từ hàm tạo, và nhân kiểm tra tính toán trên chúng ở dạng nhị phân (@prop:lkern-nat-literals).
- Kiểu thương là bốn hằng cùng một quy tắc tính toán, và `Quot.sound` là một tiên đề không có quy tắc nào, đúng đắn trong mô hình tập hợp (@def:lkern-quot, @fig:lkern-quot, @thm:lkern-quot-sound). Tính ngoại diên của hàm suy ra từ nó (@thm:lkern-funext).
- Tiên đề chọn, `propext` và tính ngoại diên của hàm cho ra luật bài trung (@thm:lkern-diaconescu, @fig:lkern-diaconescu), và `Classical.em` chính là chứng minh này (@prop:lkern-em-classical).
- `#print axioms` in ra các tiên đề đạt tới được qua các chuỗi sử dụng (@def:lkern-axiom-dependency, @prop:lkern-print-axioms), và chúng là đủ cho khai báo (@thm:lkern-axiom-closure, @fig:lkern-axioms). Các chương trình Go đọc bản xuất (@alg:lkern-export, @fig:lkern-export), tính cùng các danh sách đó (@alg:lkern-axioms) và kiểm tra một đoạn (@alg:lkern-check).
- Những thứ vẫn phải được tin cậy là mã của nhân kiểm tra, `native_decide` cùng tiên đề của nó (@prop:lkern-native-decide), `sorryAx`, các đường đi vòng quanh nhân kiểm tra, trình biên dịch và phần cứng (@fig:lkern-trust), và lý thuyết kiểu (@thm:lkern-carneiro).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{bvar}\,i$ | biến buộc có chỉ số de Bruijn $i$ | @sec:lkern-expressions |
| $\mathrm{Sort}\,u$ | loại ở cấp $u$ | @sec:lkern-expressions |
| $\mathrm{proj}\,S\,i\,t$ | trường số $i$ của $t$, một hạng thức của cấu trúc $S$ | @sec:lkern-expressions |
| $\mathrm{regular}\,h$ | gợi ý của một định nghĩa có độ cao $h$ | @sec:lkern-expressions |
| $t \equiv s$ | $t$ và $s$ bằng nhau theo định nghĩa | @sec:lkern-checking |
| $\mathrm{Quot}\,r$ | kiểu thương của một kiểu theo quan hệ $r$ | @sec:lkern-quotients |
| $\mathrm{Quot.mk}\,r\,a$ | lớp của $a$ trong $\mathrm{Quot}\,r$ | @sec:lkern-quotients |
| $\mathrm{choose}\,h$ | phần tử mà tiên đề chọn cho ra với $h : \exists x,\ P\,x$ | @sec:lkern-axioms |
| $D(d)$ | các tiên đề của khai báo $d$ | @sec:lkern-print-axioms |
