---
title: "Bài tập"
source: content/F5-computability/12-kolmogorov-complexity/exercises.md
source_hash: "dd469ebe"
translator: agent
reviewed_by: ""
---

::: exercise exr:kolm-zeros {level=1}
Hãy chứng tỏ rằng $C(0^n) \le \log_2(n + 1) + c$ với một hằng số $c$ và mọi $n$. Hãy tính $C_D(0^{16})$.
:::

::: exercise exr:kolm-count-short {level=1}
Có bao nhiêu xâu có độ dài nhỏ hơn $n$? Có bao nhiêu xâu có độ dài không quá $n$?
:::

::: exercise exr:kolm-go-program {level=1}
Hãy viết một chương trình Go ngắn in ra $(01)^{4096}$, mẫu lặp có độ dài $8192$. Hãy so sánh độ dài tính bằng bit của nó với $C_D$ và với cận từ `compress/flate` của @sec:kolm-uses. Vì sao cả ba đều là cận trên của $C$, sai khác các hằng số?
:::

::: exercise exr:kolm-reverse {level=1}
Hãy chứng tỏ rằng $C(x^R) \le C(x) + c$, trong đó $x^R$ là xâu $x$ viết ngược. Từ đó suy ra $|C(x^R) - C(x)| \le c$.
:::

::: exercise exr:kolm-double {level=2}
Hãy chứng tỏ rằng $C(xx) \le C(x) + c$ với một hằng số $c$ và mọi $x$.
:::

::: exercise exr:kolm-half {level=2}
Hãy chứng tỏ rằng hơn một nửa số xâu có độ dài $n$ thỏa mãn $C(x) \ge n - 1$.
:::

::: exercise exr:kolm-not-monotone {level=2}
Hãy chứng tỏ rằng $C$ không tăng theo độ dài: có các xâu $x, y$ với $|x| < |y|$ và $C(x) > C(y)$.
:::

::: exercise exr:kolm-prefix-code {level=2}
Với một số $n$, đặt $d(n) = \widehat{\ell} \, \mathrm{str}(n)$, trong đó $\ell = |\mathrm{str}(n)|$ và $\widehat{\ell}$ là mã của $\mathrm{str}(\ell)$. Hãy chứng tỏ rằng các xâu này tạo thành một tập không tiền tố, và $|d(n)| \le \log_2(n + 1) + 2 \log_2(\log_2(n + 1) + 1) + 1$.
:::

::: exercise exr:kolm-pair {level=2}
Hãy chứng tỏ rằng $C(xy) \le C(x) + C(y) + 2 \log_2(C(x) + 1) + c$.
:::

::: exercise exr:kolm-k-upper {level=2}
Hãy chứng tỏ rằng $K(x) \le |x| + 2 \log_2(|x| + 1) + c$.
:::

::: exercise exr:kolm-immune {level=3}
Hãy chứng tỏ rằng không có tập c.e. vô hạn nào gồm toàn các xâu không nén được. Từ đó suy ra $\{ x : C(x) < |x| \}$ là tập đơn (@def:tdeg-simple).
:::

::: exercise exr:kolm-partial {level=3}
Cho $g$ là một hàm tính được bộ phận từ các xâu vào $\mathbb{N}$ với $g(x) \le C(x)$ ở mọi chỗ $g(x)$ xác định. Hãy chứng tỏ rằng $g$ bị chặn trên miền xác định của nó.
:::

::: exercise exr:kolm-kraft-converse {level=3}
Cho $\ell_0 \le \ell_1 \le \cdots$ là một dãy tính được các số nguyên dương với $\sum_i 2^{-\ell_i} \le 1$. Hãy dựng một máy không tiền tố $M$ với $K_M(\mathrm{str}(i)) \le \ell_i$ với mọi $i$. Hãy dùng cách dựng của @prop:grd-kraft.
:::

::: exercise exr:kolm-omega-degree {level=3}
Cho $A = \{ i : \omega_i = 1 \}$ là tập các vị trí của các bit $1$ của $\Omega$. Hãy chứng tỏ rằng $A \equiv_T K$ (@def:ahier-turing-reducible).
:::

::: exercise exr:kolm-kolmogorov1965 {level=4 source=kolmogorov1965}
Hãy đọc bài báo của Kolmogorov. Ông so sánh ba cách định nghĩa lượng thông tin: tổ hợp, xác suất và thuật toán. Hãy phát biểu từng cách, và giải thích vì sao ông chọn cách thứ ba.
:::

::: exercise exr:kolm-chaitin1974 {level=4 source=chaitin1974}
Hãy đọc bài báo của Chaitin. Ông đo thông tin trong một hệ hình thức như thế nào, và ông chứng minh dạng nào của @thm:kolm-chaitin? Hãy so sánh cận của ông với hằng số $L_T$ trong bài.
:::

::: exercise exr:kolm-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/kolm`.

1. Hãy chạy `Upper` trên `Pattern(n)`, `PiBits(n)` và `Flips(n)` với $n = 64$ và $n = 8192$. Cận nào tốt hơn cho xâu nào, và vì sao?
2. Hãy chạy `Count(n, c)` với $n \le 16$ và $c \le 4$, và kiểm tra mỗi số đếm với cận $2^{n - c} - 1$. Với những $n$ nào thì `Count(n, 0)` bằng không, và vì sao?
3. Hãy chạy `OmegaStages(1024)`. Ở những giai đoạn nào $\Omega_{H, s}$ lần đầu đạt $3/4$ và $7/8$?
:::

::: exercise exr:kolm-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh `∑ k ∈ Finset.range n, 2 ^ k < 2 ^ n` với mọi số tự nhiên `n`, dùng `Nat.geomSum_eq`. Điều này kiểm tra bước nào của @thm:kolm-incompressible?
:::

::: lean exr:kolm-lean
:::
