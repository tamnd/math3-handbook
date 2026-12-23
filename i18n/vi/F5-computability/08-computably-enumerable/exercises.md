---
title: Bài tập
source: content/F5-computability/08-computably-enumerable/exercises.md
source_hash: "7fedb55e"
translator: agent
reviewed_by: ""
---

::: exercise exr:cenum-evens {level=1}
Mô tả tập các số chẵn theo từng dạng trong bốn dạng của @thm:cenum-equivalent-forms.
:::

::: exercise exr:cenum-squares {level=1}
Chứng tỏ rằng tập giá trị của $x \mapsto x^2$ là tập c.e. Sau đó chứng tỏ rằng tập giá trị của mọi hàm toàn phần tính được tăng ngặt là quyết định được. Suy ra rằng không chương trình nào in ra các phần tử của $K$ theo thứ tự tăng dần.
:::

::: exercise exr:cenum-injective {level=1}
Chứng tỏ rằng mọi tập c.e. vô hạn là tập giá trị của một hàm toàn phần tính được đơn ánh. Những tập c.e. nào không như vậy?
:::

::: exercise exr:cenum-dlo {level=1}
Chứng tỏ rằng lý thuyết $\mathrm{DLO}$ của các thứ tự tuyến tính trù mật không có điểm đầu mút là quyết định được. Dùng @prop:dfn-dlo-complete.
:::

::: exercise exr:cenum-uniform {level=2}
Tìm các hàm toàn phần tính được hai biến $u$ và $i$ với $W_{u(a, b)} = W_a \cup W_b$ và $W_{i(a, b)} = W_a \cap W_b$ với mọi $a$ và $b$.
:::

::: exercise exr:cenum-decidable-subset {level=2}
Chứng tỏ rằng mọi tập c.e. vô hạn có một tập con quyết định được vô hạn.
:::

::: exercise exr:cenum-tot-diagonal {level=2}
Chứng tỏ mà không dùng @thm:cenum-rice-shapiro rằng $\mathrm{Tot}$ không là tập c.e. Giả sử $\mathrm{Tot}$ là tập giá trị của một hàm toàn phần tính được $h$, và xét $x \mapsto \varphi_{h(x)}(x) + 1$.
:::

::: exercise exr:cenum-graph {level=2}
Chứng tỏ rằng một hàm bộ phận $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$ tính được khi và chỉ khi đồ thị $\{ (x, y) : f(x) = y \}$ của nó là tập c.e.
:::

::: exercise exr:cenum-cofinite {level=2}
Chứng tỏ rằng $\{ e : \mathbb{N} \setminus W_e \text{ is finite} \}$ không là tập c.e. và cũng không là tập đối c.e.
:::

::: exercise exr:cenum-self-domain {level=2}
Chứng tỏ rằng có một $e$ với $W_e = \{ e \}$, và một $e$ sao cho $P_e$ và $P_{e + 1}$ tính cùng một hàm.
:::

::: exercise exr:cenum-finite-codes {level=3}
Mã hóa một hàm hữu hạn $\theta$ với miền xác định $x_1 < \dots < x_k$ bằng $\operatorname{code}(\pi(x_1, \theta(x_1)), \dots, \pi(x_k, \theta(x_k)))$. Cho $\mathcal{C}$ là một lớp c.e. Chứng tỏ rằng tập các mã của các hàm hữu hạn thuộc $\mathcal{C}$ là tập c.e.
:::

::: exercise exr:cenum-converse {level=3}
Cho $\mathcal{C}$ là lớp các hàm bộ phận tính được $\psi$ xác định tại một điểm nào đó của $\overline{K}$. Chứng tỏ rằng $\mathcal{C}$ có tính chất của @thm:cenum-rice-shapiro nhưng không là lớp c.e.
:::

::: exercise exr:cenum-index-inseparable {level=3}
Dùng @thm:cenum-recursion để chứng tỏ rằng $\{ e : \varphi_e(0) = 0 \}$ và $\{ e : \varphi_e(0) = 1 \}$ không tách được bằng tập quyết định được.
:::

::: exercise exr:cenum-simple {level=3}
Post gọi một tập c.e. $S$ là *đơn* nếu $\overline{S}$ vô hạn và không chứa tập c.e. vô hạn nào [@post1944]. Cho một chương trình chạy đan xen trên mọi $e$, $x$ và $t$, và với mỗi $e$, đưa vào $S$ số $x > 2e$ đầu tiên mà nó tìm thấy trong $W_e$. Chứng tỏ rằng $S$ là đơn và không quyết định được.
:::

::: exercise exr:cenum-kleene1938 {level=4 source=kleene1938}
Kleene phát biểu định lý đệ quy ở dạng sau: với mọi hàm bộ phận tính được $\psi(z, x)$ có một $e$ với $\varphi_e(x) \simeq \psi(e, x)$ với mọi $x$. Suy ra nó từ @thm:cenum-recursion, và suy ra @thm:cenum-recursion từ nó.
:::

::: exercise exr:cenum-thompson1984 {level=4 source=thompson1984}
Mô hình hóa trình biên dịch của Thompson. Cho $h$ toàn phần và tính được, là trình biên dịch trung thực, và cho $L \ne s$ và $L'$ là các số: chương trình đăng nhập, mã nguồn của một trình biên dịch, và một chương trình đăng nhập có cửa hậu. Chứng tỏ rằng có một $e$ với $\varphi_e(L) = L'$, $\varphi_e(s) = e$ và $\varphi_e(x) = h(x)$ với mọi $x$ khác. Giải thích vì sao $e$, khi nhận mã nguồn sạch $s$, tái tạo chính nó.
:::

::: exercise exr:cenum-compute {level=2 compute=true}
Dùng gói Go `examples/F5/ce`.

1. Chạy `EnumerateK(60)`. Nó liệt kê bao nhiêu phần tử của $K$, và những số nào đến $60$ bị thiếu?
2. Viết một phép biến đổi cho các số Fibonacci, như `fact` là một phép biến đổi cho giai thừa trong các phép kiểm thử, và chạy điểm bất động của nó trên $20$. Nó có kết thúc với $1000$ đơn vị nhiên liệu không?
3. Viết một chương trình Go trong gói `main` in ra chính văn bản của nó bằng `fmt.Printf`, và một phép kiểm thử so sánh đầu ra của nó với tệp, từng byte một, như `TestQuine` làm.
:::

::: exercise exr:cenum-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng một vị từ `p : ℕ → Prop` có một instance `DecidablePred`, có `REPred p` và `REPred fun n => ¬p n` là tính được. Dùng `ComputablePred.computable_iff_re_compl_re`, và cho biết đó là định lý nào của chương này.
:::

::: lean exr:cenum-lean
:::
