---
title: "Bài tập"
source: content/G9-differential-topology/10-exotic-spheres/exercises.md
source_hash: "48747ccb"
translator: agent
reviewed_by: ""
---

::: exercise exr:exot-zero-bundle {level=1}
Hãy chứng tỏ rằng $M_{0,0} \cong S^4 \times S^3$, và viết ra các nhóm đồng điều của nó bằng định lý Künneth. Hãy so sánh với @prop:exot-homology-sphere. Những $M_{h,j}$ nào khác có cùng các nhóm đồng điều?
:::

::: exercise exr:exot-seven-values {level=1}
Hãy tính $\ell(M_{h,1-h})$ với $h = 1, 2, \dots, 7$. Với những $h$ nào trong số này, con số đó chứng minh rằng đa tạp là một mặt cầu lạ?
:::

::: exercise exr:exot-chain-determinant {level=1}
Hãy dán ống $m$ bản sao của phân thớ đĩa của $TS^4$ theo một đồ thị đường đi có $m$ đỉnh. Hãy chứng tỏ rằng ma trận của dạng giao có định thức $m + 1$. Nhóm $H_3$ của biên là nhóm nào?
:::

::: exercise exr:exot-standard-classes {level=1}
Hãy chứng tỏ rằng $28\mu(M_{h,1-h}) = 0$ khi và chỉ khi $h$ là $0$, $1$, $8$ hoặc $49$ modulo $56$. Hãy tìm $h > 1$ nhỏ nhất mà $M_{h,1-h}$ vi phôi với $S^7$.
:::

::: exercise exr:exot-mirror-bundle {level=2}
1. Hãy chứng tỏ rằng $(u, v) \mapsto (\bar{u}, v)$ trong bản đồ thứ nhất mở rộng được thành một vi phôi $M_{h,j} \to M_{-h,-j}$ đảo ngược định hướng. Trong cả hai đa tạp, định hướng đến từ các tọa độ $u$ và $v$ của bản đồ thứ nhất.
2. Hãy làm như vậy với $(u, v) \mapsto (u, \bar{v})$. Đa tạp đích là gì?
3. Hãy kết luận rằng $M_{h,1-h}$ và $M_{1-h,h}$ vi phôi với nhau, và vi phôi này bảo toàn định hướng. Hãy so sánh điều này với số $\ell$.
:::

::: exercise exr:exot-euler-number {level=2}
Cho $e = h + j > 0$, và cho $c_1, \dots, c_e$ là các số thực khác nhau. Đặt
$$ v = s(u) = \frac{(\bar{u} - c_1) \cdots (\bar{u} - c_e)}{(1 + |u|^2)^{e/2}} . $$

1. Hãy chứng tỏ rằng $s$ mở rộng được thành một lát cắt trơn của $E_{h,j}$ trên toàn bộ $S^4$. Hãy chứng tỏ rằng nó không có không điểm tại điểm $u' = 0$.
2. Hãy tìm các không điểm của nó và dấu của mỗi không điểm. Hãy chứng tỏ rằng số Euler của $E_{h,j}$ là $\pm e$. Dấu là gì?
3. Hãy tìm một lát cắt cho $e < 0$ và cho $e = 0$.
:::

::: exercise exr:exot-tree-boundary {level=2}
Cho $W$ là kết quả của phép dán ống các phân thớ đĩa trên $S^m$ theo một cây, với các phân thớ vectơ có định hướng tùy ý có hạng $m$ tại các đỉnh, $m \geq 3$. Bằng định lý van Kampen, hãy chứng tỏ rằng $\partial W$ đơn liên. Đừng dùng các quai đối ngẫu. Bước nào không còn đúng khi $m = 2$? Hãy cho một ví dụ.

*Gợi ý.* Hãy cắt $\partial W$ dọc theo các tích $S^{m-1} \times S^{m-1}$ trên biên của các đĩa.
:::

::: exercise exr:exot-times-line {level=2}
Cho $\Sigma$ là một mặt cầu lạ có số chiều $7$. Hãy chứng tỏ rằng $\Sigma \times \mathbb{R}$ đồng phôi và không vi phôi với $S^7 \times \mathbb{R}$.

*Gợi ý.* Giả sử $F$ là một vi phôi. Hãy xét phần nằm giữa $F(\Sigma \times 0)$ và một mặt cầu $S^7 \times a$ ở xa.
:::

::: exercise exr:exot-codimension-one {level=2}
Cho $\Sigma$ là một mặt cầu đồng luân có số chiều $n \geq 5$. Hãy chứng tỏ rằng các điều sau tương đương.

1. Mặt cầu $\Sigma$ vi phôi với $S^n$.
2. Mặt cầu $\Sigma$ là biên của một đa tạp compact đơn liên có đồng điều của một điểm.
3. Mặt cầu $\Sigma$ vi phôi với một đa tạp con của $S^{n+1}$.

Vậy không có mặt cầu lạ nào có số chiều $n \geq 5$ là một siêu mặt trong $\mathbb{R}^{n+1}$.
:::

::: exercise exr:exot-other-functions {level=3}
1. Cho $h + j = -1$. Không dùng @exr:exot-mirror-bundle, hãy chứng tỏ rằng $f = \operatorname{Re}(v)/\sqrt{1 + |u|^2}$ là một hàm trơn trên $M_{h,j}$. Hãy dùng tọa độ $u'' = v'u'$. Hãy tìm các điểm tới hạn, các giá trị tới hạn và các chỉ số của nó.
2. Cho $h + j = 1$. Hãy chứng tỏ rằng $g = \operatorname{Re}(v')/\sqrt{1 + |u'|^2}$ cũng là một hàm trơn trên $M_{h,j}$ với đúng hai điểm tới hạn, và cả hai đều không suy biến. Chúng ở đâu?
:::

::: exercise exr:exot-e8-minors {level=3}
Cho $T_q$ là cây có một đỉnh ở giữa và ba nhánh có độ dài $1$, $2$ và $q$. Cho $A_q$ là ma trận của nó, với $2$ trên đường chéo và $1$ cho mỗi cạnh. Vậy $T_4$ là đồ thị $E_8$.

1. Hãy đánh số các đỉnh sao cho đỉnh duy nhất của nhánh thứ nhất là đỉnh cuối cùng. Hãy chứng tỏ rằng các định thức con chính ở góc trên bên trái là $2, 3, \dots, q + 4$, và cuối cùng là $\det A_q = 5 - q$.
2. Hãy kết luận lại rằng $E_8$ xác định dương, nên ký số của nó là $8$.
3. Hãy dán ống các bản sao của phân thớ đĩa của $TS^4$ theo $T_6$. Hãy chứng tỏ rằng biên là một mặt cầu đồng luân, và tính số $\ell$ của nó. Theo @thm:exot-eells-kuiper, nó là lớp có định hướng nào trong $\Theta_7$?
:::

::: exercise exr:exot-seven-classes {level=3}
Chỉ dùng $\ell$, các tổng liên thông và một trong các phân thớ của Milnor.

1. Hãy chứng tỏ rằng có ít nhất bảy mặt cầu đồng luân có định hướng, có số chiều $7$, đôi một không vi phôi với nhau qua một ánh xạ bảo toàn định hướng.
2. Hãy chứng tỏ rằng đa tạp tôpô $S^7$ có ít nhất bốn cấu trúc trơn sao cho bốn đa tạp đó đôi một không vi phôi với nhau.
:::

::: exercise exr:exot-minus-point {level=3}
Cho $\Sigma$ là một mặt cầu đồng luân có số chiều $n \geq 6$, và cho $p \in \Sigma$. Hãy chứng tỏ rằng $\Sigma \setminus \{p\}$ vi phôi với $\mathbb{R}^n$. Vậy một mặt cầu lạ có số chiều $7$ là $\mathbb{R}^7$ cùng với thêm một điểm. Vậy điều gì là lạ ở đây?
:::

::: exercise exr:exot-mapping-class {level=3}
Cho $G$ là nhóm mọi vi phôi của $S^6$ bảo toàn định hướng, sai khác một phép đẳng luân.

1. Hãy chứng tỏ rằng $\varphi \mapsto [\Sigma_\varphi]$ là một ánh xạ được xác định tốt từ $G$ đến $\Theta_7$.
2. Hãy chứng tỏ rằng $\Sigma_\varphi \# \Sigma_\psi \cong \Sigma_{\psi\varphi}$. Vậy ánh xạ này là một đồng cấu.
3. Hãy chứng tỏ rằng nó là toàn ánh. Những vi phôi nào đại diện cho hạt nhân của nó?

*Gợi ý cho phần 2.* Hãy bỏ đi đĩa thứ hai của $\Sigma_\varphi$ và đĩa thứ nhất của $\Sigma_\psi$.
:::

::: exercise exr:exot-brieskorn {level=4 source=brieskorn1966}
Hãy chứng tỏ rằng các link $\Sigma(6r - 1, 3, 2, 2, 2)$ của @eq:exot-brieskorn với $r = 1, \dots, 28$ là các mặt cầu đồng luân và đại diện cho $28$ phần tử của $\Theta_7$.
:::

::: exercise exr:exot-gromoll-meyer {level=4 source=gromollmeyer1974}
Cho $Sp(2)$ là nhóm mọi ma trận quaternion $A$ cỡ $2 \times 2$ với $A\bar{A}^{T} = I$. Nhóm $S^3$ tác động lên nó bằng
$$ q \cdot A = \begin{pmatrix} q & 0 \\ 0 & q \end{pmatrix} A \begin{pmatrix} \bar{q} & 0 \\ 0 & 1 \end{pmatrix} . $$
Hãy chứng tỏ rằng thương là một mặt cầu lạ có số chiều $7$, và nó có một mêtric mà độ cong thiết diện không âm ở mọi nơi.
:::

::: exercise exr:exot-boundary-orders {level=2 compute=true}
Hãy mở rộng bảng của @sec:exot-computing. Hãy tính cấp của $bP_{4k}$ cho mọi số chiều $4k - 1 \leq 99$. Với những $k$ nào trong số này, cấp đó là tích của một lũy thừa của $2$ và một số nguyên tố? Cấp trong số chiều $99$ có bao nhiêu chữ số?
:::

::: exercise exr:exot-lean-values {level=2 lean=true}
Hãy chứng minh trong Lean rằng $k^2 - 1$ modulo $7$ là $0$, $1$, $3$ hoặc $6$ với mỗi số nguyên lẻ $k$, và $45 \cdot 8$ không chia hết cho $7$. Trước hết, một tập vô hạn các số nguyên $k$ phải trở thành một danh sách hữu hạn. Bạn làm điều này như thế nào?

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic

theorem milnor_values (k : ℤ) (hk : Odd k) :
    (k ^ 2 - 1) % 7 = 0 ∨ (k ^ 2 - 1) % 7 = 1 ∨
      (k ^ 2 - 1) % 7 = 3 ∨ (k ^ 2 - 1) % 7 = 6 := by
  sorry

theorem all_values : ∀ r ∈ ({0, 1, 3, 6} : Finset ℤ),
    ∃ k : ℤ, Odd k ∧ (k ^ 2 - 1) % 7 = r := by
  sorry

theorem plumbing_does_not_close (p₂ : ℤ) : 45 * 8 ≠ 7 * p₂ := by
  sorry
```
:::

## Cùng trao đổi

- Có một đồng phôi $M_{2,-1} \to S^7$. Hãy giải thích cho một người bạn làm sao có thể không có ánh xạ nào như thế là trơn và có ánh xạ ngược trơn. Hình ảnh một “điểm gãy” giúp ích ở đâu, và gây hiểu lầm ở đâu?
- Milnor tìm ra các mặt cầu lạ trong khi đang tìm một thứ khác. Ông muốn hiểu các 8-đa tạp có $H^4 = \mathbb{Z}$. Trong bước nào của chương này, bạn vẫn còn thấy được câu hỏi ban đầu?
- Chứng minh rằng một đa tạp là một mặt cầu lạ thì ngắn, một khi đã biết $W$. Tại sao việc ta biết $W$, chứ không chỉ biết $M$, lại quan trọng đến thế?
- Với $n = 12$ có một mặt cầu trơn, còn với $n = 11$ có $992$ mặt cầu trơn. Phần nào của $\Theta_n$ tạo ra sự khác biệt?

*Dự án.* Hãy viết một chương trình nhận vào một cây có các số chẵn tại các đỉnh. Chương trình tính định thức và ký số của ma trận của phép dán ống. Nếu định thức là $\pm 1$, chương trình còn tính lớp của biên trong $\Theta_7$. Để làm điều này, bạn cần các phân thớ trên $S^4$ với các số Euler khác và các lớp $p_1$ của chúng. Những phân thớ $E_{h,j}$ nào có $p_1 = 0$? Hãy tìm các cây nhỏ nhất cho càng nhiều lớp trong $28$ lớp càng tốt.
