---
title: Tóm tắt
source: content/F7-type-theory/07-dependent-types/summary.md
source_hash: "df321d55"
translator: agent
reviewed_by: ""
---

- Một kiểu Π $\Pi x{:}A.B$ là kiểu của các hàm có kiểu kết quả gọi tên đối số (@def:dept-pi). Mũi tên và $\forall$ là các trường hợp riêng của nó (@prop:dept-arrow, @prop:dept-forall-rules).
- Một kiểu Σ $\Sigma x{:}A.B$ chứa các cặp có kiểu thứ hai phụ thuộc vào phần thứ nhất (@def:dept-sigma). `Exists` chỉ khử vào các mệnh đề, nên nó không có phép chiếu thứ nhất (@prop:dept-exists).
- Một hệ kiểu thuần (@def:dept-pts) có tính bảo toàn kiểu qua rút gọn (@thm:dept-subject-reduction). Khối lập phương λ gồm tám hệ như vậy (@thm:dept-cube), và Hệ F là $\lambda 2$ (@prop:dept-system-f).
- Phép tính các cấu trúc $\lambda C$ có cả bốn quy tắc (@def:dept-coc), mã hóa được logic bậc cao, và chuẩn hóa mạnh (@thm:dept-coc-sn).
- Phép chuyển đổi so sánh các dạng chuẩn tắc (@thm:dept-decidable), được tính nhờ phép chuẩn hóa bằng tính giá trị (@prop:dept-nbe). Kiểm tra kiểu hai chiều chỉ dùng nó ở phép đổi chế độ (@thm:dept-bidirectional).
- Trong Lean bộ tinh chế điền các đối số ngầm định, và nhân kiểm tra xét hạng thức đầy đủ (@fig:dept-elaboration).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pi x{:}A.B$ | kiểu Π của các hàm gửi mỗi $a : A$ tới một hạng thức của $B[x := a]$ | @sec:dept-pi |
| $\Sigma x{:}A.B$ | kiểu Σ của các cặp gồm $a : A$ và $b : B[x := a]$ | @sec:dept-sigma |
| $\mathrm{fst}$ | phép chiếu thứ nhất của một cặp | @sec:dept-sigma |
| $\mathrm{snd}$ | phép chiếu thứ hai của một cặp | @sec:dept-sigma |
| $*$ | loại của các kiểu trong một hệ kiểu thuần | @sec:dept-cube |
| $\square$ | loại của các kind trong một hệ kiểu thuần | @sec:dept-cube |
| $(s_1, s_2, s_3)$ | một quy tắc của một hệ kiểu thuần | @sec:dept-cube |
| $\lambda C$ | phép tính các cấu trúc, đỉnh của khối lập phương λ có cả bốn quy tắc | @sec:dept-coc |
| $A \equiv B$ | phép chuyển đổi | @sec:dept-checking |
| $\Gamma \vdash t \Rightarrow A$ | $t$ suy ra kiểu $A$ | @sec:dept-checking |
| $\Gamma \vdash t \Leftarrow A$ | $t$ kiểm tra được theo kiểu $A$ | @sec:dept-checking |
| $(c : A)$ | một chú thích kiểu | @sec:dept-checking |
