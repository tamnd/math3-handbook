---
title: Bài tập
source: content/F5-computability/09-incompleteness-theorems/exercises.md
source_hash: "e8c7bd39"
translator: agent
reviewed_by: ""
---

::: exercise exr:ginc-is-sigma-one {level=1}
Công thức nào trong các công thức sau là $\Sigma_1$, và công thức nào tương đương trong $\mathfrak{N}$ với một công thức $\Sigma_1$?

1. $\exists z \, (x \cdot z = y)$.
2. $\forall z < y \, \exists u \, (u + z = y)$.
3. $\neg \exists u \, (u \cdot u = x)$.
4. $\forall z \, \exists u \, (z < u \wedge x < u)$.
:::

::: exercise exr:ginc-composite {level=1}
Viết một công thức bị chặn $\gamma(x)$ định nghĩa các hợp số trong $\mathfrak{N}$. Giải thích vì sao $\mathsf{Q} \vdash \gamma(\overline{91})$ và $\mathsf{Q} \vdash \neg \gamma(\overline{13})$.
:::

::: exercise exr:ginc-two-plus-two {level=1}
Chứng minh $\bar{2} + \bar{2} = \bar{4}$ từ các tiên đề Q4 và Q5 của @def:pa-robinson, và nêu tên tiên đề dùng ở mỗi dòng.
:::

::: exercise exr:ginc-search {level=1}
`Search` thử các mã $z = 0, 1, 2, \dots$ và đọc $z$ thành cặp $(x, y)$ với $\pi(x, y) = z$ (@alg:rgm-pair). Với $\exists x \, \exists y \, (x + y = \bar{3} \wedge x \cdot y = \bar{2})$, nó tìm ra cặp nào đầu tiên, và tại mã nào?
:::

::: exercise exr:ginc-factorial {level=2}
Viết một công thức $\Sigma_1$ cho đồ thị $y = x!$ của hàm giai thừa, dùng công thức $B(c, d, i, w)$ của F2 cho hàm $\beta$. Không đi qua một chương trình thanh ghi.
:::

::: exercise exr:ginc-q-theorems-ce {level=2}
Chứng tỏ rằng các định lý của $\mathsf{Q}$ tạo thành một tập c.e. không quyết định được. Tập các câu mà $\mathsf{Q}$ bác bỏ có là c.e. không? Nó có quyết định được không?
:::

::: exercise exr:ginc-pi-one {level=2}
Chứng tỏ rằng $\mathsf{Q}$ không chứng minh câu $\Pi_1$ đúng $\forall x \, (\bar{0} + x = x)$. Lấy làm mô hình tập $\mathbb{N}$ với hai phần tử mới $a$ và $b$, và tự định nghĩa $S$, $+$ và $\cdot$ trên chúng.
:::

::: exercise exr:ginc-presburger-fails {level=2}
Số học Presburger $\mathsf{Pr}$, trong ngôn ngữ của $(\mathbb{N}, 0, S, +, <)$, là quyết định được (@thm:pa-presburger-complete). Chứng minh của @thm:ginc-undecidable thất bại ở đâu đối với nó? Những tập nào nó để lại mà không định nghĩa được?
:::

::: exercise exr:ginc-self-inconsistent {level=2}
Cho $T$ là $\mathsf{PA} + \neg \mathrm{Con}_{\mathsf{PA}}$. Chứng tỏ rằng $T$ phi mâu thuẫn, rằng $T \vdash \neg \mathrm{Con}_T$, và rằng $T$ không có mô hình chuẩn.
:::

::: exercise exr:ginc-lob-cases {level=2}
Cho $T$ như trong @thm:ginc-lob và phi mâu thuẫn. Với câu nào trong các câu $\bar{0} = \bar{0}$, $\bot$ và $\mathrm{Con}_T$ thì $T$ chứng minh $\Box \varphi \to \varphi$?
:::

::: exercise exr:ginc-graph-sigma-one {level=3}
Chứng tỏ rằng một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ tính được khi và chỉ khi đồ thị của nó là $\Sigma_1$. Chứng tỏ thêm rằng một hàm toàn phần $f$ tính được khi và chỉ khi đồ thị của nó quyết định được.
:::

::: exercise exr:ginc-represented-computable {level=3}
Chứng minh chiều đảo của @thm:ginc-representability: mọi hàm toàn phần $f \colon \mathbb{N} \to \mathbb{N}$ biểu diễn được trong $\mathsf{Q}$ đều tính được.
:::

::: exercise exr:ginc-productive {level=3}
Cho $T \supseteq \mathsf{Q}$ có tập tiên đề c.e. và các định lý đều đúng, và cho $W_i = \{ e : T \vdash \neg \kappa(\bar{e}) \}$. Chứng tỏ rằng $\neg \kappa(\bar{i})$ đúng và không chứng minh được trong $T$. Vậy câu đúng không chứng minh được của @prop:ginc-th-n-not-ce có thể được tính ra từ $T$.
:::

::: exercise exr:ginc-lob-from-second {level=3}
Suy ra định lý Löb từ định lý thứ hai. Giả sử $T \vdash \Box \varphi \to \varphi$ và $T \nvdash \varphi$, rồi áp dụng định lý thứ hai cho $T + \neg \varphi$. Dùng việc $\mathsf{PA}$ chứng minh $\mathrm{Con}_{T + \neg \varphi} \leftrightarrow \neg \Box \varphi$, tức định lý suy diễn được hình thức hóa.
:::

::: exercise exr:ginc-godel1931 {level=4 source=godel1931}
Gödel giả thiết tính $\omega$-phi mâu thuẫn: không có $\varphi(x)$ nào với $T \vdash \exists x \, \varphi(x)$ và $T \vdash \neg \varphi(\bar{n})$ với mọi $n$. Cho $T \supseteq \mathsf{Q}$ có tập tiên đề quyết định được, và cho $T \vdash G \leftrightarrow \neg \Box G$. Chứng tỏ rằng $T \nvdash \neg G$ khi không có câu $\Sigma_1$ sai nào là định lý của $T$, một giả thiết yếu hơn. Chứng tỏ rằng lý thuyết của @exr:ginc-self-inconsistent phi mâu thuẫn nhưng không $\omega$-phi mâu thuẫn.
:::

::: exercise exr:ginc-tennenbaum1959 {level=4 source=tennenbaum1959}
Định lý Tennenbaum nói về $+$ và $\cdot$, không nói về thứ tự. Hãy dựng một thứ tự tuyến tính tính được trên $\mathbb{N}$ có kiểu của một mô hình không chuẩn đếm được của $\mathsf{PA}$: $\mathbb{N}$ theo sau là $\mathbb{Q}$ bản sao của $\mathbb{Z}$ (@thm:pa-order-type).
:::

::: exercise exr:ginc-compute {level=2 compute=true}
Dùng gói Go `examples/F5/arith`.

1. Chạy `Formula` trên các chương trình `Add`, `Mult` và `Monus` của `examples/F5/regm`, cho phép cộng, phép nhân và phép trừ cắt cụt, với $k = 2$. Đếm các nguyên tử $B$ bằng `Count`, và kiểm tra bằng `IsSigmaOne` rằng mỗi công thức là $\Sigma_1$.
2. Dựng các nhân chứng trên đầu vào $(2, 1)$ bằng `Witness`. Cho biết $t$ và số chữ số của $d$ và của $c$.
3. Kiểm tra bằng `Check` rằng mỗi công thức đúng tại đầu ra đúng và sai tại một đầu ra sai, với mọi đầu vào có $x + y \leq 3$.
:::

::: exercise exr:ginc-lean-beta {level=2 lean=true}
Trong Lean với Mathlib, chứng minh `Nat.beta (Nat.unbeta [2, 7, 1]) 1 = 7` từ `Nat.beta_unbeta_coe`. `Nat.unbeta` thực hiện bước nào của @alg:ginc-witness?
:::

::: lean exr:ginc-lean-beta
:::
