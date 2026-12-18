---
title: Ánh xạ con mèo
source: content/N10-dynamical-systems/04-structural-stability/03-sst-cat-map.md
source_hash: "aa767845"
translator: agent
reviewed_by: ""
---

Các ánh xạ của @sec:sst-persistence có hữu hạn điểm tuần hoàn, và tính ổn định của chúng là một mệnh đề về các điểm này. Một ánh xạ có vô hạn điểm tuần hoàn, tất cả đều hyperbolic và trù mật, cũng có thể ổn định. Ví dụ đầu tiên là một ánh xạ tuyến tính của mặt xuyến, kéo giãn theo một hướng và co lại theo một hướng khác tại mọi điểm. Arnold và Avez vẽ tác động của nó lên hình một con mèo, và từ đó nó được gọi là ánh xạ con mèo.

## Một ánh xạ tuyến tính của mặt xuyến

Mặt xuyến $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ là hình vuông đơn vị với các cạnh đối diện được dán lại (@fig:spq-torus). Một ma trận $A$ có các phần tử nguyên ánh xạ $\mathbb{Z}^2$ vào chính nó, nên $A(x + m) = Ax + Am$ với $Am \in \mathbb{Z}^2$ khi $m \in \mathbb{Z}^2$. Vậy $A$ cảm sinh một ánh xạ của mặt xuyến.

::: definition def:sst-cat-map (Tự đẳng cấu hyperbolic của xuyến)
Cho $A$ là một ma trận nguyên $2 \times 2$ với $\det A = \pm 1$ và không có trị riêng nào có môđun $1$. Ánh xạ $f_A \colon T^2 \to T^2$, $f_A(x + \mathbb{Z}^2) = Ax + \mathbb{Z}^2$, là một **tự đẳng cấu hyperbolic của xuyến**. **Ánh xạ con mèo** là $f_A$ với
$$ A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad A^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} . $$ {#eq:sst-cat-matrix}
:::

Vì $\det A = \pm 1$, nghịch đảo $A^{-1}$ cũng có các phần tử nguyên, nên $f_A$ là một vi phôi của mặt xuyến với nghịch đảo $f_{A^{-1}}$. Phép nâng của nó là ánh xạ tuyến tính $A$, và đạo hàm của nó tại mọi điểm là $A$. Với ánh xạ con mèo, vết bằng $3$ và định thức bằng $1$, nên các trị riêng là
$$ \lambda = \frac{3 + \sqrt5}{2} = 2.618 , \qquad \lambda^{-1} = \frac{3 - \sqrt5}{2} = 0.382 , $$
với các vectơ riêng $e_u = (1, s)$ và $e_s = (1, -1/s)$, trong đó $s = (\sqrt5 - 1)/2 = 0.618$. Vậy mọi điểm đều hyperbolic theo nghĩa đạo hàm kéo giãn $e_u$ theo hệ số $\lambda$ và co $e_s$ theo hệ số $\lambda^{-1}$. @fig:sst-cat-map cho thấy $A$ tác động lên hình vuông như thế nào: nó trượt hình vuông thành một hình bình hành có diện tích $1$, và phép dán cắt hình bình hành này thành các mảnh rồi đặt chúng trở lại.

::: figure fig:sst-cat-map {fig=n10-sst-cat-map panels=2 width=1.0}
Ánh xạ con mèo. (a) Hình vuông đơn vị (màu xám) và ảnh của nó qua $A$, hình bình hành có các đỉnh $(0, 0)$, $(2, 1)$, $(3, 2)$ và $(1, 1)$. (b) Các đường thẳng $x = 1$, $x = 2$ và $y = 1$ cắt hình bình hành thành bốn mảnh; được dời trở lại bằng các vectơ nguyên, chúng lát lại hình vuông. Đó là $f_A$ trên $T^2$.
:::

## Các điểm tuần hoàn

Một điểm tuần hoàn của $f_A$ là một nghiệm của $A^k x \equiv x$ modulo $\mathbb{Z}^2$. Đếm các nghiệm là một câu hỏi về lưới.

::: lemma lem:sst-lattice-count (Đếm bằng một định thức)
Cho $B$ là một ma trận nguyên $2 \times 2$ với $\det B \ne 0$. Số các điểm $x \in T^2$ với $Bx \in \mathbb{Z}^2$ là $|\det B|$.
:::

::: proof
Ánh xạ $x \mapsto Bx$ là một song ánh từ tập các nghiệm $x \in \mathbb{R}^2$ lên $\mathbb{Z}^2$, và nó ánh xạ $\mathbb{Z}^2$ lên $B\mathbb{Z}^2$. Vậy các nghiệm trong $T^2$ tương ứng với các lớp kề của $B\mathbb{Z}^2$ trong $\mathbb{Z}^2$. Thay $B$ bởi $BU$, với $U$ là một ma trận nguyên có định thức $\pm 1$, không làm thay đổi $B\mathbb{Z}^2 = BU\mathbb{Z}^2$ lẫn $|\det B|$. Các phép biến đổi cột “đổi chỗ hai cột”, “đổi dấu một cột” và “cộng một bội nguyên của một cột vào cột kia” có dạng này. Theo thuật toán Euclid trên hàng đầu tiên, chúng đưa $B$ về dạng
$$ \begin{pmatrix} a & 0 \\ c & d \end{pmatrix} , \qquad a, d > 0 . $$
Bây giờ mọi $(i, j) \in \mathbb{Z}^2$ sai khác đúng một điểm $(i', j')$ với $0 \le i' < a$ và $0 \le j' < d$ bởi một phần tử $k(a, c) + l(0, d)$ của $B\mathbb{Z}^2$. Trước hết $k$ được xác định bởi $0 \le i - ka < a$, rồi $l$ bởi $0 \le j - kc - ld < d$. Vậy có $ad = |\det B|$ lớp kề.
:::

::: proposition prop:sst-cat-periodic (Các điểm tuần hoàn của ánh xạ con mèo)
Các điểm tuần hoàn của ánh xạ con mèo là các điểm của $T^2$ có tọa độ hữu tỉ, nên chúng trù mật. Số điểm bất động của $f_A^k$ là
$$ |\det(A^k - I)| = \lambda^k + \lambda^{-k} - 2 , $$ {#eq:sst-cat-count}
bằng $1, 5, 16, 45, 121$ với $k = 1, \ldots, 5$. Mọi điểm tuần hoàn đều hyperbolic.
:::

::: proof
Cho $x = (a/N, b/N)$ với các số nguyên $a, b$ và $N \ge 1$. Tập hữu hạn $G_N$ các điểm $(i/N, j/N)$ của $T^2$ được $f_A$ và $f_A^{-1}$ ánh xạ vào chính nó, nên $f_A$ hoán vị nó. Mọi điểm của một tập hữu hạn bị hoán vị bởi một song ánh đều tuần hoàn. Ngược lại, $f_A^k(x) = x$ nghĩa là $(A^k - I)x = m$ với một $m \in \mathbb{Z}^2$ nào đó. Các trị riêng $\lambda^k$ và $\lambda^{-k}$ của $A^k$ khác $1$, nên $A^k - I$ là một ma trận nguyên khả nghịch, và $x = (A^k - I)^{-1} m$ có tọa độ hữu tỉ theo quy tắc Cramer.

Theo @lem:sst-lattice-count với $B = A^k - I$, số điểm bất động của $f_A^k$ là $|\det(A^k - I)| = |(\lambda^k - 1)(\lambda^{-k} - 1)| = \lambda^k + \lambda^{-k} - 2$. Vết $t_k = \lambda^k + \lambda^{-k}$ của $A^k$ thỏa $t_0 = 2$, $t_1 = 3$ và $t_{k+1} = 3t_k - t_{k-1}$, vì $\lambda$ và $\lambda^{-1}$ là các nghiệm của $z^2 = 3z - 1$. Điều này cho $t_k = 3, 7, 18, 47, 123$. Đạo hàm của $f_A^k$ là $A^k$, và nó là hyperbolic.
:::

Với $k = 1$, điểm bất động duy nhất là $0$, và với $k = 2$, bốn điểm có chu kỳ nguyên tố $2$ tạo thành hai quỹ đạo (@exr:sst-cat-period-two). Số đếm tăng như $\lambda^k$, nên $f_A$ có số điểm tuần hoàn chu kỳ lớn tăng theo hàm mũ, trái với các ánh xạ của @thm:sst-interval.

Lưới $G_N$ là một hình ảnh hữu hạn của mặt xuyến. Một ảnh số $N \times N$ điểm ảnh, khi được dịch chuyển bởi $f_A$, bị xáo trộn, và nó trở lại sau chu kỳ của $f_A$ trên $G_N$, tức là $k$ nhỏ nhất với $A^k \equiv I$ modulo $N$. Ma trận $A$ là bình phương của $M = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, có các lũy thừa là
$$ M^k = \begin{pmatrix} F_{k+1} & F_k \\ F_k & F_{k-1} \end{pmatrix} $$
với các số Fibonacci $F_0 = 0$, $F_1 = 1$, $F_{k+1} = F_k + F_{k-1}$. Vậy $M^k \equiv I$ modulo $N$ đúng khi $F_k \equiv 0$ và $F_{k+1} \equiv 1$, và cấp của $M$ modulo $N$ là chu kỳ $\pi(N)$ của các số Fibonacci modulo $N$, chu kỳ Pisano. Cấp của $A = M^2$ là $\pi(N)/2$ khi $\pi(N)$ chẵn, và là $\pi(N)$ trong trường hợp ngược lại. @alg:sst-cat-period theo dõi các quỹ đạo trên lưới, và @fig:sst-cat-periods vẽ kết quả.

::: algorithm alg:sst-cat-period (Chu kỳ của ánh xạ con mèo trên một lưới)
1. đầu vào: $N \ge 1$
2. với mỗi điểm $(i, j)$ của $\{0, \ldots, N - 1\}^2$ chưa được thấy: theo dõi quỹ đạo của nó qua $(i, j) \mapsto (2i + j, \, i + j) \bmod N$ cho đến khi nó trở lại, đánh dấu các điểm của nó là đã thấy, và ghi lại độ dài $k$ của nó
3. trả về bội chung nhỏ nhất của các độ dài đã ghi, và số quỹ đạo của mỗi độ dài
:::

```go file=examples/N10/torus/torus.go region=period
seen := make([]bool, n*n)
lengths := map[int]int{}
period := 1
for s := 0; s < n*n; s++ {
    if seen[s] {
        continue
    }
    i, j, k := s/n, s%n, 0
    for {
        seen[i*n+j] = true
        i, j = Cat(i, j, n)
        k++
        if i*n+j == s {
            break
        }
    }
    lengths[k]++
    period = period / gcd(period, k) * k
}
```

Gói `torus` cũng tính cấp của $A$ modulo $N$ và chu kỳ Pisano, và các bài kiểm thử của nó kiểm tra rằng ba giá trị trùng nhau với $3 \le N \le 120$. Trên lưới $5 \times 5$ điểm, điểm bất động $0$ là một quỹ đạo, và $24$ điểm còn lại tạo thành hai quỹ đạo độ dài $2$ và hai quỹ đạo độ dài $10$, nên chu kỳ là $10$. Một bức ảnh $101 \times 101$ điểm ảnh trở lại sau $25$ bước, còn một bức ảnh $100 \times 100$ điểm ảnh chỉ trở lại sau $150$ bước.

::: figure fig:sst-cat-periods {fig=n10-sst-cat-periods width=0.7}
Chu kỳ của ánh xạ con mèo trên lưới $N \times N$ điểm, tính bằng @alg:sst-cat-period, với $N = 2, \ldots, 120$, cùng đường thẳng $3N$ (nét đứt). Chu kỳ không bao giờ vượt quá $3N$, và nó bằng $3N$ chỉ tại $N = 10$ và $N = 50$. Nó có thể nhỏ hơn nhiều: $25$ với $N = 101$ và $12$ với $N = 144$.
:::

## Các đường ổn định và không ổn định trù mật

Đường thẳng qua $0$ theo hướng $e_u$ được $A$ ánh xạ lên chính nó, và $A$ kéo giãn nó theo hệ số $\lambda$. Ảnh của nó trong mặt xuyến gồm các điểm có quỹ đạo lùi dưới $f_A$ dần tới $0$, nên nó nằm trong tập không ổn định của điểm bất động $0$. Tương tự, ảnh của đường thẳng theo hướng $e_s$ nằm trong tập ổn định. Các đường này có hệ số góc vô tỉ, và chúng quấn quanh mặt xuyến mà không khép lại (@fig:sst-cat-lines).

::: proposition prop:sst-cat-dense-lines (Các đường là trù mật)
Ảnh trong $T^2$ của các đường $\{ t e_u : t \ge 0 \}$ và $\{ t e_s : t \ge 0 \}$ trù mật trong $T^2$.
:::

::: proof
Xét đường không ổn định, có hệ số góc $s = (\sqrt5 - 1)/2$, là số vô tỉ. Cho $(a, b) \in [0, 1)^2$ và $\varepsilon > 0$. Với mỗi số nguyên $n \ge 0$, đường này chứa điểm $(a + n)e_u = (a + n, \, (a + n)s)$, mà trong $T^2$ là $(a, \, as + ns)$. Các số $ns$ modulo $1$ tạo thành quỹ đạo của $0$ dưới phép quay $R_s$, quỹ đạo này trù mật trong đường tròn theo @thm:orb-irrational-rotation. Vậy có một $n$ với $as + ns$ cách $b$ không quá $\varepsilon$ modulo $1$, và khi đó đường này đi qua trong phạm vi $\varepsilon$ của $(a, b)$. Đường ổn định có hệ số góc $-1/s = -(1 + s)$, cũng là số vô tỉ, và cùng chứng minh đó áp dụng được.
:::

::: figure fig:sst-cat-lines {fig=n10-sst-cat-lines panels=2 width=1.0}
Đường không ổn định $t e_u$ (màu nhấn) và đường ổn định $t e_s$ (nét đứt) của ánh xạ con mèo qua $0$, quấn trên mặt xuyến. (a) Với $0 \le t \le 3$, một vài mảnh; một số điểm của hình vuông cách mảnh không ổn định xa hơn $0.2$. (b) Với $0 \le t \le 30$, mọi điểm của một lưới $20 \times 20$ trên hình vuông cách mảnh không ổn định không quá $0.03$. Đường ổn định được vẽ với $0 \le t \le 1.2$ trong (a) và $0 \le t \le 6$ trong (b).
:::

Tập ổn định và tập không ổn định của $0$ cắt nhau tại một tập điểm trù mật (@exr:sst-homoclinic-dense). Mỗi giao điểm khác $0$ là một điểm đồng luân của $0$ theo nghĩa của Chương 3, và các giao điểm là hoành, vì $e_u$ và $e_s$ không song song.

## Ổn định cấu trúc

Chứng minh định lý Hartman-Grobman trong Chương 2 so sánh một ánh xạ tuyến tính hyperbolic $A$ của $\mathbb{R}^n$ với một nhiễu $A + F$, trong đó $F$ bị chặn và có hằng số Lipschitz nhỏ. Một ánh xạ của mặt xuyến gần $f_A$ có một phép nâng đúng dạng này, với $F$ tuần hoàn. Cùng ánh xạ co đó dựng nên phép liên hợp, và phép liên hợp cũng tuần hoàn.

::: theorem thm:sst-cat-map (Ánh xạ con mèo là ổn định cấu trúc)
Mọi tự đẳng cấu hyperbolic của xuyến $f_A$ đều ổn định cấu trúc. Chính xác hơn, có một $\varepsilon > 0$ sao cho mọi vi phôi $C^1$ $g$ của $T^2$ với $d_1(f_A, g) < \varepsilon$ đều liên hợp với $f_A$ qua một phép đồng phôi $h$ của $T^2$ với $h \circ g = f_A \circ h$. Phép liên hợp $h$ có một phép nâng dạng $I + u$ với $u$ bị chặn và tuần hoàn.
:::

::: proof
Dùng chuẩn thích nghi của @thm:hgr-adapted-norm cho $A$, và cho $\delta_0$ là hằng số của @lem:hgr-unique. Vì mọi chuẩn trên $\mathbb{R}^2$ đều tương đương, có một $\varepsilon > 0$ sao cho mọi ánh xạ $\Phi$ với $\sup \lVert D\Phi \rVert < \varepsilon$ theo chuẩn Euclid có hằng số Lipschitz không quá $\delta_0$ theo chuẩn thích nghi. Cho $g$ là một vi phôi với $d_1(f_A, g) < \varepsilon$. Nó có một phép nâng $G = A + \Phi$ với $\Phi$ tuần hoàn, tức là $\Phi(x + m) = \Phi(x)$ với $m \in \mathbb{Z}^2$. Vậy $\Phi$ bị chặn, và hằng số Lipschitz của nó không quá $\delta_0$.

Cho $P \subseteq C_b$ là tập các ánh xạ tuần hoàn trong $C_b$, một không gian con đóng. Áp dụng @lem:hgr-unique cho $f = G$ và $g = A$, với các nhiễu $\Phi$ và $0$. Toán tử $T$ của nó trong @eq:hgr-operator ánh xạ $P$ vào $P$. Thật vậy, nếu $u \in P$ thì $\Phi(x) - 0$ tuần hoàn, và từ $G(x + m) = G(x) + Am$ ta được $G^{-1}(y + m) = G^{-1}(y) + A^{-1}m$ với $A^{-1}m \in \mathbb{Z}^2$. Vậy $u \circ G$, $u \circ G^{-1}$ và $\Phi \circ G^{-1}$ tuần hoàn. Điểm bất động của ánh xạ co $T$ là giới hạn của các lần lặp $T^k(0) \in P$, nên nó nằm trong $P$. Vậy $H = I + u$ với $u$ tuần hoàn thỏa $H \circ G = A \circ H$. Vì $H(x + m) = H(x) + m$, nó cảm sinh một ánh xạ liên tục $h$ của $T^2$ với $h \circ g = f_A \circ h$.

Theo cách tương tự, @lem:hgr-unique với $f = A$ và $g = G$ cho $K = I + v$, $v$ tuần hoàn, với $K \circ A = G \circ K$. Hợp thành $H \circ K = I + v + u \circ K$ là $I$ cộng một ánh xạ bị chặn, và $H \circ K \circ A = H \circ G \circ K = A \circ H \circ K$. Ánh xạ đồng nhất cũng thỏa phương trình này, nên theo tính duy nhất trong @lem:hgr-unique, với cả hai nhiễu bằng $0$, $H \circ K = I$. Tương tự $K \circ H \circ G = K \circ A \circ H = G \circ K \circ H$, và tính duy nhất với cả hai nhiễu bằng $\Phi$ cho $K \circ H = I$. Vậy $h$ là một phép đồng phôi của $T^2$ với nghịch đảo cảm sinh bởi $K$.
:::

Phép liên hợp gần ánh xạ đồng nhất: $\lVert u \rVert_\infty \le \lVert T(0) \rVert_\infty / (1 - \kappa)$, trong đó $\kappa < 1$ là hằng số co, và $T(0)$ chỉ được dựng từ $\Phi$, nên $u \to 0$ khi $g \to f_A$. Chứng minh không dùng gì về ánh xạ con mèo ngoài tính hyperbolic của $A$ và các phần tử nguyên của $A$ và $A^{-1}$.

Một phép liên hợp gần ánh xạ đồng nhất là duy nhất, vì một lý do đáng được tách riêng. Các điểm khác nhau của mặt xuyến bị ánh xạ con mèo kéo xa nhau, theo thời gian tiến hoặc lùi.

::: definition def:sst-expansive (Ánh xạ giãn cách)
Một phép đồng phôi $f$ của một không gian mêtric compact $X$ là một **ánh xạ giãn cách** nếu có một $c > 0$ sao cho với hai điểm bất kỳ $x \ne y$ của $X$ có một $n \in \mathbb{Z}$ với $d(f^n(x), f^n(y)) > c$. Số $c$ là một hằng số giãn cách của $f$.
:::

::: proposition prop:sst-expansive (Ánh xạ con mèo là giãn cách)
Với khoảng cách $d(x, y) = \min_{m \in \mathbb{Z}^2} |\tilde x - \tilde y - m|$ trên $T^2$, trong đó $\tilde x$ và $\tilde y$ là các phép nâng bất kỳ và $|\cdot|$ là chuẩn Euclid, ánh xạ con mèo là giãn cách với hằng số $c = \frac14$.
:::

::: proof
Giả sử $d(f_A^n(x), f_A^n(y)) \le \frac14$ với mọi $n \in \mathbb{Z}$. Với mỗi $n$ có một vectơ $v_n \in \mathbb{R}^2$ với $|v_n| \le \frac14$ biểu diễn $f_A^n(x) - f_A^n(y)$. Vì $Av_n$ biểu diễn $f_A^{n+1}(x) - f_A^{n+1}(y)$, vectơ $Av_n - v_{n+1}$ nằm trong $\mathbb{Z}^2$. Ma trận $A$ đối xứng, nên chuẩn Euclid của nó là $\lambda$, và $|Av_n - v_{n+1}| \le \frac{\lambda}{4} + \frac14 = 0.905 < 1$. Vectơ nguyên duy nhất có chuẩn nhỏ hơn $1$ là $0$, nên $v_{n+1} = Av_n$ với mọi $n$, và $v_n = A^n v_0$. Viết $v_0 = a e_u + b e_s$. Khi đó $A^n v_0 = a \lambda^n e_u + b \lambda^{-n} e_s$ bị chặn khi $n \to \infty$ chỉ nếu $a = 0$, và khi $n \to -\infty$ chỉ nếu $b = 0$. Vậy $v_0 = 0$ và $x = y$.
:::

Bây giờ cho $h_1$ và $h_2$ cùng thỏa $h_i \circ g = f_A \circ h_i$, với $d(h_1(z), h_2(z)) \le \frac14$ với mọi $z$. Với mỗi $z$ và mỗi $n \in \mathbb{Z}$, $f_A^n(h_i(z)) = h_i(g^n(z))$. Vậy các quỹ đạo của $h_1(z)$ và $h_2(z)$ luôn cách nhau không quá $\frac14$, và $h_1(z) = h_2(z)$ theo @prop:sst-expansive.

::: check chk:sst-cat-map
1. Tính $f_A(0.3, 0.9)$ và $f_A^{-1}(0.3, 0.9)$ với ánh xạ con mèo.
2. Tìm $\det(A^3 - I)$ từ $A^3$, và kiểm tra @eq:sst-cat-count với $k = 3$.
3. Ánh xạ của mặt xuyến cho bởi $\left(\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\right)$ có phải là một tự đẳng cấu hyperbolic của xuyến không? Những điểm nào của nó là tuần hoàn?
:::
