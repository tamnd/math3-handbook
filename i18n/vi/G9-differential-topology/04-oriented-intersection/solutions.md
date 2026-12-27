---
title: "Lời giải"
source: content/G9-differential-topology/04-oriented-intersection/solutions.md
source_hash: "72224fad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:oint-opening
1. Một lần cắt đi lên được tính là $+1$ và một lần cắt đi xuống được tính là $-1$. Vậy đường cong đi $4 - 1 = 3$ vòng ngược chiều kim đồng hồ.
2. Tính chẵn lẻ thì không. Sau một thay đổi nhỏ, $z^2$ có hai không điểm còn $(x^2, y)$ có hai hoặc không có không điểm nào, nên cả hai số đều chẵn. Các số vòng quay là $2$ và $0$, và chúng khác nhau.
3. Số được đếm là tổng các vòng quay. Với $z^2 - \varepsilon$, tổng này là $1 + 1 = 2$ dù $\varepsilon$ dương hay âm. Với $(x^2 - \varepsilon, y)$, tổng này là $1 - 1 = 0$ khi có hai không điểm, và là $0$ khi không có không điểm.
:::

::: answer chk:oint-orientation
1. Cơ sở của $T_xX$ đứng trước, rồi đến $\mathbf{e}_3$. Định thức của $(\mathbf{e}_2, \mathbf{e}_1, \mathbf{e}_3)$ là $-1$, nên dấu là $-1$.
2. Phần bù $H$ nhận định hướng từ $Z$, nên định hướng của nó giữ nguyên. Theo $T_xX = H \oplus T_xW$, mũi tên của $W$ quay ngược lại. Vậy điểm đó có dấu $+1$ trong $\partial W$. Biên $\partial X$ cũng đổi định hướng, nên dấu trong $(\partial f)^{-1}(Z)$ là $-1$.
3. Vectơ hướng ra ngoài là $-\mathbf{e}_2$, và $(-\mathbf{e}_2, \mathbf{e}_1)$ là dương. Vậy trục $x$ chạy theo hướng $\mathbf{e}_1$, với nửa mặt phẳng ở bên trái của nó.
:::

::: answer chk:oint-number
1. Bậc là tổng của ba dấu, nên nó là $3$, $1$, $-1$ hoặc $-3$.
2. Khi số chiều là $4$, thừa số là $(-1)^{2 \cdot 2} = 1$, nên hai số bằng nhau. Với hai đường cong trong một mặt, thừa số là $(-1)^{1 \cdot 1} = -1$, nên hai số đối nhau.
3. Biên có định hướng là đường tròn ngoài trừ đi hai đường tròn trong. Theo @thm:oint-boundary, $2 - 5 - d = 0$, nên $d = -3$. Theo @thm:oint-hopf-degree, khi đó $u$ mở rộng được.
:::

::: answer chk:oint-hopf
1. Ánh xạ xuyên tâm đối của $S^n$ có bậc $(-1)^{n+1}$. Với $n = 3$, bậc này là $1$, nên ánh xạ đồng luân với ánh xạ đồng nhất. Với $n = 2$, bậc này là $-1$, nên ánh xạ không đồng luân với ánh xạ đồng nhất.
2. Cho $p$ và $q$ là các điểm nằm trong hai lỗ, và $u(z) = (z - p)(z - q)/|(z - p)(z - q)|$. Đây là một ánh xạ trên $W$. Theo hướng ngược chiều kim đồng hồ, bậc của nó là $2$ trên đường tròn ngoài và là $1$ trên mỗi đường tròn trong.
3. Khi di chuyển các không điểm. Với $n = 1$, đường tròn bỏ đi các điểm của $f^{-1}(b)$ không liên thông nếu có từ hai điểm trở lên. Hơn nữa, các điểm trên một đường thẳng không thể vượt qua nhau. Vậy @prop:trnv-complement và @lem:oint-move-points cần $n \geq 2$. Khẳng định cho các ánh xạ $S^0 \to S^0$ đúng, nhưng ta không thể bắt đầu phép quy nạp từ đó.
:::

::: answer chk:oint-index
1. Trường $-V$ có hướng $-v/|v|$, tức là ta hợp thành thêm với ánh xạ xuyên tâm đối của $S^{m-1}$. Ánh xạ này có bậc $(-1)^m$. Vậy chỉ số là $(-1)^m i$.
2. Tổng các chỉ số là bậc của $z^3$ trên đường tròn, tức là $3$. Mỗi không điểm không suy biến có chỉ số $\pm 1$, nên có ít nhất ba không điểm. Trường $F(z) = z^3 - c(1 - |z|^2)$ với $c > 0$ có đúng ba không điểm. Một không điểm thỏa mãn $z^3 = c(1 - |z|^2) > 0$, nên $z = r e^{2\pi ij/3}$ với $r \in (0, 1)$ là số duy nhất thỏa mãn $r^3 = c(1 - r^2)$. Tại $z = r$, đạo hàm là $(a, b) \mapsto (3r^2a + 2cra, \, 3r^2b)$, có định thức dương. Sai khác một phép quay, hai không điểm kia cũng như vậy, vì $F(e^{2\pi i/3}z) = F(z)$.
3. Ta được $-w^2 \cdot w^{-2} \, \partial_w = -\partial_w$. Trường này không có không điểm tại $w = 0$. Vậy trường $z^2 \partial_z$ mở rộng được lên cả mặt cầu, và không điểm duy nhất của nó là $0$, với chỉ số $2 = \chi(S^2)$.
:::

::: answer chk:oint-duality
1. Bây giờ $s = 0$, và một $0$-dạng đóng $\omega$ là hằng trên mỗi thành phần. Với một điểm $p$ có dấu $+1$, quy tắc là $\omega(p) = \int_M \eta_S \, \omega$. Vậy tích phân của $\eta_S$ trên thành phần chứa $p$ là $1$.
2. Cho $x$ là tọa độ của $S^1 = \mathbb{R}/\mathbb{Z}$, và cho $\sigma$ là dạng diện tích của $S^2$. Các lớp là $\pm \sigma/4\pi$ đối với $\eta_S$ và $\pm dx$ đối với $\eta_T$. Vậy $S \cdot T = \int_S \eta_T = \pm 1$. Với định hướng tích, mọi dấu đều là $+1$.
3. Chỉ có $E_{R_0}$, vì đó là một tích. Với $m \neq 0$, số Euler là $m \neq 0$, nên mỗi lát cắt có một không điểm.
:::

::: answer chk:oint-poincare-hopf
1. Tổng là $-2$, nên $\chi = -2$. Nếu mặt đó liên thông thì nó là mặt có định hướng có giống $2$ hoặc là tổng liên thông của bốn mặt phẳng xạ ảnh.
2. Các chỉ số là $1$ tại $0$ và $-1$ tại $\frac{1}{2}$, và $\chi(S^1) = 0$. Với $\theta_{-t}$, các dấu tại hai điểm bất động là $1$ và $-1$, và $L(\theta_{-t}) = L(\mathrm{id}) = 0$.
3. Số Lefschetz là $1 + \deg f$. Với bậc $1$, số này là $2$, nên theo @thm:lef-lefschetz có một điểm bất động. Ánh xạ xuyên tâm đối có bậc $-1$ và không có điểm bất động.
:::

::: answer chk:oint-linking
1. Số này là $0$. Hãy nâng $L$ ra khỏi mặt phẳng, theo phương vuông góc với mặt phẳng. Hai đường cong vẫn rời nhau, và khi đó đĩa có biên là $K$ không gặp $L$.
2. Thừa số là $(-1)^{(k+1)^2}$. Vậy thứ tự có ý nghĩa khi và chỉ khi $k$ chẵn.
3. $L$ đi xuyên qua đĩa đơn vị ba lần, đều đi lên, nên $\operatorname{lk}(K, L) = 3$ nếu $K$ chạy ngược chiều kim đồng hồ. Khi đổi hướng của $K$, ta được $\operatorname{lk}(-K, L) = -3$.
:::

::: answer chk:oint-computing
1. Nếu cả hai hướng thay đổi thì cả hai thừa số trong @eq:oint-crossing-sign đổi dấu, nên điểm bắt chéo vẫn dương. Nếu chỉ một hướng thay đổi, nó trở thành âm. Khi nhìn từ bên dưới, đường cong phía trên và đường cong phía dưới đổi chỗ cho nhau, và hướng của trục $z$ cũng đảo ngược. Mỗi thay đổi này làm đổi dấu một lần, nên điểm bắt chéo vẫn dương.
2. Tổng các dấu lấy theo các điểm bắt chéo có $K$ ở phía trên và tổng lấy theo các điểm bắt chéo có $L$ ở phía trên đều là $\operatorname{lk}(K, L)$. Một tổng của $r$ dấu có cùng tính chẵn lẻ với $r$. Vậy hai số điểm bắt chéo này có cùng tính chẵn lẻ, và tổng của chúng là số chẵn.
3. Đoạn đó cho $\operatorname{sign} Q(1) - \operatorname{sign} Q(0) = 1 - 1 = 0$. Điều này đúng, vì mũi tên ở lại trong góc phần tư thứ nhất và không cắt trục $x$.
:::

## Bài tập

::: solution exr:oint-sine
1. Mỗi giao điểm nằm tại $x = n\pi$. Các vectơ tiếp xúc là $(1, \cos n\pi)$ đối với $X$ và $(1, 0)$ đối với $Z$. Định thức là $-\cos n\pi = (-1)^{n+1}$. Vậy dấu là $-1$ tại nơi đồ thị đi lên và là $+1$ tại nơi đồ thị đi xuống.
2. Các giao điểm ứng với $-3 \leq n \leq 3$. Bốn giao điểm có $n$ lẻ và ba giao điểm có $n$ chẵn, nên tổng là $4 - 3 = 1$. Phần đồ thị này không phải là một đường cong đóng và có các điểm đầu mút, nên @thm:oint-homotopy không áp dụng được cho nó. Các dấu đan nhau dọc theo đồ thị, nên tổng của chúng là $-1$, $0$ hoặc $1$.
:::

::: solution exr:oint-double
1. Với $z = x + iy$, trường là $z^2$. Tại $e^{is}$ nó có góc $2s$, nên chỉ số là $2$.
2. Trường là $z^2 - \varepsilon$. Các không điểm là $(\pm\sqrt{\varepsilon}, 0)$ khi $\varepsilon > 0$ và $(0, \pm\sqrt{-\varepsilon})$ khi $\varepsilon < 0$. Đạo hàm là $\begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$ với định thức $4(x^2 + y^2) > 0$. Vậy cả hai không điểm có chỉ số $1$, với tổng $2$ như trong phần 1.
:::

::: solution exr:oint-gradients
1. Gradient của $xy$ là $(y, x)$. Nó tuyến tính với định thức $-1$, nên chỉ số là $-1$. Gradient của $x^3 - 3xy^2$ là $(3x^2 - 3y^2, -6xy) = 3\bar{z}^2$, nên chỉ số là $-2$.
2. Đặt $f = \operatorname{Re} z^n$. Theo phương trình Cauchy-Riemann, đạo hàm phức là $n z^{n-1} = f_x - i f_y$. Vậy $f_x + i f_y = n\bar{z}^{n-1}$. Theo @ex:oint-powers, chỉ số là $1 - n$.
3. Trên đường tròn đơn vị, $f = \cos ns$. Hàm này âm trên $n$ cung, nên $n$ thung lũng đi xuống từ $\mathbf{0}$, và $n$ sống núi đi lên. Chỉ số là $1$ trừ đi số thung lũng. Với $n = 2$, đây là một điểm yên ngựa thông thường.
:::

::: solution exr:oint-square-plus-one
1. Với $w = 1/z$ ở cả nguồn và đích, ánh xạ là $w \mapsto w^2/(1 + w^2)$, trơn ở gần $0$. Các nghịch ảnh của $0$ là $\pm i$. Đạo hàm tại đó là phép nhân với $2z \neq 0$, và định thức thực của nó là $|2z|^2 > 0$. Vậy bậc là $2$.
2. Ánh xạ này là hợp thành của $f$ rồi đến phép liên hợp phức, và phép liên hợp có bậc $-1$ trên mặt cầu. Vậy bậc là $-2$.
3. Điểm $\infty$ bất động, với $df = 0$ trong tọa độ $w$. Vậy $\det(1 - df) = 1$. Các điểm bất động khác là nghiệm của $z^2 - z + 1 = 0$, nên $z = (1 \pm i\sqrt{3})/2$. Tại đó $1 - df$ là phép nhân với $1 - 2z = \mp i\sqrt{3}$, có định thức $3 > 0$. Tổng các dấu là $3$, và $L(f) = 1 + \deg f = 3$.
:::

::: solution exr:oint-lean-index
Trên đường tròn, $z \neq 0$, nên $(z^k)'/z^k = kz^{k-1}/z^k = k/z$ với mỗi số nguyên $k$. Tích phân của $1/z$ trên đường tròn là $2\pi i$.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral
import Mathlib.Analysis.Calculus.Deriv.ZPow

open Complex Real

example (k : ℤ) (R : ℝ) (hR : 0 < R) :
    (2 * π * I)⁻¹ * ∮ z in C(0, R), deriv (fun w : ℂ => w ^ k) z / z ^ k = k := by
  have h : ∀ z ∈ Metric.sphere (0 : ℂ) R,
      deriv (fun w : ℂ => w ^ k) z / z ^ k = k * (z - 0)⁻¹ := by
    intro z hz
    have hz0 : z ≠ 0 := by
      rintro rfl
      simp [hR.ne] at hz
    rw [deriv_zpow, zpow_sub_one₀ hz0, sub_zero]
    field_simp
  rw [circleIntegral.integral_congr hR.le h, circleIntegral.integral_const_mul,
    circleIntegral.integral_sub_center_inv 0 hR.ne']
  field_simp
```
:::

::: solution exr:oint-circle-self
1. Mặt $N$ và $C$ có định hướng, nên phân thớ pháp của $C$ là một phân thớ đường có định hướng và có một lát cắt đơn vị. Theo @lem:trnv-compact-tube, một lân cận của $C$ là $C \times (-1, 1)$, với $C = C \times \{0\}$. Đường cong $C \times \{\frac{1}{2}\}$ đồng luân với $C$ và không gặp $C$. Vậy $C \cdot C = 0$.
2. Giả sử $N \setminus C$ liên thông. Lấy một cung ngắn cắt $C$ một lần với dấu $+1$, và nối hai đầu mút của nó bằng một đường đi trong $N \setminus C$. Đây là một vòng có một giao điểm, nên $I(f, C) = 1$.
   Bây giờ giả sử $N \setminus C$ không liên thông. Mỗi thành phần có các điểm của ống, vì $N$ liên thông. Hai phía $C \times (0, 1)$ và $C \times (-1, 0)$ đều liên thông. Vậy có đúng hai thành phần $U_+$ và $U_-$, mỗi phía một thành phần. Một vòng $f$ hoành với $C$ đi từ $U_-$ sang $U_+$ tại các giao điểm có một dấu và trở lại tại các giao điểm có dấu kia. Hai loại giao điểm này đan nhau dọc theo vòng, nên $I(f, C) = 0$.
:::

::: solution exr:oint-symmetry-linear
1. Cho $D$ là không gian $A \cap B$ với định hướng nghịch ảnh, và cho $B \cap A = \epsilon D$ với một dấu $\epsilon$. Theo định nghĩa, có một phần bù có định hướng $H$ của $D$ trong $A$ với $H \oplus B = V$ và $A = H \oplus D$. Bằng cách tương tự, có $H'$ trong $B$ với $H' \oplus A = V$ và $B = H' \oplus \epsilon D$. Ở đây $\dim H = \beta$ và $\dim H' = \alpha$. Do đó
$$ V = H \oplus B = H \oplus H' \oplus \epsilon D , \qquad V = H' \oplus A = H' \oplus H \oplus D . $$
Theo @eq:oint-swap, $\epsilon = (-1)^{\alpha\beta}$.
2. Khi đó $D$ là một điểm có dấu, $\dim A = \beta$ và $\dim B = \alpha$. Đây là quy tắc $Z \cdot S = (-1)^{pq} S \cdot Z$ trong phần 3, tại một giao điểm.
3. Với $A \cap B$, vectơ pháp tuyến của $B$ là $\mathbf{e}_1$, vì $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ là dương. Vectơ này nằm trong $A$, và $(\mathbf{e}_1, \mathbf{e}_2)$ là dương trong $A$. Vậy $A \cap B$ có hướng $\mathbf{e}_2$. Với $B \cap A$, vectơ pháp tuyến của $A$ là $\mathbf{e}_3$, vì $(\mathbf{e}_3, \mathbf{e}_1, \mathbf{e}_2)$ là dương. Trong $B$, cơ sở $(\mathbf{e}_3, -\mathbf{e}_2)$ là dương, nên hướng là $-\mathbf{e}_2$. Điều này khớp với $(-1)^{1 \cdot 1}$.
:::

::: solution exr:oint-outward-ball
1. Với $\mathbf{x} \in \partial D$ và $t \in [0, 1]$, vectơ $(1 - t)V(\mathbf{x}) + t\mathbf{x}$ có tích vô hướng dương với $\mathbf{x}$. Vậy nó khác $\mathbf{0}$, và $V/|V|$ đồng luân với ánh xạ đồng nhất trên $\partial D$. Bậc là $1$. Nếu $V$ không có không điểm thì $V/|V|$ mở rộng được lên $D$, và bậc bằng $0$ theo @thm:oint-boundary.
2. Với $t < 1$, vectơ $(1 - t)V(\mathbf{x}) + t\mathbf{x}$ chỉ bằng $\mathbf{0}$ nếu $V(\mathbf{x}) = -c\mathbf{x}$ với $c = t/(1 - t) \geq 0$. Vậy đồng luân của phần 1 cũng tồn tại với điều kiện yếu hơn này.
3. Đặt $V(\mathbf{x}) = \mathbf{x} - f(\mathbf{x})$. Nếu $V(\mathbf{x}) = -c\mathbf{x}$ tại một điểm của $\partial D$ với $c \geq 0$ thì $f(\mathbf{x}) = (1 + c)\mathbf{x}$. Vì $|f(\mathbf{x})| \leq 1$, ta có $c = 0$ và $\mathbf{x}$ là một điểm bất động. Trong trường hợp còn lại, $V$ có một không điểm theo phần 2, và đó là một điểm bất động.
4. Theo @lem:oint-direction, tổng là bậc trên biên, tức là $1$.
:::

::: solution exr:oint-hairy-sphere
1. Nếu một trường không có không điểm thì số không điểm là $0$, một số hữu hạn, và tổng các chỉ số là $0$. Nhưng $\chi(S^{2n}) = 2$.
2. Lấy trường hằng $\partial_z$ trên $\mathbb{C}$. Trong tọa độ $w = 1/z$, nó là $-w^2 \partial_w$, theo quy tắc trong @chk:oint-index. Vậy nó mở rộng được lên $S^2$ với một không điểm tại $\infty$, có chỉ số $2$.
3. Không, trong cả hai trường hợp. Một không điểm có chỉ số thì cô lập, nên có hữu hạn không điểm. Tổng sẽ là một số $\leq 0$ trong trường hợp thứ nhất và là $3$ trong trường hợp thứ hai, nhưng tổng phải là $2$.
:::

::: solution exr:oint-product-field
1. Tại $(\theta, u)$, lấy vectơ đơn vị $\partial_\theta$ của thừa số thứ nhất. Trường này không có không điểm.
2. Giả sử cả hai số chiều đều dương. Chứng minh của @thm:oint-hopf-field cho các trường $V$ và $W$ chỉ có các không điểm không suy biến. Trường $(V, W)$ bằng $\mathbf{0}$ đúng tại các cặp $(p, q)$ gồm hai không điểm. Đạo hàm tại đó là $\begin{pmatrix} dV_p & 0 \\ 0 & dW_q \end{pmatrix}$, nên chỉ số là tích của hai chỉ số. Tổng lấy theo mọi cặp là tích của hai tổng. Nếu một thừa số có số chiều $0$ thì công thức đếm các bản sao của thừa số kia.
3. Có. Theo phần 2, $\chi(M)\chi(N) = 0$, nên một thừa số có đặc trưng Euler $0$. Thừa số này có số chiều dương, và theo @thm:oint-hopf-field, nó có một trường không có không điểm.
:::

::: solution exr:oint-link-direction
1. Khi $K$ đổi hướng, định hướng của $K \times L$ thay đổi, nên bậc đổi dấu. Điều tương tự đúng với $L$. Nếu cả hai đổi hướng thì số móc nối giữ nguyên.
2. Ánh xạ $\rho$ là một phép đẳng cự có phần tuyến tính $R$ với định thức $-1$. Hướng từ $\rho(x)$ đến $\rho(y)$ là $R\lambda(x, y)$. Ánh xạ $R \colon S^2 \to S^2$ có bậc $-1$, nên số móc nối đổi dấu.
3. Trong suốt chuyển động, các ảnh của $K$ và $L$ vẫn rời nhau, nên số móc nối không thay đổi. Kết hợp với phần 2, ta được $\operatorname{lk}(K, L) = -\operatorname{lk}(K, L)$. Vậy nó bằng $0$. Chẳng hạn, không thể di chuyển vòng móc Hopf đến ảnh gương của nó với các hướng này.
:::

::: solution exr:oint-surface-sphere
1. Tích phân bằng $4\pi \deg f$ theo @lem:oint-degree-homology. Theo phần 2 của @thm:oint-hopf-degree, $f$ đồng luân với một ánh xạ hằng khi và chỉ khi $\deg f = 0$.
2. Vectơ $V(x)$ là thành phần của $\mathbf{v}$ vuông góc với $n(x)$, nên nó tiếp xúc với $\Sigma$. Nó bằng $\mathbf{0}$ khi và chỉ khi $n(x) = \pm\mathbf{v}$. Tại một điểm như vậy, $\mathbf{v} \cdot n$ có một cực đại hoặc một cực tiểu trên $\Sigma$, nên đạo hàm của nó bằng $0$. Do đó $dV = -(\mathbf{v} \cdot n) \, dn = \mp dn$. Đây là một tự đồng cấu của $T_x\Sigma$, và các không gian $T_x\Sigma$ và $T_{n(x)}S^2$ là cùng một mặt phẳng với cùng một định hướng, vì $n(x)$ đứng trước trong cả hai trường hợp. Số chiều là $2$, nên $\det(\mp dn) = \det dn$. Định thức này khác $0$, vì $\pm\mathbf{v}$ là các giá trị chính quy. Vậy các không điểm không suy biến, và chỉ số là dấu của $x$ khi xem $x$ là một nghịch ảnh qua $n$. Tổng các chỉ số tại các nghịch ảnh của $\mathbf{v}$ là $\deg n$, và tại các nghịch ảnh của $-\mathbf{v}$ cũng vậy. Theo @thm:oint-poincare-hopf, $2 \deg n = \chi(\Sigma)$.
3. Khi và chỉ khi $\deg n = 0$, tức là khi $\chi(\Sigma) = 0$. Đây là trường hợp của mặt xuyến, với mọi phép nhúng.
:::

::: solution exr:oint-gauss-random
1. Hai hàm dưới đây tạo ra các đường cong và các đa giác. Các hàm `Linking` và `Gauss` là các hàm trong Mục 4.9 và tệp của mục đó. Với hạt giống $1833$ và các đa giác có $200$ đỉnh, số móc nối là $0$ với $32$ cặp, là $1$ với $9$ cặp, là $-1$ với $8$ cặp và là $2$ với một cặp. Với $400$ điểm trên mỗi đường cong, sai số lớn nhất của tích phân là $2 \cdot 10^{-7}$.

```go file=examples/G9/index/index_test.go region=random
// fourier returns a random closed curve with the frequencies 1, 2 and 3.
func fourier(rng *rand.Rand) Curve {
    var a, b [4][3]float64
    for f := 1; f <= 3; f++ {
        for i := range a[f] {
            a[f][i] = rng.NormFloat64() / float64(f)
            b[f][i] = rng.NormFloat64() / float64(f)
        }
    }
    return func(t float64) (x, dx [3]float64) {
        for f := 1; f <= 3; f++ {
            w := float64(f)
            s, c := math.Sincos(w * t)
            for i := range x {
                x[i] += a[f][i]*c + b[f][i]*s
                dx[i] += w * (b[f][i]*c - a[f][i]*s)
            }
        }
        return x, dx
    }
}

// inscribe returns the polygon through n points of the curve, with the unit
// 1/10000.
func inscribe(c Curve, n int) Polygon {
    out := make(Polygon, n)
    for i := range out {
        x, _ := c(2 * math.Pi * float64(i) / float64(n))
        out[i] = round(x)
    }
    return out
}
```

2. Tại nơi hai đường cong có khoảng cách $\delta$, hàm dưới dấu tích phân có một đỉnh nhọn với chiều cao cỡ $1/\delta^2$ và chiều rộng cỡ $\delta$. Nếu bước của tham số không nhỏ hơn nhiều so với $\delta$ thì công thức bỏ sót đỉnh nhọn này hoặc tính nó quá nhiều lần. Vậy sai số tăng nhanh khi $\delta$ đến gần độ dài của bước.
   Với đa giác, hãy di chuyển mỗi điểm của đường cong theo đường thẳng đến điểm của đa giác có cùng tham số. Nếu $|x''| \leq C$ và bước là $h$ thì đoạn thẳng này có độ dài không vượt quá $Ch^2/8$. Nếu tổng các cận này cho hai đường cong nhỏ hơn khoảng cách giữa hai đường cong thì chúng luôn rời nhau trong quá trình di chuyển, và các số móc nối bằng nhau.
:::

::: solution exr:oint-torus-fixed
1. Nâng một đồng luân từ $f_A$ đến $f$ lên $\mathbb{R}^n$, bắt đầu từ $x \mapsto Ax$. Ta được $F_t$ với $F_0(x) = Ax$. Với $k \in \mathbb{Z}^n$, vectơ $F_t(x + k) - F_t(x)$ thuộc $\mathbb{Z}^n$ và liên tục theo $t$ và $x$, nên nó bằng $Ak$ với mọi $t$. Đặt $F = F_1$ và $g(x) = F(x) - Ax$. Khi đó $g(x + k) = g(x)$.
2. Phương trình này là $x = (1 - A)^{-1}(g(x) - c)$. Hàm $g$ liên tục và tuần hoàn, nên nó bị chặn. Vế phải là một ánh xạ liên tục từ $\mathbb{R}^n$ vào một quả cầu đóng, và nó biến quả cầu này vào chính nó. Theo định lý Brouwer, nó có một điểm bất động.
3. Cho $x$ là nghiệm của phương trình ứng với $c$, và cho $x' = x + k$ là nghiệm ứng với $c'$. Khi đó $c' = F(x + k) - x - k = c + (A - 1)k$. Vậy các nghiệm ứng với $c$ và $c'$ chỉ cho cùng một điểm của $T^n$ nếu $c - c' \in (1 - A)\mathbb{Z}^n$. Chỉ số của nhóm con này trong $\mathbb{Z}^n$ là $|\det(1 - A)|$. Vậy có ít nhất bấy nhiêu điểm bất động.
4. Theo @thm:oint-lefschetz-count, tổng là $L(f) = L(f_A)$. Cả $|\det(1 - A)|$ điểm bất động của $f_A$ đều có dấu của $\det(1 - A)$. Vậy tổng là $\det(1 - A)$.
:::

::: solution exr:oint-odd-euler
1. Cho $V$ là một trường có hữu hạn không điểm. Trường $-V$ có cùng các không điểm, và theo @chk:oint-index, mỗi chỉ số được nhân với $(-1)^m$. Theo @thm:oint-poincare-hopf, cả hai tổng là $\chi(M)$. Vậy $\chi(M) = (-1)^m \chi(M)$, và $\chi(M) = 0$ với $m$ lẻ. Chỉ số và định lý không cần định hướng.
2. Đường chéo là đồ thị của ánh xạ đồng nhất, nên theo @thm:oint-lefschetz-count, $\Delta \cdot \Delta = L(\mathrm{id}) = \chi(M)$. Với $m$ lẻ, đa tạp con $\Delta$ có số chiều lẻ trong một đa tạp có số chiều $2m$. Theo phần 4 của @prop:oint-symmetry, $\Delta \cdot \Delta = 0$.
3. Cho $F_j$ là tập các điểm bất động của $\phi_t$ với $t = 2^{-j}$. Ánh xạ $\phi_t$ đồng luân với ánh xạ đồng nhất, nên $L(\phi_t) = \chi(M) \neq 0$, và $F_j$ khác rỗng theo @thm:lef-lefschetz. Tập này đóng, và $F_{j+1} \subseteq F_j$, vì $\phi_{2t} = \phi_t \circ \phi_t$. Đa tạp $M$ compact, nên có một điểm $x$ thuộc mọi $F_j$. Điểm này được $\phi_t$ giữ cố định với mọi $t = r \, 2^{-j}$, $r \in \mathbb{Z}$. Các số này trù mật trong $\mathbb{R}$, nên $\phi_t(x) = x$ với mọi $t$ do tính liên tục.
:::

::: solution exr:oint-hopf-map
1. Các thớ là $L = \{(0, w) : |w| = 1\}$ trên $0$ và $K = \{(z, 0) : |z| = 1\}$ trên $\infty$. Đĩa
$$ D = \{ (e^{i\theta}\sin\varphi, \, \cos\varphi) : 0 \leq \varphi \leq \pi/2 \} \subset S^3 $$
có biên là $K$. Nó chỉ gặp $L$ tại $(0, 1)$. Tại đó không gian tiếp xúc của $D$ là mặt phẳng $z$, và vectơ tiếp xúc của $L$ là $(0, i)$. Vậy $D$ và $L$ hoành với nhau tại giao điểm này. Hãy chiếu từ điểm $(1, -1)/\sqrt{2}$, nằm ngoài $D$ và $L$. Theo @prop:oint-linking-bound, số móc nối là $\pm 1$. *Hai thớ bất kỳ.* Các thớ là các đường tròn $e^{is}c$ với $c \in S^3$. Hướng mà $s$ tăng là định hướng nghịch ảnh của mọi thớ, hoặc không của thớ nào, vì $S^2$ liên thông. Theo @lem:oint-move-points, có một họ vi phôi của $S^2$ đưa $0$ và $\infty$ đến hai điểm khác nhau cho trước, trên các đường đi trơn $a_t \neq b_t$. Một đường đi trong $S^2$ nâng được lên một đường đi trong $S^3$, vì $p$ là một phân thớ. Vậy các thớ trên $a_t$ và $b_t$ di chuyển liên tục, và chúng rời nhau. Các đường đi không lấp đầy $S^2$ theo @thm:pou-sard, nên ta có thể chiếu từ một điểm mà không thớ nào gặp trong quá trình đó. Do đó số móc nối giữ nguyên.
2. Cho $q^{-1}(a) = \{a_1, \dots, a_r\}$ với các dấu $\alpha_i$, và $q^{-1}(b) = \{b_1, \dots, b_s\}$ với các dấu $\beta_j$. Nghịch ảnh của $a$ qua $q \circ p$ là hợp của các thớ $p^{-1}(a_i)$. Ánh xạ $dq$ mang không gian pháp của thớ đến $T_aS^2$ và nhân định hướng với $\alpha_i$. Vậy định hướng của $p^{-1}(a_i)$ trong $(q \circ p)^{-1}(a)$ là $\alpha_i$ nhân với định hướng trong phần 1. Bậc của một ánh xạ trên một hợp rời là tổng các bậc. Mọi điểm $a_i$ và $b_j$ đều khác nhau. Vậy số móc nối là
$$ \sum_{i, j} \alpha_i \beta_j h = \Bigl( \sum_i \alpha_i \Bigr) \Bigl( \sum_j \beta_j \Bigr) h = d^2 h . $$
:::

::: solution exr:oint-cp2-maps
1. Nhân tọa độ của một điểm bất động với một số để một tọa độ bằng $1$. Khi đó $[x^d, y^d, z^d] = [x, y, z]$ nói rằng mỗi tọa độ khác bằng $0$ hoặc thỏa mãn $x^{d-1} = 1$. Có $3$ điểm với một tọa độ khác $0$, có $3(d - 1)$ điểm với hai tọa độ khác $0$, và có $(d - 1)^2$ điểm với ba tọa độ khác $0$. Tổng là $d^2 + d + 1$. Trong bản đồ $z = 1$, ánh xạ là $(x, y) \mapsto (x^d, y^d)$. Tại một điểm bất động, đạo hàm của nó là ma trận chéo với các phần tử $dx^{d-1}$ và $dy^{d-1}$, và mỗi phần tử là $0$ hoặc $d$. Vậy $1 - df$ là một ma trận chéo phức với các phần tử $1$ hoặc $1 - d \neq 0$ trên đường chéo. Định thức thực của nó dương, và dấu là $+1$.
2. Số Lefschetz là $L(f) = 1 + d + d^2$. Số này lẻ với mỗi số nguyên $d$, nên nó khác $0$, và $f$ có một điểm bất động. Với $d \neq 0, -1$, ta có $1 + d + d^2 \geq 3$. Theo @eq:oint-lefschetz, tổng các dấu ít nhất là $3$, nên có ít nhất ba điểm.
3. Bậc là thừa số trên $H^4$, tức là $d^2 \geq 0$. Vậy bậc không bao giờ là $-1$. Nói riêng, không có vi phôi nào của $\mathbb{C}P^2$ đảo ngược định hướng.
:::

::: solution exr:oint-calugareanu
1. Đặt $q(s, t) = \int_0^1 x'(s + r(t - s)) \, dr$, hàm này trơn. Khi đó $x(t) - x(s) = (t - s) q(s, t)$ và $q(s, s) = T(s)$. Đường cong không có điểm kép, nên $q(s, t) \neq \mathbf{0}$ với $s \leq t < s + \ell$. Vậy ở đó $e = q/|q|$, kể cả khi $t = s$. Ở gần $t = s + \ell$, ta có $x(t) - x(s) = (t - s - \ell) \, q(s + \ell, t)$ với một thừa số âm. Vậy $e = -q(s + \ell, t)/|q(s + \ell, t)|$, hàm này trơn, và giá trị của nó tại $t = s + \ell$ là $-T(s)$.
   Theo phép tính của @eq:oint-gauss, $e^*\sigma(\partial_s, \partial_t)$ là hàm dưới dấu tích phân của $\operatorname{Wr}$. Tập $A$ compact, và nó phủ mỗi cặp điểm khác nhau của đường cong đúng một lần. Vậy tích phân hữu hạn và bằng $4\pi \operatorname{Wr}$.
2. Ta có $c_\varphi = -\sin\varphi \, u + \cos\varphi \, T$, nên $c_\varphi \times c = T \times u$. Do đó
$$ c^*\sigma(\partial_s, \partial_\varphi) = \det(c, c_s, c_\varphi) = (T \times u) \cdot c_s = \cos\varphi \, \det(T, u, u') + \sin\varphi \, \det(T, u, T') . $$
Tích phân trên $|\varphi| \leq \pi/2$ là $2\det(T, u, u')$, và tích phân theo $s$ là $4\pi \operatorname{Tw}$.
3. Khi $\varepsilon$ đủ nhỏ, số $\operatorname{lk}(K, K_\varepsilon)$ không phụ thuộc vào $\varepsilon$, và $4\pi \operatorname{Lk} = \int \lambda_\varepsilon^* \sigma$ với
$$ \lambda_\varepsilon(s, t) = \frac{x(t) + \varepsilon u(t) - x(s)}{|x(t) + \varepsilon u(t) - x(s)|} . $$

*Phần $|t - s| \geq h$.* Ở đó $|x(t) - x(s)|$ có một giá trị nhỏ nhất dương. Vậy $\lambda_\varepsilon$ và các đạo hàm của nó hội tụ đều đến $e$ và các đạo hàm của $e$ khi $\varepsilon \to 0$. Giới hạn là tích phân của $e^*\sigma$ trên phần này. Nó khác $4\pi \operatorname{Wr}$ một lượng không vượt quá $C_1h$, vì $e^*\sigma$ bị chặn.

*Dải.* Đặt $t = s + \varepsilon r$ với $|r| \leq h/\varepsilon$. Phép đổi biến này giữ nguyên định hướng. Khi đó $\lambda_\varepsilon = G/|G|$ với
$$ G(s, r) = r \, q(s, s + \varepsilon r) + u(s + \varepsilon r) . $$
Hàm dưới dấu tích phân là $\det(G, G_s, G_r)/|G|^3$, như trong @eq:oint-gauss. Khi $h$ đủ nhỏ, các vectơ $q$ và $u$ gần với $T(s)$ và $u(s)$, hai vectơ đơn vị trực giao với nhau. Vậy $|G| \geq (1 + |r|)/4$. Đạo hàm của $q(s, s + \varepsilon r)$ theo $s$ bị chặn, nên $|G_s| \leq C(1 + |r|)$. Ta có $G_r = q + \varepsilon R$ với $|R| \leq C(1 + |r|)$, và $G \times q = u \times q$. Vậy $|G \times G_r| \leq C(1 + \varepsilon(1 + |r|)^2)$. Kết hợp lại, hàm dưới dấu tích phân không vượt quá
$$ C' \bigl( (1 + |r|)^{-2} + \varepsilon \bigr) . $$
Số hạng $\varepsilon$ đóng góp không quá $2C'\ell h$ vào tích phân. Số hạng kia có tích phân hữu hạn trên mọi $r$, nên theo định lý hội tụ bị trội, ta có thể lấy giới hạn $\varepsilon \to 0$ dưới dấu tích phân. Trong giới hạn, $G = rT + u$. Với $r = \tan\varphi$, hướng của $G$ là $\cos\varphi \, u + \sin\varphi \, T$, tức là ánh xạ $c$ của phần 2, và khi $r$ chạy từ $-\infty$ đến $\infty$ thì $\varphi$ chạy từ $-\pi/2$ đến $\pi/2$. Vậy trong giới hạn $\varepsilon \to 0$, tích phân trên dải khác $4\pi \operatorname{Tw}$ một lượng không vượt quá $C_2h$.

*Kết thúc.* Ta có $|4\pi \operatorname{Lk} - 4\pi \operatorname{Wr} - 4\pi \operatorname{Tw}| \leq (C_1 + C_2)h$ với mọi $h$ đủ nhỏ. Vậy công thức đúng.

4. Trong một mặt phẳng, ba vectơ trong định thức phụ thuộc tuyến tính, nên $\operatorname{Wr} = 0$ và $\operatorname{Tw} = \operatorname{Lk}$ là một số nguyên. Trong trường hợp tổng quát, chỉ có $\operatorname{Lk}$ là số nguyên. Chỉ có $\operatorname{Wr}$ được xác định bởi đường cong $x$; $\operatorname{Lk}$ và $\operatorname{Tw}$ phụ thuộc vào dải băng. Vậy mọi dải băng trên cùng một đường cong có cùng hiệu $\operatorname{Lk} - \operatorname{Tw}$. Fuller lấy điều này làm định nghĩa của độ vặn [@fuller1971].
:::
