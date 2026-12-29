---
title: "Bài tập"
source: content/C17-convex-analysis/09-conic-duality/exercises.md
source_hash: "4764ae3b"
translator: agent
reviewed_by: ""
---

::: exercise exr:cdfr-dual-sdp {level=1}
Cho $p = \inf \{ 2 X_{12} : X_{11} = 1 , \ X_{22} = 1 , \ X \succeq 0 \}$ trong $\mathbb{S}^2$.

1. Hãy viết $C$, $A_1$, $A_2$ và $b$, và viết quy hoạch đối ngẫu (D).
2. Chứng minh rằng (D) là bài toán cực đại hóa $y_1 + y_2$ với điều kiện $y_1 \le 0$, $y_2 \le 0$ và $y_1 y_2 \ge 1$, và tìm $d$.
3. Chứng minh rằng cả hai phía đều có điểm ngặt, và suy ra $p = d$ bằng @thm:cdfr-conic-duality.
:::

::: exercise exr:cdfr-slackness-check {level=1}
Với cặp của @exr:cdfr-dual-sdp, lấy $X = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$ và $y = (-1, -1)$.

1. Tính $S = C - A^* y$ và kiểm tra $X S = 0$.
2. Dùng @prop:cdfr-slackness để kết luận rằng $X$ và $y$ là tối ưu.
3. Dùng $X S = 0$ để chứng minh rằng $X$ là nghiệm duy nhất của (P).
:::

::: exercise exr:cdfr-four-systems {level=1}
Với mỗi hệ trong $\mathbb{S}^2$, hãy tìm một nghiệm xác định dương, hoặc chứng minh rằng không có nghiệm như vậy. Với một hệ vô nghiệm, hãy đưa ra một nghiệm của (II) trong @thm:cdfr-alternative.

1. $X_{11} = 0$.
2. $X_{11} + X_{22} = 1$ và $X_{12} = 1$.
3. $X_{11} = 1$ và $X_{12} = 1$.
4. $X_{11} - X_{22} = 0$ và $X_{12} = 0$.
:::

::: exercise exr:cdfr-face-psd3 {level=1}
Cho $X$ có các hàng $(1, 1, 0)$, $(1, 1, 0)$ và $(0, 0, 0)$.

1. Tìm không gian con $L$ với $\operatorname{face}(\{ X \}, \mathbb{S}^3_+) = \mathcal{F}_L$, và số chiều của mặt này.
2. Hãy đưa ra một ma trận nửa xác định dương $Z$ với $\mathcal{F}_L = \mathbb{S}^3_+ \cap Z^\perp$.
3. $X + E_{33}$ có nằm trong phần trong tương đối của $\mathcal{F}_L$ không?
:::

::: exercise exr:cdfr-zero-diagonal {level=1}
Lấy hệ $X_{11} + X_{22} = 1$, $X_{33} = 0$, $X \succeq 0$ trong $\mathbb{S}^3$.

1. Tìm $y$ với $z = A^* y \succeq 0$, $z \ne 0$ và $\langle b, y \rangle = 0$, và tìm mặt $\mathbb{S}^3_+ \cap z^\perp$.
2. Chứng minh rằng hệ rút gọn có một điểm ngặt, do đó bậc kỳ dị bằng $1$.
:::

::: exercise exr:cdfr-neither-attained {level=2}
1. Chứng minh rằng $\inf \{ X_{11} : X_{12} = 1 , \ X \succeq 0 \}$ trong $\mathbb{S}^2$ có giá trị $0$ và không có nghiệm, và quy hoạch đối ngẫu của nó có giá trị $0$ và có nghiệm.
2. Kết hợp quy hoạch này với @ex:cdfr-not-attained trên nón $\mathbb{S}^2_+ \times \mathbb{S}^2_+$. Chứng minh rằng cặp mới có $p = d = 0$, và không phía nào có nghiệm.
:::

::: exercise exr:cdfr-opening-a {level=2}
Thay $x_1 + 1$ bằng $x_1 + a$ trong @eq:cdfr-opening, với một số thực $a$, và giữ quy hoạch đó làm (D).

1. Chứng minh rằng $p = a$ với mọi $a$.
2. Chứng minh rằng $d = 0$ khi $a \ge 0$. Vậy khe bằng $a$.
3. Với $a < 0$, chứng minh rằng (D) vô nghiệm yếu.
:::

::: exercise exr:cdfr-lorentz-kinds {level=2}
Cho $K = \mathbb{L}^3$ và $A x = (x_3 - x_1, x_2)$. Với mỗi $b = (s, t) \in \mathbb{R}^2$, hãy xác định trường hợp nào xảy ra: có nghiệm trong $\operatorname{int} K$; có nghiệm, nhưng không có nghiệm nào trong $\operatorname{int} K$; vô nghiệm yếu; vô nghiệm mạnh. Tìm $A(K)$.
:::

::: exercise exr:cdfr-sum-not-closed {level=2}
Cho $K_1 = \mathbb{L}^3$ và $K_2 = \{ s (1, 0, -1) : s \ge 0 \}$.

1. Chứng minh rằng với mỗi $a$, $(a, 1, -a)$ nằm trong bao đóng của $K_1 + K_2$, nhưng không nằm trong $K_1 + K_2$.
2. Hãy viết $K_1 + K_2$ dưới dạng $A(K)$ với $K = \mathbb{L}^3 \times \mathbb{R}_+$, và chứng minh rằng $\ker A \cap K$ không phải là một không gian con.
:::

::: exercise exr:cdfr-polyhedral-nice {level=2}
Cho $K = \{ x \in \mathbb{R}^n : G x \ge 0 \}$, với $g_1, \dots, g_k$ là các hàng của $G$.

1. Chứng minh rằng $K$ là nón đẹp.
2. Giả sử $A x = b$, $x \in K$ có nghiệm, và gọi $J$ là tập các $j$ có $g_j^{\mathsf T} x = 0$ với mọi nghiệm $x$. Chứng minh rằng một bước của phép rút gọn mặt cho mặt $F_J = \{ x \in K : g_j^{\mathsf T} x = 0 \text{ với } j \in J \}$, và $F_J$ là mặt tối thiểu của tập chấp nhận được. Vậy bậc kỳ dị nhiều nhất là $1$.
:::

::: exercise exr:cdfr-correlation {level=2}
Lấy hệ $X_{11} = X_{22} = X_{33} = 1$, $X_{12} = 1$, $X \succeq 0$ trong $\mathbb{S}^3$.

1. Tìm $y$ với $A^* y = (e_1 - e_2)(e_1 - e_2)^{\mathsf T}$ và $\langle b, y \rangle = 0$.
2. Hãy viết hệ rút gọn trên mặt đó, và chứng minh rằng nó có một điểm ngặt.
3. Mô tả mọi nghiệm.
:::

::: exercise exr:cdfr-compute {level=2 compute=true}
Với $n \ge 2$, hệ xích trong $\mathbb{S}^n$ có các ràng buộc $X_{11} = 0$ và $X_{k+1, k+1} - 2 X_{k n} = 0$ với $k = 1, \dots, n - 2$. Với $n = 2$, đó là ràng buộc duy nhất $X_{11} = 0$, và với $n = 3$, đó là @ex:cdfr-two-steps sau khi đổi chỗ hai chỉ số $2$ và $3$.

1. Chạy `Reduce` của `examples/C17/facial` trên hệ xích với $n = 5$. Ghi lại mỗi $y_i$, mỗi $z_i$ và mặt cuối cùng.
2. Kiểm tra bằng tay hai chứng chỉ đầu tiên: $z_i = A^* y_i$, $\langle b, y_i \rangle = 0$, và $z_i$ nửa xác định dương trên $F_{i-1}$.
3. Chứng minh rằng tập nghiệm là $\{ t E_{55} : t \ge 0 \}$.
:::

::: exercise exr:cdfr-birkhoff {level=2}
Với một ma trận hoán vị $P$ cỡ $n \times n$, đặt $x = \operatorname{vec} P \in \mathbb{R}^{n^2}$ và $Y_P = (1, x)(1, x)^{\mathsf T} \in \mathbb{S}^{1 + n^2}$. Gọi $T x = e$ là $2n$ tổng hàng và tổng cột, với $e = (1, \dots, 1)$, và gọi $W$ là ma trận có các cột $(-1, t_i)$, trong đó $t_i^{\mathsf T}$ là các hàng của $T$.

1. Chứng minh rằng miền giá trị của mỗi $Y_P$ nằm trong $L = \ker W^{\mathsf T}$, và $\dim L = (n - 1)^2 + 1$.
2. Chứng minh rằng các vectơ $(1, \operatorname{vec} P)$ sinh ra $L$. Dùng định lý Birkhoff-von Neumann: mỗi ma trận ngẫu nhiên kép là một tổ hợp lồi của các ma trận hoán vị.
3. Kết luận rằng $\mathcal{F}_L$ là mặt tối thiểu của $\mathbb{S}^{1 + n^2}_+$ chứa mọi $Y_P$, và $W W^{\mathsf T}$ làm lộ mặt này.
:::

::: exercise exr:cdfr-lorentz-degree {level=3}
Cho $K = \mathbb{L}^{n+1}$ và giả sử $A x = b$, $x \in K$ có nghiệm. Chứng minh rằng bậc kỳ dị của hệ nhiều nhất là $1$. Dùng @ex:cdfr-lorentz-faces, và xét riêng trường hợp $0$ là nghiệm duy nhất.
:::

::: exercise exr:cdfr-roshchina {level=3 source=roshchina2014}
Roshchina chứng minh rằng mỗi nón lồi đóng có mọi mặt lộ trong $\mathbb{R}^3$ đều là nón đẹp, và bà xây dựng một nón có mọi mặt lộ trong $\mathbb{R}^4$ nhưng không đẹp [@roshchina2014, Theorems 1 and 2]. Với $0 \le t \le \pi/4$, đặt
$$ \begin{aligned} \gamma_1(t) &= (0, -\sin t, \cos t - 1) , & \gamma_2(t) &= (0, \cos t - 1, -\sin t) , \\ \gamma_3(t) &= (-\sin t, 1 - \cos t, 0) , & \gamma_4(t) &= (\cos t - 1, \sin t, 0) . \end{aligned} $$
Gọi $C$ là bao lồi của bốn cung, $c = (\frac12, 0, \frac12)$ và $K = \operatorname{cone}(\{ 1 \} \times (2 C + c)) \subseteq \mathbb{R}^4$. Lấy từ bài báo các sự kiện sau: $K$ đóng và có mọi mặt lộ, $F = \operatorname{cone}(\{ 1 \} \times (2 \operatorname{conv}(\gamma_3 \cup \gamma_4) + c))$ là một mặt của $K$, và $F^\perp$ được sinh bởi $u = (1, 0, 0, -2)$.

1. Kiểm tra rằng $u \perp F$.
2. Chứng minh rằng $\operatorname{cl}(K^* + F^\perp) = F^*$, và $w = (1, 0, 1, -2)$ nằm trong $F^*$.
3. Chứng minh rằng $w \notin K^* + F^\perp$. Vậy $K$ không phải là nón đẹp.
:::

::: exercise exr:cdfr-chain {level=3}
Chứng minh rằng hệ xích của @exr:cdfr-compute có bậc kỳ dị $n - 1$. Vậy chặn $n - 1$ của @sec:cdfr-reduction đạt được với mọi $n \ge 2$.
:::

::: exercise exr:cdfr-sturm-chain {level=3}
Cho $d \ge 1$ và $n = d + 1$, và lấy hệ xích của @exr:cdfr-compute. Tìm các ma trận xác định dương $X_\varepsilon$ với $\operatorname{dist}(X_\varepsilon, V) \le \varepsilon$ và $\operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge c_d \, \varepsilon^{2^{-d}}$ với một $c_d > 0$. Vậy không thể tăng số mũ của @thm:cdfr-sturm với bất kỳ $d$ nào.
:::

::: exercise exr:cdfr-chordal {level=4 source=drusvyatskiywolkowicz2017}
Một đồ thị trên $\{ 1, \dots, n \}$ là đồ thị dây cung nếu mỗi chu trình có từ bốn đỉnh trở lên đều có một cạnh nối hai đỉnh không kề nhau trên chu trình. Một ma trận bộ phận cho biết đường chéo và các phần tử trên các cạnh. Nó là nửa xác định dương bộ phận nếu mỗi ma trận con chính được cho đầy đủ đều nửa xác định dương. Hãy chứng minh định lý của Grone, Johnson, Sá và Wolkowicz [@drusvyatskiywolkowicz2017, Theorem 5.1.1]: mọi ma trận nửa xác định dương bộ phận trên một đồ thị $G$ đều có một ma trận hoàn thiện nửa xác định dương khi và chỉ khi $G$ là đồ thị dây cung.
:::

::: exercise exr:cdfr-lean-duality {level=2 lean=true}
Lấy $E = \mathbb{R}^n$ với tích vô hướng, một tập $K$, và một điểm đối ngẫu $y$ với $\langle c - A^{\mathsf T} y, z \rangle \ge 0$ với mọi $z \in K$. Hãy chứng minh đẳng thức khe, đối ngẫu yếu, và điều kiện bù $\langle c - A^{\mathsf T} y, x \rangle = 0$ khi hai giá trị bằng nhau. Với $\mathbb{S}^n$, hãy viết mỗi ma trận thành một vectơ gồm $n^2$ phần tử của nó.

```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem cdfr_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  sorry

theorem cdfr_weak_duality (K : Set (n → ℝ)) (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ)
    (y : m → ℝ) (hx : A *ᵥ x = b) (hxK : x ∈ K) (hy : ∀ z ∈ K, 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ z) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry

theorem cdfr_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (heq : c ⬝ᵥ x = b ⬝ᵥ y) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Các quy hoạch tuyến tính có điểm chấp nhận được ở cả hai phía có giá trị bằng nhau. Tính chất nào của các nón đa diện cho điều này, và tính chất nào của $\mathbb{S}^n_+$ không còn đúng?
- Một bộ giải làm việc với số dấu phẩy động. Nó báo cáo gì cho ví dụ mở đầu, và người dùng có thể tin vào điều gì trong kết quả của nó?
- Phép rút gọn mặt cần các số $0$ chính xác, còn dữ liệu trong thực tế có sai số làm tròn. Bậc kỳ dị là một tính chất của bài toán hay của các con số của nó?
- Đối ngẫu Ramana cho một chứng chỉ vô nghiệm trên các số thực, nhưng các phần tử của nó có thể rất lớn. Đó có phải là một chứng chỉ mà một người có thể kiểm tra không?
