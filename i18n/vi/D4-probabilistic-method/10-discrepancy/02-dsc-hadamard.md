---
title: "Các cận dưới"
source: content/D4-probabilistic-method/10-discrepancy/02-dsc-hadamard.md
source_hash: "ef15afee"
translator: agent
reviewed_by: ""
---

@thm:dsc-random cho mọi hệ gồm $n$ tập trên $n$ điểm một phép tô màu có độ lệch không quá $\sqrt{2 n \ln(2n)}$. Để đánh giá cận này, ta cần những hệ có độ lệch lớn. Mục này đưa ra hai loại: các tập của một ma trận Hadamard, và các tập ngẫu nhiên. Cả hai đều có độ lệch cỡ $\sqrt{n}$.

## Ma trận Hadamard

::: definition def:dsc-hadamard (Ma trận Hadamard)
Cho $n \ge 1$. Ta gọi **ma trận Hadamard** cấp $n$ là một ma trận cỡ $n \times n$, ký hiệu là $H$, có các phần tử thuộc $\{-1, 1\}$ sao cho $H^{\mathsf T} H = n I$.
:::

::: lean def:dsc-hadamard
:::

Điều kiện này nói rằng hai cột khác nhau của $H$ trùng nhau ở đúng một nửa số phần tử. Ma trận $Q = H/\sqrt{n}$ có $Q^{\mathsf T} Q = I$, nên nó là một [[orthogonal-matrix|ma trận trực giao]] (@def:orthogonal-matrix). Theo @prop:orthogonal-matrix, ta cũng có $H H^{\mathsf T} = n I$, và
$$ \lVert H x \rVert^2 = n \lVert x \rVert^2 \quad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:dsc-hadamard-norm}
Theo ngôn ngữ của A1, ma trận [[symmetric-matrix|đối xứng]] $H^{\mathsf T} H = n I$ có một [[eigenvalue|trị riêng]] duy nhất $n$, và [[rayleigh-quotient|thương Rayleigh]] của nó (@def:rayleigh-quotient) bằng $n$ tại mọi $x \ne 0$. Nếu ta nhân một hàng của $H$ với $-1$, các tích $H^{\mathsf T} H$ không đổi. Vậy từ mỗi ma trận Hadamard ta được một ma trận Hadamard có cột đầu tiên toàn số một.

Các ma trận Sylvester là $H_1 = (1)$ và, với mỗi cấp $k$ là một lũy thừa của 2,
$$ H_{2k} = \begin{pmatrix} H_k & H_k \\ H_k & -H_k \end{pmatrix} . $$
Tích $H_{2k}^{\mathsf T} H_{2k}$ có các khối $2 H_k^{\mathsf T} H_k = 2k I$ trên đường chéo và $H_k^{\mathsf T} H_k - H_k^{\mathsf T} H_k = 0$ ở ngoài đường chéo. Vậy $H_{2k}$ là một ma trận Hadamard, và cột đầu tiên của nó toàn số một. Với $n \ge 2$, hai cột đầu tiên của một ma trận Hadamard trùng nhau ở đúng $n/2$ vị trí, nên $n$ chẵn. Với $n \ge 3$, đếm các hàng mà trên đó ba cột đầu tiên trùng nhau cho thấy 4 chia hết $n$. Giả thuyết Hadamard nói rằng với mỗi bội của 4 đều có một ma trận Hadamard, và nó vẫn còn mở.

::: theorem thm:dsc-hadamard-lower (Các tập Hadamard) {lean="none: a linear algebra argument with the Hadamard matrix; the proof is long"}
Cho $H$ là một ma trận Hadamard cấp $n$ có cột đầu tiên toàn số một, và đặt $S_i = \{j : H_{ij} = 1\}$ với $i = 1, \dots, n$. Khi đó hệ $\mathcal{S} = (S_1, \dots, S_n)$ trên $[n]$ có $\operatorname{disc}(\mathcal{S}) \ge \sqrt{n}/2$.
:::

::: proof
Với $n = 1$, hệ là một tập duy nhất $\{1\}$, có độ lệch $1 \ge 1/2$. Cho $n \ge 2$, để $n$ chẵn. Gọi $A$ là ma trận cỡ $n \times n$ gồm các số không và một, với $A_{ij} = 1$ đúng khi $j \in S_i$. Khi đó $A = (H + J)/2$, trong đó $J$ là ma trận toàn số một. Cho $x \in \{-1, 1\}^n$ là một phép tô màu, gọi $\mathbf{1}$ là vectơ toàn số một, và đặt $s = \sum_j x_j$. Khi đó $(A x)_i = \chi(S_i)$ và $J x = s \mathbf{1}$, nên
$$ 2 A x = H x + s \mathbf{1} . $$
Các tổng cột của $H$ tạo thành vectơ $H^{\mathsf T} \mathbf{1}$. Cột đầu tiên của $H$ là $\mathbf{1}$, nên nó có tổng $n$, và mỗi cột khác trực giao với nó. Vậy $H^{\mathsf T} \mathbf{1} = n e_1$, và $(H x) \cdot \mathbf{1} = x \cdot H^{\mathsf T} \mathbf{1} = n x_1$. Với @eq:dsc-hadamard-norm và $\lVert x \rVert^2 = n$,
$$ \lVert 2 A x \rVert^2 = \lVert H x \rVert^2 + 2 s \, (H x) \cdot \mathbf{1} + s^2 n = n^2 + n \bigl( (s + x_1)^2 - 1 \bigr) . $$ {#eq:dsc-hadamard-sum}
Số $s$ là tổng của $n$ số lẻ, và $n$ chẵn, nên $s$ chẵn và $s + x_1$ lẻ. Do đó $(s + x_1)^2 \ge 1$ và $\lVert 2 A x \rVert^2 \ge n^2$. Số lớn nhất trong $n$ bình phương $(2 (A x)_i)^2$ ít nhất bằng trung bình của chúng, mà trung bình này ít nhất bằng $n$. Vậy có một tập với $\lvert \chi(S_i) \rvert \ge \sqrt{n}/2$.
:::

Bước dùng tính chẵn lẻ cho $\sqrt{n}/2$. Không có nó, @eq:dsc-hadamard-sum cho ít nhất $n^2 - n$, và cận $\sqrt{n - 1}/2$, mà cận này ít nhất bằng $(\sqrt{n} - 1)/2$ (@exr:dsc-hadamard-weak).

::: example ex:dsc-sylvester-16 (Ma trận Sylvester cấp 16)
Với $H_{16}$, định lý cho $\operatorname{disc}(\mathcal{S}) \ge 2$. Một phép tìm kiếm qua mọi $2^{16}$ phép tô màu tìm được một phép tô màu có mọi tổng bằng $-2$ hoặc $2$, như @fig:dsc-hadamard cho thấy. Vậy độ lệch đúng bằng 2, và cận là chặt ở đây.
:::

::: figure fig:dsc-hadamard {fig=d4-dsc-hadamard width=1}
Ma trận Sylvester $H_{16}$, với một ô được tô đậm ở chỗ $H_{ij} = 1$. Tập đầu tiên có 16 điểm và 15 tập còn lại có 8 điểm. Các dấu phía trên các cột là phép tô màu tốt nhất đầu tiên trong một phép tìm kiếm qua mọi $2^{16}$ phép tô màu, và các số bên phải là các tổng trên các tập của nó. Mọi tổng đều bằng $-2$ hoặc $2$.
:::

## Các tập ngẫu nhiên

Phần lớn các hệ gồm $n$ tập cũng có độ lệch cỡ $\sqrt{n}$. Chứng minh cần một cận cho xác suất lớn nhất của một phân phối nhị thức.

::: lemma lem:dsc-central (Xác suất nhị thức lớn nhất) {lean="none: Mathlib has no upper bound of the central binomial coefficient by `2^n/√n`; the proof is long"}
Cho $n \ge 1$. Khi đó $\binom{n}{k} 2^{-n} < 1/\sqrt{n}$ với mọi $k$.
:::

::: proof
Với $n = 1$, giá trị lớn nhất là $1/2 < 1$. Cho $m \ge 1$ và $P_m = \binom{2m}{m} 4^{-m}$. Khi đó $P_m = \prod_{k=1}^{m} (2k - 1)/(2k)$. Vì $(2k - 1)(2k + 1) < (2k)^2$, mỗi thừa số thỏa $(2k - 1)^2/(2k)^2 < (2k - 1)/(2k + 1)$. Tích của các cận này rút gọn dần, nên
$$ P_m^2 < \prod_{k=1}^{m} \frac{2k - 1}{2k + 1} = \frac{1}{2m + 1} . $$
Với $n = 2m$, số lớn nhất trong các số $\binom{n}{k} 2^{-n}$ là $P_m < 1/\sqrt{n + 1}$. Với $n = 2m + 1$, nó là $\binom{2m+1}{m} 2^{-2m-1} = P_m (2m + 1)/(2m + 2)$. Số này nhỏ hơn $\sqrt{2m + 1}/(2m + 2) < 1/\sqrt{2m + 1}$.
:::

::: proposition prop:dsc-random-lower (Các tập ngẫu nhiên) {lean="none: rests on lem:dsc-central and a union bound over colorings"}
Cho $n \ge 64$, và cho $S_1, \dots, S_n$ là các tập con ngẫu nhiên đều, độc lập của $[n]$. Khi đó
$$ \mathbb{P} \left( \operatorname{disc}(\mathcal{S}) \le \frac{\sqrt{n}}{8} \right) \le \left( \frac{3}{4} \right)^n . $$
:::

::: proof
Cố định một phép tô màu $\chi$, và gọi $P$ và $N$ là các tập điểm có màu $+1$ và $-1$. Cho $S$ là một tập con ngẫu nhiên đều của $[n]$, sao cho mỗi điểm nằm trong $S$ với xác suất $1/2$, một cách độc lập. Khi đó
$$ \chi(S) = \lvert S \cap P \rvert + \bigl( \lvert N \rvert - \lvert S \cap N \rvert \bigr) - \lvert N \rvert . $$
Hai số hạng đầu đếm các điểm của $P$ nằm trong $S$ và các điểm của $N$ nằm ngoài $S$. Mỗi điểm trong $n$ điểm được đếm với xác suất $1/2$, một cách độc lập. Vậy $\chi(S) + \lvert N \rvert$ có phân phối nhị thức với các tham số $n$ và $1/2$. Theo @lem:dsc-central, mỗi giá trị của $\chi(S)$ có xác suất nhỏ hơn $1/\sqrt{n}$. Đặt $t = \sqrt{n}/8$. Khoảng $[-t, t]$ chứa không quá $2t + 1$ số nguyên, nên
$$ \mathbb{P}(\lvert \chi(S) \rvert \le t) < \frac{2t + 1}{\sqrt{n}} = \frac{1}{4} + \frac{1}{\sqrt{n}} \le \frac{3}{8} , $$
với $\sqrt{n} \ge 8$ ở bước cuối. Các tập độc lập, nên xác suất để cả $n$ tập đều có $\lvert \chi(S_i) \rvert \le t$ nhỏ hơn $(3/8)^n$. Biến cố $\operatorname{disc}(\mathcal{S}) \le t$ nói rằng có một phép tô màu có tính chất này. Theo cận hợp trên $2^n$ phép tô màu, xác suất của nó nhỏ hơn $2^n (3/8)^n = (3/4)^n$.
:::

Cận trên $\sqrt{2 n \ln(2n)}$ của @thm:dsc-random và các cận dưới này chênh nhau một thừa số cỡ $\sqrt{\ln n}$. @sec:dsc-spencer loại bỏ thừa số này.

::: check chk:dsc-hadamard
1. Viết ra bốn tập của ma trận Sylvester $H_4$, và kiểm tra rằng tập đầu tiên có 4 điểm còn các tập khác có 2 điểm.
2. Chứng minh của @thm:dsc-hadamard-lower dùng điều kiện cột đầu tiên của $H$ toàn số một ở đâu?
3. Với $n = 100$, hãy tính cận $(3/4)^n$ của @prop:dsc-random-lower. Nó nói gì về một hệ ngẫu nhiên?
:::
