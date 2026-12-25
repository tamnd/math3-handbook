---
title: "Các ma trận gần như giữ nguyên độ dài"
source: content/C6-signal-processing/10-compressed-sensing/03-cpsr-isometry.md
source_hash: "d9cbc161"
translator: agent
reviewed_by: ""
---

Giả sử hai vectơ $k$-thưa khác nhau $x$ và $z$ có dữ liệu gần như giống nhau. Khi đó không phương pháp nào phân biệt được chúng khi có nhiễu. Hiệu của chúng là $2k$-thưa. Vậy một ma trận tốt không được làm cho một vectơ thưa ngắn đi nhiều, và để cho tiện ta cũng yêu cầu nó không làm vectơ dài ra nhiều.

::: definition def:cpsr-isometry (Hằng số đẳng cự hạn chế)
Cho $A$ là một ma trận $m \times N$ và $1 \le k \le N$. **Hằng số đẳng cự hạn chế** $\delta_k$ của $A$ là số nhỏ nhất $\delta \ge 0$ sao cho
$$ (1 - \delta) \lVert x \rVert^2 \le \lVert Ax \rVert^2 \le (1 + \delta) \lVert x \rVert^2 \quad \text{với mọi vectơ } k\text{-thưa } x \in \mathbb{K}^N . $$ {#eq:cpsr-isometry}
Ta nói $A$ có **tính chất đẳng cự hạn chế** cấp $k$ khi $\delta_k$ nhỏ hơn một cận được cho bởi ngữ cảnh.
:::

::: lean def:cpsr-isometry
:::

Một ánh xạ tuyến tính thỏa mãn @eq:cpsr-isometry với $\delta = 0$ cho mọi $x$ là một phép đẳng cự. Nó có không gian null $\{0\}$, nên điều này không thể xảy ra khi $m < N$. Điều kiện ở đây chỉ dành cho các $x$ thưa, vì thế có từ *hạn chế*. Các hằng số không giảm khi cấp tăng: $\delta_1 \le \delta_2 \le \dots \le \delta_N$. Hằng số đầu tiên, $\delta_1$, so sánh bình phương chuẩn của các cột với $1$. Nếu $\delta_{2k} < 1$, thì hai vectơ $k$-thưa khác nhau không bao giờ có cùng dữ liệu (@exr:cpsr-injective).

Với một tập $S$ gồm $k$ chỉ số, cho $A_S$ gồm các cột có chỉ số trong $S$. Với các vectơ khác không $x$ có giá trong $S$, thương $\frac{\lVert A x \rVert^2}{\lVert x \rVert^2}$ là thương Rayleigh của ma trận $A_S^* A_S$. Vậy nó chạy từ trị riêng nhỏ nhất đến trị riêng lớn nhất của ma trận này (@thm:rayleigh cho các ma trận thực, và @eq:man-rayleigh-average cho các ma trận phức). Do đó $\delta_k$ là khoảng cách lớn nhất đến $1$ của một trị riêng của các ma trận $A_S^* A_S$ với $|S| = k$.

::: example ex:cpsr-tetrahedron (Một ma trận có 3 hàng và 4 cột)
Cho
$$ A = \frac{1}{\sqrt3} \begin{pmatrix} 1 & 1 & -1 & -1 \\ 1 & -1 & 1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix} . $$
Các cột là các vectơ đơn vị từ tâm của một tứ diện đều đến các đỉnh của nó. Tích vô hướng của hai cột khác nhau là $-\frac13$, nên $\delta_1 = 0$ và $\mu = \frac13$. Với một tập $S$ gồm $s$ cột, $A_S^{\mathsf T} A_S = \frac43 I - \frac13 J$, trong đó mọi phần tử của $J$ là $1$. Các trị riêng của nó là $\frac43 - \frac s3$ với vectơ $(1, \dots, 1)$ và $\frac43$ với các vectơ trực giao với vectơ này.

Với $s = 2$ chúng là $\frac23$ và $\frac43$, nên $\delta_2 = \frac13$. Với $s = 3$ chúng là $\frac13$ và $\frac43$, nên $\delta_3 = \frac23$. Với $s = 4$ trị riêng $0$ xuất hiện, và $\delta_4 = 1$. Trong mọi ma trận có số hàng ít hơn số cột, trị riêng $0$ xuất hiện tại $s = N$, nên $\delta_N \ge 1$.
:::

Trong ví dụ, $\delta_k = (k - 1)\mu$. Nói chung số này là một cận trên.

::: proposition prop:cpsr-coherence (Hằng số đẳng cự và độ kết hợp) {lean="none: the bound on the isometry constant needs the Gershgorin bound for the Gram matrix of the columns on a support, which Mathlib does not give in this form"}
Cho các cột của $A$ có chuẩn $1$, và cho $\mu$ là số lớn nhất trong các số $|\langle a_i, a_j \rangle|$ với $i \ne j$. Khi đó $\delta_k \le (k - 1) \mu$.
:::

Ý tưởng là khai triển $\lVert Ax \rVert^2 = \sum_{i,j} \overline{x_i} x_j \langle a_i, a_j \rangle$. Các số hạng với $i = j$ cho $\lVert x \rVert^2$, và các số hạng còn lại có độ lớn không quá $\mu |x_i| |x_j|$. @exr:cpsr-coherence hỏi chứng minh.

Theo cận Welch (@prop:sprs-welch), độ kết hợp có cỡ ít nhất là $\frac{1}{\sqrt m}$ khi $N \ge 2m$. Vậy mệnh đề này chỉ có thể chứng minh $\delta_{2k} < \frac13$ với $k$ đến cỡ $\sqrt m$. Các ma trận ngẫu nhiên tốt hơn nhiều, nhưng người ta chứng minh điều đó bằng cách khác.

## Các ảnh gần như trực giao

Một phép đẳng cự giữ nguyên cả tích vô hướng lẫn độ dài. Một ma trận có hằng số đẳng cự nhỏ gần như giữ nguyên tích vô hướng của các vectơ thưa.

::: lemma lem:cpsr-disjoint (Tích vô hướng của các vectơ thưa) {lean="none: the bound for products of sparse vectors needs the polarization identity with the isometry constant on the union of the supports, which has no short proof from Mathlib"}
Cho $u, v \in \mathbb{K}^N$, và giả sử $\operatorname{supp} u \cup \operatorname{supp} v$ có nhiều nhất $t$ phần tử. Khi đó
$$ |\langle Au, Av \rangle - \langle u, v \rangle| \le \delta_t \lVert u \rVert \lVert v \rVert . $$ {#eq:cpsr-products}
Nói riêng, nếu $u$ và $v$ có các giá rời nhau gồm $r$ và $s$ phần tử, thì $|\langle Au, Av \rangle| \le \delta_{r+s} \lVert u \rVert \lVert v \rVert$.
:::

Chứng minh viết tích vô hướng của hai vectơ theo bình phương chuẩn của tổng và hiệu của chúng, rồi áp dụng @eq:cpsr-isometry cho cả hai (@exr:cpsr-disjoint).

## Các thí nghiệm nói gì

Ta không thể tính $\delta_8$ của một ma trận có $256$ cột từ định nghĩa, vì có $\binom{256}{8} \approx 4.1 \cdot 10^{14}$ tập $S$. Một phép tìm ngẫu nhiên cho các cận dưới. @fig:cpsr-isometry vẽ các trị riêng nhỏ nhất và lớn nhất của $A_S^{\mathsf T} A_S$ với $1000$ tập ngẫu nhiên $S$. Ma trận có $64$ hàng thuộc cùng loại với ma trận của @ex:cpsr-vector, nhưng có các phần tử ngẫu nhiên khác. Nó kéo dài một số vectơ $8$-thưa, làm bình phương chuẩn tăng $2.09$ lần. Vậy $\delta_8 \ge 1.09$ với ma trận này. Với $128$ hàng, phép tìm cho $\delta_8 \ge 0.77$.

::: figure fig:cpsr-isometry {fig=c6-cpsr-isometry width=0.85}
Trị riêng lớn nhất và trị riêng nhỏ nhất của $A_S^{\mathsf T} A_S$ với $1000$ tập ngẫu nhiên $S$ gồm $8$ cột, mỗi loại được xếp theo độ lớn. Các ma trận có $256$ cột và $m$ hàng gồm các phần tử độc lập có phân phối chuẩn với phương sai $\frac1m$.
:::

Với ma trận của @ex:cpsr-vector, một phép tìm như vậy cho $\delta_8 \ge 1.1$, thế mà theo đuổi cơ sở vẫn tìm ra vectơ xuyên suốt từ $64$ phép đo của nó. Tính chất này đòi hỏi nhiều hơn một vectơ tốt: nó phải đúng với tập $S$ xấu nhất. Ta sẽ thấy rằng nó là một điều kiện đủ mà ta chứng minh được, và các thí nghiệm thành công từ rất lâu trước khi nó đúng.

::: check chk:cpsr-isometry
1. $\delta_1$ là bao nhiêu nếu các cột của $A$ có chuẩn $1$, $1$ và $\frac12$?
2. Cho $c > 0$. Các trị riêng của $A_S^* A_S$ thay đổi thế nào khi ta thay $A$ bằng $cA$? Tính chất không gian null có thay đổi không?
3. Ma trận $A$ có $\delta_{2k} = 0.1$, còn $x$ và $z$ là $k$-thưa với $\lVert Ax - Az \rVert \le 0.01$. $\lVert x - z \rVert$ có thể lớn đến đâu?
:::
