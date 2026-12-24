---
title: Bài tập
source: content/F5-computability/04-partial-recursive/exercises.md
source_hash: "282a1548"
translator: agent
reviewed_by: ""
---

::: exercise exr:murec-total {level=1}
Hàm $x \mapsto \mu y \, [\, x + y = 3 \,]$ có toàn phần không? Hãy cho miền xác định và các giá trị của nó, và nói trường hợp nào trong hai trường hợp của @fig:murec-search làm nó không xác định ở nơi nó không xác định.
:::

::: exercise exr:murec-sqrt-ten {level=1}
Tính $\mu y \, [\, y^2 \ge x \,]$ tại $x = 10$, ghi giá trị của phép thử với mỗi $y$ mà phép tìm kiếm thử. So sánh kết quả với căn bậc hai nguyên của $10$, và nói với những $x$ nào hai hàm này trùng nhau.
:::

::: exercise exr:murec-half {level=1}
Viết hàm ngược của $x \mapsto 2x$ dưới dạng một phép cực tiểu hóa, theo @prop:murec-inverse. Hãy cho miền xác định của nó, và dùng phần 2 của @prop:murec-inverse để quyết định xem $13$ và $14$ có thuộc tập giá trị không.
:::

::: exercise exr:murec-isqrt {level=2}
Cho $r(x) = \lfloor \sqrt{x} \rfloor$.

1. Chứng tỏ rằng $r(x) = \mu y \, [\, (y + 1)^2 > x \,]$, và rằng phép tìm kiếm dừng tại một $y \le x$ nào đó.
2. Kết luận rằng $r$ là đệ quy nguyên thủy, với @def:prec-bounded-minimization.
3. Viết $r$ thành một hạng thức có một $\operatorname{Mu}$, như trong @fig:murec-search, và tính giá trị của nó tại $x = 10$ bằng bộ tính giá trị với ngân sách, hoặc bằng tay.
:::

::: exercise exr:murec-finite-domain {level=2}
1. Chứng tỏ rằng $f(x) = \mu y \, [\, \operatorname{sg}(x \mathbin{\dot -} 2) + y = 0 \,]$ là đệ quy bộ phận với miền xác định $\{0, 1, 2\}$.
2. Chứng tỏ rằng mọi hàm bộ phận có miền xác định hữu hạn đều là đệ quy bộ phận.
:::

::: exercise exr:murec-composition-domain {level=2}
Cho $h(x) = \mu y \, [\, 2y = x \,]$ và $q(x) = \mu y \, [\, y^2 = x \,]$. Tìm miền xác định của $h \circ q$, $q \circ h$ và $\operatorname{zero} \circ h$, với @prop:murec-composition-partial. $\operatorname{zero} \circ h$ có phải là hàm $\operatorname{zero}$ không?
:::

::: exercise exr:murec-config-code {level=2}
Viết lần chạy của chương trình Add của Chương 1 trên đầu vào $0, 1$, dưới dạng các cấu hình $(\ell; r_0, r_1, r_2, r_3)$. Tính mã @eq:murec-config-code của cấu hình đầu tiên và của cấu hình dừng, và $U$ của mã của lần chạy. Lần chạy này có chung những mã cấu hình nào với lần chạy của @fig:murec-t-predicate?
:::

::: exercise exr:murec-goldbach {level=2}
1. Viết vị từ trong ngoặc của @eq:murec-goldbach với các lượng từ bị chặn bởi $2n$, và kết luận rằng nó là đệ quy nguyên thủy.
2. Cho $G(n)$ là vị từ trong ngoặc của @eq:murec-goldbach, và $\gamma'(x) = \mu n \, [\, n \ge x \wedge G(n) \,]$. Chứng tỏ rằng $\gamma'$ là đệ quy bộ phận, rằng giả thuyết Goldbach đúng khi và chỉ khi $\gamma'$ có miền xác định rỗng, và rằng miền xác định của $\gamma'$ hữu hạn khi và chỉ khi giả thuyết có hữu hạn phản ví dụ.
3. Giải thích vì sao điều này không cho phép một chương trình quyết định giả thuyết có đúng hay không.
:::

::: exercise exr:murec-integers {level=2}
Với mã $\zeta$ của @sec:murec-equivalence:

1. tính mã của $-2$, $3$ và $-6$, và kiểm tra rằng tích của các số nguyên có mã $3$ và $6$ có mã $11$;
2. viết phép nhân các số nguyên trên các mã dưới dạng một định nghĩa theo trường hợp, và chứng tỏ rằng nó là đệ quy nguyên thủy.
:::

::: exercise exr:murec-rule110 {level=2}
Mã hóa một hàng $n$ ô $w_1 \cdots w_n \in \{0, 1\}^n$ bởi $\operatorname{code}(w_1, \dots, w_n)$.

1. Chứng tỏ rằng ánh xạ từ mã của một hàng tới mã của hàng sau một bước của quy tắc 110, với $0$ ở ngoài hai đầu, là đệ quy nguyên thủy.
2. Chứng tỏ rằng ánh xạ $(z, t) \mapsto$ mã của hàng sau $t$ bước là đệ quy nguyên thủy.
3. Bài tập này chép lại phần nào của @thm:murec-step-primitive?
:::

::: exercise exr:murec-compile-registers {level=3}
1. Chứng tỏ rằng chương trình macro của @alg:murec-compile cho $\operatorname{Mu}(f)$ không thay đổi $R_1, \dots, R_k$, và rằng chương trình cho $\operatorname{Rec}(f, g)$ chỉ thay đổi $R_0$ và $R_k, R_{k + 1}, R_{k + 2}$.
2. Chương trình $\mathrm{copy}(2, 0)$, $\mathrm{halt}$ cho $\operatorname{proj}^3_2$ nêu tên $R_0$ và $R_2$. Khai triển nó theo @alg:rgm-expand với các thanh ghi mới chỉ đứng sau $R_2$, chạy nó trên $5, 7, 9$, và nói điều gì bị sai. Rồi khai triển nó với các thanh ghi mới đứng sau $R_3$.
:::

::: exercise exr:murec-step-clear {level=3}
Thêm vào máy thanh ghi lệnh $\mathrm{zero}(r)$, lệnh đặt $R_r$ bằng $0$ và đi tới lệnh tiếp theo, với số $3r + 2$ trong khi $\mathrm{inc}(r)$ và $\mathrm{dec}(r, j)$ nhận các số $3r + 1$ và $3\pi(r, j) + 3$. Chứng minh dạng của @thm:murec-step-primitive cho máy này, và kết luận rằng định lý dạng chuẩn đúng cho nó.
:::

::: exercise exr:murec-graph {level=3}
Với $T = T_1$ và $U$ của @def:murec-t-predicate, hãy chứng tỏ:

1. $\varphi_e(x)$ xác định khi và chỉ khi $\exists s \, T(e, x, s)$;
2. $\varphi_e(x) = y$ khi và chỉ khi $\exists s \, [\, T(e, x, s) \wedge U(s) = y \,]$.

Vậy miền xác định và đồ thị của một hàm tính được là các hình chiếu của các quan hệ đệ quy nguyên thủy. Chương 8 đặt tên cho lớp tập này.
:::

::: exercise exr:murec-pair-search {level=3}
Chứng tỏ rằng trong @prop:murec-one-mu có thể lấy hàm $u$ là $\pi_1$, nửa thứ nhất của một cặp: mọi hàm đệ quy bộ phận $f$ có $k$ đối số đều là $f(x) \simeq \pi_1(\mu z \, [\, g(x, z) = 0 \,])$ với một hàm đệ quy nguyên thủy $g$. (Hãy tìm kiếm cặp gồm giá trị và lần chạy.)
:::

::: exercise exr:murec-kleene1936 {level=4 source=kleene1936}
Đọc bài báo của Kleene về các hàm đệ quy tổng quát [@kleene1936].

1. Bài báo phát biểu định lý dạng chuẩn dưới dạng nào, và vị từ của nó khác với $T_k$ của @def:murec-t-predicate, vị từ mã hóa các lần chạy của chương trình thanh ghi, ra sao?
2. Kleene làm việc với các hàm đệ quy tổng quát, được định nghĩa bằng các hệ phương trình, không phải với các chương trình. Cái gì đóng vai trò của một lần chạy của một chương trình trong chứng minh của ông?
:::

::: exercise exr:murec-gandy1980 {level=4 source=gandy1980}
Đọc bài báo của Gandy về các nguyên lý cho các cơ chế [@gandy1980].

1. Phát biểu bốn nguyên lý của ông bằng lời của bạn, và kiểm tra rằng một ôtômat tế bào trên các hàng hữu hạn, như trong @fig:murec-gandy, thỏa mãn chúng.
2. Xét một cái máy mà các bộ phận của nó đều có thể tác động lên nhau trong một bước, ở mọi khoảng cách và không có cận cho số lượng của chúng. Nó vi phạm nguyên lý nào, và vì sao khi đó định lý của Gandy không nói gì về những gì nó tính?
:::

::: exercise exr:murec-compute {level=2 compute=true}
Dùng gói Go `examples/F5/mu`, với `go test ./F5/mu` từ `examples`, hoặc chương trình của riêng bạn.

1. Dịch các hạng thức $\operatorname{mult}$, $\dot -$ và $\lfloor \sqrt{\cdot} \rfloor$ của gói thành các chương trình thanh ghi, chạy chúng trên các đối số của bảng trong @sec:murec-to-machines, và kiểm tra các giá trị, số lệnh và số bước của bảng.
2. Tính giá trị của cùng các hạng thức đó bằng `Eval` và kiểm tra số lời gọi. Số bước của một chương trình đã dịch có xấp xỉ một bội cố định của số lời gọi không?
3. Tìm ngân sách nhỏ nhất mà với nó `Eval` trả về $\lfloor \sqrt{20} \rfloor$.
:::

::: exercise exr:murec-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh `Computable (fun n : ℕ => n * n + 1)` từ `Primrec.nat_mul`, `Primrec.succ`, `Primrec.id`, `Primrec.comp`, `Primrec₂.comp` và `Primrec.to_comp`. Rồi đọc các phát biểu của `Nat.rfind_spec`, `Nat.rfind_min` và `Nat.Partrec.Code.exists_code`, và nói chúng ứng với những kết quả nào của chương này.
:::

::: lean exr:murec-lean
:::
