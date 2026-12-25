---
title: "Lời giải"
source: content/G17-geometric-group-theory/01-cayley-graphs/solutions.md
source_hash: "eed30b35"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wmet-opening
1. Ta có $10 = 3 + 3 + 2 + 2$ trong $4$ bước, và $\lceil \frac{10}{3} \rceil = 4$.
2. Số phần tử là $4 \cdot 3^3 = 108$.
3. Bạn cần $5$ bước, chẳng hạn $5 + 5 + 1 + 1 + 1$ hoặc $5 + 5 + 5 - 1 - 1$.
:::

::: answer chk:wmet-length
1. Giá trị là $7$. Các chữ cái $0$ và $-1$ không làm thay đổi gì.
2. Hai phần tử khác nhau bất kỳ có khoảng cách $1$.
3. Hoán vị $(1\ 3) = (1\ 2)(2\ 3)(1\ 2)$ có độ dài $3$. Nó là hoán vị lẻ, nên độ dài của nó là số lẻ, và nó không phải là một phần tử sinh.
:::

::: answer chk:wmet-graph
1. Điều đó xảy ra nếu $s \ne 1$ có cấp $2$, hoặc nếu $s^{-1}$ là một phần tử khác của $S$.
2. Khoảng cách là $3.5$.
3. Số đường trắc địa là $\binom{4}{2} = 6$.
4. Đáp án là $S = \{ 2, 3 \}$. Phần tử sinh $2$ cho hai tam giác $\{0, 2, 4\}$ và $\{1, 3, 5\}$, và phần tử sinh $3$ cho ba cạnh giữa chúng.
:::

::: answer chk:wmet-loops
1. Hai đĩa, là các hình vuông ở hai bên của cạnh đó.
2. Phức có $5$ đỉnh, $5$ cạnh và $5$ đĩa.
3. Nó kết thúc tại $gr_i$, và phần còn lại của $r$ dẫn trở về $g$.
4. Ở đây $\beta(u) = a^2$, $\beta(v) = a^3$ và $\alpha(a) = u^{-1}v$. Vậy $\mathbb{Z} = \langle u, v \mid u^{-1}(u^{-1}v)^2, \ v^{-1}(u^{-1}v)^3 \rangle$.
:::

::: answer chk:wmet-dehn
1. Diện tích là $2$. Theo @eq:wmet-commutator-powers, hai từ quan hệ là đủ. Trong chứng minh của @prop:wmet-area-square, từ này có ảnh là $Z^2$, nên một từ quan hệ là chưa đủ.
2. Diện tích là $k$, với $k \ge 0$. Trong nhóm tự do $\langle a \rangle$, một tích của $N$ liên hợp của $a^{\pm 3}$ là $a^{3j}$ với $|j| \le N$.
3. Có, theo @thm:wmet-word-problem với $f(n) = 5n + 3$.
:::

::: answer chk:wmet-index
1. Một phép trình bày với $3 \cdot 1 + 1 = 4$ phần tử sinh và $3$ từ quan hệ.
2. Không. Một nhóm con có chỉ số hữu hạn trong $\mathbb{Z}^2$ đẳng cấu với $\mathbb{Z}^2$, và một nhóm con như vậy trong $\mathbb{Z}$ đẳng cấu với $\mathbb{Z}$.
3. Ba nhóm con, là hạt nhân của ba đồng cấu toàn ánh lên $\mathbb{Z}/2$.
:::

::: answer chk:wmet-gallery
1. Kết quả là $z^2$: hai chữ cái $x$ làm cho $p = 2$ khi $y$ được đọc.
2. Ta có $l = 0$, $r = 4$ và $p = 0$, nên độ dài là $2 + 4 + 4 = 10$.
3. Đó là ánh xạ $u \mapsto \frac12(2u + 1) = u + \frac12$.
4. Không. Việc đưa $t$ đến $1$ và $a$ đến $0$ cho một đồng cấu đến $\mathbb{Z}$, nên $|t^k| = |k|$.
:::

::: answer chk:wmet-residual
1. Chẳng hạn $(\mathbb{Z}/4)^2$, vì $6$ không chia hết cho $4$.
2. Các hoán vị của $\{0, 1, 2\}$ với $\sigma_a(1) = 0$ và $\sigma_b(2) = 1$, chẳng hạn các chuyển vị $(0\ 1)$ và $(1\ 2)$.
3. Không. Ánh xạ $(v_0, v_1, v_2, \dots) \mapsto (v_1, v_2, \dots)$ là toàn ánh nhưng không phải là đơn ánh.
:::

::: answer chk:wmet-computing
1. Số các tích là $4 \cdot b(2) = 4 \cdot 17 = 68$.
2. Các từ khác nhau có thể gọi tên cùng một phần tử. Phép tìm kiếm sẽ đếm mỗi từ trong số đó.
3. Ta có $l = -2$ và $r = 5$, nên độ dài là $3 + 7 + \min(9, 5) = 15$.
:::

## Bài tập

::: solution exr:wmet-two-five
Hình cầu có $13$ phần tử: các số $0$, $\pm 2$, $\pm 5$ có độ dài không quá $1$, và các số $\pm 4$, $\pm 3$, $\pm 7$, $\pm 10$ có độ dài $2$. Số $1$ không nằm trong hình cầu. Nó có độ dài $3$, vì $1 = 5 - 2 - 2$.
:::

::: solution exr:wmet-plane-sphere
Với $(1, 0)$ và $(0, 1)$, độ dài của $(p, q)$ là $|p| + |q|$. Các điểm có $|p| + |q| = n$ nằm trên bốn cạnh của một hình vuông, mỗi cạnh $n$ điểm nếu mỗi góc được tính cho một cạnh. Vậy có $4n$ điểm.

Khi có thêm $(1, 1)$, mỗi bước thay đổi mỗi số $p$, $q$ và $p - q$ không quá $1$. Vậy độ dài của $(p, q)$ ít nhất là $m = \max(|p|, |q|, |p - q|)$. Độ dài đó bằng $m$: nếu $p$ và $q$ cùng dấu, hãy dùng bước chéo nhiều lần nhất có thể, và nếu không thì chỉ dùng các bước khác. Có $2n + 1$ điểm với $m = n$ và $p, q \ge 0$, có cùng số điểm như thế với $p, q \le 0$, và có $2(n - 1)$ điểm với $p$ và $q$ trái dấu. Tổng cộng có $6n$ điểm. Hình cầu bán kính $2$ là một hình vuông với $13$ điểm trong trường hợp thứ nhất, và là một hình lục giác với $1 + 6 + 12 = 19$ điểm trong trường hợp thứ hai.
:::

::: solution exr:wmet-six
Với $(1, 0)$ và $(0, 1)$, đồ thị là một hình lăng trụ tam giác: hai tam giác cho hai giá trị của thành phần thứ nhất, và ba cạnh giữa chúng. Phần tử $(1, 1)$ có cấp $6$, nên nó sinh ra nhóm, và đồ thị là một hình lục giác.
:::

::: solution exr:wmet-loop-eight
Lấy $x^2y^2x^{-2}y^{-2}$. Theo @prop:wmet-area-square với $n = 2$, diện tích của nó là $4$.
:::

::: solution exr:wmet-triangle-tree
Các cạnh của $u$ nối $g$, $gu$ và $gu^2$, nên chúng tạo thành một tam giác cho mỗi lớp kề $g\langle u \rangle$, và các lớp kề khác nhau thì rời nhau. Tại mỗi đỉnh $g$ có thêm một cạnh nữa, từ $g$ đến $gc$. Nó dẫn đến một lớp kề khác, vì $c \notin \langle u \rangle$.

Gọi $T$ là đồ thị sau khi co các tam giác. Nó liên thông, vì đồ thị Cayley liên thông. Giả sử $T$ có một đường đi khép kín gồm $k \ge 1$ cạnh, trong đó mọi cạnh đều có cạnh tiếp theo khác với chính nó, có thể trừ tại điểm xuất phát. Nâng nó lên đồ thị Cayley. Giữa hai cạnh mang nhãn $c$, đường nâng đi dọc theo một cạnh của một tam giác, vì nếu không thì nó sẽ dùng lại chính cạnh vừa đi. Vậy nó đọc
$$ c \, u^{e_1} c \, u^{e_2} \cdots c \, u^{e_{k-1}} c , \quad e_i = \pm 1 , $$
và nó kết thúc trong chính tam giác nơi nó bắt đầu. Vậy từ này nằm trong $\langle u \rangle$. Nhưng nó là một dạng chuẩn tắc của tích tự do với chữ cái đầu là $c$ (@prop:svk-reduced-words), nên nó không nằm trong $\langle u \rangle$. Đây là một mâu thuẫn, và $T$ là một cây.
:::

::: solution exr:wmet-more-isometries
Ánh xạ $n \mapsto -n$ bảo toàn $|m - n|$ và cố định $0$. Một phép nhân bên trái $n \mapsto k + n$ mà cố định $0$ thì có $k = 0$ và là ánh xạ đồng nhất.

Cho $\varphi$ là một phép đẳng cự và đặt $c = \varphi(0)$. Khi đó $\varphi(1) = c + \varepsilon$ với $\varepsilon = \pm 1$. Ánh xạ $\psi(n) = \varepsilon(\varphi(n) - c)$ là một phép đẳng cự cố định $0$ và $1$. Vậy $|\psi(n)| = |n|$ và $|\psi(n) - 1| = |n - 1|$. Với $\psi(n) = -n$, phương trình thứ hai cho $n = 0$. Vậy $\psi(n) = n$, và $\varphi(n) = c + \varepsilon n$. Các phép đẳng cự là các ánh xạ $n \mapsto \pm n + c$.
:::

::: solution exr:wmet-heisenberg-plane
Một chữ cái $x^{\pm 1}$ hoặc $y^{\pm 1}$ thay đổi số $p$ của ma trận không quá $1$, nên $|x^k| \ge |k|$, và $|x^k| = |k|$. Vậy $\Delta(n) = n$ với $\langle x \rangle$.

Các phần tử $x$ và $z$ giao hoán với nhau, và $x^iz^j = (i, 0, j)$. Vậy $\langle x, z \rangle \cong \mathbb{Z}^2$, và $z^k$ có độ dài $k$ trong nhóm con đó với các phần tử sinh $x, z$. Trong $H(\mathbb{Z})$, ta có $|z^{n^2}| \le 4n$ theo @prop:wmet-heisenberg-centre. Vậy $\Delta(4n) \ge n^2$, và mọi cận dạng $\Delta(n) \le Cn$ đều sai.
:::

::: solution exr:wmet-rationals
Cho $\varphi$ là một đồng cấu từ $\mathbb{Q}$ đến một nhóm hữu hạn có $m$ phần tử. Với $g \in \mathbb{Q}$ ta có $g = m \cdot \frac{g}{m}$, nên $\varphi(g) = \varphi(\frac{g}{m})^m = 1$. Vậy mọi đồng cấu đến các nhóm hữu hạn đều tầm thường, và $\mathbb{Q}$ không hữu hạn thặng dư.

Cho $\varphi \colon \mathbb{Q} \to \mathbb{Q}$ là một đồng cấu và đặt $c = \varphi(1)$. Từ $n \varphi(\frac{m}{n}) = \varphi(m) = mc$ ta được $\varphi(q) = cq$. Nếu $\varphi$ là toàn ánh thì $c \ne 0$, và $\varphi$ là đơn ánh. Vậy $\mathbb{Q}$ là nhóm Hopfian. @thm:wmet-malcev chỉ đi theo một chiều: nó không nói rằng một nhóm Hopfian là hữu hạn thặng dư.
:::

::: solution exr:wmet-finite-dehn
Cho $\langle S \mid R \rangle$ là phép trình bày đó. Với mỗi $g \in G$, chọn một từ $v_g$ gọi tên $g$, với $v_1$ là từ rỗng. Cho $w = x_1 \cdots x_n$ là một từ với $w = 1$ trong $G$, và gọi $g_i$ là phần tử mà $x_1 \cdots x_i$ gọi tên. Khi đó $g_0 = g_n = 1$ và
$$ w = \prod_{i=1}^{n} v_{g_{i-1}} x_i v_{g_i}^{-1} \quad \text{trong } F(S) . $$
Mỗi nhân tử gọi tên $1$, và nó là một trong không quá $2|S| \cdot |G|$ từ $v_g x v_{gx}^{-1}$ với $g \in G$ và một chữ cái $x$. Gọi $C$ là diện tích lớn nhất của các từ này. Khi đó $\operatorname{Area}(w) \le Cn$, nên $\delta(n) \le Cn$.
:::

::: solution exr:wmet-extension
Cho $N = \langle X \mid P \rangle$ và $G/N = \langle Y \mid Q \rangle$ là các phép trình bày hữu hạn. Với mỗi $y \in Y$, chọn một phần tử của $G$ trong lớp kề của nó, và cũng viết $y$ cho phần tử này. Với $q \in Q$, từ $q$ gọi tên một phần tử của $N$ trong $G$. Chọn một từ $v_q$ trong $X$ cho phần tử đó. Với $x \in X$, $y \in Y$ và $\varepsilon = \pm 1$, chọn một từ $w_{x,y,\varepsilon}$ trong $X$ gọi tên $y^{\varepsilon} x y^{-\varepsilon} \in N$. Gọi $\Gamma$ là nhóm với các phần tử sinh $X \cup Y$ và hữu hạn từ quan hệ
$$ P , \quad q v_q^{-1} , \quad y^{\varepsilon} x y^{-\varepsilon} w_{x,y,\varepsilon}^{-1} . $$
Mọi từ quan hệ này đều gọi tên $1$ trong $G$, nên có một đồng cấu $\pi \colon \Gamma \to G$. Nó là toàn ánh, vì $X$ sinh ra $N$ và $Y$ sinh ra $G$ modulo $N$.

Giả sử $\pi(\gamma) = 1$, và gọi $M$ là nhóm con của $\Gamma$ sinh bởi $X$. Theo các từ quan hệ cuối cùng, $M$ là chuẩn tắc. Nhóm $\Gamma/M$ được sinh bởi $Y$, và các từ quan hệ $Q$ bằng $1$ trong đó. Vậy theo @thm:pres-dyck có một đồng cấu toàn ánh $G/N \to \Gamma/M$ đưa mỗi chữ cái $y$ đến chính nó. Hợp thành của nó với $\Gamma/M \to G/N$ là ánh xạ đồng nhất, nên $\Gamma/M \to G/N$ là một đẳng cấu. Vậy $\gamma \in M$. Theo cùng cách đó, các từ quan hệ $P$ bằng $1$ trong $M$, nên có một đồng cấu toàn ánh $N \to M$ đưa mỗi chữ cái $x$ đến chính nó, và $\pi \colon M \to N$ là một đẳng cấu. Vậy $\gamma = 1$, và $\pi$ là một đẳng cấu.

Với khẳng định cuối cùng, cho $H \le G$ có chỉ số hữu hạn và có một phép trình bày hữu hạn. Theo @lem:wmet-finitely-many, nó chứa một nhóm con chuẩn tắc $N$ của $G$ có chỉ số hữu hạn. Theo @thm:wmet-finite-index, $N$ có trình bày hữu hạn. Nhóm hữu hạn $G/N$ cũng có trình bày hữu hạn, nên ta áp dụng được phần thứ nhất.
:::

::: solution exr:wmet-simple-group
Cho $G = \langle S \mid R \rangle$ là nhóm đơn với $S$ và $R$ hữu hạn, nên $G \ne 1$. Cho $w$ là một từ. Nhóm $\langle S \mid R \cup \{w\} \rangle$ là $G$ nếu $w = 1$ trong $G$. Nếu $w \ne 1$ thì nhóm đó tầm thường, vì bao đóng chuẩn tắc của $w$ trong $G$ là $G$. Vậy hãy chạy luân phiên hai phép tìm kiếm. Phép thứ nhất liệt kê các tích của các liên hợp của các phần tử của $R$ và nghịch đảo của chúng, và nó dừng nếu dạng rút gọn của $w$ xuất hiện. Phép thứ hai liệt kê các tích của các liên hợp của các phần tử của $R \cup \{w\}$ và nghịch đảo của chúng, và nó dừng khi mỗi chữ cái $s \in S$ đều đã xuất hiện. Nếu $w = 1$ trong $G$ thì chỉ phép thứ nhất dừng. Nếu $w \ne 1$ thì chỉ phép thứ hai dừng.
:::

::: solution exr:wmet-automorphisms
Cho $\alpha \ne \mathrm{id}$ là một tự đẳng cấu. Chọn $g$ với $\alpha(g) \ne g$, và đặt $h = g^{-1}\alpha(g) \ne 1$. Vì $G$ hữu hạn thặng dư, có một nhóm con có chỉ số hữu hạn $m$ không chứa $h$. Gọi $K$ là giao của mọi nhóm con có chỉ số $m$ trong $G$. Theo @lem:wmet-finitely-many, chỉ có hữu hạn nhóm con như vậy, nên $K$ có chỉ số hữu hạn. Mỗi tự đẳng cấu của $G$ hoán vị các nhóm con có chỉ số $m$, nên nó đưa $K$ lên $K$. Nói riêng, $K$ là chuẩn tắc, nhờ các tự đẳng cấu $x \mapsto kxk^{-1}$.

Vậy mỗi tự đẳng cấu của $G$ cho một tự đẳng cấu của nhóm hữu hạn $G/K$, và điều này xác định một đồng cấu $\operatorname{Aut}(G) \to \operatorname{Aut}(G/K)$ đến một nhóm hữu hạn. Ảnh của $\alpha$ đưa $gK$ đến $\alpha(g)K$. Lớp kề này khác $gK$, vì $g^{-1}\alpha(g) = h \notin K$. Vậy ảnh của $\alpha$ khác ánh xạ đồng nhất.
:::

::: solution exr:wmet-heisenberg-spheres
Chương trình trong `examples/G17/cayley/` dùng @alg:wmet-ball với dạng chuẩn tắc $(p, q, r)$.

| Độ dài | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x, y$ | 1 | 4 | 12 | 36 | 82 | 164 | 294 | 476 | 724 | 1052 |
| $x, y, z$ | 1 | 6 | 22 | 54 | 106 | 190 | 318 | 502 | 754 | 1086 |

Danh sách thứ hai lớn hơn kể từ độ dài $1$, vì $z$ là một lối tắt mới. Nhưng tỉ số lớn nhất ở độ dài $2$, nơi nó là $\frac{22}{12} \approx 1.83$, rồi nó giảm xuống $\frac{1086}{1052} \approx 1.03$. Vì $|z| = 4$ với $x$ và $y$, @prop:wmet-change-generators cho $C = 4$. Với các hình cầu $b$ của danh sách thứ nhất và $b'$ của danh sách thứ hai, điều này có nghĩa là $b(n) \le b'(n) \le b(4n)$. Chẳng hạn, các hình cầu bán kính $2$ có $17$ và $29$ phần tử, và $b(8) = 1793$.
:::

::: solution exr:wmet-lean-heisenberg
Ba định lý đầu cho các lũy thừa của các ma trận, bằng quy nạp. Trong bước cuối của mỗi định lý, `simp` nhân hai ma trận và so sánh chín phần tử. Định lý thứ tư nhân các lũy thừa với nhau.

```lean
import Mathlib

abbrev M3 := Matrix (Fin 3) (Fin 3) ℤ
def X : M3 := !![1, 1, 0; 0, 1, 0; 0, 0, 1]
def Y : M3 := !![1, 0, 0; 0, 1, 1; 0, 0, 1]
def Z : M3 := !![1, 0, 1; 0, 1, 0; 0, 0, 1]

theorem X_pow (n : ℕ) : X ^ n = !![1, (n : ℤ), 0; 0, 1, 0; 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, X]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem Y_pow (n : ℕ) : Y ^ n = !![1, 0, 0; 0, 1, (n : ℤ); 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, Y]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem Z_pow (n : ℕ) : Z ^ n = !![1, 0, (n : ℤ); 0, 1, 0; 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, Z]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem X_pow_mul_Y_pow (n m : ℕ) :
    X ^ n * Y ^ m = Z ^ (n * m) * Y ^ m * X ^ n := by
  rw [X_pow, Y_pow, Z_pow]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_three]

theorem commutator_pow {G : Type*} [Group G] (x y z : G) (n m : ℕ)
    (h : x ^ n * y ^ m = z ^ (n * m) * y ^ m * x ^ n) :
    x ^ n * y ^ m * (x ^ n)⁻¹ * (y ^ m)⁻¹ = z ^ (n * m) := by
  rw [h]; group
```

Các ma trận có định thức $1$, nên chúng nằm trong nhóm $\mathrm{GL}(3, \mathbb{Z})$. Ở đó ta áp dụng được định lý cuối cùng, và cùng với định lý thứ tư, nó cho $X^nY^mX^{-n}Y^{-m} = Z^{nm}$.
:::
