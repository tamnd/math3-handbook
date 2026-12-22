---
title: "Lời giải"
source: content/D4-probabilistic-method/12-thresholds/solutions.md
source_hash: "739eee71"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kkc-opening
1. Các phần tử tối tiểu là $4$ tập có kích thước $3$, nên $\ell(\mathcal{F}) = 3$. Một tập ngẫu nhiên thuộc $\mathcal{F}$ khi nó có $3$ hoặc $4$ điểm, nên $\mu_p(\mathcal{F}) = 4 p^3 (1 - p) + p^4 = 4 p^3 - 3 p^4$.
2. Với $\mathcal{F} = \emptyset$ ta có $\mu_p(\mathcal{F}) = 0$ với mỗi $p$, và với $\mathcal{F} = \mathcal{P}(X)$ ta có $\mu_p(\mathcal{F}) = 1$. Trong cả hai trường hợp, không có $p$ nào cho giá trị $1/2$.
3. Ở đây $\mu_p(\mathcal{F}) = p^N$ với $N = |X|$, nên $p_c(\mathcal{F}) = 2^{-1/N}$. Phần tử tối tiểu duy nhất là $X$, nên $\ell(\mathcal{F}) = N$.
:::

::: answer chk:kkc-expectation
1. Các phần tử tối tiểu là $3$ cặp. Một phủ phải có một phần tử nằm trong mỗi cặp. Phủ gồm $3$ cặp có chi phí $3 p^2$, phủ $\{\{1\}, \{2\}\}$ có chi phí $2p$, và phủ hỗn hợp $\{\{1\}, \{2, 3\}\}$ có chi phí $p + p^2$. Với $p$ gần $0.4$, phủ rẻ nhất là phủ có chi phí $3 p^2$, và $3 p^2 = 1/2$ cho $q(\mathcal{F}) = 1/\sqrt{6} \approx 0.4082$. Ngoài ra $\mu_p(\mathcal{F}) = 3 p^2 - 2 p^3$, và $p_c(\mathcal{F}) = 1/2$.
2. Tập rỗng có chi phí $p^0 = 1 > 1/2$ tại mỗi $p$. Vậy một phủ có $\emptyset$ là một phần tử có chi phí lớn hơn $1/2$.
3. Mỗi phần tử tối tiểu khác rỗng, nên nó chứa một điểm. Các tập một phần tử, $N$ tập, tạo thành một phủ có chi phí $N p$, nhiều nhất là $1/2$ khi $p = 1/(2N)$.
:::

::: answer chk:kkc-conjecture
1. Một điểm nằm trong $3$ trong số $6$ cặp, nên một tập $T$ có kích thước $1$ có độ đo $1/2$, và $\tau \ge 1/2$. Một cặp có độ đo $1/6 \le \tau^2$ khi $\tau \ge 6^{-1/2} \approx 0.408$. Các tập lớn hơn có độ đo $0$. Vậy $\tau$ nhỏ nhất là $1/2$.
2. Đặt $g = 1/2$ trên mỗi cạnh trong $6$ cạnh của $K_4$ và bằng $0$ ở chỗ khác. Mỗi cặp ghép hoàn hảo có $2$ cạnh, nên tổng trên nó là $1$. Chi phí tại $p$ là $3 p$. Hàm này nhận giá trị $1/2$, nên nó không là hàm chỉ thị của một phủ.
3. Với $T \subseteq S$, độ đo của $\{ S' \in \mathcal{H} : T \subseteq S' \}$ bằng $1$, nên $\tau^{|T|} \ge 1$ với $|T| = 1, \dots, s$, và $\tau$ nhỏ nhất là $1$. Mệnh đề cho $q < 1$ và $q_f \le 1$, không nói gì mới. Thật ra $q = 2^{-1/s}$.
:::

::: answer chk:kkc-park-pham
1. Với $\ell = 1$, ta có $r = \lfloor \log_2 1 \rfloor + 1 = 1$, với $\ell_0 = 1$ và $\ell_1 = 0$. Trong vòng duy nhất, một mảnh có kích thước $1$ đi vào $\mathcal{G}_1$. Một mảnh có kích thước $0$ nghĩa là $W_1$ chứa một phần tử của $\mathcal{H}$.
2. Vì $T \cap W = \emptyset$, ta được $W = Z \setminus T$. Vậy cặp $(Z, T)$ cho lại $W$.
3. Chứng minh dùng nó ở công thức hiển thị đầu tiên trong chứng minh của định lý. Nếu $W \notin \mathcal{F}$ thì $\mathcal{G}$ là một phủ, và vì $\mathcal{F}$ không là $p$-nhỏ, chi phí $C$ của nó lớn hơn $1/2$. Điều này cho $\mathbb{P}(W \notin \mathcal{F}) \le \mathbb{P}(C > 1/2)$.
:::

::: answer chk:kkc-consequences
1. Đồ thị $K_4$ có $3$ chu trình Hamilton, và mỗi cạnh nằm trong $2$ chu trình. Công thức với $s = 1$ và $c = 1$ cho $2^0 \cdot (4 - 1 - 1)! = 2$.
2. Nó cho $16 (2e/4)(\lfloor \log_2 2 \rfloor + 1) = 16 e \approx 43.5$. Số này lớn hơn $1$, nên cận vô dụng. Giá trị thật là $p_c = \sqrt{1 - 2^{-1/3}} \approx 0.4542$, theo @ex:kkc-three-families.
3. Bước cuối dùng $e^{s + c} \le e^{2s}$, và bước này cần $c \le s$. Điều đó đúng vì mỗi thành phần trong $c$ thành phần đều có một cạnh.
:::

::: answer chk:kkc-sunflowers
1. Có. Ba tập đầu đều chứa $1$, và các giao từng đôi của chúng là $\{1\}$. Lõi là $\{1\}$ và các cánh hoa là $\{2, 3\}$, $\{4, 5\}$ và $\{6, 7\}$.
2. Các tập ban đầu khác nhau và đều chứa $x$. Nếu $S \setminus \{x\} = S' \setminus \{x\}$ thì $S = S'$, vì cả hai đều chứa $x$.
3. Một họ gồm nhiều hơn $r - 1$ tập một phần tử khác nhau chứa $r$ tập rời nhau, tức là một hoa hướng dương có lõi rỗng. Họ $r - 1$ tập một phần tử của một tập $r - 1$ điểm không chứa hoa hướng dương như vậy. Vậy cận $r - 1$ là tốt nhất có thể.
:::

## Bài tập

::: solution exr:kkc-two-or-one
Một tập ngẫu nhiên thuộc $\mathcal{F}$ nếu nó chứa $3$, hoặc nếu nó không chứa $3$ nhưng chứa $1$ và $2$. Vậy $\mu_p(\mathcal{F}) = p + (1 - p) p^2 = p + p^2 - p^3$, và $p_c(\mathcal{F}) \approx 0.4030$. Một phủ phải có một phần tử nằm trong $\{3\}$ và một phần tử nằm trong $\{1, 2\}$. Tập rỗng có chi phí $1$, nên các phủ rẻ là $\{\{3\}, \{1\}\}$ với chi phí $2p$ và $\{\{3\}, \{1, 2\}\}$ với chi phí $p + p^2$. Khi $0 < p < 1$, phủ thứ hai rẻ hơn. Khi $p + p^2 > 1$, tức là khi $p > (\sqrt{5} - 1)/2$, phủ $\{\emptyset\}$ có chi phí $1$ rẻ hơn cả hai. Chi phí $1/2$ nằm dưới miền này, nên $p + p^2 = 1/2$ cho $q(\mathcal{F}) = (\sqrt{3} - 1)/2 \approx 0.3660$.
:::

::: solution exr:kkc-triangles
Các phần tử tối tiểu là $4$ tam giác. Phủ gồm $4$ tam giác có chi phí $4 p^3 = 1/2$ tại $p = 1/2$, nên $q(\mathcal{F}) \ge 1/2$. Hai cạnh $\{1, 2\}$ và $\{3, 4\}$ tạo thành một phủ, vì mỗi tam giác thiếu một đỉnh và do đó chứa $\{1, 2\}$ hoặc $\{3, 4\}$. Phủ này có chi phí $2p = 1/2$ tại $p = 1/4$. Chương trình của @alg:kkc-expectation-threshold cho đúng $q(\mathcal{F}) = 1/2$. Đếm các tập theo từng kích thước, ta được $\mu_p(\mathcal{F}) = 4 p^3 (1 - p)^3 + 12 p^4 (1 - p)^2 + 6 p^5 (1 - p) + p^6$, và $p_c(\mathcal{F}) \approx 0.5795$.
:::

::: solution exr:kkc-find-sunflower
Các tập $\{1, 3, 6\}$, $\{2, 5, 7\}$ và $\{4, 8, 9\}$ rời nhau từng đôi, nên chúng tạo thành một hoa hướng dương có lõi rỗng. Một phép tìm kiếm trên $35$ bộ ba, như trong @alg:kkc-sunflower, không tìm thấy hoa hướng dương nào khác. Định lý cần nhiều hơn $3! \cdot 2^3 = 48$ tập, nên nó không nói gì về $7$ tập.
:::

::: solution exr:kkc-pm-four
Đây là các phần tử tối tiểu của $\mathcal{F}_3$ trong @ex:kkc-three-families. Một cạnh nằm trong $1$ trong số $3$ cặp ghép, nên một tập $T$ gồm một cạnh có độ đo $1/3$. Một tập gồm hai cạnh có độ đo $1/3$ nếu nó là một cặp ghép và $0$ nếu không. Các tập lớn hơn có độ đo $0$. Các điều kiện là $1/3 \le \tau$ và $1/3 \le \tau^2$, nên $\tau$ nhỏ nhất là $1/\sqrt{3} \approx 0.5774$. Mệnh đề cho $q < 0.5774$ và $q_f \le 0.5774$. Giá trị thật $q = 1/\sqrt{6} \approx 0.4082$ nhỏ hơn một thừa số $\sqrt{2}$.
:::

::: solution exr:kkc-rounds-ten
Các cận là $10, 5, 2, 1, 0$, nên $r = 4$, và đúng là $2^3 \le 10 < 2^4$. Cận là $(2^{-10} + 2^{-5} + 2^{-2} + 2^{-1})/4 \approx 0.1956$. Với $\rho = 0.1$, ta có $p' = 1 - 0.9^4 = 0.3439$, và $r \rho = 0.4$.
:::

::: solution exr:kkc-cover-cost
Cho $\mathcal{G}$ là một phủ. Như trong chứng minh của @thm:kkc-q-le-pc, cận hợp cho $\mu_p(\mathcal{F}) \le \sum_{T \in \mathcal{G}} p^{|T|}$. Lấy chi phí nhỏ nhất trên các phủ. Nếu $\mathcal{F}$ là $p$-nhỏ thì $c(p) \le 1/2$, nên $\mu_p(\mathcal{F}) \le 1/2$, và đó là định lý. Với họ các tập chứa $A$, một tập khác rỗng vì $\mathcal{F}$ không tầm thường, ta có $\mu_p(\mathcal{F}) = p^{|A|}$. Một phủ có một phần tử $T \subseteq A$, với chi phí $p^{|T|} \ge p^{|A|}$, và phủ $\{A\}$ có chi phí $p^{|A|}$. Vậy $c(p) = p^{|A|} = \mu_p(\mathcal{F})$.
:::

::: solution exr:kkc-rows-m
Các phần tử tối tiểu là $n^m$ tập ngang, mỗi tập có $m$ điểm, nên $\ell(\mathcal{F}) = m$. Hàng đầu tiên là một phủ có chi phí $n p$, nên $q \ge 1/(2n)$. Như trong chứng minh của @prop:kkc-log-gap, tập ngang ngẫu nhiên đều cho thấy mỗi phủ có chi phí ít nhất là $1$ tại $p = 1/n$, nên $q < 1/n$.

Các hàng rời nhau, nên $\mu_p(\mathcal{F}) = \big( 1 - (1 - p)^n \big)^m$, và $p = p_c$ là nghiệm của $(1 - p)^n = a$ với $a = 1 - 2^{-1/m} \le (\ln 2)/m$. Từ $\ln(1 - p) \ge -p/(1 - p)$ ta được $a \ge e^{-n p_c/(1 - p_c)}$. Vậy $n p_c / (1 - p_c) \ge \ln(1/a) \ge L$, và $p_c \ge L/(n + L)$.

Với $m = n^3$, ta có $\ell = n^3$ và $L = 3 \ln n - \ln \ln 2$. Khi đó $p_c / q > n L/(n + L)$, xấp xỉ $3 \ln n = \ln \ell$ khi $n$ lớn. Vậy tỉ số tăng như $\ln \ell$, đúng như định lý Park-Pham cho phép.
:::

::: solution exr:kkc-erdos-rado-most
Với mỗi tập $S$ của họ $\mathcal{A}$, thêm $w - |S|$ điểm mới, với các điểm mới khác nhau cho các tập khác nhau. Các tập mới $S^+$ khác nhau và có kích thước $w$, nên theo @thm:kkc-erdos-rado có các tập $S_1^+, \dots, S_r^+$ tạo thành một hoa hướng dương có lõi $K$ nào đó. Các điểm mới của $S_i^+$ không nằm trong tập nào khác, nên $S_i^+ \cap S_j^+ = S_i \cap S_j$. Vậy $S_1, \dots, S_r$ là các tập khác nhau có mọi giao từng đôi bằng $K$.
:::

::: solution exr:kkc-sunflower-graph
Lấy một cặp ghép lớn nhất $M$. Nếu nó có $r$ cạnh thì xong. Ngược lại, nó có nhiều nhất $r - 1$ cạnh, và nhiều nhất $2(r - 1)$ đỉnh của nó gặp mọi cạnh, vì nếu không thì $M$ không lớn nhất. Vậy có một đỉnh gặp nhiều hơn $2(r - 1)^2 / (2(r - 1)) = r - 1$ cạnh, tức là ít nhất $r$ cạnh. Trong $K_{r-1, r-1}$, mỗi đỉnh có bậc $r - 1$, và mỗi cặp ghép có nhiều nhất $r - 1$ cạnh, mỗi cạnh tại một đỉnh của một phần.
:::

::: solution exr:kkc-fixed-set
Đặt $Y = \sum_{T \subseteq X_p} g(T)$. Nếu $X_p \in \mathcal{F}$ thì $Y \ge 1$. Bất đẳng thức Markov cho $\mu_p(\mathcal{F}) \le \mathbb{E}[Y] = c$, như trong chứng minh của @prop:kkc-fractional. Nếu $\mathcal{F}$ là $p$-nhỏ yếu thì $\mu_p(\mathcal{F}) \le 1/2$, nên $p \le p_c$, và $q_f \le p_c$. Một phủ cho một phủ yếu có cùng chi phí, nên $q \le q_f$.

Với họ các tập chứa $A$, một phủ yếu có $\sum_{T \subseteq A} g(T) \ge 1$. Chi phí của nó ít nhất là $\sum_{T \subseteq A} g(T) \, p^{|T|} \ge p^a$, và hàm $g$ bằng $1$ tại $A$, bằng $0$ ở chỗ khác có chi phí $p^a$. Vậy chi phí nhỏ nhất của một phủ và của một phủ yếu đều bằng $p^a$, và $\mu_p = p^a$. Do đó $q = q_f = p_c = 2^{-1/a}$.
:::

::: solution exr:kkc-lean-upset
```lean
import Mathlib.Order.UpperLower.Basic
import Mathlib.Data.Fintype.Basic

/-- The family of the subsets of `Fin 3` that contain `{0, 1}` or `2`. -/
def kkcFamily : Set (Finset (Fin 3)) := {S | ({0, 1} : Finset (Fin 3)) ⊆ S ∨ (2 : Fin 3) ∈ S}

theorem kkcFamily_upper : IsUpperSet kkcFamily := by
  intro S T hST hS
  have h : S ⊆ T := hST
  rcases hS with h1 | h2
  · exact Or.inl (h1.trans h)
  · exact Or.inr (h h2)

theorem kkcFamily_compl_lower : IsLowerSet kkcFamilyᶜ := kkcFamily_upper.compl

/-- The same for the family generated by any finite family `G` of finite sets. -/
theorem upperClosure_isUpper {α : Type*} (G : Finset (Finset α)) :
    IsUpperSet {S : Finset α | ∃ A ∈ G, A ⊆ S} := by
  rintro S T hST ⟨A, hA, hAS⟩
  exact ⟨A, hA, hAS.trans (hST)⟩

example {α : Type*} (G : Finset (Finset α)) :
    IsLowerSet {S : Finset α | ∃ A ∈ G, A ⊆ S}ᶜ := (upperClosure_isUpper G).compl
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib. Trên `Finset`, thứ tự `S ≤ T` là quan hệ `S ⊆ T`, nên giả thiết `hST` của `IsUpperSet` là một quan hệ bao hàm.
:::

::: solution exr:kkc-compute-ratio
Phép kiểm thử `TestQBelowPc` của `examples/D4/thresholds/` làm việc này, với bộ sinh PCG khởi tạo bằng hạt giống $(5, 6)$ và từ $4$ đến $8$ điểm. Trên $50$ họ của nó, tỉ số $p_c / (q \ln \ell)$ lớn nhất là $1.72$, nhỏ hơn $46.2$ hơn $26$ lần. Các hạt giống khác cho các số khác. Họ các tập chứa $\{1, 2\}$ cho $1/\ln 2 \approx 1.44$, theo bảng của @sec:kkc-expectation.
:::

::: hint exr:kkc-fragment-uniform
Đi theo chứng minh của @lem:kkc-fragment. Bây giờ $\mathbb{E}[M_t] = |A| / \binom{N}{w}$, trong đó $A$ là tập các cặp $(W, T)$ có $|W| = w$. Ánh xạ $(W, T) \mapsto (W \cup T, T)$ vẫn là đơn ánh, và ảnh của nó nằm trong các cặp $(Z, T)$ có $|Z| = w + t$ và $T \subseteq S^*(Z)$. Có nhiều nhất $\binom{N}{w + t} \binom{m}{t}$ cặp như vậy.
:::

::: hint exr:kkc-thirds
Đặt $r = \lfloor \log_3 \ell \rfloor + 1$, để $3^{r-1} \le \ell < 3^r$, $\ell_{r-1} \ge 1$ và $\ell_r = 0$. Một mảnh lớn ở vòng $i$ có kích thước $t > \lfloor m/3 \rfloor$, nên $t \ge (m + 1)/3$, với $m = \ell_{i-1}$. Vì $(1 - \rho) p/\rho \le 1/64$,
$$ \sum_{t \ge (m + 1)/3} \binom{m}{t} 64^{-t} \le 64^{-(m + 1)/3} \, 2^m = \frac{2^{-m}}{4} . $$
Phần còn lại của chứng minh không đổi, với $p' \le r \rho = 64 r p$. Khi $\ell$ lớn, cận thứ nhất xấp xỉ $16 \log_2 \ell \approx 23.1 \ln \ell$ lần $q$, còn cận mới xấp xỉ $64 \log_3 \ell \approx 58.3 \ln \ell$ lần $q$, nên chia đôi tốt hơn.
:::

::: hint exr:kkc-hamilton-path
Có $n!/2$ đường đi Hamilton, mỗi đường đi có $\ell = n - 1$ cạnh. Cho $T$ là một rừng tuyến tính có $s \ge 1$ cạnh và $c$ đường đi. Co mỗi đường đi thành một khối, còn lại $n - s$ khối. Sắp thứ tự các khối và chọn một hướng cho mỗi đường đi. Ta được $2^c (n - s)!$ thứ tự của các đỉnh, và mỗi đường đi Hamilton đến từ $2$ thứ tự trong số đó. Vậy
$$ \mathbb{P}(T \subseteq P) = \frac{2^{c-1} (n - s)!}{n!/2} = \frac{2^c}{n^{\underline{s}}} \le \Big( \frac{2e}{n} \Big)^s , $$
theo $c \le s$ và @lem:kkc-falling với $m = n$. Sau đó dùng @cor:kkc-fknp.
:::

::: hint exr:kkc-partite-matching
Một cặp ghép hoàn hảo có $\ell = n$ cạnh. Nó được cho bởi $k - 1$ song ánh từ $V_1$ lên $V_2, \dots, V_k$, nên có $(n!)^{k-1}$ cặp ghép hoàn hảo. Nếu $T$ là một cặp ghép có $s$ cạnh, số cặp ghép hoàn hảo chứa nó là $((n - s)!)^{k-1}$. Vậy cặp ghép hoàn hảo ngẫu nhiên đều $M$ có $\mathbb{P}(T \subseteq M) = (n^{\underline{s}})^{-(k-1)} \le (e/n)^{(k-1)s}$, theo @lem:kkc-falling. Sau đó dùng @cor:kkc-fknp với $\tau = (e/n)^{k-1}$.
:::

::: hint exr:kkc-epsilon
Cố định $p_0 > q(\mathcal{F})$ và đặt $\rho = 16 p_0 / \varepsilon^2$, với $16 r p_0 < \varepsilon^2$. Khi đó $(1 - \rho) p_0/\rho \le \varepsilon^2/16$, và chi phí của vòng $i$ có trung bình nhiều nhất là
$$ \Big( \frac{\varepsilon^2}{16} \Big)^{(m + 1)/2} 2^m = \frac{\varepsilon}{4} \Big( \frac{\varepsilon}{2} \Big)^m , \qquad m = \ell_{i-1} . $$
Tổng theo các $m \ge 1$ khác nhau nhỏ hơn $(\varepsilon/4)(\varepsilon/2)/(1 - \varepsilon/2) \le \varepsilon/4$. Vậy $\mathbb{P}(W \notin \mathcal{F}) < \varepsilon/2$, và $\mu_{p'}(\mathcal{F}) > 1 - \varepsilon/2$ với $p' \le 16 r p_0/\varepsilon^2$. Cho $p_0$ giảm về $q(\mathcal{F})$, và dùng tính liên tục và tăng theo $p$ của $\mu_p(\mathcal{F})$. Nếu $p = 1$ thì $\mu_1(\mathcal{F}) = 1$.
:::

::: hint exr:kkc-duality
Chi phí nhỏ nhất của một phủ yếu tại $p$ là giá trị của quy hoạch tuyến tính: cực tiểu hóa $\sum_T g(T) \, p^{|T|}$ với ràng buộc $\sum_{T \subseteq S} g(T) \ge 1$ cho $S \in \mathcal{H}$ và $g \ge 0$. Bài toán đối ngẫu của nó là: cực đại hóa $\sum_{S \in \mathcal{H}} \lambda_S$ với ràng buộc $\sum_{S \supseteq T} \lambda_S \le p^{|T|}$ cho mỗi $T$ và $\lambda \ge 0$. Cả hai đều chấp nhận được, nên chúng có cùng giá trị, và giá trị này lớn hơn $1/2$. Đặt $\nu = \lambda / \sum_S \lambda_S$. Khi đó $\nu(\{ S : T \subseteq S \}) < 2 p^{|T|} \le (2p)^{|T|}$ với $|T| \ge 1$, và trường hợp $T = \emptyset$ là rõ. Vậy $\nu$ là $(2p)$-trải.

Họ tăng không là $p$-nhỏ yếu với mỗi $p > q_f(\mathcal{F})$, nên $\tau^* \le 2p$ với mỗi $p$ như vậy, và $\tau^* \le 2 q_f(\mathcal{F})$. @prop:kkc-spread-bound cho $q_f(\mathcal{F}) \le \tau$ với mỗi $\tau$ xuất hiện, nên $q_f(\mathcal{F}) \le \tau^*$ [@frankston2021].
:::
