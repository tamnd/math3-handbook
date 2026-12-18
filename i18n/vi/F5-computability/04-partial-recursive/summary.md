---
title: Tóm tắt
source: content/F5-computability/04-partial-recursive/summary.md
source_hash: "4fd23080"
translator: agent
reviewed_by: ""
---

- Phép cực tiểu hóa $\mu y \, [\, f(x, y) = 0 \,]$ là số $y$ nhỏ nhất với $f(x, y) = 0$, với điều kiện mọi giá trị trước đó đều xác định. Nó không xác định khi không có $y$ như vậy và khi phép tìm kiếm gặp một giá trị không xác định trước (@def:murec-minimization, @fig:murec-search). Một phép tìm kiếm bỏ qua các giá trị không xác định sẽ quyết định được bài toán dừng.
- Các hàm đệ quy bộ phận được xây dựng từ các hàm ban đầu bằng phép hợp, phép đệ quy nguyên thủy và phép cực tiểu hóa, với các miền xác định của @prop:murec-composition-partial (@def:murec-partial-recursive). Các hàm toàn phần trong số đó là các hàm đệ quy toàn phần, một lớp lớn hơn các hàm đệ quy nguyên thủy, vì nó chứa hàm Ackermann-Péter (@def:murec-total-recursive). Hàm ngược của các hàm tăng và các phép tìm kiếm phản ví dụ là các ví dụ (@prop:murec-inverse, @eq:murec-goldbach). Một bộ tính giá trị với một ngân sách các lời gọi trả về giá trị hoặc “chưa xác định”, và không ngân sách nào phân biệt được hai trường hợp này (@alg:murec-eval).
- Một trình biên dịch biến mỗi hạng thức thành một chương trình thanh ghi: phép hợp thành các lời gọi, phép đệ quy thành một vòng lặp có đếm, phép cực tiểu hóa thành một vòng lặp kiểm tra số $0$ (@alg:murec-compile, @thm:murec-recursive-computable, @fig:murec-compile). Các chương trình đúng và dài.
- Các cấu hình và các lần chạy của chương trình thanh ghi được mã hóa bằng các số (@eq:murec-config-code, @fig:murec-coding). Một bước là đệ quy nguyên thủy (@lem:murec-set, @thm:murec-step-primitive), và vị từ của Kleene $T_k(e, x, s)$, “$s$ là lần chạy dừng của $P_e$ trên $x$”, cũng vậy, cùng với hàm đầu ra $U$ (@def:murec-t-predicate, @alg:murec-t-predicate, @fig:murec-t-predicate).
- Dạng chuẩn của Kleene: $\varphi^{(k)}_e(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$, nên mọi hàm tính được đều là đệ quy bộ phận, và một phép tìm kiếm là đủ (@thm:murec-normal-form, @fig:murec-normal-form, @prop:murec-one-mu).
- Các máy thanh ghi, các máy Turing và các hàm đệ quy bộ phận tính cùng các hàm bộ phận (@thm:murec-equivalence, @fig:murec-opening). Các mã đưa kết quả này tới các xâu, các số nguyên và các danh sách (@prop:murec-strings).
- Luận đề Church-Turing nói rằng đây là các hàm mà một thuật toán tính (@def:murec-church-turing). Nó dựa trên sự trùng khớp của các mô hình, trên phân tích của Turing và trên các nguyên lý của Gandy (@fig:murec-thesis, @fig:murec-gandy). Nó không nói gì về vật lý hay tốc độ, và tập sách dùng nó như một lời hứa rằng có thể viết được một chương trình.
- Mathlib có cùng lý thuyết: `Nat.rfind`, `Nat.Partrec`, các mã `Nat.Partrec.Code` với `eval`, và bộ tính giá trị với một ngân sách `evaln`, hàm này là đệ quy nguyên thủy (@fig:murec-code-tree).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu y \, [\, f(x, y) = 0 \,]$ | số $y$ nhỏ nhất với $f(x, y) = 0$ và $f(x, z)$ xác định với mọi $z < y$, không xác định nếu không có số nào | @sec:murec-minimization |
| $\operatorname{Mu}(f)$ | hạng thức cho phép cực tiểu hóa của $f$ | @sec:murec-partial |
| $\ulcorner c \urcorner$ | mã của một cấu hình $c$ của một chương trình thanh ghi | @sec:murec-from-machines |
| $\operatorname{set}(z, i, a)$ | mã $z$ với phần tử thứ $i$ được thay bởi $a$ | @sec:murec-from-machines |
| $\operatorname{rep}(v, n)$ | mã của $n$ bản sao của $v$ | @sec:murec-from-machines |
| $\operatorname{init}_k(e, x)$ | mã của cấu hình đầu tiên của lần chạy của chương trình $e$ trên $x$ | @sec:murec-from-machines |
| $\operatorname{step}(e, c)$ | mã của cấu hình đứng sau cấu hình có mã $c$ | @sec:murec-from-machines |
| $\operatorname{Halt}(e, c)$ | cấu hình có mã $c$ là cấu hình dừng | @sec:murec-from-machines |
| $T_k(e, x, s)$ | vị từ T của Kleene: $s$ mã hóa lần chạy dừng của chương trình $e$ trên $k$ đối số $x$ | @sec:murec-from-machines |
| $U(s)$ | hàm đầu ra, nội dung của $R_0$ trong cấu hình cuối cùng được mã hóa trong $s$ | @sec:murec-from-machines |
| $\zeta(n)$ | mã của số nguyên $n$, $2n$ với $n \ge 0$ và $-2n - 1$ với $n < 0$ | @sec:murec-equivalence |
