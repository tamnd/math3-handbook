---
title: "Lời giải"
source: content/G9-differential-topology/02-transversality/solutions.md
source_hash: "7bbf31ec"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trnv-opening
1. Các điểm chung có $x^3 = tx$. Tại $x = 0$, các hệ số góc là $0$ và $t$. Tại $x = \pm\sqrt{t}$, với $t > 0$, chúng là $3t$ và $t$. Vậy đường thẳng hoành với đường cong khi và chỉ khi $t \neq 0$.
2. Hàm $x^2 + \varepsilon$ với $\varepsilon > 0$ không có không điểm. Nếu $|g' - f'| < 1$ thì $g'(1) > 2 - 1 > 0$ và $g'(-1) < -2 + 1 < 0$. Theo định lý giá trị trung gian, $g'$ có một không điểm trong $[-1, 1]$.
3. Đối chiều của $Z$ là $3$, và $\dim S^2 = 2 < 3$. Vậy $f \pitchfork Z$ nói rằng $f(S^2)$ không gặp $Z$.
:::

::: answer chk:trnv-preimages
1. Ta có $f^{-1}(Z) = \{0, 1\}$ và $f'(0) = 1$, $f'(1) = -1$, nên $f \pitchfork Z$. Biên $\partial X = \{0, 1\}$ có số chiều $0$, và $\partial f$ đưa cả hai điểm vào $Z$. Vậy $\partial f$ không hoành với $Z$. Định lý không áp dụng được: $f^{-1}(Z)$ là một đa tạp có số chiều $0$ với biên rỗng, nhưng nó nằm trong $\partial X$.
2. Mặt trụ trải từ $x = 3 - b$ đến $x = 3 + b$. Với $b < 2$, giao là tập rỗng. Với $b = 2$, giao là điểm $(1, 0, 0)$. Với $2 < b < 4$, giao là một đường cong đóng. Với $b = 4$, giao là điểm $(-1, 0, 0)$, và với $b > 4$, giao lại là tập rỗng, khi đó mặt cầu nằm bên trong mặt trụ. Hai mặt hoành với nhau với mọi $b$ trừ $2 = |1 - 3|$ và $4 = |1 + 3|$.
3. Các bản đồ của $X$ và $S$ cho các bản đồ của $X \times S$ với giá trị trong $\mathbb{H}^m \times \mathbb{R}^p$, và đây là một nửa không gian. Nếu $S$ có biên thì tích sẽ có các góc tại các điểm của $\partial X \times \partial S$.
:::

::: answer chk:trnv-approximation
1. Pháp tuyến tại $y \in S^{n-1}$ là đường thẳng đi qua $\mathbf{0}$ và $y$. Các đoạn có thể đi vào trong đến tận $\mathbf{0}$, không kể điểm này, và đi ra ngoài không giới hạn. Vậy có thể lấy $U = \mathbb{R}^n \setminus \{\mathbf{0}\}$, với $\rho(u) = u/|u|$. Đây là tập lớn nhất. Điểm $\mathbf{0}$ nằm trên pháp tuyến của mọi điểm $y$, trong khi $\rho$ chỉ có thể nhận một giá trị tại đó.
2. Hàm bậc thang trơn làm cho $H'$ là hằng theo $t$ khi $t \leq 1/3$ và khi $t \geq 2/3$. Vậy $H'$ trơn ở gần tập đóng $X \times ((-\infty, 0] \cup [1, \infty))$, nơi $f_0$ và $f_1$ phải được giữ nguyên.
3. Bổ đề áp dụng được nếu $E$ đơn ánh trên $C$, tức là áp dụng được cho đúng các khoảng có độ dài nhỏ hơn $2\pi$.
:::

::: answer chk:trnv-theorem
1. Nếu $\dim X < \operatorname{codim} Z$ thì một ánh xạ hoành không gặp $Z$. Vậy $f$ đồng luân với một ánh xạ ở gần nó có ảnh không gặp $Z$.
2. Tại một không điểm của $\gamma$, đạo hàm của $\gamma^2$ là $2\gamma \, d\gamma = 0$. Vậy ở đó $dG$ không có phần nào đến từ phép đẩy, và nó bằng $df_x$ theo các hướng của $X$. Khi thay $\gamma^2$ bằng $\gamma$, điều này vẫn đúng, vì $\gamma \geq 0$ đạt cực tiểu tại các không điểm của nó; nhưng trên $\partial X$ một cực tiểu không làm cho đạo hàm bằng $0$, và việc lấy bình phương loại bỏ trường hợp này.
3. Theo @cor:trnv-smooth-homotopy, có một đồng luân trơn từ $f$ đến $g$. Trên $M \times [0, 1]$, ánh xạ biên của nó được cho bởi $f$ và $g$, và cả hai hoành với $Z$. Bây giờ @cor:trnv-fixed-boundary thay đổi nó ở bên trong.
:::

::: answer chk:trnv-complement
1. Đối chiều của $L$ là $n - 1$. Với $n = 1$, phần bù là tập rỗng, và với $n = 2$, nó có hai thành phần. Với $n \geq 3$, nó liên thông. Với $n = 3$, nhóm cơ bản của nó là $\mathbb{Z}$, vì nó co rút được về một đường tròn quanh $L$. Với $n \geq 4$, nó đơn liên.
2. Phần bù của một tập đóng là tập mở, nên $M \setminus Z$ là một đa tạp và các thay đổi nhỏ vẫn ở trong đó. Ngoài ra, @thm:trnv-extension cần $Z$ đóng để biết rằng một ánh xạ không gặp $Z$ trên $C$ thì tốt ở gần $C$.
3. Một phép tịnh tiến di chuyển mọi điểm như nhau. Với $N = \mathbb{R}^n$, ta có $f(x) + \mathbf{a} = f(y) + \mathbf{a}$ khi và chỉ khi $f(x) = f(y)$, nên không có điểm kép nào biến mất.
:::

::: answer chk:trnv-stability
1. Không. Với ánh xạ đồng nhất của đường tròn, các ánh xạ $g_n(x) = x + \tfrac2n \sin nx$ có $d_0(f, g_n) \leq 2/n$, và chúng không phải là phép dìm.
2. Chứng minh dùng việc $g(M_0)$ mở trong $N_0$. Tại một điểm biên, điều này có thể sai. Với đĩa đóng, các ánh xạ $x \mapsto (1 - \varepsilon) x$ gần ánh xạ đồng nhất tùy ý, và chúng không phải là toàn ánh.
3. Có. Số $0$ là một giá trị chính quy của $g$ khi và chỉ khi $g \pitchfork \{0\}$, và $\{0\}$ là một đa tạp con đóng của $\mathbb{R}$.
:::

::: answer chk:trnv-jets
1. $2 + \binom{4}{2} = 8$. Các tọa độ là $x_1$, $x_2$, giá trị $y$, hai đạo hàm cấp một và ba đạo hàm cấp hai.
2. Đó là tập mà ở đó cả hai tọa độ đạo hàm bằng $0$. Tập này đóng, và đối chiều của nó là $2$. Đường tròn có số chiều $1$, nên một 2-jet hoành không gặp tập này. Các hàm trên đường tròn không có điểm như vậy tạo thành một tập mở và trù mật.
3. Một phép đẩy hằng thay đổi giá trị của $f$ mà không thay đổi các đạo hàm cấp một. Vậy $(x, p) \mapsto j^1 f_p(x)$ không phải là một phép ngập, và họ này không đạt tới mọi 1-jet ở gần $j^1 f(x)$.
:::

::: answer chk:trnv-generic
1. Đối chiều là $(3 - 1)(3 - 1) = 4 > 3$. Vậy một ánh xạ ở vị trí tổng quát không có điểm nào có hạng $1$.
2. Với $(x, y^2 + xy)$, ta có $g_y = 0$ và $g_{yy} = 2$, nên $\mathbf{0}$ là một điểm gấp. Với $(x, y^4 + xy)$, ta có $g_{xy} = 1$ và $g_{yy} = g_{yyy} = 0$. Ở đây 1-jet hoành, nhưng điểm này không phải là điểm gấp mà cũng không phải là điểm lùi. Với $(x, y^3)$, ta có $g_{xy} = g_{yy} = 0$, nên 1-jet không hoành, và điểm này không thuộc loại nào trong hai loại.
3. Đó là các điểm gấp. Hạt nhân tại một điểm của xích đạo là phương $z$, còn xích đạo nằm ngang, nên hạt nhân không tiếp xúc với xích đạo. Ở đó 1-jet hoành: ở gần $(1, 0, 0)$, ánh xạ là $(y, z) \mapsto (y, \sqrt{1 - y^2 - z^2})$, sai khác thứ tự của các tọa độ, và đạo hàm cấp hai của nó theo $z$ bằng $-1$ tại điểm này. Nhờ các phép quay quanh trục $z$, điều này đúng trên toàn bộ xích đạo.
:::

::: answer chk:trnv-computing
1. Với hai đường tròn tiếp xúc nhau, câu trả lời là "không quyết định được" với mỗi $w$. Một phép đẩy đưa hai tâm lại gần nhau cho hai giao điểm được chứng nhận. Một phép đẩy ra xa cho một danh sách rỗng, và điều này chứng minh rằng hai đường tròn không gặp nhau.
2. Một không điểm trên cạnh của $B$ không bao giờ nằm ở phần trong của $B$, nên không có chứng chỉ nào cho $B$ tìm được nó. Trong $B'$, nó là một điểm trong.
3. Ánh xạ $F$ thay đổi không quá $2 \cdot 10^{-4} \leq \mu$ ở mỗi thành phần, và mỗi đạo hàm riêng thay đổi không quá $10^{-4}$. Vậy cặp đường cong này cũng có đúng 6 giao điểm, và hai đường cong hoành với nhau.
:::

::: answer chk:trnv-g29-link
1. Ở đây $g_y = 4y^3 + x + 2\varepsilon y$, $g_{yy} = 12y^2 + 2\varepsilon$, $g_{yyy} = 24y$ và $g_{xy} = 1$. Với $\varepsilon > 0$, ta có $g_{yy} > 0$, nên chỉ có các điểm gấp. Với $\varepsilon < 0$, có hai điểm lùi, tại $y = \pm\sqrt{-\varepsilon/6}$, nơi $g_{yyy} \neq 0$. Mọi điểm kỳ dị khác là điểm gấp.
:::

## Bài tập

::: solution exr:trnv-line-plane
Các không gian tiếp xúc là $\mathbb{R}\mathbf{v}$ và $\{ \mathbf{w} : \mathbf{a} \cdot \mathbf{w} = 0 \}$. Chúng sinh ra $\mathbb{R}^3$ khi và chỉ khi $\mathbf{a} \cdot \mathbf{v} \neq 0$. Nếu $\mathbf{a} \cdot \mathbf{v} = 0$ thì $\mathbf{a} \cdot (\mathbf{p} + t\mathbf{v})$ không phụ thuộc vào $t$. Vậy hoặc đường thẳng nằm trong $E$ và không hoành với $E$, hoặc nó không gặp $E$ và hoành với $E$.

Với hai đường thẳng, các không gian tiếp xúc sinh ra nhiều nhất là một mặt phẳng. Vậy hai đường thẳng hoành với nhau khi và chỉ khi chúng không có điểm chung.
:::

::: solution exr:trnv-diagonal
Một điểm chung là $(x, x)$ với $f(x) = x$. Các không gian tiếp xúc ở đó sinh bởi $(1, f'(x))$ và $(1, 1)$. Chúng sinh ra $\mathbb{R}^2$ khi và chỉ khi $f'(x) \neq 1$.

Với $f(x) = x^2 + c$, một điểm xấu có $2x = 1$ và $x = x^2 + c$, nên $x = 1/2$ và $c = 1/4$. Đồ thị hoành với đường chéo khi và chỉ khi $c \neq 1/4$. Với $c < 1/4$, có hai điểm bất động, và với $c > 1/4$, không có điểm bất động nào.
:::

::: solution exr:trnv-subspaces
Không gian tiếp xúc của một không gian con tuyến tính tại mỗi điểm của nó là chính không gian con đó. Điểm $\mathbf{0}$ là điểm chung của $V$ và $W$, nên tính hoành kéo theo $V + W = \mathbb{R}^n$. Ngược lại, nếu $V + W = \mathbb{R}^n$ thì điều kiện đúng tại mỗi điểm chung.

Hai không gian con affine có điểm chung khi và chỉ khi $\mathbf{q} - \mathbf{p} \in V + W$. Vậy chúng hoành với nhau khi và chỉ khi $V + W = \mathbb{R}^n$ hoặc $\mathbf{q} - \mathbf{p} \notin V + W$. Trong trường hợp thứ hai, chúng rời nhau.
:::

::: solution exr:trnv-sphere-hyperboloid
Các vectơ pháp tuyến tại một điểm chung là $(x, y, z)$ và $(x, y, -z)$. Chúng song song khi và chỉ khi $z = 0$ hoặc $x = y = 0$. Mặt hypeboloit không có điểm nào với $x = y = 0$. Nếu $z = 0$ thì $x^2 + y^2 = 1$, và điểm này nằm trên mặt cầu khi và chỉ khi $r = 1$. Vậy hai mặt hoành với nhau khi và chỉ khi $r \neq 1$.

Trên giao của hai mặt, $x^2 + y^2 = 1 + z^2$ và $1 + 2z^2 = r^2$. Với $r < 1$, giao là tập rỗng. Với $r = 1$, giao là đường tròn $x^2 + y^2 = 1$, $z = 0$, nơi hai mặt tiếp xúc nhau. Với $r > 1$, giao là hai đường tròn ở các độ cao $z = \pm\sqrt{(r^2 - 1)/2}$.
:::

::: solution exr:trnv-lean-dimension
Mathlib có công thức số chiều cho tổng và giao của hai không gian con. Ta thay giả thiết vào công thức đó.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

example {n : ℕ} (V W : Submodule ℝ (Fin n → ℝ)) (h : V ⊔ W = ⊤) :
    Module.finrank ℝ ↥(V ⊓ W) + n = Module.finrank ℝ V + Module.finrank ℝ W := by
  have key := Submodule.finrank_sup_add_finrank_inf_eq V W
  rw [h, finrank_top, Module.finrank_fin_fun] at key
  omega
```

Viết theo đối chiều, công thức nói rằng $\operatorname{codim}(V \cap W) = \operatorname{codim} V + \operatorname{codim} W$. Đây là trường hợp tuyến tính của @thm:trnv-preimage-boundary.
:::

::: solution exr:trnv-near-homotopic
1. Cho $\rho \colon U \to N$ là phép co rút của @lem:trnv-retraction. Hàm đưa $y \in N$ tới khoảng cách từ $y$ đến tập đóng $\mathbb{R}^K \setminus U$ là liên tục và dương, nên nó có giá trị nhỏ nhất $\varepsilon > 0$ trên tập compact $N$. (Nếu $U = \mathbb{R}^K$, lấy $\varepsilon = 1$.) Cho $|f(x) - g(x)| < \varepsilon$. Các điểm $(1 - t) f(x) + t g(x)$ cách $f(x)$ một khoảng nhỏ hơn $\varepsilon$, nên chúng nằm trong $U$. Vậy $H(x, t) = \rho((1 - t) f(x) + t g(x))$ là một đồng luân từ $f$ đến $g$. Nếu $f(x) = g(x)$ thì $H(x, t) = \rho(f(x)) = f(x)$. Nếu $f$ và $g$ trơn thì $H(x, h(t))$ trơn trên $X \times \mathbb{R}$, với hàm bậc thang trơn $h$ của @lem:pou-step.
2. Với $S^n$, lấy $U = \mathbb{R}^{n+1} \setminus \{\mathbf{0}\}$ và $\rho(u) = u/|u|$. Nếu $|f(x) - g(x)| < 2$ thì $f(x)$ và $g(x)$ không đối tâm nhau. Vậy đoạn thẳng nối chúng không chứa $\mathbf{0}$, và $H$ được xác định. Khoảng cách giữa hai điểm của $S^1$ không vượt quá $2$. Vì vậy, nếu một số $\varepsilon > 2$ dùng được thì mọi ánh xạ vào $S^1$ sẽ đồng luân với nhau. Nhưng ánh xạ đồng nhất của $S^1$ có bậc $1$ và một ánh xạ hằng có bậc $0$, nên chúng không đồng luân với nhau (@prop:fgrp-circle-classes).
:::

::: solution exr:trnv-composite
Cho $f(x) \in Z$, tức là $g(f(x)) = c$. Ánh xạ tuyến tính $dg$ tại $f(x)$ là toàn ánh với hạt nhân $T_{f(x)}Z$. Với một ánh xạ tuyến tính toàn ánh $A \colon V \to W$ và một không gian con $V' \subseteq V$, ta có $A(V') = W$ khi và chỉ khi $V' + \ker A = V$. Với $V' = df_x(T_xM)$, điều này nói rằng $d(g \circ f)_x$ là toàn ánh khi và chỉ khi $df_x(T_xM) + T_{f(x)}Z = T_{f(x)}N$. Các điểm $x$ với $f(x) \in Z$ chính là các điểm với $(g \circ f)(x) = c$. Vậy hai điều kiện là một.
:::

::: solution exr:trnv-special-linear
Đạo hàm của $\det$ tại một ma trận khả nghịch $A$ là $B \mapsto \det(A) \operatorname{tr}(A^{-1}B)$. Vậy $SL(n, \mathbb{R})$ là tập mức của giá trị chính quy $1$, và không gian tiếp xúc của nó tại $A$ là $\{ B : \operatorname{tr}(A^{-1}B) = 0 \}$, có đối chiều $1$. Cho $A \in V \cap SL(n, \mathbb{R})$. Ma trận $B = A$ nằm trong $V$, tức là nằm trong không gian tiếp xúc của $V$ tại $A$, và $\operatorname{tr}(A^{-1}A) = n \neq 0$. Vậy $V$ không nằm trong không gian tiếp xúc của $SL(n, \mathbb{R})$, và hai không gian này sinh ra toàn bộ không gian các ma trận.

Theo @thm:trnv-preimage-boundary, giao là tập rỗng hoặc có số chiều $\dim V - 1$. Với các ma trận đường chéo, số chiều này là $n - 1$, và $I$ là một điểm chung. Với các ma trận phản đối xứng, số chiều này là $\tfrac12 n(n - 1) - 1$. Nếu $n$ lẻ thì $\det A = \det(-A^{\mathsf T}) = -\det A$, nên $\det A = 0$ và giao là tập rỗng. Nếu $n$ chẵn, ma trận khối với các khối $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ trên đường chéo là phản đối xứng và có định thức $1$.
:::

::: solution exr:trnv-sphere-off
Theo @thm:trnv-whitney-approximation, ánh xạ đã cho đồng luân với một ánh xạ trơn, và theo @thm:trnv-homotopy, ánh xạ trơn này đồng luân với một ánh xạ $g \pitchfork Z$. Vì $k < c$, ánh xạ $g$ không gặp $Z$.

Cho $k + 1 < c$ và cho $f_0, f_1 \colon S^k \to N \setminus Z$ đồng luân với nhau trong $N$. Vì $Z$ đóng, $N \setminus Z$ là một đa tạp, và trong đó $f_0$ và $f_1$ đồng luân với các ánh xạ trơn. Vậy ta có thể giả sử chúng trơn. Theo @cor:trnv-smooth-homotopy, trong $N$ có một đồng luân trơn $G$ từ $f_0$ đến $f_1$. Ta xem nó như một ánh xạ trên đa tạp $X = S^k \times [0, 1]$. Ánh xạ biên của nó không gặp $Z$, nên hoành với $Z$. Theo @cor:trnv-fixed-boundary, trên $X$ có một ánh xạ $G' \pitchfork Z$ với cùng ánh xạ biên. Vì $\dim X = k + 1 < c$, ánh xạ $G'$ không gặp $Z$. Đây là một đồng luân từ $f_0$ đến $f_1$ trong $N \setminus Z$.
:::

::: solution exr:trnv-sphere-null
Theo @thm:trnv-whitney-approximation, ta có thể giả sử ánh xạ $f \colon S^k \to S^n$ trơn. Vì $k < n$, mọi điểm của $S^k$ đều là điểm tới hạn. Theo định lý Sard (@thm:pou-sard), $f(S^k)$ có độ đo không, nên có một điểm $q \in S^n$ nằm ngoài tập này. Phép chiếu nổi từ $q$ là một phép đồng phôi $S^n \setminus \{q\} \to \mathbb{R}^n$. Trong $\mathbb{R}^n$, ánh xạ $t \mapsto (1 - t) u$ đưa mỗi điểm $u$ về $\mathbf{0}$. Vậy $f$ đồng luân với một ánh xạ hằng trong $S^n \setminus \{q\}$.

Bước đầu tiên là cần thiết. Một ánh xạ liên tục $S^k \to S^n$ có thể là toàn ánh, như các đường cong Peano cho thấy.
:::

::: solution exr:trnv-compute-cubic
1. Phương trình có ba nghiệm khi và chỉ khi $4a^3 + 27b^2 < 0$, tức là khi $a = -u$ với $u > 0$ và $|b| < 2u^{3/2}/\sqrt{27}$. Với $u \leq c \leq 27/4$, ta có $2u^{3/2}/\sqrt{27} \leq c$, nên miền này nằm trong hình vuông. Diện tích của nó là
$$ \int_0^c \frac{4 u^{3/2}}{\sqrt{27}} \, du = \frac{8 \, c^{5/2}}{5 \sqrt{27}} . $$
Hình vuông có diện tích $4c^2$. Vậy tỉ lệ là $\dfrac{2 \sqrt c}{5\sqrt{27}} \approx 0.0770 \sqrt c$.
2. Hàm `ShareOfThree` trong `examples/G9/transversality/cubic.go` làm việc này. Hàm $y^3 + ay + b$ có ba nghiệm khi và chỉ khi $a < 0$ và nó dương tại $-\sqrt{-a/3}$ và âm tại $\sqrt{-a/3}$. Bảng sau cho kết quả một lần chạy với $1000$ cặp cho mỗi $c$. Không có cặp nào cho kết quả trái với dấu của $4a^3 + 27b^2$. Ba lần chạy dùng cùng các số ngẫu nhiên, nên các sai số của chúng lệch về cùng một phía. Độ lệch chuẩn của các tỉ lệ đếm được là $0.006$, $0.008$ và $0.011$.

| $c$ | ba nghiệm | tỉ lệ dự đoán |
| --- | --- | --- |
| $1/4$ | $0.049$ | $0.0385$ |
| $1$ | $0.097$ | $0.0770$ |
| $4$ | $0.178$ | $0.1540$ |

3. Các nghiệm là các nghịch ảnh của $(-a, -b)$ qua $(x, y) \mapsto (x, y^3 - xy)$, ánh xạ của @ex:trnv-cusp. Có nghiệm kép nghĩa là $(-a, -b)$ nằm trên ảnh của $S(f)$, một tập các giá trị tới hạn. Theo định lý Sard (@thm:pou-sard), tập này có độ đo không, nên một cặp ngẫu nhiên nằm ngoài nó với xác suất $1$.
:::

::: solution exr:trnv-noncompact
Cho $\beta \colon \mathbb{R} \to [0, 1]$ là một hàm trơn với $\beta(0) = 1$ và $\beta(x) = 0$ khi $|x| \geq 1$. Đặt $q(x) = 1/(1 + x^2)$ và $g_n(x) = (x, \, q(x)(1 - \beta(x - n)))$. Thành phần thứ hai không âm, và nó bằng $0$ tại $x = n$. Vậy đạo hàm của nó ở đó bằng $0$, và $g_n$ không hoành với trục $x$ tại $n$. Hiệu $g_n - f$ có thành phần thứ hai là $-q(x) \beta(x - n)$, và thành phần này bằng $0$ bên ngoài $[n - 1, n + 1]$. Vì $q$ và $q'$ tiến tới $0$ ở vô cực và $\beta$, $\beta'$ bị chặn, hiệu này và đạo hàm của nó hội tụ đều đến $0$.

Vậy tập các ánh xạ hoành với tập đóng $Z$ không mở, dù ta dùng các cận đều trên các tập compact hay dùng một cận đều trên $\mathbb{R}$. Đặt $\delta(x) = q(x)/2$. Nếu $|g - f| < \delta$ thì thành phần thứ hai của $g$ lớn hơn $q/2 > 0$. Vậy $g$ không gặp $Z$ và hoành với $Z$.
:::

::: solution exr:trnv-embeddings-open
1. Trước hết, $|g'(t)| > 1 - 2/\pi > 0$, nên $g$ xác định một phép dìm. Cho $s < t$ là các tham số của hai điểm khác nhau. Ta có thể giả sử $d = t - s \in (0, \pi]$, bằng cách cộng một chu kỳ vào một trong hai tham số và đổi tên chúng. Khi đó $|\gamma(t) - \gamma(s)| = 2 \sin(d/2) \geq 2d/\pi$, vì hàm sin lõm trên $[0, \pi/2]$. Với $u = g - \gamma$, ta có $|u(t) - u(s)| \leq \int_s^t |u'| < 2d/\pi$. Vậy $g(t) - g(s) \neq \mathbf{0}$. Một phép dìm đơn ánh của đường tròn compact là một phép nhúng.
2. Cho $c > 2/\pi$. Chọn một hàm trơn $\lambda$ có chu kỳ $2\pi$, với $|\lambda| \leq c$, có tích phân $2$ trên $[0, \pi]$ và tích phân $-2$ trên $[\pi, 2\pi]$. Điều này làm được vì $c\pi > 2$: lấy một hằng số nằm giữa $2/\pi$ và $c$ trên phần lớn khoảng $[0, \pi]$, cho hàm giảm trơn về $0$ ở gần hai đầu khoảng, và lấy số đối trên $[\pi, 2\pi]$. Đặt $g(t) = \gamma(t) + \bigl( \int_0^t \lambda, \, 0 \bigr)$. Ánh xạ này có chu kỳ $2\pi$ và $|g' - \gamma'| \leq c$. Nhưng $g(0) = (1, 0)$ và $g(\pi) = (-1 + 2, 0) = (1, 0)$, nên $g$ không đơn ánh.
3. *Số $a$.* Nếu không có số nào như vậy thì có $x_j \neq y_j$ với $|f(x_j) - f(y_j)|/|x_j - y_j| \to 0$. Sau khi chuyển sang một dãy con, $x_j \to x$ và $y_j \to y$. Khi đó $f(x) = f(y)$, nên $x = y$. Như trong @eq:trnv-difference-quotient, trong một bản đồ các thương tiến tới $|df_x(u)|$ với một vectơ $u \neq \mathbf{0}$, sai khác một nhân tử bị chặn dưới bởi một số dương. Vậy $df_x(u) = \mathbf{0}$, mâu thuẫn. *Số $C$.* Lấy hữu hạn bản đồ có ảnh chứa các quả cầu đóng $\overline{B_i}$ sao cho các quả cầu mở phủ $M$. Nhờ số Lebesgue, có một $\eta > 0$ sao cho hai điểm của $M$ với $|x - y| < \eta$ nằm trong cùng một quả cầu. *Ở gần đường chéo:* nếu $|x - y| < \eta$, lấy tích phân đạo hàm của $u$ dọc theo đoạn thẳng trong quả cầu. Đạo hàm này không vượt quá một hằng số nhân với $d_1(f, g)$, và khoảng cách trong bản đồ không vượt quá một hằng số nhân với $|x - y|$. *Ở xa đường chéo:* nếu $|x - y| \geq \eta$ thì $|u(x) - u(y)| \leq 2 d_1(f, g) \leq (2/\eta) \, d_1(f, g) \, |x - y|$. Hằng số lớn hơn trong hai hằng số là $C$. Bây giờ cho $d_1(f, g) < \delta = a/(2C)$. Khi đó $|g(x) - g(y)| \geq (a - a/2)|x - y|$, nên $g$ đơn ánh. Với một đường cong trong $M$ đi qua $x$ với vận tốc $v$, cùng ước lượng đó cho $|dg_x(v)| \geq (a/2)|v|$. Vậy $g$ là một phép dìm đơn ánh, và là một phép nhúng.
:::

::: solution exr:trnv-symmetric-rank
Cho $A_0$ đối xứng có hạng $i$. Ảnh của $A_0$ là phần bù trực giao của $\ker A_0$. Trong một cơ sở trực chuẩn có $n - i$ vectơ cuối sinh ra $\ker A_0$, ma trận $A_0$ có các khối $P_0$, $0$, $0$, $0$ với một ma trận đối xứng khả nghịch $P_0$ cỡ $i$. Một phép đổi sang cơ sở trực chuẩn khác là một đẳng cấu tuyến tính của không gian các ma trận đối xứng, và nó giữ nguyên hạng. Với một ma trận đối xứng $A$ gần $A_0$, viết các khối của nó là $P$, $Q$, $Q^{\mathsf T}$, $S$. Theo @eq:trnv-block, hạng bằng $i$ khi và chỉ khi
$$ \Psi(A) = S - Q^{\mathsf T} P^{-1} Q = 0 . $$
Ma trận $\Psi(A)$ đối xứng cỡ $n - i$, và $\Psi$ là một phép ngập vào không gian các ma trận này, vì $S$ thay đổi tự do. Không gian này có số chiều $\tfrac12(n - i)(n - i + 1)$, và đó là đối chiều cần tìm.

Tại $A_0$ ta có $Q = 0$, nên đạo hàm của $\Psi$ đưa $B$ tới khối của nó ở vị trí của $S$. Hạt nhân của đạo hàm này gồm các ma trận đối xứng $B$ có khối đó bằng $0$. Điều này nói rằng $\mathbf{v}^{\mathsf T} B \mathbf{w} = 0$ với mọi $\mathbf{v}, \mathbf{w} \in \ker A_0$.

Các đối chiều ứng với hạt nhân có số chiều $1$, $2$, $3$ là $1$, $3$, $6$. Một họ một hoặc hai tham số hoành với tất cả các đa tạp con này chỉ có các ma trận mà hạt nhân có số chiều không vượt quá $1$. Trong một họ ba tham số, một hạt nhân có số chiều $2$ có thể xuất hiện tại các điểm cô lập và vẫn còn ở đó sau một phép đẩy.
:::

::: solution exr:trnv-distinct-values
Ta gọi các hàm của bài tập là các hàm tốt.

*Tính trù mật.* Theo @cor:trnv-generic, ở gần một hàm cho trước có một hàm $f$ với ma trận Hesse khả nghịch tại các điểm tới hạn $p_1, \dots, p_l$ của nó. Chọn các hàm trơn $\beta_i \geq 0$ có giá rời nhau, với $\beta_i = 1$ trên một lân cận $V_i$ của $p_i$. Đặt $f_{\mathbf{c}} = f + \sum c_i \beta_i$. Trên tập compact $M \setminus \bigcup V_i$, vi phân $df$ không có không điểm. Vậy khi $|\mathbf{c}|$ đủ nhỏ, vi phân của $f_{\mathbf{c}}$ cũng không có không điểm ở đó. Trên $V_i$ ta có $df_{\mathbf{c}} = df$. Vậy $f_{\mathbf{c}}$ có cùng các điểm tới hạn với cùng các ma trận Hesse, và các giá trị là $f(p_i) + c_i$. Có các $\mathbf{c}$ nhỏ tùy ý mà với chúng các giá trị này đôi một khác nhau. Khi $\mathbf{c} \to \mathbf{0}$, ta có $d_q(f_{\mathbf{c}}, f) \to 0$ với mỗi $q$.

*Tính mở.* Cho $f$ là một hàm tốt. Quanh mỗi $p_i$, lấy một bản đồ và trong đó một quả cầu đóng nhỏ $K_i$ có tâm $p_i$, sao cho ma trận $A = \operatorname{Hess} f(p_i)$ thỏa mãn $|\operatorname{Hess} f(x) - A| \leq \tfrac14 |A^{-1}|^{-1}$ trên $K_i$, theo chuẩn toán tử. Nếu $d_2(f, g)$ nhỏ thì $|\operatorname{Hess} g(x) - A| \leq \tfrac12 |A^{-1}|^{-1}$ trên $K_i$. Theo định lý giá trị trung bình, $|\nabla g(x) - \nabla g(y) - A(x - y)| \leq \tfrac12 |A^{-1}|^{-1} |x - y|$, và $|A(x - y)| \geq |A^{-1}|^{-1}|x - y|$. Vậy $\nabla g$ đơn ánh trên $K_i$, và $g$ có nhiều nhất một điểm tới hạn trong $K_i$. Ma trận Hesse của $g$ ở đó khả nghịch. Phần của $M$ nằm ngoài phần trong của các $K_i$ là một tập compact, và vi phân $df$ không có không điểm trên đó, nên $dg$ cũng không có không điểm ở đó khi $d_1(f, g)$ đủ nhỏ. Chọn các $K_i$ đủ nhỏ để các khoảng $f(K_i)$ rời nhau. Khi $d_0(f, g)$ đủ nhỏ, các tập $g(K_i)$ cũng rời nhau. Vậy các điểm tới hạn khác nhau của $g$ có các giá trị khác nhau.
:::

::: solution exr:trnv-circle-maps
Gọi $f$ là tốt nếu nó thỏa mãn điều kiện. Ở gần mỗi ánh xạ có một ánh xạ tốt. Trước hết, @thm:trnv-jet cho $L_0(S^1, S^1)$, tập này có đối chiều $1$, cho một ánh xạ ở gần có đạo hàm cấp hai khác $0$ tại mỗi điểm tới hạn. Sau đó ta làm cho các giá trị khác nhau như trong lời giải của @exr:trnv-distinct-values. Nếu $f$ ổn định thì $f = \psi \circ g \circ \varphi$ với một ánh xạ tốt $g$ và các vi phôi $\psi$, $\varphi$. Các điểm tới hạn của $f$ là các điểm $\varphi^{-1}(q)$ với $q$ là điểm tới hạn của $g$. Theo quy tắc dây chuyền, $f'' \neq 0$ ở đó, vì các số hạng chứa $g'(q) = 0$ triệt tiêu. Các giá trị là $\psi(g(q))$, và chúng đôi một khác nhau. Vậy $f$ tốt.

Bây giờ cho $f$ tốt và cho $g$ gần $f$.

*Không có điểm tới hạn.* Cho $F, G \colon \mathbb{R} \to \mathbb{R}$ là các phép nâng, với $F(x + 2\pi) = F(x) + 2\pi d$. Các đạo hàm $F'$ và $G'$ không có không điểm và có cùng dấu. Các ánh xạ $f$ và $g$ có cùng bậc $d$, vì các ánh xạ gần nhau thì đồng luân với nhau (@exr:trnv-near-homotopic). Ở đây $d \neq 0$, vì $F$ đơn điệu ngặt. Vậy $F$ và $G$ là các vi phôi của $\mathbb{R}$. Đặt $\Phi = F^{-1} \circ G$. Khi đó $F(\Phi(x) + 2\pi) = G(x) + 2\pi d = G(x + 2\pi)$, nên $\Phi(x + 2\pi) = \Phi(x) + 2\pi$. Do đó $\Phi$ xác định một vi phôi $\varphi$ của $S^1$ với $g = f \circ \varphi$.

*Có điểm tới hạn.* Cho $p_1, \dots, p_l$ là các điểm tới hạn của $f$ theo thứ tự vòng tròn. Theo chứng minh của @exr:trnv-distinct-values, $g$ có nhiều nhất một điểm tới hạn ở gần mỗi $p_i$ và không có điểm tới hạn nào khác. Vì $f'$ đổi dấu tại $p_i$, $g'$ cũng đổi dấu ở gần $p_i$. Vậy có đúng một điểm tới hạn $q_i$ của $g$ ở gần $p_i$. Các giá trị $w_i = g(q_i)$ gần các điểm khác nhau $v_i = f(p_i)$, nên chúng có cùng thứ tự vòng tròn trên $S^1$. Có một vi phôi $\psi$ của $S^1$ gần ánh xạ đồng nhất với $\psi(v_i) = w_i$ với mọi $i$: ta di chuyển các điểm $v_i$ bên trong các cung nhỏ rời nhau. Ta thay $f$ bằng $\psi \circ f$ và có thể giả sử $v_i = w_i$.

Chọn các phép nâng $F$ và $G$ gần nhau. Khi đó $F(p_i) = G(q_i)$, vì cả hai là các điểm nâng của $v_i$ và gần nhau. Trên cung từ $p_i$ đến $p_{i+1}$, hàm $F$ đơn điệu ngặt, và $G$ cũng vậy trên cung từ $q_i$ đến $q_{i+1}$, với cùng các giá trị ở hai đầu. Cho $\varphi$ là $F^{-1} \circ G$ trên mỗi cung, với ánh xạ ngược của hạn chế của $F$. Các ánh xạ này ghép lại thành một phép đồng phôi $\varphi$ của $S^1$ với $f \circ \varphi = g$. Nó trơn với $\varphi' > 0$ bên trong các cung. Ở gần $p_i$, theo công thức Taylor, ta có $F(x) = v \pm (x - p_i)^2 k(x)$ với một hàm trơn $k > 0$, nên $F = v \pm u^2$ với tọa độ trơn $u = (x - p_i)\sqrt{k(x)}$. Tương tự, $G = v \pm w^2$ ở gần $q_i$ với một tọa độ $w$, và với cùng dấu đó, vì các đạo hàm cấp hai gần nhau. Ánh xạ $\varphi$ giữ nguyên các phía của điểm tới hạn, nên nó được cho bởi $u = w$. Do đó $\varphi$ cũng trơn với $\varphi' > 0$ tại $q_i$. Vậy $g = f \circ \varphi$ với một vi phôi $\varphi$, và $f$ ổn định.
:::

::: solution exr:trnv-triple-points
*Họ ánh xạ.* Cho $j \colon S \to \mathbb{R}^a$ là một phép nhúng, và cho $\mathcal{P}$ là không gian các ánh xạ đa thức $\mathbb{R}^a \to \mathbb{R}^3$ có bậc không vượt quá $3$. Đặt $g_p = f + p \circ j$. Theo @thm:trnv-stability, khi $p$ đủ nhỏ, đây là một phép dìm ở gần $f$ theo mọi khoảng cách $d_q$.

*Các giá trị tại những điểm khác nhau.* Cho $u_1, \dots, u_4 \in \mathbb{R}^a$ đôi một khác nhau. Với mỗi $i$, có một đa thức bậc không vượt quá $3$ bằng $1$ tại $u_i$ và bằng $0$ tại ba điểm còn lại. Đa thức này là tích của ba hàm affine. Mỗi hàm bằng $1$ tại $u_i$ và bằng $0$ tại một điểm khác. Vậy $p \mapsto (p(u_1), \dots, p(u_4))$ là toàn ánh lên $(\mathbb{R}^3)^4$. Điều này cũng đúng với hai và với ba điểm.

*Tính hoành.* Gọi $S^{(k)}$ là đa tạp các bộ $k$ điểm đôi một khác nhau của $S$, có số chiều $2k$. Ánh xạ $(x_1, \dots, x_k, p) \mapsto (g_p(x_1), \dots, g_p(x_k))$ từ $S^{(k)} \times \mathcal{P}$ vào $(\mathbb{R}^3)^k$ là một phép ngập khi $k \leq 4$. Vậy theo @thm:trnv-parametric, với hầu hết mọi $p$, ánh xạ $S^{(k)} \to (\mathbb{R}^3)^k$ hoành với $\Delta_k = \{ (y, \dots, y) \}$ với $k = 2, 3, 4$. Đối chiều của $\Delta_k$ là $3(k - 1)$. Cố định một $p$ nhỏ như vậy và đặt $g = g_p$.

*Bốn điểm.* Ở đây $8 < 9$, nên không có bộ bốn điểm nào.

*Tính compact.* Vì $g$ là một phép dìm, mỗi điểm của $S$ có một lân cận mà trên đó $g$ đơn ánh. Nhờ số Lebesgue, có một $\eta > 0$ sao cho $g(x) = g(y)$ và $x \neq y$ kéo theo khoảng cách giữa $x$ và $y$ ít nhất là $\eta$. Vậy tập $W_k$ các bộ trong $S^{(k)}$ có các giá trị bằng nhau là tập đóng trong tích của $k$ bản sao của $S$, và nó compact.

*Ba điểm.* Số chiều của $S^{(3)}$ là $6$, bằng đối chiều của $\Delta_3$. Vậy $W_3$ là một đa tạp compact có số chiều $0$, tức là một tập hữu hạn.

*Hai điểm.* Tập $W_2$ là một đa tạp con compact có số chiều $4 - 3 = 1$. Tại $(x, y) \in W_2$, tính hoành nói rằng các vectơ $(dg_x(v), dg_y(w))$ và $(z, z)$ sinh ra $\mathbb{R}^3 \times \mathbb{R}^3$. Qua ánh xạ $(a, b) \mapsto a - b$, là toàn ánh với hạt nhân $T\Delta_2$, điều này nói rằng $dg_x(T_xS) + dg_y(T_yS) = \mathbb{R}^3$. Vậy hai mặt phẳng tiếp xúc khác nhau, và hai mảnh cắt nhau theo một góc.
:::

::: solution exr:trnv-cusp-form
*Chuẩn bị.* Ta thay tọa độ $Y$ ở đích bằng $Y - g_x(\mathbf{0}) X$. Khi đó $g_x(\mathbf{0}) = 0$, và các điều kiện $g_y = g_{yy} = 0$, $g_{xy} \neq 0$, $g_{yyy} \neq 0$ tại $\mathbf{0}$ vẫn đúng. Vậy chuỗi Taylor của $g$ tại $\mathbf{0}$ không có số hạng nào bậc không vượt quá $1$, không có số hạng $y^2$, có số hạng $g_{xy} \, xy$ và số hạng $e y^3$ với $e = g_{yyy}/6 \neq 0$.

*Phép chia.* Ta viết phát biểu đã cho với $u = y^3$ thành
$$ y^3 = 3a(f) \, y^2 + b(f) \, y + c(f) $$
với các hàm trơn $a$, $b$, $c$ của $(X, Y)$ ở gần $\mathbf{0}$. Ta so sánh các hệ số Taylor tại $\mathbf{0}$, trong đó $f = (x, g)$.

- Số hạng hằng cho $c(\mathbf{0}) = 0$. Số hạng $y$ cho $b(\mathbf{0}) = 0$, và số hạng $y^2$ cho $a(\mathbf{0}) = 0$, vì $g$ không có số hạng nào trong hai số hạng này.
- Số hạng $x$ cho $c_X(\mathbf{0}) = 0$.
- Số hạng $y^3$ cho $1 = c_Y(\mathbf{0}) \, e$. Các tích $a(f)y^2$ và $b(f)y$ không chứa $y^3$, vì $g(0, y)$ bắt đầu bằng $e y^3$. Vậy $c_Y(\mathbf{0}) \neq 0$.
- Số hạng $xy$ cho $0 = b_X(\mathbf{0}) + c_Y(\mathbf{0}) \, g_{xy}$. Các số hạng bậc $2$ của $c$ chỉ đóng góp $x^2$ và các số hạng bậc ít nhất là $3$. Vậy $b_X(\mathbf{0}) \neq 0$.

*Tách lập phương.* Đặt $y' = y - a(f)$. Vì $y^3 - 3a y^2 - b y - c = 0$ với $y = y' + a$, ta được
$$ y'^3 - (b + 3a^2) \, y' - (c + ab + 2a^3) = 0 . $$
Đặt $b' = b + 3a^2$ và $c' = c + ab + 2a^3$, hai hàm của $(X, Y)$. Phương trình trên nói rằng $c'(f) = y'^3 - b'(f) \, y'$.

*Các tọa độ.* Ở đích, lấy $X' = b'(X, Y)$ và $Y' = c'(X, Y)$. Tại $\mathbf{0}$ các hàm $a$, $b$ và $c$ triệt tiêu, nên $b'_X = b_X \neq 0$, $c'_X = c_X = 0$ và $c'_Y = c_Y \neq 0$. Định thức Jacobi là $b_X c_Y \neq 0$. Ở nguồn, lấy $x' = b'(f(x, y))$ và $y' = y - a(f(x, y))$. Vì $f$ có các đạo hàm riêng $(1, 0)$ và $(0, 0)$ tại $\mathbf{0}$, các đạo hàm riêng của $x'$ là $b_X$ và $0$, và $\partial y'/\partial y = 1$. Định thức là $b_X \neq 0$. Theo định lý hàm ngược, cả hai cặp là các tọa độ ở gần $\mathbf{0}$. Trong các tọa độ đó, ánh xạ $f$ là
$$ X' = x' , \qquad Y' = y'^3 - x' y' . $$
:::
