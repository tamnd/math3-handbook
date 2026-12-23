---
title: Điểm vô cùng
source: content/N5-complex-analysis/05-laurent/06-laur-infinity.md
source_hash: "8debc0d6"
translator: agent
reviewed_by: ""
---

Chương 1 đã thêm điểm $\infty$ vào mặt phẳng và tạo ra [[riemann-sphere|mặt cầu Riemann]] (@def:hol-riemann-sphere). Một lân cận của $\infty$ là phần bên ngoài của một đĩa lớn. Ánh xạ $w = 1/z$ gửi nó tới một đĩa thủng nhỏ quanh $0$, như @fig:laur-infinity cho thấy, và điều này cho phép ta phân loại hành vi của một hàm tại $\infty$.

::: figure fig:laur-infinity {fig=n5-laur-infinity width=0.9}
(a) Phần bên ngoài $|z| > 2$ của đĩa bán kính $2$, với các điểm $2.5$, $3i$ và $-4 - 2i$. (b) Ảnh $0 < |w| < 0.5$ của nó qua $w = 1/z$, với các ảnh $0.4$, $-i/3$ và $-0.2 + 0.1i$. Các điểm xa $0$ đi tới các điểm gần $0$, và đường tròn $|z| = 2$ đi tới đường tròn $|w| = 0.5$.
:::

## Điểm bất thường tại vô cùng

::: definition def:laur-infinity (Điểm bất thường tại vô cùng)
Cho $f$ chỉnh hình trên $\{ |z| > R \}$ với một $R \ge 0$ nào đó. Khi đó $f$ có một điểm bất thường cô lập tại $\infty$. Đặt $g(w) = f(1/w)$ với $0 < |w| < 1/R$. Điểm bất thường của $f$ tại $\infty$ là bỏ được, là một cực điểm cấp $m$ hay là cốt yếu khi điểm bất thường của $g$ tại $0$ là như vậy.
:::

::: lean def:laur-infinity
:::

Nếu $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ là chuỗi Laurent trên $|z| > R$, thì $g(w) = \sum_n c_n w^{-n}$, và phần chính của $g$ tại $0$ đến từ các số hạng với $n \ge 1$. Vậy vai trò của hai phần đổi chỗ cho nhau. Phần chính của $f$ tại $\infty$ là $\sum_{n \ge 1} c_n z^n$, phần có các lũy thừa dương. Điểm $\infty$ là bỏ được khi $c_n = 0$ với mọi $n \ge 1$, điều mà theo @thm:laur-riemann-removable xảy ra khi và chỉ khi $f$ bị chặn khi $|z|$ lớn. Khi đó $f(z) \to c_0$ khi $z \to \infty$, và ta đặt $f(\infty) = c_0$.

::: example ex:laur-at-infinity (Ba hàm tại $\infty$)
1. Hàm $\frac{z}{z - 1} = \frac{1}{1 - 1/z} = 1 + z^{-1} + z^{-2} + \cdots$ trên $|z| > 1$ có một điểm bất thường bỏ được tại $\infty$, với giá trị $1$.
2. Một đa thức bậc $m \ge 1$ có một cực điểm cấp $m$ tại $\infty$.
3. Hàm $e^z = \sum_n z^n/n!$ có một điểm bất thường cốt yếu tại $\infty$, vì phần chính của nó ở đó có vô hạn số hạng.
:::

## Hàm nguyên

Chuỗi Taylor $f(z) = \sum_{n \ge 0} a_n z^n$ của một hàm nguyên hội tụ trên toàn mặt phẳng (@thm:cif-analytic). Nó cũng là chuỗi Laurent trên $|z| > 0$. Vậy phần chính của $f$ tại $\infty$ là $\sum_{n \ge 1} a_n z^n$, và ba loại cho ngay định lý sau.

::: theorem thm:laur-entire-polynomial (Hàm nguyên tại vô cùng) {lean="none: needs the growth of an entire function at infinity from its order at the inverse point; the proof is long"}
Cho $f$ là hàm nguyên.

1. Điểm $\infty$ là một điểm bất thường bỏ được của $f$ khi và chỉ khi $f$ là hằng.
2. Điểm $\infty$ là một cực điểm cấp $m$ của $f$ khi và chỉ khi $f$ là một đa thức bậc $m$.
3. Trong mọi trường hợp khác $\infty$ là một điểm bất thường cốt yếu của $f$.
:::

Phần 1 cùng với @thm:laur-riemann-removable lại là [[liouville-theorem|định lý Liouville]]. Theo @thm:laur-casorati-weierstrass, một hàm nguyên khác hằng không phải là đa thức đến gần mỗi số phức trên mỗi tập $\{ |z| > R \}$. Chẳng hạn, $e^z$ nhận giá trị $w \neq 0$ tại các điểm $\operatorname{Log} w + 2\pi i k$ với mọi số nguyên $k$, các điểm này dần tới $\infty$.

## Hàm phân hình trên mặt cầu

Một hàm $f$ là phân hình trên $\hat{\mathbb{C}}$ khi nó phân hình trên $\mathbb{C}$, chỉnh hình trên một tập $\{ |z| > R \}$ nào đó, và có một điểm bất thường bỏ được hoặc một cực điểm tại $\infty$. Một hàm hữu tỉ $P/Q$ thuộc loại này. Các cực điểm của nó trong $\mathbb{C}$ nằm trong số các không điểm của $Q$, và tại $\infty$ nó có một cực điểm cấp $\deg P - \deg Q$ nếu số này dương và một điểm bất thường bỏ được trong trường hợp còn lại. Điều ngược lại là kết quả chính của mục.

::: theorem thm:laur-rational (Hàm phân hình trên mặt cầu là hàm hữu tỉ) {lean="none: rests on thm:laur-entire-polynomial"}
Cho $f$ phân hình trên $\hat{\mathbb{C}}$. Khi đó $f$ là một hàm hữu tỉ. Chính xác hơn, cho $a_1, \dots, a_k$ là các cực điểm của $f$ trong $\mathbb{C}$, cho $P_j$ là phần chính của $f$ tại $a_j$, và cho $P_\infty$ là phần chính của $f$ tại $\infty$. Khi đó có một hằng số $c$ với
$$ f(z) = c + P_\infty(z) + \sum_{j = 1}^{k} P_j(z) . $$ {#eq:laur-rational}
:::

::: proof
Chọn $R$ sao cho $f$ chỉnh hình trên $\{ |z| > R \}$. Các cực điểm của $f$ nằm trong đĩa compact $\bar D(0, R)$ và không có điểm giới hạn trong $\mathbb{C}$. Vậy chỉ có hữu hạn cực điểm, theo định lý Bolzano và Weierstrass. Mỗi $P_j$ là một đa thức theo $1/(z - a_j)$ và $P_\infty$ là một đa thức theo $z$, vì các điểm bất thường là cực điểm hoặc bỏ được.

Cho $h = f - P_\infty - \sum_j P_j$. Gần $a_j$, hàm $f - P_j$ có một điểm bất thường bỏ được, và các số hạng khác chỉnh hình. Vậy $h$ mở rộng thành một hàm nguyên. Khi $|z|$ lớn, mỗi $P_j(z)$ dần tới $0$, và $f - P_\infty$ có một điểm bất thường bỏ được tại $\infty$, nên nó bị chặn ở đó. Vậy $h$ bị chặn trên $\{ |z| > R' \}$ với một $R'$ nào đó, và trên đĩa compact $\bar D(0, R')$ nhờ tính liên tục. Theo @thm:cif-liouville, $h$ là một hằng số $c$.
:::

Theo ngôn ngữ của Chương 1, một hàm phân hình trên $\hat{\mathbb{C}}$ là một ánh xạ liên tục từ mặt cầu Riemann vào chính nó, với giá trị $\infty$ tại các cực điểm của nó. Định lý nói rằng các hàm hữu tỉ là những ánh xạ như vậy duy nhất chỉnh hình gần mỗi điểm, theo nghĩa của các bản đồ $z$ và $1/z$.

::: check chk:laur-infinity
1. Phân loại điểm bất thường tại $\infty$ của $\frac{z^3 + 1}{z - 2}$, của $\sin z$ và của $e^{1/z}$.
2. Cho $f$ là hàm nguyên với $|f(z)| \le 5 |z|^3$ khi $|z| \ge 1$. Dùng @thm:laur-entire-polynomial để chứng tỏ rằng $f$ là một đa thức bậc không quá $3$.
3. Tìm phần chính tại $\infty$ của $\frac{z^3}{z^2 - 1}$.
:::
