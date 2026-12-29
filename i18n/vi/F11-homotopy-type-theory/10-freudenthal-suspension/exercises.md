---
title: "Bài tập"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/exercises.md
source_hash: "6a67490f"
translator: agent
reviewed_by: ""
---

::: exercise exr:freu-base-loop {level=1}
Cho $(X, x_0)$ là một kiểu có điểm gốc. Chứng minh $\sigma(x_0) = \mathrm{refl}$ mà không dùng tên $\iota$: tổng quát hóa $m_{x_0}$ thành một đường $r : \mathrm{N} = y$ với $y$ tự do, rồi dùng quy nạp đường có gốc. Sau đó chứng minh rằng với $X := \mathbf{1}$, ánh xạ $\sigma$ đồng luân với ánh xạ hằng nhận giá trị $\mathrm{refl}$.
:::

::: exercise exr:freu-s5 {level=1}
Chỉ ra rằng $\pi_k(S^5) \to \pi_{k+1}(S^6)$ là một đẳng cấu với $1 \le k \le 8$ và là toàn ánh với $k = 9$. Bạn dùng những kết quả nào?
:::

::: exercise exr:freu-below {level=1}
Cho $n \ge 2$ và $1 \le k < n$. Chứng minh rằng $\pi_k(S^n)$ tầm thường.
:::

::: exercise exr:freu-not-truncated {level=2}
Chứng minh rằng $S^n$ không phải là một $(n - 1)$-kiểu, với mỗi $n \ge 0$. Xét $n = 0$ và $n = 1$ tách riêng khỏi $n \ge 2$.
:::

::: exercise exr:freu-pi4-cyclic {level=2}
Chứng minh rằng $\pi_4(S^3)$ là một nhóm cyclic, và rằng ảnh của một phần tử sinh của $\pi_3(S^2)$ sinh ra nhóm đó.
:::

::: exercise exr:freu-stem-one {level=2}
Chứng minh $\pi_{n+1}(S^n) \cong \pi_4(S^3)$ với mọi $n \ge 3$. Với kết quả của Brunerie trong @sec:freu-known, đó là nhóm nào?
:::

::: exercise exr:freu-degree {level=2}
Cho $n \ge 1$. Chứng minh rằng có một song ánh giữa tập hợp $\lVert S^n \to_\bullet S^n \rVert_0$ các lớp ánh xạ bảo toàn điểm gốc và $\mathbb{Z}$.
:::

::: exercise exr:freu-truncations {level=2}
Cho $(X, x_0)$ là một kiểu có điểm gốc và $n$-liên thông, với $n \ge 0$. Chứng minh $\lVert X \rVert_{2n} \simeq \lVert \Omega \Sigma X \rVert_{2n}$.
:::

::: exercise exr:freu-suspension-connected {level=2}
Cho $(X, x_0)$ là một kiểu có điểm gốc và $n$-liên thông, với $n \ge 0$. Từ @thm:freu-freudenthal, chứng minh rằng $\Sigma X$ là $(n + 1)$-liên thông, không dùng @cor:trnc-spheres. Trước hết, chỉ ra rằng $\Sigma X$ là $0$-liên thông và rằng $\Omega \Sigma X$ là $n$-liên thông.
:::

::: exercise exr:freu-false-bound {level=2}
Cho $h : A \to B \to Y$ là một ánh xạ của hai biến, $\gamma : a = a'$ và $\delta : b = b'$. Chứng minh luật hình vuông
$$ \mathrm{ap}_{h(-, b)}(\gamma) \bullet \mathrm{ap}_{h(a', -)}(\delta) = \mathrm{ap}_{h(a, -)}(\delta) \bullet \mathrm{ap}_{h(-, b')}(\gamma) . $$
Sau đó, cho $Y := W_{\mathbf{2}}$ là hình số tám với các vòng $\ell_0$ và $\ell_1$ của @thm:scir-bouquet, và cho $f := \mathrm{rec}_{S^1}(\mathrm{pt}, \ell_0)$ và $g := \mathrm{rec}_{S^1}(\mathrm{pt}, \ell_1)$, như trong @ex:freu-commuting-square. Lấy $\mathrm{refl}$ làm đường $p : f(\mathrm{base}) = g(\mathrm{base})$ của định lý. Chứng minh rằng không có $h$, $H_1$, $H_2$ nào cùng với một đường $H_1(\mathrm{base})^{-1} \bullet H_2(\mathrm{base}) = \mathrm{refl}$. Kết luận rằng @thm:freu-wedge-connectivity sai khi lấy $n + m + 1$ thay cho $n + m$.
:::

::: exercise exr:freu-not-injective {level=2}
Lấy $\pi_4(S^3) \cong \mathbb{Z}/2$ làm một kết quả cho trước. Chứng minh rằng $\pi_3(S^2) \to \pi_4(S^3)$ không phải là đơn ánh. Giải thích vì sao điều này cho thấy miền $k \le 2n - 2$ của @thm:freu-spheres không thể dài hơn với $n = 2$.
:::

::: exercise exr:freu-unit-type {level=2}
Chứng minh rằng $\Sigma \mathbf{1}$ co rút được, và rằng với $X := \mathbf{1}$, ánh xạ $\sigma$ là một tương đương. @thm:freu-freudenthal nói gì với $X$ này?
:::

::: exercise exr:freu-zero-sphere {level=2}
Cho $X := S^0 \equiv \mathbf{2}$, với điểm gốc $0_{\mathbf{2}}$. Dùng @thm:hits-circle-suspension và @thm:scir-loops, tìm các số nguyên tương ứng với $\sigma(0_{\mathbf{2}})$ và $\sigma(1_{\mathbf{2}})$, và chỉ ra rằng $\sigma$ không phải là toàn ánh. Giả thiết nào của @thm:freu-freudenthal không được thỏa mãn, và định lý sẽ cần $X$ có bậc liên thông nào?
:::

::: exercise exr:freu-extension-level {level=3}
Cho $A$, $B$, $f$, $g$ và $p$ như trong @thm:freu-wedge-connectivity, nhưng cho $P$ là một họ các $(n + m + r)$-kiểu với $r \ge 0$. Cho $Q$ như trong chứng minh của định lý đó. Chứng minh rằng kiểu $\sum_{\ell : \prod_{a} Q(a)} \big(\ell(a_0) = (g, p^{-1})\big)$ các mở rộng là một $(r - 2)$-kiểu. Vậy nó co rút được với $r = 0$, và là một mệnh đề với $r = 1$. Đưa ra một trường hợp với $r = 1$ mà nó rỗng.
:::

::: exercise exr:freu-stable-table {level=2 compute=true}
Chương trình trong `examples/F11/stable` chứa các nhóm của @fig:freu-table. In ra các điểm cuối $2n - 2$ của các miền với $1 \le n \le 7$. Sau đó so sánh $\pi_k(S^n)$ với $\pi_{k+1}(S^{n+1})$ tại mỗi chỗ của miền mà cả hai nhóm đều có trong bảng, tức là với $k \le 7$ và $n \le 5$. Kiểm tra bằng tay rằng có $2 + 4 + 6 + 7 = 19$ chỗ như vậy với $k \ge 1$, rồi chạy các bài kiểm thử.
:::

::: exercise exr:freu-lean-ranges {level=2 lean=true}
Chứng minh phần số học của các miền trong Lean: $n \le 2n - 2$ với $n \ge 2$, và thân $s$ nằm trong miền ổn định từ $n = s + 2$ trở đi. Phép trừ trên $\mathbb{N}$ trong Lean bị chặn dưới tại $0$.

```lean
import Mathlib.Data.Nat.Notation

theorem range_diag (n : ℕ) (h : 2 ≤ n) : n ≤ 2 * n - 2 := by
  sorry

theorem range_stem (s n : ℕ) (h : s + 2 ≤ n) : n + s ≤ 2 * n - 2 := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao vòng $\sigma(x)$ trong @fig:freu-sigma cần kinh tuyến của điểm gốc, và điều gì hỏng nếu chỉ dùng riêng kinh tuyến $\mathrm{merid}(x)$.
- Chứng minh dựng một họ mã, như Chương 8 đã làm cho đường tròn. Hãy so sánh hai họ: các thớ của chúng, các phép vận chuyển của chúng và vai trò của tính đơn trị.
- *Dạy lại cho người khác.* Cho xem @fig:freu-table, để người nghe tìm ra miền ổn định, rồi nói cuốn sách này chứng minh những ô nào cho các kiểu.
- Dự án: thêm các thân từ $s = 4$ tới $s = 7$ lấy từ [@toda1962] vào chương trình trong `examples/F11/stable`, và liệt kê chỗ mà mỗi thân đi vào miền ổn định.
