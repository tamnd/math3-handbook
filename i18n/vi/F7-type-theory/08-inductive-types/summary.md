---
title: Tóm tắt
source: content/F7-type-theory/08-inductive-types/summary.md
source_hash: "3cf9fd25"
translator: agent
reviewed_by: ""
---

- Hệ T thêm các số và một hàm đệ quy nguyên thủy $R_A$ tại mỗi kiểu vào phép tính có kiểu đơn giản (@def:indt-system-t, @fig:indt-system-t). Các hạng thức của nó chuẩn hóa mạnh (@thm:indt-system-t-sn), và chúng định nghĩa đúng các hàm mà số học Peano chứng minh được là toàn phần (@thm:indt-system-t-pa).
- Một khai báo cho các quy tắc hình thành, đưa vào, khử và tính toán (@def:indt-declaration, @fig:indt-opening). Hàm đệ quy nguyên thủy có một tiền đề phụ cho mỗi hàm tạo, một giả thiết cho mỗi đối số đệ quy, và một động cơ có thể phụ thuộc vào giá trị (@def:indt-recursor, @fig:indt-recursor). Các quy tắc ι của nó giữ nguyên kiểu (@thm:indt-recursor-type), khi mỗi đối số đệ quy có kiểu $T\,\vec{p}$ thì một giá trị có $n$ hàm tạo tốn $n$ bước ι (@prop:indt-iota, @fig:indt-iota), và vào `Prop` nó là phép quy nạp (@prop:indt-induction).
- Một hàm tạo âm cho một hạng thức không có dạng chuẩn tắc, và trong `Prop` một chứng minh của `False` (@thm:indt-negative, @fig:indt-negative), nên các khai báo phải dương ngặt (@def:indt-positive).
- Các kiểu W là các kiểu của cây bị chặn dưới tốt (@def:indt-w-type, @fig:indt-w-tree). Chúng chứa ℕ, danh sách và cây sai khác tính ngoại diên của hàm (@prop:indt-nat-w), và là các đại số khởi đầu (@thm:indt-w-initial).
- Các họ có các chỉ số mà các hàm tạo cố định (@def:indt-family, @fig:indt-families). Các cấu trúc là các kiểu có một hàm tạo với các phép chiếu lấy từ hàm đệ quy nguyên thủy (@prop:indt-projection).
- Lean biên dịch đệ quy cấu trúc qua `brecOn` (@prop:indt-compile, @fig:indt-compile), và đệ quy bị chặn dưới tốt qua `Acc` và `WellFounded.fix`, với phương trình là một định lý (@prop:indt-acc, @fig:indt-acc).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_A$ | hàm đệ quy nguyên thủy của Hệ T tại kiểu $A$ | @sec:indt-system-t |
| $\underline{k}$ | chữ số của $k$ trong Hệ T | @sec:indt-system-t |
| $T.\mathrm{rec}$ | hàm đệ quy nguyên thủy của một kiểu quy nạp $T$ | @sec:indt-recursor |
| $M_c$ | tiền đề phụ của một hàm tạo $c$ | @sec:indt-recursor |
| $\mathrm{W}_{a : A}\,B\,a$ | kiểu W với các nhãn $A$ và các nhánh $B$ | @sec:indt-w-types |
| $\mathrm{sup}\,a\,f$ | nút của một cây W có nhãn $a$ | @sec:indt-w-types |
| $b_l$ | bảng các giá trị tại các đuôi của $l$ | @sec:indt-compile |
