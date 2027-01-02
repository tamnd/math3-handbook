---
title: "Bài tập"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/exercises.md
source_hash: "a5e28311"
translator: agent
reviewed_by: ""
---

::: exercise exr:canp-two-state {level=1}
Cho $0 < a, b < 1$, và cho $P$ là xích trên $\{0, 1\}$ với $P(0, 1) = a$ và $P(1, 0) = b$.

1. Hãy tìm $\pi$, và chứng minh rằng $\gamma = a + b$.
2. Hãy chứng minh rằng $\mathcal{E}(f)/\operatorname{Var}_\pi(f) = a + b$ với mọi $f$ không là hằng.
3. Hãy lấy các đường chính tắc duy nhất có thể có. Chứng minh rằng $\rho \ell = 1/(a + b)$, nên ở đây @thm:canp-canonical-paths là chặt.
:::

::: exercise exr:canp-k3-dirichlet {level=1}
Trên tam giác $K_3$, xích đi từ mỗi đỉnh tới mỗi đỉnh trong hai đỉnh kia với xác suất $\frac12$.

1. Hãy tìm các trị riêng của $P$, và $\gamma$.
2. Với hàm chỉ thị $h$ của một đỉnh, hãy tìm $\mathcal{E}(h)$ và $\operatorname{Var}_\pi(h)$, và kiểm tra @prop:canp-variational.
3. Hãy làm như vậy với xích lười $\frac12(I + P)$. @eq:canp-lazy-mixing áp dụng được cho xích nào trong hai xích?
:::

::: exercise exr:canp-square-routes {level=1}
Lấy bước ngẫu nhiên lười trên chu trình $C_4$ với các trạng thái $0, 1, 2, 3$, với xác suất $\frac14$ cho mỗi bước tới một láng giềng.

1. Hãy định lộ trình cho mỗi cặp bằng một đường đi ngắn nhất, và cho hai cặp có khoảng cách $2$ luôn đi theo chiều tăng của các số modulo $4$. Chứng minh rằng $\rho = 3$ và $\ell = 2$.
2. Bây giờ hãy định lộ trình cho cặp $(x, x + 2)$ qua $x + 1$ nếu $x$ chẵn và qua $x - 1$ nếu $x$ lẻ. Chứng minh rằng $\rho = 2$.
3. Hãy so sánh các cận $\rho \ell$ của phần 1 và phần 2 với giá trị thật $1/\gamma = 2$.
:::

::: exercise exr:canp-p8 {level=1}
Lấy đường đi $P_8$ với các đỉnh $0, 1, \dots, 7$ và các cạnh $i(i+1)$. Cho $I = \{01, 23, 45, 67\}$ và $F = \{12, 34, 56\}$.

1. Hãy viết ra đường chính tắc $\Gamma_{IF}$ của @sec:canp-monomer-dimer. Mỗi bước là loại nước đi nào?
2. Hãy tìm tên $\eta$ tại mỗi bước, và kiểm tra rằng nó là một cặp ghép.
3. Hãy viết ra $\Gamma_{FI}$. Nó có phải là đường $\Gamma_{IF}$ theo thứ tự ngược lại không?
:::

::: exercise exr:canp-k22 {level=1}
Lấy đồ thị $K_{2,2}$, tức là chu trình $C_4$ với các cạnh $e_0 = 01$, $e_1 = 12$, $e_2 = 23$, $e_3 = 30$.

1. Hãy tìm $m_2$, $m_1$ và $q$.
2. Hãy vẽ các bước chuyển của xích Broder giữa $6$ trạng thái của nó, và chứng minh rằng đồ thị của nó là $K_{3,3}$ bỏ đi một cạnh.
3. Hãy chứng minh rằng $\gamma = (7 - \sqrt{17})/16$. So sánh giá trị này với cận của @thm:canp-broder.
:::

::: exercise exr:canp-p4-activities {level=1}
Lấy đường đi $P_4$, với $n = 4$, $m = 3$ và $\lambda^* = 1$.

1. Hãy tìm các hoạt độ của @prop:canp-activity-steps, và $r$. Kiểm tra công thức của $r$ và cận trên của nó.
2. Hãy tìm $Z(\lambda)$ và $r$ tỉ số $Z(\lambda_{i-1})/Z(\lambda_i)$. Kiểm tra rằng mỗi tỉ số ít nhất là $1/e$ và tích của chúng là $1/Z(1)$.
:::

::: exercise exr:canp-sizes {level=1}

1. Đồ thị lưới $3 \times 3$ có $1, 12, 44, 56, 18$ cặp ghép với $0, 1, 2, 3, 4$ cạnh. Chu trình $C_6$ có $1, 6, 9, 2$. Hãy kiểm tra @lem:canp-log-concave cho cả hai đồ thị.
2. Hãy chứng minh $m_0 m_2 \le m_1^2$ với mọi đồ thị mà không dùng @lem:canp-log-concave.
3. Hãy chứng minh rằng một dãy các số dương với $m_{k-1} m_{k+1} \le m_k^2$ với mọi $k$ không giảm cho tới một số hạng lớn nhất và không tăng sau số hạng đó.
:::

::: exercise exr:canp-cycle-routes {level=2}
Lấy bước ngẫu nhiên lười trên chu trình $C_n$, $n \ge 4$, với xác suất $\frac14$ cho mỗi bước tới một láng giềng, và định lộ trình cho mỗi cặp bằng một đường đi ngắn nhất. Khi $n$ chẵn, hãy định lộ trình cho các cặp có khoảng cách $n/2$ theo chiều tăng của các số.

1. Hãy chứng minh rằng $\rho = n/2 + 1$ với $n$ chẵn và $\rho = (n^2 - 1)/(2n)$ với $n$ lẻ, và $\ell = \lfloor n/2 \rfloor$.
2. Khe phổ là $\gamma = (1 - \cos(2\pi/n))/2$. Hãy chứng minh rằng cận $1/\gamma \le \rho \ell$ lớn quá một thừa số tiến tới $\pi^2/4$.
:::

::: exercise exr:canp-c6-transition {level=2}
Lấy xích Jerrum-Sinclair trên chu trình $C_6$ với các cạnh $01, 12, 23, 34, 45, 50$, và $\lambda = 1$. Cho $I = \{01, 23, 45\}$ và cho $t$ là nước đi xuống từ $I$ tới $I - 01$.

1. Hãy chứng minh rằng mọi cặp mà đường chính tắc của nó dùng $t$ đều có điểm đầu $I$.
2. Hãy chứng minh rằng $\Gamma_{IF}$ dùng $t$ với đúng $12$ cặp ghép $F$, và liệt kê chúng.
3. Hãy chứng minh rằng $\eta_t(I, F) = F$ với mỗi cặp ghép đó.
4. Hãy chứng minh rằng tải của $t$ là $8$, và so sánh nó với cận của @thm:canp-monomer-dimer.
:::

::: exercise exr:canp-even-cycle {level=2}
Cho $n \ge 2$, và lấy chu trình $C_{2n}$.

1. Hãy chứng minh rằng $m_n = 2$.
2. Hãy chứng minh rằng hai đỉnh $u \ne v$ là các lỗ của một cặp ghép gần hoàn hảo khi và chỉ khi khoảng cách giữa chúng dọc theo chu trình là lẻ, và khi đó cặp ghép là duy nhất.
3. Hãy suy ra rằng $m_{n-1} = n^2$ và $q = n^2/2$.
4. Với những $n$ nào thì $C_{2n}$ là dày theo nghĩa của @sec:canp-dense? @thm:canp-broder cho gì về khe phổ?
:::

::: exercise exr:canp-knn {level=2}
Lấy đồ thị hai phía đầy đủ $K_{n,n}$ với $n \ge 2$.

1. Hãy chứng minh rằng $m_n = n!$, $m_{n-1} = n^2 (n-1)!$ và $q = n$.
2. Trong chứng minh của @prop:canp-dense-ratio, hãy tìm ảnh của $f_{u,v}$ và kích thước của nó. Ở đây $m_{n-1} \le n^2 m_n$ lớn quá bao nhiêu lần?
3. @thm:canp-broder cho gì về khe phổ?
:::

::: exercise exr:canp-no-perfect {level=2}
Cho $n \ge 4$ chẵn và $h = n/2$. Lấy các phía $U = \{u_1, \dots, u_n\}$ và $W = \{w_1, \dots, w_n\}$. Nối $u_i$ với $w_j$ khi $i \le h + 1$ và $j \le h - 1$, và khi $i > h + 1$ và $j > h - 1$.

1. Hãy chứng minh rằng mỗi đỉnh có ít nhất $n/2 - 1$ láng giềng.
2. Hãy chứng minh rằng đồ thị không có cặp ghép hoàn hảo nào.
3. Bước nào của chứng minh của @prop:canp-dense-ratio không đúng với đồ thị này?
:::

::: exercise exr:canp-grid {level=2 compute=true}
Hãy viết một chương trình liệt kê các cặp ghép của một đồ thị, dựng ma trận chuyển của xích Jerrum-Sinclair, và tính tải của mỗi bước chuyển dưới các đường chính tắc của @sec:canp-monomer-dimer. Gói của chương này có thể dùng làm điểm bắt đầu.

1. Lấy đồ thị lưới $3 \times 3$, với $9$ đỉnh và $12$ cạnh, và $\lambda = 1$. Hãy tìm số cặp ghép và khe phổ của xích.
2. Hãy tìm $\rho$ và $\ell$, và so sánh $1/(\rho \ell)$ và cận của @thm:canp-monomer-dimer với khe phổ thật.
3. Hãy tìm trị riêng nhỏ nhất của xích. Tại sao nó không thể âm?
:::

::: exercise exr:canp-lean-matching {level=2 lean=true}
Một cặp ghép của một đồ thị với tập đỉnh hữu hạn $V$ có nhiều nhất $|V|/2$ cạnh. Hãy chứng minh điều này trên giấy, rồi trong Lean. Trong Mathlib, một đồ thị con $M$ của $G$ là một cặp ghép khi mỗi đỉnh của nó nằm trên đúng một cạnh của $M$.

```lean
import Mathlib

open SimpleGraph

open Classical in
theorem matching_two_mul_card_le {V : Type*} [Fintype V]
    {G : SimpleGraph V} {M : G.Subgraph} [Fintype M.verts]
    (h : M.IsMatching) :
    2 * M.coe.edgeFinset.card ≤ Fintype.card V := by
  sorry
```
:::

::: exercise exr:canp-flows {level=3}
Một *luồng* cho, với mỗi cặp có thứ tự $(x, y)$ gồm hai trạng thái khác nhau, một phân phối xác suất $\phi_{xy}$ trên các đường từ $x$ đến $y$ theo nghĩa của @def:canp-canonical-path. Độ tắc nghẽn của nó là
$$
\rho_\phi = \max_t \frac{1}{Q(t)} \sum_{x \ne y} \pi(x) \pi(y) \,
    \phi_{xy}(\{\Gamma : t \in \Gamma\}) ,
$$
và $\ell_\phi$ là độ dài lớn nhất của một đường có trọng số dương.

1. Hãy chứng minh rằng $1/\gamma \le \rho_\phi \ell_\phi$ với một xích khả nghịch tối giản. Hãy bắt đầu từ chứng minh của @thm:canp-canonical-paths, và lấy trung bình trên các đường của mỗi cặp.
2. Trên bước ngẫu nhiên lười của @exr:canp-cycle-routes với $n$ chẵn, hãy gửi mỗi cặp có khoảng cách $n/2$ một nửa theo mỗi chiều. Chứng minh rằng $\rho_\phi = n/2$.
3. Sinclair phát biểu dạng luồng của các cận của ông [@sinclair1992, Section 4]. Tại sao độ tắc nghẽn nhỏ nhất của một luồng không bao giờ lớn hơn độ tắc nghẽn của hệ đường đơn tốt nhất?
:::

::: exercise exr:canp-trees {level=3}
Cho $H$ là một đồ thị liên thông có $N$ đỉnh và $m$ cạnh. Xích trao đổi trên các cây khung của $H$ ở lại với xác suất $\frac12$. Nếu không, nó chọn một cạnh $e$ của $H$ và một cạnh $f$ của cây hiện tại $T$ một cách ngẫu nhiên đều, và nó đi tới $T + e - f$ nếu đây là một cây khung khác $T$.

1. Hãy chứng minh rằng mỗi nước đi có xác suất $1/(2m(N - 1))$, và phân phối đều là dừng.
2. Từ $T$ đến $U$, hãy thêm các cạnh của $U - T$ theo một thứ tự cố định. Mỗi cạnh được thêm khép một chu trình trong cây hiện tại. Hãy bỏ cạnh nhỏ nhất của chu trình này không nằm trong $U$. Chứng minh rằng một cạnh như vậy tồn tại, mỗi trạng thái là một cây khung, và các trạng thái đôi một khác nhau.
3. Hãy chứng minh rằng $\ell \le N - 1$.
4. Với $H = K_4$, có $16$ cây khung. Hãy chứng minh rằng $\rho = \frac94 c$, trong đó $c$ là số lớn nhất các cặp có lộ trình dùng một bước chuyển. Một chương trình tìm được $c = 7$. Hãy so sánh cận của @thm:canp-canonical-paths với khe phổ thật $\frac19$.
:::

::: exercise exr:canp-mihail-vazirani {level=3}
*Đồ thị các cơ sở* của một matroid nối hai cơ sở $B, B'$ khi $|B \oplus B'| = 2$. *Độ giãn nở cạnh* của nó là giá trị nhỏ nhất của $e(S, S^c)/|S|$ trên các tập $S$ gồm các cơ sở, với $S$ chứa ít nhất một cơ sở và nhiều nhất một nửa số cơ sở. Ở đây $e(S, S^c)$ là số cạnh từ $S$ tới phần bù của nó.

1. Các cơ sở của matroid đều hạng $2$ trên $4$ phần tử là các tập con $2$ phần tử của $\{1, 2, 3, 4\}$. Hãy chứng minh rằng độ giãn nở cạnh là $2$.
2. Cho $1 \le r \le n - 1$, và lấy các tập con $r$ phần tử của một tập $n$ phần tử làm các cơ sở. Với mỗi cặp có thứ tự $(A, B)$, hãy chia đều một đơn vị trên các đường đi ngắn nhất từ $A$ đến $B$. Chứng minh rằng mỗi cạnh có hướng mang cùng một tải, và tải này là $\binom{n}{r}/n$.
3. Hãy suy ra rằng độ giãn nở cạnh của đồ thị các cơ sở này ít nhất là $n/2$.
4. Một phép tìm kiếm trên mọi tập cho độ giãn nở cạnh $\frac94$ với $16$ cây khung của $K_4$. Hãy kiểm tra rằng mỗi cây riêng lẻ có ít nhất $6$ láng giềng trong đồ thị các cơ sở.
:::
