---
title: Lời giải
source: content/N10-dynamical-systems/11-ergodic-basics/solutions.md
source_hash: "170aa530"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:erg-averages
1. Quỹ đạo chạy qua $0, \frac14, \frac12, \frac34$ với các giá trị $1, 0, -1, 0$. Vậy $A_n \varphi(0) = 1/n$ khi $n \equiv 1$ hoặc $2 \pmod 4$, và bằng $0$ trong các trường hợp còn lại.
2. Quỹ đạo dần tới $0$ với tốc độ $S(x) \approx 3x^2$, nên $\sum_k x_k$ hội tụ tới khoảng $2.128$, và $A_n = (\sum_{k<n} x_k)/n$.
3. $|\omega^n - 1| \le 2$ và $|\omega - 1| = |e^{\pi i k \alpha}| \, |e^{\pi i k \alpha} - e^{-\pi i k \alpha}| = 2|\sin \pi k\alpha|$.
:::

::: answer chk:erg-invariant-integrals
1. Các phiếm hàm $(1 - t)\varphi(0) + t\varphi(1)$, $t \in [0, 1]$. Nếu $\psi \ge 0$ triệt tiêu ngoài $[c^2, c]$, $0 < c < 1$, thì giá của các $\psi \circ f^k$ chỉ chồng lên nhau tại các đầu mút. Vậy $J(\psi) = J(A_n \psi) \le \|\psi\|/n$, và $J$ triệt tiêu mọi hàm triệt tiêu gần $0$ và $1$.
2. Lập luận đường chéo xử lý được đếm được hàm; không thể lồng không đếm được dãy con theo cách này.
3. Không trong cả hai trường hợp: $T(\frac12) = L(\frac12) = 1$, nên $\frac12$ không là điểm bất động.
:::

::: answer chk:erg-unique
1. Một không gian một điểm chỉ có $J(\varphi) = \varphi(p)$, nên có. Một không gian hai điểm có $(1 - t)\varphi(p) + t\varphi(q)$ với mọi $t$, nên không.
2. Chỉ với $\alpha$ nguyên, khi $R_\alpha$ là ánh xạ đồng nhất; nếu không thì $\varphi(0) \ne \varphi(\alpha)$ với một $\varphi$ nào đó.
3. Theo @thm:erg-unique-uniform, $\max_x A_n \varphi(x) \to J(\varphi) = 0$, và $A_n \varphi \ge 0$.
:::

::: answer chk:erg-weyl
1. Các điểm đã sắp xếp $0, \frac13, \frac23$ cho các giá trị lớn nhất bên trong $\frac13, \frac13, \frac13$, nên $D_3^* = \frac13$.
2. Không. $e^{2\pi i k/n} \to 1$, nên các trung bình trong điều kiện 3 dần tới $1$.
3. Nếu $x_{(i)} = x_{(i+1)}$ thì số đếm nhảy một lượng $2/N$ tại điểm đó, và cả hai số hạng của @eq:erg-sorted tại $i$ và $i + 1$ bao được bước nhảy này.
:::

::: answer chk:erg-applications
1. $2^{10} = 1024$ có chữ số đầu là $1$, và $10 \log_{10} 2 = 3.0103$, nên phần lẻ $0.0103$ nằm trong $[0, \log_{10} 2)$.
2. $3^n$ tuân theo, vì $\log_{10} 3$ là vô tỉ ($3^q \ne 10^p$). $10^n$ thì không: chữ số đầu của nó luôn là $1$.
3. Các cung trong số các thớ rời nhau, nên với mỗi $k \ge 1$ có ít hơn $k + 1$ cung dài hơn $1/k$. Mọi cung đều dài hơn một $1/k$ nào đó.
:::

::: answer chk:erg-recurrence
1. Các tập cực tiểu là $\{0\}$ và $\{1\}$, và các điểm hồi quy là $0$ và $1$, vì mọi quỹ đạo khác dần tới $0$.
2. Không. Nếu $M$ là cực tiểu và $p \in M$ là điểm cô lập, thì quỹ đạo của $f(p)$ trù mật trong $M$, nên nó đi qua $p$, và $p$ tuần hoàn. Khi đó quỹ đạo của $p$ là một tập con đóng bất biến, nên nó là $M$, và do đó hữu hạn. Tập đã cho là vô hạn.
3. Chu trình đẩy $\{0, \frac13, \frac23\}$ của @fig:erg-minimal là một tập cực tiểu của một đồng phôi của đường tròn, và nó có ba điểm.
:::

## Bài tập

::: solution exr:erg-periodic-average
1. $mp$ điểm đầu tiên của quỹ đạo chạy $m$ lần qua chu trình, nên tổng bằng $m p J_x(\varphi)$.
2. Các giá trị dọc theo quỹ đạo $0, \frac13, \frac23$ là $1, -\frac12, -\frac12$. Vậy $A_n = 1/n$ với $n \equiv 1 \pmod 3$, $\frac1{2n}$ với $n \equiv 2$, và $0$ với $n \equiv 0$.
:::

::: solution exr:erg-identity-integrals
1. Vì $\varphi \circ \mathrm{id} = \varphi$, tính bất biến là tự động. Trên một tập hữu hạn, một $J$ dương với $J(1) = 1$ có dạng $J(\varphi) = \sum_i t_i \varphi(i)$ với $t_i = J(\mathbf{1}_{\{i\}}) \ge 0$ và $\sum_i t_i = 1$.
2. Cùng lý do đó. Ánh xạ đồng nhất là ergodic duy nhất đúng khi $X$ có một điểm, vì hai điểm $p \ne q$ cho hai tích phân $\varphi(p)$ và $\varphi(q)$.
:::

::: solution exr:erg-n-sevenths
1. Không. Khoảng $[\frac1{14}, \frac2{14})$ không chứa điểm nào, nên tỉ số đếm của nó là $0$, không phải $\frac1{14}$.
2. Mỗi điểm $0, \frac17, \ldots, \frac67$ xuất hiện $10$ lần. Tại $x_{(1)} = 0$ số hạng đầu của @eq:erg-sorted là $\frac1{70} - 0$, và tại $x_{(10)} = 0$ nó bằng $\frac{10}{70} = \frac17$. Các số hạng khác không quá $\frac17$, nên $D_{70}^* = \frac17$, như mã cho. Với mọi $N$, các cung giữa các điểm phân biệt của dãy có độ dài $\frac17$ hoặc hơn, nên $D_N^* \ge g_{\max}/2 \ge \frac1{14}$.
:::

::: solution exr:erg-benford-seven
1. Theo chứng minh của @prop:erg-benford, chữ số đầu là $7$ khi $n \log_{10} 2 \bmod 1 \in [\log_{10} 7, \log_{10} 8)$, một khoảng có độ dài $\log_{10} \frac87 = 0.05799$. Số đếm $5797$ bằng $0.05797 \cdot 10^5$. Giá trị $n$ nhỏ nhất là $46$: $2^{46} = 70368744177664$, và $46 \log_{10} 2 = 13.8474$.
2. $2^n$ bắt đầu bằng $77$ khi phần lẻ nằm trong $[\log_{10} 7.7, \log_{10} 7.8)$, nên giới hạn là $\log_{10} \frac{78}{77} = 0.00560$.
:::

::: solution exr:erg-tent-average
1. $T(\frac15) = \frac25$, $T(\frac25) = \frac45$ và $T(\frac45) = \frac25$. Từ $n = 2$ trở đi quỹ đạo chạy qua chu trình chu kỳ $2$, nên các trung bình dần tới $\frac12 (\frac25 + \frac45) = \frac35$.
2. $L^k(h(y)) = h(T^k y)$ theo @prop:orb-tent-logistic, nên hai tổng trùng nhau từng số hạng.
3. Số double gần $0.3$ nhất là $m/2^{54}$ với một số nguyên $m$. Cả $2y$ và $2 - 2y$ đều chính xác trong số dấu phẩy động và chia đôi mẫu số, nên sau $53$ bước điểm là một bội của $\frac12$, rồi $1$, rồi $0$. Quỹ đạo nằm lại tại điểm bất động $0$, và các trung bình của nó dần tới $0$. Đây là @pit:erg-float-orbit ở dạng tệ nhất.
:::

::: solution exr:erg-unique-not-minimal
1. Cho $\varphi \in C[0, 1]$. Theo tính liên tục đều, $|\varphi(x/2^k) - \varphi(0)| \le \sup_{|t| \le 2^{-k}} |\varphi(t) - \varphi(0)|$ với mọi $x$, và vế phải dần tới $0$. Vậy $A_n \varphi \to \varphi(0)$ đều, và chiều ngược lại trong @thm:erg-unique-uniform cho tính ergodic duy nhất. Tập $\{0\}$ đóng và bất biến, nên $[0, 1]$ không là cực tiểu.
2. $f(x) = x + c \sin^2 \pi x \bmod 1$ với $0 < c < 1/\pi$, sao cho $F' > 0$. Điểm bất động duy nhất của nó là $0$, và mọi quỹ đạo dần tới $0$. Mỗi quỹ đạo ghé thăm một cung đóng $K \subset (0, 1)$ nhiều nhất $C(K)$ lần, nên mọi tích phân bất biến triệt tiêu các hàm có giá trong $K$, và $J(\varphi) = \varphi(0)$.
:::

::: solution exr:erg-logistic-invariance
1. Đạo hàm của $\frac2\pi \arcsin \sqrt c$ là $\frac2\pi \cdot \frac1{\sqrt{1 - c}} \cdot \frac1{2\sqrt c} = \rho(c)$, và cả hai vế triệt tiêu tại $c = 0$.
2. $4x(1 - x) \le c$ đúng khi $x \le u$ hoặc $x \ge 1 - u$, các nghiệm của $4x^2 - 4x + c$. Theo tính đối xứng, khối lượng của nghịch ảnh là $\frac4\pi \arcsin \sqrt u$. Cho $\theta = \arcsin \sqrt u \le \frac\pi4$. Khi đó $\sin 2\theta = 2\sqrt{u(1 - u)} = \sqrt{L(u)} = \sqrt c$, nên $2\theta = \arcsin \sqrt c$ và các khối lượng bằng nhau. Lấy hiệu ta được mọi khoảng $[a, b]$.
:::

::: solution exr:erg-doubling-many
1. Mỗi quỹ đạo tuần hoàn cho một tích phân theo @prop:erg-periodic-integral, và $D$ có các quỹ đạo tuần hoàn với mọi chu kỳ (@prop:orb-doubling-periodic).
2. Khi $D^k(x)$ ở trong một khối số không mà còn ít nhất $j$ số không phía trước, $D^k(x) < 2^{-j}$ và $\cos 2\pi D^k(x)$ gần $1$. Bên trong một khối $01$ còn $j$ cặp phía trước, $D^k(x)$ cách $\frac13$ hoặc $\frac23$ không quá $2^{-2j}$, ở đó côsin bằng $-\frac12$. Với $m_k = k!$, khối thứ $k$ có ít nhất $k!$ chữ số, và các khối trước đó có tổng cộng không quá $2 \sum_{j<k} j! \le 4 (k-1)!$ chữ số. Vậy khối kết thúc tại thời điểm $n$ chiếm ít nhất một phần $k/(k + 4)$ của $n$ chữ số đầu tiên. Do đó các trung bình tại cuối các khối số không dần tới $1$, và tại cuối các khối kia dần tới $-\frac12$. Vì $-\frac12 \le \cos 2\pi D^k(x) \le 1$ với mọi $k$ trừ một phần tỉ lệ dần tới không, đây là các giới hạn dưới và giới hạn trên.
:::

::: solution exr:erg-kac-two-state
1. Lần quay lại đầu tiên mất một bước với xác suất $1 - a$. Với $k \ge 2$ xích phải sang trạng thái thứ hai, ở lại đó $k - 2$ bước rồi quay về, với xác suất $a (1 - b)^{k-2} b$.
2. Giá trị trung bình là $(1 - a) + a \sum_{k \ge 2} k (1 - b)^{k-2} b = (1 - a) + a(1 + 1/b) = 1 + a/b$. Vì $q_1 = b/(a + b)$, số này bằng $(a + b)/b = 1/q_1$.
:::

::: solution exr:erg-sqrt-n
1. $\sqrt n - m \in [a, b)$ nghĩa là $(m + a)^2 \le n < (m + b)^2$. Khoảng này có độ dài $2m(b - a) + b^2 - a^2$, và nó chứa số số nguyên bằng độ dài này sai khác không quá $1$.
2. Với $M^2 \le N < (M + 1)^2$, các khối đầy đủ $m < M$ đóng góp $(b - a) M^2 + O(M)$, và khối cuối không quá $2M + 1$. Chia cho $N = M^2 + O(M)$ ta được $b - a + O(1/M)$, đều theo $a, b$.
3. Các giá trị với $\log n \bmod 1 \in [0, \frac12)$ là các $n$ trong $[e^m, e^{m + 1/2})$. Tại $N = \lfloor e^{m + 1/2} \rfloor$ tỉ lệ của chúng dần tới $(e^{1/2} - 1)/(e^{1/2} - e^{-1/2}) = 0.62$, không phải $\frac12$.
:::

::: solution exr:erg-compute
1. Với số vàng $N D_N^* = 1.098, 2.078, 1.347, 2.908, 2.613$, và với $\sqrt2$ nó bằng $1.289, 1.893, 1.908, 2.511, 2.821$. Cả hai tăng gần như $\log N$, và $N D_N^* / \log N$ luôn nhỏ hơn $\frac12$ với số vàng. Cả hai số đều có các thương riêng bị chặn.
2. Hai bảng trùng nhau, với các số đếm của @sec:erg-applications. Khoảng cách gần nhất với $4 \le n \le 10^5$ là $1.66 \times 10^{-6}$.
3. Tổng thường lệch khỏi $10^6$ một lượng $1.61 \times 10^{-4}$, và tổng có bù cho $10^6$ đến tận bit cuối.
:::

::: solution exr:erg-lean
```lean
import Mathlib.Dynamics.BirkhoffSum.Basic

open Function

/-- At a fixed point the Birkhoff sum over `n` steps is `n • g x`. -/
theorem birkhoffSum_fixed {α M : Type*} [AddCommMonoid M] {f : α → α} {x : α}
    (h : IsFixedPt f x) (g : α → M) (n : ℕ) :
    birkhoffSum f g n x = n • g x := by
  induction n with
  | zero => simp
  | succ n ih => rw [birkhoffSum_succ_apply, ih, (h.iterate n).eq, succ_nsmul]

/-- The same statement from Mathlib. -/
example {α M : Type*} [AddCommMonoid M] {f : α → α} {x : α}
    (h : IsFixedPt f x) (g : α → M) (n : ℕ) :
    birkhoffSum f g n x = n • g x :=
  h.birkhoffSum_eq g n
```

Bước quy nạp dùng việc $x$ là điểm bất động của mọi bước lặp, `IsFixedPt.iterate`, nên số hạng mới `g (f^[n] x)` là `g x`. Đây là phần 1 của @exr:erg-periodic-average với $p = 1$. Tệp đã được kiểm tra với Mathlib.
:::

::: solution exr:erg-krylov-limits
1. Các đa thức trù mật trong $C[0, 1]$ theo định lý Weierstrass, và các trung bình của một đa thức hội tụ khi các trung bình của mỗi $x^m$ hội tụ. Chọn dãy con cho $x^0, x^1, x^2, \ldots$ bằng lập luận đường chéo; phần còn lại của chứng minh không đổi.
2. Nếu $A_{n_i} \varphi(x) \to c$, áp dụng @thm:erg-krylov-bogolyubov cho $x_i = x$ và $n_i$. Một dãy con nữa cho một tích phân bất biến $J$, và $J(\varphi) = c$.
3. Mọi điểm giới hạn của dãy bị chặn $A_n \varphi(x)$ là giá trị chung $J(\varphi)$, nên dãy hội tụ.
:::

::: solution exr:erg-strictly-ergodic
1. Đây là @thm:erg-unique-uniform với giá trị lớn nhất được viết ra; lập luận bằng phản chứng với @thm:erg-krylov-bogolyubov.
2. Cho $x \in X$ và cho $U$ là một tập mở khác rỗng. Chọn $\psi \ge 0$, không đồng nhất bằng $0$, triệt tiêu ngoài $U$. Khi đó $A_n \psi(x) \to J(\psi) > 0$, nên $f^k(x) \in U$ với một $k$ nào đó. Mọi tập mở đều gặp quỹ đạo.
3. Cho $\psi \ge 0$ với $\psi(x_0) = 2c > 0$, và $U = \{\psi > c\}$. Mọi quỹ đạo đều gặp $U$, nên các tập mở $f^{-j}(U)$ phủ $X$, và theo tính compact chỉ cần $j \le N$. Khi đó $\sum_{j \le N} \psi \circ f^j \ge c$, và tính bất biến cho $(N + 1) J(\psi) \ge c$. Với $x \mapsto x/2$, các quỹ đạo của $x > 0$ tránh $(x, 1]$, và $J(\psi) = \psi(0) = 0$ khi $\psi$ triệt tiêu tại $0$.
:::

::: solution exr:erg-weyl-torus
1. Chứng minh của @thm:erg-weyl chuyển sang được với các tích $e_k(x) e_l(y)$. Các tổ hợp của chúng trù mật trong các hàm liên tục tuần hoàn chu kỳ $1$ theo mỗi biến (@thm:sw-stone-weierstrass), và các hộp $[a, b) \times [c, d)$ được kẹp giữa các hàm liên tục.
2. Trung bình của $e^{2\pi i n (k\alpha + l\beta)}$ trên $n \le N$ dần tới $0$ khi $k\alpha + l\beta \notin \mathbb{Z}$, theo tổng cấp số nhân, và bằng $1$ trong trường hợp còn lại.
3. Nếu $k(\sqrt2 - 1) + l(\sqrt3 - 1) = m$ thì $k\sqrt2 + l\sqrt3$ là một số nguyên. Bình phương lên ta được $2k^2 + 3l^2 + 2kl\sqrt6$, nên $kl = 0$, và khi đó $k = l = 0$ vì $\sqrt2$ và $\sqrt3$ là vô tỉ. Vậy quỹ đạo phân bố đều, mọi hộp đều nhận các điểm của quỹ đạo với chỉ số lớn tùy ý, và $(0, 0) \in \omega((0, 0))$.
:::

::: solution exr:erg-recurrence-proofs
1. Mỗi $Y_m$ khác rỗng, đóng và bất biến, nên $M = \bigcap_m Y_m$ cũng vậy, theo tính compact. Nếu $K \subsetneq M$ khác rỗng, đóng và bất biến, chọn $x \in M \setminus K$ và một $U_m$ với $x \in U_m$ và $U_m \cap K = \emptyset$. Khi đó $K \subseteq Y_{m-1}$ không gặp $U_m$, nên theo cách dựng $Y_m$ không gặp $U_m$, mâu thuẫn với $x \in M \subseteq Y_m$.
2. Tập $M \setminus \bigcup_{n \ge 0} f^{-n}(U)$ đóng và bất biến, và nó không gặp $U \cap M \ne \emptyset$. Theo tính cực tiểu nó rỗng. Vậy các tập mở $f^{-n}(U)$ phủ tập compact $M$, và hữu hạn tập là đủ.
3. Áp dụng phần 2 cho điểm $f^k(x) \in M$: một $f^{k + j}(x)$ với $0 \le j \le N$ nằm trong $U$.
:::

::: solution exr:erg-weyl-paper
1. Weyl xấp xỉ hàm chỉ thị của một khoảng từ trên và từ dưới bằng các hàm liên tục, và các hàm này bằng các đa thức lượng giác, như trong chứng minh của @thm:erg-weyl, (3) suy ra (1). Các bước là như nhau, trong ngôn ngữ của tích phân Riemann.
2. Cho $u_n = e^{2\pi i k n^2 \alpha}$ và $1 \le H \le N$. Viết $\sum_{n \le N} u_n$ thành một trung bình trên các phép dịch $u_{n + h}$, $0 \le h < H$, rồi áp dụng bất đẳng thức Cauchy-Schwarz, ta được
$$ \Bigl| \frac1N \sum_{n \le N} u_n \Bigr|^2 \le \frac{C}{H} + \frac{C}{H} \sum_{h = 1}^{H} \Bigl| \frac1N \sum_{n \le N} u_{n + h} \overline{u_n} \Bigr| + \frac{CH}{N} . $$
Ở đây $u_{n + h} \overline{u_n} = e^{2\pi i k (2hn\alpha + h^2\alpha)}$, và trung bình của nó theo $n$ không quá $1/(N |\sin 2\pi h k \alpha|)$. Cho $N \to \infty$ với $H$ cố định, rồi cho $H \to \infty$.
:::

::: solution exr:erg-birkhoff-paper
1. Các chuyển động hồi quy của Birkhoff là các điểm hồi quy đều của phần 3 của @exr:erg-recurrence-proofs. Mỗi điểm như vậy nằm trong một tập cực tiểu, là bao đóng quỹ đạo của nó. @def:erg-recurrent đòi hỏi ít hơn: chỉ cần quỹ đạo quay lại gần điểm xuất phát, không có chặn cho các khoảng cách.
2. Birkhoff chuyển sang các tập đóng bất biến nhỏ hơn chừng nào còn làm được, và tính đếm được của một cơ sở làm cho quá trình dừng lại. Phần 1 sắp xếp cùng ý tưởng đó thành một dãy đánh chỉ số theo cơ sở. Bổ đề Zorn thay nó bằng một phần tử cực đại.
:::
