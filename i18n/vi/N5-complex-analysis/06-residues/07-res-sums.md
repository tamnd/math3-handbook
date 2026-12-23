---
title: Tổng của chuỗi
source: content/N5-complex-analysis/06-residues/07-res-sums.md
source_hash: "f9b0d498"
translator: agent
reviewed_by: ""
---

Theo @ex:res-cot, hàm $\pi \cot \pi z$ có một cực điểm đơn với thặng dư $1$ tại mỗi số nguyên. Nếu $f$ chỉnh hình tại số nguyên $n$, tích $\pi \cot(\pi z) f(z)$ có thặng dư $f(n)$ tại đó, theo @prop:res-simple-pole. Vậy một tổng $\sum f(n)$ là một tổng các thặng dư. Nếu các tích phân trên các đường cong đóng lớn dần tới $0$, các thặng dư tại các số nguyên và tại các cực điểm của $f$ cộng lại bằng $0$.

## Các hình vuông

Cho $C_N$ là biên của hình vuông với các đỉnh $(N + \frac12)(\pm 1 \pm i)$, chạy ngược chiều kim đồng hồ, với $N = 1, 2, \dots$. Các cạnh của nó đi qua điểm chính giữa hai số nguyên, và nó tránh xa mọi cực điểm của $\pi \cot \pi z$, như @fig:res-squares cho thấy.

::: figure fig:res-squares {fig=n5-res-squares width=0.55}
Các hình vuông $C_1$, $C_2$ và $C_3$ với các đỉnh $(N + \frac12)(\pm 1 \pm i)$, các cực điểm của $\pi \cot \pi z$ tại các số nguyên, và các cực điểm $\pm i$ của $\frac{1}{z^2 + 1}$. Trên mọi hình vuông $|\cot \pi z| \le \coth \frac{\pi}{2} \approx 1.090$.
:::

::: lemma lem:res-cot-bound (Hàm côtang trên các hình vuông)
Với mỗi $N \ge 1$ và $z \in C_N^*$, $|\cot \pi z| \le \coth \frac{\pi}{2} < 2$.
:::

::: proof
Trên các cạnh thẳng đứng $z = \pm (N + \frac12) + iy$. Hàm côtang có chu kỳ $\pi$ và $\cot(w + \frac{\pi}{2}) = -\tan w$, nên $\cot \pi z = -\tan(i\pi y) = -i \tanh \pi y$, có môđun nhỏ hơn $1$. Trên các cạnh nằm ngang $z = x + iy$ với $|y| = N + \frac12 \ge \frac12$. Với $q = e^{2\pi i z}$ ta có $\cot \pi z = i \frac{q + 1}{q - 1}$ và $|q| = e^{-2\pi y}$. Với $y \ge \frac12$, $|q| \le e^{-\pi}$ và $|\cot \pi z| \le \frac{1 + e^{-\pi}}{1 - e^{-\pi}} = \coth \frac{\pi}{2}$. Với $y \le -\frac12$, cùng cận đó suy ra khi thay $q$ bằng $1/q$.
:::

::: lean lem:res-cot-bound
:::

## Tổng của hàm hữu tỉ

::: theorem thm:res-series-sum (Tính tổng bằng thặng dư) {lean="none: dựa trên thm:res-residue-theorem"}
Cho $f = P/Q$ là một hàm hữu tỉ với $\deg Q \ge \deg P + 2$, và cho $a_1, \dots, a_k$ là các cực điểm của nó. Khi đó
$$ \sum_{n \in \mathbb{Z}, \, n \ne a_j} f(n) = -\sum_{j=1}^{k} \operatorname{Res}\big( \pi \cot(\pi z) f(z), a_j \big) , $$ {#eq:res-series-sum}
trong đó tổng ở vế trái chạy trên các số nguyên không phải là cực điểm của $f$, và hội tụ tuyệt đối.
:::

::: proof
Với $|z|$ lớn, $|f(z)| \le K/|z|^2$, nên tổng hội tụ tuyệt đối khi so sánh với $\sum 1/n^2$. Đặt $g(z) = \pi \cot(\pi z) f(z)$. Các cực điểm của nó là các số nguyên và các $a_j$. Lấy $N$ đủ lớn để mọi $|a_j| < N$. Đường cong $C_N$ có chỉ số $1$ quanh các số nguyên $n$ với $|n| \le N$ và quanh mỗi $a_j$. Theo @thm:res-residue-theorem,
$$ \oint_{C_N} g(z) \, dz = 2\pi i \Big( \sum_{|n| \le N, \, n \ne a_j} f(n) + \sum_{j=1}^{k} \operatorname{Res}(g, a_j) \Big) . $$
Trên $C_N$, $|z| \ge N + \frac12$, nên $|g| \le 2\pi K/N^2$ theo @lem:res-cot-bound. Độ dài của $C_N$ là $4(2N + 1)$, và tích phân không vượt quá $\frac{8\pi K (2N + 1)}{N^2} \to 0$. Cho $N \to \infty$.
:::

::: example ex:res-sum-squares-plus (Tổng của $1/(n^2 + b^2)$)
Cho $b > 0$ và $f(z) = \frac{1}{z^2 + b^2}$, với các cực điểm $\pm ib$. Theo @eq:res-simple-pole và $\cot(iw) = -i \coth w$,
$$ \operatorname{Res}(g, ib) = \frac{\pi \cot(i\pi b)}{2ib} = -\frac{\pi \coth \pi b}{2b} , $$
và thặng dư tại $-ib$ cũng vậy. Vậy
$$ \sum_{n \in \mathbb{Z}} \frac{1}{n^2 + b^2} = \frac{\pi}{b} \coth \pi b . $$ {#eq:res-sum-b}
Với $b = 1$ giá trị là $\pi \coth \pi \approx 3.1533$.
:::

::: proposition prop:res-basel (Tổng nghịch đảo các bình phương)
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Áp dụng @thm:res-series-sum cho $f(z) = \frac{1}{z^2}$, có cực điểm duy nhất là $0$. Theo @sec:res-residues, thặng dư của $\frac{\pi \cot \pi z}{z^2}$ tại $0$ là $-\frac{\pi^2}{3}$, từ @eq:res-cot-series. Vậy $\sum_{n \ne 0} \frac{1}{n^2} = \frac{\pi^2}{3}$, và các số hạng với $n$ và $-n$ bằng nhau.
:::

::: lean prop:res-basel
:::

@fig:res-basel cho thấy chuỗi hội tụ chậm như thế nào. Sai số sau $N$ số hạng là $\sum_{n > N} \frac{1}{n^2}$, nằm giữa $\frac{1}{N + 1}$ và $\frac{1}{N}$ theo tiêu chuẩn tích phân của N1. Phép tính thặng dư cho ngay giới hạn.

::: figure fig:res-basel {fig=n5-res-basel width=0.6}
Các tổng riêng $s_N = \sum_{n=1}^{N} \frac{1}{n^2}$ với $N = 1, \dots, 30$, và giới hạn $\frac{\pi^2}{6} \approx 1.6449$. Sai số $\frac{\pi^2}{6} - s_N$ vào khoảng $\frac1N$: nó bằng $0.0952$ với $N = 10$ và $0.0328$ với $N = 30$.
:::

Cùng phương pháp đó tính tổng các chuỗi có một cực điểm kép tại một điểm không phải số nguyên.

::: example ex:res-shifted-squares (Tổng của $1/(n + a)^2$)
Cho $a$ là một số thực không nguyên, và đặt $f(z) = \frac{1}{(z + a)^2}$, có một cực điểm kép tại $-a$. Theo @eq:res-higher-pole, thặng dư của $\frac{\pi \cot \pi z}{(z + a)^2}$ tại $-a$ là đạo hàm của $\pi \cot \pi z$ tại $-a$, bằng $-\frac{\pi^2}{\sin^2 \pi a}$. Vậy @thm:res-series-sum cho
$$ \sum_{n \in \mathbb{Z}} \frac{1}{(n + a)^2} = \frac{\pi^2}{\sin^2 \pi a} . $$ {#eq:res-shifted-squares}
Với $a = \frac12$, vế trái là $4 \sum_{n \in \mathbb{Z}} \frac{1}{(2n + 1)^2} = 8 \sum_{n \ge 0} \frac{1}{(2n + 1)^2}$, và vế phải là $\pi^2$. Vậy nghịch đảo bình phương các số lẻ cộng lại bằng $\frac{\pi^2}{8}$, phù hợp với @prop:res-basel: các số hạng chẵn chiếm $\frac14$ toàn bộ tổng, và $\frac34 \cdot \frac{\pi^2}{6} = \frac{\pi^2}{8}$.
:::

Các tổng đan dấu dùng $\frac{\pi}{\sin \pi z}$ thay cho $\pi \cot \pi z$. Theo @ex:res-cot, hàm này có thặng dư $(-1)^n$ tại số nguyên $n$, và nó bị chặn trên các hình vuông $C_N$ theo cùng cách. Vậy $\sum (-1)^n f(n)$ bằng trừ tổng các thặng dư của $\frac{\pi f(z)}{\sin \pi z}$ tại các cực điểm của $f$. Chi tiết nằm trong @exr:res-mitrinovic.

Cùng chứng minh đó với hàm $\frac{\pi}{\sin \pi z}$, có thặng dư $(-1)^n$ tại $n$, cho các tổng đan dấu (@exr:res-mitrinovic). Hệ số của $z^3$ trong @eq:res-cot-series cho $\sum 1/n^4 = \pi^4/90$ (@exr:res-zeta-four). Chương 12 quay lại các giá trị này như là các giá trị của hàm zeta.

::: check chk:res-sums
1. Tính $\operatorname{Res}\big( \frac{\pi \cot \pi z}{z^2 + 4}, 2i \big)$.
2. Tại sao tổng trong @prop:res-basel bỏ đi $n = 0$?
3. Hệ số nào của @eq:res-cot-series cho $\sum_{n=1}^\infty \frac{1}{n^4}$?
:::
