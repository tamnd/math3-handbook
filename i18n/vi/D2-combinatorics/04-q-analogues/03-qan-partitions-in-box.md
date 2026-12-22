---
title: Phân hoạch trong một hộp
source: content/D2-combinatorics/04-q-analogues/03-qan-partitions-in-box.md
source_hash: "c50b4dfd"
translator: agent
reviewed_by: ""
---

Chương 3 của D1 vẽ các từ của $W(n, k)$ thành đường đi trên lưới, và Chương 7 của D1 vẽ các phân hoạch thành biểu đồ Ferrers. Mục này đặt hai hình ảnh đó cạnh nhau. Các nghịch thế của một từ trở thành các ô của một biểu đồ Ferrers, và một hệ số nhị thức Gauss đếm các phân hoạch nằm vừa trong một hình chữ nhật.

## Từ, đường đi và biểu đồ

Đọc một từ $u \in W(n, k)$ từ trái sang phải và vẽ một [đường đi trên lưới]{.idx} từ $(0, 0)$: chữ 1 là một bước E, sang phải, và chữ 0 là một bước N, đi lên. Đường kết thúc tại $(k, n - k)$. Nó nằm trong hình chữ nhật có các góc $(0, 0)$ và $(k, n - k)$, gồm $n - k$ hàng và $k$ cột ô đơn vị. Ta gọi hình chữ nhật này là hộp.

Đường cắt hộp thành hai phần. Xét các ô nằm phía trên đường. Trong cột của bước E thứ $j$, các ô phía trên đường là những ô cao hơn độ cao của bước đó, và độ cao này là số chữ 0 đứng trước chữ 1 đó. Vậy cột có một ô phía trên đường cho mỗi chữ 0 đứng sau chữ 1, và số ô phía trên đường là số cặp gồm một chữ 1 đứng trước một chữ 0:
$$ \#\{\text{ô phía trên đường của } u\} = \operatorname{inv}(u) . $$ {#eq:qan-area}
@fig:qan-box-paths cho thấy từ $u = 010011010$ có 9 nghịch thế và 9 ô phía trên đường của nó.

::: figure fig:qan-box-paths {fig=d2-qan-box-paths width=1.0}
(a) Từ $u = 010011010$ vẽ thành một đường trong hộp có 5 hàng và 4 cột. 9 ô phía trên đường được tô màu; các hàng của chúng có $4, 3, 1, 1$ ô tính từ trên xuống. (b) Các đường đến góc, xếp theo bước cuối của chúng, bước này được tô màu. Bước cuối E để lại một đường trong hộp ít hơn một cột. Bước cuối N đặt cả hàng trên cùng phía trên đường, cho thừa số $q^k$ trong @eq:qan-pascal-1.
:::

Đọc các ô phía trên đường theo từng hàng từ trên xuống. Một hàng của hộp ở độ cao lớn hơn nằm phía trên nhiều phần của đường hơn, nên các hàng ô phía trên đường dài dần từ dưới lên trên. Mỗi hàng bắt đầu ở mép trái của hộp. Vậy các ô tạo thành biểu đồ Ferrers của một phân hoạch $\lambda$ ở góc trên bên trái, với hàng dài nhất ở trên cùng. Phân hoạch có không quá $n - k$ phần, mỗi phần ứng với một hàng, và mỗi phần không quá $k$, tức chiều rộng của hộp. Ta nói rằng $\lambda$ [nằm vừa hộp]{.idx} $a \times b$ khi nó có không quá $a$ phần và mỗi phần không quá $b$.

Ngược lại, một phân hoạch $\lambda$ nằm vừa hộp $(n - k) \times k$ có duy nhất một đường đi dọc theo mép dưới bên phải của biểu đồ của nó, từ $(0, 0)$ đến $(k, n - k)$. Vậy các từ, các đường đi và các phân hoạch trong hộp là ba cách nhìn của cùng một họ.

::: theorem thm:qan-partitions-in-box (Phân hoạch trong một hộp) {lean="none: needs the bijection of partitions in a box with words; long"}
Với các số nguyên $a, b \ge 0$,
$$ \sum_{\lambda \text{ nằm vừa hộp } a \times b} q^{|\lambda|} = \binom{a + b}{a}_q , $$ {#eq:qan-box}
trong đó $|\lambda|$ là tổng các phần của $\lambda$. Vậy hệ số của $q^m$ trong $\binom{a + b}{a}_q$ là số phân hoạch của $m$ thành không quá $a$ phần, mỗi phần không quá $b$.
:::

::: proof
Lấy $n = a + b$ và $k = b$. Ánh xạ từ một từ đến phân hoạch phía trên đường của nó là một song ánh từ $W(n, k)$ đến các phân hoạch nằm vừa hộp $a \times b$, và theo @eq:qan-area nó đưa $\operatorname{inv}(u)$ đến $|\lambda|$. Vậy vế trái của @eq:qan-box bằng vế trái của @eq:qan-words, tức là bằng $\binom{a + b}{b}_q = \binom{a + b}{a}_q$.
:::

Các đối xứng của hộp lại cho các đối xứng của @prop:qan-symmetry. Phép liên hợp phân hoạch, @def:conjugate-partition, lấy đối xứng biểu đồ qua đường chéo của nó và đưa hộp $a \times b$ đến hộp $b \times a$. Phần bù của biểu đồ trong hộp, quay nửa vòng, là biểu đồ của một phân hoạch khác trong hộp, có $ab - |\lambda|$ ô.

## Bước cuối và kích thước của hộp

Chứng minh của @thm:qan-pascal phân loại các từ theo chữ cuối. Trong hộp, chữ cuối là bước cuối của đường, như trong @fig:qan-box-paths (b). Bước cuối E nghĩa là cột cuối không có ô nào phía trên đường, nên $\lambda$ nằm vừa một hộp ít hơn một cột. Bước cuối N nghĩa là hàng trên cùng đầy, nên $\lambda$ có phần đầu tiên bằng $k$, và bỏ hàng đó đi để lại một phân hoạch trong một hộp ít hơn một hàng.

Cho chiều rộng $b$ của hộp tăng lên. Một phân hoạch của $m$ có không quá $a$ phần nằm vừa hộp $a \times b$ một khi $b \ge m$. Vậy với mỗi $m$ hệ số của $q^m$ trong $\binom{a + b}{a}_q$ là số phân hoạch của $m$ thành không quá $a$ phần, một khi $b \ge m$. Qua phép liên hợp, đây cũng là số phân hoạch của $m$ có các phần không quá $a$, và D1 đã đếm chúng bằng tích @eq:gf-partitions-at-most. Điều này chứng minh hệ quả sau.

::: corollary cor:qan-box-limit (Hộp không có cạnh phải) {lean="none: rests on thm:qan-partitions-in-box"}
Với mỗi $a \ge 0$, như các chuỗi lũy thừa hình thức theo $q$,
$$ \lim_{b \to \infty} \binom{a + b}{a}_q = \sum_{\lambda \text{ có không quá } a \text{ phần}} q^{|\lambda|} = \frac{1}{(1 - q)(1 - q^2) \cdots (1 - q^a)} . $$ {#eq:qan-box-limit}
Giới hạn có nghĩa là với mỗi $m$ hệ số của $q^m$ như nhau với mọi $b \ge m$.
:::

## Đẳng thức q-Vandermonde

Đẳng thức Vandermonde (@thm:vandermonde) chọn $k$ phần tử từ một tập $m + n$ phần tử bằng cách chọn $j$ phần tử từ $m$ phần tử đầu và $k - j$ phần tử từ $n$ phần tử cuối. $q$-tương tự của nó cắt một từ sau chữ thứ $m$.

::: theorem thm:qan-q-vandermonde (Đẳng thức q-Vandermonde)
Với các số nguyên $m, n, k \ge 0$,
$$ \binom{m + n}{k}_q = \sum_{j} q^{j (n - k + j)} \binom{m}{j}_q \binom{n}{k - j}_q . $$ {#eq:qan-q-vandermonde}
Tổng lấy trên các $j$ với $0 \le j \le m$ và $0 \le k - j \le n$.
:::

::: proof
Cho $u \in W(m + n, k)$, và cắt nó thành phần đầu $u'$ độ dài $m$ và phần sau $u''$ độ dài $n$. Nếu $u'$ có $j$ số một, thì $u' \in W(m, j)$ và $u'' \in W(n, k - j)$, và mỗi cặp từ như vậy cho đúng một $u$. Một nghịch thế của $u$ là một chữ 1 đứng trước một chữ 0. Hoặc cả hai chữ nằm trong $u'$, hoặc cả hai nằm trong $u''$, hoặc chữ 1 nằm trong $u'$ và chữ 0 nằm trong $u''$. Có $j$ số một trong $u'$ và $n - (k - j)$ số không trong $u''$, nên
$$ \operatorname{inv}(u) = \operatorname{inv}(u') + \operatorname{inv}(u'') + j (n - k + j) . $$
Lấy tổng $q^{\operatorname{inv}(u)}$ trên các từ với một $j$ cho trước. Theo @thm:qan-inversions-of-words ta được số hạng thứ $j$ ở vế phải của @eq:qan-q-vandermonde. Cộng các số hạng theo $j$.
:::

::: lean thm:qan-q-vandermonde
:::

Trong hộp, vết cắt là một đường chéo. Đường của $u$ cắt đường thẳng $x + y = m$ tại điểm $(j, m - j)$ sau $m$ bước. @fig:qan-q-vandermonde cho thấy ba phần của các ô phía trên đường. Các ô phía trên phần đầu của đường tạo thành một phân hoạch trong hộp $(m - j) \times j$, và các ô phía trên phần sau tạo thành một phân hoạch trong hộp $(n - k + j) \times (k - j)$. Giữa chúng là một hình chữ nhật gồm $j$ cột và $n - k + j$ hàng, nằm hoàn toàn phía trên đường. $j (n - k + j)$ ô của nó cho lũy thừa của $q$.

::: figure fig:qan-q-vandermonde {fig=d2-qan-q-vandermonde width=0.6}
Từ $01001010$ với $m = n = 4$ và $k = 3$. Đường cắt đường nét đứt $x + y = 4$ tại $(1, 3)$, nên $j = 1$. Hình chữ nhật đậm gồm $1 \times 2$ ô luôn nằm phía trên đường. Các ô nhạt phía trên hai phần của đường đếm $\operatorname{inv}(0100) = 2$ và $\operatorname{inv}(1010) = 3$.
:::

Tại $q = 1$, @eq:qan-q-vandermonde trở thành đẳng thức Vandermonde. Lũy thừa của $q$ phụ thuộc vào thứ tự của hai phần. Nếu bạn cắt từ thành phần cuối độ dài $m$ và phần đầu độ dài $n$, bạn được cùng tổng với $q^{(m - j)(k - j)}$ thay cho $q^{j (n - k + j)}$ (@exr:qan-vandermonde-proof).

::: check chk:qan-partitions-in-box
1. Vẽ đường của từ $1100101$ và tìm phân hoạch phía trên nó. Kiểm tra rằng kích thước của nó bằng số nghịch thế.
2. Liệt kê các phân hoạch nằm vừa hộp $2 \times 3$ và so sánh với $\binom{5}{2}_q$.
3. Kiểm tra @eq:qan-q-vandermonde với $m = n = 2$ và $k = 2$.
:::
