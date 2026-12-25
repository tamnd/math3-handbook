---
title: Ma trận Tutte
source: content/D3-graph-theory/10-graphs-and-matrices/04-gmx-tutte-matrix.md
source_hash: "1fd812ee"
translator: agent
reviewed_by: ""
---

Chương 2 đã tìm các cặp ghép cực đại bằng thuật toán bông hoa. Một định thức cho một phép thử ngắn hơn để kiểm tra cặp ghép hoàn hảo: đặt các số ngẫu nhiên vào một ma trận và tính hạng của nó. Phép thử có thể sai, nhưng với xác suất nhỏ tùy ý.

## Một định thức phát hiện cặp ghép hoàn hảo

::: definition def:gmx-tutte-matrix (Ma trận Tutte)
Cho $G$ là một đồ thị với các đỉnh $1, \dots, n$, và lấy một biến $x_{ij}$ cho mỗi cạnh $ij$ với $i < j$. **Ma trận Tutte** $T(G)$ là ma trận $n \times n$ có phần tử $x_{ij}$ tại $(i, j)$ và $-x_{ij}$ tại $(j, i)$ với mỗi cạnh $ij$ có $i < j$, và $0$ tại mọi vị trí khác.
:::

::: lean def:gmx-tutte-matrix
:::

Ma trận này phản đối xứng: $T^{\mathsf T} = -T$. Định thức của nó là một đa thức theo các biến $x_{ij}$, với hệ số nguyên. @exr:gmat-tutte-matrix đã yêu cầu định lý sau của Tutte [@tutte1947]. Ở đây ta chứng minh nó.

::: theorem thm:gmx-tutte-matrix (Định lý định thức của Tutte) {lean="none: the Tutte matrix is not in Mathlib; the expansion of its determinant is long"}
Đa thức $\det T(G)$ khác không khi và chỉ khi $G$ có một cặp ghép hoàn hảo. Với mỗi cặp ghép hoàn hảo $M$, đơn thức $\prod_{e \in M} x_e^2$ có hệ số 1 trong $\det T(G)$.
:::

::: proof
Theo @thm:det-formula, $\det T = \sum_\sigma \operatorname{sgn}\sigma \prod_i T_{i\sigma(i)}$. Một số hạng khác không chỉ khi $i\sigma(i)$ là một cạnh với mọi $i$. Khi đó $\sigma$ không có điểm bất động, và mỗi chu trình của nó đi theo các cạnh của $G$. Một chu trình $(i\,j)$ độ dài 2 dùng cạnh $ij$ hai lần và cho $T_{ij}T_{ji} = -x_{ij}^2$.

Trước hết ta triệt tiêu các hoán vị $\sigma$ có một chu trình lẻ. Trong các đỉnh nằm trên các chu trình lẻ của $\sigma$, lấy đỉnh nhỏ nhất. Đặt $\sigma'$ là $\sigma$ với chu trình lẻ qua đỉnh này bị đảo chiều. Khi đó $\sigma'$ có cùng các chu trình lẻ, xét như các tập, nên cùng cách chọn đó đảo chiều nó trở lại, và $\sigma'' = \sigma$. Chu trình có độ dài ít nhất 3, nên $\sigma' \ne \sigma$. Hai hoán vị có cùng độ dài các chu trình, nên $\operatorname{sgn}\sigma' = \operatorname{sgn}\sigma$. Phép đảo chiều thay mỗi thừa số $T_{i\sigma(i)}$ trên chu trình bởi $T_{\sigma(i)i} = -T_{i\sigma(i)}$. Chu trình có độ dài lẻ, nên tích đổi dấu. Vậy các số hạng của $\sigma$ và $\sigma'$ triệt tiêu nhau.

Các số hạng còn lại đến từ các hoán vị có mọi chu trình đều chẵn. Lấy xen kẽ các cạnh của một chu trình chẵn ta được một cặp ghép hoàn hảo của các đỉnh của nó, và một chu trình độ dài 2 là một cạnh. Vậy nếu $G$ không có cặp ghép hoàn hảo, không số hạng nào còn lại, và $\det T = 0$.

Cho $M$ là một cặp ghép hoàn hảo, và đặt $\sigma_M$ đổi chỗ hai đầu mút của mỗi cạnh của $M$. Nó có $n/2$ chu trình độ dài 2, nên $\operatorname{sgn}\sigma_M = (-1)^{n/2}$ và số hạng của nó là $(-1)^{n/2}\prod_{e \in M}(-x_e^2) = \prod_{e \in M} x_e^2$. Một hoán vị khác chỉ có chu trình chẵn cho đơn thức này chỉ khi mọi biến của nó có lũy thừa 2. Một chu trình độ dài ít nhất 4 dùng các cạnh phân biệt, mỗi cạnh một lần, nên hoán vị chỉ có các chu trình độ dài 2, trên các cạnh của $M$. Nó là $\sigma_M$, và hệ số bằng 1.
:::

@fig:gmx-tutte-matrix minh họa định lý cho $K_4$. Ở đó $\det T$ là bình phương của một đa thức. Điều này đúng với mọi ma trận phản đối xứng cỡ chẵn: đa thức đó là Pfaffian, mà A2 xét cùng với các dạng thay phiên.

::: figure fig:gmx-tutte-matrix {fig=d3-gmx-tutte-matrix width=0.85}
Bên trái: ma trận Tutte của $K_4$. Bên phải: ba cặp ghép hoàn hảo của $K_4$. Định thức bằng $(x_{12}x_{34} - x_{13}x_{24} + x_{14}x_{23})^2$, và mỗi cặp ghép cho một số hạng của đa thức trong ngoặc.
:::

## Bổ đề Schwartz-Zippel

Một đa thức nhiều biến thì khó khai triển, nhưng dễ tính giá trị tại một điểm, và một đa thức khác không thì hiếm khi bằng không tại một điểm ngẫu nhiên. **Bổ đề Schwartz-Zippel** của J. T. Schwartz và R. Zippel chặn xác suất đó [@schwartz1980; @zippel1979].

::: theorem thm:gmx-schwartz-zippel (Bổ đề Schwartz-Zippel)
Cho $p$ là một đa thức theo $x_1, \dots, x_m$ trên một trường $F$, khác không, có bậc toàn phần $d$. Cho $S \subseteq F$ là một tập hữu hạn, và chọn $s_1, \dots, s_m$ từ $S$ một cách độc lập và đều. Khi đó
$$ \Pr\big[p(s_1, \dots, s_m) = 0\big] \le \frac{d}{\lvert S \rvert} . $$
:::

::: proof
Quy nạp theo $m$. Với $m = 1$, một đa thức bậc $d$ khác không có nhiều nhất $d$ nghiệm trong $F$. Với $m \ge 2$, viết $p = \sum_{i=0}^{t} x_1^i q_i(x_2, \dots, x_m)$ với $q_t \ne 0$. Khi đó $q_t$ có bậc toàn phần nhiều nhất $d - t$. Đặt $A$ là biến cố $q_t(s_2, \dots, s_m) = 0$. Theo giả thiết quy nạp, $\Pr[A] \le (d - t)/|S|$. Nếu $A$ không xảy ra, thì $p(x_1, s_2, \dots, s_m)$ là một đa thức theo $x_1$ bậc $t$, khác không, và $s_1$ là một nghiệm với xác suất nhiều nhất $t/|S|$. Vậy
$$ \Pr[p = 0] \le \Pr[A] + \Pr[p = 0 \text{ và không } A] \le \frac{d - t}{\lvert S \rvert} + \frac{t}{\lvert S \rvert} . $$
:::

::: lean thm:gmx-schwartz-zippel
:::

::: corollary cor:gmx-random-matching-test (Một phép thử ngẫu nhiên cho cặp ghép hoàn hảo) {lean="none: rests on Tutte's determinant theorem"}
Cho $G$ có $n$ đỉnh và cho $q$ là một số nguyên tố. Gán cho mỗi biến của $T(G)$ một giá trị từ $\{0, 1, \dots, q - 1\}$, độc lập và đều, và tính định thức theo môđun $q$. Nếu $G$ không có cặp ghép hoàn hảo, kết quả luôn bằng 0. Nếu $G$ có một cặp ghép như vậy, kết quả bằng 0 với xác suất nhiều nhất $n/q$.
:::

::: proof
Theo @thm:gmx-tutte-matrix, $\det T$ hoặc bằng không, hoặc là một đa thức với hệ số nguyên có một hệ số bằng 1. Trong trường $\mathbb{F}_q$ nó vẫn khác không, vì hệ số 1 vẫn là 1. Mỗi số hạng có bậc $n$. Áp dụng @thm:gmx-schwartz-zippel với $F = \mathbb{F}_q$ và $S = F$.
:::

::: algorithm alg:gmx-tutte-test (Một phép thử ngẫu nhiên cho cặp ghép hoàn hảo)
Đầu vào: một đồ thị $G$ trên $n$ đỉnh và một số nguyên tố $q$.

1. nếu $n$ lẻ, trả về không
2. với mỗi cạnh $ij$ có $i < j$, chọn $s_{ij}$ đều từ $\{0, \dots, q - 1\}$; đặt $s_{ij}$ tại $(i, j)$ và $q - s_{ij}$ tại $(j, i)$
3. tính hạng của ma trận này theo môđun $q$ bằng phép khử Gauss
4. trả về có nếu hạng bằng $n$, và không trong trường hợp còn lại
:::

Một câu trả lời có luôn đúng, và một câu trả lời không sai với xác suất nhiều nhất $n/q$. Hàm `HasPerfectMatching` trong `examples/D3/spectral` làm việc với $q = 2^{31} - 1$. Nó điền ma trận như sau:

```go file=examples/D3/spectral/spectral.go region=tutte
for _, e := range g.Edges() {
    i, j := e[0], e[1]
    x := rng.Uint64N(P) // a random value of the variable x_ij, from 0 to P - 1
    t[i][j] = x
    t[j][i] = (P - x) % P // the entry -x_ij modulo P
}
```

rồi kiểm tra hạng:

```go file=examples/D3/spectral/spectral.go region=tutte-test
t := TutteMatrix(g, rng)
return RankModP(t) == n // the determinant is nonzero modulo P
```

Phép khử Gauss cần khoảng $n^3$ phép tính. Hạng còn cho kích thước của một cặp ghép cực đại, theo một định lý của L. Lovász [@lovasz1979].

::: theorem thm:gmx-lovasz-rank (Hạng của ma trận Tutte) {lean="none: rests on the Tutte matrix and the Tutte-Berge formula"}
Hạng của $T(G)$ trên trường các hàm hữu tỉ theo các biến $x_{ij}$ bằng $2\nu(G)$.
:::

Ta chỉ chứng minh cận dưới. Cho $M$ là một cặp ghép cực đại, và $U$ là tập $2\nu(G)$ đỉnh của nó. Các hàng và cột của $U$ tạo thành ma trận Tutte của $G[U]$, đồ thị có cặp ghép hoàn hảo $M$. Theo @thm:gmx-tutte-matrix định thức của nó khác không, nên hạng ít nhất là $2\nu(G)$. Với các giá trị ngẫu nhiên, hạng bằng $2\nu(G)$ với xác suất ít nhất $1 - n/q$. Các phép thử so sánh `MatchingNumber` với thuật toán bông hoa của Chương 2 trên 400 đồ thị ngẫu nhiên.

## Lát bằng domino

Một quân domino phủ hai ô kề nhau của một bàn cờ. Một cách lát bàn cờ $m \times n$ bằng domino là một cặp ghép hoàn hảo của đồ thị lưới $P_m \square P_n$: mỗi quân domino là một cạnh giữa hai ô. Với $m = 2$, cột bên trái chứa một quân domino dọc hoặc hai quân nằm ngang, nên số cách lát $f(n)$ thỏa $f(n) = f(n - 1) + f(n - 2)$, với $f(1) = 1$ và $f(2) = 2$. Đây là các số Fibonacci, và $f(5) = 8$. @fig:gmx-dominoes cho thấy tám cách lát.

Với mỗi $m$ cố định, các số này thỏa mãn một hệ thức truy hồi tuyến tính theo $n$, chẳng hạn $f(n) = 4f(n - 2) - f(n - 4)$ với $m = 3$, nhưng các hệ thức truy hồi trở nên dài khi $m$ tăng. P. W. Kasteleyn, và độc lập với ông là H. N. V. Temperley và M. E. Fisher, đã tìm ra một công thức tích cho mọi $m$ và $n$ [@kasteleyn1961; @temperley1961].

::: theorem thm:gmx-kasteleyn (Công thức Kasteleyn) {lean="none: needs Pfaffians and plane graphs, which Mathlib does not have"}
Số cách lát một bàn cờ $m \times n$ bằng domino là
$$ \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \left( 4\cos^2\frac{\pi j}{m+1} + 4\cos^2\frac{\pi k}{n+1} \right) . $$
:::

Ta không chứng minh nó. Ý tưởng là chọn dấu trong ma trận Tutte của lưới sao cho mọi số hạng của Pfaffian của nó có cùng dấu. Khi đó số cách lát là $\sqrt{|\det|}$ của một ma trận có các trị riêng đến từ các trị riêng của đường đi. Với $m = 2$ và $n = 5$ các thừa số là $1 + 3$, $1 + 1$ và $1 + 0$, với tích bằng 8. Với bàn cờ $4 \times 4$ tích bằng 36. Khi $m$ và $n$ cùng lẻ, thừa số ứng với $j = (m+1)/2$ và $k = (n+1)/2$ bằng 0, đúng như phải thế.

::: figure fig:gmx-dominoes {fig=d3-gmx-dominoes width=0.85}
Bên trái: tám cách lát bàn cờ $2 \times 5$ bằng domino. Bên phải: một cách lát bàn cờ $4 \times 4$, một trong 36 cách, và cặp ghép hoàn hảo của đồ thị lưới mà nó cho.
:::

::: check chk:gmx-tutte-matrix
1. Chứng tỏ rằng $\det T(G) = 0$ khi $n$ lẻ, chỉ từ $T^{\mathsf T} = -T$ mà không dùng sự kiện nào khác.
2. Tìm $\det T(P_4)$ với đường đi $1, 2, 3, 4$.
3. Tìm số cách lát bàn cờ $2 \times 3$ bằng domino theo hai cách: bằng hệ thức truy hồi và bằng @thm:gmx-kasteleyn.
:::
