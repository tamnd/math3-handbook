---
title: Ánh xạ đo được
source: content/N6-measure/04-measurable-functions/01-mfn-measurable.md
source_hash: "9a10935c"
translator: agent
reviewed_by: ""
---

Để đo các bậc của hàm bậc thang trong @fig:mfn-opening, ta phải đo được các tập mà trên đó $f$ nằm giữa hai độ cao. Mục này đòi hỏi điều đó, và chỉ ra rằng chỉ cần vài tập như thế là đủ.

## Một trường hợp cụ thể

Cho $f$ trên $[0, 3)$ nhận giá trị $1$ trên $[0, 1)$, giá trị $3$ trên $[1, 2)$ và giá trị $2$ trên $[2, 3)$. Với một tập độ cao $B$, [[preimage|nghịch ảnh]] $f^{-1}(B) = \{x : f(x) \in B\}$ là hợp của các mảnh có giá trị nằm trong $B$. Vậy $f^{-1}([2, 5]) = [1, 3)$, $f^{-1}(\{1\}) = [0, 1)$ và $f^{-1}((3.5, 4)) = \emptyset$. Mỗi nghịch ảnh là một trong $8$ hợp của ba mảnh, và mỗi nghịch ảnh là một tập Borel.

Các tập $\{f > t\} = f^{-1}((t, \infty))$ thì ít hơn:
$$ \{f > t\} = \begin{cases} [0, 3) & t < 1, \\ [1, 3) & 1 \le t < 2, \\ [1, 2) & 2 \le t < 3, \\ \emptyset & t \ge 3. \end{cases} $$
Chúng không cho trực tiếp mỗi hợp của các mảnh, nhưng các hợp còn lại suy ra được bằng các phép toán tập hợp. Chẳng hạn $f^{-1}(\{1\}) = \{f > 0\} \setminus \{f > 1\}$, và $f^{-1}(\{2\}) = [2, 3) = \{f > 1\} \setminus \{f > 2\}$. Bây giờ ta chứng minh rằng điều này luôn đúng.

## Ánh xạ đo được

::: definition def:mfn-measurable (Ánh xạ đo được)
Cho $(X, \mathcal{A})$ và $(Y, \mathcal{B})$ là các không gian đo được. Một ánh xạ $f : X \to Y$ là một **ánh xạ đo được** nếu $f^{-1}(B) \in \mathcal{A}$ với mọi $B \in \mathcal{B}$. Khi $Y = \mathbb{R}$ với các tập Borel, ta gọi $f$ là một hàm đo được. Khi $X$ là một không gian tôpô với các tập Borel $\mathcal{B}(X)$ của nó và $Y = \mathbb{R}$, ta nói rằng $f$ là **đo được Borel**.
:::

Như vậy tính đo được phụ thuộc vào hai σ-đại số. Nếu σ-đại số trên $X$ là tập lũy thừa thì mọi ánh xạ đều đo được. Nếu nó là $\{\emptyset, X\}$ thì chỉ các hàm thực hằng là đo được. [[indicator-function|Hàm chỉ thị]] $\mathbf{1}_E$ của một tập $E \subseteq X$ đo được khi và chỉ khi $E \in \mathcal{A}$: các nghịch ảnh của nó là $\emptyset$, $E$, $E^c$ và $X$.

Sự kiện mà ta dùng nhiều nhất là nghịch ảnh tôn trọng các phép toán của một σ-đại số:
$$ f^{-1}(Y \setminus B) = X \setminus f^{-1}(B), \qquad f^{-1}\Big(\bigcup_n B_n\Big) = \bigcup_n f^{-1}(B_n) . $$
Do đó với mọi ánh xạ $f : X \to Y$, họ $\{B \subseteq Y : f^{-1}(B) \in \mathcal{A}\}$ là một σ-đại số trên $Y$. Điều này cho ta phép thử mà ta dùng nhiều nhất.

::: proposition prop:mfn-test-sets (Chỉ cần các họ sinh)
Cho $f : X \to Y$ là một ánh xạ giữa các không gian đo được, và cho $\mathcal{B} = \sigma(\mathcal{C})$ với một họ $\mathcal{C}$ các tập con của $Y$. Khi đó $f$ đo được khi và chỉ khi $f^{-1}(C) \in \mathcal{A}$ với mỗi $C \in \mathcal{C}$. Đặc biệt, một hàm $f : X \to \mathbb{R}$ đo được khi và chỉ khi $\{f > t\} \in \mathcal{A}$ với mỗi $t$ hữu tỉ, và điều tương tự đúng khi thay $\{f > t\}$ bằng $\{f \ge t\}$, $\{f < t\}$ hoặc $\{f \le t\}$.
:::

::: proof
Họ $\mathcal{D} = \{B : f^{-1}(B) \in \mathcal{A}\}$ là một σ-đại số trên $Y$. Nếu nó chứa $\mathcal{C}$ thì nó chứa $\sigma(\mathcal{C}) = \mathcal{B}$ theo @def:salg-generated. Với các hàm thực, các nửa đường thẳng $(-\infty, t]$ với $t$ hữu tỉ sinh ra $\mathcal{B}(\mathbb{R})$ theo @prop:salg-borel-generators. Các phần bù $(t, \infty)$ của chúng sinh ra cùng σ-đại số đó. Vậy các tập $\{f > t\}$ là đủ, và các tập $\{f \le t\}$ cũng vậy. Với hai dạng còn lại, chú ý rằng $\{f \ge t\} = \bigcap_{k} \{f > t - 1/k\}$ và $\{f < t\} = \{f \ge t\}^c$, và ngược lại $\{f > t\} = \bigcup_k \{f \ge t + 1/k\}$.
:::

@fig:mfn-preimage minh họa phép thử cho một hàm hai biến. Tập $\{f > t\}$ là phần của mặt phẳng mà phía trên nó đồ thị nằm cao hơn độ cao $t$. Với $f$ liên tục, đó là miền mở bên trong một đường mức.

::: figure fig:mfn-preimage {fig=n6-mfn-preimage width=0.95}
Trái: đồ thị của $f(x, y) = e^{-(x^2 + 2y^2)} + 0.6 e^{-((x - 1.8)^2 + y^2)/0.3}$ dọc theo đường thẳng $y = 0$, bị cắt bởi độ cao $t = 0.5$. Phải: tập $\{f > 0.5\}$ trong mặt phẳng, phần bên trong của đường mức $f = 0.5$, ở đây gồm hai mảnh.
:::

## Hàm liên tục và hàm đơn điệu

::: proposition prop:mfn-continuous-borel (Ánh xạ liên tục là đo được Borel)
Cho $X$ và $Y$ là các không gian tôpô với các σ-đại số Borel của chúng. Mọi ánh xạ liên tục $f : X \to Y$ đều đo được. Mọi hàm đơn điệu $f : \mathbb{R} \to \mathbb{R}$ đều đo được Borel.
:::

::: proof
Với một tập mở $U \subseteq Y$, nghịch ảnh $f^{-1}(U)$ mở trong $X$, nên nó là một tập Borel. Các tập mở sinh ra $\mathcal{B}(Y)$, nên @prop:mfn-test-sets áp dụng được. Nếu $f$ tăng và $f(x) > t$ thì $f(y) > t$ với mọi $y \ge x$. Vậy $\{f > t\}$ là tập rỗng, toàn bộ $\mathbb{R}$, hoặc một nửa đường thẳng $(a, \infty)$ hay $[a, \infty)$. Mỗi tập này là một tập Borel. Với $f$ giảm, hãy dùng $-f$, các tập $\{-f > t\} = \{f < -t\}$ của nó cho ta khẳng định theo cùng phép thử.
:::

Vậy các [[continuous-function|hàm liên tục]] của N1 là đo được Borel. Một hàm tăng có thể nhảy tại vô hạn điểm mà vẫn đo được Borel.

Các ánh xạ đo được hợp thành được như các ánh xạ liên tục.

::: proposition prop:mfn-composition (Hàm hợp)
Cho $f : X \to Y$ và $g : Y \to Z$ là các ánh xạ đo được giữa các không gian đo được. Khi đó $g \circ f : X \to Z$ đo được. Đặc biệt, nếu $f : X \to \mathbb{R}$ đo được và $g : \mathbb{R} \to \mathbb{R}$ đo được Borel thì $g \circ f$ đo được.
:::

::: proof
Với một tập đo được $C \subseteq Z$, tập $g^{-1}(C)$ đo được trong $Y$, và $(g \circ f)^{-1}(C) = f^{-1}(g^{-1}(C))$ đo được trong $X$.
:::

Vậy $|f|$, $f^2$, $e^f$ và $\arctan f$ đo được khi $f$ đo được.

Các ánh xạ vào $\mathbb{R}^n$ quy về các tọa độ của chúng. Một ánh xạ $F = (f_1, \dots, f_n) : X \to \mathbb{R}^n$ đo được đối với $\mathcal{B}(\mathbb{R}^n)$ khi và chỉ khi mỗi $f_i$ đo được. Một chiều đúng vì mỗi tọa độ là $f_i = \pi_i \circ F$ với phép chiếu liên tục $\pi_i$. Với chiều kia, các hộp $(a_1, b_1] \times \dots \times (a_n, b_n]$ sinh ra $\mathcal{B}(\mathbb{R}^n)$ theo @prop:salg-dyadic, và $F^{-1}$ của một hộp như vậy là $\bigcap_i \{a_i < f_i \le b_i\}$.

::: check chk:mfn-measurable
1. Cho $X = \{1, 2, 3, 4\}$ với σ-đại số $\{\emptyset, \{1, 2\}, \{3, 4\}, X\}$. Những hàm nào trong các hàm $f = \mathbf{1}_{\{1\}}$, $g = 5 \cdot \mathbf{1}_{\{3, 4\}}$ và $h(x) = x$ là đo được?
2. Tìm các tập $\{f > t\}$ với $f(x) = x^2$ trên $\mathbb{R}$, và kiểm tra rằng mỗi tập là một tập Borel.
3. Cho $E \subseteq \mathbb{R}$ là một tập không phải là tập Borel. Hàm $\mathbf{1}_E$ có đo được Borel không? Còn $\mathbf{1}_E - \mathbf{1}_E$ thì sao?
:::
