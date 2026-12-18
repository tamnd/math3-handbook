---
title: Độ đo tích và sự tồn tại
source: content/P3-probability-theory/03-independence-zero-one/02-indep-products.md
source_hash: "95ef1299"
translator: agent
reviewed_by: ""
---

Tính độc lập là một tính chất của phân phối đồng thời. Với hai biến ngẫu nhiên, nó nói rằng phân phối đồng thời là tích của hai phân phối, và tích của các độ đo là chủ đề của N6, Chương 7. Mục này nối hai ngôn ngữ đó với nhau, và đặt câu hỏi những họ độc lập nào tồn tại.

::: example ex:indep-diagonal (Một phân phối tích và một phân phối trên đường chéo)
Cho $X$ và $Y$ độc lập và có phân phối đều trên $(0, 1)$. Cặp $(X, Y)$ có phân phối đều trên hình vuông đơn vị: phân phối của nó gán cho mỗi hình chữ nhật $(a, b] \times (c, d]$ xác suất $(b - a)(d - c)$, chính là diện tích của hình chữ nhật đó. Vậy $\mathbb{P}(X + Y \le 1) = \frac12$, diện tích của một tam giác, và
$$ \mathbb{E}[XY] = \int_0^1 \int_0^1 xy \, dx \, dy = \frac12 \cdot \frac12 = \frac14 . $$
Bây giờ đặt $Y' = X$. Khi đó $Y'$ vẫn có phân phối đều trên $(0, 1)$, nhưng cặp $(X, Y')$ nằm trên đường chéo của hình vuông, một tập có diện tích $0$. Phân phối của nó không phải là tích của hai phân phối đều, $\mathbb{P}(X + Y' \le 1) = \mathbb{P}(X \le \frac12) = \frac12$ chỉ là tình cờ, và $\mathbb{E}[XY'] = \mathbb{E}[X^2] = \frac13$. Hai cặp có cùng các phân phối biên nhưng có các phân phối đồng thời khác nhau.
:::

## Phân phối của một cặp độc lập

Cho $X$ là một phần tử ngẫu nhiên của $(E, \mathcal{E})$ và $Y$ là một phần tử ngẫu nhiên của $(G, \mathcal{G})$, trên cùng một không gian xác suất. Cặp $(X, Y)$ là một phần tử ngẫu nhiên của $E \times G$ với σ-đại số tích $\mathcal{E} \otimes \mathcal{G}$ của N6 (@def:fub-product-sigma). Phân phối $\mu_{(X, Y)}$ của nó là phân phối đồng thời, và độ đo tích $\mu_X \otimes \mu_Y$ là độ đo của N6, @def:fub-product-measure.

::: proposition prop:indep-product-law (Độc lập là có phân phối tích)
Các phần tử ngẫu nhiên $X$ và $Y$ độc lập khi và chỉ khi $\mu_{(X, Y)} = \mu_X \otimes \mu_Y$ trên $\mathcal{E} \otimes \mathcal{G}$. Điều tương tự đúng cho $n$ phần tử ngẫu nhiên $X_1, \ldots, X_n$ và tích của $n$ phân phối của chúng.
:::

::: proof
Với một hình chữ nhật $B \times C$ với $B \in \mathcal{E}$ và $C \in \mathcal{G}$,
$$ \mu_{(X, Y)}(B \times C) = \mathbb{P}(X \in B, Y \in C), \qquad (\mu_X \otimes \mu_Y)(B \times C) = \mathbb{P}(X \in B) \, \mathbb{P}(Y \in C) . $$
Nếu hai phân phối bằng nhau thì hai số này bằng nhau với mọi $B$ và $C$, và đó chính là tính độc lập của $\sigma(X)$ và $\sigma(Y)$. Ngược lại, nếu $X$ và $Y$ độc lập thì hai xác suất bằng nhau trên các hình chữ nhật. Các hình chữ nhật tạo thành một π-hệ sinh ra $\mathcal{E} \otimes \mathcal{G}$, nên hai xác suất bằng nhau trên $\mathcal{E} \otimes \mathcal{G}$ theo @thm:pspace-law-unique. Chứng minh cho $n$ thừa số cũng như vậy, với các hộp $B_1 \times \cdots \times B_n$.
:::

Mệnh đề này biến mỗi câu hỏi về một cặp độc lập thành một câu hỏi về một độ đo tích. Khi đó các định lý Tonelli và Fubini của N6 (@thm:fub-tonelli, @thm:fub-fubini) tính các kỳ vọng như các tích phân lặp. P1 đã chứng minh kết quả tiếp theo bằng cách xấp xỉ bởi các biến rời rạc (@thm:expectation-product-independent). Dưới đây là một chứng minh thứ hai, từ phân phối tích và định lý Fubini.

::: proposition prop:indep-mean-product (Kỳ vọng của một tích)
Cho $X$ và $Y$ là các biến ngẫu nhiên thực độc lập.

1. Nếu $X, Y \ge 0$ thì $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$, với các giá trị trong $[0, \infty]$.
2. Nếu $X$ và $Y$ khả tích thì $XY$ khả tích và $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$.
3. Nếu $f$ và $g$ là các hàm Borel với $f(X)$ và $g(Y)$ khả tích thì $\mathbb{E}[f(X) g(Y)] = \mathbb{E}[f(X)] \, \mathbb{E}[g(Y)]$.
:::

::: proof
Theo công thức đổi biến (@thm:pexp-change-variables) cho cặp $(X, Y)$ và hàm $h(x, y) = xy$, và theo @prop:indep-product-law,
$$ \mathbb{E}[XY] = \int_{\mathbb{R}^2} xy \, d\mu_{(X, Y)}(x, y) = \int_{\mathbb{R}^2} xy \, d(\mu_X \otimes \mu_Y)(x, y) . $$
Với phần 1, hàm dưới dấu tích phân không âm trên giá của phân phối tích, và định lý Tonelli cho $\int \big( \int xy \, d\mu_Y(y) \big) d\mu_X(x) = \int x \, \mathbb{E}[Y] \, d\mu_X(x) = \mathbb{E}[X] \, \mathbb{E}[Y]$. Với phần 2, phần 1 áp dụng cho $|X|$ và $|Y|$ cho $\mathbb{E}|XY| = \mathbb{E}|X| \, \mathbb{E}|Y| < \infty$. Vậy $xy$ khả tích đối với phân phối tích, và định lý Fubini cho cùng tích phân lặp đó. Phần 3 là phần 2 áp dụng cho các biến $f(X)$ và $g(Y)$, là các biến độc lập, vì $\sigma(f(X)) \subseteq \sigma(X)$ và $\sigma(g(Y)) \subseteq \sigma(Y)$.
:::

Trong @ex:indep-diagonal, cặp $(X, Y')$ có $\mathbb{E}[XY'] = \frac13 \ne \frac14$, nên $X$ và $Y'$ không độc lập. Chiều ngược lại của phần 2 sai: $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ chỉ nói rằng $X$ và $Y$ không tương quan. Phần 3 với mọi $f$ và $g$ bị chặn tương đương với tính độc lập, vì các hàm chỉ thị $f = \mathbf{1}_B$ và $g = \mathbf{1}_C$ cho quy tắc tích.

## Các dãy độc lập tồn tại

Luật mạnh, các luật 0-1 và các chuỗi ngẫu nhiên của chương sau đều bắt đầu từ một dãy $X_1, X_2, \ldots$ các biến ngẫu nhiên độc lập với các phân phối cho trước. Một dãy như thế tồn tại. Chương 1 đã xây dựng nó trên $[0, 1)$ với độ đo Lebesgue (phần 2 của @prop:pspace-quantile-sample). Cách xây dựng đó chia các chữ số nhị phân của một số có phân phối đều cho vô hạn người chơi, và mỗi người chơi biến các chữ số của mình thành một biến nhờ phép biến đổi phân vị.

N6 cho một cách xây dựng thứ hai bằng tích vô hạn của các xác suất (@prop:fub-independent-sequences). Với các phân phối $\mu_1, \mu_2, \ldots$ trên $\mathbb{R}$, có một xác suất $\bigotimes_n \mu_n$ trên $\mathbb{R}^{\mathbb{N}}$ với σ-đại số tích, đối với nó các tọa độ $x \mapsto x_n$ độc lập và $x_n$ có phân phối $\mu_n$. Nó gán cho mỗi hộp $B_1 \times \cdots \times B_n \times \mathbb{R} \times \mathbb{R} \times \cdots$ xác suất $\mu_1(B_1) \cdots \mu_n(B_n)$. Theo @thm:pspace-law-unique, mỗi dãy độc lập với các phân phối này có phân phối $\bigotimes_n \mu_n$. Vậy hai cách xây dựng cho cùng một phân phối.

Nhiều dãy trong xác suất không độc lập: các vị trí của một bước ngẫu nhiên, các trạng thái của một xích Markov, các giá trị của chuyển động Brown tại nhiều thời điểm. Mỗi dãy như thế được cho bởi các phân phối hữu hạn chiều của nó, như trong Chương 1. Câu hỏi là những họ phân phối hữu hạn chiều nào đến từ một dãy ngẫu nhiên. Câu trả lời của Kolmogorov là định lý mở rộng.

::: theorem thm:indep-kolmogorov-extension (Định lý mở rộng Kolmogorov)
Với mỗi $n \ge 1$, cho $\nu_n$ là một xác suất trên $\mathbb{R}^n$ với các tập Borel. Giả sử họ này tương thích: với mỗi $n$ và mỗi tập Borel $B \subseteq \mathbb{R}^n$,
$$ \nu_{n+1}(B \times \mathbb{R}) = \nu_n(B) . $$
Khi đó có đúng một xác suất $\nu$ trên $\mathbb{R}^{\mathbb{N}}$ với σ-đại số tích sao cho $\nu(B \times \mathbb{R} \times \mathbb{R} \times \cdots) = \nu_n(B)$ với mỗi $n$ và mỗi tập Borel $B \subseteq \mathbb{R}^n$.
:::

Ở đây ta không chứng minh định lý này. Tính duy nhất suy ra từ @thm:pspace-law-unique, vì các tập trụ $B \times \mathbb{R} \times \cdots$ tạo thành một π-hệ. Sự tồn tại là phần khó: $\nu$ được định nghĩa trên các tập trụ bằng công thức của định lý, và định lý mở rộng Carathéodory (N6, Chương 3) cần tính cộng tính đếm được trên các tập trụ. Chứng minh điều này dùng tính chất một xác suất Borel trên $\mathbb{R}^n$ là chính quy trong, với các tập compact. P4, Chương 1 chứng minh định lý cho các phân phối trên các không gian Ba Lan và cho các tập chỉ số khác $\mathbb{N}$. Với các phân phối tích, $\nu_n = \mu_1 \otimes \cdots \otimes \mu_n$, định lý cho tích vô hạn của N6.

::: example ex:indep-markov-consistent (Các phân phối của một bước ngẫu nhiên là tương thích)
Cho $\nu_n$ là phân phối của $(S_1, \ldots, S_n)$ với một bước ngẫu nhiên đơn giản có các bước $\pm 1$, mỗi bước có xác suất $\frac12$: $\nu_n$ gán cho mỗi đường đi $(s_1, \ldots, s_n)$ với các bước $\pm 1$ xuất phát từ $s_0 = 0$ xác suất $2^{-n}$. Điều kiện tương thích đúng: một đường đi độ dài $n$ có đúng hai cách mở rộng thành độ dài $n + 1$, mỗi cách có xác suất $2^{-n-1}$. Ở đây không cần định lý mở rộng, vì $S_n = X_1 + \cdots + X_n$ với các bước độc lập. Với một xích Markov, các phân phối $\nu_n$ được cho bởi một tích các xác suất chuyển, và điều kiện tương thích chính là sự kiện mỗi hàng của ma trận có tổng bằng $1$. Chương 12 dùng điều này.
:::

::: check chk:indep-products
1. Cho $X$ và $Y$ độc lập và có phân phối mũ với kỳ vọng $1$. Hãy tính $\mathbb{P}(X \le Y)$ như một tích phân theo phân phối tích.
2. Cho $X$ có phân phối đều trên $\{-1, 0, 1\}$ và $Y = X^2$. Chứng tỏ rằng $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$, và $X$ và $Y$ không độc lập.
3. Cho $\nu_1$ là phân phối đều trên $[0, 1]$, và $\nu_2$ là phân phối đều trên đường chéo $\{(t, t) : 0 \le t \le 1\}$. Chúng có thỏa mãn điều kiện tương thích với $n = 1$ không? Chúng mở đầu cho dãy ngẫu nhiên nào?
:::
