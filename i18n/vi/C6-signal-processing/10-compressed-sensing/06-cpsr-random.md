---
title: "Các ma trận ngẫu nhiên làm được điều đó"
source: content/C6-signal-processing/10-compressed-sensing/06-cpsr-random.md
source_hash: "eba32ca1"
translator: agent
reviewed_by: ""
---

Làm sao tìm được một ma trận có hằng số $\delta_{2k}$ nhỏ? Với một ma trận cho trước, hằng số này khó tính. Nhưng ta có thể chứng minh rằng gần như mọi ma trận thuộc một loại ngẫu nhiên là tốt. Chứng minh có ba bước: một vectơ, rồi một không gian con, rồi mọi tập gồm $k$ cột.

Trong mục này $A$ là một ma trận thực $m \times N$ có các phần tử là các biến chuẩn độc lập với kỳ vọng $0$ và phương sai $\frac1m$.

## Một vectơ

Cố định $x \in \mathbb{R}^N$ với $\lVert x \rVert = 1$. Mỗi thành phần của $Ax$ là một tổng $\sum_j a_{ij} x_j$ của các biến chuẩn độc lập, nên nó có phân phối chuẩn với kỳ vọng $0$ và phương sai $\frac1m \sum_j x_j^2 = \frac1m$. Do đó $\lVert Ax \rVert^2$ là trung bình của $m$ bình phương độc lập của các biến chuẩn tắc, và kỳ vọng của nó là $1$.

::: lemma lem:cpsr-concentration (Sự tập trung) {lean="none: the concentration of the norm of a Gaussian vector needs the moment generating function of the chi-squared law and a Chernoff bound, which Mathlib does not combine"}
Cho $\lVert x \rVert = 1$ và $0 < t < 1$. Khi đó
$$ \mathbb{P}\big( \big| \lVert Ax \rVert^2 - 1 \big| \ge t \big) \le 2 \exp\Big( -m \Big( \frac{t^2}{4} - \frac{t^3}{6} \Big) \Big) . $$ {#eq:cpsr-concentration}
:::

Chứng minh là phương pháp Chernoff (@thm:chernoff-bound). Với một biến chuẩn tắc $g$, hàm sinh mômen của $g^2$ là $(1 - 2\lambda)^{-1/2}$ khi $\lambda < \frac12$. Ta nhân $m$ hàm như vậy và chọn một $\lambda$ tốt cho mỗi phía trong hai phía (@exr:cpsr-concentration). @fig:cpsr-concentration so sánh cận với một thí nghiệm.

::: figure fig:cpsr-concentration {fig=c6-cpsr-concentration width=0.95}
Bên trái: biểu đồ tần số ghép nhóm của $\lVert Ax \rVert^2$ với một vectơ đơn vị $x$ và $10\,000$ ma trận ngẫu nhiên có $m = 64$ hàng. Bên phải: tỉ lệ các ma trận có $\big| \lVert Ax \rVert^2 - 1 \big| \ge t$ (nét liền) và cận của bổ đề (nét đứt), trên thang lôgarit.
:::

Tại $t = 0.4$ tỉ lệ là $0.026$ và cận là $0.306$. Cận không sát, nhưng nó giảm theo hàm mũ của $m$, và đây là điều ta cần.

## Một không gian con

Với một tập $S$ gồm $s$ cột, ta phải kiểm soát cùng một lúc mọi vectơ đơn vị có giá trong $S$, và có vô số vectơ như vậy. Nhưng $\lVert Ax \rVert$ thay đổi ít khi $x$ thay đổi ít. Vậy một lưới hữu hạn là đủ.

::: lemma lem:cpsr-net (Lưới trên mặt cầu) {lean="none: the net on the sphere needs a volume comparison of balls in R^s for a maximal separated set, which Mathlib does not give in this form"}
Cho $0 < \rho \le 1$. Có một tập $Q$ gồm nhiều nhất $\big( 1 + \frac2\rho \big)^s$ điểm của mặt cầu đơn vị trong $\mathbb{R}^s$, sao cho mỗi điểm của mặt cầu cách một điểm nào đó của $Q$ một khoảng nhỏ hơn $\rho$.
:::

Tập $Q$ là một lưới theo nghĩa của @def:cpt-epsilon-net. Để chứng minh, ta lấy nhiều điểm nhất có thể sao cho khoảng cách giữa hai điểm bất kỳ ít nhất là $\rho$. Các quả cầu bán kính $\frac\rho2$ quanh chúng rời nhau, và chúng nằm trong một quả cầu bán kính $1 + \frac\rho2$. So sánh các thể tích, ta được số điểm (@exr:cpsr-net). @fig:cpsr-net vẽ trường hợp mặt phẳng.

::: figure fig:cpsr-net {fig=c6-cpsr-net width=0.5}
Một lưới với $\rho = \frac12$ trên đường tròn đơn vị. $12$ điểm của nó cách nhau ít nhất $\rho$, nên các hình tròn bán kính $\frac\rho2$ quanh chúng không chồng lên nhau. Tất cả các hình tròn này nằm trong đường tròn nét đứt bán kính $1 + \frac\rho2$. Bổ đề cho phép $25$ điểm.
:::

::: lemma lem:cpsr-subspace (Từ lưới đến không gian con) {lean="none: the bound on the operator norm from the values on a net needs the spectral theorem for a symmetric matrix and a nearest net point, which has no short proof from Mathlib"}
Cho $B$ là một ma trận đối xứng $s \times s$, và cho $Q$ là một lưới như trong @lem:cpsr-net với $\rho = \frac14$. Nếu $|\langle q, Bq \rangle| \le \frac\delta2$ với mọi $q \in Q$, thì $\lVert B \rVert \le \delta$.
:::

::: proof
Theo định lý phổ có một vectơ đơn vị $u$ với $|\langle u, Bu \rangle| = \lVert B \rVert$. Chọn $q \in Q$ với $\lVert u - q \rVert < \frac14$. Khi đó
$$ \langle u, Bu \rangle = \langle q, Bq \rangle + \langle u - q, Bu \rangle + \langle q, B(u - q) \rangle , $$
nên $\lVert B \rVert \le \frac\delta2 + 2 \cdot \frac14 \lVert B \rVert$. Do đó $\frac12 \lVert B \rVert \le \frac\delta2$.
:::

## Mọi tập cột

::: theorem thm:cpsr-gaussian (Các ma trận chuẩn ngẫu nhiên có hằng số đẳng cự nhỏ) {lean="none: the isometry constants of Gaussian matrices need the concentration lemma, the nets and a union bound over all supports, which the Lean files do not state"}
Cho $1 \le s \le N$, $0 < \delta < 1$ và $0 < \eta < 1$. Nếu
$$ m \ge \frac{24}{\delta^2} \Big( s \log \frac{9eN}{s} + \log \frac2\eta \Big) , $$ {#eq:cpsr-rows}
thì $\delta_s \le \delta$ với xác suất ít nhất $1 - \eta$.
:::

::: proof
Cho $S$ là một tập gồm $s$ chỉ số, và cho $B = A_S^{\mathsf T} A_S - I$. Với một vectơ $x$ có giá trong $S$ và $\lVert x \rVert = 1$ ta có $\langle x_S, B x_S \rangle = \lVert Ax \rVert^2 - 1$. Vậy $\delta_s \le \delta$ nghĩa là $\lVert B \rVert \le \delta$ với mọi $S$.

Lấy một lưới $Q$ với $\rho = \frac14$ trên mặt cầu đơn vị của $\mathbb{R}^s$. Nó có nhiều nhất $9^s$ điểm. Với một điểm, @lem:cpsr-concentration với $t = \frac\delta2$ chặn xác suất của $|\langle q, Bq \rangle| > \frac\delta2$ bởi
$$ 2 \exp\Big( -m \Big( \frac{\delta^2}{16} - \frac{\delta^3}{48} \Big) \Big) \le 2 \exp\Big( - \frac{m \delta^2}{24} \Big) , $$ {#eq:cpsr-one-point}
vì $\frac{\delta^3}{48} \le \frac{\delta^2}{48}$. Nếu biến cố này không xảy ra tại điểm nào của $Q$, thì $\lVert B \rVert \le \delta$ theo @lem:cpsr-subspace.

Có $\binom Ns$ tập $S$, và $\binom Ns \le \frac{N^s}{s!} \le \big( \frac{eN}{s} \big)^s$, vì $e^s \ge \frac{s^s}{s!}$. Theo cận hợp (@thm:union-bound),
$$ \mathbb{P}(\delta_s > \delta) \le \Big( \frac{eN}{s} \Big)^s \cdot 9^s \cdot 2 \exp\Big( -\frac{m\delta^2}{24} \Big) . $$
Theo @eq:cpsr-rows ta có $\frac{m \delta^2}{24} \ge s \log \frac{9eN}{s} + \log \frac2\eta$, và vế phải không vượt quá $\eta$.
:::

Với $s = 2k$ và $\delta < \frac13$, điều này đáp ứng giả thiết của cột mốc. Cố định $\delta$ và $\eta$, và cho $2k \le N$. Khi đó $m \ge C k \log \frac Nk$ phép đo ngẫu nhiên là đủ cho mọi vectơ $k$-thưa, với xác suất ít nhất $1 - \eta$. Hằng số $C$ chỉ phụ thuộc vào $\delta$ và $\eta$. Số phép đo tỉ lệ với số $k$ các giá trị chưa biết, và độ dài $N$ chỉ góp phần qua lôgarit của nó.

::: example ex:cpsr-rows (Điều chứng minh đòi hỏi, và điều thực sự cần)
Cho $N = 256$, $k = 8$ và $\eta = 0.01$. Với $\delta = \frac13$, điều kiện @eq:cpsr-rows với $s = 16$ đòi hỏi $m \ge 21\,777$. Số này gấp $85$ lần $N$, và định lý không nói gì về ma trận $64 \times 256$ của ta. Ngay cả với điều kiện tốt nhất $\delta = \frac{1}{\sqrt2}$ của @sec:cpsr-stable, nó cũng đòi hỏi $4840$ hàng.

Với $N$ lớn, định lý trở nên có ích. Cho $N = 10^6$, $k = 10$ và $\delta = \frac13$. Khi đó nó đòi hỏi $61\,698$ hàng, tức $6$ phần trăm của $N$.

Một thí nghiệm đặt ra một câu hỏi dễ hơn. Với mỗi $m$ ta tạo $200$ cặp gồm một ma trận ngẫu nhiên và một vectơ ngẫu nhiên có $8$ thành phần khác không, như trong @ex:cpsr-vector, và đếm xem theo đuổi cơ sở tìm ra vectơ bao nhiêu lần.

| $m$ | 16 | 24 | 32 | 40 | 48 | 56 | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| số vectơ tìm được, trong $200$ | 0 | 2 | 43 | 140 | 195 | 200 | 200 |

Với $m = 56$, tức $7k$, mọi vectơ được khôi phục (@fig:cpsr-experiment).
:::

::: figure fig:cpsr-experiment {fig=c6-cpsr-experiment width=0.7}
Tỉ lệ các vectơ mà theo đuổi cơ sở tìm được từ $m$ phép đo ngẫu nhiên, trong số $200$ vectơ ngẫu nhiên có $8$ thành phần khác không trong $\mathbb{R}^{256}$.
:::

Có ba lý do cho sự chênh lệch lớn này. Cận với lưới và cận hợp đều khá thô. Định lý nói về mọi vectơ, còn thí nghiệm nói về các vectơ ngẫu nhiên. Và một hằng số đẳng cự nhỏ là điều kiện đủ cho tính chất không gian null, nhưng không phải là điều kiện cần. Dạng $k \log \frac Nk$ là đúng, như mục tiếp theo cho thấy, nhưng hằng số từ chứng minh thì không.

## Các ma trận ngẫu nhiên khác

Các biến chuẩn không phải là điều cốt yếu. Một máy có hai trạng thái có thể dùng các dấu ngẫu nhiên.

::: proposition prop:cpsr-signs (Dấu ngẫu nhiên) {lean="none: the concentration for random signs needs a bound on the moment generating function of a Rademacher chaos, which Mathlib does not have"}
Cho các phần tử của $A$ là độc lập, với các giá trị $\frac{1}{\sqrt m}$ và $-\frac{1}{\sqrt m}$, mỗi giá trị có xác suất $\frac12$. Cho $\lVert x \rVert = 1$ và $0 < t \le \frac12$. Khi đó
$$ \mathbb{P}\big( \big| \lVert Ax \rVert^2 - 1 \big| \ge t \big) \le 2 \exp\Big( - \frac{m t^2}{6} \Big) . $$ {#eq:cpsr-signs}
Do đó @thm:cpsr-gaussian cũng đúng với các ma trận này, với cùng điều kiện @eq:cpsr-rows.
:::

Khẳng định thứ hai suy ra từ khẳng định thứ nhất: với $t = \frac\delta2$ cận là $2 \exp(-\frac{m\delta^2}{24})$, vế phải của @eq:cpsr-one-point, và phần còn lại của chứng minh không dùng điều gì khác về các phần tử. Với khẳng định thứ nhất, cho $Z = \sum_j x_j \varepsilon_j$ với các dấu ngẫu nhiên độc lập $\varepsilon_j$. Các mômen bậc chẵn của $Z$ không vượt quá các mômen của một biến chuẩn tắc, và điều này cho đuôi trên. Với đuôi dưới ta chỉ cần $\mathbb{E} Z^2 = 1$ và $\mathbb{E} Z^4 \le 3$ (@exr:cpsr-signs) [@achlioptas2003].

## Tín hiệu thưa trong một cơ sở khác

Một bức ảnh chụp không thưa khi ta xem nó là một danh sách các mức xám, nhưng các hệ số sóng con của nó gần thưa. Cho $f = Bx$ với một ma trận trực giao $B$ và một vectơ $k$-thưa $x$. Ta đo $f$ bằng một ma trận ngẫu nhiên $A$. Dữ liệu là $y = Af = (AB) x$, nên ma trận của bài toán đối với $x$ là $AB$.

Nếu các phần tử của $A$ là các biến chuẩn độc lập có cùng phương sai, thì các phần tử của $AB$ cũng vậy. Các hàng của $AB$ độc lập, và trong mỗi hàng, các tích với các cột trực chuẩn của $B$ có phân phối chuẩn đồng thời và không tương quan, nên chúng độc lập. Vậy @thm:cpsr-gaussian đúng với $AB$ với cùng số hàng.

Điều này có một mặt thực tế. Máy đo không cần biết tín hiệu thưa trong cơ sở nào. Cơ sở chỉ xuất hiện trong phép tính sau đó. Nếu sang năm có người tìm ra một cơ sở tốt hơn, ta có thể dùng lại dữ liệu cũ.

::: check chk:cpsr-random
1. Vì sao $\mathbb{E} \lVert Ax \rVert^2 = \lVert x \rVert^2$ với cả hai loại ma trận ngẫu nhiên?
2. Vế phải của @eq:cpsr-rows tăng bao nhiêu nếu ta thay $\eta = 0.01$ bằng $\eta = 10^{-6}$, với $\delta = \frac13$?
3. Ta đo $f = Bx$ bằng $m$ hàng đầu của $B^{\mathsf T}$. Những vectơ thưa $x$ nào bị mất?
:::
