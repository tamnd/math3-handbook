---
title: "Lời giải"
source: content/C17-convex-analysis/12-path-following/solutions.md
source_hash: "532995f5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pfol-opening
(a) Bài toán đối ngẫu đòi hỏi $y_1 + y_2 + y_3 \ge 3$, $y_1 + 3 y_2 \ge 2$ và $y \ge 0$. Với $p = (2, 0, 1)$, các tổng là $3$ và $2$, và giá trị là $4 \cdot 2 + 6 \cdot 0 + 3 \cdot 1 = 11$. (b) Các phần bù là $s = (0.8835, 1.3701, 0.6402, 2.3598, 0.7567)$, nên $(y_1, y_2, y_3) = (1.1319, 0.7299, 1.5620)$. Giá trị là $13.5927$, khớp với $8.5928 + 5$ đến các chữ số của $x(1)$. (c) $k \ge \log(5 \cdot 10^6) / \log 1.0592 = 15.4249 / 0.05749 \approx 268.3$, nên $k = 269$.
:::

::: answer chk:pfol-path
(a) Đường là nghiệm của $t - 1/x + 1/(1 - x) = 0$, tức là $t x^2 - (t + 2) x + 1 = 0$. Nghiệm trong $(0, 1)$ là $x(t) = (t + 2 - \sqrt{t^2 + 4})/(2t)$. Vì $t - 2 \le \sqrt{t^2 + 4}$, ta được $t + 2 - \sqrt{t^2 + 4} \le 4$ và $x(t) \le 2/t$. (b) Biểu thức trong ngoặc là $100 + (1/9 + 10)/8 = 101.264$, nên hệ số là $1.0126$. (c) Nửa mặt phẳng không bị chặn. Nó chứa đường thẳng $x + \tau (0, 1)$, và $\varphi$ là hằng trên đường thẳng này, nên $\langle \varphi''(x) h, h \rangle = 0$ với $h = (0, 1)$.
:::

::: answer chk:pfol-short-step
(a) $1 + (5/36)/(1/9 + 10) = 1.013736$. (b) $\beta + \gamma = 4/36 + 5/36 = 1/4$, và $((1/4)/(3/4))^2 = 1/9 = \beta$. (c) @thm:scbr-newton cần độ giảm Newton nhỏ hơn $1$. Với $\beta + \gamma \ge 1$, bước Newton đầy đủ có thể rời khỏi $Q$, và cận $(\lambda/(1 - \lambda))^2$ không nói gì.
:::

::: answer chk:pfol-milestone
(a) $9 \sqrt5 = 20.125$, $\log(2700/0.149) = 9.805$ và $\log(4 \cdot 10^8) = 19.807$. Cận là $3 + 20.125 \cdot 29.612 \approx 598.9$, nên không quá $598$ bước Newton. (b) Mọi $s > 0$ đều hợp lệ, nên $\pi = 0$. (c) Khi $t \to 0$, $\lambda_t(y_0)$ tiến tới $\lVert \varphi'(y_0) \rVert_{y_0}^*$. Số này bằng $0$ chỉ khi $y_0 = x_F$, và nói chung nó không nhỏ hơn $1/9$, nên không có $t$ nhỏ nào làm cho $y_0$ thành một điểm khởi đầu. Đường phụ đi qua đúng $y_0$, tại $\tau = 1$.
:::

::: answer chk:pfol-primal-dual
(a) $- \varphi'(x) = (1/x_1, \dots, 1/x_n)$, một vectơ dương, nên nó nằm trong $\operatorname{int} \mathbb{R}^n_+ = \operatorname{int} K^*$. (b) $x(1) = (\sqrt5 - 1)/2 \approx 0.618$, và khe bằng $2/1 = 2$. (c) Phần (a) cho các tập chỉ số khác không lớn nhất của $x^*$ và của $s^*$ một cách riêng rẽ. Chứng minh của (b) cần $s^*_i > 0$ với mọi $i \notin B$. Điều này đúng khi có một cặp tối ưu bù chặt, và định lý Goldman và Tucker cho một cặp như vậy.
:::

::: answer chk:pfol-scaling
(a) $w = (\sqrt{1/4}, \sqrt{4/1}) = (1/2, 2)$. (b) Vết bằng $3 > 0$ và định thức bằng $1 > 0$. (c) Tính trực giao được dùng ở hai chỗ: cho $\lVert \Delta \tilde X \rVert_F^2 + \lVert \Delta \tilde S \rVert_F^2 = \lVert D \rVert_F^2$, và cho $\operatorname{tr}(\Delta \tilde X \Delta \tilde S) = 0$, đẳng thức cho $\mu^+ = \sigma \mu$.
:::

::: answer chk:pfol-linear
(a) Các giá trị tại $(0, 0)$, $(3, 0)$, $(3, 1)$ và $(0, 2)$ là $0$, $9$, $11$ và $4$. Hai giá trị khác nhau chênh lệch nhau ít nhất $2$, nên một khe nhỏ hơn $2$ là đủ. (b) Tập các $\tau \ge 0$ với $x + \tau d \in P$ chứa $0$, và nó đóng và bị chặn, vì $P$ đóng và bị chặn và $d \ne 0$. (c) $\sqrt{m} L = 10^8$ và $n^2 L = 10^{12}$. Đây là các số bước, sai khác hằng số, và các bước của hai phương pháp có chi phí khác nhau.
:::

::: answer chk:pfol-limits
(a) $(0, 1, 1, \frac32)$ tại $\lambda = 0$, $(1, 1, 2, \frac32)$ tại $\lambda = 1$ và $(2, 1, 2, \frac52)$ tại $\lambda = 3$. (b) $20$ biến và $31$ ràng buộc, và ít nhất $2^9 = 512$ lần lặp. (c) Một bước từ $\mu$ đến $q \mu$ làm thay đổi $\lambda = \log_\rho \mu$ một lượng $\log_\rho q = \log q / \log \rho$, lượng này tiến tới $0$ khi $\rho \to \infty$.
:::

## Bài tập

::: solution exr:pfol-steps
(a) $9 \sqrt{\nu} \log 10^6 = 90 \cdot 13.8155 = 1243.4$, nên cần $1244$ bước. (b) Hệ số là $1.013736$, và $\log 10^6 / \log 1.013736 = 1012.7$, nên cần $1013$ bước. Cận của định lý lớn hơn khoảng $23\%$. (c) Biểu thức trong ngoặc là $100 + (1 + 90)/72 = 101.264$, và nó cho $0.0101$. Cận đơn giản hơn là $41 \cdot 100 / (36 \cdot 10^4) = 0.0114$.
:::

::: solution exr:pfol-purify
Tại $x = (2.9433, 0.9392)$ không có hàng nào chặt, và $c^{\mathsf{T}} d = -3 \le 0$. Dọc theo $d = (1, 0)$, các hàng $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$ và $x_1 \le 3$ cho phép $\tau \le 0.1175$, $0.2391$ và $0.0567$. Vậy $\tau = 0.0567$, và điểm mới là $(3, 0.9392)$, với hàng $x_1 \le 3$ chặt. Bây giờ $d$ phải thỏa mãn $d_1 = 0$, và $d = (0, 1)$ có $c^{\mathsf{T}} d = -2 \le 0$. Các hàng $x_1 + x_2 \le 4$ và $x_1 + 3 x_2 \le 6$ đều cho phép $\tau \le 0.0608$, nên điểm tiếp theo là $(3, 1)$. Ba hàng chặt tại đó, với hạng $2$, nên nó là một đỉnh. Giá trị $-11$ của nó là giá trị nhỏ nhất.
:::

::: solution exr:pfol-orthant-scaling
Ở đây $\varphi''(w) = \operatorname{Diag}(1/w_i^2)$, nên $\varphi''(w) x = s$ nghĩa là $x_i / w_i^2 = s_i$ với mỗi $i$. Nghiệm dương duy nhất là $w_i = \sqrt{x_i / s_i}$. Khi đó $x_i / w_i = x_i \sqrt{s_i / x_i} = \sqrt{x_i s_i}$ và $w_i s_i = s_i \sqrt{x_i / s_i} = \sqrt{x_i s_i}$.
:::

::: solution exr:pfol-description
Đường là nghiệm của $t - k/x + 1/(1 - x) = 0$, tức là $t x^2 - (t + k + 1) x + k = 0$. Tam thức bậc hai bằng $k > 0$ tại $0$ và bằng $-1$ tại $1$, nên
$$ x(t) = \frac{t + k + 1 - \sqrt{(t + k + 1)^2 - 4 t k}}{2 t} $$
là nghiệm của nó trong $(0, 1)$. Với $t = 0$, điều kiện cho tâm giải tích $k/(k + 1)$. Nhân điều kiện với $x$: $t x(t) = k - x(t)/(1 - x(t))$. Theo @eq:pfol-path-gap, $x(t) \le (k + 1)/t \to 0$, nên $t x(t) \to k$. Khe trên đường xấp xỉ $k/t$, và tâm dịch về đầu xa của đoạn khi $k$ tăng. Tập $Q$ là như nhau với mọi $k$, nhưng đường và số bước ngắn phụ thuộc vào các hàng mô tả $Q$. Các hàng lặp lại hoặc thừa làm tốn thêm bước.
:::

::: solution exr:pfol-length
Theo @sec:pfol-path, $x'(t) = - \varphi''(x(t))^{-1} c$, nên $\lVert x'(t) \rVert_{x(t)} = \lVert c \rVert_{x(t)}^*$. Theo @eq:pfol-centrality, $t c = - \varphi'(x(t))$, và bất đẳng thức của hàm chắn cho $\lVert c \rVert_{x(t)}^* \le \sqrt{\nu}/t$. Tích phân của $\sqrt{\nu}/t$ từ $t_0$ đến $t_1$ là $\sqrt{\nu} \log(t_1 / t_0)$. Một phương pháp ở gần đường di chuyển không quá một hằng số ở mỗi bước, và các chuẩn địa phương thay đổi ít bên trong một ellipsoid Dikin. Vậy phương pháp cần khoảng $\sqrt{\nu} \log(t_1/t_0)$ bước, sai khác một hằng số, và điều này ứng với hệ số $e^{O(1/\sqrt{\nu})} = 1 + O(1/\sqrt{\nu})$ cho $t$ ở mỗi bước.
:::

::: solution exr:pfol-lorentz
Đặt $q = x_0^2 - \lvert \bar x \rvert^2 > 0$. Khi đó $\varphi'(x) = - (2 x_0, - 2 \bar x)/q$, nên $- \varphi'(x) = (2/q)(x_0, - \bar x)$. Vì $x_0 > \lvert \bar x \rvert = \lvert - \bar x \rvert$, điểm này nằm trong $\operatorname{int} L$. Ngoài ra $\langle - \varphi'(x), x \rangle = (2/q)(x_0^2 - \lvert \bar x \rvert^2) = 2$. Vậy $\nu = 2$, và theo @thm:pfol-conic-path khe trên đường bằng $2/t$, với mọi $k$.
:::

::: solution exr:pfol-correlation
Ở dạng (P), $C = I - J$ và $S = C - \operatorname{Diag}(y)$. Ma trận $X = (1 - x) I + x J$ có giá trị riêng $1 + (n - 1) x$ trên $\mathbf{1}$ và $1 - x$ trên $\mathbf{1}^\perp$, và $S = (1 - y) I - J$ có $1 - y - n$ và $1 - y$. Điều kiện $t S = X^{-1}$ nói rằng $t (1 - y) = 1/(1 - x)$ và $t (1 - y - n) = 1/(1 + (n - 1) x)$. Trừ hai đẳng thức:
$$ t n = \frac{1}{1 - x} - \frac{1}{1 + (n - 1) x} = \frac{n x}{(1 - x)(1 + (n - 1) x)} . $$
Hàm $x \mapsto x / ((1 - x)(1 + (n - 1) x))$ tăng từ $0$ đến $\infty$ trên $(0, 1)$, vì nghịch đảo $1/x + (n - 2) - (n - 1) x$ của nó giảm. Vậy mỗi $t > 0$ cho một $x \in (0, 1)$, và do tính duy nhất, đây là đường trung tâm. Khi $t \to \infty$, $x \to 1$ và $X^* = J$. Các giá trị riêng của $S$ là $(1 - x)/x \to 0$ trên $\mathbf{1}$ và $(1 + (n - 1) x)/x \to n$ trên $\mathbf{1}^\perp$, nên $S^* = n I - J$. Khi đó $X^* S^* = n J - n J = 0$ và $X^* + S^* = n I$ xác định dương.
:::

::: solution exr:pfol-embedding
1. $x^{\mathsf{T}} s = x^{\mathsf{T}} (c \tau - A^{\mathsf{T}} y) = \tau c^{\mathsf{T}} x - (A x)^{\mathsf{T}} y = \tau (c^{\mathsf{T}} x - b^{\mathsf{T}} y) = - \tau \kappa$.
2. Theo phần 1, $\kappa = 0$. Hai hàng đầu chia cho $\tau$ nói rằng $x/\tau$ và $(y/\tau, s/\tau)$ chấp nhận được, và hàng thứ ba nói rằng các giá trị của chúng bằng nhau. Theo đối ngẫu yếu, cả hai đều tối ưu.
3. Theo phần 1, $\tau = 0$, nên $A x = 0$, $A^{\mathsf{T}} y = - s \le 0$ và $c^{\mathsf{T}} x - b^{\mathsf{T}} y = - \kappa < 0$. Nếu $b^{\mathsf{T}} y > 0$ và $\bar x$ chấp nhận được với (P) thì $b^{\mathsf{T}} y = \bar x^{\mathsf{T}} A^{\mathsf{T}} y \le 0$, mâu thuẫn. Nếu $c^{\mathsf{T}} x < 0$ và $(\bar y, \bar s)$ chấp nhận được với (D) thì $c^{\mathsf{T}} x = \bar y^{\mathsf{T}} A x + \bar s^{\mathsf{T}} x = \bar s^{\mathsf{T}} x \ge 0$, mâu thuẫn.
4. Với $b = 1$: $x = \tau$, $s = \tau - y \ge 0$ và $\kappa = y - \tau \ge 0$, nên các nghiệm là $\tau (1, 1, 1, 0, 0)$ với $\tau \ge 0$. Với $\tau = 1$ chúng cho $x = 1$ và $y = 1$, các nghiệm của (P) và (D). Với $b = -1$: $x = - \tau$ buộc $x = \tau = 0$, và khi đó $s = \kappa = - y$. Các nghiệm là $(y, 0, 0, - y, - y)$ với $y \le 0$. Với $y = -1$ ta có $\kappa = 1$, và $b^{\mathsf{T}} y = 1 > 0$ cùng với $A^{\mathsf{T}} y = -1 \le 0$ chứng minh rằng hệ $x = -1$, $x \ge 0$ vô nghiệm.
:::

::: solution exr:pfol-geometric-mean
(a) Đặt $M = A^{-1/2} B A^{-1/2}$. Khi đó $Z A^{-1} Z = A^{1/2} M^{1/2} M^{1/2} A^{1/2} = B$, và $Z$ xác định dương vì nó tương đẳng với $M^{1/2}$. Tính duy nhất là @thm:pfol-scaling-point với $S = A^{-1}$ và $X = B$. (b) $Z' = B \# A$ thỏa mãn $Z' B^{-1} Z' = A$. Nghịch đảo hai vế: $Z'^{-1} B Z'^{-1} = A^{-1}$, tức là $Z' A^{-1} Z' = B$. Theo (a), $Z' = A \# B$. (c) $W S W = X$ nói rằng $W (S^{-1})^{-1} W = X$, nên $W = S^{-1} \# X = X \# S^{-1}$ theo (a) và (b). Nếu $A$ và $B$ giao hoán thì $Z = (A B)^{1/2}$ xác định dương và giao hoán với $A$, và $Z A^{-1} Z = Z^2 A^{-1} = B$.
:::

::: solution exr:pfol-predictor
(a) Hệ số là $1.0591727$, và $\log 10^6 / \log 1.0591727 = 240.3$, nên cần $241$ bước ngắn, mỗi bước một hệ tuyến tính. (b) Chương trình của chương này cần $32$ vòng. Mỗi bước dự báo nhân $t$ với một hệ số giảm từ $1.63$ ở vòng đầu xuống $1.54$, và mỗi vòng có đúng hai bước hiệu chỉnh. Vậy $32$ tiếp tuyến và $64$ bước Newton tạo thành $96$ hệ tuyến tính, chưa kể các hệ của phép chia đôi dùng để tìm mỗi $t$ mới, và khe cuối cùng là $2.5 \cdot 10^{-6}$. Những cách chọn khác cho phép chia đôi hoặc cho quy tắc dừng cho các số đếm hơi khác.
:::

::: solution exr:pfol-lean
Thay $b$ và $c$ bằng định nghĩa của chúng. Khi đó $(A^{\mathsf{T}} y)^{\mathsf{T}} x = (A x)^{\mathsf{T}} y$ triệt tiêu, và $s^{\mathsf{T}} x = \sum_i 1/t = n/t$.
```lean
open Matrix in
theorem pfol_lp_gap {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x s : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ)
    (hx : A *ᵥ x = b) (hs : Aᵀ *ᵥ y + s = c) (hxs : ∀ i, x i * s i = 1 / t) :
    c ⬝ᵥ x - b ⬝ᵥ y = n / t := by
  subst hx hs
  have h1 : (Aᵀ *ᵥ y) ⬝ᵥ x = (A *ᵥ x) ⬝ᵥ y := by
    rw [mulVec_transpose, dotProduct_comm (A *ᵥ x), dotProduct_mulVec]
  have h2 : s ⬝ᵥ x = n / t := by
    simp only [dotProduct, mul_comm (s _), hxs, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    ring
  rw [add_dotProduct, h1, h2]
  ring
```
:::

::: solution exr:pfol-weighted
Đặt $w = \sum_i w_i$. Với $x'$ và $s'$ chấp nhận được, lập luận của @eq:pfol-orthogonal cho $\langle x', s(t) \rangle + \langle x(t), s' \rangle = w/t + \langle x', s' \rangle$. Lấy $x'$ và $s'$ tối ưu, nên $\langle x', s' \rangle = 0$, và nhân với $t$. Vì $t s_i(t) = w_i / x_i(t)$,
$$ \sum_i \frac{w_i x'_i}{x_i(t)} + \sum_i \frac{w_i s'_i}{s_i(t)} = w . $$
Cả hai tổng đều không âm, nên $x'_i \le (w / w_i) x_i(t)$ và $s'_i \le (w / w_i) s_i(t)$. Cho $(x^*, s^*)$ là một điểm giới hạn dọc theo $t_k \to \infty$. Như ở @thm:pfol-limit, nó là một cặp tối ưu, và $x^*_i \ge (w_i / w) x'_i$, $s^*_i \ge (w_i / w) s'_i$. Theo định lý Goldman và Tucker (@thm:lpcx-goldman-tucker), có một cặp tối ưu bù chặt, nên $x^*_i > 0$ khi và chỉ khi $i \in B$ và $s^*_i > 0$ khi và chỉ khi $i \notin B$. Bây giờ lấy $s' = s^*$ và cho $t = t_k \to \infty$. Tổng thứ hai tiến tới $\sum_{i \notin B} w_i$, nên $\sum_{i \in B} w_i x'_i / x^*_i = \sum_{i \in B} w_i$. Bất đẳng thức giữa các trung bình có trọng số cho $\prod_{i \in B} (x'_i / x^*_i)^{w_i} \le 1$, với dấu bằng chỉ khi $x'_i = x^*_i$ với mọi $i \in B$. Vậy $x^*$ là điểm cực đại duy nhất của $\sum_{i \in B} w_i \log x_i$ trên mặt tối ưu. Mọi điểm giới hạn có cùng $x^*$, và cùng lập luận áp dụng được cho $s^*$. Một đường cong bị chặn chỉ có một điểm giới hạn thì hội tụ.
:::

::: solution exr:pfol-not-strict
1. Với $X \succeq 0$ có khối đầu $\left( \begin{smallmatrix} p & x \\ x & z \end{smallmatrix} \right)$ và phần tử cuối $w$, ta có $\langle X, S(a, b) \rangle = p a + 2 x b + z + w b$. Nếu $p = 1$ và $2x + w = 0$, biểu thức này là $a + z$, nên $a \ge -z$ với mọi điểm chấp nhận được, và $a + z$ là khe. Với mọi cách chọn khác của $p$ hoặc $2x + w$, biểu thức $a - \langle X, S(a, b) \rangle$ không là hằng theo $(a, b)$, nên $X$ không chấp nhận được với bài toán kia. Các phần tử của $X$ mà $S$ không dùng có thể bằng $0$. Các điểm chấp nhận được ngặt là $(a, b) = (2, 1)$ và $(x, z, w) = (-\frac12, 1, 1)$.
2. Từ $a \ge b^2 \ge 0$, giá trị nhỏ nhất là $0$, chỉ đạt tại $(0, 0)$. Từ $z \ge x^2 \ge 0$, giá trị lớn nhất của $-z$ là $0$, chỉ đạt tại $x = z = w = 0$. Vậy $S^* = \operatorname{Diag}(0, 1, 0)$ và $X^* = \operatorname{Diag}(1, 0, 0)$. Tổng của chúng có hạng $2 < 3$.
3. Đường cực tiểu hóa $t a - \log(a - b^2) - \log b$. Đạo hàm theo $a$ cho $a - b^2 = 1/t$, và đạo hàm theo $b$ cho $2 b/(a - b^2) = 1/b$, nên $2 b^2 = 1/t$. Do đó $b(t) = 1/\sqrt{2t}$ và $a(t) = 3/(2t)$. Từ $X = S^{-1}/t$ ta được $x = - b$, $z = a = 3/(2t)$ và $w = 1/(t b) = \sqrt{2/t}$, và $2x + w = 0$ đúng. Khe là $a + z = 3/t$. Khoảng cách từ $(a(t), b(t))$ đến $(0, 0)$ là $1/\sqrt{2t}$, sai khác một số hạng cấp nhỏ hơn. Khoảng cách này lớn hơn khe rất nhiều.
4. Bây giờ đường cực tiểu hóa $t a - \log(a - b^2)$, nên $b = 0$ và $a = 1/t$. Khoảng cách là $1/t$. Các nghiệm là $\operatorname{Diag}(0, 1)$ và $\operatorname{Diag}(1, 0)$, một cặp bù chặt.
:::

::: solution exr:pfol-doubling
Tại $x = x(t)$ ta có $\varphi_m'(x) = - m/x + 1/(1 - x) = - t$, nên $(1 + u) t + \varphi_m'(x) = u t$ và
$$ \lambda_{(1 + u) t}(x) = \frac{u t}{\sqrt{m/x^2 + 1/(1 - x)^2}} = \frac{u \, t x}{\sqrt{m + x^2/(1 - x)^2}} . $$
Như ở @exr:pfol-description, $x(t) \to 0$ và $t x(t) = m - x/(1 - x) \to m$. Vậy độ giảm Newton tiến tới $u m / \sqrt{m} = u \sqrt{m}$. Nếu nó không lớn hơn $1/4$ với mọi $t$ lớn thì $u \sqrt{m} \le 1/4$, tức là $u \le 1/(4 \sqrt{\nu - 1})$. Một phương pháp có thể cho phép một độ giảm Newton lớn hơn và thực hiện vài bước Newton cho mỗi $t$, như các bước dự báo và bước hiệu chỉnh của @sec:pfol-short-step. Phép tính này không chặn tổng số bước của một phương pháp như vậy.
:::
