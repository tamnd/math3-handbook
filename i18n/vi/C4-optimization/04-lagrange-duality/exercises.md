---
title: "Bài tập"
source: content/C4-optimization/04-lagrange-duality/exercises.md
source_hash: "c8c8c733"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldual-one-constraint {level=1}
Tính hàm đối ngẫu của "cực tiểu hóa $x$ với ràng buộc $x^2 \le 1$". Giải bài toán đối ngẫu, và kiểm tra rằng $d^* = p^*$.
:::

::: exercise exr:ldual-weak-disc {level=1}
Tính hàm đối ngẫu của "cực tiểu hóa $x + y$ với ràng buộc $x^2 + y^2 \le 2$", và tìm $\lambda^*$ tối ưu đối ngẫu. Dùng điểm $(-1, -1)$ để chứng tỏ không có khe.
:::

::: exercise exr:ldual-lp-inequality {level=1}
Chứng minh rằng bài toán đối ngẫu của "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax \le b$" là "cực đại hóa $-\langle b, \lambda \rangle$ với ràng buộc $A^{\mathsf T} \lambda + c = 0$ và $\lambda \ge 0$". Viết bài toán đối ngẫu này dưới dạng một bài toán cực tiểu hóa, và chứng minh rằng bài toán đối ngẫu của nó là bài toán ban đầu.
:::

::: exercise exr:ldual-least-norm {level=2}
Cho các hàng của $A$ độc lập tuyến tính. Cực đại hóa hàm đối ngẫu @eq:ldual-least-norm của "cực tiểu hóa $\lVert x \rVert^2$ với ràng buộc $Ax = b$". Chứng minh rằng $\nu^* = -2 (A A^{\mathsf T})^{-1} b$, suy ra lại $x^* = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$, và kiểm tra rằng $d^* = \lVert x^* \rVert^2$.
:::

::: exercise exr:ldual-partition-ones {level=2}
Cho $W = J - I$, trong đó $J$ là ma trận toàn số một. Chứng minh rằng $\langle x, Wx \rangle = (\sum_i x_i)^2 - n$ với $x \in \{ -1, 1 \}^n$. Tìm $p^*$, cận trị riêng của @prop:ldual-partition-bound và $d^*$ với $n = 3$ và với $n = 4$. Với những $n$ nào thì có khe?
:::

::: exercise exr:ldual-game {level=2}
Ma trận thanh toán của một trò chơi có các hàng $(3, -1)$ và $(-2, 1)$. Chứng minh rằng nó không có điểm yên ngựa với các chiến lược thuần. Tìm các chiến lược hỗn hợp tối ưu của cả hai người chơi và giá trị của trò chơi.
:::

::: exercise exr:ldual-five-points {level=2}
Các điểm $(0, 0)$, $(1, 0)$, $(0, 1)$ có nhãn $-1$, và $(2, 2)$, $(3, 3)$ có nhãn $+1$. Đoán các vectơ hỗ trợ, giải bài toán đối ngẫu @eq:ldual-svm-dual với các nhân tử còn lại bằng $0$, và tìm $w^*$, $\beta^*$ và độ rộng của dải. Kiểm tra rằng cả năm ràng buộc đều đúng.
:::

::: exercise exr:ldual-die {level=2}
1. Viết hàm Lagrange của @eq:ldual-max-entropy dưới dạng bài toán cực tiểu hóa $-H$, với nhân tử $-\theta$ cho các trung bình và $\nu$ cho $\sum_k p_k = 1$. Chứng minh rằng infimum của nó trên $p > 0$ là $\langle \theta, m \rangle - e^{-1-\nu} Z(\theta) - \nu$, và giá trị lớn nhất theo $\nu$ là $\langle \theta, m \rangle - \log Z(\theta)$.
2. Chứng minh rằng con xúc xắc có trung bình $3.5$ và entropy lớn nhất là con xúc xắc đều.
3. Chứng minh rằng với trung bình $4.5$, lời giải là $p_k = r^k / \sum_l r^l$, trong đó $r > 1$ là nghiệm của $\sum_{k=1}^6 (k - 4.5) r^k = 0$. Tìm $r$ bằng phương pháp chia đôi.
:::

::: exercise exr:ldual-diet-range {level=2}
Trong bài toán khẩu phần của @sec:ldual-sensitivity, cho nhu cầu $N_1$ bằng $4 + \varepsilon$ với $\varepsilon \ge 0$. Chứng minh rằng chi phí nhỏ nhất là $7 + \varepsilon$ với $\varepsilon \le \frac12$ và $(34 + 7\varepsilon)/5$ với $\frac12 \le \varepsilon \le 8$. Tìm nghiệm đối ngẫu trong mỗi khoảng, và chi phí với $\varepsilon \ge 8$. Chi phí có phải là một hàm lồi của $\varepsilon$ không?
:::

::: exercise exr:ldual-lasso-scalar {level=2}
Giải "cực tiểu hóa $\frac12 (x - b)^2 + \tau \lvert x \rvert$" với một số $b$ và $\tau > 0$, và giải bài toán đối ngẫu @eq:ldual-lasso-dual của nó với $A = 1$. Kiểm tra rằng $y^* = b - x^*$ và rằng $x^* = 0$ khi và chỉ khi $\lvert b \rvert \le \tau$.
:::

::: exercise exr:ldual-svm-compute {level=2 compute=true}
Chạy `SVM` trên $18$ điểm của @fig:ldual-svm với $C = +\infty$. Kiểm tra rằng $w^* = (120, 50)/91$ và $\beta^* = -449/91$, và rằng ba vectơ hỗ trợ thỏa mãn các ràng buộc của chúng với dấu bằng. Sau đó bỏ đi một điểm không phải là vectơ hỗ trợ, và kiểm tra rằng lời giải không đổi.
:::

::: exercise exr:ldual-partition-compute {level=2 compute=true}
Với $n = 12$ và $W_{ij} = (ij \bmod 7) - 3$ với $i \ne j$, $W_{ii} = 0$, tìm $p^* = -142$ bằng cách thử tất cả $2^{12}$ điểm. Tính cận trị riêng, xấp xỉ $-155.07$. Sau đó chứng minh rằng $d^* = \max_\mu \big( n \lambda_{\min}(W + \operatorname{diag} \mu) - \sum_i \mu_i \big)$, và leo lên hàm lõm này bằng các bước trên gradient, với trên gradient $n (v_i^2)_i - \mathbf 1$ cho một vectơ riêng đơn vị $v$ của $\lambda_{\min}$. So sánh kết quả với $-143.17$.
:::

::: exercise exr:ldual-lean-weak {level=2 lean=true}
Đối ngẫu yếu cho một ràng buộc, trong Lean. Biểu thức `⨅ y, F y` là infimum của các giá trị của `F`, và `ciInf_le` nói rằng nó không lớn hơn mỗi giá trị khi các giá trị bị chặn dưới. Hãy chứng minh mệnh đề.

```lean
import Mathlib

theorem weak_duality (f g : ℝ → ℝ) (lam x : ℝ) (hlam : 0 ≤ lam) (hx : g x ≤ 0)
    (hb : BddBelow (Set.range fun y => f y + lam * g y)) :
    ⨅ y, (f y + lam * g y) ≤ f x := by
  sorry
```
:::

::: lean exr:ldual-lean-weak
:::

::: exercise exr:ldual-saddle-proof {level=3}
Chứng minh chiều ngược lại trong @thm:ldual-saddle. Cho $x^*$ là tối ưu gốc và $(\lambda^*, \nu^*)$ là tối ưu đối ngẫu với $p^* = d^*$. Trước hết chứng minh rằng $\lambda^*_i g_i(x^*) = 0$ với mọi $i$, sau đó chứng minh hai bất đẳng thức của @eq:ldual-saddle.
:::

::: exercise exr:ldual-sensitivity-proof {level=3}
Chứng minh phát biểu về đạo hàm trong @thm:ldual-sensitivity. Chứng minh rằng hàm $p^*(u, v) - p^* + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle$ đạt cực tiểu tại $(0, 0)$, và dùng quy tắc Fermat. Không cần tính lồi.
:::

::: exercise exr:ldual-subgradient-dual {level=3}
Cho $p^*$ hữu hạn. Chứng minh rằng $(\lambda, \nu)$ là tối ưu đối ngẫu với $q(\lambda, \nu) = p^*$ khi và chỉ khi $-(\lambda, \nu)$ là một dưới gradient của hàm giá trị tối ưu tại $(0, 0)$, tức là $p^*(u, v) \ge p^* - \langle \lambda, u \rangle - \langle \nu, v \rangle$ với mọi $(u, v)$. Với chiều ngược lại, trước hết chứng minh $\lambda \ge 0$, rồi dùng $u = g(x)$, $v = h(x)$ với $x \in D$.
:::

::: exercise exr:ldual-von-neumann {level=4 source=vonneumann1928a}
J. von Neumann chứng minh @thm:ldual-von-neumann năm 1928. Đây là một chứng minh bằng phép tách, theo J. Ville.

1. Cho $A$ là một ma trận cỡ $m \times n$. Chứng minh rằng hoặc có một $x \in \Delta_n$ với $Ax \le 0$, hoặc có một $y \in \Delta_m$ với $\langle y, A e_j \rangle > 0$ với mọi $j$. Tách gốc tọa độ khỏi tập lồi đóng $\{ Ax + u : x \in \Delta_n , \ u \ge 0 \}$.
2. Cho $v$ là vế phải của @thm:ldual-von-neumann và $t < v$. Áp dụng phần 1 cho $A - tJ$, trong đó $J$ là ma trận toàn số một, và kết luận rằng vế trái ít nhất bằng $t$.
:::

::: exercise exr:ldual-cortes-vapnik {level=4 source=cortes1995}
C. Cortes và V. Vapnik dùng các hạt nhân đa thức như $K(a, b) = (1 + \langle a, b \rangle)^2$. Lấy bốn điểm $(\pm 1, \pm 1)$ với các nhãn $y = a_1 a_2$, tức mẫu XOR, mà không đường thẳng nào tách được.

1. Chứng minh rằng ma trận gồm các số $K(a_k, a_l)$ có $9$ trên đường chéo và $1$ ở mọi chỗ khác.
2. Giải bài toán đối ngẫu với hạt nhân, và chứng minh rằng $\lambda_k = \frac18$ với mọi $k$.
3. Chứng minh rằng bộ phân lớp là $\sum_k \lambda_k y_k K(a_k, a) + \beta = a_1 a_2$, với $\beta = 0$.
:::
