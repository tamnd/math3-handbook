---
title: "Bài tập"
source: content/C17-convex-analysis/12-path-following/exercises.md
source_hash: "ead638c2"
translator: agent
reviewed_by: ""
---

::: exercise exr:pfol-steps {level=1}
Lấy một hàm chắn với $\nu = 100$. (a) Cận của @thm:pfol-short-step đòi hỏi bao nhiêu bước ngắn để tăng $t$ theo hệ số $10^6$? (b) Với hệ số $1 + \gamma/(\beta + \sqrt{\nu})$ của phương pháp, cần bao nhiêu bước cho cùng mức tăng đó? (c) Tại $t = 10^4$, hãy tính hai cận của @prop:pfol-gap cho khe, cận có biểu thức trong ngoặc và cận đơn giản hơn với $\frac{41}{36} \nu$.
:::

::: exercise exr:pfol-purify {level=1}
Trong bài toán quy hoạch của cuốn sách, cực tiểu hóa $c^{\mathsf{T}} x$ với $c = (-3, -2)$. Bắt đầu phép làm sạch của @thm:pfol-rounding tại điểm $x(10) = (2.9433, 0.9392)$ của @tbl:pfol-volume với hướng $d = (1, 0)$. Hãy thực hiện từng bước, và kiểm tra rằng nó kết thúc tại đỉnh tối ưu.
:::

::: exercise exr:pfol-orthant-scaling {level=1}
Cho $x$ và $s$ là các vectơ dương trong $\mathbb{R}^n$ và $\varphi(x) = - \sum_i \log x_i$. Chứng minh rằng $w_i = \sqrt{x_i / s_i}$ cho $w > 0$ duy nhất với $\varphi''(w) x = s$. Chứng minh rằng $x_i / w_i = w_i s_i = \sqrt{x_i s_i}$. Đây là trường hợp đường chéo của $W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$ trong chứng minh của @thm:pfol-nesterov-todd.
:::

::: exercise exr:pfol-description {level=2}
Đoạn $[0, 1]$ là tập các $x$ với $x \ge 0$, viết $k$ lần, và $1 - x \ge 0$. Hàm chắn lôgarit của nó là $\varphi_k(x) = - k \log x - \log(1 - x)$, với $\nu = k + 1$. Với bài toán $\min \{ x : 0 \le x \le 1 \}$, hãy tìm tâm giải tích và đường trung tâm $x(t)$. Chứng minh rằng $t \, x(t) \to k$ khi $t \to \infty$. Điều này nói gì về sự phụ thuộc của đường vào cách mô tả $Q$?
:::

::: exercise exr:pfol-length {level=2}
Cho $x(t)$ là đường trung tâm của @def:pfol-central-path. Chứng minh rằng $\lVert x'(t) \rVert_{x(t)} \le \sqrt{\nu}/t$, nên độ dài của đường từ $t_0$ đến $t_1$, đo bằng các chuẩn địa phương, không lớn hơn $\sqrt{\nu} \log(t_1 / t_0)$. Một bước Newton đầy đủ cho $f_t$ từ $x$ có độ dài $\lambda_t(x)$ trong chuẩn địa phương tại $x$. Hãy giải thích vì sao điều này làm cho hệ số $1 + O(1/\sqrt{\nu})$ cho $t$ ở mỗi bước là tự nhiên.
:::

::: exercise exr:pfol-lorentz {level=2}
Cho $L = \{ (x_0, \bar x) \in \mathbb{R} \times \mathbb{R}^k : x_0 \ge \lvert \bar x \rvert \}$ và $\varphi(x) = - \log(x_0^2 - \lvert \bar x \rvert^2)$. Hãy tính $- \varphi'(x)$ trên $\operatorname{int} L$. Chứng minh rằng nó nằm trong $\operatorname{int} L$, tập này là $\operatorname{int} L^*$ vì $L$ tự đối ngẫu, và $\langle - \varphi'(x), x \rangle = 2$. Trên đường trung tâm của một quy hoạch nón trên $L$, khe bằng bao nhiêu?
:::

::: exercise exr:pfol-correlation {level=2}
Hãy tổng quát hóa @ex:pfol-sdp-path. Cực đại hóa $\langle J - I, X \rangle$ trên $X \in \mathbb{S}^n_+$ với $x_{ii} = 1$, trong đó $J$ là ma trận gồm toàn số một. Do tính đối xứng, $X(t) = (1 - x) I + x J$ và $S(t) = (1 - y) I - J$. Chứng minh rằng $t = x / ((1 - x)(1 + (n - 1) x))$. Hãy tìm các giới hạn $X^*$ và $S^*$, và kiểm tra rằng chúng bù chặt.
:::

::: exercise exr:pfol-embedding {level=2}
Đây là mô hình thuần nhất của Goldman và Tucker [@goldmantucker1957], phần cốt lõi của phép nhúng tự đối ngẫu ở @sec:pfol-primal-dual. Lấy (P) $\min \{ c^{\mathsf{T}} x : A x = b, \ x \ge 0 \}$ và bài toán đối ngẫu (D) $\max \{ b^{\mathsf{T}} y : A^{\mathsf{T}} y + s = c, \ s \ge 0 \}$ của nó. Xét các nghiệm $(y, x, \tau, s, \kappa)$ của
$$ A x - b \tau = 0 , \qquad A^{\mathsf{T}} y + s - c \tau = 0 , \qquad c^{\mathsf{T}} x - b^{\mathsf{T}} y + \kappa = 0 , \qquad x, s \ge 0 , \ \tau, \kappa \ge 0 . $$

1. Chứng minh rằng $x^{\mathsf{T}} s + \tau \kappa = 0$ với mọi nghiệm.
2. Nếu $\tau > 0$, chứng minh rằng $x/\tau$ và $(y/\tau, s/\tau)$ là tối ưu với (P) và (D).
3. Nếu $\kappa > 0$, chứng minh rằng (P) hoặc (D) không có điểm chấp nhận được.
4. Hãy tìm mọi nghiệm khi $A = c = 1$ và $b = 1$, rồi khi $b = -1$.

Theo phần 1, không nghiệm nào có $x, s, \tau, \kappa > 0$, nên mô hình này không có điểm trong và không có đường trung tâm. Ye, Todd và Mizuno thêm một biến và một hàng nữa, và bài toán quy hoạch của họ có một điểm trong đã biết.
:::

::: exercise exr:pfol-geometric-mean {level=2}
Với các ma trận xác định dương $A$ và $B$, đặt $A \# B = A^{1/2} (A^{-1/2} B A^{-1/2})^{1/2} A^{1/2}$. (a) Chứng minh rằng $Z = A \# B$ là nghiệm xác định dương duy nhất của $Z A^{-1} Z = B$. (b) Chứng minh rằng $A \# B = B \# A$. (c) Chứng minh rằng điểm co giãn của @thm:pfol-scaling-point là $W = X \# S^{-1}$, và $A \# B = (A B)^{1/2}$ khi $A$ và $B$ giao hoán.
:::

::: exercise exr:pfol-predictor {level=2 compute=true}
Dùng chương trình của chương này, hoặc chương trình của riêng bạn, trên bài toán quy hoạch của cuốn sách, bắt đầu từ $x(1)$. (a) Hãy đếm số bước ngắn của @thm:pfol-short-step cho đến khi $t \ge 10^6$. (b) Hãy cài đặt các bước dự báo và bước hiệu chỉnh của @sec:pfol-short-step. Đi theo tiếp tuyến xa đến mức độ giảm Newton ứng với $t$ mới vẫn không lớn hơn $1/2$. Sau đó thực hiện các bước Newton đầy đủ cho đến khi nó không lớn hơn $1/9$. Hãy đếm số vòng và số hệ tuyến tính cho đến khi $t \ge 10^6$.
:::

::: exercise exr:pfol-lean {level=2 lean=true}
Với một quy hoạch tuyến tính ở dạng chuẩn, điểm của đường trung tâm có $A x = b$, $A^{\mathsf{T}} y + s = c$ và $x_i s_i = 1/t$. Hãy chứng minh trong Lean với Mathlib rằng khe bằng $n/t$.
```lean
open Matrix in
theorem pfol_lp_gap {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x s : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ)
    (hx : A *ᵥ x = b) (hs : Aᵀ *ᵥ y + s = c) (hxs : ∀ i, x i * s i = 1 / t) :
    c ⬝ᵥ x - b ⬝ᵥ y = n / t
```
:::

::: exercise exr:pfol-weighted {level=3}
Cho $w_1, \dots, w_n > 0$. Với một quy hoạch tuyến tính ở dạng chuẩn mà cả hai bài toán chấp nhận được ngặt, đường có trọng số gồm các điểm chấp nhận được $x(t), s(t) > 0$ với $x_i(t) s_i(t) = w_i / t$. Giả sử đường này tồn tại và bị chặn với $t \ge 1$. Chứng minh rằng nó hội tụ, và giới hạn $x^*$ của nó là điểm cực đại duy nhất của $\sum_{i \in B} w_i \log x_i$ trên mặt tối ưu, với $B$ như ở @thm:pfol-limit.
:::

::: exercise exr:pfol-not-strict {level=3}
Cực tiểu hóa $a$ trên các $(a, b) \in \mathbb{R}^2$ với $b \ge 0$ và $a \ge b^2$. Ma trận bù là
$$ S(a, b) = \begin{pmatrix} a & b & 0 \\ b & 1 & 0 \\ 0 & 0 & b \end{pmatrix} \succeq 0 , $$
nên đây là bài toán (D) của một cặp quy hoạch nửa xác định với $\nu = 3$.

1. Chứng minh rằng bài toán kia cực đại hóa $-z$ trên các ma trận khối $X$ có các khối $\left( \begin{smallmatrix} 1 & x \\ x & z \end{smallmatrix} \right) \succeq 0$ và $w \ge 0$, trong đó $2x + w = 0$. Chứng minh rằng cả hai bài toán chấp nhận được ngặt.
2. Chứng minh rằng mỗi bài toán chỉ có một nghiệm, và cặp nghiệm này không bù chặt.
3. Hãy tìm đường trung tâm. Chứng minh rằng khe bằng $3/t$, nhưng khoảng cách từ $(a(t), b(t))$ đến nghiệm có cấp $1/\sqrt{t}$.
4. Bỏ điều kiện $b \ge 0$ và hàng của nó. Bây giờ đường hội tụ nhanh đến mức nào?
:::

::: exercise exr:pfol-doubling {level=3}
Lấy $\varphi_m(x) = - m \log x - \log(1 - x)$ trên $[0, 1]$ và $c = 1$, như ở @exr:pfol-description, với $\nu = m + 1$. Chứng minh rằng $\lambda_{(1 + u) t}(x(t)) \to u \sqrt{m}$ khi $t \to \infty$. Từ đó suy ra rằng một phương pháp giữ $\lambda_{t^+}(x(t)) \le 1/4$ với mọi $t$ lớn cần $u \le 1/(4 \sqrt{\nu - 1})$. Vậy chứng minh của @thm:pfol-short-step, vốn đòi hỏi độ giảm Newton không lớn hơn $1/4$ trước một bước Newton của nó, không thể cho một hệ số có cấp lớn hơn $1 + O(1/\sqrt{\nu})$. Vì sao điều này không nói gì về các phương pháp có quy tắc khác?
:::

## Cùng trao đổi

- Khe trên đường trung tâm bằng $\nu/t$ với mọi bài toán có cùng hàm chắn. Phương pháp không bao giờ nhìn thấy những đặc điểm nào của dữ liệu?
- Lý thuyết cho phép một hệ số gần $1 + 1/(9\sqrt{\nu})$ cho $t$, nhưng một phương pháp bước dài có thể nhân $t$ với $10$ rồi thực hiện vài bước Newton. Khi nào đó là một cách dùng công sức tốt hơn?
- Đường của một quy hoạch tuyến tính kết thúc tại tâm giải tích của mặt tối ưu, không phải tại một đỉnh. Khi nào điều này là một lợi thế, và khi nào nó gây phiền toái?
- Các định lý của @sec:pfol-limits dùng các bài toán có những số rất lớn. Bạn có nghĩ rằng các bài toán như vậy xuất hiện trong thực tế không?
