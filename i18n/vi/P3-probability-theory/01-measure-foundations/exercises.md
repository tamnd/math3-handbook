---
title: Bài tập
source: content/P3-probability-theory/01-measure-foundations/exercises.md
source_hash: "9f6b0013"
translator: agent
reviewed_by: ""
---

::: exercise exr:pspace-two-tosses {level=1}
Tìm phân phối của cặp $(d_1, d_2)$ gồm hai lần tung đầu tiên trong từng mô hình của ba mô hình ở Mục 1.1. Trong mô hình chữ số nhị phân, viết mỗi biến cố trong bốn biến cố $\{ d_1 = a, d_2 = b \}$ thành một khoảng của $[0, 1)$. Sau đó tìm phân phối của $d_1 + d_2$.
:::

::: exercise exr:pspace-sigma-heads {level=1}
Tung một đồng xu hai lần, với $\Omega = \{ HH, HT, TH, TT \}$, và gọi $X$ là số mặt ngửa. Liệt kê các ô và các biến cố của $\sigma(X)$. Biến cố “lần tung đầu tiên ra mặt ngửa” có thuộc $\sigma(X)$ không? $\mathbf{1}\{X = 1\}$ có phải là một hàm của $X$ không?
:::

::: exercise exr:pspace-mixture-cdf {level=1}
Cho $F_1, F_2, F_3$ là các hàm phân phối và $p_1, p_2, p_3 \ge 0$ với $p_1 + p_2 + p_3 = 1$.

1. Chứng minh rằng $F = p_1 F_1 + p_2 F_2 + p_3 F_3$ là một hàm phân phối. Nếu $X_i$ có phân phối $F_i$, chứng minh rằng $\mathbb{E}[g(X)] = \sum_i p_i \mathbb{E}[g(X_i)]$ với $X$ có phân phối $F$ và với mọi hàm Borel bị chặn $g$, hoặc mọi $g \ge 0$.
2. Với phân phối hỗn hợp của Mục 1.5, tìm $F(1.5)$, $F(2.5)$, trung bình và phương sai.
:::

::: exercise exr:pspace-function-measurable {level=2}
Cho $X$ là một biến ngẫu nhiên và $g \colon \mathbb{R} \to \mathbb{R}$ là một hàm Borel.

1. Chứng minh rằng $\sigma(g(X)) \subseteq \sigma(X)$.
2. Chứng minh rằng đẳng thức xảy ra nếu $g$ là đơn ánh và $g^{-1}$ là hàm Borel trên tập giá trị của $g$.
3. Cho một hàm Borel $g$ không phải là đơn ánh, và một $X$, sao cho $\sigma(g(X)) = \sigma(X)$.
:::

::: exercise exr:pspace-intervals {level=2}
Cho $\mu$ và $\nu$ là các độ đo xác suất trên các tập Borel của $\mathbb{R}$ với $\mu((a, b]) = \nu((a, b])$ với mọi $a < b$. Chứng minh rằng $\mu = \nu$. Nếu chúng chỉ bằng nhau trên các khoảng $(a, b]$ với $a$ và $b$ hữu tỉ thì có đủ không? Nếu chúng bằng nhau trên các khoảng $(a, a + 1]$ với mọi $a$ thực thì có đủ không?
:::

::: exercise exr:pspace-exp-quantile {level=2}
Cho $F(x) = 1 - e^{-\lambda x}$ với $x \ge 0$, trong đó $\lambda > 0$.

1. Tìm $F^{-1}$, và chứng minh rằng $-\lambda^{-1} \log U$ có phân phối $F$ khi $U$ có phân phối đều trên $(0, 1)$.
2. Chứng minh rằng $\lceil -\lambda^{-1} \log U \rceil$ có phân phối hình học, và tìm tham số của nó.
3. Một chương trình dùng $-\log(1 - U)$ với $U$ lấy từ một bộ sinh có thể trả về $0$ nhưng không bao giờ trả về $1$. Trong hai công thức, công thức nào an toàn?
:::

::: exercise exr:pspace-cantor-no-density {level=2}
Cho $C$ có phân phối Cantor, với hàm phân phối $G$.

1. Với mỗi $\varepsilon > 0$, tìm một hợp hữu hạn các khoảng có tổng độ dài nhỏ hơn $\varepsilon$ và có xác suất $1$ theo phân phối Cantor. Từ @def:pspace-singular-law, chứng minh rằng phân phối này không liên tục tuyệt đối.
2. Chứng minh rằng $G(3^{-k}) = 2^{-k}$. Suy ra không có hằng số $L$ nào để $|G(x) - G(y)| \le L |x - y|$ với mọi $x, y$, nên phân phối này không có hàm mật độ bị chặn.
3. Từ tính liên tục của $G$, chứng minh rằng $\mathbb{P}(C = x) = 0$ với mỗi $x$.
:::

::: exercise exr:pspace-limits-measurable {level=2}
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên.

1. Chứng minh rằng $\sup_n X_n$ và $\limsup_n X_n$ là các biến ngẫu nhiên nhận giá trị trong $[-\infty, \infty]$.
2. Gọi $T(\omega)$ là $n$ nhỏ nhất với $X_n(\omega) > 0$, và đặt $T(\omega) = \infty$ nếu không có số nào như vậy. Chứng minh rằng $T$ là một biến ngẫu nhiên nhận giá trị trong $\{1, 2, \ldots, \infty\}$.
3. Chứng minh rằng $X_T$, được đặt bằng $0$ trên $\{ T = \infty \}$, là một biến ngẫu nhiên.
:::

::: exercise exr:pspace-cantor-self-similar {level=2}
Cho $C$ có phân phối Cantor.

1. Chứng minh rằng phân phối của $C$ là $\tfrac12 \mu_0 + \tfrac12 \mu_1$, trong đó $\mu_0$ là phân phối của $C/3$ và $\mu_1$ là phân phối của $(2 + C)/3$.
2. Dùng phần 1 để tìm $\mathbb{E}[C]$ và $\mathbb{E}[C^2]$ mà không cần chuỗi, và kiểm tra rằng $\operatorname{Var}(C) = 1/8$.
3. Tìm $\mathbb{E}[C^3]$ theo cùng cách đó.
:::

::: exercise exr:pspace-completion {level=2}
Giả sử $(\Omega, \mathcal{F}, \mathbb{P})$ đầy đủ. Cho $X$ là một biến ngẫu nhiên và $Y \colon \Omega \to \mathbb{R}$ là một ánh xạ với $Y = X$ bên ngoài một biến cố không đáng kể. Chứng minh rằng $Y$ là một biến ngẫu nhiên. Sau đó cho $\Omega = \{1, 2, 3\}$, $\mathcal{F} = \{ \emptyset, \{1\}, \{2, 3\}, \Omega \}$ và $\mathbb{P}(\{1\}) = 1$. Tìm một ánh xạ $Y$ bằng $X = 0$ bên ngoài một biến cố không đáng kể nhưng không phải là một biến ngẫu nhiên.
:::

::: exercise exr:pspace-doob-dynkin-vector {level=3}
Chứng minh @thm:pspace-doob-dynkin cho $Y$ nhận giá trị trong $\mathbb{R}^n$: nếu mỗi tọa độ của $Y$ là $\sigma(X)$-đo được, thì $Y = g(X)$ với $g \colon E \to \mathbb{R}^n$ đo được. Sau đó cho $X$ và $Y$ là các biến ngẫu nhiên với $\sigma(Y) = \sigma(X)$. Chứng minh rằng $Y = g(X)$ và $X = h(Y)$ với các hàm Borel $g$ và $h$. Hàm $g$ có nhất thiết là đơn ánh trên toàn bộ $\mathbb{R}$ không?
:::

::: exercise exr:pspace-decomposition-unique {level=3}
Chứng minh phần duy nhất của @thm:pspace-lebesgue-decomposition-law. Giả sử $\mu_d + \mu_{ac} + \mu_{sc} = \mu_d' + \mu_{ac}' + \mu_{sc}'$, với các phần thuộc ba loại.

1. Chứng minh rằng $\mu_d = \mu_d'$, bằng cách xét các nguyên tử của hai vế.
2. Cho $N$ và $N'$ là các tập có độ đo không mà $\mu_{sc}$ và $\mu_{sc}'$ tập trung trên đó. So sánh hai vế trên các tập con Borel của $N \cup N'$ và của phần bù của nó. Chứng minh rằng $\mu_{sc} = \mu_{sc}'$ và $\mu_{ac} = \mu_{ac}'$.
:::

::: exercise exr:pspace-cylinder-sigma {level=3}
Cho $\Omega = \{0, 1\}^{\mathbb{N}}$ với σ-đại số tích $\mathcal{C}$, sinh bởi các tập trụ.

1. Chứng minh rằng các tập trụ cùng với tập rỗng tạo thành một π-hệ.
2. Cho $\mathbb{P}$ và $\mathbb{Q}$ là các độ đo xác suất trên $\mathcal{C}$ bằng nhau trên mọi tập trụ. Chứng minh rằng $\mathbb{P} = \mathbb{Q}$.
3. Cho $D \colon [0, 1) \to \Omega$ là ánh xạ biến mỗi số thành dãy chữ số nhị phân của nó. Chứng minh rằng một tập $A \subseteq \Omega$ thuộc $\mathcal{C}$ khi và chỉ khi $D^{-1}(A)$ là một tập Borel. Gợi ý: $D$ là một song ánh từ $[0, 1)$ lên tập $\Omega'$ gồm các dãy không kết thúc bằng toàn chữ số một, và $\Omega \setminus \Omega'$ đếm được.
:::

::: exercise exr:pspace-flip-vitali {level=3}
Cho $\Omega = \{0, 1\}^{\mathbb{N}}$. Với một tập hữu hạn $J \subseteq \mathbb{N}$, gọi $\phi_J$ là ánh xạ lật các tọa độ trong $J$. Chứng minh rằng không có độ đo xác suất $\mathbb{P}$ nào trên mọi tập con của $\Omega$ thỏa $\mathbb{P}(\phi_J(A)) = \mathbb{P}(A)$ với mọi $A$ và mọi $J$ hữu hạn. Gợi ý: gọi hai dãy là tương đương khi chúng chỉ khác nhau tại hữu hạn vị trí, và làm theo lập luận Vitali của P1, @thm:no-uniform-all-subsets.
:::

::: exercise exr:pspace-kolmogorov-grundbegriffe {level=4 source=kolmogorov1933}
Đọc Chương 1 và Chương 2 trong cuốn *Grundbegriffe der Wahrscheinlichkeitsrechnung* năm 1933 của Kolmogorov. Chương 1 đưa ra các tiên đề cho một trường hữu hạn các biến cố, và Chương 2 thêm tiên đề liên tục. Chứng minh rằng, với một xác suất trên một trường các tập, tiên đề liên tục tương đương với tính cộng tính đếm được. Giải thích vì sao Kolmogorov cần một σ-đại số, chứ không chỉ một trường, để nói về các biến ngẫu nhiên của một dãy vô hạn phép thử.
:::

::: exercise exr:pspace-borel-block {level=4 source=borel1909}
Năm 1909, Borel chứng minh rằng hầu hết mọi số trong $[0, 1)$ đều chuẩn tắc trong cơ số $2$: mỗi khối $k$ chữ số xuất hiện với tần suất giới hạn $2^{-k}$. Hãy chứng minh trường hợp khối $1$, tức là luật mạnh cho các chữ số, bằng một chặn mômen bậc bốn và bổ đề thứ nhất của Borel và Cantelli như trong P1, Chương 10. Sau đó mở rộng chứng minh cho khối $11$, khi các biến chỉ thị của khối tại các vị trí $j$ và $j + 1$ không độc lập. Gợi ý: chia các vị trí thành các vị trí chẵn và các vị trí lẻ.
:::

::: exercise exr:pspace-cantor-compute {level=2 compute=true}
Bộ lấy mẫu của @alg:pspace-cantor dùng $k$ lần tung, nên nó lấy mẫu từ một phân phối rời rạc có $2^k$ nguyên tử. Dùng `CantorSample` và `SupDistance` của `examples/P3/laws` để lấy $n = 100000$ giá trị với $k = 3, 5, 8, 30$. So sánh $D_n$ với $2^{-k}$ và với $1/\sqrt{n}$. Giải thích vì sao $D_n$ không dần tới $0$ khi $n$ tăng mà $k$ cố định, và $k$ phải lớn đến đâu với một mẫu cỡ $n$.
:::

::: exercise exr:pspace-lean {level=2 lean=true}
Trong Mathlib, `MeasurableSpace.comap X inferInstance` là σ-đại số $\sigma(X)$ của một hàm $X \colon \Omega \to \mathbb{R}$, và `Measurable[m] Y` nói rằng $Y$ đo được đối với σ-đại số `m` trên $\Omega$. Hãy chứng minh cả hai chiều của @thm:pspace-doob-dynkin cho các biến thực.

```lean
open MeasureTheory

example {Ω : Type*} (X Y : Ω → ℝ)
    (hY : Measurable[MeasurableSpace.comap X inferInstance] Y) :
    ∃ g : ℝ → ℝ, Measurable g ∧ Y = g ∘ X := by
  sorry

example {Ω : Type*} (X : Ω → ℝ) {g : ℝ → ℝ} (hg : Measurable g) :
    Measurable[MeasurableSpace.comap X inferInstance] (g ∘ X) := by
  sorry
```
:::
