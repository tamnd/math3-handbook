---
title: Các tập compact của R^m và của các không gian dãy
source: content/N3-real-analysis/04-compactness/05-cpt-heine-borel.md
source_hash: "72c445cf"
translator: agent
reviewed_by: ""
---

Định lý chính của @sec:cpt-equivalence biến câu hỏi về tính compact thành hai câu hỏi: tập có đầy đủ không, và nó có hoàn toàn bị chặn không? Trong $\mathbb{R}^m$, cả hai đều có câu trả lời dễ. Trong $\ell^2$, câu hỏi thứ hai là phần khó, và câu trả lời phụ thuộc vào phần đuôi của các dãy.

## Định lý Heine và Borel

::: theorem thm:cpt-heine-borel (Định lý Heine-Borel)
Một tập con của $\mathbb{R}^m$, với một mêtric bất kỳ trong các mêtric $d_1$, $d_2$ và $d_\infty$, là compact khi và chỉ khi nó đóng và bị chặn.
:::

::: proof
Một tập compact là đóng và bị chặn theo @prop:cpt-closed-bounded. Ngược lại, cho $K$ đóng và bị chặn. Không gian $\mathbb{R}^m$ là đầy đủ (@prop:cmpl-rm-complete), nên $K$ đầy đủ theo @thm:cmpl-closed-subspace. Nó hoàn toàn bị chặn theo @prop:cpt-rm-totally-bounded. Theo @thm:cpt-sequential-equivalence, nó compact.
:::

::: lean thm:cpt-heine-borel
:::

Chứng minh này đi qua các dãy, vì định lý chính làm vậy. Các chứng minh ban đầu chỉ làm việc với phủ, bằng cách chia đôi. Đây là một chứng minh như vậy. Nó không dùng dãy, trừ bên trong định lý giao Cantor.

::: proof (Một chứng minh thứ hai, bằng phép chia đôi)
Theo @prop:cpt-closed-subset, chỉ cần chứng minh rằng một khối lập phương $Q_0 = [-R, R]^m$ là compact, vì mỗi tập đóng bị chặn nằm trong một khối lập phương như vậy. Ba mêtric có cùng các tập mở, nên chúng có cùng các phủ mở, và ta có thể dùng $d_\infty$. Với mêtric này, đường kính của một khối lập phương là cạnh của nó. Cho $\mathcal{U}$ là một phủ mở của $Q_0$, và giả sử không họ con hữu hạn nào phủ $Q_0$.

Chia đôi mỗi cạnh của $Q_0$. Điều này cắt $Q_0$ thành $2^m$ khối lập phương đóng cạnh $R$. Nếu mỗi khối có một phủ con hữu hạn, thì gộp lại chúng sẽ cho một phủ con hữu hạn của $Q_0$. Vậy một khối $Q_1$ nào đó trong số đó không có phủ con hữu hạn. Lặp lại điều này, ta tìm được các khối lập phương đóng $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq \cdots$, trong đó $Q_k$ có cạnh $2R/2^k$ và không có phủ con hữu hạn (@fig:cpt-bisection).

Theo @thm:cmpl-cantor-intersection, các khối lập phương có một điểm chung $x$. Một phần tử $U$ nào đó của $\mathcal{U}$ chứa $x$, và một hình cầu $B(x, r)$ nào đó nằm trong $U$. Chọn $k$ với $2R/2^k < r$. Mỗi điểm $y \in Q_k$ có $d_\infty(y, x) \le 2R/2^k < r$, vì cả hai điểm đều nằm trong $Q_k$. Vậy $Q_k \subseteq U$, và một tập $U$ đó là một phủ con hữu hạn của $Q_k$. Điều này mâu thuẫn với cách chọn $Q_k$.
:::

::: figure fig:cpt-bisection {fig=n3-cpt-bisection width=0.75}
Phép chia đôi trong chứng minh thứ hai, với $m = 2$. Hình vuông $Q_0$ được cắt thành bốn hình vuông, và $Q_1$ là một hình vuông không có phủ con hữu hạn. Nó lại được cắt, và cứ thế tiếp tục. Các hình vuông tô màu dồn về một điểm $x$, và một tập mở của phủ chứa $x$ nuốt trọn một hình vuông $Q_k$.
:::

Định lý làm cho nhiều tập compact cùng một lúc. Trong $\mathbb{R}^m$, các hình cầu đóng, mặt cầu, khối lập phương đóng và các hợp hữu hạn của chúng là compact. Tập $\{ (x, y) : x^2 + y^4 \le 1 \}$ cũng vậy: nó đóng vì điều kiện là một bất đẳng thức không ngặt giữa các hàm liên tục, và bị chặn vì nó nằm trong hình vuông $[-1, 1]^2$. Tập $\{ (x, y) : xy = 1 \}$ đóng và không bị chặn, nên nó không compact.

## Các tập đóng bị chặn không compact

Trong các không gian dãy và không gian hàm, đóng và bị chặn không còn đủ.

::: proposition prop:cpt-l2-ball (Hình cầu đóng đơn vị của $\ell^2$ không compact)
Hình cầu đóng đơn vị $\{ x \in \ell^2 : d_2(x, 0) \le 1 \}$ là đóng và bị chặn, nhưng nó không compact.
:::

::: proof
Nó là một hình cầu đóng, nên nó đóng, và nó bị chặn. Nó không hoàn toàn bị chặn theo @ex:cpt-l2-ball-not-tb, nên nó không compact theo @thm:cpt-sequential-equivalence. Trực tiếp hơn, dãy $(e^{(n)})$ các vectơ đơn vị trong nó không có dãy con hội tụ.
:::

Điều tương tự đúng với các hình cầu đóng đơn vị của $\ell^1$ và $\ell^\infty$, nhờ các vectơ đơn vị, và với hình cầu đóng đơn vị của $C[0, 1]$ với khoảng cách đều, nhờ các hàm lều của @sec:cpt-sequential. Hình cầu đóng đơn vị của $\ell^1$ là chủ đề của @exr:cpt-l1-ball. Chương 7 chứng minh rằng đây không phải là ngẫu nhiên. Trong một không gian định chuẩn, hình cầu đóng đơn vị là compact khi và chỉ khi không gian có số chiều hữu hạn.

## Khối lập phương Hilbert

Các tập compact trong $\ell^2$ tồn tại, nhưng chúng phải mỏng ở xa. Ví dụ chuẩn cho số hạng thứ $n$ biến thiên trong một khoảng có độ dài co lại theo $n$.

::: definition def:cpt-hilbert-cube (Khối lập phương Hilbert)
**Khối lập phương Hilbert** là tập
$$ H = \{ x \in \ell^2 : 0 \le x_n \le 1/n \text{ với mỗi } n \ge 1 \} $$
với mêtric $d_2$ của $\ell^2$.
:::

::: lean def:cpt-hilbert-cube
:::

Mỗi dãy với $0 \le x_n \le 1/n$ nằm trong $\ell^2$, vì $\sum 1/n^2$ hội tụ. Vậy $H$ là tích của các khoảng $[0, 1/n]$, đặt bên trong $\ell^2$ (@fig:cpt-hilbert-cube).

::: figure fig:cpt-hilbert-cube {fig=n3-cpt-hilbert-cube width=1}
Một điểm $x$ của khối lập phương Hilbert. Các thanh màu xám là các khoảng $[0, 1/n]$ với $n = 1, \dots, 14$, và các chấm có màu chỉ các số hạng $x_n$, mỗi thanh một chấm. Các thanh co lại, nên các số hạng ở xa là nhỏ với mọi điểm của khối lập phương cùng một lúc.
:::

::: proposition prop:cpt-hilbert-cube (Khối lập phương Hilbert là compact)
Khối lập phương Hilbert $H$ là một tập compact của $\ell^2$.
:::

::: proof
Tập $H$ đóng trong $\ell^2$. Nếu $x^{(k)} \in H$ và $x^{(k)} \to x$ trong $\ell^2$, thì $|x^{(k)}_n - x_n| \le d_2(x^{(k)}, x)$, nên mỗi số hạng hội tụ. Giới hạn giữ các bất đẳng thức $0 \le x^{(k)}_n \le 1/n$, nên $x \in H$. Không gian $\ell^2$ là đầy đủ (@prop:cmpl-l2-complete), nên theo @cor:cpt-closed-totally-bounded chỉ cần chứng minh rằng $H$ hoàn toàn bị chặn.

Cho $\varepsilon > 0$. Chọn $N$ với $\sum_{n > N} 1/n^2 < \varepsilon^2 / 4$, điều này làm được vì chuỗi hội tụ. Với $x \in H$, đặt $P(x) = (x_1, \dots, x_N, 0, 0, \dots)$. Khi đó
$$ d_2(x, P(x))^2 = \sum_{n > N} x_n^2 \le \sum_{n > N} \frac{1}{n^2} < \frac{\varepsilon^2}{4} . $$
Các dãy triệt tiêu sau vị trí $N$ tạo thành một bản sao của $\mathbb{R}^N$ với mêtric $d_2$. Trong đó, tập $P(H)$ bị chặn, nên nó có một $(\varepsilon/2)$-lưới hữu hạn $G$ theo @prop:cpt-rm-totally-bounded. Với $x \in H$, chọn $g \in G$ với $d_2(P(x), g) < \varepsilon/2$. Khi đó $d_2(x, g) \le d_2(x, P(x)) + d_2(P(x), g) < \varepsilon$. Vậy $G$ là một $\varepsilon$-lưới hữu hạn của $H$.
:::

Chứng minh chỉ dùng việc các phần đuôi $\sum_{n > N} x_n^2$ nhỏ với mọi $x \in H$ cùng một lúc. @exr:cpt-l2-tails cho thấy điều kiện này, cùng với đóng và bị chặn, đặc trưng cho các tập compact của $\ell^2$. Khối lập phương gồm mọi dãy với $0 \le x_n \le 1$ không nằm trong $\ell^2$. Tập các $x \in \ell^2$ với $0 \le x_n \le 1$ nằm trong không gian đó, chứa các vectơ đơn vị, và không compact.

::: check chk:cpt-heine-borel
1. Những tập nào sau đây là compact: hình cầu đóng đơn vị của $\mathbb{R}^5$ với $d_1$, tập $\{ x \in \mathbb{R}^2 : 1 \le d_2(x, 0) < 2 \}$, đồ thị $\{ (x, \sin(1/x)) : 0 < x \le 1 \}$?
2. Chứng minh rằng tập $\{ x \in \ell^2 : |x_n| \le 2^{-n} \text{ với mỗi } n \}$ là compact.
3. Trong chứng minh thứ hai của @thm:cpt-heine-borel, việc các khối lập phương $Q_k$ đóng được dùng ở đâu?
:::

## Lại nói về các tập compact trong R^n {#sec:cpt-link-n2 link=N2}

N2, Chương 2 định nghĩa một tập compact của $\mathbb{R}^n$ bằng các dãy (@def:compact-rn), tức là như một tập compact theo dãy. Nó chứng minh rằng đó là các tập đóng bị chặn (@thm:heine-borel), bằng định lý Bolzano và Weierstrass trong $\mathbb{R}^n$ (@thm:bolzano-weierstrass-rn). Một nhận xét ở đó (@rem:top-open-covers) mô tả tính compact bằng các phủ mở, và @exr:top-lebesgue-number chứng minh bổ đề số Lebesgue trong $\mathbb{R}^n$ và suy ra các phủ con hữu hạn từ nó.

Chương này đặt các kết quả đó vào mỗi không gian mêtric. Định nghĩa theo dãy của N2 và định nghĩa bằng phủ dùng ở đây trùng nhau trong mỗi không gian mêtric, theo @thm:cpt-sequential-equivalence. Chứng minh rằng một tập compact theo dãy là compact là lập luận của @exr:top-lebesgue-number, với một $\delta$-lưới hữu hạn thay cho các khối lập phương của $\mathbb{R}^n$. Điều không chuyển sang được là bước từ bị chặn đến compact. Trong $\mathbb{R}^n$, một tập bị chặn là hoàn toàn bị chặn, còn trong $\ell^2$, $\ell^\infty$ và $C[0, 1]$ thì không nhất thiết. Vậy trong các không gian này, đóng và bị chặn được thay bằng đóng và hoàn toàn bị chặn, hoặc, với các tập dãy, bằng đóng, bị chặn và có phần đuôi nhỏ đều.
