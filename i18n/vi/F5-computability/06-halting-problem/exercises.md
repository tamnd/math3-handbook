---
title: Bài tập
source: content/F5-computability/06-halting-problem/exercises.md
source_hash: "2aeb1a60"
translator: agent
reviewed_by: ""
---

::: exercise exr:halt-index-short {level=1}
Hãy tìm số của chương trình $\mathrm{dec}(1, 3), \mathrm{inc}(0)$ và hàm một đối số mà nó tính. Sau đó hãy tìm chương trình $P_{100}$ và hàm của nó.
:::

::: exercise exr:halt-first-partial {level=1}
Dùng @fig:halt-numbering, chứng minh rằng $\varphi_e$ toàn phần với mọi $e < 20$. Số $e$ nhỏ nhất với $W_e \ne \mathbb{N}$ là số nào?
:::

::: exercise exr:halt-universal-loop {level=2}
Hãy theo dõi trình thông dịch của @alg:halt-universal trên $P_{22} = \mathrm{dec}(0, 1)$ và đầu vào $0$. Hãy cho ba hàng đầu tiên $(\ell, c, G)$ của vết của nó, và nói vì sao nó không bao giờ dừng.
:::

::: exercise exr:halt-zero-input {level=2}
Chứng minh rằng $\{ e : \varphi_e(0) \downarrow \}$ không quyết định được. Hãy dùng định lý s-m-n để dựng từ $e$ một chương trình bỏ qua đầu vào của nó và chạy $P_e$ trên $e$.
:::

::: exercise exr:halt-total-set {level=2}
Hãy dùng hàm $g(a) = s^1_1(e, a)$ của @sec:halt-smn để chứng minh rằng $\{ e : \varphi_e \text{ total} \}$ không quyết định được.
:::

::: exercise exr:halt-k-range {level=2}
Chứng minh rằng $K$ là miền giá trị của một hàm toàn phần tính được. Hãy dùng @alg:halt-dovetail và sự kiện $K$ vô hạn.
:::

::: exercise exr:halt-s-blank {level=3}
1. Chứng minh rằng nếu $S$ tính được thì ta quyết định được một máy Turing ở dạng của @def:turm-busy-beaver có dừng trên băng trống hay không.
2. Chứng minh rằng bài toán này không quyết định được: từ $e$, hãy dựng một máy Turing dừng trên băng trống đúng khi $P_e$ dừng trên $e$, dùng @thm:turm-equivalence và @thm:halt-smn.
:::

::: exercise exr:halt-two-values {level=3}
Đặt $\psi(e) = 1$ nếu $\varphi_e(e) = 0$, đặt $\psi(e) = 0$ nếu $\varphi_e(e)$ xác định và khác $0$, và để $\psi(e)$ không xác định trong trường hợp còn lại. Chứng minh rằng $\psi$ bộ phận tính được và không có mở rộng toàn phần tính được nào. Vậy ngay cả một hàm có giá trị trong $\{ 0, 1 \}$ cũng có thể không có mở rộng như vậy.
:::

::: exercise exr:halt-smn-length {level=3}
Chứng minh rằng $s^m_n(e, a)$ đơn ánh theo $a$ khi cố định $e$, $m$ và $n$, và rằng $s^m_n(e, a) > e$. Hãy kết luận lại rằng mọi hàm tính được có vô hạn chỉ số.
:::

::: exercise exr:halt-turing1937 {level=4 source=turing1937}
Mục 8 trong bài báo của Turing chứng minh rằng không có máy nào quyết định được một máy có *không vòng* (circle-free) hay không, tức là nó có in ra vô hạn chữ số hay không. Hãy đọc lập luận đó. Hãy giải thích vì sao nó dùng các máy không vòng chứ không dùng các máy dừng, và máy đường chéo ở đó tương ứng với $D$ trong @thm:halt-halting như thế nào.
:::

::: exercise exr:halt-rado1962 {level=4 source=rado1962}
Bài báo của Radó chứng minh rằng $\Sigma$ không tính được. Hãy cho một chứng minh ngắn của sự kiện yếu hơn này. Giả sử $\Sigma$ tính được, lấy một máy có $C$ trạng thái tính $x \mapsto \Sigma(2x) + 1$, đặt $\mathrm{Wr}_x$ của @thm:halt-busy-beaver phía trước nó, và chọn $x$ cho khéo.
:::

::: exercise exr:halt-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/univ`, với `go test ./F5/univ` từ `examples`, hoặc chương trình của riêng bạn.

1. Hãy chạy `Universal` trên số của Mult của Chương 1 với $x, y \le 3$, và so sánh các đầu ra và số vòng với số bước của một lần chạy trực tiếp.
2. Hãy chạy `Dovetail` trên $P_{56}$ trong $20$ giai đoạn. Những đầu vào nào được liệt kê, và ở những giai đoạn nào?
3. Hãy dựng $s^1_1(e_{\mathrm{Mult}}, 3)$ bằng `Smn` và kiểm tra rằng nó tính $3y$ với $y \le 10$.
:::

::: exercise exr:halt-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh `¬ComputablePred fun c => (Nat.Partrec.Code.eval c 0).Dom` từ `ComputablePred.halting_problem`. Sau đó hãy đọc các phát biểu của `ComputablePred.halting_problem_re` và `Nat.Partrec.Code.eval_part`, và nói chúng ứng với những kết quả nào của chương này.
:::

::: lean exr:halt-lean
:::
