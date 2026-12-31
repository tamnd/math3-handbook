---
title: "Các tập và các góc"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/07-dimr-minhash.md
source_hash: "f2f66201"
translator: agent
reviewed_by: ""
---

Hai họ nữa đo độ gần theo những cách khác. Cho $U$ là một tập hữu hạn, và cho $A, B \subseteq U$ khác rỗng. **Độ tương đồng Jaccard** của chúng là
$$ J(A, B) = \frac{\lvert A \cap B \rvert}{\lvert A \cup B \rvert} . $$
Nó bằng $1$ với hai tập bằng nhau và bằng $0$ với hai tập rời nhau. Các văn bản thường được so sánh như các tập gồm các từ của chúng, hoặc gồm các chuỗi vài từ liên tiếp của chúng. Broder và các đồng tác giả đã dùng các tập như vậy để loại các bản gần giống của văn bản khỏi chỉ mục của máy tìm kiếm AltaVista, như Charikar kể lại [@charikar2002].

Rút một thứ tự của $U$ ngẫu nhiên đều trong số $\lvert U \rvert!$ thứ tự. Gọi $h(A)$ là phần tử của $A$ đứng đầu tiên trong thứ tự đó. Phép băm này là **MinHash**, của Broder [@broder1997].

::: proposition prop:dimr-minhash (MinHash) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Với $A, B \subseteq U$ khác rỗng, $\mathbb{P}(h(A) = h(B)) = J(A, B)$.
:::

::: proof
Gọi $m$ là phần tử của $A \cup B$ đứng đầu tiên trong thứ tự. Nếu $m \in A \cap B$, thì $m$ đứng đầu tiên trong $A$ và trong $B$, nên $h(A) = h(B) = m$. Nếu $m \in A$ và $m \notin B$, thì $h(A) = m$, còn $h(B) \in B$ khác $m$; trường hợp $m \in B \setminus A$ cũng như vậy. Vậy $h(A) = h(B)$ khi và chỉ khi $m \in A \cap B$.

Phần tử $m$ có phân phối đều trên $A \cup B$. Quả vậy, cho $u, v \in A \cup B$, và gọi $\tau$ là phép đổi chỗ $u$ và $v$ trong mỗi thứ tự. Khi đó $\tau$ là một song ánh trên các thứ tự, và nó ánh xạ các thứ tự có $m = u$ lên các thứ tự có $m = v$. Mọi thứ tự có cùng xác suất, nên $\mathbb{P}(m = u) = \mathbb{P}(m = v)$. Do đó $\mathbb{P}(m \in A \cap B) = \lvert A \cap B \rvert/\lvert A \cup B \rvert$.
:::

Vậy MinHash là nhạy $(r, cr, 1 - r, 1 - cr)$ với khoảng cách $1 - J$, khi $cr < 1$. Khoảng cách này là một mêtric. Nó đối xứng, và $1 - J(A, B) = 0$ khi và chỉ khi $A = B$. Với bất đẳng thức tam giác, lấy các tập $A, B, C \subseteq U$ khác rỗng và một thứ tự ngẫu nhiên chung cho cả ba tập. Nếu $h(A) \ne h(C)$, thì $h(A) \ne h(B)$ hoặc $h(B) \ne h(C)$. Vậy theo @prop:dimr-minhash và @thm:union-bound, $1 - J(A, C) \le (1 - J(A, B)) + (1 - J(B, C))$. @fig:dimr-minhash cho thấy một thứ tự.

::: figure fig:dimr-minhash {fig=d15-dimr-minhash width=0.85}
MinHash cho $A = \{1, 2, 3, 4, 5\}$ và $B = \{4, 5, 6, 7, 8\}$ trong $U = \{1, \dots, 10\}$, với thứ tự $10, 2, 7, 9, 4, 1, 8, 3, 6, 5$. Phần tử đầu tiên của $A$ là $2$, và phần tử đầu tiên của $B$ là $7$. Phần tử đầu tiên của $A \cup B$ là $2$, và nó không thuộc $A \cap B$, nên hai giá trị băm khác nhau. Ở đây $J(A, B) = 2/8$.
:::

::: example ex:dimr-minhash-six (Mọi thứ tự của tám phần tử)
Cho $U = \{1, \dots, 8\}$, $A = \{1, \dots, 6\}$ và $B = \{3, \dots, 8\}$. Khi đó $A \cap B = \{3, 4, 5, 6\}$, $A \cup B = U$, và $J(A, B) = 1/2$. Chương trình của chúng tôi duyệt cả $8! = 40320$ thứ tự và thấy $h(A) = h(B)$ với $20160$ thứ tự trong số đó, đúng như @prop:dimr-minhash nói.
:::

Tỷ lệ xung đột trên nhiều thứ tự ước lượng $J$. Chúng tôi đã rút $1000$ cặp tập trong $\{1, \dots, 100\}$, với các hợp có từ $10$ tới $40$ phần tử, và $500$ thứ tự ngẫu nhiên cho mỗi cặp, với hạt giống $(2026, 1000)$. Tỷ lệ xung đột khác $J(A, B)$ trung bình $0.0134$ và nhiều nhất $0.0769$. Một thứ tự ngẫu nhiên của một tập $U$ lớn thì tốn kém; Andoni và Indyk nhắc tới công trình của Broder, Charikar, Frieze và Mitzenmacher về các họ thứ tự nhỏ hơn mà vẫn tốt như vậy [@andoniindyk2008].

Với các vectơ, độ gần thường là góc. Cho $x, y \in \mathbb{R}^d$ khác không, với góc $\theta \in [0, \pi]$ cho bởi $\cos\theta = \langle x, y \rangle/(\lVert x \rVert \lVert y \rVert)$. Cho $g$ là một vectơ gồm $d$ số chuẩn tắc độc lập, và đặt $h_g(x) = 1$ nếu $\langle g, x \rangle \ge 0$ và $h_g(x) = 0$ nếu không. Phép băm này là **SimHash**; Charikar đưa ra nó, dựa trên công trình của Goemans và Williamson [@charikar2002].

::: proposition prop:dimr-simhash (SimHash) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Với $x, y \in \mathbb{R}^d$ khác không hợp với nhau góc $\theta$, $\mathbb{P}(h_g(x) \ne h_g(y)) = \theta/\pi$.
:::

::: proof
Theo phần 1 của @prop:lind-gaussian-linear với ma trận $1 \times d$ là $x^{\mathsf T}$, ta có $\langle g, x \rangle \sim \mathcal{N}(0, \lVert x \rVert^2)$, nên $\langle g, x \rangle = 0$ có xác suất $0$, và điều tương tự đúng với $y$. Nếu $y = \lambda x$ với $\lambda > 0$, thì $\theta = 0$ và các dấu luôn trùng nhau. Nếu $\lambda < 0$, thì $\theta = \pi$ và các dấu khác nhau trừ khi $\langle g, x \rangle = 0$, nên chúng khác nhau với xác suất $1$.

Trong trường hợp còn lại, $x$ và $y$ sinh ra một mặt phẳng. Đặt $e_1 = x/\lVert x \rVert$, và gọi $e_2$ là vectơ đơn vị của mặt phẳng này với $\langle e_1, e_2 \rangle = 0$ và $y/\lVert y \rVert = \cos\theta \, e_1 + \sin\theta \, e_2$. Vectơ $W = (\langle g, e_1 \rangle, \langle g, e_2 \rangle)$ bằng $Ag$ với ma trận $A$ cỡ $2 \times d$ có các hàng $e_1$ và $e_2$. Vì $AA^{\mathsf T} = I_2$, phần 1 của @prop:lind-gaussian-linear cho $W \sim \mathcal{N}(0, I_2)$. Theo @prop:lind-uncorrelated-independent, các tọa độ của nó độc lập và chuẩn tắc. Viết $W = R(\cos\Phi, \sin\Phi)$ trong tọa độ cực. Theo @ex:jd-polar-normal, $\Phi$ có phân phối đều trên $(0, 2\pi)$. Bây giờ
$$ \langle g, x \rangle = \lVert x \rVert R \cos\Phi ,
    \qquad \langle g, y \rangle
    = \lVert y \rVert R \cos(\Phi - \theta) . $$
Vậy $h_g(x) = 1$ khi $\Phi$ nằm trong một nửa đường tròn các góc, và $h_g(y) = 1$ khi $\Phi$ nằm trong cùng nửa đường tròn đó sau khi quay một góc $\theta$. Không kể các điểm mút, hai nửa đường tròn khác nhau trên hai cung, mỗi cung có độ dài $\theta$. Vậy các dấu khác nhau với xác suất $2\theta/(2\pi) = \theta/\pi$.
:::

@fig:dimr-simhash cho thấy hai nửa đường tròn. Với $x$ và $y$ hợp với nhau góc $60$ độ trong $\mathbb{R}^{50}$, $100000$ lần rút $g$ với hạt giống $(2026, 60)$ cho hai giá trị băm khác nhau ở một tỷ lệ $0.3340$ số lần rút (khoảng tin cậy $95\%$ là $\pm 0.003$), so với $1/3$. Ước lượng bằng $\pi$ nhân với tỷ lệ các giá trị băm khác nhau cho góc (@exr:dimr-angle-estimate).

::: figure fig:dimr-simhash {fig=d15-dimr-simhash width=0.6}
SimHash trong mặt phẳng của $x$ và $y$, hợp với nhau góc $\theta$. Một hướng ngẫu nhiên $g$ cho $h_g(x) = 1$ khi $g$ nằm trong nửa mặt phẳng của $x$, và cho $h_g(y) = 1$ khi $g$ nằm trong nửa mặt phẳng của $y$. Hai giá trị băm khác nhau khi $g$ nằm trong một trong hai hình quạt được tô bóng có góc $\theta$.
:::

::: check chk:dimr-minhash

1. $J(\{1, 2\}, \{2, 3\})$ bằng bao nhiêu?
2. Hai vectơ trực giao nhận các giá trị SimHash khác nhau với xác suất bao nhiêu?
:::
