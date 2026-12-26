---
title: "Hệ các dạng tuyến tính"
source: content/T8-diophantine-approximation/11-metric-approximation/07-dmet-groshev.md
source_hash: "8a7d5a02"
translator: agent
reviewed_by: ""
---

Cho $m, n \geq 1$. Bây giờ ta chọn ngẫu nhiên $nm$ số: các phần tử của một ma trận $A$ có $n$ hàng và $m$ cột, tức là một điểm của xuyến $\mathbb{T}^{nm} = [0, 1)^{nm}$. Với $q \in \mathbb{Z}^m$, gọi $\lVert Aq\rVert$ là khoảng cách lớn nhất từ một tọa độ của $Aq$ đến các số nguyên, và gọi $\lvert q\rvert$ là giá trị tuyệt đối lớn nhất của một tọa độ của $q$. Định lý Dirichlet cho vô hạn $q$ với $\lVert Aq\rVert < \lvert q\rvert^{-m/n}$ hoặc với $Aq \in \mathbb{Z}^n$ (@cor:dgeo-infinitely-many).

::: theorem thm:dmet-groshev (Khinchin và Groshev) {lean="none: Mathlib has only the convergent half, for one number"}
Cho $\psi \geq 0$ không tăng, và cho $m \geq 2$. Nếu $\sum_rr^{m-1}\psi(r)^n = \infty$, thì với hầu mọi $A$ có vô hạn $q \in \mathbb{Z}^m$ thỏa mãn $\lVert Aq\rVert < \psi(\lvert q\rvert)$. Nếu tổng hội tụ, thì hầu như không có $A$ nào có vô hạn $q$ như vậy.
:::

Đây là **định lý Khinchin-Groshev** [@groshev1938]. Nó cũng đúng với $m = 1$. Trường hợp $m = n = 1$ là @cor:dmet-khinchin. Khinchin chứng minh trường hợp $m = 1$, $n \geq 2$ với điều kiện mạnh hơn rằng $q\psi(q)^n$ giảm [@khinchin1926]. Dạng cho mọi $\psi$ không tăng có trong [@beresnevichvelani2009], và ta phát biểu nó mà không chứng minh. Với $m \geq 2$, chứng minh dễ hơn so với trường hợp một số, vì hai vectơ không song song cho các tập độc lập (@fig:dmet-strips).

::: figure fig:dmet-strips {fig=t8-dmet-strips width=0.95}
Xuyến với $m = 2$, $n = 1$. Trái: các dải $\lVert x + 2y\rVert < \frac18$. Giữa: các dải $\lVert2x - y\rVert < \frac18$. Mỗi tập có độ đo $\frac14$. Phải: giao có độ đo $\frac1{16} = \frac14 \cdot \frac14$.
:::

::: lemma lem:dmet-independent (Các vectơ không song song) {lean="none: Mathlib has no such statement on the torus"}
Cho $0 \leq \psi \leq \frac12$ và đặt $B_q = \{ A \in \mathbb{T}^{nm} : \lVert Aq\rVert < \psi(\lvert q\rvert) \}$ với $q \in \mathbb{Z}^m$, $q \neq 0$. Khi đó $\operatorname{leb}(B_q) = (2\psi(\lvert q\rvert))^n$. Nếu $q$ và $q'$ không song song, thì $\operatorname{leb}(B_q \cap B_{q'}) = \operatorname{leb}(B_q)\operatorname{leb}(B_{q'})$.
:::

::: proof
Các điều kiện cho $n$ hàng là như nhau, và mỗi điều kiện chỉ liên quan đến hàng của nó. Vậy theo độ đo tích (N6, @thm:fub-product-measure), cả hai khẳng định suy ra từ trường hợp $n = 1$. Gọi $x \in \mathbb{T}^m$ là hàng ấy.

Nếu $q$ và $q'$ không song song, thì ánh xạ tuyến tính $T(x) = (x \cdot q, x \cdot q')$ từ $\mathbb{R}^m$ đến $\mathbb{R}^2$ là toàn ánh. Theo môđun $1$, nó cho một ánh xạ từ $\mathbb{T}^m$ đến $\mathbb{T}^2$. Với một tập Borel $F \subseteq \mathbb{T}^2$, gọi $\nu(F)$ là độ đo của tập các $x \in \mathbb{T}^m$ với $T(x) \in F$. Khi đó $\nu(F + T(y)) = \nu(F)$ với mọi $y$, vì độ đo của $\mathbb{T}^m$ không đổi qua các phép tịnh tiến. Vậy $\nu$ bất biến qua mọi phép tịnh tiến của $\mathbb{T}^2$. Mở rộng nó với chu kỳ $1$ ra $\mathbb{R}^2$. Theo tính duy nhất của độ đo Lebesgue (N6, @thm:omeas-translation-unique), $\nu = \operatorname{leb}$. Hai điều kiện $\lVert x \cdot q\rVert < \psi(\lvert q\rvert)$ và $\lVert x \cdot q'\rVert < \psi(\lvert q'\rvert)$ mô tả một tích của hai tập trong $\mathbb{T}^2$, với độ đo $2\psi(\lvert q\rvert) \cdot 2\psi(\lvert q'\rvert)$. Cùng lập luận này với $x \mapsto x \cdot q$ cho khẳng định thứ nhất.
:::

Bây giờ ta có thể chứng minh @thm:dmet-groshev.

::: proof
Đặt $\psi_1 = \min(\psi, \frac12)$. Hàm này không tăng. Nếu $\psi(r) \geq \frac12$ với mọi $r$, thì $\sum r^{m-1}\psi_1(r)^n = \infty$. Nếu không, $\psi_1 = \psi$ từ một chỗ nào đó trở đi. Vậy hai tổng ứng với $\psi$ và $\psi_1$ cùng hội tụ hoặc cùng phân kỳ. Trong trường hợp hội tụ, $\psi$ tiến đến $0$, nên với $\lvert q\rvert$ đủ lớn, các điều kiện cho $\psi$ và $\psi_1$ là như nhau. Trong trường hợp phân kỳ, một nghiệm cho $\psi_1$ là một nghiệm cho $\psi$. Vậy cho $\psi \leq \frac12$.

*Hội tụ.* Nếu $\lvert q\rvert = r$, thì một trong $m$ tọa độ là $\pm r$, và mỗi tọa độ khác có không quá $2r + 1 \leq 3r$ giá trị. Vậy không quá $2m3^{m-1}r^{m-1}$ vectơ có $\lvert q\rvert = r$, và $\sum_q\operatorname{leb}(B_q)$ không quá một hằng số nhân với $\sum_rr^{m-1}\psi(r)^n < \infty$. Bổ đề Borel-Cantelli cho khẳng định.

*Phân kỳ.* Gọi $P$ là tập các $q \in \mathbb{Z}^m$ nguyên thủy mà tọa độ đầu tiên khác $0$ là dương. Hai phần tử khác nhau của $P$ không song song. Với $r \geq 1$, tập $P$ chứa mọi $q$ với $q_1 = r$, với $1 \leq q_2 \leq r$ nguyên tố cùng nhau với $r$, và với $0 \leq q_i \leq r$ khi $i \geq 3$. Vậy ít nhất $\varphi(r)r^{m-2}$ phần tử của $P$ có $\lvert q\rvert = r$. Theo @eq:dmet-phi-block, với $k$ đủ lớn, các phần tử với $2^k < \lvert q\rvert \leq 2^{k+1}$ thỏa mãn
$$ \sum_q\operatorname{leb}(B_q) \geq \psi(2^{k+1})^n2^{k(m-2)}\frac{4^k}2 = \tfrac12 \, 2^{km}\psi(2^{k+1})^n \geq 2^{-2m-1}\sum_{2^{k+1}<r\leq2^{k+2}}r^{m-1}\psi(r)^n . $$ {#eq:dmet-groshev-blocks}
Ở bước cuối, tổng có $2^{k+1}$ số hạng, mỗi số hạng không quá $2^{(k+2)(m-1)}\psi(2^{k+1})^n$. Vậy $\sum_{q\in P}\operatorname{leb}(B_q) = \infty$. Các tập $B_q$ với $q \in P$ độc lập từng đôi. Theo @lem:dmet-quasi-independence, hầu mọi $A$ nằm trong vô hạn tập đó.
:::

Ta không cần luật 0-1: tính độc lập chính xác cho ngay độ đo toàn phần.

::: example ex:dmet-one-form (Một dạng tuyến tính hai biến)
Cho $m = 2$, $n = 1$ và $\psi(r) = r^{-2}$. Với mọi $(x, y)$, định lý Dirichlet cho vô hạn $q$ với $\lVert q_1x + q_2y\rVert < \lvert q\rvert^{-2}$, hoặc một giá trị nguyên của $q_1x + q_2y$ với một $q \neq 0$ nào đó. Định lý phù hợp với điều này, vì $\sum r \cdot r^{-2} = \infty$. Có $8\varphi(r)$ vectơ nguyên thủy với $\lvert q\rvert = r \geq 2$, tức là $4\varphi(r)$ vectơ nếu không phân biệt dấu, và $4$ vectơ như vậy với $r = 1$. Khi $\psi$ bị cắt tại $\frac12$, tổng các độ đo với $\lvert q\rvert \leq Q$ là
$$ 4 + 8\sum_{2\leq r\leq Q}\frac{\varphi(r)}{r^2} = 12.89\ldots, \quad 23.97\ldots, \quad 35.17\ldots \quad \text{với } Q = 10, \, 100, \, 1000 . $$ {#eq:dmet-one-form}
Nó tăng như $\frac{48}{\pi^2}\log Q$. Với $\psi(r) = \frac1{r^2\log r}$, tổng $\sum r\psi(r)$ vẫn phân kỳ, và hầu mọi cặp có vô hạn nghiệm. Các cặp mà $(x, y)$ là một hàng xấp xỉ kém chỉ có hữu hạn nghiệm (@def:dgeo-bad).
:::

::: check chk:dmet-groshev
1. Với những $\tau$ nào thì hầu mọi $A$ có vô hạn $q$ với $\lVert Aq\rVert < \lvert q\rvert^{-\tau}$?
2. Cho $m = 2$, $n = 1$. So sánh $\operatorname{leb}(B_q \cap B_{2q})$ với tích của các độ đo, với $q = (1, 0)$ và $\psi(1) = \psi(2) = \frac18$.
3. Chứng minh dùng $m \geq 2$ ở đâu?
:::
