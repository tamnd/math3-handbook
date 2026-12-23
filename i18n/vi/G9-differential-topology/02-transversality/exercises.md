---
title: "Bài tập"
source: content/G9-differential-topology/02-transversality/exercises.md
source_hash: "2e085719"
translator: agent
reviewed_by: ""
---

::: exercise exr:trnv-line-plane {level=1}
Cho $\ell$ là đường thẳng gồm các điểm $\mathbf{p} + t\mathbf{v}$ trong $\mathbb{R}^3$, với $\mathbf{v} \neq \mathbf{0}$, và cho $E$ là mặt phẳng $\mathbf{a} \cdot \mathbf{x} = c$, với $\mathbf{a} \neq \mathbf{0}$. Hãy chứng tỏ $\ell$ và $E$ hoành với nhau khi và chỉ khi $\ell$ không nằm trong $E$. Khi nào hai đường thẳng trong $\mathbb{R}^3$ hoành với nhau?
:::

::: exercise exr:trnv-diagonal {level=1}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một hàm trơn. Hãy chứng tỏ đồ thị của $f$ hoành với đường chéo của $\mathbb{R} \times \mathbb{R}$ khi và chỉ khi $f'(x) \neq 1$ tại mỗi điểm bất động $x$ của $f$. Với những $c$ nào thì điều này đúng với $f(x) = x^2 + c$?
:::

::: exercise exr:trnv-subspaces {level=1}
Cho $V$ và $W$ là các không gian con tuyến tính của $\mathbb{R}^n$. Hãy chứng tỏ chúng hoành với nhau khi và chỉ khi $V + W = \mathbb{R}^n$. Khi nào $\mathbf{p} + V$ và $\mathbf{q} + W$ hoành với nhau?
:::

::: exercise exr:trnv-sphere-hyperboloid {level=1}
Với những $r > 0$ nào thì mặt cầu bán kính $r$ quanh $\mathbf{0}$ hoành với mặt hypeboloit $x^2 + y^2 - z^2 = 1$? Hãy mô tả giao của hai mặt với mỗi $r$.
:::

::: exercise exr:trnv-lean-dimension {level=1 lean=true}
Cho hai không gian con $V$ và $W$ của $\mathbb{R}^n$ sinh ra $\mathbb{R}^n$. Hãy chứng minh trong Lean rằng $\dim(V \cap W) + n = \dim V + \dim W$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

example {n : ℕ} (V W : Submodule ℝ (Fin n → ℝ)) (h : V ⊔ W = ⊤) :
    Module.finrank ℝ ↥(V ⊓ W) + n = Module.finrank ℝ V + Module.finrank ℝ W := by
  sorry
```
:::

::: exercise exr:trnv-near-homotopic {level=2}
Cho $N \subset \mathbb{R}^K$ là một đa tạp con compact không có biên.

1. Hãy chứng tỏ có một $\varepsilon > 0$ sao cho hai ánh xạ liên tục bất kỳ $f, g \colon X \to N$ với $|f(x) - g(x)| < \varepsilon$ với mọi $x$ đều đồng luân với nhau, qua một đồng luân là hằng theo $t$ tại mỗi $x$ có $f(x) = g(x)$. Hãy chứng tỏ đồng luân này trơn nếu $f$ và $g$ trơn.
2. Hãy chứng tỏ $\varepsilon = 2$ dùng được cho $N = S^n$, và không có số lớn hơn nào dùng được cho $S^1$.
:::

::: exercise exr:trnv-composite {level=2}
Cho $g \colon N \to P$ là một ánh xạ trơn, cho $c$ là một giá trị chính quy của $g$, và đặt $Z = g^{-1}(c)$. Hãy chứng tỏ $f \colon M \to N$ hoành với $Z$ khi và chỉ khi $c$ là một giá trị chính quy của $g \circ f$.
:::

::: exercise exr:trnv-special-linear {level=2}
Hãy chứng tỏ $SL(n, \mathbb{R})$ hoành với mọi không gian con tuyến tính $V$ của không gian các ma trận $n \times n$. Hãy tìm số chiều của giao khi $V$ là không gian các ma trận đường chéo và khi $V$ là không gian các ma trận $A$ với $A^{\mathsf T} = -A$. Với những $n$ nào thì giao thứ hai rỗng?
:::

::: exercise exr:trnv-sphere-off {level=2}
Cho $Z \subseteq N$ là một đa tạp con có đối chiều $c$ và là một tập con đóng, và cho $k < c$. Hãy chứng tỏ mỗi ánh xạ liên tục $S^k \to N$ đồng luân với một ánh xạ không gặp $Z$. Cho thêm $k + 1 < c$. Hãy chứng tỏ hai ánh xạ $S^k \to N \setminus Z$ đồng luân với nhau trong $N$ thì cũng đồng luân với nhau trong $N \setminus Z$.
:::

::: exercise exr:trnv-sphere-null {level=2}
Cho $k < n$. Hãy dùng định lý Sard để chứng tỏ mỗi ánh xạ liên tục $S^k \to S^n$ đồng luân với một ánh xạ hằng.
:::

::: exercise exr:trnv-compute-cubic {level=2 compute=true}
Phương trình $y^3 + ay + b = 0$ có ba nghiệm thực hoặc một nghiệm thực, tùy theo dấu của $4a^3 + 27b^2$.

1. Cho $0 < c \leq 27/4$. Hãy tính tỉ lệ của phần hình vuông $|a| \leq c$, $|b| \leq c$ mà ở đó phương trình có ba nghiệm.
2. Hãy viết một chương trình lấy $1000$ cặp ngẫu nhiên trong hình vuông, với $c = 1/4$, $1$ và $4$. Với mỗi cặp, hãy đếm số nghiệm từ các giá trị của $y^3 + ay + b$ tại các điểm tới hạn của nó. Hãy so sánh với dấu ở trên và với phần 1.
3. Các đa thức bậc ba này mô tả ánh xạ nào của @sec:trnv-generic, và vì sao các cặp có nghiệm kép không xuất hiện?
:::

::: exercise exr:trnv-noncompact {level=3}
Cho $f \colon \mathbb{R} \to \mathbb{R}^2$, $f(x) = (x, 1/(1 + x^2))$, và cho $Z$ là trục $x$. Hãy dựng các ánh xạ trơn $g_n$ không hoành với $Z$ sao cho $g_n$ hội tụ đều đến $f$ và $g_n'$ hội tụ đều đến $f'$ trên $\mathbb{R}$. Sau đó hãy tìm một hàm liên tục $\delta > 0$ trên $\mathbb{R}$ sao cho $|g - f| < \delta$ kéo theo $g \pitchfork Z$.
:::

::: exercise exr:trnv-embeddings-open {level=3}
1. Đặt $\gamma(t) = (\cos t, \sin t)$, và cho $g \colon \mathbb{R} \to \mathbb{R}^2$ là một ánh xạ trơn có chu kỳ $2\pi$ với $|g'(t) - \gamma'(t)| < 2/\pi$ với mọi $t$. Hãy chứng tỏ $g$ xác định một phép nhúng của đường tròn.
2. Hãy chứng tỏ không thể thay $2/\pi$ bằng một số lớn hơn.
3. Cho $M \subset \mathbb{R}^q$ compact và cho $f \colon M \to \mathbb{R}^K$ là một phép nhúng. Hãy chứng tỏ có một $a > 0$ với $|f(x) - f(y)| \geq a |x - y|$, và một $C$ với $|u(x) - u(y)| \leq C \, d_1(f, g) \, |x - y|$, trong đó $u = g - f$ và $g$ là một ánh xạ trơn bất kỳ. Từ đó hãy suy ra một số $\delta$ cho @thm:trnv-stability.
:::

::: exercise exr:trnv-symmetric-rank {level=3}
Hãy chứng tỏ các ma trận đối xứng $n \times n$ có hạng $i$ tạo thành một đa tạp con có đối chiều $\tfrac12 (n - i)(n - i + 1)$ trong không gian tất cả các ma trận đối xứng $n \times n$. Hãy chứng tỏ không gian tiếp xúc của nó tại $A$ gồm các ma trận đối xứng $B$ với $\mathbf{v}^{\mathsf T} B \mathbf{w} = 0$ với mọi $\mathbf{v}, \mathbf{w} \in \ker A$. Trong một họ ở vị trí tổng quát với một hoặc hai tham số, hạt nhân của một ma trận có thể lớn đến đâu?
:::

::: exercise exr:trnv-distinct-values {level=3}
Cho $M$ compact không có biên. Hãy chứng tỏ các hàm $M \to \mathbb{R}$ có ma trận Hesse khả nghịch tại mọi điểm tới hạn và có các giá trị khác nhau tại các điểm tới hạn khác nhau tạo thành một tập mở và trù mật trong tôpô $C^\infty$.
:::

::: exercise exr:trnv-circle-maps {level=3}
Hãy chứng tỏ một ánh xạ trơn $f \colon S^1 \to S^1$ là ổn định khi và chỉ khi $f''(x) \neq 0$ tại mỗi điểm tới hạn $x$ và các điểm tới hạn khác nhau có các giá trị khác nhau. Bạn có thể dùng phương pháp của @exr:trnv-distinct-values cho các ánh xạ vào $S^1$, vì phương pháp đó chỉ thay đổi $f$ và các giá trị của $f$ một cách địa phương. Khi đó bước đầu tiên của nó là @thm:trnv-jet cho $L_0(S^1, S^1)$.
:::

::: exercise exr:trnv-triple-points {level=3}
Cho $S$ là một mặt compact không có biên và cho $f \colon S \to \mathbb{R}^3$ là một phép dìm. Hãy chứng tỏ ở gần $f$, theo mọi khoảng cách $d_q$, có một phép dìm $g$ với các tính chất sau. Ở nơi hai mảnh của $g(S)$ gặp nhau, chúng cắt nhau theo một góc. Các cặp $(x, y)$ với $x \neq y$ và $g(x) = g(y)$ tạo thành một đa tạp con compact một chiều của $S \times S$. Có hữu hạn điểm trong $\mathbb{R}^3$ có ba nghịch ảnh, và không có điểm nào có bốn nghịch ảnh.
:::

::: exercise exr:trnv-cusp-form {level=4 source=whitney1955}
Cho $\mathbf{0}$ là một điểm lùi của $f(x, y) = (x, g(x, y))$ với $g(\mathbf{0}) = 0$. Một trường hợp riêng của định lý chia Malgrange [@golubitsky1973, Chương IV] nói như sau. Vì $g(0, y)$ có không điểm cấp $3$ tại $0$, mỗi hàm trơn $u$ ở gần $\mathbf{0}$ có dạng
$$ u = \alpha(f) \, y^2 + \beta(f) \, y + \gamma(f) $$
với các hàm trơn $\alpha$, $\beta$, $\gamma$ ở gần $\mathbf{0} \in \mathbb{R}^2$. Hãy dùng điều này cho $u = y^3$ để tìm các tọa độ mà trong đó $f$ là ánh xạ $(x, y^3 - xy)$.
:::

## Cùng trao đổi

- Một người bạn của bạn nói: "Tiếp tuyến hiếm đến mức ta có thể quên nó đi." Hãy nêu một thí nghiệm trong đó một đường thẳng di chuyển và buộc phải trở thành tiếp tuyến trên đường đi. Định lý nào của chương này nói về một đường thẳng, và định lý nào nói về một đường thẳng di chuyển?
- Hình vẽ một cái nút trên giấy có các điểm bắt chéo, còn cái nút trong không gian thì không có. Hãy giải thích cả hai điều bằng cùng một phép đếm số chiều. Vì sao hình vẽ có thể tránh được các điểm bội ba?
- Hãy cầm một tách cà phê dưới ánh nắng và nhìn đường cong sáng ở đáy. Bạn thấy nếp gấp ở đâu, và điểm lùi ở đâu? Hãy di chuyển chiếc tách. Điểm lùi có biến mất không?

*Dự án.* Hãy chọn hai đường cong đóng phụ thuộc vào một thanh trượt, ví dụ một đường tròn và một đường elip di chuyển, và dùng chương trình của @sec:trnv-computing cho nhiều vị trí của thanh trượt. Hãy vẽ đồ thị số giao điểm, và đánh dấu các vị trí mà câu trả lời là "không quyết định được". Hãy mô tả số giao điểm thay đổi như thế nào tại một vị trí như vậy.
