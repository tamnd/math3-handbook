---
title: "Bài tập"
source: content/D14-computational-complexity/05-randomized-classes/exercises.md
source_hash: "9df958b4"
translator: agent
reviewed_by: ""
---

::: exercise exr:bppr-freivalds-error {level=1}
Trong phép kiểm tra Freivalds, lấy các phần tử của $r$ theo phân phối đều trong $\{0, 1, \dots, 2^b - 1\}$ thay cho $\{0, 1\}$.

1. Chỉ ra rằng một lần kiểm tra bỏ sót lỗi với xác suất không vượt quá $2^{-b}$.
2. So sánh một lần kiểm tra với $b = 30$ và $30$ lần kiểm tra với $b = 1$ khi $n = 1000$: mỗi cách cần bao nhiêu phép nhân?
:::

::: exercise exr:bppr-rp-closure {level=1}
Cho $A, B \in \mathrm{RP}$. Chỉ ra rằng $A \cup B$ và $A \cap B$ thuộc $\mathrm{RP}$.
:::

::: exercise exr:bppr-bpp-complement {level=1}
Chỉ ra rằng $\mathrm{BPP}$ và $\mathrm{ZPP}$ đóng với phép lấy phần bù. Vì sao cùng chứng minh đó không dùng được cho $\mathrm{RP}$ và cho $\mathrm{PP}$?
:::

::: exercise exr:bppr-runs {level=1}
Mỗi lần chạy của một máy sai với xác suất không vượt quá $\frac13$. Theo bất đẳng thức Hoeffding, bao nhiêu lần chạy là đủ để câu trả lời của đa số chỉ sai với xác suất không vượt quá $10^{-9}$? Dùng hàm `VoteError` để tìm số lần chạy lẻ nhỏ nhất đủ cho yêu cầu này.
:::

::: exercise exr:bppr-weak-rp {level=2}
Một máy chạy trong thời gian đa thức không bao giờ chấp nhận một từ $x \notin A$. Máy chấp nhận mỗi từ $x \in A$ có độ dài $n \geq 1$ với xác suất ít nhất là $\frac1n$, nên xác suất sai của máy có thể lớn tới $1 - \frac1n$.

1. Chỉ ra rằng $A \in \mathrm{RP}$.
2. Chỉ ra điều tương tự với $n^{-c}$ thay cho $\frac1n$, trong đó $c \geq 1$ là một số nguyên.
3. Điều gì không còn đúng với $2^{-n}$ thay cho $\frac1n$?
:::

::: exercise exr:bppr-zpp-root {level=2}
Cho $p$ là một số nguyên tố lẻ. Đúng một nửa trong các số $1, \dots, p - 1$ không phải là số chính phương theo modulo $p$, và $z$ là một trong các số đó khi và chỉ khi $z^{(p - 1)/2} \equiv -1 \pmod p$. Có một thuật toán tất định (Tonelli) chạy trong thời gian đa thức và tính một căn bậc hai của $a$ theo modulo $p$ từ $p$, một số chính phương $a$ và một số $z$ không phải là số chính phương.

1. Gọi $2^\tau$ là lũy thừa nhỏ nhất của hai với $2^\tau \geq p$. Chọn $z$ theo phân phối đều trong $\{0, \dots, 2^\tau - 1\}$. Chỉ ra rằng với xác suất ít nhất là $\frac16$, ta có $z < p$ và $z$ không phải là số chính phương theo modulo $p$.
2. Cho $p$ là một số nguyên tố lẻ và $a$ là một số chính phương khác $0$ theo modulo $p$. Gọi $r$ là số nhỏ hơn trong hai căn bậc hai của $a$ trong $\{1, \dots, p - 1\}$. Gọi $A$ là tập các bộ ba $\langle p, a, i \rangle$ thuộc loại này sao cho chữ số nhị phân thứ $i$ của $r$ là $1$. Chỉ ra rằng $A \in \mathrm{ZPP}$.
3. Tìm một cận cho số lần chọn $z$ trung bình trong một máy không có đồng hồ.
:::

::: exercise exr:bppr-np-in-bpp {level=2}
Chỉ ra rằng nếu $\mathrm{NP} \subseteq \mathrm{BPP}$, thì $\mathrm{NP} = \mathrm{RP}$. (Tìm một phép gán thỏa công thức, mỗi lần một biến.)
:::

::: exercise exr:bppr-pp-complement {level=2}
Cho $M$ là một máy cho $A \in \mathrm{PP}$, dùng $m \geq 2$ đồng xu trên $x$. Một máy mới chạy $M$ rồi tung thêm $m$ đồng xu. Nếu mọi kết quả tung thêm đều là $0$, máy mới bác bỏ. Trong trường hợp còn lại, máy mới đưa ra câu trả lời của $M$.

1. Chỉ ra rằng máy mới chấp nhận $x$ với xác suất lớn hơn $\frac12$ nếu $x \in A$, và với xác suất *nhỏ hơn* $\frac12$ nếu $x \notin A$.
2. Kết luận rằng $\mathrm{PP}$ đóng với phép lấy phần bù.
:::

::: exercise exr:bppr-promise {level=2}
1. Chứng minh @prop:bppr-promise-complete.
2. Tập $Y$ của mệnh đề là một tập từ. Giải thích vì sao chứng minh này không cho thấy rằng $Y \in \mathrm{BPP}$.
:::

::: exercise exr:bppr-bpp-bpp {level=2}
Gọi $\mathrm{BPP}^{A}$ là lớp các tập mà một máy xác suất với lời sấm $A$ (@def:phie-relativized) quyết định trong thời gian đa thức với các sai số của $\mathrm{BPP}$. Chỉ ra rằng $\mathrm{BPP}^A = \mathrm{BPP}$ với mỗi $A \in \mathrm{BPP}$. Nói ngắn gọn, $\mathrm{BPP}^{\mathrm{BPP}} = \mathrm{BPP}$.
:::

::: exercise exr:bppr-mixing-same {level=2}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh, và đặt $\lambda = \lambda(G)$.

1. Chỉ ra rằng một đỉnh của một tập khác rỗng $S$ có trung bình không quá $\lambda + (d - \lambda) \frac{|S|}{n}$ cạnh tới các đỉnh của $S$, trong đó một khuyên được tính một lần.
2. So sánh kết quả này với phép đếm trong @ex:bppr-mixing cho năm đỉnh có $x = 0$.
3. Giả sử $G$ không có khuyên và không có cạnh song song. Từ đó suy ra cận nào cho số đỉnh của một đồ thị con đầy đủ, nếu $n > d - \lambda$?
:::

::: exercise exr:bppr-diameter {level=2}
Cho $G$ là một đồ thị $d$-chính quy có $n \geq 2$ đỉnh, và đặt $\sigma = \lambda(G)/d$ với $0 < \sigma < 1$.

1. Chỉ ra rằng nếu $\sigma^t < \frac1n$, thì có một hành trình gồm đúng $t$ bước giữa hai đỉnh bất kỳ.
2. Kết luận rằng hai đỉnh bất kỳ có khoảng cách không vượt quá $\frac{\ln n}{\ln (1/\sigma)} + 1$.
3. Bạn được cận nào cho đồ thị $G_{1000}$ của @sec:bppr-gabber-galil, có một triệu đỉnh?
:::

::: exercise exr:bppr-independent {level=2}
Cho $S$ là một tập đỉnh với $e(S, S) = 0$ trong một đồ thị $d$-chính quy có $n$ đỉnh.

1. Chỉ ra rằng $|S| \leq \frac{\lambda}{d + \lambda} \, n$.
2. Kết quả này cho cận nào với đồ thị $G_5$ của @sec:bppr-gabber-galil? Tìm giá trị lớn nhất thực sự. (Những đỉnh nào của $G_5$ không có khuyên?)
:::

::: exercise exr:bppr-matching {level=3}
Cho $X$ là một ma trận $m \times m$ gồm các biến. Với $k \leq m$, gọi $e_k$ là tổng của các tích gồm $k$ trị riêng khác nhau của $X$, và gọi $p_i$ là vết của $X^i$.

1. Chỉ ra rằng $k \, e_k = \sum_{i = 1}^k (-1)^{i - 1} e_{k - i} \, p_i$. (Xét đạo hàm lôgarit của $\prod_j (1 + x_j t)$.)
2. Tìm một mạch số học có kích thước đa thức theo $m$, không có phép chia, cho $m! \det X$.
3. Dùng @thm:gmx-tutte-matrix và @thm:bppr-pit để chỉ ra rằng tập các đồ thị có một cặp ghép hoàn hảo thuộc $\mathrm{RP}$. Bạn thấy những khác biệt nào so với @alg:gmx-tutte-test?
:::

::: exercise exr:bppr-gap-diameter {level=3}
Cho $G$ là một đồ thị $d$-chính quy liên thông có $n \geq 2$ đỉnh, và gọi $\Delta$ là khoảng cách lớn nhất giữa hai đỉnh.

1. Chỉ ra rằng mỗi trị riêng $\mu$ của $A$ khác với trị riêng thứ nhất thỏa mãn $d - \mu \geq \frac{1}{n \Delta}$.
2. Giả sử có một khuyên tại mỗi đỉnh. Chỉ ra rằng $d + \mu \geq 2$, và đưa ra một cận cho $\lambda(G)$.
3. Một $\Delta$ nhỏ không cho một khe lớn. Với $m \geq 4$, lấy hai đồ thị đầy đủ có $m$ đỉnh, bỏ một cạnh $uv$ của đồ thị thứ nhất và một cạnh $u'v'$ của đồ thị thứ hai, rồi thêm các cạnh $uu'$ và $vv'$. Chỉ ra rằng $\Delta = 3$, nhưng $d - \mu \leq \frac4m$ với một trị riêng $\mu$ nào đó khác với trị riêng thứ nhất.
:::

::: exercise exr:bppr-lower-bound {level=4 source=nilli1991}
Cho $d \geq 3$ cố định, và cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh, trong đó cho phép các khuyên và các cạnh song song. Chỉ ra rằng
$$ \lambda(G) \geq 2 \sqrt{d - 1} \, \bigl( 1 - \varepsilon_n \bigr) $$
với các số $\varepsilon_n$ chỉ phụ thuộc vào $n$ và $d$ và tiến tới $0$ khi $n \to \infty$. (Đếm các hành trình có độ dài $2k$ quay về điểm xuất phát, và so sánh với vết của $A^{2k}$.)
:::

::: exercise exr:bppr-eigenvalues {level=2 compute=true}
Tính $\lambda(G_n)$ cho các đồ thị của @sec:bppr-gabber-galil với $n = 2, \dots, 40$. Các giá trị có tăng theo $n$ không? Giá trị lớn nhất là bao nhiêu, so với $5 \sqrt 2$?
:::

::: exercise exr:bppr-lean {level=2 lean=true}
Chứng minh trong Lean cận cho việc bỏ phiếu trong @thm:bppr-amplification. Mathlib có bất đẳng thức Hoeffding cho tổng các biến dưới tên `ProbabilityTheory.HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun`, và có `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc` cho một biến bị chặn.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory

theorem vote_error {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hind : iIndepFun X μ) (hm : ∀ i, Measurable (X i))
    (h01 : ∀ i ω, X i ω ∈ Set.Icc (0 : ℝ) 1) (p : ℝ) (hp : p ≤ 1 / 2)
    (hX : ∀ i, μ[X i] ≤ p) (k : ℕ) :
    μ.real {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ≤
      Real.exp (-2 * k * (1 / 2 - p) ^ 2) := by
  sorry
```
:::
