---
title: Bài tập
source: content/F5-computability/01-register-machines/exercises.md
source_hash: "2b768edc"
translator: agent
reviewed_by: ""
---

::: exercise exr:rgm-add-trace {level=1}
Chạy chương trình Add của @eq:rgm-add trên đầu vào $2, 4$. Viết toàn bộ vết chạy thành một bảng theo dạng của @fig:rgm-opening, và kiểm tra số bước với @prop:rgm-add.
:::

::: exercise exr:rgm-double {level=1}
Viết một chương trình tính $x \mapsto 2x$. Đếm số bước của lần chạy của nó trên $x$, và chứng minh kết quả đếm bằng quy nạp.
:::

::: exercise exr:rgm-empty-program {level=1}
Chương trình rỗng, không có lệnh nào, có là một chương trình theo nghĩa của @def:rgm-program không? Lần chạy của nó trên đầu vào $x$ là gì, và nó tính hàm bộ phận một biến nào? Nêu hai chương trình khác tính cùng hàm đó.
:::

::: exercise exr:rgm-monus-max-even {level=2}
Viết các chương trình tính các hàm sau, và giải thích vì sao mỗi chương trình đúng.

1. Phép trừ cắt cụt $x \mathbin{\dot -} y$.
2. Giá trị lớn nhất $\max(x, y)$.
3. Hàm chỉ thị của các số chẵn.
:::

::: exercise exr:rgm-codes {level=2}
1. Tính mã của dãy $(1, 0, 2)$ bằng lũy thừa của các số nguyên tố, như trong @def:inc-godel-number, và bằng phép ghép cặp lặp, như trong @thm:rgm-sequence-coding.
2. Những dãy nào có các mã $3$, $5$ và $20$ theo phép ghép cặp lặp?
3. Chứng minh rằng số $10$ không là mã của dãy nào theo lũy thừa của các số nguyên tố.
:::

::: exercise exr:rgm-squares {level=2}
Chứng minh rằng tập các số chính phương $\{ 0, 1, 4, 9, \dots \}$ là quyết định được. Mô tả một chương trình macro quyết định nó, và giải thích vì sao các lần chạy của nó dừng.
:::

::: exercise exr:rgm-halts-even {level=2}
Viết một chương trình dừng trên đầu vào $x$ đúng khi $x$ chẵn. Sau đó viết một chương trình dừng đúng khi $x$ là một bội của $3$.
:::

::: exercise exr:rgm-bounded {level=2}
Cho $P$ là một chương trình và $x$ là một đầu vào.

1. Giả sử mọi thanh ghi đều không vượt quá $B$ trong lần chạy của $P$ trên $x$. Chứng minh rằng lần chạy hoặc dừng hoặc lặp lại một cấu hình, trong nhiều nhất $n(B + 1)^{m + 1}$ bước, trong đó $n$ là số lệnh và $R_0, \dots, R_m$ là các thanh ghi mà lần chạy dùng.
2. Suy ra rằng một chương trình không có lệnh $\mathrm{inc}$ nào thì dừng hoặc lặp lại một cấu hình trên mọi đầu vào.
3. Cho một chương trình và một đầu vào mà trên đó lần chạy không dừng và cũng không lặp lại cấu hình nào.
:::

::: exercise exr:rgm-padding {level=2}
Chứng minh rằng mọi hàm tính được một biến có vô hạn chỉ số: với mọi $e$ có vô hạn $e'$ với $\varphi_{e'} = \varphi_e$.
:::

::: exercise exr:rgm-pairing-proof {level=3}
Chứng minh đầy đủ @thm:rgm-pairing-computable. Kiểm tra rằng chương trình macro cho $\pi$ trong chứng minh của nó cho $\pi(m, n)$ với mọi $m, n$, bằng một bất biến cho vòng lặp ở các dòng 3 đến 5 của nó. Sau đó chứng minh bằng quy nạp theo $z$ rằng UnpairFst dừng trên $z$ với $R_0 = \pi_1(z)$ và $R_2 = \pi_2(z)$.
:::

::: exercise exr:rgm-sequence-proof {level=3}
Chứng minh đầy đủ @thm:rgm-sequence-coding. Trong phần 3, viết chương trình macro cho $\operatorname{entry}(z, i)$, và chứng minh rằng nó dừng trên mọi đầu vào với giá trị đúng, kể cả các đầu vào có $i = 0$ hoặc $i > \operatorname{lh}(z)$.
:::

::: exercise exr:rgm-closure-proof {level=3}
Chứng minh @thm:rgm-decidable-closure bằng các chương trình macro tường minh gọi $P_A$ và $P_B$ và dùng các phép thử bằng $\mathrm{dec}$ thay cho phép tính số học. Sau đó chứng minh rằng nếu $A \subseteq \mathbb{N}^2$ là quyết định được thì tập $\{ x : (x, y) \in A \text{ với ít nhất một } y \le x \}$ cũng vậy.
:::

::: exercise exr:rgm-nth-prime {level=3}
Cho $p_1 = 2$, $p_2 = 3$, $p_3 = 5$, ... là các số nguyên tố, và đặt $p(0) = 0$ và $p(n) = p_n$ với $n \ge 1$. Chứng minh rằng $p$ là tính được, bằng một chương trình macro gọi một chương trình cho hàm chỉ thị của các số nguyên tố. Giải thích vì sao chương trình của bạn dừng trên mọi đầu vào.
:::

::: exercise exr:rgm-search {level=3}
Cho $f \colon \mathbb{N}^2 \to \mathbb{N}$ là một hàm tính được toàn phần, và cho $g(x)$ là $y$ nhỏ nhất với $f(x, y) = 0$, không xác định khi không có $y$ nào như vậy. Chứng minh rằng $g$ là một hàm bộ phận tính được. Cho một $f$ mà với nó $g$ là hàm rỗng, và một $f$ mà với nó $g(x) = \lfloor \sqrt{x} \rfloor$.
:::

::: exercise exr:rgm-lambek {level=4 source=lambek1961}
Bài báo “How to program an infinite abacus” của Lambek [@lambek1961] đưa ra một máy với các con tính trên một bàn tính.

1. Đọc bài báo và liệt kê các lệnh của nó. Chúng so với $\mathrm{inc}$, $\mathrm{dec}$ và $\mathrm{halt}$ như thế nào?
2. Lambek vẽ các chương trình thành sơ đồ. Vẽ chương trình Mult của @eq:rgm-mult theo ký hiệu của ông.
3. Lambek chứng minh rằng các máy của ông tính mọi hàm trong một lớp được định nghĩa bằng phép hợp, phép đệ quy và phép tìm kiếm. @prop:rgm-macro của chương này thực hiện những bước nào trong chứng minh của ông?
:::

::: exercise exr:rgm-shepherdson {level=4 source=shepherdson1963}
Shepherdson và Sturgis định nghĩa máy thanh ghi không giới hạn trong “Computability of recursive functions” [@shepherdson1963].

1. Đọc các mục đầu của bài báo. Máy của họ có vài tập lệnh. Viết mỗi lệnh của tập gần với tập của ta nhất thành một macro trên $\mathrm{inc}$, $\mathrm{dec}$ và $\mathrm{halt}$, và mỗi lệnh của ta thành một macro trên các lệnh của họ.
2. Họ chứng minh rằng một máy với vài loại lệnh là đủ. So sánh cách họ rút gọn tập lệnh với phép khai triển của @alg:rgm-expand.
3. Những kết quả nào của họ cho thấy máy thanh ghi tính các hàm đệ quy bộ phận? Chương 4 của tập này chứng minh điều tương tự ở đâu?
:::

::: exercise exr:rgm-compute {level=2 compute=true}
Dùng gói Go `examples/F5/regm`, với `go test ./F5/regm` từ `examples`, hoặc trình mô phỏng của riêng bạn.

1. Chạy Add, Mult, Monus, Div và Rem trên các đầu vào của bài, và kiểm tra mọi số bước và mọi giá trị mà bài nêu.
2. Đếm số bước của Mult trên $x, y \le 20$ và kiểm tra công thức của @prop:rgm-mult.
3. Giải mã các chương trình $P_e$ với $e = 0, \dots, 30$ bằng `ProgramOf`, và tìm những chương trình tính hàm hằng $1$ một biến.
:::

::: exercise exr:rgm-lean {level=2 lean=true}
Mathlib mã hóa các cặp bằng `Nat.pair` và `Nat.unpair`. Chứng minh trong Lean rằng `Nat.unpair (Nat.pair 3 5) = (3, 5)`, bằng bổ đề `Nat.unpair_pair`, và rằng `Nat.pair 3 5 = 28`, bằng `decide`. Sau đó chứng minh rằng `Nat.pair` là một song ánh, từ `Nat.unpair_pair` và `Nat.pair_unpair`.
:::

::: lean exr:rgm-lean
:::
