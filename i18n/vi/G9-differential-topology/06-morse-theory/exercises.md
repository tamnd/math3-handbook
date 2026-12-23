---
title: "Bài tập"
source: content/G9-differential-topology/06-morse-theory/exercises.md
source_hash: "0a34e8a4"
translator: agent
reviewed_by: ""
---

::: exercise exr:mrse-cosines {level=1}
Cho $f(x, y) = \cos x + \cos y$ trên mặt xuyến $(\mathbb{R}/2\pi\mathbb{Z})^2$.

1. Hãy tìm các điểm tới hạn, các giá trị và các chỉ số của chúng. Hãy kiểm tra @eq:mrse-euler.
2. Các đa tạp mức dưới $M_{-1}$ và $M_1$ là gì? @thm:mrse-cell dán thêm bao nhiêu ô tại mức $0$?
:::

::: exercise exr:mrse-cusp {level=1}
Cho $f(x, y) = x^2 + y^3$ trên $\mathbb{R}^2$.

1. Hãy chứng tỏ $f$ không phải là một hàm Morse.
2. Hãy tìm các điểm tới hạn của $f - \varepsilon y$ và các chỉ số của chúng khi $\varepsilon > 0$ và khi $\varepsilon < 0$.
3. Trong hai trường hợp, tổng của $(-1)^\lambda$ lấy theo các điểm tới hạn bằng bao nhiêu?
:::

::: exercise exr:mrse-genus {level=1}
1. Một hàm Morse trên mặt đóng định hướng được $M_g$ giống $g$ phải có ít nhất bao nhiêu điểm tới hạn?
2. Hãy trả lời cùng câu hỏi này cho mặt $N_h$ với $h$ mũ chéo. Trường nào cho cận tốt hơn, $\mathbb{Q}$ hay $\mathbb{Z}/2$?
:::

::: exercise exr:mrse-negative {level=1}
Cho $f$ là một hàm Morse trên một đa tạp $n$ chiều $M$ không có biên, và cho $p$ là một điểm tới hạn chỉ số $\lambda$.

1. Chỉ số của $p$ đối với $-f$ là bao nhiêu?
2. Cho $\varphi \colon \mathbb{R} \to \mathbb{R}$ là một hàm trơn với $\varphi' > 0$. Hãy so sánh các điểm tới hạn của $f$ và của $\varphi \circ f$, cùng với các chỉ số của chúng.
3. Giả sử $f$ khác $0$ tại mọi điểm. Hàm $f^2$ có phải là một hàm Morse không, và nó có các chỉ số nào? Điều gì sai tại một không điểm của $f$?
:::

::: exercise exr:mrse-one-variable {level=2}
Cho $f$ là một hàm trơn trên một khoảng mở chứa $0$, với $f(0) = f'(0) = 0$ và $f''(0) > 0$.

1. Hãy chứng tỏ $f(x) = x^2 g(x)$ với $g(x) = \int_0^1 (1 - t) f''(tx) \, dt$, và $y = x\sqrt{g(x)}$ là một tọa độ ở gần $0$ với $f = y^2$.
2. Những tọa độ nào khác ở gần $0$ thỏa mãn $f = y^2$?
3. Hãy tìm $y$ cho $f(x) = 1 - \cos x$ và cho $f(x) = \cosh x - 1$ bằng một công thức ngắn. Trên khoảng nào quanh $0$ thì $y$ là một tọa độ?
:::

::: exercise exr:mrse-odd {level=2}
Cho $f$ là một hàm Morse trên một đa tạp đóng $n$ chiều $M$.

1. Hãy so sánh số điểm tới hạn của $f$ và của $-f$. Từ đó suy ra $\chi(M) = 0$ khi $n$ lẻ mà không dùng đối ngẫu Poincaré.
2. Hãy chứng tỏ khi $n$ lẻ, số điểm tới hạn là số chẵn.
3. Với những mặt đóng nào thì số điểm tới hạn là số lẻ?
:::

::: exercise exr:mrse-product {level=2}
Cho $f$ và $g$ là các hàm Morse trên các đa tạp đóng $M$ và $N$, với số các điểm tới hạn lần lượt là $c_i(f)$ và $c_j(g)$. Đặt $h(x, y) = f(x) + g(y)$ trên $M \times N$.

1. Hãy chứng tỏ $h$ là một hàm Morse với $c_k(h) = \sum_{i + j = k} c_i(f) \, c_j(g)$. Từ đó suy ra $\chi(M \times N) = \chi(M)\chi(N)$.
2. Giả sử $f$ và $g$ hoàn hảo trên một trường $F$. Hãy chứng tỏ $h$ hoàn hảo trên $F$.
3. Mỗi hàm Morse trên xuyến $T^n = (S^1)^n$ có ít nhất bao nhiêu điểm tới hạn?
:::

::: exercise exr:mrse-spheres {level=2}
Cho $p, q \geq 1$, và cho $f(x, y) = x_0 + 2y_0$ trên $S^p \times S^q$, trong đó $x_0$ và $y_0$ là các tọa độ đầu của các vectơ đơn vị $x \in \mathbb{R}^{p+1}$ và $y \in \mathbb{R}^{q+1}$.

1. Hãy tìm các điểm tới hạn của $f$, các giá trị và các chỉ số của chúng.
2. Với những $p$ và $q$ nào thì @cor:mrse-lacunary cho ta đồng điều?
3. Hãy tìm $H_k(S^p \times S^q; \mathbb{Z})$ với mọi $p, q \geq 1$. Các phép chiếu lên các nhân tử sẽ giúp bạn.
:::

::: exercise exr:mrse-three {level=2}
Cho $M$ là một mặt đóng có một hàm Morse với đúng ba điểm tới hạn.

1. Hãy chứng tỏ $M$ liên thông.
2. Hãy chứng tỏ các chỉ số là $0$, $1$ và $2$.
3. Hãy chứng tỏ $M$ đồng phôi với $\mathbb{R}P^2$. Hãy cho một hàm trên $\mathbb{R}P^2$ với ba điểm tới hạn.
:::

::: exercise exr:mrse-focal {level=2}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con không có biên, $\nu_M = \{ (x, v) : x \in M, v \perp T_xM \}$ là phân thớ pháp của nó, và $E \colon \nu_M \to \mathbb{R}^N$ là ánh xạ $E(x, v) = x + v$. Đặt $L_p(x) = |x - p|^2$.

1. Hãy chứng tỏ $x$ là một điểm tới hạn của $L_p$ trên $M$ khi và chỉ khi $(x, p - x) \in \nu_M$.
2. Hãy chứng tỏ điểm tới hạn này suy biến khi và chỉ khi $(x, p - x)$ là một điểm tới hạn của $E$. Từ định lý Sard, suy ra $L_p$ là một hàm Morse với hầu hết mọi $p$.
3. Cho $M$ là một đường cong trong mặt phẳng, và cho $x(s)$ là một phép tham số hóa theo độ dài cung với $x''(s) = \kappa(s) n(s)$, trong đó $n(s)$ là một vectơ pháp tuyến đơn vị và $\kappa(s) \neq 0$. Với $p = x(s) + \rho n(s)$, hãy tìm dạng Hesse của $L_p$ tại $x(s)$. Với $\rho$ nào thì nó suy biến, và khi nào thì chỉ số bằng $1$?
4. Cho $M$ là parabol $y = x^2$ và $p = (0, t)$. Hãy tìm các điểm tới hạn của $L_p$ và các chỉ số của chúng với mỗi $t$ mà $L_p$ là một hàm Morse.
:::

::: exercise exr:mrse-strong {level=3}
Cho $c_0, c_1, \dots$ và $b_0, b_1, \dots$ là các số nguyên, và cho $c_k = b_k = 0$ với $k > n$.

1. Giả sử các bất đẳng thức mạnh @eq:mrse-strong đúng với mọi $k \geq 0$. Hãy suy ra các bất đẳng thức yếu $c_k \geq b_k$ và công thức $\sum (-1)^k c_k = \sum (-1)^k b_k$.
2. Hãy chứng tỏ các bất đẳng thức mạnh đúng với mọi $k$ khi và chỉ khi có các số nguyên $r_k \geq 0$ thỏa mãn @eq:mrse-polynomial.
3. Cho $f$ là một hàm Morse như trong @thm:mrse-cw với $c_{k-1} = c_{k+1} = 0$. Hãy chứng tỏ $c_k = b_k$.
4. Cho $f$ là một hàm Morse như trong @thm:mrse-cw trên một đa tạp liên thông. Hãy chứng tỏ $c_1 \geq c_0 - 1$.
:::

::: exercise exr:mrse-grassmannian {level=3}
Cho $X$ là tập các không gian con phức $S \subset \mathbb{C}^4$ có số chiều $2$. Đây là một đa tạp đóng có số chiều thực $8$: các bản đồ là các bản đồ của @def:smf-grassmannian với các ánh xạ tuyến tính phức $A$. Với $S \in X$, gọi $P_S$ là ma trận của phép chiếu trực giao lên $S$, và đặt $f(S) = \operatorname{tr}(DP_S)$ với $D = \operatorname{diag}(1, 2, 3, 4)$.

1. Cho $Y$ là một ma trận phản Hermite, tức là $Y^* = -Y$. Hãy lấy đạo hàm của $f(e^{tY}S)$ tại $t = 0$. Hãy chứng tỏ rằng tại một điểm tới hạn, $P_S$ giao hoán với $D$, và tìm sáu không gian con mà điều này đúng.
2. Cho $S_0$ là không gian sinh bởi các $\mathbf{e}_i$ với $i \in I$, và cho $J$ là phần bù của $I$ trong $\{1, 2, 3, 4\}$. Hãy chứng tỏ ở gần $S_0$, với đồ thị $S$ của $A = (a_{ji})$, trong đó $j \in J$ và $i \in I$,
$$ f(S) = f(S_0) + \sum_{i \in I, \, j \in J} (j - i) \, |a_{ji}|^2 + O(|A|^3) . $$
3. Hãy tìm các chỉ số, đồng điều của $X$ với hệ số nguyên, và $\chi(X)$.
4. Cho $X'$ là đa tạp Grassmann thực $\mathrm{Gr}(2, \mathbb{R}^4)$. Cũng các phép tính đó cho ta điều gì với $X'$?
:::

::: exercise exr:mrse-orthogonal {level=3}
Cho $D$ là một ma trận thực $3 \times 3$ và $f(X) = \operatorname{tr}(DX)$ trên nhóm $O(3)$, là nhóm có hai thành phần.

1. Theo phân tích giá trị kỳ dị, $D = U\Sigma V$ với $U, V \in O(3)$ và $\Sigma = \operatorname{diag}(\sigma_1, \sigma_2, \sigma_3)$, $0 \leq \sigma_1 \leq \sigma_2 \leq \sigma_3$. Hãy chứng tỏ chỉ cần xét $D = \Sigma$.
2. Hãy chứng tỏ $f$ là một hàm Morse khi và chỉ khi ba số $\sigma_i$ đôi một khác nhau.
3. Trong trường hợp này, hãy tìm mọi điểm tới hạn trên $O(3)$ và các chỉ số của chúng. Hãy so sánh hai thành phần.
4. Hãy phát biểu kết quả cho $O(n)$. Thành phần $SO(4)$ có bao nhiêu điểm tới hạn với mỗi chỉ số?
:::

::: exercise exr:mrse-fundamental-group {level=3}
Cho $M$ là một đa tạp đóng liên thông và $f$ là một hàm Morse trên $M$ với $c_k$ điểm tới hạn chỉ số $k$.

1. Hãy chứng tỏ $\pi_1(M)$ có một phép trình bày với $c_1 - c_0 + 1$ phần tử sinh và $c_2$ hệ thức. Nói riêng, $\pi_1(M)$ được trình bày hữu hạn.
2. Hãy chứng tỏ $M$ đơn liên nếu $f$ có một cực tiểu địa phương và không có điểm tới hạn nào chỉ số $1$.
3. Cho $\dim M = 3$, và giả sử $f$ có một cực tiểu địa phương và một cực đại địa phương. Hãy chứng tỏ $\pi_1(M)$ có một phép trình bày với số hệ thức bằng số phần tử sinh.
:::

::: exercise exr:mrse-hypersurface {level=3}
1. Cho $V \subset \mathbb{C}^3$ là một siêu mặt afin không kỳ dị. Hãy chứng tỏ $H_3(V; \mathbb{Z}) = H_4(V; \mathbb{Z}) = 0$ và $H_2(V; \mathbb{Z})$ là nhóm tự do.
2. Cho $g$ là một đa thức theo $z_1$ và $z_2$, khác hằng số, và đặt $U = \{ (z_1, z_2) : g(z_1, z_2) \neq 0 \}$. Hãy chứng tỏ $U$ vi phôi với siêu mặt $w\,g(z_1, z_2) = 1$ trong $\mathbb{C}^3$. Từ đó suy ra điều gì về đồng điều của $U$?
3. Dùng $g = z_1z_2$, hãy chứng tỏ $H_2(U)$ có thể khác $0$. Hãy chứng tỏ $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ không có dạng $U$ với bất kỳ đa thức $g$ nào.
4. Siêu mặt thực $x_1^2 + x_2^2 + x_3^2 = 1$ trong $\mathbb{R}^3$ là một tập con đóng cho bởi một đa thức. Nó có $H_2 \neq 0$, mặc dù $n = 2$ là số chiều của nó chứ không phải một nửa số chiều. Bước nào trong chứng minh của @prop:mrse-half-index không có dạng thực?
:::

::: exercise exr:mrse-lefschetz {level=4 source=andreottifrankel1959}
Cho $W \subset \mathbb{C}P^N$ là một đa tạp con đóng có số chiều thực $2n$, $P$ là một siêu phẳng, chẳng hạn $z_0 = 0$, và $A = W \cap P$. Giả sử $V = W \setminus P$ là một đa tạp afin không kỳ dị có số chiều $n$ trong $\mathbb{C}P^N \setminus P = \mathbb{C}^N$, và $A$ là một đa tạp con của $W$. Hãy chứng minh định lý Lefschetz về lát cắt siêu phẳng: $H_k(W, A; \mathbb{Z}) = 0$ với $k < n$. Vậy $H_k(A) \to H_k(W)$ là một đẳng cấu với $k < n - 1$, và là toàn ánh với $k = n - 1$.

1. Cho $L_p$ là một hàm Morse riêng trên $V$, và đặt $W_a = A \cup \{ x \in V : L_p(x) \geq a \}$. Hãy chứng tỏ $W_a$ là một tập con đóng của $W$ và là một lân cận của $A$, và mỗi lân cận của $A$ chứa $W_a$ khi $a$ đủ lớn.
2. Các điểm tới hạn của $-L_p$ có thể có các chỉ số nào? Dùng @thm:mrse-cell và phép cắt bỏ, hãy suy ra $H_k(W, W_a) = 0$ với $k < n$, nếu $a$ lớn hơn mọi giá trị tới hạn.
3. Cho $T$ là một ống đóng quanh $A$ (@thm:tubn-tubular). Hãy tìm $a < a'$ với $W_{a'} \subseteq T \subseteq W_a$. Hãy chứng tỏ các phép bao hàm $A \to T$ và $W_{a'} \to W_a$ là các tương đương đồng luân, và suy ra $H_k(A) \to H_k(W_a)$ là một đẳng cấu với mọi $k$.
4. Hãy hoàn thành chứng minh. Hãy kiểm tra định lý với một không gian con tuyến tính $W = \mathbb{C}P^n$ không nằm trong $P$. Định lý cho biết gì về mặt $z_0z_3 = z_1z_2$ trong $\mathbb{C}P^3$, là mặt vi phôi với $\mathbb{C}P^1 \times \mathbb{C}P^1$, và một đường conic $A$ trong mặt đó?
:::

::: exercise exr:mrse-random {level=2 compute=true}
Lấy các đa thức lượng giác ngẫu nhiên trên mặt xuyến: các tổng của $a_{jk}\cos(jx + ky + \varphi_{jk})$ lấy theo các cặp $(j, k) \neq (0, 0)$ với $|j|, |k| \leq 2$, trong đó cứ hai cặp đối nhau thì chỉ lấy một số hạng. Các biên độ $a_{jk}$ có phân phối chuẩn, và các pha $\varphi_{jk}$ có phân phối đều.

1. Hãy tìm mọi điểm tới hạn của $200$ hàm như thế bằng @alg:mrse-critical-points, và kiểm tra các bất đẳng thức Morse.
2. Những số điểm tới hạn nào xuất hiện, và mỗi số xuất hiện bao nhiêu lần? Tại sao số này luôn chẵn?
3. Hãy so sánh số trung bình các điểm cực tiểu, các điểm yên ngựa và các điểm cực đại. Hãy giải thích điều bạn thấy.
:::

::: exercise exr:mrse-lean {level=3 lean=true}
Hãy chứng minh trong Lean bổ đề Morse với một biến: một hàm trơn $f$ với $f(0) = f'(0) = 0$ và $f''(0) > 0$ là bình phương của một hàm $y$ trơn ở gần $0$ với $y(0) = 0$ và $y'(0) > 0$. Khi đó, theo định lý hàm ngược, $y$ là một tọa độ địa phương.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open scoped ContDiff Topology

example (f : ℝ → ℝ) (hf : ContDiff ℝ ∞ f) (h0 : f 0 = 0) (h1 : deriv f 0 = 0)
    (h2 : 0 < deriv (deriv f) 0) :
    ∃ y : ℝ → ℝ, ContDiffAt ℝ ∞ y 0 ∧ y 0 = 0 ∧ 0 < deriv y 0 ∧
      ∀ᶠ x in 𝓝 0, f x = y x ^ 2 := by
  sorry
```
:::

## Cùng trao đổi

- Hãy cầm một chiếc cốc có quai và xoay nó. Độ cao là một hàm trên bề mặt của chiếc cốc, là một mặt xuyến. Ở những vị trí nào thì hàm này có nhiều điểm tới hạn, và số nhỏ nhất có thể là bao nhiêu? Bạn có thể tìm một vị trí mà ở đó độ cao không phải là một hàm Morse không?
- Trên bản đồ của một hòn đảo, một người bạn đếm các đỉnh núi, các đèo và các điểm thấp nhất của các chỗ trũng. Anh ấy tìm thấy số đèo bằng số đỉnh núi, và không có chỗ trũng nào. Bờ biển là một đường cong đóng, trên đó độ cao bằng $0$ và không có điểm tới hạn. Phép đếm sai ở đâu, hoặc giả thiết nào không được thỏa mãn?
- Hai người có hai hàm Morse khác nhau trên cùng một đa tạp. Một hàm có $4$ điểm tới hạn còn hàm kia có $30$ điểm. Cả hai người đều biết điều gì về đa tạp, và điều gì chỉ người thứ nhất biết?

*Dự án.* Hãy lấy một lưới các độ cao của một vùng có thật trên trái đất, chẳng hạn một phần của một mô hình số độ cao miễn phí. Hãy nối đường biên của nó với một đỉnh mới thấp hơn mọi đỉnh khác, để mặt này trở thành một mặt cầu. Hãy tính một gradient rời rạc bằng @alg:mrse-discrete-gradient, và đếm các đỉnh, các cạnh và các hình vuông tới hạn. Bao nhiêu ô trong số đó ứng với các đỉnh núi và các đèo có thật, và bao nhiêu ô do nhiễu của dữ liệu? Hãy làm trơn các độ cao và đếm lại.
