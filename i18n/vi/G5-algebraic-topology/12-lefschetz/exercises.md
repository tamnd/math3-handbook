---
title: "Bài tập"
source: content/G5-algebraic-topology/12-lefschetz/exercises.md
source_hash: "d2a3b40d"
translator: agent
reviewed_by: ""
---

::: exercise exr:lef-sphere-identity {level=1}
Cho $n \ge 1$.

1. Hãy tính $L(\mathrm{id})$ cho $S^n$, và kiểm tra rằng nó bằng $\chi(S^n)$.
2. Hãy tính $L(\mathrm{id})$ cho $\mathbb{R}P^n$ và cho $\mathbb{C}P^n$.
3. Hãy giải thích vì sao ánh xạ đồng nhất của $S^n$ có điểm bất động ngay cả khi $L(\mathrm{id}) = 0$.
:::

::: exercise exr:lef-antipodal {level=1}
Cho $a$ là ánh xạ xuyên tâm của $S^n$, $n \ge 1$.

1. Hãy tính $L(a)$ bằng @eq:lef-sphere, với $n$ chẵn và với $n$ lẻ.
2. Với $n$ lẻ, hãy chứng tỏ trực tiếp rằng $a$ đồng luân với ánh xạ đồng nhất, và so sánh với phần 1.
3. Cho $r$ là phép phản xạ theo một tọa độ. Hãy tính $L(r)$ và tập các điểm bất động của $r$.
:::

::: exercise exr:lef-power-map {level=1}
Cho $f_d(z) = z^d$ trên $S^1$.

1. Hãy tính $L(f_d)$ bằng công thức vết Hopf, với một cấu trúc tế bào mà trên đó $f_d$ là ánh xạ tế bào.
2. Hãy tìm một cấu trúc tế bào có $|d - 1|$ đỉnh tại các điểm bất động khi $d \ge 2$, và các ma trận của $f_d$ trên cấu trúc đó.
3. Hãy chứng tỏ rằng mỗi ánh xạ đồng luân với $f_d$, trong đó $d \neq 1$, đều có một điểm bất động.
:::

::: exercise exr:lef-stars {level=1}
Cho $\mathcal{K}$ là phức gồm tam giác đóng $\{ 0, 1, 2 \}$ cùng mọi mặt của nó.

1. Hãy mô tả $\operatorname{St} 0$, và chứng tỏ rằng $\operatorname{St} 0 \cap \operatorname{St} 1 \cap \operatorname{St} 2$ là tam giác mở.
2. Hãy chứng tỏ rằng ánh xạ đỉnh $0 \mapsto 0$, $1 \mapsto 0$, $2 \mapsto 1$ là một ánh xạ đơn hình $\mathcal{K} \to \mathcal{K}$, và mô tả ảnh của nó.
3. Cho $f$ là ánh xạ đơn hình $0 \mapsto 1 \mapsto 2 \mapsto 0$. Hãy chứng tỏ rằng $|f|$ có đúng một điểm bất động.
:::

::: exercise exr:lef-rp2 {level=2}
Bài tập này chứng minh tính chất điểm bất động của $\mathbb{R}P^2$ theo một cách thứ hai.

1. Cho $f \colon \mathbb{R}P^2 \to \mathbb{R}P^2$. Hãy dùng phép phủ $p \colon S^2 \to \mathbb{R}P^2$ và $\pi_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$ để chứng tỏ rằng $f p$ nâng lên được thành một ánh xạ $\tilde{f} \colon S^2 \to S^2$.
2. Theo @prop:lef-sphere-degree, $\tilde{f}(x) = \pm x$ với một $x$ nào đó. Hãy suy ra rằng $f$ có một điểm bất động.
3. Hãy chứng tỏ rằng mỗi ma trận thực $3 \times 3$ có một vectơ riêng thực, và suy ra định lý cho các ánh xạ cảm sinh bởi các ma trận khả nghịch.
:::

::: exercise exr:lef-torus-matrix {level=2}
Cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ trên $T^2$.

1. Hãy tính $L(f_A)$ bằng @thm:lef-torus.
2. Hãy liệt kê các điểm bất động của $f_A$.
3. Hãy tính $L(f_A^2)$ và số điểm bất động của $f_A^2$.
:::

::: exercise exr:lef-free-z3 {level=2}
Cho $n \ge 1$.

1. Hãy chứng tỏ rằng $\mathbb{Z}/3$ không có tác động tự do nào trên $S^{2n}$, bằng @prop:lef-free-action.
2. Hãy chứng minh điều đó bằng phần 2 của @prop:lef-free-action, khi thừa nhận rằng thương là một phức CW hữu hạn.
3. Hãy tìm một tác động tự do của $\mathbb{Z}/3$ trên $S^1$ và trên $S^3$, và tính $L(g)$ với một phần tử sinh $g$.
:::

::: exercise exr:lef-contractible {level=2}
Cho $X$ là một co rút liên thông của một phức đơn hình hữu hạn.

1. Hãy chứng tỏ rằng mỗi ánh xạ $f \colon X \to X$ đồng luân với một ánh xạ hằng đều có một điểm bất động.
2. Hãy chứng tỏ rằng mỗi ánh xạ $f \colon X \to X$ phân tích qua một không gian co rút được đều có một điểm bất động.
3. Cho $f \colon S^n \to S^n$ là một ánh xạ không toàn ánh. Hãy chứng tỏ rằng $f$ có một điểm bất động.
:::

::: exercise exr:lef-klein {level=2}
Cho $K$ là chai Klein, tức hình vuông với từ $a b a b^{-1}$, có một đỉnh.

1. Hãy chứng tỏ rằng $L(f) = 1 - t$ với một ánh xạ $f$ nhân $H_1(K; \mathbb{Q}) \cong \mathbb{Q}$ với $t$.
2. Ánh xạ $(x, y) \mapsto (x + \frac{1}{2}, y)$ của hình vuông, với $x$ dọc theo $a$, cảm sinh một ánh xạ của $K$. Hãy chứng tỏ rằng ánh xạ này không có điểm bất động, và tìm $t$.
3. Hãy chứng tỏ rằng $L(f) = 0$ với mỗi ánh xạ $f$ đồng luân với ánh xạ đồng nhất, và tìm một ánh xạ như vậy không có điểm bất động.
:::

::: exercise exr:lef-surface-maps {level=2}
Cho $M_g$ là mặt đóng định hướng được giống $g \ge 1$ (@prop:cell-surfaces), và cho $f \colon M_g \to M_g$ nhân $H_2(M_g) \cong \mathbb{Z}$ với $d$ và tác động lên $H_1(M_g) \cong \mathbb{Z}^{2g}$ bởi một ma trận $B$.

1. Hãy chứng tỏ rằng $L(f) = 1 - \operatorname{tr} B + d$.
2. Hãy đặt $M_g$ trong $\mathbb{R}^3$ đối xứng qua một đường thẳng cắt nó tại $2g + 2$ điểm, và cho $f$ là phép quay một góc $\pi$ quanh đường thẳng này. Thừa nhận rằng $f$ tác động bởi $-1$ trên $H_1(M_g)$, hãy tính $L(f)$ và so sánh nó với số điểm bất động.
3. Hãy chứng tỏ rằng mỗi ánh xạ với $B = I$ và $d = 1$ đều có một điểm bất động khi $g \ge 2$.
:::

::: exercise exr:lef-degree-square {level=2}
Hãy dùng tam giác $\mathcal{S}$ và phép chia nhỏ của nó trong Mục 12.3.

1. Hãy chứng tỏ rằng ánh xạ đỉnh $k \mapsto -k$ modulo $3$ của $\operatorname{Sd} \mathcal{S}$, với $k$ là chỉ số của góc $\frac{k}{6}$, là một xấp xỉ đơn hình của $z \mapsto z^{-2}$.
2. Hãy tính bậc bằng @eq:lef-degree-count.
3. Hãy chứng tỏ rằng $z \mapsto z^3$ có một xấp xỉ đơn hình $\operatorname{Sd}^r \mathcal{S} \to \mathcal{S}$ với $r = 3$, nhưng không có với $r \le 2$.
:::

::: exercise exr:lef-hopf-trace-proof {level=3}
Bài tập này chứng minh @lem:lef-chain-trace trên một trường $F$ bất kỳ thay cho $\mathbb{Q}$, và áp dụng nó theo modulo một số nguyên tố.

1. Trong $C_k$, hãy chọn một cơ sở của $B_k$, mở rộng nó thành một cơ sở của $Z_k$, và thêm các vectơ có biên là cơ sở đã chọn của $B_{k-1}$. Hãy chứng tỏ rằng đây là một cơ sở của $C_k$, rằng ma trận của $\varphi_k$ trong cơ sở này là tam giác trên theo khối, và xác định ba khối đường chéo. Hãy suy ra @eq:lef-chain-trace trên $F$.
2. Cho $f$ là một ánh xạ tế bào của một phức CW hữu hạn, và $p$ là một số nguyên tố. Thừa nhận $H_k(X; \mathbb{Z}/p) \cong H_k(C^{\mathrm{CW}}(X) \otimes \mathbb{Z}/p)$, hãy chứng tỏ rằng $\sum_k (-1)^k \operatorname{tr} f_*|_{H_k(X; \mathbb{Z}/p)} \equiv L(f)$ theo modulo $p$.
3. Hãy kiểm tra phần 2 cho ánh xạ đồng nhất của $\mathbb{R}P^2$ và $p = 2$, khi cả ba nhóm $H_k(\mathbb{R}P^2; \mathbb{Z}/2)$ với $k \le 2$ đều là $\mathbb{Z}/2$.
:::

::: exercise exr:lef-approximation-proof {level=3}
Bài tập này chứng minh @thm:lef-simplicial-approximation theo từng bước. Cho $f \colon |\mathcal{K}| \to |\mathcal{L}|$ là một ánh xạ.

1. Hãy chứng tỏ rằng $x \mapsto x_v$ liên tục trên $|\mathcal{K}|$, nên $\operatorname{St} v$ là tập mở, và bao đóng của $\operatorname{St} v$ là hợp của các đơn hình đóng chứa $v$.
2. Hãy chứng tỏ rằng các tập $f^{-1}(\operatorname{St} w)$, với các đỉnh $w$ của $\mathcal{L}$, tạo thành một phủ mở của $|\mathcal{K}|$ có một số Lebesgue $\delta > 0$. Hãy chứng tỏ rằng mỗi tập con của $|\mathcal{K}|$ có đường kính nhỏ hơn $\delta$ nằm trong một tập của phủ đó.
3. Hãy dùng @lem:exc-diameter để tìm một $r$ với $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} < \delta$, và chứng tỏ rằng mỗi $r$ lớn hơn cũng dùng được.
4. Với một $r$ như vậy, hãy chứng tỏ rằng mỗi sao mở $\operatorname{St} v$ của $\operatorname{Sd}^r \mathcal{K}$ nằm trong quả cầu $B(v, \delta)$. Hãy suy ra rằng tồn tại một ánh xạ đỉnh $g$ với $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$, và hoàn tất chứng minh bằng @lem:lef-approximation-close.
5. Hãy chứng tỏ rằng nếu $f$ đã là ánh xạ $|g|$ của một ánh xạ đơn hình $g$, thì $g$ là một xấp xỉ đơn hình của $f$, với $r = 0$.
6. Cho $\mathcal{K}$ là cạnh $\{ 0, 1 \}$, với $|\mathcal{K}|$ được đồng nhất với $[0, 1]$ bởi $x = x_1$, và cho $f(x) = 4 x (1 - x)$. Hãy tìm $r$ nhỏ nhất để tồn tại một xấp xỉ đơn hình $\operatorname{Sd}^r \mathcal{K} \to \mathcal{K}$ của $f$, và tìm một xấp xỉ như vậy.
:::

::: exercise exr:lef-torus-proof {level=3}
Bài tập này kiểm tra @thm:lef-torus bằng tay.

1. Với $n = 2$, hãy chứng tỏ rằng $\sum_S (-1)^{|S|} \det A_{S S} = 1 - \operatorname{tr} A + \det A = \det(I - A)$.
2. Với $n = 3$, hãy viết ra tổng trên $8$ tập $S$, và kiểm tra nó với $\det(I - A)$ cho $A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix}$.
3. Hãy chứng tỏ rằng nếu $\det(I - A) = 0$ thì $f_A$ có vô số điểm bất động.
:::

::: exercise exr:lef-periodic-count {level=3}
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, với các trị riêng $\lambda$ và $\lambda^{-1}$, và cho $N_n$ là số điểm bất động của $f_A^n$.

1. Hãy chứng tỏ rằng $N_n = \lambda^n + \lambda^{-n} - 2$, và $t_n = \operatorname{tr} A^n$ thỏa mãn $t_{n+1} = 3 t_n - t_{n-1}$ với $t_0 = 2$ và $t_1 = 3$.
2. Hãy tính $N_1, \ldots, N_6$.
3. Cho $P_n$ là số điểm có chu kỳ nhỏ nhất $n$. Hãy chứng tỏ rằng $N_n = \sum_{d \mid n} P_d$, và tính $P_1, \ldots, P_6$. Hãy kiểm tra rằng $n$ là ước của $P_n$.
:::

::: exercise exr:lef-lefschetz1926 {level=4 source=lefschetz1926}
Lefschetz đã chứng minh định lý của mình trước hết cho các đa tạp, bằng cách đếm các giao điểm của đồ thị của $f$ với đường chéo trong $M \times M$.

1. Với $f_d$ trên $S^1$ và $d \neq 1$, hãy chứng tỏ rằng đồ thị của $f_d$ và đường chéo trong $T^2$ cắt nhau tại $|d - 1|$ điểm.
2. Trong $H_1(T^2) \cong \mathbb{Z}^2$, đồ thị của $f_d$ có lớp $(1, d)$ và đường chéo có lớp $(1, 1)$. Số giao của chúng, tức số các điểm cắt nhau được đếm có dấu như trong @fig:pdual-intersection-torus, là $\det \begin{pmatrix} 1 & 1 \\ d & 1 \end{pmatrix}$. Hãy chứng tỏ rằng nó bằng $L(f_d)$.
3. Hãy chứng tỏ rằng mọi điểm cắt nhau trong @fig:lef-opening đều có cùng một dấu, và liên hệ điều này với phần 2.
:::

::: exercise exr:lef-hopf1929 {level=4 source=hopf1929}
Hopf đã mở rộng định lý cho mọi phức hữu hạn, và chứng tỏ rằng một ánh xạ có $L(f) = 0$ thường có thể được dịch ra khỏi các điểm bất động của nó.

1. Cho $f \colon \mathcal{K} \to \mathcal{K}$ là một ánh xạ đơn hình. Hãy chứng tỏ rằng mỗi điểm bất động của $|f|$ nằm trong một đơn hình đóng $|s|$ với $f(s) = s$.
2. Với phép phản xạ $r$ của $S^2$ qua mặt phẳng xích đạo, hãy tìm một ánh xạ đồng luân với $r$ không có điểm bất động.
3. Hãy chứng tỏ rằng trên $S^2$, mỗi ánh xạ có $L(f) = 0$ đều đồng luân với một ánh xạ không có điểm bất động. Hãy dùng định lý Hopf nói rằng hai ánh xạ $S^n \to S^n$ có cùng bậc thì đồng luân.
:::

::: exercise exr:lef-compute {level=2 compute=true}
Hãy dùng các hàm `Number`, `HomologyTraces`, `TorusCount` và `TorusFixed` của `examples/G5/lefschetz/lefschetz.go`.

1. Hãy tính $L$ của ánh xạ đồng nhất của $S^2$, của $T^2$ và của $\mathbb{R}P^2$ từ các phức tế bào của chúng, và so sánh `Number` với `HomologyTraces`.
2. Hãy tính $|\det(I - A^n)|$ cho ánh xạ con mèo với $n \le 20$, và kiểm tra nó với số điểm được `TorusFixed` liệt kê với $n \le 8$.
3. Hãy tìm mọi ma trận nguyên $2 \times 2$ có các phần tử trong $\{ -2, \ldots, 2 \}$ sao cho $f_A$ có đúng một điểm bất động.
:::

::: exercise exr:lef-lean-cat {level=2 lean=true}
Với ánh xạ con mèo, $\det(I - A) = -1$. Hãy chứng minh điều này trong Lean bằng `Matrix.det_fin_two` và `simp`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

example : Matrix.det ((1 : Matrix (Fin 2) (Fin 2) ℤ) - !![2, 1; 1, 1]) = -1 := by
  sorry
```
:::

::: lean exr:lef-lean-cat
:::
