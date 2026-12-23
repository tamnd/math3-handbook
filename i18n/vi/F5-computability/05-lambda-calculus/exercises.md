---
title: Bài tập
source: content/F5-computability/05-lambda-calculus/exercises.md
source_hash: "761ae281"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcalc-free {level=1}
Hãy cho các biến tự do của $(\lambda x.\, x y)(\lambda y.\, y z)\, x$, và một hạng thức tương đương α trong đó không biến nào vừa ràng buộc vừa tự do.
:::

::: exercise exr:lcalc-first {level=1}
Hãy rút gọn $(\lambda x y.\, x) a b$ và $(\lambda x y.\, x)(\lambda z.\, z)\, a b$ về dạng chuẩn, và đếm số bước.
:::

::: exercise exr:lcalc-add {level=2}
Hãy rút gọn $\mathsf{add}\, c_2 c_3$ về $c_5$ theo thứ tự chuẩn, viết ra từng bước trong $6$ bước.
:::

::: exercise exr:lcalc-and {level=2}
Hãy cho các hạng thức $\mathsf{and}$, $\mathsf{or}$ và $\mathsf{not}$ trên $\mathsf{true}$ và $\mathsf{false}$, và kiểm tra bảng của chúng.
:::

::: exercise exr:lcalc-strategies {level=2}
Đặt $D = \lambda x.\, x x x$. Hãy rút gọn $(\lambda x.\, z)(D D)$ theo thứ tự chuẩn và theo thứ tự áp dụng. Điều gì xảy ra với kích thước của hạng thức?
:::

::: exercise exr:lcalc-exp-zero {level=2}
1. Chứng minh rằng $\mathsf{exp}\, c_m c_0 \twoheadrightarrow_\beta \lambda x.\, x$ và hạng thức này không bằng $c_1$ theo β.
2. Chứng minh rằng $\lambda m n.\, n\, (\mathsf{mult}\, m)\, c_1$ tính $m^n$ với mọi $n$.
:::

::: exercise exr:lcalc-ackermann {level=3}
Đặt $T = \lambda f n.\, n f (f c_1)$, sao cho $\mathsf{ack} = \lambda m.\, m T\, \mathsf{succ}$.

1. Chứng minh rằng $\mathsf{ack}\, c_m c_n =_\beta c_{A(m, n)}$ với hàm $A$ của @def:prec-ackermann.
2. Chương 3 chứng minh rằng $A$ không đệ quy nguyên thủy. Vì sao $\mathsf{ack}$, được dựng bằng phép lặp, không mâu thuẫn với điều này?
:::

::: exercise exr:lcalc-weak-cr {level=3}
1. Chứng minh rằng nếu $M \to_\beta N_1$ và $M \to_\beta N_2$ thì $N_1$ và $N_2$ có một kết quả rút gọn chung.
2. Hãy tìm các đối tượng $a, b, c, d$ và các bước giữa chúng có tính chất của phần 1, trong đó $b$ có hai dạng chuẩn khác nhau. Vì sao điều này không mâu thuẫn với @thm:lcalc-church-rosser?
:::

::: exercise exr:lcalc-eater {level=3}
Hãy tìm một hạng thức $M$ với $M N =_\beta M$ với mọi hạng thức $N$, và chứng minh rằng $M$ không có dạng chuẩn β.
:::

::: exercise exr:lcalc-bracket-beta {level=3}
Chứng minh rằng bản dịch của một λ-hạng thức $M$ thành các tổ hợp tử, đọc như một λ-hạng thức theo @eq:lcalc-ski, bằng $M$ theo β.
:::

::: exercise exr:lcalc-undecidable {level=3}
Chương 6 chứng minh rằng không chương trình nào quyết định được, với một chương trình thanh ghi $e$ và một đầu vào $x$, liệu $e$ có dừng trên $x$ hay không. Hãy suy ra rằng không chương trình nào quyết định được một λ-hạng thức đóng có dạng chuẩn β hay không.
:::

::: exercise exr:lcalc-church1941 {level=4 source=church1941}
Cuốn sách năm 1941 của Church làm việc trong phép tính λI, trong đó $\lambda x.\, M$ là một hạng thức chỉ khi $x$ tự do trong $M$.

1. Chứng minh rằng nếu $M$ là một λI-hạng thức và $M \to_\beta N$ thì $N$ là một λI-hạng thức với $\operatorname{FV}(N) = \operatorname{FV}(M)$.
2. Những hạng thức nào trong $c_0$, $c_1$, $\mathsf{succ}$, $\mathsf{add}$, $\mathsf{mult}$ và $\mathsf{K}$ là λI-hạng thức? Vì sao Church bắt đầu các số từ $1$?
:::

::: exercise exr:lcalc-schonfinkel1924 {level=4 source=schonfinkel1924}
Ngoài $\mathsf{S}$ và $\mathsf{K}$, bài báo của Schönfinkel còn có các tổ hợp tử $\mathsf{B}$ và $\mathsf{C}$ với $\mathsf{B}\, f g x = f (g x)$ và $\mathsf{C}\, f x y = f y x$. Hãy viết $\mathsf{B}$ và $\mathsf{C}$ theo $\mathsf{S}$ và $\mathsf{K}$, và kiểm tra chúng bằng các bước yếu.
:::

::: exercise exr:lcalc-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/lambda`, với `go test ./F5/lambda` chạy từ `examples`, hoặc chương trình của riêng bạn.

1. Rút gọn $\mathsf{fact}\, c_n$ với $n \le 5$ theo thứ tự chuẩn, và kiểm tra số bước của @fig:lcalc-factorial.
2. Rút gọn $\mathsf{ack}\, c_m c_n$ với $m, n \le 3$, và kiểm tra rằng $\mathsf{ack}\, c_3 c_3$ tới $c_{61}$ trong $3\,795$ bước.
3. Dịch $c_2$ thành các tổ hợp tử, áp dụng nó cho $f$ và $x$, và đếm số bước yếu tới $f (f x)$.
:::

::: exercise exr:lcalc-lean {level=2 lean=true}
Trong Lean, với `Church α := (α → α) → α → α`, hãy định nghĩa tích của hai số Church và kiểm tra $2 \cdot 3 = 6$ bằng `rfl`. Định nghĩa ánh xạ `ofNat` từ `ℕ` vào `Church α`, và chứng minh rằng `Church.add (ofNat m) (ofNat n) = ofNat (m + n)`.
:::

::: lean exr:lcalc-lean
:::
