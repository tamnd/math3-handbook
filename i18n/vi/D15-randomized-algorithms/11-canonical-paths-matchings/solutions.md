---
title: "Lời giải"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/solutions.md
source_hash: "4720a3e9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:canp-opening

1. Cạnh này lật bit $3$, nên theo @ex:canp-cube-loads, chúng ta cần $y_1 y_2 = 11$, $x_3 = 0$ và $y_3 = 1$, với $x_1, x_2$ tự do. Các cặp là $(000, 111)$, $(010, 111)$, $(100, 111)$ và $(110, 111)$.
2. Có. Hãy đảo thứ tự các bit trong mọi từ. Phép đảo này gửi các lộ trình mới tới các lộ trình cũ và gửi các cạnh có hướng tới các cạnh có hướng, nên mỗi cạnh có hướng vẫn mang $4$ lộ trình.
:::

::: answer chk:canp-dirichlet

1. Ở đây $\pi = \frac14$ và $Q(x, x \pm 1) = \frac1{16}$. Hàm chỉ thay đổi trên các cạnh $12$ và $30$, nên $\mathcal{E}(f) = \frac12 \cdot 4 \cdot \frac1{16} = \frac18$, và $\operatorname{Var}_\pi(f) = \frac14$. Tỉ số là $\frac12$, và số này bằng $\gamma$ của xích này.
2. Nó cho $\lceil 100 \ln(4 \cdot 2^{20}) \rceil = \lceil 2200 \ln 2 \rceil = 1525$.
:::

::: answer chk:canp-paths

1. Phép đổi thứ tự của các tổng. Tổng bên trong trên $t \in \Gamma_{xy}$ chỉ đếm mỗi bước chuyển một lần nếu đường dùng bước chuyển đó nhiều nhất một lần.
2. Ở đây $\rho = \ell = 10$, nên $1/(\rho \ell) = \frac1{100}$ và $1/(8 \rho^2) = \frac1{800}$. Khe phổ thật là $\frac1{10}$.
:::

::: answer chk:canp-monomer-dimer

1. Các cặp ghép là $\emptyset$, $\{01\}$ và $\{12\}$, và $m = 2$. Các nước đi là các nước đi lên từ $\emptyset$, các nước đi xuống trở về $\emptyset$, và các nước đi trượt giữa $\{01\}$ và $\{12\}$, vì đỉnh $1$ được phủ còn đầu mút kia tự do. Mỗi nước đi có xác suất $\frac14$, và mỗi trạng thái ở lại với xác suất $\frac12$.
2. Tại bước đầu tiên, $M \cup M' = M = I$, nên $\eta = I \oplus F \oplus I = F = \{12, 34, 56, 70\}$.
:::

::: answer chk:canp-count

1. $P_6$ có $m = 5$ cạnh, nên $m \lambda^* = 5$, và $r = 1 + \lceil \ln 5 / \ln \frac43 \rceil = 1 + \lceil 5.59 \rceil = 7$.
2. Ở đây $X = (\lambda_0/\lambda_1)^{|M|} = 0^{|M|}$. Số này bằng $1$ khi $|M| = 0$ và bằng $0$ khi $|M| \ge 1$.
:::

::: answer chk:canp-broder

1. Từ một cặp ghép hoàn hảo, có $3$ nước đi xuống. Một cặp ghép gần hoàn hảo có $5$ nước đi. Đó là nước đi lên tại $uv$, $2$ nước đi trượt dọc theo các cạnh từ $u$ tới các đỉnh được phủ của $W$, và $2$ nước đi trượt dọc theo các cạnh từ $v$ tới các đỉnh được phủ của $U$.
2. Một chu trình bắt đầu bằng một nước đi xuống. Từ một cặp ghép gần hoàn hảo, nước đi này cho $n - 2$ cạnh, và đó không phải là một trạng thái của xích. Đường đi giữa hai lỗ bắt đầu bằng một cạnh của cặp ghép hoàn hảo, nên nó không cần nước đi xuống.
:::

::: answer chk:canp-dense

1. Không. Nó có $n = 5$, và mỗi đỉnh có $2 < \frac52$ láng giềng. Tỉ số $q = \frac{25}{2}$ của nó vẫn không quá $n^2 = 25$.
2. Đồ thị là hai phía và $v \in W$, nên các láng giềng của $v$ nằm trong $U$. Trong trường hợp 2, $uv$ không phải là một cạnh, nên chúng nằm trong $U - u$. Các lỗ duy nhất của $N$ là $u$ và $v$, nên mọi đỉnh của $U - u$ đều được phủ.
:::

::: answer chk:canp-fails

1. Đỉnh $u$ có láng giềng duy nhất $a_1$, và $v$ có láng giềng duy nhất $b_1$. Vậy $u a_1$ và $b_1 v$ nằm trong mọi cặp ghép hoàn hảo, và mỗi đường đi trong hai đường đi của hình lục giác từ $a_1$ đến $b_1$ giữ lại cạnh ở giữa của nó. Với các lỗ $u, v$, cặp ghép là một trong $2$ cặp ghép hoàn hảo của hình lục giác.
2. Không. Một phía có $3k + 1$ đỉnh, và $u$ có $1 < (3k + 1)/2$ láng giềng với mọi $k \ge 1$.
:::

## Bài tập

::: solution exr:canp-two-state

1. $\pi = (b, a)/(a + b)$. Các trị riêng là $1$ và $1 - a - b$, nên $\gamma = a + b$.
2. Với $\Delta = f(0) - f(1)$, ta được $\mathcal{E}(f) = \pi(0) a \Delta^2 = \frac{ab}{a + b} \Delta^2$ và $\operatorname{Var}_\pi(f) = \pi(0) \pi(1) \Delta^2 = \frac{ab}{(a + b)^2} \Delta^2$. Tỉ số là $a + b$.
3. Các đường là các bước đơn, nên $\ell = 1$. Tải của $(0, 1)$ là $\pi(0) \pi(1) / (\pi(0) a) = \pi(1)/a = 1/(a + b)$, và tải của $(1, 0)$ là $\pi(0)/b = 1/(a + b)$.
:::

::: solution exr:canp-k3-dirichlet

1. $P = \frac12(J - I)$, trong đó $J$ là ma trận gồm toàn số một. Các trị riêng của nó là $1$ và $-\frac12$ (hai lần), nên $\gamma = \frac32$.
2. Bốn cặp có thứ tự làm thay đổi $h$, mỗi cặp với $Q = \frac16$, nên $\mathcal{E}(h) = \frac13$. Ngoài ra $\operatorname{Var}_\pi(h) = \frac13 \cdot \frac23 = \frac29$. Tỉ số là $\frac32 = \gamma$, nên $h$ đạt giá trị nhỏ nhất.
3. Xích lười có các trị riêng $1, \frac14, \frac14$ và $\gamma = \frac34$. Luồng của nó bằng một nửa luồng cũ, nên $\mathcal{E}(h) = \frac16$ và tỉ số là $\frac34$. @eq:canp-lazy-mixing chỉ áp dụng được cho xích lười. Xích thứ nhất có một trị riêng âm.
:::

::: solution exr:canp-square-routes

1. Ở đây $\pi = \frac14$ và $Q(t) = \frac1{16}$, nên tải của $t$ là số cặp có lộ trình dùng $t$. Bước từ $x$ tới $x + 1$ mang $(x, x + 1)$, $(x, x + 2)$ và $(x - 1, x + 1)$. Bước từ $x + 1$ tới $x$ chỉ mang $(x + 1, x)$. Vậy $\rho = 3$, và $\ell = 2$.
2. Mỗi bước mang cặp của chính nó và một cặp có khoảng cách $2$. Chẳng hạn, $0 \to 1$ mang $(0, 1)$ và $(0, 2)$, và $1 \to 0$ mang $(1, 0)$ và $(1, 3)$. Vậy $\rho = 2$.
3. Các cận là $\rho \ell = 6$ và $4$, so với giá trị thật $2$.
:::

::: solution exr:canp-p8

1. $I \oplus F$ là toàn bộ đường đi, được liệt kê từ $0$, và $e_1 = 01 \in I$. Các bước là nước đi xuống của $01$, rồi các nước đi trượt $+12 - 23$, $+34 - 45$ và $+56 - 67$. Các trạng thái là $\{01, 23, 45, 67\}$, $\{23, 45, 67\}$, $\{12, 45, 67\}$, $\{12, 34, 67\}$ và $\{12, 34, 56\}$.
2. Ở đây $\tau = 0$. Các tên là $\{12, 34, 56\}$, $\{01, 34, 56\}$, $\{01, 23, 56\}$ và $\{01, 23, 45\}$. Mỗi tên là một cặp ghép.
3. Từ $F$, cạnh đầu tiên $01$ không nằm trong điểm đầu, nên không có nước đi xuống. Các bước là các nước đi trượt $+01 - 12$, $+23 - 34$, $+45 - 56$ và nước đi lên của $67$. Các trạng thái $\{01, 34, 56\}$, $\{01, 23, 56\}$ và $\{01, 23, 45\}$ của nó không xuất hiện trong $\Gamma_{IF}$, nên nó không phải là đường ngược.
:::

::: solution exr:canp-k22

1. $m_2 = 2$, $m_1 = 4$ và $q = 2 = n$.
2. Cặp ghép hoàn hảo $\{e_0, e_2\}$ đi tới $\{e_0\}$ và $\{e_2\}$, và $\{e_1, e_3\}$ đi tới $\{e_1\}$ và $\{e_3\}$. Trạng thái $\{e_0\}$ có các lỗ $2, 3$. Nó đi lên tới $\{e_0, e_2\}$, và bằng các nước đi trượt dọc theo $e_1$ và $e_3$ tới $\{e_1\}$ và $\{e_3\}$. Các cạnh đơn khác cũng như vậy. Vậy các tập $\{\{e_0\}, \{e_2\}, \{e_1, e_3\}\}$ và $\{\{e_1\}, \{e_3\}, \{e_0, e_2\}\}$ được nối với nhau hoàn toàn, trừ việc hai cặp ghép hoàn hảo không được nối với nhau.
3. Mỗi nước đi có xác suất $\frac18$, nên $P = I - \frac18 L$, trong đó $L$ là ma trận Laplace của đồ thị này. Viết $a, b$ cho các giá trị của một hàm trên $\{e_0\}, \{e_2\}$ và trên $\{e_1, e_3\}$, và $c, d$ cho các giá trị của nó trên $\{e_1\}, \{e_3\}$ và trên $\{e_0, e_2\}$. Các hàm với $c = -a$ và $d = -b$ cho ma trận với các hàng $(5, 1)$ và $(2, 2)$, có các trị riêng $(7 \pm \sqrt{17})/2$. Các hàm với $c = a$ và $d = b$ cho $0$ và $3$, và các hiệu bên trong các cặp cho $3$ (hai lần). Vậy trị riêng dương nhỏ nhất của $L$ là $(7 - \sqrt{17})/2$, và $\gamma = (7 - \sqrt{17})/16 \approx 0.180$. Định lý chỉ cho $1/(8 \cdot 4 \cdot 2 \cdot 9) = \frac1{576}$.
:::

::: solution exr:canp-p4-activities

1. $\lambda_1 = \frac13$, $\lambda_2 = \frac12$, $\lambda_3 = \frac34$, rồi $\frac98$ được hạ xuống $\lambda_4 = 1$, nên $r = 4$. Công thức cho $1 + \lceil \ln 3 / \ln \frac32 \rceil = 1 + \lceil 2.71 \rceil = 4 \le 2 + 3 \ln 3 \approx 5.30$.
2. $Z(\lambda) = 1 + 3\lambda + \lambda^2$, với $Z(0) = 1$, $Z(\frac13) = \frac{19}{9}$, $Z(\frac12) = \frac{11}{4}$, $Z(\frac34) = \frac{61}{16}$ và $Z(1) = 5$. Các tỉ số $\frac9{19} \approx 0.47$, $\frac{76}{99} \approx 0.77$, $\frac{44}{61} \approx 0.72$ và $\frac{61}{80} \approx 0.76$ đều lớn hơn $1/e \approx 0.37$, và tích của chúng là $\frac15$.
:::

::: solution exr:canp-sizes

1. Lưới: $1 \cdot 44 \le 12^2$, $12 \cdot 56 = 672 \le 44^2$ và $44 \cdot 18 = 792 \le 56^2$. Chu trình: $1 \cdot 9 \le 6^2$ và $6 \cdot 2 \le 9^2$.
2. $m_0 = 1$, và một cặp ghép có $2$ cạnh là một cặp cạnh, nên $m_2 \le \binom{m_1}{2} \le m_1^2$.
3. Bất đẳng thức nói rằng $m_{k+1}/m_k \le m_k/m_{k-1}$. Vậy các tỉ số của các số hạng liên tiếp không tăng. Khi các tỉ số còn lớn hơn $1$ thì các số hạng tăng. Sau tỉ số đầu tiên không quá $1$, mọi tỉ số về sau đều không quá $1$, nên các số hạng không tăng trở lại. Vậy dãy không giảm cho tới một số hạng lớn nhất và không tăng sau số hạng đó.
:::

::: solution exr:canp-cycle-routes

1. Ở đây $\pi = 1/n$ và $Q(t) = 1/(4n)$, nên tải của $t$ bằng $4/n$ nhân với số cặp đi qua $t$. Một bước đi lên mang $d$ cặp ở mỗi khoảng cách $d < n/2$, và với $n$ chẵn còn mang thêm $n/2$ cặp ở khoảng cách $n/2$. Với $n$ chẵn, số cặp là $\frac12 (\frac n2 - 1) \frac n2 + \frac n2 = \frac{n^2}{8} + \frac n4$, với tải $n/2 + 1$. Một bước đi xuống mang ít cặp hơn. Với $n$ lẻ, cả hai chiều đều mang $(n^2 - 1)/8$ cặp, với tải $(n^2 - 1)/(2n)$. Lộ trình dài nhất có $\lfloor n/2 \rfloor$ bước.
2. $\rho \ell$ xấp xỉ $n^2/4$, và $1/\gamma = 2/(1 - \cos(2\pi/n))$ xấp xỉ $n^2/\pi^2$, vì $1 - \cos x$ xấp xỉ $x^2/2$. Thương tiến tới $\pi^2/4 \approx 2.47$.
:::

::: solution exr:canp-c6-transition

1. Thành phần của $I \oplus F$ chứa cạnh $01$ thì chứa đỉnh $0$, nên nó được xử lý trước tiên. Nước đi xuống của $01$ chỉ có thể là bước đầu tiên của nó, nên cặp ghép hiện tại vẫn là điểm đầu.
2. Bước này xảy ra khi $01$ là $e_1$ của thành phần chứa nó. Nếu $50 \notin F$, thành phần là một đường đi có đầu mút $0$, đỉnh nhỏ nhất. Nếu $50 \in F$ và $12 \notin F$, nó là một đường đi có đầu mút $1$, và đầu mút kia của nó lớn hơn. Nếu $F$ chứa $50$ và $12$, thành phần là toàn bộ chu trình với $F = \{12, 34, 50\}$, và cặp ghép này thỏa mãn, còn với $F = \{12, 50\}$ thì nó là một đường đi mà đầu mút $3$ của nó đứng trước. Trong $13$ cặp ghép không chứa $01$, mọi cặp ghép trừ $\{12, 50\}$ đều thỏa mãn. Đó là $\emptyset$, năm cạnh khác $01$, $\{23, 45\}$, $\{12, 45\}$, $\{12, 34\}$, $\{34, 50\}$, $\{23, 50\}$ và $\{12, 34, 50\}$.
3. $M \cup M' = I$ và $\tau = 0$, nên $\eta = I \oplus F \oplus I = F$.
4. $\pi = \frac1{18}$ và $Q(t) = \frac1{12} \cdot \frac1{18}$, nên tải là $12 \cdot 18^{-2} \cdot 12 \cdot 18 = 8$. Cận là $2 m \bar\lambda^2 = 12$. Chương trình xác nhận rằng bước chuyển này có tải lớn nhất.
:::

::: solution exr:canp-even-cycle

1. Đỉnh được ghép với đỉnh $0$ là $1$ hoặc $2n - 1$, và khi đó phần còn lại là bắt buộc.
2. Một cặp ghép gần hoàn hảo với các lỗ $u, v$ là một cặp ghép hoàn hảo của hai cung của chu trình nằm giữa $u$ và $v$. Với khoảng cách $d$, các cung này là các đường đi có $d - 1$ và $2n - d - 1$ đỉnh. Một đường đi có một cặp ghép hoàn hảo khi và chỉ khi số đỉnh của nó là chẵn, và khi đó nó có đúng một cặp ghép hoàn hảo.
3. Các cặp ở khoảng cách lẻ là các cặp gồm một đỉnh chẵn và một đỉnh lẻ, nên có $n \cdot n$ cặp như vậy. Vậy $m_{n-1} = n^2$ và $q = n^2/2$.
4. Mỗi đỉnh có $2$ láng giềng, nên $C_{2n}$ là dày khi và chỉ khi $n \le 4$. Với $m = 2n$, định lý cho $\gamma \ge 1/(4 n^2 (n^2 + 2)^2)$.
:::

::: solution exr:canp-knn

1. Các cặp ghép hoàn hảo là các hoán vị, nên $m_n = n!$. Một cặp ghép gần hoàn hảo được xác định bởi các lỗ $u \in U$, $v \in W$ của nó và một cặp ghép hoàn hảo của phần còn lại, tức là $K_{n-1, n-1}$. Vậy $m_{n-1} = n^2 (n-1)!$ và $q = n$.
2. Mỗi $uv$ là một cạnh, nên $f_{u,v}(N) = N + uv$. Ảnh của nó là tập $(n-1)!$ cặp ghép hoàn hảo chứa $uv$, một tỉ phần $1/n$ của tất cả. Vậy cận lớn quá một thừa số $n$.
3. Với $m = n^2$, nó cho $\gamma \ge 1/(8 n^3 (n + 1)^2)$.
:::

::: solution exr:canp-no-perfect

1. Các đỉnh $u_1, \dots, u_{h+1}$ và $w_h, \dots, w_n$ có $h - 1$ láng giềng, và các đỉnh khác có $h + 1$ láng giềng.
2. Tập $S = \{u_1, \dots, u_{h+1}\}$ có $N(S) = \{w_1, \dots, w_{h-1}\}$, và $|N(S)| < |S|$. Theo định lý Hall (@thm:hall), không cặp ghép nào phủ $U$.
3. Bước kiểm tra điều kiện Hall. Với $|S| = h + 1$, một đỉnh $w$ có $h - 1$ láng giềng thỏa mãn $|N(w)| + |S| = n$, không lớn hơn $n$, nên $w$ không nhất thiết có một láng giềng trong $S$.
:::

::: solution exr:canp-grid
Phép thử `TestGrid` của gói làm việc này. Lưới có $131$ cặp ghép, với $1, 12, 44, 56, 18$ cặp ghép có kích thước từ $0$ đến $4$, và $\gamma = 0.0954241014$. Các đường chính tắc cho $\rho = \frac{2232}{131} \approx 17.04$ và $\ell = 6$, nên $1/(\rho \ell) \approx 0.0098$. Định lý cho $1/(2nm) = \frac1{216} \approx 0.0046$, nhỏ hơn khe phổ thật khoảng $20$ lần. Trị riêng nhỏ nhất xấp xỉ $0.315$. Nó không thể âm, vì $P = \frac12 (I + K)$ với một ma trận ngẫu nhiên $K$ khả nghịch đối với cùng phân phối, và các trị riêng của $K$ nằm trong $[-1, 1]$.
:::

::: solution exr:canp-lean-matching
Mỗi đỉnh của $M$ nằm trên đúng một cạnh của $M$, và mỗi cạnh có hai đỉnh. Vậy $M$ có đúng $2 |E(M)|$ đỉnh, và các đỉnh này nằm trong số $|V|$ đỉnh của $G$. Trong Lean, tổng các bậc trong $M$ là $2 |E(M)|$, và mỗi bậc bằng $1$. Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib tại commit của [@mathlib2026].

```lean
import Mathlib

open SimpleGraph

open Classical in
theorem matching_two_mul_card_le {V : Type*} [Fintype V]
    {G : SimpleGraph V} {M : G.Subgraph} [Fintype M.verts]
    (h : M.IsMatching) :
    2 * M.coe.edgeFinset.card ≤ Fintype.card V := by
  have hv : M.verts.toFinset.card = 2 * M.coe.edgeFinset.card := by
    rw [← M.coe.sum_degrees_eq_twice_card_edges]
    rw [Finset.sum_congr rfl (g := fun _ => 1) (fun x _ => by
      rw [Subgraph.coe_degree]
      convert (Subgraph.isMatching_iff_forall_degree.1 h) x.1 x.2)]
    simp only [Finset.sum_const, smul_eq_mul, mul_one, Finset.card_univ]
    convert Set.toFinset_card M.verts
  rw [← hv]
  exact Finset.card_le_univ _
```
:::

::: solution exr:canp-flows

1. Với mọi đường $\Gamma$ từ $x$ đến $y$, bước Cauchy-Schwarz của chứng minh cho $(f(x) - f(y))^2 \le \ell_\phi \sum_{t \in \Gamma} df(t)^2$ khi $\phi_{xy}(\Gamma) > 0$. Hãy lấy trung bình bất đẳng thức này trên $\Gamma$ theo phân phối $\phi_{xy}$. Điều này cho $(f(x) - f(y))^2 \le \ell_\phi \sum_t df(t)^2 \, \phi_{xy}(\{\Gamma : t \in \Gamma\})$. Hãy nhân với $\pi(x) \pi(y)$, lấy tổng, và đổi thứ tự của các tổng như trong chứng minh. Khi đó định nghĩa của $\rho_\phi$ cho $\operatorname{Var}_\pi(f) \le \rho_\phi \ell_\phi \mathcal{E}(f)$.
2. Bây giờ một bước đi lên mang $\frac{n^2}{8} - \frac n4$ cặp ở các khoảng cách nhỏ hơn $n/2$, và một nửa của $n/2$ cặp ở khoảng cách $n/2$, tổng cộng là $n^2/8$. Tải là $\frac4n \cdot \frac{n^2}{8} = \frac n2$, và các bước đi xuống cho cùng giá trị.
3. Một hệ đường đơn là luồng trong đó mỗi phân phối $\phi_{xy}$ là một khối lượng điểm.
:::

::: solution exr:canp-trees

1. Nếu $T' = T + e - f \ne T$ là một cây thì $e$ và $f$ được xác định bởi $T'$. Vậy xác suất là $\frac12 \cdot \frac1m \cdot \frac1{N-1}$. Xích là đối xứng, nên phân phối đều là dừng.
2. Thêm $e$ vào một cây khung khép đúng một chu trình. Chu trình này không nằm trong cây $U$, nên nó có một cạnh nằm ngoài $U$. Bỏ một cạnh của chu trình giữ cho đồ thị liên thông với $N - 1$ cạnh, nên kết quả là một cây khung. Mỗi bước thêm một cạnh của $U$ và bỏ một cạnh nằm ngoài $U$, nên số cạnh chung với $U$ tăng $1$ tại mỗi bước, và các trạng thái đôi một khác nhau. Các cạnh của $U$ không bao giờ bị bỏ, nên trạng thái cuối cùng chứa $U$ và bằng $U$.
3. Lộ trình có $|U - T| \le N - 1$ bước.
4. Ở đây $\pi = \frac1{16}$ và $Q(t) = \frac1{16} \cdot \frac1{36}$, nên tải là $c \cdot \frac1{256} \cdot 576 = \frac94 c$. Vậy $\rho = \frac{63}{4}$, $\ell = 3$ và $1/(\rho \ell) = \frac4{189} \approx 0.021$, nhỏ hơn $\frac19$ khoảng $5$ lần.
:::

::: solution exr:canp-mihail-vazirani

1. Đồ thị là hình bát diện, với $6$ đỉnh bậc $4$. Một đỉnh đơn cho $4$. Hai đỉnh cho $\frac62$ hoặc $\frac82$. Ba đỉnh tạo thành một tam giác có $6$ cạnh tới phần còn lại, và điều này cho $2$. Ba đỉnh khác cho $\frac83$.
2. Một hoán vị của $n$ phần tử gửi đồ thị vào chính nó và gửi các đường đi ngắn nhất tới các đường đi ngắn nhất. Các hoán vị tác động bắc cầu trên các cạnh có hướng, và các cạnh này là các bộ ba gồm một tập $A$, một $a \in A$ và một $b \notin A$. Vậy mọi tải đều bằng nhau. Khoảng cách từ $A$ đến $B$ là $|A - B|$, và $\sum_B |A - B| = r \binom{n-1}{r}$. Có $\binom nr r (n - r)$ cạnh có hướng. Vậy tải là $\binom{n-1}{r}/(n - r) = \binom nr / n$.
3. Tất cả $|S| |S^c|$ đơn vị từ $S$ đến $S^c$ đều đi qua một cạnh có hướng từ $S$ đến $S^c$. Vậy $|S| |S^c| \le e(S, S^c) \binom nr / n$, và $e(S, S^c)/|S| \ge n |S^c| / \binom nr \ge n/2$.
4. Mỗi cây trong $12$ cây là đường đi có $7$ láng giềng. Cạnh nối hai đầu mút khép một chu trình độ dài $4$ với $3$ lựa chọn, và hai cạnh kia khép các tam giác với $2$ lựa chọn mỗi cạnh. $4$ hình sao có $3 \cdot 2 = 6$ láng giềng.
:::
