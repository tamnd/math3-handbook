---
title: Lời giải
source: content/N10-dynamical-systems/08-symbolic-dynamics/solutions.md
source_hash: "44a77cb7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:symb-sequences
1. Hai dãy khác nhau tại các vị trí $2$ và $3$, nên $d(s, t) = \frac14 + \frac18 = \frac38$.
2. Bán kính $\frac14$ bằng $2^{-(3-1)}$, nên theo @prop:symb-cylinders hình cầu nằm trong tập trụ $[101]$.
3. Tập này là $[00] \cup [11]$, hợp của hai tập trụ, nên nó mở. Phần bù $[01] \cup [10]$ của nó cũng mở, nên tập này cũng đóng.
:::

::: answer chk:symb-shift
1. Tám điểm là $\overline{w}$ với các từ $w$ độ dài $3$. Các quỹ đạo là $\{ \overline{0} \}$, $\{ \overline{1} \}$, $\{ \overline{001}, \overline{010}, \overline{100} \}$ và $\{ \overline{011}, \overline{110}, \overline{101} \}$.
2. Các tạo ảnh là $0\overline{0} = \overline{0}$, $1\overline{0}$ và $2\overline{0}$.
3. Dãy bắt đầu bằng $0\,1\,0\,0\,0\,1\,1\,0\,1\,1 \ldots$, với các vị trí đếm từ $0$. Từ $11$ đầu tiên bắt đầu tại vị trí $5$, bên trong các từ $01\, 10$, nên $k = 5$.
:::

::: answer chk:symb-sft
1. Ma trận là $J - I$, với các số $0$ trên đường chéo và các số $1$ ở mọi chỗ khác. Nó có $\operatorname{tr}(J - I) = 0$, nên không có điểm bất động.
2. $\operatorname{tr} B^3 = 4$, và các điểm là $\overline{0}$, $\overline{012}$, $\overline{120}$ và $\overline{201}$.
3. Tập này không đóng: các điểm $0^k 1 1 \overline{0}$ nằm trong nó và hội tụ tới $\overline{0}$, điểm không nằm trong nó. Nó cũng không được biến vào chính nó, vì $\sigma(1 1 \overline{0}) = 1 \overline{0}$.
:::

::: answer chk:symb-perron
1. Các giá trị riêng là $2$ và $0$, nên $\lambda = 2$. Mọi từ đều được phép, và $W_n = 2^n$.
2. Không. Ký hiệu $0$ có thể đi sau $0$, và $1$ có thể đi sau $0$ và $1$, nhưng $0$ không bao giờ đi sau $1$. Vậy $\Sigma_A$ gồm $\overline{0}$ và các điểm $0^k \overline{1}$ với $k \ge 0$. Không điểm nào của $[1]$ từng được biến vào $[0]$, và $A$ khả quy.
3. $W_{21} \approx \varphi \cdot 17711 = 28657.0$, và thực ra $W_{21} = F_{23} = 28657$.
:::

::: answer chk:symb-logistic
1. $1 - 4/\mu = \frac19$, nên $a = (1 - \frac13)/2 = \frac13$, và $1 - a = \frac23$.
2. Hành trình $\overline{0}$ thuộc về điểm bất động $0$, và $\overline{1}$ thuộc về điểm bất động $1 - 1/\mu$ trong $I_1$.
3. Theo phép liên hợp và @thm:symb-shift có $2^4 = 16$ điểm với $f^4(x) = x$. Trong số đó, $2^2 = 4$ điểm có $f^2(x) = x$, nên $12$ điểm có chu kỳ nguyên tố $4$.
:::

::: answer chk:symb-markov
1. $\pi(\overline{01}) = 0.0101\ldots$ trong hệ nhị phân, tức là $\frac13$. Khi đó $D(\frac13) = \frac23 = 0.1010\ldots = \pi(\overline{10})$.
2. Không. Ánh xạ lều không đơn điệu trên $[\frac13, 1]$, khoảng chứa đỉnh $\frac12$ của nó, và $T(\frac13) = \frac23$ không phải là một trong các điểm.
3. $M^2$ có đường chéo $2, 1, 2$, nên $\operatorname{tr} M^2 = 5$. Các đường đi khép kín cho các mã $\overline{1}$ cho điểm $0$, $\overline{13}$ và $\overline{31}$ cho quỹ đạo $\{ \frac25, \frac45 \}$, và $\overline{23}$ và $\overline{32}$, cả hai đều mã hóa điểm $\frac23$. Vậy năm mã đặt tên cho bốn điểm với $T^2(x) = x$.
:::

::: answer chk:symb-zeta
1. $\Sigma_A$ có hai điểm $\overline{01}$ và $\overline{10}$, nên $N_n = 0$ với $n$ lẻ và $N_n = 2$ với $n$ chẵn. Định nghĩa cho $\exp(\sum_k t^{2k}/k) = 1/(1 - t^2)$, và $\det(I - tA) = 1 - t^2$.
2. Ở đây $N_n = 3^n$, nên $N_1 = 3$ và $N_2 = 9$, và có $9 - 3 = 6$ điểm có chu kỳ nguyên tố $2$.
3. Các hệ số là $1, 1, 1$. Phép dịch của $B$ có một điểm bất động $\overline{0}$ và không có quỹ đạo độ dài $2$, vì $N_2 = 1$. Vậy các tổng độ dài quỹ đạo duy nhất là tổng rỗng cho $t^0$, $\overline{0}$ cho $t^1$ và $\overline{0}$ hai lần cho $t^2$.
:::

## Bài tập

::: solution exr:symb-distance
1. $s = 0101\ldots$ và $t$ khác nhau tại các vị trí lẻ, nên $d(s, t) = \frac12 + \frac18 + \cdots = \frac23$. Các dãy $t$ và $r$ khác nhau tại mọi vị trí $i \ge 1$, nên $d(t, r) = 1$. Các dãy $s$ và $r$ khác nhau tại các vị trí chẵn $i \ge 2$, nên $d(s, r) = \frac14 + \frac1{16} + \cdots = \frac13$. Bất đẳng thức tam giác $d(t, r) \le d(t, s) + d(s, r)$ xảy ra dấu bằng, và hai bất đẳng thức còn lại là ngặt.
2. $r$ và $s$ trùng nhau tại các vị trí $0$ và $1$ và khác nhau tại vị trí $2$, nên $n = 2$. Chỗ khác nhau đầu tiên tại vị trí $2$ cho $\frac14 \le d(s, r) \le \frac12$, và $\frac13$ nằm giữa.
3. Ánh xạ $\beta$ là một song ánh, với nghịch đảo đọc các chữ số nhị phân theo từng cặp. Nếu $s$ và $t$ trùng nhau ở $n$ ký hiệu đầu tiên, thì $\beta(s)$ và $\beta(t)$ trùng nhau ở $2n$ ký hiệu đầu tiên, và ngược lại, trùng nhau ở $2n$ ký hiệu cho trùng nhau ở $n$ ký hiệu. Theo @prop:symb-cylinders, cả $\beta$ lẫn $\beta^{-1}$ đều liên tục.
:::

::: solution exr:symb-period-three
1. Các điểm là tám dãy $\overline{w}$ với $w$ độ dài $3$, trong bốn quỹ đạo của @chk:symb-shift.
2. $\pi(\overline{0}) = 0$ và $\pi(\overline{1}) = 0.111\ldots = 1 \equiv 0$. Các điểm còn lại cho $\pi(\overline{001}) = \frac17$, $\pi(\overline{010}) = \frac27$, $\pi(\overline{100}) = \frac47$, $\pi(\overline{011}) = \frac37$, $\pi(\overline{110}) = \frac67$ và $\pi(\overline{101}) = \frac57$. Đây là $2^3 - 1 = 7$ điểm $\frac{k}{7}$ của @prop:orb-doubling-periodic. Chỉ có bảy điểm, vì cả hai điểm bất động của phép dịch đều đi tới $0$.
3. $\Sigma_3$ có $27$ điểm với $\sigma^3(s) = s$, và $3$ trong số đó là điểm bất động. Vậy $24$ điểm có chu kỳ nguyên tố $3$, trong $8$ quỹ đạo.
:::

::: solution exr:symb-golden-trace
1. $A^2 = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $A^4 = \begin{bmatrix} 5 & 3 \\ 3 & 2 \end{bmatrix}$ và $A^5 = \begin{bmatrix} 8 & 5 \\ 5 & 3 \end{bmatrix}$, nên $\operatorname{tr} A^5 = 11$.
2. Các điểm là $\overline{w}$ với các từ vòng $w$ độ dài $5$ không có hai số $1$ kề nhau. Đó là $00000$; năm từ có một số $1$, từ $10000$ đến $00001$; và năm từ có hai số $1$, $10100$, $01010$, $00101$, $10010$ và $01001$. Không thể đặt ba số $1$ trên một vòng độ dài $5$ mà không có hai số kề nhau.
3. $A$ có các giá trị riêng $\varphi$ và $-1/\varphi$, và vết của $A^n$ là tổng các lũy thừa bậc $n$ của chúng. Tại $n = 5$, $\varphi^5 = 11.0902$ và $(-1/\varphi)^5 = -0.0902$.
:::

::: solution exr:symb-prime-six
1. Với $N_d = 2^d$, $P_6 = N_6 - N_3 - N_2 + N_1 = 64 - 8 - 4 + 2 = 54$, trong $54/6 = 9$ quỹ đạo.
2. Với $N_d = \operatorname{tr} A^d$, các số Lucas $1, 3, 4, \ldots, 18$, $P_6 = 18 - 4 - 3 + 1 = 12$, trong $2$ quỹ đạo. Đó là các quỹ đạo của $\overline{000001}$ và $\overline{000101}$, các từ vòng độ dài $6$ không chứa $11$ và không phải là sự lặp lại.
3. Mỗi quỹ đạo có chu kỳ nguyên tố $n$ có $n$ điểm, nên số quỹ đạo là $P_n / n$, và @eq:orb-divisor-sum cho công thức. Một quỹ đạo $\{ \overline{w}, \overline{\sigma w}, \ldots \}$ là tập các phép quay vòng của từ $w$, một vòng cổ. Chu kỳ nguyên tố bằng $n$ khi và chỉ khi $w$ không phải là sự lặp lại của một từ ngắn hơn.
:::

::: solution exr:symb-not-mixing
1. Đồ thị có các cạnh $0 \to 1$, $1 \to 0$, $0 \to 2$ và $2 \to 0$. Mỗi đỉnh đi tới mỗi đỉnh khác qua $0$, nên $A$ bất khả quy. Mọi cạnh nối $0$ với $\{ 1, 2 \}$, nên các đường đi luân phiên giữa $0$ và $\{ 1, 2 \}$. Một đường đi độ dài lẻ xuất phát từ $0$ kết thúc trong $\{ 1, 2 \}$, nên $(A^n)_{00} = 0$ với $n$ lẻ, và không lũy thừa nào của $A$ dương.
2. Theo phần 1, các đường đi khép kín có độ dài chẵn. $A^2$ có các khối $2$ và $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, nên $A^{2k}$ có các khối $2^k$ và $2^{k-1} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, với vết $2^k + 2^k = 2^{k+1}$.
3. Tính bắc cầu suy ra từ @thm:symb-transitive. Trong mọi điểm của $\Sigma_A$, ký hiệu $0$ đứng hoặc tại mọi vị trí chẵn hoặc tại mọi vị trí lẻ. Đặt $U = V = [0] \cap \Sigma_A$. Nếu $s \in U$, thì $\sigma^n(s)$ bắt đầu bằng $1$ hoặc $2$ với $n$ lẻ, nên $\sigma^n(U) \cap V = \emptyset$.
4. Một điểm của $\Sigma_A \cap [0]$ là $0\, a_1\, 0\, a_2\, 0 \ldots$ với $a_k \in \{ 1, 2 \}$, và $\sigma^2$ biến nó thành $0\, a_2\, 0\, a_3 \ldots$. Ánh xạ $s \mapsto a_1 a_2 \ldots$, với $1, 2$ đổi tên thành $0, 1$, là một phép đồng phôi lên $\Sigma_2$ biến $\sigma^2$ thành $\sigma$.
:::

::: solution exr:symb-golden-entropy
1. Một từ được phép độ dài $n + 2$ kết thúc bằng $0$ hoặc bằng $01$. Trong trường hợp đầu, phần còn lại là một từ được phép bất kỳ độ dài $n + 1$, và trong trường hợp sau là một từ được phép bất kỳ độ dài $n$. Vậy $W_{n+2} = W_{n+1} + W_n$, và với $W_1 = 2 = F_3$ và $W_2 = 3 = F_4$ ta được $W_n = F_{n+2}$.
2. Theo công thức Binet, $F_{n+2} = (\varphi^{n+2} - (-1/\varphi)^{n+2})/\sqrt5$, nên $\log W_n = (n + 2) \log \varphi - \log \sqrt5 + o(1)$, và $\frac1n \log W_n \to \log \varphi = 0.4812$.
3. Các từ bị cấm là $11$ và $101$. Lấy các từ được phép $00$, $01$, $10$ độ dài $2$ làm ký hiệu, với $ab \to bc$ được phép khi $abc$ được phép. Khi đó $00 \to 00$, $00 \to 01$, $01 \to 10$ và $10 \to 00$, chính là ma trận $B$ của @eq:symb-matrix-b. Vậy tốc độ tăng là $1.4656$, nghiệm thực của $t^3 - t^2 - 1$.
:::

::: solution exr:symb-tent-third
1. Một điểm của $[0, 1]$ ở lại trong $[0, 1]$ dưới $T_3$ khi và chỉ khi nó nằm trong $I_0 \cup I_1$. Trên $I_0$ ánh xạ là $x \mapsto 3x$, và trên $I_1$ nó là $x \mapsto 1 - (3x - 2)$. Cả hai đều dời các chữ số tam phân của $x$ sang trái một vị trí, và ánh xạ thứ hai còn hoán đổi các chữ số $0$ và $2$. Vậy quỹ đạo ở lại trong $[0, 1]$ khi và chỉ khi không có chữ số tam phân nào bằng $1$, tức là khi $x \in C$.
2. $\frac13 \in I_0$, $T_3(\frac13) = 1 \in I_1$ và $T_3(1) = 0$, một điểm bất động: hành trình là $01\overline{0}$. $\frac14 \in I_0$ và $T_3(\frac14) = \frac34$, một điểm bất động trong $I_1$: các hành trình là $0\overline{1}$ và $\overline{1}$.
3. Chứng minh của @thm:symb-logistic áp dụng được với $c = 3$: các nhánh ngược $y \mapsto y/3$ và $y \mapsto 1 - y/3$ co theo hệ số $\frac13$, nên các khoảng của các từ độ dài $n$ có độ dài $3^{-n}$. Điểm có hành trình $\overline{01}$ thỏa mãn $x \in I_0$ và $3 - 9x = x$, nên $x = \frac{3}{10}$, với quỹ đạo $\{ \frac{3}{10}, \frac{9}{10} \}$.
:::

::: solution exr:symb-tent-markov
1. Đặt $J_1 = [0, \frac13]$, $J_2 = [\frac13, \frac12]$, $J_3 = [\frac12, \frac23]$ và $J_4 = [\frac23, 1]$. Ánh xạ lều đơn điệu trên mỗi khoảng, và nó biến $0, \frac13, \frac12, \frac23, 1$ thành $0, \frac23, 1, \frac23, 0$. Vậy $T(J_1) = T(J_4) = J_1 \cup J_2 \cup J_3$ và $T(J_2) = T(J_3) = J_4$, và
$$ M = \begin{bmatrix} 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{bmatrix} . $$
2. Với $\ell = (\frac13, \frac16, \frac16, \frac13)$, $M \ell = (\frac23, \frac13, \frac13, \frac23) = 2 \ell$.
3. Đa thức đặc trưng là $t^2 (t - 2)(t + 1)$, nên $\operatorname{tr} M^n = 2^n + (-1)^n$: $1, 5, 7$ so với $2, 4, 8$. Điểm bất động $0$ có một mã duy nhất $\overline{1}$, và các điểm của các chu trình $\{ \frac25, \frac45 \}$, $\{ \frac29, \frac49, \frac89 \}$ và $\{ \frac27, \frac47, \frac67 \}$ mỗi điểm có một mã, chẳng hạn $\overline{24}$, $\overline{124}$ và $\overline{134}$. Điểm bất động $\frac23$ nằm trong $J_3$ và $J_4$, với $M_{33} = M_{44} = 0$. Các mã của nó là $\overline{34}$ và $\overline{43}$, được đếm hai lần với $n$ chẵn và không lần nào với $n$ lẻ.
:::

::: solution exr:symb-invariants
1. Nếu $\sigma^n(s) = s$, thì $\sigma^n(h(s)) = h(\sigma^n(s)) = h(s)$, và điều tương tự đúng với $h^{-1}$. Vậy $h$ là một song ánh giữa hai tập điểm với $\sigma^n = \mathrm{id}$, và @thm:symb-trace cho $\operatorname{tr} A^n = \operatorname{tr} A'^n$.
2. Số điểm bất động là $2$, $1$ và $1$, và số điểm có chu kỳ $2$ là $4$, $3$ và $\operatorname{tr} B^2 = 1$. Vậy ba phép dịch đôi một không liên hợp.
3. $\operatorname{tr} (A^{\mathsf T})^n = \operatorname{tr} (A^n)^{\mathsf T} = \operatorname{tr} A^n$. Một dãy hai phía $s$ nằm trong $\Sigma_A$ khi $A_{s_i s_{i+1}} = 1$ với mọi $i$. Với $t = R(s)$ điều này trở thành $(A^{\mathsf T})_{t_{i} t_{i+1}} = A_{s_{-i-1} s_{-i}} = 1$, nên $R$ biến $\Sigma_A$ lên $\Sigma_{A^{\mathsf T}}$, và $R^{-1} = R$. Cuối cùng $(R \sigma s)_i = s_{1-i} = (R s)_{i-1} = (\sigma^{-1} R s)_i$, nên $R \circ \sigma = \sigma^{-1} \circ R$.
:::

::: solution exr:symb-zeta-golden
1. $1/(1 - t - t^2) = 1 + t + 2t^2 + 3t^3 + 5t^4 + 8t^5 + 13t^6 + \cdots$. Các vết $1, 3, 4, 7, 11, 18$ cho số quỹ đạo $O_1 = O_2 = O_3 = O_4 = 1$ và $O_5 = O_6 = 2$. Tích $(1 - t)^{-1} (1 - t^2)^{-1} (1 - t^3)^{-1} (1 - t^4)^{-1} (1 - t^5)^{-2} (1 - t^6)^{-2}$ có cùng các hệ số tới $t^6$. Chẳng hạn, $t^4$ đến từ $4 = 1{+}1{+}1{+}1 = 1{+}1{+}2 = 2{+}2 = 1{+}3 = 4$, năm cách.
2. $\frac{d}{dt} \log \zeta(t) = \frac{1 + 2t}{1 - t - t^2} = 1 + 3t + 4t^2 + 7t^3 + 11t^4 + \cdots$, và hệ số của $t^{n-1}$ là $\operatorname{tr} A^n$.
3. Đạo hàm lôgarit là $\frac{2 + 2t}{1 - 2t - t^2} = 2 + 6t + \cdots$, nên $N_1 = 2$ và $N_2 = 6$. Ánh xạ có $2$ điểm bất động và $4$ điểm có chu kỳ nguyên tố $2$.
:::

::: solution exr:symb-count-compute
1. Với ma trận của @exr:symb-not-mixing, $W_n = 3, 4, 6, 8, 12, 16, \ldots$ và $N_n = 0, 4, 0, 8, 0, 16, \ldots$. Với $C$, $W_n = 4, 7, 13, 24, 44, 81, 149, 274, 504, 927, 1705, 3136$ và $N_n = 1, 3, 7, 11, 21, 39, 71, 131, 241, 443, 815, 1499$. `Search` cho cùng các số đó.
2. $W_{12}/W_{11} = 1.8393$. Ở đây $\det(tI - C) = t (t^3 - t^2 - t - 1)$, có nghiệm lớn nhất là $1.8393$. Ma trận $C$ mã hóa các dãy không chứa $111$, với các từ $00, 01, 10, 11$ làm ký hiệu.
3. $\det(I - tC) = 1 - t - t^2 - t^3$, và các hệ số của nghịch đảo của nó là $1, 1, 2, 4, 7, 13, 24, 44, 81$, trùng với các hệ số của $\exp(\sum N_n t^n/n)$ trong số học chính xác.
:::

::: solution exr:symb-lean
```lean
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Notation

def goldenMean : Matrix (Fin 2) (Fin 2) ℕ := !![1, 1; 1, 0]

theorem goldenMean_trace_pow_five : Matrix.trace (goldenMean ^ 5) = 11 := by
  rw [show (5 : ℕ) = 0 + 1 + 1 + 1 + 1 + 1 from rfl]
  simp only [pow_succ, pow_zero, one_mul]
  simp [goldenMean, Matrix.trace_fin_two]
```

Hai dòng đầu viết lũy thừa bậc năm thành tích của năm bản sao của ma trận. Sau đó `simp` nhân các ma trận $2 \times 2$ của ký hiệu `!![...]` theo từng phần tử và cộng đường chéo bằng `Matrix.trace_fin_two`. Tệp này đã được kiểm tra với Mathlib.
:::

::: solution exr:symb-shift-proof
1. Nếu $s \in [w_0 \ldots w_{n-1}]$, thì $\sigma(s)$ bắt đầu bằng $w_1 \ldots w_{n-1}$. Ngược lại, một điểm $t$ của $[w_1 \ldots w_{n-1}]$ là $\sigma(w_0 t)$, và $w_0 t \in [w_0 \ldots w_{n-1}]$. Với $n = 1$, mọi $t$ đều là $\sigma(w_0 t)$. Các tạo ảnh của $s$ là các dãy $j s$, mỗi ký hiệu $j$ một dãy.
2. Theo @prop:symb-cylinders mọi tập mở là một hợp các tập trụ, và mỗi tập trụ được biến lên một tập trụ hoặc lên $\Sigma_N$, đều là các tập mở.
3. $\sigma^n(s)$ và $\sigma^n(t)$ khác nhau tại vị trí $0$, nên $d(\sigma^n(s), \sigma^n(t)) \ge 1$.
4. Với phép dịch hai phía, cho $s \ne t$ khác nhau tại vị trí $n \in \mathbb{Z}$. Khi đó $\sigma^n(s)$ và $\sigma^n(t)$ khác nhau tại vị trí $0$, và khoảng cách giữa chúng ít nhất là $1$. Với phép dịch một phía, lấy $s = \overline{0}$ và $t = 0^m 1 \overline{0}$ với $m \ge 1$. Các khoảng cách $d(\sigma^n(s), \sigma^n(t))$ bằng $2^{n - m} \le 1$ với $n \le m$, và bằng $0$ sau đó. Vậy không hằng số nào lớn hơn $1$ dùng được cho mọi cặp.
:::

::: solution exr:symb-edge-shift
1. Các cạnh là các ký hiệu, và $A_{ef} = 1$ khi và chỉ khi cạnh $e$ kết thúc tại đỉnh nơi $f$ bắt đầu. Khi đó các dãy của $\Sigma_A$ là các đường đi theo cạnh.
2. Một điểm với $\sigma^n(s) = s$ là một đường đi khép kín gồm $n$ cạnh, và $(M^n)_{ii}$ đếm các đường đi khép kín gồm $n$ cạnh tại $i$, đếm riêng các cạnh song song. Tổng là $\operatorname{tr} M^n$.
3. Theo phần 2 và @thm:symb-trace, $\operatorname{tr} A^n = \operatorname{tr} M^n$ với mọi $n$. Vậy $\det(I - tA) = 1/\zeta(t)$ theo @eq:symb-zeta-det. Chứng minh của @thm:symb-zeta chỉ dùng vết của các lũy thừa, nên nó cũng cho $\det(I - tM) = 1/\zeta(t)$ với ma trận $M$ gồm các số nguyên không âm. Cả hai đều đúng dưới dạng chuỗi lũy thừa, và cả hai định thức đều là đa thức.
4. Gọi $a, b$ là hai khuyên tại $1$, $c$ là cạnh $1 \to 2$, $d$ là cạnh $2 \to 1$ và $e$ là khuyên tại $2$. Các cạnh có thể đi sau $a$, $b$ hoặc $d$ là $a, b, c$, và các cạnh có thể đi sau $c$ hoặc $e$ là $d, e$. Vậy
$$ A = \begin{bmatrix} 1 & 1 & 1 & 0 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 \end{bmatrix} , $$
và $\operatorname{tr} A^n = \operatorname{tr} M^n = \lambda^n + \lambda^{-n}$ với $\lambda = \varphi^2$.
:::

::: solution exr:symb-transitive-proof
1. Hàng $i$ chứa một số $1$, nên có một $j$ có thể đi sau $i$; hàng $j$ chứa một số $1$, và cứ thế. Điều này cho một điểm của $\Sigma_A$ bắt đầu bằng $i$.
2. Theo phần 1, các tập $U$ và $V$ mở và khác rỗng. Nếu $s \in U$ và $\sigma^n(s) \in V$, thì $s_0 s_1 \ldots s_n$ là một đường đi từ $i$ tới $j$. Vậy có một đường đi từ mỗi đỉnh tới mỗi đỉnh, và $A$ bất khả quy.
3. Áp dụng tính trộn cho $[i] \cap \Sigma_A$ và $[j] \cap \Sigma_A$: có một đường đi mọi độ dài $n \ge n_{ij}$ từ $i$ tới $j$, nên $(A^n)_{ij} > 0$. Với $m = \max_{i,j} n_{ij}$, ta có $A^m > 0$.
4. Không ký hiệu nào có thể đi sau ký hiệu $1$, nên $\Sigma_A = \{ \overline{0} \}$. Một không gian một điểm có một tập mở khác rỗng duy nhất là $\Sigma_A$, và phép dịch trộn. Ma trận không bất khả quy, vì không có đường đi từ $1$ tới $0$. Phần 1 không còn đúng: $[1] \cap \Sigma_A$ rỗng, nên không thể áp dụng phần 2 cho $j = 1$.
:::

::: solution exr:symb-logistic-proof
1. $a = (1 - \sqrt{1 - 4/4.1})/2 = 0.4219$, và $|f'(a)| = \sqrt{4.1^2 - 4 \cdot 4.1} = \sqrt{0.41} = 0.640$. Vậy $|f'| < 1$ gần các đầu mút trong $a$ và $1 - a$.
2. Mỗi khoảng $I_w$ với $w$ độ dài $2$ là $g_{w_0}(g_{w_1}([0, 1]))$. Tính $|f'(x) f'(f(x))|$ tại $20001$ điểm $x = g_{w_0}(g_{w_1}(y))$, với $y$ cách đều trong $[0, 1]$, cho giá trị nhỏ nhất $1.733$ trên bốn khoảng. Lưới đủ mịn, so với độ lớn của $(f^2)''$, để giá trị nhỏ nhất trên toàn bộ các khoảng vẫn lớn hơn $1.7$.
3. Cho $w$ có độ dài $n$, và cho $x, y \in I_w$. Với $k \le n - 2$, các điểm $f^k(x)$ và $f^k(y)$ nằm trong cùng một khoảng của $\Lambda_2$, nên $|(f^2)'| \ge 1.7$ dọc theo cả hai quỹ đạo trong các bước này. Theo quy tắc dây chuyền, $|(f^{n-1})'| \ge 0.64 \cdot 1.7^{(n-2)/2}$ trên $I_w$, với thừa số $0.64$ cho một bước lẻ còn dư. Định lý giá trị trung bình cho $|I_w| \le C \cdot 1.7^{-n/2}$ với $C = a \cdot 1.7 / 0.64$.
4. Chứng minh của @thm:symb-logistic vẫn đúng với cận của phần 3 thay cho @eq:symb-length: các khoảng lồng nhau co về các điểm, $S$ là một phép đồng phôi, và $\Lambda$ không chứa khoảng nào.
:::

::: solution exr:symb-morse-source
1. Morse và Hedlund cắt mặt thành các mảnh và ghi lại các mảnh, hoặc các cạnh, mà một đường trắc địa lần lượt cắt qua. Di chuyển dọc theo đường trắc địa tới lần cắt tiếp theo là phép dịch của dãy.
2. Một dãy là hồi quy khi mọi khối xuất hiện trong nó đều xuất hiện lại, trong một khoảng cách bị chặn. Dãy Morse hồi quy và không tuần hoàn. Bao đóng quỹ đạo của nó không phải là $\Sigma_2$: dãy được dựng từ các khối $01$ và $10$ và không chứa khối $000$, nên tập mở $[000]$ không gặp bao đóng quỹ đạo.
3. Định lý phát biểu rằng một dãy có không quá $n$ khối khác nhau độ dài $n$, với một $n$ nào đó, thì tuần hoàn từ một lúc nào đó. Vậy một dãy không tuần hoàn từ một lúc nào đó có ít nhất $n + 1$ khối độ dài $n$ với mọi $n$. Các số $W_n$ của một dịch con kiểu hữu hạn với một ma trận bất khả quy và $\lambda > 1$ tăng như $\lambda^n$, nhanh hơn nhiều so với $n + 1$.
:::

::: solution exr:symb-bowen-source
1. Bowen và Lanford xét các thu hẹp của phép dịch lên các tập con đóng bất biến, và họ chứng minh rằng $\zeta = 1/\det(I - tA)$ với một dịch con kiểu hữu hạn có ma trận $A$.
2. Lập luận của họ là một phép đếm. Họ chỉ ra rằng hàm zeta của các dịch con nhận không đếm được giá trị, trong khi chỉ có đếm được các hàm hữu tỉ với hệ số hữu tỉ. Vậy một số dịch con có hàm zeta không hữu tỉ.
3. Theo định lý Cayley-Hamilton, $A^N = c_1 A^{N-1} + \cdots + c_N I$, trong đó $\det(tI - A) = t^N - c_1 t^{N-1} - \cdots - c_N$. Nhân với $A^{n-N}$ và lấy vết ta được $N_n = c_1 N_{n-1} + \cdots + c_N N_{n-N}$ với $n > N$. Với $B$ đây là $N_n = N_{n-1} + N_{n-3}$. Khi đó $q(t) \sum_n N_n t^{n-1}$ là một đa thức với $q(t) = 1 - c_1 t - \cdots - c_N t^N$. Vậy $\frac{d}{dt} \log \zeta$ hữu tỉ. Để chính $\zeta$ hữu tỉ thì cần thêm, đó là các giá trị riêng trong chứng minh của @thm:symb-zeta.
:::
