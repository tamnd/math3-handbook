---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/solutions.md
source_hash: "698fe258"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zsl-opening

1. $\chi(\mathcal{A}, t) = t^2 - 2t + 1$, với $\chi(-1) = 4$ và $\chi(1) = 0$. Hai đường thẳng tạo ra $4$ phần, và không phần nào bị chặn.
2. Dự đoán là $\chi(-1) = 11$ phần và $\chi(1) = 3$ phần bị chặn. Một hình vẽ cho thấy $11$ phần, và $3$ phần trong số đó bị chặn.
:::

::: answer chk:zsl-regions

1. Dùng các hàm $x$, $y$ và $x + y - 1$. Các vectơ dấu $(+, +, -)$ (tam giác), $(+, +, +)$, $(-, +, -)$, $(-, +, +)$, $(+, -, -)$, $(+, -, +)$ và $(-, -, -)$ xuất hiện. Vectơ $(-, -, +)$ không xuất hiện, vì $x < 0$ và $y < 0$ cho $x + y < 1$.
2. Hạng bằng $1$. Dạng cốt yếu là hai điểm $0$ và $1$ của $\mathbb{R}$. Miền bị chặn tương đối là dải $0 < x < 1$.
:::

::: answer chk:zsl-theorem

1. $\mathcal{A}' = \{x = 0, y = 0\}$ có hạng $2 = \operatorname{rank} \mathcal{A}$, nên phần 3 áp dụng được. $\mathcal{A}''$ là một điểm $y = 0$ trên đường thẳng $x = 1$. Khi đó với $R$: $6 = 4 + 2$, và với $B$: $0 = 0 + 0$.
2. $\chi = t^n - t^{n-1}$ và hạng bằng $1$. Vậy $R = 1 + 1 = 2$ và $B = -(1 - 1) = 0$.
:::

::: answer chk:zsl-counting

1. $R = \binom{m}{0} + \binom{m}{1} = m + 1$ và $B = \binom{m-1}{1} = m - 1$, như trong @ex:zsl-line.
2. $\chi(\mathcal{S}_3, t) = t (t - 3)^2$ cho $\chi(-1) = -16$ và $\chi(1) = 4$. Vậy $R = (-1)^3 (-16) = 16$, và $B = (-1)^2 \cdot 4 = 4$, vì hạng bằng $2$.
:::

::: answer chk:zsl-orientations

1. Các định hướng $1 \to 2 \to 3$, $1 \to 2 \leftarrow 3$, $1 \leftarrow 2 \to 3$ và $1 \leftarrow 2 \leftarrow 3$ đều không chu trình. Chúng tương ứng với các miền $x_1 < x_2 < x_3$, $\{x_1 < x_2, x_3 < x_2\}$, $\{x_2 < x_1, x_2 < x_3\}$ và $x_3 < x_2 < x_1$.
2. Cả ba cạnh phải cùng hướng, nếu không thì hai trong số chúng tạo thành một chu trình. Vậy có $2$ định hướng. Ngoài ra $P(G, t) = t (t - 1)$ và $P(G, -1) = 2$.
:::

::: answer chk:zsl-faces

1. Một điểm, $6$ tia và $6$ miền: $1 - 6 + 6 = 1 = (-1)^2$.
2. Có $m$ điểm và $m + 1$ khoảng mở: $m - (m + 1) = -1$.
:::

::: answer chk:zsl-beta

1. Ở đây $r = 1$ và $r(A) = 1$ với $A \neq \emptyset$. Vậy $\beta = -\bigl( 3 \cdot (-1) + 3 \cdot 1 + (-1) \bigr) = 1$.
2. $\beta = 0 - 1 - 1 + 2 = 0$. Đưa một đường thẳng ra vô cực. Đường thẳng còn lại cho một điểm trên một đường thẳng, với $2$ miền và không miền nào bị chặn. Vậy $R(\mathcal{A}) = 4 = 2 \cdot 2$ và $B = 0$.
:::

::: answer chk:zsl-shi

1. Miền $0 < x_1 - x_2 < 1$ là $R_0$, với nhãn $11$. Miền $x_1 - x_2 > 1$ nằm phía sau $x_1 - x_2 = 1$, với nhãn $21$. Miền $x_1 < x_2$ nằm phía sau $x_1 = x_2$, với nhãn $12$.
2. Xe $1$ đỗ ở chỗ $3$. Xe $2$ thấy chỗ $3$ đã có xe và đỗ ở chỗ $1$. Chỗ $2$ còn trống. Vậy $k = 1$, và $w + 1 = (1, 1)$.
:::

## Bài tập

::: solution exr:zsl-parking-two
Các dãy $11$, $12$, $21$ cho $e = 3$; các dãy $22$, $23$, $32$ cho $e = 1$; các dãy $13$, $31$, $33$ cho $e = 2$. Các lớp là $\{11, 22, 33\}$, $\{12, 23, 31\}$ và $\{21, 32, 13\}$, với $e = 3, 1, 2$ trong mỗi lớp.
:::

::: solution exr:zsl-four-lines
Có. Bốn đường thẳng đi qua một điểm tạo ra $8$ miền. Điểm đó có $\mu = 3$, nên $\chi = t^2 - 4t + 3$, với $\chi(-1) = 8$. Ba đường thẳng song song và một đường thẳng nữa cho cùng $\chi$ đó.
:::

::: solution exr:zsl-planes
Đặt $\Phi(n, m) = \sum_{i=0}^{n} \binom{m}{i}$. Hàm này tăng theo $m$, và theo quy tắc Pascal, ta có $\Phi(n, m - 1) + \Phi(n - 1, m - 1) = \Phi(n, m)$. Ta chỉ ra $R(\mathcal{A}) \le \Phi(n, m)$ bằng quy nạp theo $n + m$. Nếu $m = 0$, thì $R = 1$; trường hợp này bao gồm $n = 0$. Cho $n, m \ge 1$ và $H \in \mathcal{A}$. Khi đó $\mathcal{A}'$ có $m - 1$ siêu phẳng trong $\mathbb{R}^n$, và $\mathcal{A}''$ có nhiều nhất $m - 1$ siêu phẳng trong $H$, với số chiều $n - 1$. Theo phần 1 của @lem:zsl-recursion, $R(\mathcal{A}) \le \Phi(n, m - 1) + \Phi(n - 1, m - 1) = \Phi(n, m)$. Theo @cor:zsl-general-position, đẳng thức xảy ra ở vị trí tổng quát. Các siêu phẳng $\sum_{i=1}^{n} k^{n-i} x_i = k^n$ với $k = 1, \dots, m$ ở vị trí tổng quát, theo lập luận của @ex:zsl-five-planes. Với các mặt phẳng, cận là $1 + m + \binom{m}{2} + \binom{m}{3} = (m^3 + 5m + 6)/6$.
:::

::: solution exr:zsl-type-b
Một điểm nằm ngoài $\mathcal{A}$ khi và chỉ khi các $x_i$ khác $0$ và các $\lvert x_i \rvert$ khác nhau. Vectơ dấu của nó cho các dấu $\varepsilon_i$ của các $x_i$. Với $i < j$, ta có $\lvert x_i \rvert > \lvert x_j \rvert$ khi và chỉ khi $(x_i - x_j)(x_i + x_j) > 0$, nên vectơ dấu cũng cho thứ tự của các $\lvert x_i \rvert$. Ngược lại, các dấu và thứ tự này cho dấu của mỗi $x_i \pm x_j$. Mỗi lựa chọn đều xuất hiện: lấy $x_i = \varepsilon_i w(i)$ với một hoán vị $w$. Vậy $R = 2^n n!$. Ngoài ra $(-1)^n \chi(-1) = \prod_{k=1}^{n} (2k - 1 + 1) = 2^n n!$.
:::

::: solution exr:zsl-catalan
Như với sắp xếp Shi (@exr:zsl-shi-bounded), hạng bằng $n - 1$. Theo @eq:har-catalan, $\chi(1) = \prod_{k=n+1}^{2n-1} (1 - k) = (-1)^{n-1} (2n - 2)! / (n - 1)!$. Vậy theo @eq:gf-catalan-formula, $B = (2n - 2)! / (n - 1)! = n! \, C_{n-1}$. Với $n = 3$: $6 \cdot 2 = 12$.
:::

::: solution exr:zsl-shi-bounded
Các vectơ pháp tuyến $e_i - e_j$ nằm trong không gian $\{y : y_1 + \dots + y_n = 0\}$ có số chiều $n - 1$, và các vectơ $e_1 - e_j$ với $2 \le j \le n$ là độc lập. Vậy hạng bằng $n - 1$. Theo @eq:har-shi, $\chi(1) = (1 - n)^{n-1}$, và $B = (-1)^{n-1} (1 - n)^{n-1} = (n - 1)^{n-1}$. Với $n = 3$, số này bằng $4$.
:::

::: solution exr:zsl-braid-faces

1. Theo @sec:zsl-faces, các mặt là các tập khác rỗng gồm các điểm có cùng một vectơ dấu trong $\{+, 0, -\}$. Với $z \in \mathbb{R}^n$, gọi $B_1, \dots, B_k$ là các tập mà trên đó $z$ là hằng, xếp theo giá trị tăng dần. Vectơ dấu của $z$ cho phân hoạch có thứ tự này, và phân hoạch cho vectơ dấu. Mỗi phân hoạch đều xuất hiện: đặt $z_i = l$ với $i \in B_l$. Không gian giao $x(z)$ là tập các điểm $y$ có $y_i = y_j$ mỗi khi $i$ và $j$ nằm trong cùng một khối. Nó có số chiều $k$, nên mặt chứa $z$ có số chiều $k$.
2. $f_1 = 1$, $f_2 = 3 \cdot 2 = 6$ và $f_3 = 3! = 6$. Khi đó $-1 + 6 - 6 = -1 = (-1)^3$.
:::

::: solution exr:zsl-beta-uniform
Với $1 \le r \le n - 1$, không phần tử $e$ nào là phần tử khuyên hay phần tử đối khuyên, và ta có $U_{r,n} \setminus e = U_{r,n-1}$ và $U_{r,n} / e = U_{r-1,n-1}$. Theo phần 3 của @thm:zsl-beta, $\beta(U_{0,m}) = 0$ với $m \ge 1$, vì $U_{0,m}$ có phần tử khuyên. Theo phần 2, $\beta(U_{m,m}) = 0$ với $m \ge 2$. Định nghĩa cho $\beta(U_{1,1}) = 1$, vì $\chi(U_{1,1}, t) = t - 1$. Bây giờ quy nạp theo $n$. Với $n = 2$, ta có $\beta(U_{1,2}) = -(-1 - 1 + 1) = 1 = \binom{0}{0}$. Với $n \ge 3$, phần 1 cho $\beta(U_{r,n}) = \beta(U_{r,n-1}) + \beta(U_{r-1,n-1})$. Với $2 \le r \le n - 2$, giá trị này bằng $\binom{n-3}{r-1} + \binom{n-3}{r-2} = \binom{n-2}{r-1}$. Với $r = 1$, nó bằng $1 + 0$, và với $r = n - 1$, nó bằng $0 + 1$.
:::

::: solution exr:zsl-beta-dual
Đặt $\lvert E \rvert = n$ và $r = r(E)$, nên $M^{*}$ có hạng $n - r$. Thay $r^{*}(A) = \lvert A \rvert - r + r(E \setminus A)$ vào @eq:zsl-beta-sum. Với $n \ge 2$, ta có $\sum_A (-1)^{\lvert A \rvert} \lvert A \rvert = \sum_k (-1)^k k \binom{n}{k} = 0$, và $\sum_A (-1)^{\lvert A \rvert} = 0$. Với $B = E \setminus A$, ta có
$$ \sum_A (-1)^{\lvert A \rvert} r(E \setminus A) = (-1)^n \sum_B (-1)^{\lvert B \rvert} r(B) = (-1)^{n+r} \beta(M) . $$
Vậy $\beta(M^{*}) = (-1)^{n-r} (-1)^{n+r} \beta(M) = \beta(M)$. Matroid gồm một phần tử khuyên có $\beta = 0$, và đối ngẫu $U_{1,1}$ của nó có $\beta = 1$.
:::

::: solution exr:zsl-compute
Hàm `Regions` trong `examples/D13/regions` cố định dấu theo từng siêu phẳng một. Nó chỉ giữ lại một vectơ dấu bộ phận nếu hệ bất phương trình chặt của vectơ đó có một nghiệm hữu tỉ, và phép khử Fourier-Motzkin quyết định điều này. Phép thử `TestCounts` cho $6$, $16$, $30$, $7$ và $19$, như trong bảng của @sec:zsl-counting.
:::

::: solution exr:zsl-pak-stanley

1. Trên $R_0$, ta có $x_i > x_j$ và $x_i - x_j < 1$ với $i < j$. Vậy $x_i = x_j$ tách $R$ khỏi $R_0$ khi và chỉ khi $x_i < x_j$ trên $R$, và siêu phẳng đó cộng $1$ vào $\lambda_j$. Ngoài ra, $x_i - x_j = 1$ tách hai miền đó khi và chỉ khi $x_i - x_j > 1$ trên $R$, và siêu phẳng đó cộng $1$ vào $\lambda_i$. Với $a = j$, $b = i$ trong trường hợp thứ nhất và $a = i$, $b = j$ trong trường hợp thứ hai, các siêu phẳng cộng $1$ vào $\lambda_a$ tương ứng với các phần tử của $C_a$.
2. Mỗi $b \in C_a$ có $x_b < x_a$. Các $x_b$ khác nhau, vì $x$ nằm ngoài các siêu phẳng $x_b = x_a$. Vậy nếu chỉ số $a$ có giá trị $x_a$ nhỏ thứ $k$, thì $\lambda_a + 1 \le k$. Do đó $i$ chỉ số có các giá trị nhỏ nhất có các số hạng không vượt quá $i$, và $b_i \le i$.
3. Đặt $t_a(b) = x_a$ với $b < a$ và $t_a(b) = x_a - 1$ với $b > a$, để $b \in C_a$ khi và chỉ khi $x_b < t_a(b)$. Cho $s \in C_a$, nên $x_s < t_a(s) \le x_a$. Khi đó $a \notin C_s$, vì $a \in C_s$ sẽ cho $x_a < x_s$. Cho $b \in C_s$, nên $x_b < x_s$. Nếu $b < a$, thì $x_b < x_s < x_a$. Nếu $b > a$ và $s > a$, thì $x_b < x_s < x_a - 1$. Nếu $b > a > s$, thì $b > s$, và $x_b < x_s - 1 < x_a - 1$. Trong mỗi trường hợp, $b \in C_a$. Vậy $\lambda_a \ge \lambda_s + 1$, và một chỉ số có số hạng lớn nhất không nằm trong $C_a$ nào.
4. Với $b < s$, ta có $b \in C_s$ khi và chỉ khi $x_b < x_s$, tức là $z_b < x_s$. Với $b > s$, ta có $b \in C_s$ khi và chỉ khi $x_b + 1 < x_s$, tức là $z_b < x_s$. Vậy $C_s$ là tập gồm $\lambda_s$ chỉ số có $z_b$ nhỏ nhất. Bây giờ quy nạp theo $n$; với $n = 1$, có một miền duy nhất. Xóa tọa độ $x_s$ và giữ nguyên thứ tự của các chỉ số còn lại. Ta được một điểm $x'$ nằm ngoài $\mathcal{S}_{n-1}$. Vì $s$ không nằm trong $C_a$ nào, nhãn của $x'$ là $\lambda$ bỏ đi số hạng $\lambda_s$. Theo giả thiết quy nạp, nhãn này xác định miền chứa $x'$, tức là xác định mọi dấu của $x_a - x_b$ và $x_a - x_b - 1$ với $a < b$ và $a, b \neq s$. Các dấu này cho thứ tự của các $z_b$. Ví dụ, với $a < s < b$, ta có $z_a < z_b$ khi và chỉ khi $x_a - x_b < 1$. Vậy $\lambda$ xác định $C_s$, và $C_s$ cho dấu của $x_b - x_s$ với $b < s$ và dấu của $x_s - x_b - 1$ với $b > s$. Các dấu còn lại đến từ phần 3: $s \notin C_b$ cho $x_b - x_s < 1$ với $b < s$ và $x_s > x_b$ với $b > s$. Vậy $\lambda$ xác định vectơ dấu của $R$.
5. Theo phần 2 và phần 4, ánh xạ là một đơn ánh vào $\mathrm{PF}_n$. Theo @eq:zsl-shi-regions và @thm:zsl-parking, cả hai tập đều có $(n + 1)^{n-1}$ phần tử. Vậy ánh xạ là một song ánh.
:::

::: solution exr:zsl-lean
Với $x$ nằm ngoài các điểm, số đếm không vượt quá $n$, vì tập được lọc là một tập con của `Finset.range n`. Ngược lại, với $k \le n$, điểm $x = k + 1/2$ nằm ngoài các điểm, và các điểm nằm hẳn bên dưới nó là $1, \dots, k$.

```lean
import Mathlib

theorem regions_of_points (n : ℕ) :
    Set.range (fun x : {x : ℝ // ∀ j < n, x ≠ (j : ℝ) + 1} =>
      ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < x)).card) = Set.Iic n := by
  ext k
  constructor
  · rintro ⟨x, rfl⟩
    exact (Finset.card_filter_le _ _).trans (Finset.card_range n).le
  · intro hk
    have hk' : k ≤ n := hk
    have hx : ∀ j < n, ((k : ℝ) + 1 / 2) ≠ (j : ℝ) + 1 := by
      intro j _ h
      have h2 : (2 : ℝ) * k + 1 = 2 * j + 2 := by linarith
      have h3 : 2 * k + 1 = 2 * j + 2 := by exact_mod_cast h2
      omega
    refine ⟨⟨(k : ℝ) + 1 / 2, hx⟩, ?_⟩
    show ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < (k : ℝ) + 1 / 2)).card = k
    have hs : (Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < (k : ℝ) + 1 / 2)
        = Finset.range k := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_range]
      constructor
      · rintro ⟨_, h⟩
        have h1 : (j : ℝ) < k := by linarith
        exact_mod_cast h1
      · intro h
        have h1 : j + 1 ≤ k := by omega
        have h2 : (j : ℝ) + 1 ≤ k := by exact_mod_cast h1
        exact ⟨by omega, by linarith⟩
    rw [hs, Finset.card_range]
```
:::
