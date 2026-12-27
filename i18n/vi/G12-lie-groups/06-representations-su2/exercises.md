---
title: "Bài tập"
source: content/G12-lie-groups/06-representations-su2/exercises.md
source_hash: "5226342b"
translator: agent
reviewed_by: ""
---

::: exercise exr:sutw-small-products {level=1}
Tách $V_2 \otimes V_2$ và $V_1 \otimes V_1 \otimes V_1$ thành các biểu diễn bất khả quy. Kiểm tra các số chiều.
:::

::: exercise exr:sutw-character-value {level=1}
Tính đặc trưng của $V_3$ trên $d(t)$ tại $t = \pi/4$, từ @eq:sutw-character và từ các trọng.
:::

::: exercise exr:sutw-descend {level=1}
Các $V_m$ nào cho một biểu diễn của $SO(3)$? $V_1 \otimes V_1$ và $V_1 \otimes V_2$ thì sao?
:::

::: exercise exr:sutw-trace {level=1}
Viết $\begin{pmatrix} 2 & 1 & 0 \\ 1 & 0 & 3 \\ 0 & 3 & 4 \end{pmatrix}$ thành một bội của $I$ cộng với một ma trận có vết $0$. Các dạng toàn phương của hai phần nằm trong các $\mathcal{H}_l$ nào?
:::

::: exercise exr:sutw-squares {level=2}
Chứng minh bằng các ánh xạ $T_r$ rằng $\operatorname{Sym}^2 V_m = V_{2m} \oplus V_{2m-4} \oplus \cdots$ và $\Lambda^2 V_m = V_{2m-2} \oplus V_{2m-6} \oplus \cdots$.
:::

::: exercise exr:sutw-cubic {level=2}
Tách $x^2y$ và $xyz$ như trong @ex:sutw-cubic. Tìm một cơ sở của $\mathcal{H}_3$ gồm các đa thức thực, sao cho mỗi phép xoay góc $90^\circ$ quanh một trục tọa độ hoán vị chúng sai khác dấu.
:::

::: exercise exr:sutw-elastic-law {level=2}
Tách $21$ hệ số của định luật đàn hồi của @ex:sutw-elastic. Tìm hai dạng toàn phương độc lập trên các ma trận đối xứng mà mọi phép quay bảo toàn.
:::

::: exercise exr:sutw-y-turn {level=2}
Tìm ma trận $D^2(r(\beta))$ từ phép xoay của các hàm $x$, $y$, $z$ và @eq:sutw-linear-functions.
:::

::: exercise exr:sutw-casimir-polynomials {level=2}
Chứng minh trực tiếp $Cp = -l(l + 1)p$ với $p \in \mathcal{H}_l$: biểu diễn $\sum_k Y_k^2$ trên các đa thức qua $|v|^2$, $L$ và $\mathcal{E} = x\frac{\partial}{\partial x} + y\frac{\partial}{\partial y} + z\frac{\partial}{\partial z}$.
:::

::: exercise exr:sutw-u2 {level=2}
Tìm mọi biểu diễn bất khả quy của $U(2)$ có số chiều hữu hạn.
:::

::: exercise exr:sutw-catalan {level=2}
Chứng minh rằng $\int_{SU(2)} \chi_1^{2n} \, dg = \frac{1}{n+1}\binom{2n}{n}$, một số Catalan. Số này đếm cái gì trong $V_1^{\otimes 2n}$? Trung bình của $(2\cos t)^{2n}$ với $t$ phân phối đều là bao nhiêu?
:::

::: exercise exr:sutw-so4 {level=3}
1. Chứng minh rằng $SU(2) \times SU(2)$ tác động bất khả quy lên $V_m \otimes V_n$ bởi $(g, h)(v \otimes w) = gv \otimes hw$, và rằng đây là mọi biểu diễn bất khả quy của nó có số chiều hữu hạn.
2. Các biểu diễn nào trong đó là biểu diễn của $SO(4)$ (@thm:lcor-low-rank)? Biểu diễn nào là $\mathbb{C}^4$?
3. Chứng minh rằng $\Lambda^2\,\mathbb{C}^4$ là tổng của hai biểu diễn bất khả quy có số chiều $3$.
:::

::: exercise exr:sutw-curvature {level=3}
Một tensor độ cong trên $\mathbb{R}^3$ là một dạng $R(x, y, z, w)$, tuyến tính theo mỗi vectơ, với $R(y, x, z, w) = -R(x, y, z, w)$, $R(z, w, x, y) = R(x, y, z, w)$ và $R(x, y, z, w) + R(y, z, x, w) + R(z, x, y, w) = 0$. Chứng minh rằng các dạng này tạo thành một không gian có số chiều $6$, và nó tách thành $1 + 5$ dưới $SO(3)$.
:::

::: exercise exr:sutw-triple {level=3}
Với các $a, b, c$ nào thì $V_a \otimes V_b \otimes V_c$ có một vectơ bất biến $v \ne 0$? Chứng minh rằng nó là duy nhất sai khác một hằng số nhân, và viết nó thành một đa thức theo $z, w, u \in \mathbb{C}^2$.
:::

::: exercise exr:sutw-hermite {level=4 source=hermite1854}
Chứng minh rằng $\operatorname{Sym}^n V_m \cong \operatorname{Sym}^m V_n$. Đây là luật thuận nghịch Hermite.
:::

::: exercise exr:sutw-coefficients {level=4 source=racah1942}
Cho $M = a + b - 2r$ và $k = j + r - i$. Chứng minh rằng hệ số của $p_i \otimes p_k$ trong vectơ $q_j$ của @alg:sutw-cg-coefficient là
$$ \begin{gathered} \frac{\sqrt{(M-j)!\,j!\,(a-i)!\,i!\,(b-k)!\,k!}}{M!\,\nu} \sum_s (-1)^s \binom rs \binom{a-r}{i-s} \binom{b-r}{j-i+s} , \\ \nu^2 = \frac{(r!)^2(a-r)!\,(b-r)!}{M!}\binom{a+b-r+1}{r} . \end{gathered} $$
Gợi ý: tìm một $G$-ánh xạ $V_M \to V_a \otimes V_b$ đưa $\ell(z)^M$ đến $(z_1w_2 - z_2w_1)^r\,\ell(z)^{a-r}\ell(w)^{b-r}$ với mỗi dạng tuyến tính $\ell$.
:::

::: exercise exr:sutw-forms-table {level=2 compute=true}
Viết một chương trình tìm các phần bất khả quy của các dạng bậc $d$ trên $\mathbb{R}^3$ bằng cách đếm các trọng. Chạy nó với $d = 1, \dots, 10$, và so sánh với @thm:sutw-harmonics.
:::

::: exercise exr:sutw-lean {level=1 lean=true}
Với $\sin t \ne 0$, các giá trị của các đặc trưng thỏa mãn $\chi_1\chi_m = \chi_{m+1} + \chi_{m-1}$. Chứng minh điều này trong Lean như một đẳng thức của các hàm sin. Với $m = 0$, số hạng cuối bằng $0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Real

example (m : ℕ) (t : ℝ) (ht : sin t ≠ 0) :
    sin (2 * t) / sin t * (sin ((m + 1) * t) / sin t) =
      sin ((m + 2) * t) / sin t + sin (m * t) / sin t := by
  sorry
```
:::

::: lean exr:sutw-lean
:::
