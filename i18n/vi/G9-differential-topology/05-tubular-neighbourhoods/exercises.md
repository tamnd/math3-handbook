---
title: "Bài tập"
source: content/G9-differential-topology/05-tubular-neighbourhoods/exercises.md
source_hash: "e1715940"
translator: agent
reviewed_by: ""
---

::: exercise exr:tubn-circle-tube {level=1}
Cho $S$ là một đường tròn bán kính $r > 0$ trong một mặt phẳng $P \subset \mathbb{R}^3$, và đặt $E(z, v) = z + v$ với các vectơ pháp tuyến $v$ của $S$.

1. Hãy xét $S$ như một đa tạp con của $P$. Với những $c > 0$ nào thì $E$ là đơn ánh trên tập các vectơ pháp tuyến có độ dài nhỏ hơn $c$? Hãy mô tả ảnh ứng với $c$ lớn nhất.
2. Hãy làm tương tự khi xem $S$ là một đa tạp con của $\mathbb{R}^3$.
3. Những điểm nào của $P$ và của $\mathbb{R}^3$ không nằm trong ống nào như thế của $S$?
:::

::: exercise exr:tubn-pullback-normal {level=1}
Cho $f \colon M \to N$ là một ánh xạ trơn giữa các đa tạp không có biên, cho $Z \subseteq N$ là một đa tạp con với $f \pitchfork Z$, và giả sử $S = f^{-1}(Z)$ khác rỗng.

1. Hãy chứng tỏ rằng phân thớ pháp $\nu_S$ đẳng cấu với phân thớ kéo lùi của $\nu_Z$ qua $f|_S \colon S \to Z$.
2. Hãy suy ra rằng tập mức của một giá trị chính quy có phân thớ pháp tầm thường.
3. Cho $C \subset S^2$ là một đường cong đóng được cho trên $S^2$ bởi một phương trình $g = 0$, với $\operatorname{grad} g$ không pháp tuyến với $S^2$ dọc theo $C$. Hãy chứng tỏ rằng $\nu_C$ tầm thường. Tại sao điều này đúng với mỗi đường cong đóng trong $S^2$?
:::

::: exercise exr:tubn-klein-annulus {level=1}
Cho $K$ là chai Klein của @ex:tubn-klein-curves, và cho $A \subset K$ là ảnh của đường thẳng $x = 0$. Cho $C \subset K$ là một đường cong đóng hoành với $A$. Hãy chứng tỏ rằng dải của $C$ là một hình vành khăn khi và chỉ khi $C$ và $A$ có một số chẵn điểm chung. Hãy kiểm tra bốn đường cong của ví dụ.
:::

::: exercise exr:tubn-move-point {level=1}
Cho $p, q \in \mathbb{R}^n$ là hai điểm khác nhau, và cho $B$ là một quả cầu mở chứa cả hai điểm.

1. Hãy viết ra một trường vectơ có dòng là một phép đẳng luân $\Phi$ của không gian bao quanh với giá nằm trong $B$ và $\Phi_1(p) = q$.
2. Cho $\lambda \colon \mathbb{R}^n \to [0, 1]$ là một hàm trơn có giá compact, sao cho $\lambda(p) = 1$ và $|\operatorname{grad} \lambda| \cdot |q - p| \leq c$ với một hằng số $c < 1$. Hãy chứng tỏ rằng $\Phi_t(y) = y + h(t)\lambda(y)(q - p)$ là một phép đẳng luân của không gian bao quanh từ $p$ đến $q$. Ở đây $h$ là một hàm bậc thang trơn.
3. Hãy chứng tỏ rằng nếu $|q - p| < R$ thì có một hàm $\lambda$ như trong phần 2 với giá nằm trong quả cầu $B$ bán kính $R$ quanh $p$.
:::

::: exercise exr:tubn-double-mobius {level=2}
Cho $X$ là dải Möbius đóng, tức là thương của $\mathbb{R} \times [-1, 1]$ theo $(x, v) \mapsto (x + 1, -v)$.

1. Hãy chứng tỏ rằng đa tạp nhân đôi của $X$ vi phôi với chai Klein $K$ của @ex:tubn-klein-curves. Những đường cong nào của $K$ là hai lõi, và đường cong nào là mối nối?
2. Bỏ đi một đĩa mở khỏi dải Möbius. Đa tạp nhân đôi của phần còn lại là mặt nào?
:::

::: exercise exr:tubn-double-bounds {level=2}
Cho $X$ là một đa tạp compact có biên.

1. Cho $\kappa$ là một vành cổ của $\partial X$. Hãy chứng tỏ rằng có một hàm trơn $b \colon X \to [0, \infty)$ bằng $0$ đúng tại các điểm của $\partial X$ và thỏa mãn $b(\kappa(y, s)) = s$ khi $s$ nhỏ.
2. Đặt $X' = \{ (x, s) \in X \times \mathbb{R} : s^2 \leq b(x) \}$. Hãy chứng tỏ rằng $X'$ là một đa tạp compact có biên là tập $s^2 = b(x)$. Không có góc nào.
3. Hãy chứng tỏ rằng biên của $X'$ vi phôi với đa tạp nhân đôi $D(X)$. Vậy đa tạp nhân đôi của mỗi đa tạp compact là biên của một đa tạp compact.
4. Hãy suy ra rằng $S^n$, mặt xuyến và chai Klein là các biên.
:::

::: exercise exr:tubn-hopf-boundary {level=3}
Cho $X$ là một đa tạp compact có biên, có số chiều $n \geq 1$, và cho $V$ là một trường vectơ liên tục trên $X$ hướng ra ngoài tại mỗi điểm của $\partial X$ và có hữu hạn không điểm. Định lý Poincaré-Hopf nói rằng
$$ \sum_{V(p) = \mathbf{0}} \operatorname{ind}_p(V) = \chi(X) . $$ {#eq:tubn-hopf-boundary}

1. Hãy chứng tỏ rằng $\chi(D(X)) = 2\chi(X) - \chi(\partial X)$ với đa tạp nhân đôi.
2. Hãy chứng minh @eq:tubn-hopf-boundary với $n$ chẵn. Dùng $V$ trên một bản sao của $X$ và $-V$ trên bản sao kia, cùng với @thm:oint-poincare-hopf.
3. Hãy chứng minh công thức này với $n$ lẻ, bằng đa tạp $X'$ của @exr:tubn-double-bounds và trường $(V(x), cs)$ với $c$ lớn.
4. Hãy kiểm tra định lý với $D^n$. Tổng là bao nhiêu nếu $V$ hướng vào trong?
:::

::: exercise exr:tubn-euler-sum {level=2}
Cho $M$ và $N$ là các đa tạp compact liên thông không có biên, có số chiều $n \geq 2$, định hướng được hoặc không.

1. Hãy chứng tỏ rằng $\chi(M \# N) = \chi(M) + \chi(N) - \chi(S^n)$.
2. Hãy tính $\chi$ của tổng liên thông của $k$ bản sao của $\mathbb{R}P^2$, và của tổng của $k$ bản sao của $\mathbb{C}P^2$.
3. Hãy chứng tỏ rằng với mỗi số nguyên $m$ có một đa tạp compact liên thông không có biên, có số chiều $4$, với $\chi = m$.
:::

::: exercise exr:tubn-collar-field {level=2}
Hãy chứng minh phần 1 của @thm:tubn-collar cho một đa tạp $X$ có biên compact theo một cách thứ hai.

1. Bằng một phân hoạch đơn vị, hãy dựng một trường trơn $V$ trên $X$ hướng vào trong tại mỗi điểm của $\partial X$.
2. Hãy chứng tỏ rằng có một số $\varepsilon > 0$ sao cho với mỗi $y \in \partial X$ có một đường cong tích phân $\theta_s(y)$, $0 \leq s < \varepsilon$, của $V$ trong $X$ xuất phát tại $y$, và $\theta$ là trơn.
3. Hãy chứng tỏ rằng $\kappa(y, s) = \theta_{\varepsilon' s}(y)$ là một vành cổ khi $\varepsilon'$ nhỏ.
:::

::: exercise exr:tubn-proper-diffeo {level=2}
1. Hãy chứng tỏ rằng mỗi phép ngập riêng $p \colon \mathbb{R}^n \to \mathbb{R}^n$ là một vi phôi.
2. Hãy chứng tỏ rằng không có phép ngập riêng nào $\mathbb{R}^n \to \mathbb{R}^m$ với $n > m \geq 1$. Gợi ý: một thớ $F$ co rút được trong $\mathbb{R}^n$. Hãy chuyển phép co này vào một tập $p^{-1}(Q) \cong F \times Q$.
3. Hãy tìm một phép ngập $\mathbb{R}^2 \to \mathbb{R}^2$ không phải là đơn ánh.
:::

::: exercise exr:tubn-two-discs {level=2}
1. Hãy chứng tỏ rằng mỗi vi phôi $\varphi$ của $S^1$ đẳng luân, qua các vi phôi, với ánh xạ đồng nhất hoặc với phép phản xạ $w \mapsto \bar{w}$.
2. Cho $\Sigma$ là kết quả của việc dán hai bản sao của $D^2$ bằng một vi phôi của $S^1$. Hãy chứng tỏ rằng $\Sigma$ vi phôi với $S^2$.
3. Hãy chứng tỏ rằng mỗi vi phôi của $S^1$ mở rộng được thành một vi phôi của $D^2$.
:::

::: exercise exr:tubn-one-form {level=3}
Cho $M$ là một đa tạp compact liên thông không có biên, và cho $\alpha$ là một $1$-dạng đóng trên $M$ không có không điểm. Giả sử $\int_\gamma \alpha$ là một số nguyên với mỗi đường cong đóng $\gamma$ trong $M$.

1. Hãy chứng tỏ rằng có một phân thớ $f \colon M \to \mathbb{R}/\mathbb{Z}$ với $f^*(dt) = \alpha$.
2. Các tích phân tạo thành một nhóm $d\mathbb{Z}$ với $d \geq 1$. Hãy chứng tỏ rằng các thớ của $f$ có đúng $d$ thành phần.
3. Hãy tìm $f$, $d$ và các thớ khi $\alpha = 2\,dx + 4\,dy$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$.
:::

::: exercise exr:tubn-homology-spheres {level=3}
Ở đây một *mặt cầu đồng điều* là một đa tạp compact liên thông có định hướng, không có biên, có số chiều $n$ và có các nhóm đồng điều của $S^n$. Cho $M$ và $N$ là các đa tạp compact liên thông có định hướng, không có biên, có số chiều $n \geq 3$.

1. Hãy chứng tỏ rằng $M \# N$ là một mặt cầu đồng điều khi và chỉ khi $M$ và $N$ là các mặt cầu đồng điều.
2. Hãy chứng tỏ rằng $\pi_1(M \# N)$ là tích tự do của $\pi_1(M)$ và $\pi_1(N)$.
3. Giả sử có một mặt cầu đồng điều $P$ với số chiều $3$ có nhóm cơ bản $G$ hữu hạn và không tầm thường. (Poincaré đã tìm ra một mặt cầu như thế, với nhóm có $120$ phần tử.) Hãy chứng tỏ rằng có vô số mặt cầu đồng điều với số chiều $3$, đôi một không đồng phôi với nhau. Gợi ý: hãy đếm các đồng cấu vào $G$.
:::

::: exercise exr:tubn-mapping-tori {level=3}
Cho $f$ là một vi phôi của một đa tạp $M$ không có biên. *Xuyến ánh xạ* $T_f$ của nó là thương của $M \times \mathbb{R}$ theo các ánh xạ $(x, s) \mapsto (f^{k}(x), s - k)$, $k \in \mathbb{Z}$.

1. Hãy chứng tỏ rằng $T_f$ là một đa tạp, và ánh xạ $(x, s) \mapsto s$ cho một phân thớ $T_f \to \mathbb{R}/\mathbb{Z}$ có các thớ vi phôi với $M$.
2. Cho $f$ và $g$ đẳng luân với nhau qua các vi phôi của $M$. Hãy chứng tỏ rằng $T_f$ và $T_g$ vi phôi với nhau.
3. Những mặt nào là các xuyến ánh xạ của các vi phôi của $S^1$?
4. Giả sử $M$ compact, và cho $p \colon E \to \mathbb{R}/\mathbb{Z}$ là một phép ngập riêng có một thớ vi phôi với $M$. Hãy chứng tỏ rằng $E$ là một xuyến ánh xạ của $M$.
:::

::: exercise exr:tubn-rn-isotopic {level=3}
1. Hãy chứng tỏ rằng mỗi vi phôi $f$ của $\mathbb{R}^n$, $n \geq 1$, bảo toàn định hướng đều đẳng luân với ánh xạ đồng nhất qua các vi phôi.
2. Hãy chứng tỏ rằng với phép tịnh tiến $f(x) = x + \mathbf{e}_1$, không có phép đẳng luân nào như thế có giá compact, nhưng với mỗi quả cầu $B$ có một phép đẳng luân của không gian bao quanh có giá compact và trùng với $f$ trên $B$.
3. Hãy chứng minh phần 2 cho mỗi $f$ như trong phần 1: với mỗi quả cầu $B$ có một phép đẳng luân $\Phi$ của không gian bao quanh có giá compact và $\Phi_1 = f$ trên $B$.
:::

::: exercise exr:tubn-tischler {level=4 source=tischler1970}
Cho $M$ là một đa tạp compact liên thông không có biên. Hãy chứng tỏ rằng các phát biểu sau tương đương với nhau.

1. Có một phép ngập từ $M$ đến đường tròn, tức là $M$ là một phân thớ trên đường tròn.
2. Có một $1$-dạng đóng không có không điểm trên $M$.

Gợi ý: một dạng đóng không có không điểm vẫn không có không điểm sau một thay đổi nhỏ. Hãy thay đổi nó sao cho các tích phân của nó trên các đường cong đóng trở thành số hữu tỉ, rồi dùng @exr:tubn-one-form.
:::

::: exercise exr:tubn-reach-curves {level=2 compute=true}
Hãy lấy $2000$ điểm ứng với các bước bằng nhau của tham số $t \in [0, 2\pi]$ trên mỗi đường cong trong mười đường cong. Đó là các elip với các bán trục $(1, 1)$, $(2, 1)$, $(3, 1)$ và $(3, 2)$, các đường cong phẳng $r = 1 + a \cos(kt)$ trong tọa độ cực với $(a, k) = (0.1, 3), (0.3, 2), (0.2, 5)$, và các nút xuyến
$$ \bigl( (2 + \cos qt) \cos pt, \ (2 + \cos qt) \sin pt, \ \sin qt \bigr) , \qquad (p, q) = (2, 3), (2, 5), (3, 5) . $$ {#eq:tubn-knots}

1. Hãy tính kết quả của @alg:tubn-reach và số $1/\kappa$ cho mỗi đường cong. Với những đường cong nào thì một chỗ thắt quyết định tầm với?
2. Hãy tính bằng tay độ cong của $r = 1 + a \cos(kt)$ tại $t = 0$ và tại $t = \pi/k$. Tại sao các tham số này là các điểm tới hạn của độ cong? Hãy so sánh giá trị lớn hơn với chương trình cho ba cặp $(a, k)$.
3. Hãy làm lại với elip $(2, 1)$ khi có $20$ và $200$ điểm. Sai số phụ thuộc vào số điểm như thế nào?
:::

::: exercise exr:tubn-lean-flow {level=3 lean=true}
Cho $E$ là một không gian định chuẩn trên $\mathbb{R}$, và cho $V_t$ là một trường phụ thuộc thời gian trên $E$ thỏa mãn điều kiện Lipschitz với cùng một hằng số $K$ cho mọi $t$. Giả sử với mỗi thời điểm $a$ và mỗi điểm $x$, cho trước một nghiệm $t \mapsto \Phi(a, t, x)$ của $y' = V_t(y)$ với $\Phi(a, a, x) = x$, xác định với mọi thời gian. Hãy chứng minh trong Lean rằng $x \mapsto \Phi(0, t, x)$ là song ánh với mỗi $t$. Định lý duy nhất nghiệm trong Mathlib là `ODE_solution_unique_univ`.

```lean
import Mathlib.Analysis.ODE.ExistUnique

open scoped NNReal

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {K : ℝ≥0}
    {V : ℝ → E → E} (hV : ∀ t, LipschitzWith K (V t)) {Φ : ℝ → ℝ → E → E}
    (start : ∀ a x, Φ a a x = x)
    (flow : ∀ a x t, HasDerivAt (fun s => Φ a s x) (V t (Φ a t x)) t) (t : ℝ) :
    Function.Bijective (Φ 0 t) := by
  sorry
```
:::

## Cùng trao đổi

- Hãy quấn một dải giấy quanh một đường cong đóng mà bạn vẽ trên một chiếc cốc, một lần quanh thân cốc và một lần luồn qua quai cốc. Bạn được những dải nào, và trên chiếc cốc có đường cong đóng nào mà dải của nó là một dải Möbius không? Bạn có thể tìm thấy một dải như thế ở đâu trong phòng mình?
- Có thể kéo chặt một nút trên sợi dây cho đến khi nó trông như một chấm nhỏ. Tại sao đây không phải là một phép đẳng luân đến một sợi dây thẳng? Kính hiển vi của @fig:tubn-microscope cho thấy điều gì?
- Hai người cắt một đĩa ra khỏi một quả địa cầu, một người cắt gần cực bắc còn người kia cắt ngang qua xích đạo, và một trong hai đĩa có hình ngôi sao. Bạn sẽ giải thích thế nào cho họ rằng hai phần còn lại là "như nhau"? Chính xác thì cái gì như nhau, và cái gì không?
- Có thể làm cho một hình vuông trở thành tròn. Điều này có nghĩa là các góc không quan trọng không? Hãy nêu một tính chất của hình vuông mà cấu trúc trơn bỏ mất, và một tính chất mà nó giữ lại.

*Dự án.* Hãy viết một chương trình di chuyển một đường cong đóng trong mặt phẳng bằng @alg:tubn-flow và vẽ cách một lưới ô vuông được mang theo, với một đường cong và một chuyển động do bạn chọn. Sau đó hãy cho đường cong đi xuyên qua chính nó ở giữa chuyển động. Điều gì xảy ra với trường, và điều gì xảy ra với lưới? Hãy so sánh với các giả thiết của @thm:tubn-isotopy-extension.
