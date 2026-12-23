---
title: Bài tập
source: content/F5-computability/02-turing-machines/exercises.md
source_hash: "2bf7e7b3"
translator: agent
reviewed_by: ""
---

::: exercise exr:turm-succ-trace {level=1}
Chạy máy Succ của @eq:turm-succ trên $111$ và trên $1000$. Viết mỗi lần chạy thành một danh sách các cấu hình $u\,q\,v$, và kiểm tra số bước với @prop:turm-binary-successor.
:::

::: exercise exr:turm-erase {level=1}
Máy Erase có các hàng $q_0, 0 \mapsto \sqcup, \mathrm{R}, q_0$, $q_0, 1 \mapsto \sqcup, \mathrm{R}, q_0$ và $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, h$. Nó tính hàm $\{ 0, 1 \}^* \to \{ 0, 1 \}^*$ nào theo nghĩa của @def:turm-computable? Nó mất bao nhiêu bước trên một từ độ dài $n$?
:::

::: exercise exr:turm-add-proof {level=2}
Chứng minh rằng máy Add của @fig:turm-trace, trên đầu vào $1^x \sqcup 1^y$, dừng sau $2x + 2y + 4$ bước với $1^{x + y}$ từ đầu đọc trở đi và mọi ô khác trống. Xét cả trường hợp $x = y = 0$, khi đầu vào là một ký hiệu trống duy nhất.
:::

::: exercise exr:turm-shift {level=2}
Viết một máy trên $\{ 0, 1 \}$ dịch từ $w = a_0 \cdots a_{n - 1}$ sang phải một ô. Nó phải viết một ký hiệu trống lên ô $0$ và $a_j$ lên ô $j + 1$, và dừng với đầu đọc trên ô $1$. Đếm số bước của nó. Đây là phép dịch mà @alg:turm-from-regm dùng cho $\mathrm{inc}$.
:::

::: exercise exr:turm-copy-count {level=2}
Chứng minh rằng máy Copy của @fig:turm-copy, trên một từ $w$ độ dài $n$, dừng sau $2(n + 1)^2$ bước với $w \sqcup w$ trên băng và đầu đọc trên ô $0$. Đếm một vòng của vòng lặp, vòng này mang một ký hiệu, rồi lần đi cuối cùng.
:::

::: exercise exr:turm-unary-binary {level=2}
1. Viết một máy biến $1^x$ thành từ nhị phân của $x$, với $0$ cho $x = 0$. Một cách: giữ một bộ đếm nhị phân bên trái đầu vào, và với mỗi $1$ mà bạn xóa, chạy Succ trên bộ đếm.
2. Viết một máy biến từ nhị phân của $x$ trở lại thành $1^x$.
3. Kết luận rằng một hàm bộ phận trên $\mathbb{N}$ là tính được bằng máy Turing trong hệ đơn phân đúng khi nó tính được bằng máy Turing trong hệ nhị phân.
:::

::: exercise exr:turm-anbn {level=2}
Viết một máy quyết định tập $\{ a^n b^n : n \ge 0 \}$ trên $\{ a, b \}$, với câu trả lời $1$ hoặc $0$ như với Pal. Chứng minh rằng nó đúng, và chỉ ra rằng trên $a^n b^n$ số bước của nó có cấp $n^2$. Máy AnBn của gói mất $2n^2 + 3n + 2$ bước; kiểm tra điều này trên máy của riêng bạn hoặc trên gói.
:::

::: exercise exr:turm-bounded-space {level=2}
Cho $M$ là một máy và $w$ là một từ độ dài $n$. Giả sử lần chạy của $M$ trên $w$ không bao giờ đưa đầu đọc ra ngoài các ô $-c, \dots, n + c$.

1. Chỉ ra rằng lần chạy hoặc dừng trong vòng $|Q| \cdot (n + 2c + 1) \cdot |\Gamma|^{n + 2c + 1}$ bước, hoặc không bao giờ dừng.
2. Suy ra rằng ta có thể quyết định một lần chạy ở trong các ô cho trước có dừng hay không. Vì sao điều này không quyết định được sự dừng của mọi lần chạy?
:::

::: exercise exr:turm-regm-input {level=2}
Lấy $d = 2$, với chữ số $0$ cho $\sqcup$ và $1$ cho $1$, như trong @thm:turm-regm-simulates.

1. Tính $L$ và $R$ cho lúc bắt đầu của Add trên đầu vào $2, 1$, từ $11 \sqcup 1$.
2. Thực hiện ba bước đầu tiên của Add trên $L$ và $R$ theo @eq:turm-move-numbers, và kiểm tra mỗi cặp trên băng của @fig:turm-trace.
:::

::: exercise exr:turm-two-tapes-copy {level=2}
Viết một máy với hai băng biến $w$ thành $w \sqcup w$ trên băng $1$ trong $O(n)$ bước, với $n = |w|$. Chặn số bước của phép mô phỏng nó trên một băng theo @eq:turm-square-bound, và so sánh với $2(n + 1)^2$ bước của Copy.
:::

::: exercise exr:turm-beaver-bounds {level=2}
1. Với mọi $n \ge 1$, viết một máy với $n$ trạng thái dừng trên băng trống sau $n$ bước và để lại $n$ chữ số một. Kết luận rằng $\Sigma(n) \ge n$ và $S(n) \ge n$.
2. Chỉ ra rằng $S(n + 1) \ge S(n) + 1$.
:::

::: exercise exr:turm-two-symbols-proof {level=3}
Chứng minh rằng mọi hàm bộ phận tính được bằng máy Turing $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ được tính bởi một máy với bảng chữ cái băng $\{ \sqcup, 1 \}$. Dùng @thm:turm-equivalence, và dịch một chương trình thanh ghi như trong @alg:turm-from-regm, nhưng giữ $R_i$ dưới dạng khối $1^{r_i + 1}$, với một ký hiệu trống duy nhất giữa hai khối và không có $\$$ hay $\#$.

1. Máy tìm điểm cuối của các thanh ghi như thế nào, và nó thực hiện $\mathrm{inc}$ và $\mathrm{dec}$ như thế nào?
2. Nó dựng các khối từ đầu vào $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$ như thế nào, khi một số $x_i$ có thể bằng $0$, nên hai ký hiệu trống đứng cạnh nhau?
:::

::: exercise exr:turm-simulates-regm-steps {level=3}
Cho $P$ là một chương trình với các thanh ghi $R_0, \dots, R_m$ có lần chạy trên $x_1, \dots, x_k$ dừng sau $t$ bước. Chỉ ra rằng băng của $M_P$ trong @alg:turm-from-regm không bao giờ chứa quá $x_1 + \cdots + x_k + t + m + 2$ ký hiệu khác ký hiệu trống, và rằng số bước của $M_P$ cho tới khi nó dừng có cấp $(t + 1)(x_1 + \cdots + x_k + t + m + 1)$.
:::

::: exercise exr:turm-minsky {level=3}
Hoàn thành chứng minh của @prop:turm-two-counters.

1. Viết macro “nhân thanh ghi $A$ với $p$” với một thanh ghi nháp $B$. Viết macro “nếu $p$ chia hết $A$ thì chia $A$ cho $p$ và đi tiếp; nếu không thì giữ nguyên $A$ và đi tới dòng $k$”. Giữ số dư trong số thứ tự dòng, không trong một thanh ghi.
2. Biến một chương trình với các thanh ghi $R_0, \dots, R_m$ thành một chương trình với hai thanh ghi, như trong phác thảo, và chứng minh bằng quy nạp theo số bước rằng nó giữ $N = 2^{r_0} 3^{r_1} \cdots p_m^{r_m}$.
3. Viết phần bắt đầu, biến $2^x$ thành $3^x$, và phần kết thúc, biến $N$ thành $2^{r_0}$.
:::

::: exercise exr:turm-turing1937 {level=4 source=turing1937}
Đọc các Mục 1 đến 3 trong bài báo của Turing [@turing1937].

1. Máy đầu tiên của Turing in $0 \sqcup 1 \sqcup 0 \sqcup 1 \cdots$ lên một băng trống và không bao giờ dừng. Viết bảng của nó theo dạng của @def:turm-machine, và vẽ các hàng đầu tiên của biểu đồ không-thời gian của nó.
2. Turing chỉ viết ký hiệu lên các ô cách một, các “ô F”, và dùng các ô ở giữa chúng cho các dấu đánh dấu. Vì sao? Máy nào của chương này dùng dấu đánh dấu theo cùng cách đó?
3. Turing gọi một máy là không vòng nếu nó in vô hạn chữ số $0$ và $1$, và gọi một số thực là tính được nếu một máy không vòng in các chữ số nhị phân của nó. Trong chương này một máy tính một giá trị bằng cách dừng. Chỉ ra cách biến một máy của chương này tính chữ số thứ $n$ từ $1^n$ thành một máy không vòng theo nghĩa của Turing, và ngược lại, dùng điều Turing không bao giờ xóa một chữ số khi đã in.
:::

::: exercise exr:turm-minsky1961 {level=4 source=minsky1961}
Đọc bài báo của Minsky về bài toán thẻ của Post [@minsky1961].

1. Tìm phát biểu rằng hai bộ đếm mô phỏng mọi máy Turing, và so sánh cách mã hóa của nó với cách mã hóa của @prop:turm-two-counters.
2. Minsky dùng kết quả này để chỉ ra rằng bài toán thẻ không giải được. Phát biểu bài toán thẻ, và nói một phép quy dẫn từ bài toán dừng phải làm gì. Chương 7 định nghĩa các phép quy dẫn như vậy.
:::

::: exercise exr:turm-compute {level=2 compute=true}
Dùng gói Go `examples/F5/tm`, với `go test ./F5/tm` từ `examples`, hoặc trình mô phỏng của riêng bạn.

1. Kiểm tra số bước của Add, nêu trong @sec:turm-machine, và của Succ, Copy và Pal, nêu trong @sec:turm-examples, trên mọi từ độ dài nhiều nhất $10$.
2. Chạy `Search(n, 50)` với $n = 1, 2, 3$, và kiểm tra các cận dưới của @sec:turm-busy-beaver. Chạy các máy vô địch và vẽ biểu đồ không-thời gian của chúng bằng `Diagram`.
3. Dịch Mult bằng `FromRegm`, đếm số trạng thái và số bước trên vài đầu vào, và so sánh với số bước của Mult trong Chương 1.
:::

::: exercise exr:turm-lean {level=2 lean=true}
Mathlib định nghĩa các băng là `Turing.Tape Γ`, các hướng là `Turing.Dir`, và các phép dịch là `Turing.Tape.move`. Chứng minh trong Lean rằng dịch sang trái rồi sang phải cho lại cùng băng đó, bằng bổ đề `Turing.Tape.move_left_right`, và rằng dịch sang phải rồi sang trái cũng vậy. So sánh `Turing.Tape` với các băng của @def:turm-configuration: đầu đọc ở đâu, và ký hiệu trống ở đâu?
:::

::: lean exr:turm-lean
:::
