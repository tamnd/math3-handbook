---
title: "Lời giải"
source: content/N8-fourier-analysis/09-finite-abelian-groups/solutions.md
source_hash: "1f847003"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fagr-examples
1. Các tổng không có thừa số là $\sqrt4 \, X_k$, tức là $10, -2 + 2i, -2, -2 - 2i$. Các trung bình là $\frac52, \frac{-1 + i}{2}, -\frac12, \frac{-1 - i}{2}$.
2. Chúng có môđun $1$, và chúng biến một tổng thành một tích.
3. $1024^2 = 1048576$.
:::

::: answer chk:fagr-characters
1. $\chi(x)\chi(-x) = \chi(0) = 1$, nên $\chi(-x) = \chi(x)^{-1}$. Với một số phức có môđun $1$, nghịch đảo là liên hợp.
2. Chín, theo @prop:fagr-product. Mỗi giá trị là tích của hai căn bậc ba của đơn vị, nên nó là một căn bậc ba của đơn vị.
3. $\overline{\chi_2}\chi_5 = \chi_3$ không tầm thường, nên trung bình là $0$.
:::

::: answer chk:fagr-fourier
1. Chúng là các mở rộng của đặc trưng tầm thường của $H$, nên có $\frac{24}{4} = 6$ đặc trưng.
2. $\hat\chi(\psi) = \langle \psi, \chi \rangle$ bằng $1$ với $\psi = \chi$ và bằng $0$ với mọi $\psi$ khác.
3. Ta cần $\hat f \hat g = \hat f$ với mọi $f$, nên $\hat g = 1$ ở mọi nơi, và $g = |G| \, \delta_0$.
:::

::: answer chk:fagr-dirichlet
1. $\varphi(12) = 4$.
2. Với $n \equiv 4 \pmod 5$.
3. Khi đó $\chi(a) = 0$ với mỗi $\chi$, nên vế trái bằng $0$, mặc dù $n \equiv a$.
:::

::: answer chk:fagr-uses
1. Ở đây $c(1) = 1$ và $c(0) = c(2) = 0$, nên $\lambda_k = e^{-2\pi i k/3}$: các số $1$, $e^{-2\pi i/3}$ và $e^{2\pi i/3}$.
2. $2^n \delta_0$, theo quy tắc tổng @eq:fagr-sum-rule.
3. $k = 1$ và $k = N - 1$, nơi $\cos^2 \frac{\pi k}{N}$ gần $1$ nhất.
:::

::: answer chk:fagr-fft
1. $\frac{16}{2} \cdot 4 = 32$.
2. $3$ là $011$ trong hệ nhị phân, và $110$ là $6$. Vậy $a_3$ đứng ở vị trí $6$.
3. Nếu không, $q$ không có nghịch đảo modulo $p$. Khi đó các cặp $(u, v)$ khác nhau cho cùng một $j = qu + pv$, và một số $j$ không xuất hiện.
:::

::: answer chk:fagr-multiplication
1. Tích có $201$ hệ số, nên $N = 256$.
2. Hệ số $-1$ của $x^2$ được cộng vào hệ số tự do, nên kết quả là $(0, 0)$.
3. Các hệ số tính được có sai số nhỏ, còn các chữ số và số nhớ chỉ được định nghĩa cho các số nguyên.
:::

## Lời giải

::: solution exr:fagr-z4
$\chi_k(j) = i^{jk}$, nên với $j = 0, 1, 2, 3$ các hàng là $\chi_0 = (1, 1, 1, 1)$, $\chi_1 = (1, i, -1, -i)$, $\chi_2 = (1, -1, 1, -1)$ và $\chi_3 = (1, -i, -1, i)$. Khi đó $4 \langle \chi_1, \chi_3 \rangle = 1 \cdot 1 + (-i)(-i) + (-1)(-1) + i \cdot i = 1 - 1 + 1 - 1 = 0$.
:::

::: solution exr:fagr-indicator
Chỉ $j = 0$ đóng góp, nên $\hat f(k) = \frac1N$ với mỗi $k$. Trung bình của $|f|^2$ là $\frac1N$, và $\sum_k |\hat f(k)|^2 = N \cdot \frac{1}{N^2} = \frac1N$.
:::

::: solution exr:fagr-count-64
$\frac{64}{2} \log_2 64 = 32 \cdot 6 = 192$. Tổng trực tiếp cần $64^2 = 4096$, nhiều gấp khoảng $21$ lần.
:::

::: solution exr:fagr-bits
Theo @eq:fagr-walsh-character, chúng là tám hàm $(-1)^{a_1 x_1 + a_2 x_2 + a_3 x_3}$ với $a \in (\mathbb{Z}/2\mathbb{Z})^3$. Giá trị tại $(1, 1, 0)$ là $1$ khi $a_1 = a_2$, và tại $(0, 1, 1)$ khi $a_2 = a_3$. Vậy có hai đặc trưng, với $a = (0, 0, 0)$ và $a = (1, 1, 1)$. Điều này phù hợp với @thm:fagr-dual-size: hai phần tử đó sinh ra một nhóm con có $4$ phần tử, và $\frac84 = 2$.
:::

::: solution exr:fagr-mod-eight
Các phần tử khả nghịch là $1, 3, 5, 7$, và $9$, $25$ và $49$ bằng $1$ modulo $8$. Vậy $\chi(n)^2 = 1$ và mọi giá trị là $1$ hoặc $-1$. Vì $7 \equiv 3 \cdot 5$, một đặc trưng được xác định bởi $\chi(3)$ và $\chi(5)$. Có $\varphi(8) = 4$ đặc trưng, nên cả bốn lựa chọn đều xuất hiện. Các giá trị tại $1, 3, 5, 7$ là
$$ \chi_0 = (1, 1, 1, 1) , \quad \chi_1 = (1, 1, -1, -1) , \quad \chi_2 = (1, -1, 1, -1) , \quad \chi_3 = (1, -1, -1, 1) , $$
và mọi đặc trưng bằng $0$ tại các $n$ chẵn. Theo @eq:fagr-progression với $a = 3$, hàm chỉ thị của lớp $3$ là $\frac14 (\chi_0 + \chi_1 - \chi_2 - \chi_3)$.
:::

::: solution exr:fagr-circulant-row
Ma trận đối xứng, nên hàng đầu cũng là cột đầu, và $c = (2, -1, 0, -1)$. Theo @eq:fagr-eigenvalue, $\lambda_k = 2 - e^{-2\pi i k/4} - e^{2\pi i k/4} = 2 - 2\cos \frac{\pi k}{2}$. Với $k = 0, 1, 2, 3$, đây là $0, 2, 4, 2$. Các vectơ $\frac12 (\chi_k(0), \chi_k(1), \chi_k(2), \chi_k(3))$ là một cơ sở trực chuẩn của $\mathbb{C}^4$.
:::

::: solution exr:fagr-walsh-square
Với $n = 0$, cả hai khẳng định đúng cho ma trận $(1)$. Giả sử chúng đúng cho $V = W_{n-1}$. Chuyển vị của một ma trận khối đổi chỗ hai khối ngoài đường chéo và chuyển vị mỗi khối. Ở đây hai khối này bằng nhau và mọi khối đều đối xứng, nên $W_n$ đối xứng. Tích của các khối là
$$ W_n^2 = \begin{pmatrix} V^2 + V^2 & V^2 - V^2 \\ V^2 - V^2 & V^2 + V^2 \end{pmatrix} = \begin{pmatrix} 2V^2 & 0 \\ 0 & 2V^2 \end{pmatrix} = 2 \cdot 2^{n-1} I = 2^n I . $$
:::

::: solution exr:fagr-six
Ở đây $j = 3u + 2v$. Với $u = 0$, các tổng bên trong là biến đổi của $(a_0, a_2, a_4) = (1, 3, 5)$, tức là $(9, -3 + \sqrt3 \, i, -3 - \sqrt3 \, i)$. Với $u = 1$, chúng là biến đổi của $(a_3, a_5, a_1) = (4, 6, 2)$, tức là $(12, -2\sqrt3 \, i, 2\sqrt3 \, i)$. Bây giờ $A_k$ là phần tử $k \bmod 3$ của danh sách thứ nhất cộng với $(-1)^k$ lần phần tử đó của danh sách thứ hai. Vậy
$$ A = \big( 21, \; -3 + 3\sqrt3 \, i, \; -3 + \sqrt3 \, i, \; -3, \; -3 - \sqrt3 \, i, \; -3 - 3\sqrt3 \, i \big) . $$
Phương pháp này đếm $6 \cdot (2 + 3) = 30$ phép nhân, và tổng trực tiếp đếm $36$.
:::

::: solution exr:fagr-cube-walk
1. Một bước có $\mu(0) = \frac12$ và $\mu(e) = \frac{1}{2n}$ với mỗi danh sách trong $n$ danh sách $e$ có đúng một số một. Theo @eq:fagr-eigenvalue, $\lambda_a = \frac12 + \frac{1}{2n} \sum_{i=1}^n (-1)^{a_i}$. Tổng này có $|a|$ số hạng $-1$ và $n - |a|$ số hạng $1$, nên $\lambda_a = \frac12 + \frac{n - 2|a|}{2n} = 1 - \frac{|a|}{n}$.
2. Với $n = 3$, có $1, 3, 3, 1$ danh sách có $|a| = 0, 1, 2, 3$. Vì $\hat p_0 = \frac18$ ở mọi nơi, công thức nghịch đảo tại $x = 0$ cho, với $t \ge 1$,
$$ p_t(0) = \frac18 \Big( 1 + 3 \Big( \frac23 \Big)^t + 3 \Big( \frac13 \Big)^t \Big) . $$
Với $t = 2$, đây là $\frac18 \big( 1 + \frac43 + \frac13 \big) = \frac13$. Các đường đi là: đứng yên hai lần, với xác suất $\frac14$, hoặc đổi một bit rồi đổi lại chính bit đó, với xác suất $\frac12 \cdot \frac16 = \frac{1}{12}$. Tổng là $\frac13$.
:::

::: hint exr:fagr-poisson
Thay @eq:fagr-inversion vào vế trái. Hạn chế của $\chi$ lên $H$ là một đặc trưng của $H$, nên trung bình của nó trên $H$ là $1$ hoặc $0$. Trong $\mathbb{Z}/N\mathbb{Z}$, cho $H$ là $n$ bội của $m$. Khi đó $\chi_k(mj) = e^{2\pi i jk/n}$, và số này bằng $1$ với mọi $j$ khi và chỉ khi $n$ chia hết $k$. Với $H = \{0\}$, công thức là công thức nghịch đảo tại $0$. Với $H = G$, nó là định nghĩa của $\hat f(\chi_0)$.
:::

::: hint exr:fagr-orthogonality-again
Các giá trị tạo thành một tập hữu hạn đóng với phép nhân. Nếu nó có $m$ phần tử, phép nhân với một giá trị hoán vị chúng, nên $z^m = 1$ với mỗi giá trị $z$, và $m$ giá trị là mọi căn bậc $m$ của đơn vị. Nếu $\chi(a) = z$, thì $x \mapsto x + a$ đưa các nghiệm của $\chi(x) = 1$ thành toàn bộ các nghiệm của $\chi(x) = z$.
:::

::: hint exr:fagr-inversion-again
Phép nhân với $\psi$ hoán vị $\hat G$, nên $S = \sum_\chi \chi(x)$ thỏa mãn $\psi(x) S = S$. Vế phải của @eq:fagr-inversion là $\sum_y f(y) \, \frac{1}{|G|} \sum_\chi \chi(x - y)$, và chỉ còn $y = x$. Ở đây bạn cần $|\hat G| = |G|$.
:::

::: hint exr:fagr-radix-three
Lấy $p = 3$ trong @eq:fagr-general-step, và cho $E_k, O_k, Q_k$ là các tổng bên trong với $s = 0, 1, 2$. Tại $k + lm$, các tổng bên trong vẫn như cũ và $\omega_N^{-s(k + lm)} = \omega_N^{-sk} \omega_3^{-sl}$. Số đếm thỏa mãn $M(3m) = 3M(m) + 2m$ với $M(1) = 0$.
:::

::: hint exr:fagr-double-dual-again
Ánh xạ $k \mapsto \chi_k$ chuyển các đặc trưng của $\hat G$ thành các đặc trưng của $\mathbb{Z}/N\mathbb{Z}$, tức là $k \mapsto e^{2\pi i jk/N} = \chi_k(j)$. Với tích, một đặc trưng của đối ngẫu của $G \times H$ là một hàm của cặp $(\chi, \psi)$ theo @prop:fagr-product. Dùng lại chính mệnh đề đó cho $\hat G \times \hat H$.
:::

::: hint exr:fagr-cooley-tukey
1. Các tổng bên trong là $r_1$ biến đổi độ dài $r_2$, với $r_1 r_2^2 = N r_2$ phép toán. Tổng bên ngoài có $r_1$ số hạng cho mỗi giá trị trong $N$ giá trị của $k$.
2. Dùng phần thứ nhất với $r_2 \cdots r_n$ thay cho $r_2$, và quy nạp theo $n$.
3. $\frac{r}{\log_2 r}$ là $2$, $1.893$ và $2$ với $r = 2, 3, 4$. Hàm $\frac{x}{\log x}$ giảm cho tới $x = e$ và tăng sau đó. Phần lợi nằm giữa $5$ và $6$ phần trăm.
:::

::: hint exr:fagr-dirichlet-four
1. Chuỗi là $1 - 3^{-s} + 5^{-s} - \cdots$, với các số hạng có giá trị tuyệt đối giảm về $0$. Với $s = 1$, lấy tích phân $\frac{1}{1 + x^2} = 1 - x^2 + \dots \pm x^{2n} + r_n(x)$ trên $[0, 1]$, với $|r_n(x)| \le x^{2n+2}$.
2. Khai triển tích hữu hạn trên $p \le P$ thành các chuỗi hình học, và dùng tính duy nhất của phân tích $n$ ra thừa số nguyên tố. Lôgarit của tích khác $\sum_p \chi(p) p^{-s}$ nhiều nhất $\sum_p p^{-2s}$, vì $|\log(1 - u) + u| \le u^2$ với $|u| \le \frac12$.
3. Dùng @eq:fagr-prime-sum với $a = 1$ và $a = 3$. Số hạng với $\chi_0$ dần tới vô cực.
:::

::: solution exr:fagr-compute
Các chương trình là `DFT` và `InPlace` trong `examples/N8/fft/fft.go`. Bảng cho thấy một lần chạy trong Go 1.26 trên một máy chủ ảo dùng chung có bộ xử lý 2.0 GHz. Các thời gian tính bằng mili giây, và chúng thay đổi từ lần chạy này sang lần chạy khác và từ máy này sang máy khác.

| $N$ | $N^2$ | $\frac N2 \log_2 N$ | trực tiếp | nhanh | hiệu lớn nhất |
| --- | --- | --- | --- | --- | --- |
| $2^4$ | $256$ | $32$ | $0.0036$ | $0.0004$ | $1.1 \cdot 10^{-15}$ |
| $2^6$ | $4096$ | $192$ | $0.021$ | $0.0018$ | $4 \cdot 10^{-15}$ |
| $2^8$ | $65536$ | $1024$ | $0.34$ | $0.0083$ | $2.2 \cdot 10^{-14}$ |
| $2^{10}$ | $1048576$ | $5120$ | $8.6$ | $0.046$ | $8 \cdot 10^{-14}$ |
| $2^{12}$ | $16777216$ | $24576$ | $485$ | $0.215$ | $3.6 \cdot 10^{-13}$ |
| $2^{14}$ | $268435456$ | $114688$ | $9800$ | $0.98$ | $1.9 \cdot 10^{-12}$ |
| $2^{16}$ | $4294967296$ | $524288$ | $220000$ | $5.8$ | $8.2 \cdot 10^{-12}$ |

Khi $N$ lớn gấp bốn, số đếm trực tiếp tăng theo thừa số $16$. Trong lần chạy này, thời gian trực tiếp tăng từ $16$ đến $56$ lần kể từ $2^6$ trở đi, nhiều hơn số đếm khi $N$ lớn. Lý do có lẽ là khi đó các lũy thừa $w_r$ được đọc từ những chỗ xa nhau trong bộ nhớ. Số đếm nhanh tăng $4 \cdot \frac{n + 2}{n}$ lần từ $N = 2^n$ tới $2^{n+2}$, và thời gian nhanh tăng từ $4$ đến $6$ lần. Một biến đổi và biến đổi ngược của nó theo phương pháp nhanh tại $N = 2^{16}$ trả lại dữ liệu vào với sai số $1.2 \cdot 10^{-15}$. Điều này gợi ý rằng các hiệu trong bảng chủ yếu đến từ tổng trực tiếp, vốn cộng $N$ số hạng đã làm tròn.
:::

::: solution exr:fagr-lean
Mathlib có phát biểu này dưới tên bổ đề `ZMod.dft_dft`.

```lean
import Mathlib

example (N : ℕ) [NeZero N] (Φ : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft Φ) = fun j ↦ (N : ℂ) • Φ (-j) :=
  ZMod.dft_dft Φ
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.

Tổng không có thừa số là $N$ lần biến đổi của ta trên $\mathbb{Z}/N\mathbb{Z}$. Hai biến đổi cho thừa số $N^2$, và $N^2 \cdot \frac1N = N$.
:::
