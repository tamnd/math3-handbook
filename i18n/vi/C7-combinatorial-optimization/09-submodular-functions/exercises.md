---
title: "Bài tập"
source: content/C7-combinatorial-optimization/09-submodular-functions/exercises.md
source_hash: "ea7d0f36"
translator: agent
reviewed_by: ""
---

::: exercise exr:subm-three-elements {level=1}
Hai hàm trên các tập con của $\{1, 2, 3\}$ có các giá trị sau. Hàm nào dưới môđun?

| $S$ | $\emptyset$ | 1 | 2 | 12 | 3 | 13 | 23 | 123 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f(S)$ | 0 | 3 | 2 | 4 | 2 | 4 | 3 | 4 |
| $g(S)$ | 0 | 2 | 2 | 3 | 2 | 3 | 3 | 5 |
:::

::: exercise exr:subm-concave-size {level=1}
Cho $g(0), \dots, g(n)$ là các số với $n \ge 1$, và cho $f(S) = g(\lvert S \rvert)$ với $S \subseteq \{1, \dots, n\}$. Chứng minh rằng $f$ dưới môđun khi và chỉ khi các hiệu $g(i + 1) - g(i)$ không bao giờ tăng.
:::

::: exercise exr:subm-two-corners {level=1}
Cho $f$ có các giá trị $0, a, b, c$ trên $\emptyset$, 1, 2, 12, với $a + b \ge c$. Tìm các góc của $B(f)$, và vẽ $B(f)$ với $a = 2$, $b = 1$, $c = 0$. Khi nào chỉ có một góc?
:::

::: exercise exr:subm-extension-size {level=1}
Tìm mở rộng Lovász của $f(S) = \lvert S \rvert$ và của $f(S) = \min(1, \lvert S \rvert)$.
:::

::: exercise exr:subm-minimizers {level=2}
Cho $S$ và $T$ là hai tập có giá trị nhỏ nhất của một hàm dưới môđun $f$. Chứng minh rằng $S \cup T$ và $S \cap T$ cũng có giá trị nhỏ nhất.
:::

::: exercise exr:subm-entropy {level=2}
Cho $X_e$ với $e \in E$ là các biến ngẫu nhiên có hữu hạn giá trị trên cùng một không gian xác suất. Chứng minh rằng entropy $H(S)$ của @ex:subm-families là dưới môđun, với $H(\emptyset) = 0$. Hãy dùng $\log t \le t - 1$.
:::

::: exercise exr:subm-largest-entries {level=2}
Cho $1 \le k \le n$, và gọi $s_k(w)$ là tổng của $k$ tọa độ lớn nhất của $w \in \mathbb{R}^n$. Chứng minh rằng $s_k$ là mở rộng Lovász của một hàm dưới môđun. Từ đó suy ra rằng $s_k$ lồi, và viết nó thành giá trị lớn nhất của các hàm tuyến tính.
:::

::: exercise exr:subm-uniform {level=2}
Cho $f(S) = \min(r, \lvert S \rvert)$ trên một tập $E$ có $n$ phần tử, trong đó $1 \le r \le n$ là các số nguyên. Mô tả $B(f)$ chỉ bằng một vài bất đẳng thức. Tìm các góc và điểm có chuẩn nhỏ nhất của nó.
:::

::: exercise exr:subm-matroid-base {level=2}
Cho $r$ là hàm hạng của một matroid trên $E$. Chứng minh rằng $B(r)$ là bao lồi của các vectơ $\chi^B$ của các cơ sở $B$.
:::

::: exercise exr:subm-symmetric {level=2}
Một hàm là *đối xứng* nếu $f(S) = f(E \setminus S)$ với mọi $S$. Chứng minh rằng $f(S) \ge f(\emptyset)$ với một hàm dưới môđun đối xứng $f$. Câu hỏi nào về một hàm $f$ như vậy vẫn còn đáng quan tâm?
:::

::: exercise exr:subm-pair-order {level=2}
Một đồ thị trên các đỉnh 1, 2, 3, 4 có các cạnh 12, 23, 34, 14 và 13 với các khả năng thông qua 3, 2, 4, 1 và 2. Gọi $f(S)$ là khả năng thông qua của lát cắt của $S$. Sắp thứ tự các đỉnh như sau. Bắt đầu với $v_1 = 1$ và $W_1 = \{v_1\}$. Với $i \ge 2$, cho $v_i$ là một đỉnh $v \notin W_{i-1}$ có $f(W_{i-1} + v) - f(\{v\})$ nhỏ nhất, và đặt $W_i = W_{i-1} + v_i$. Tìm thứ tự này. Kiểm tra rằng $\{v_4\}$ là một lát cắt nhỏ nhất giữa $v_3$ và $v_4$. Trong Mục 4.8, đây là thứ tự nào?
:::

::: exercise exr:subm-costs {level=2}
Cho $f$ đơn điệu và dưới môđun với $f(\emptyset) = 0$. Mỗi $e$ có một chi phí $c_e > 0$, và ta được chi nhiều nhất $b$, trong đó mọi $c_e \le b$. Bắt đầu với $S = \emptyset$. Lấy một phần tử có thương của giá trị tăng thêm và chi phí lớn nhất, thêm nó vào nếu ngân sách cho phép, bỏ nó đi nếu không, và lặp lại với các phần tử còn lại. So sánh kết quả với phần tử đơn lẻ tốt nhất, và trả về cái tốt hơn. Chứng minh rằng cách này đạt ít nhất $\tfrac12 (1 - \tfrac1e)$ giá trị tối ưu. Vì sao cần phần tử đơn lẻ?
:::

::: exercise exr:subm-lattice {level=3}
Cho $\mathcal{F}$ là một họ các tập con khác rỗng của $E$ sao cho $S \cup T$ và $S \cap T$ thuộc $\mathcal{F}$ với mọi $S, T \in \mathcal{F}$ có $S \cap T \neq \emptyset$. Với các cặp này, cho $f : \mathcal{F} \to \mathbb{R}$ thỏa mãn $f(S) + f(T) \ge f(S \cup T) + f(S \cap T)$. Cho $\mathcal{L}$ gồm $\emptyset$ và mọi hợp của các phần tử rời nhau của $\mathcal{F}$. Với $S \in \mathcal{L}$, gọi $g(S)$ là tổng $\sum_i f(S_i)$ nhỏ nhất trên mọi phân hoạch của $S$ thành các phần tử $S_i$ của $\mathcal{F}$, và $g(\emptyset) = 0$.

1. Chứng minh rằng $\mathcal{L}$ đóng với phép hợp và phép giao, và $g$ dưới môđun trên $\mathcal{L}$.
2. Cho $E$ là tập cạnh của một đồ thị, và cho $f(F)$ là số các đầu của những cạnh trong $F$, trừ đi 1, với $F \neq \emptyset$. Khi đó $g$ là gì?
:::

::: exercise exr:subm-random-quarter {level=3}
Cho $f \ge 0$ là một hàm dưới môđun không nhất thiết đơn điệu. Một tập ngẫu nhiên $R$ chứa mỗi $e \in E$ với xác suất $\tfrac12$, một cách độc lập.

1. Cho $h$ dưới môđun trên các tập con của $A$, và cho $A(p)$ chứa mỗi phần tử của $A$ với xác suất $p$, một cách độc lập. Chứng minh rằng trung bình của $h(A(p))$ ít nhất là $(1 - p) h(\emptyset) + p \, h(A)$.
2. Chứng minh rằng trung bình của $f(R)$ ít nhất là $\tfrac14 \max f$, và không thể thay $\tfrac14$ bằng một số lớn hơn.
:::

::: exercise exr:subm-orientation {level=3}
Cho $G = (V, E)$ là một đồ thị, và cho mỗi đỉnh $v$ một số nguyên $d(v) \ge 0$. Chứng minh rằng có thể định hướng các cạnh sao cho có đúng $d(v)$ cung đi vào mỗi $v$ khi và chỉ khi $d(V) = \lvert E \rvert$ và $d(U) \ge \lvert E[U] \rvert$ với mọi $U \subseteq V$, trong đó $E[U]$ gồm các cạnh có cả hai đầu trong $U$. Các vectơ $d$ này thuộc đa diện cơ sở nào?
:::

::: exercise exr:subm-queyranne {level=4 source=queyranne1998}
Cho $f$ là một hàm dưới môđun đối xứng trên các tập con của $E$ có $n \ge 2$ phần tử. Ta tìm một tập $S$ có giá trị nhỏ nhất với $\emptyset \neq S \neq E$. Sắp thứ tự các phần tử như trong @exr:subm-pair-order: $v_1$ tùy ý, và $v_i$ có $f(W_{i-1} + v) - f(\{v\})$ nhỏ nhất.

1. Với các tập rời nhau, đặt $h(S, T) = f(S) + f(T) - f(S \cup T)$. Chứng minh rằng $h(S, T) \le h(S, T')$ với $T \subseteq T'$.
2. Chứng minh $f(W_i) + f(\{u\}) \le f(W_i \setminus X) + f(X + u)$ với $1 \le i < n$, $u \notin W_i$ và $X \subseteq W_{i-1}$, trong đó $W_0 = \emptyset$. Hãy dùng phép quy nạp theo $i$.
3. Từ đó suy ra rằng $\{v_n\}$ có giá trị nhỏ nhất trong mọi tập chứa $v_n$ mà không chứa $v_{n-1}$. Mô tả một thuật toán tìm giá trị nhỏ nhất với $O(n^3)$ câu hỏi.
4. So sánh nó với thuật toán của Mục 4.8.
:::

::: exercise exr:subm-random-cuts {level=2 compute=true}
Lấy một đồ thị ngẫu nhiên có $n$ đỉnh, trong đó mỗi cạnh có mặt với xác suất $4/n$ và có khả năng thông qua từ 1 đến 9. Cộng vào hàm lát cắt của nó một hàm môđun có các tọa độ ngẫu nhiên từ $-15$ đến 15. Tìm một tập có giá trị nhỏ nhất với $n = 10, 20, 40, 80$ bằng @alg:subm-minimum-norm, và kiểm tra giá trị này bằng một luồng lớn nhất. Bạn cần bao nhiêu vòng và bao nhiêu câu hỏi?
:::

::: exercise exr:subm-lean-forms {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng, với một hàm `f : Finset α → ℝ`, phần 1 và phần 2 của @prop:subm-diminishing tương đương với nhau.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ các cửa hàng và các ô phố, rồi dùng hình vẽ để giải thích cho một người bạn vì sao một cửa hàng thêm giúp ít hơn khi đã có nhiều cửa hàng. Sau đó hỏi về giá trị lớn nhất và giá trị nhỏ nhất. Câu hỏi nào dễ hơn?
- Ở đâu trong cuộc sống của bạn, cái thứ hai đem lại ít hơn cái thứ nhất? Có ví dụ nào mà nó đem lại nhiều hơn không?
- Một cách chia chi phí là công bằng nếu không nhóm nào trả nhiều hơn chi phí của chính nhóm đó. Như vậy đã đủ chưa? Bạn sẽ chọn góc nào của đa diện cơ sở, hay điểm nào giữa các góc?
- Dự án: Lấy một bản đồ thành phố của bạn và mười địa điểm có thể đặt một thư viện. Chọn ba địa điểm bằng cách chọn tham lam, rồi tìm ba địa điểm tốt nhất. Bạn đã đếm gì, và phép đếm ấy đã bỏ qua điều gì?
