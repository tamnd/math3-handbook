---
title: Lời giải
source: content/P3-probability-theory/03-independence-zero-one/solutions.md
source_hash: "bec9e6cf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:indep-generators
1. Có. $\mathbb{P}(X \text{ chẵn}) = \frac12$ và $\mathbb{P}(X + Y = 7) = \frac16$, và ba kết quả $(2, 5)$, $(4, 3)$, $(6, 1)$ cho $\mathbb{P}(\text{cả hai}) = \frac{3}{36} = \frac12 \cdot \frac16$. Các σ-đại số cũng độc lập. Đặt $D = \{X + Y = 7\}$. Với mỗi biến cố $E = \{X \in B\}$, với mỗi $x \in B$ có đúng một kết quả của $D$ có $X = x$, nên $\mathbb{P}(E \cap D) = \lvert B \rvert / 36 = \mathbb{P}(E) \cdot \frac16$. Quy tắc tích cho $D^c$, $\varnothing$ và $\Omega$ suy ra từ đó.
2. Chứng minh mở rộng quy tắc tích từ $\mathcal{P}_i$ lên $\sigma(\mathcal{P}_i)$ bằng định lý π-λ, và định lý này cần một π-hệ. Với các biến cố của @ex:indep-xor, các lớp $\{E_1, E_2\}$ và $\{E_3\}$ độc lập, vì $\mathbb{P}(E_1 \cap E_3) = \mathbb{P}(E_2 \cap E_3) = \frac14$. Nhưng $E_1 \cap E_2$ nằm trong $\sigma(\{E_1, E_2\})$, và $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac14 \cdot \frac12$. Lớp $\{E_1, E_2\}$ không phải là một π-hệ.
3. Có. Theo @thm:indep-grouping, $\sigma(X_2, X_4, \ldots)$ và $\sigma(X_1, X_3, \ldots)$ độc lập. Tổng thứ nhất là giới hạn của các hàm đo được của $X_2, X_4, \ldots$, nên nó đo được đối với σ-đại số thứ nhất, và tổng thứ hai đo được đối với σ-đại số thứ hai.
:::

::: answer chk:indep-products
1. Theo @prop:indep-product-law và định lý Tonelli, $\mathbb{P}(X \le Y) = \int_0^\infty \int_x^\infty e^{-x} e^{-y} \, dy \, dx = \int_0^\infty e^{-2x} \, dx = \frac12$. Điều này cũng suy ra từ tính đối xứng của $(X, Y)$ và $\mathbb{P}(X = Y) = 0$.
2. $XY = X^3 = X$, nên $\mathbb{E}[XY] = \mathbb{E}[X] = 0 = \mathbb{E}[X] \, \mathbb{E}[Y]$. Nhưng $\mathbb{P}(X = 0, Y = 1) = 0$, trong khi $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 1) = \frac13 \cdot \frac23$.
3. Có. Dưới $\nu_2$, tọa độ thứ nhất của một điểm trên đường chéo có phân phối đều trên $[0, 1]$, nên $\nu_2$ được ánh xạ thành $\nu_1$. Dãy bắt đầu bằng $X_1$ có phân phối đều trên $[0, 1]$ và $X_2 = X_1$.
:::

::: answer chk:indep-pairwise
1. Ở đây $B_1 = 1$, $B_2 = 0$ và $B_3 = 1$. Các bit là $Y_{\{1\}} = 1$, $Y_{\{2\}} = 0$, $Y_{\{1, 2\}} = 1$, $Y_{\{3\}} = 1$, $Y_{\{1, 3\}} = 0$, $Y_{\{2, 3\}} = 1$ và $Y_{\{1, 2, 3\}} = 0$. Bốn bit trong số đó bằng $1$.
2. Theo @prop:indep-variance-pairwise, $\operatorname{Var}(\bar X_n) = \sigma^2 / n$, và bất đẳng thức Chebyshev cho $\mathbb{P}(\lvert \bar X_n - \mu \rvert \ge \varepsilon) \le \sigma^2 / (n \varepsilon^2)$.
3. Hai đỉnh có cùng mặt nạ luôn nhận cùng một màu. Một cạnh nối chúng không bao giờ bị cắt, và khi đó trung bình của lát cắt nhỏ hơn $m / 2$. Chứng minh cho $m / 2$ dùng sự kiện hai bit của một cạnh độc lập, và điều này cần hai tập phân biệt.
:::

::: answer chk:indep-borel-cantelli
1. Có. Theo tiêu chuẩn tích phân, $\sum_{n \ge 2} 1/(n \log n)$ phân kỳ như $\log \log N$. Các biến cố độc lập, nên theo @thm:borel-cantelli-second vô hạn biến cố trong số đó xảy ra, với xác suất $1$.
2. $N_n = n \mathbf{1}_A$, nên $m_n = n/2$ và $\operatorname{Var}(N_n) = n^2 / 4$. Tỉ số $\operatorname{Var}(N_n) / m_n^2$ bằng $1$ với mọi $n$, nên giả thiết $\operatorname{Var}(N_n) / m_n^2 \to 0$ không thỏa mãn. Thật vậy, $\mathbb{P}(\limsup_n A_n) = \mathbb{P}(A) = \frac12$.
3. $\log_2 10^9 \approx 29.9$, nên vào khoảng $30$ mặt ngửa. Kỳ vọng gần $\log_2 n - \frac23 \approx 29.2$.
:::

::: answer chk:indep-tail
1. $\{X_n > 0 \text{ với mọi } n\}$ không phải là một biến cố đuôi, vì nó phụ thuộc vào $X_1$. $\{X_n > 0 \text{ với mọi giá trị lớn của } n\}$ là một biến cố đuôi. $\{\sup_n X_n < 1\}$ không phải, vì $X_1 = 2$ làm nó không xảy ra. $\{\sum_n X_n^2 < \infty\}$ là một biến cố đuôi, vì một số hữu hạn số hạng không làm thay đổi sự hội tụ.
2. Mỗi biến cố $\{X \in B\}$ là $\{X_{n+1} \in B\}$, nên nó nằm trong $\sigma(X_{n+1}, X_{n+2}, \ldots) = \sigma(X)$ với mọi $n$. Do đó $\mathcal{T} = \sigma(X)$. Không có mâu thuẫn nào, vì các $X_n$ không độc lập, trừ khi $X$ là hằng số hầu chắc chắn.
3. Với mỗi $k$, $\limsup_n A_n = \bigcap_{m \ge k} \bigcup_{n \ge m} A_n$, vì các hợp giảm theo $m$. Biến cố này nằm trong $\sigma(\mathbf{1}_{A_k}, \mathbf{1}_{A_{k+1}}, \ldots)$, nên nó là một biến cố đuôi của các hàm chỉ thị độc lập. Theo @thm:indep-kolmogorov-01, xác suất của nó bằng $0$ hoặc $1$.
:::

::: answer chk:indep-hewitt-savage
1. Không, với biến cố thứ nhất. Lấy các bước với $S_n > 0$ khi $100 \le n \le 149$, $S_{149} = 1$, $x_{150} = -1$, $x_{151} = +1$, và các bước $+1$ từ đó trở đi. Số không duy nhất sau vị trí $100$ nằm tại $n = 150$. Đổi chỗ hai vị trí $150$ và $151$ cho $S_{150} = 2$, và biến cố không xảy ra. Có, với biến cố thứ hai: một hoán vị hữu hạn giữ nguyên $S_n$ với mọi $n$ lớn hơn vị trí lớn nhất mà nó di chuyển.
2. Phân phối đối xứng và không tập trung tại $0$, nên theo phần 3, $\limsup_n S_n = +\infty$ và $\liminf_n S_n = -\infty$ hầu chắc chắn.
3. Biến cố $A_n$ phụ thuộc vào các vị trí $1, \ldots, n$. Chứng minh cần một biến cố $A'_n$ phụ thuộc vào một khối rời với các vị trí này, để $A_n$ và $A'_n$ độc lập. Phép đổi chỗ toàn bộ khối $1, \ldots, n$ với $n + 1, \ldots, 2n$ cho ta điều này. Một hoán vị chỉ di chuyển vị trí $1$ để $A'_n$ vẫn phụ thuộc vào các vị trí $2, \ldots, n$.
:::

::: answer chk:indep-uses
1. Nó không phải là một biến cố đuôi: thay đổi $\varepsilon_1$ làm tổng thay đổi $2$. Đặt $Z = \sum_n \varepsilon_n / n$. Phân phối của nó đối xứng, nên $\mathbb{P}(Z \le 1) \ge \mathbb{P}(Z \le 0) \ge \frac12$. Chọn $k$ với $\sum_{n \le k} 1/n > 2$. $k$ dấu đầu tiên đều là $+$ với xác suất $2^{-k}$, và phần còn lại $R_k = \sum_{n > k} \varepsilon_n / n$ độc lập với chúng và đối xứng, nên $\mathbb{P}(R_k \ge 0) \ge \frac12$. Trên cả hai biến cố, $Z > 2$, nên $\mathbb{P}(Z > 1) \ge 2^{-k-1} > 0$.
2. Nếu bốn cạnh tại $0$ đều đóng thì biến cố không xảy ra, bất kể các cạnh khác ra sao. Bây giờ lấy cấu hình trong đó các cạnh từ $(k, 0)$ tới $(k + 1, 0)$ mở với $k \ge 1$ và mọi cạnh khác đóng. Biến cố không xảy ra, nhưng nó xảy ra khi ta mở một cạnh từ $0$ tới $(1, 0)$. Vậy thay đổi một cạnh làm thay đổi biến cố, và nó không phải là một biến cố đuôi. Ngoài ra, khi $p_c < p < 1$, xác suất $\theta(p)$ của nó nằm ngặt giữa $0$ và $1$, điều mà một biến cố đuôi không thể có. Biến cố “có một cụm mở vô hạn” là một biến cố đuôi.
3. σ-đại số đuôi của các chữ số nhị phân $D_1, D_2, \ldots$ của $U$. Tính chuẩn tắc không phụ thuộc vào một số hữu hạn chữ số, và các chữ số là các bit cân đối độc lập, nên xác suất của nó bằng $0$ hoặc $1$. Định lý Borel nói rằng nó bằng $1$.
:::

## Bài tập

::: solution exr:indep-two-events
1. Quy tắc tích là hiển nhiên khi một trong hai biến cố là $\varnothing$ hoặc $\Omega$. Với các biến cố còn lại, $\mathbb{P}(A \cap B^c) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = \mathbb{P}(A)(1 - \mathbb{P}(B)) = \mathbb{P}(A) \, \mathbb{P}(B^c)$. Áp dụng điều này cho $B$ và $A$ để có $A^c \cap B$, và áp dụng hai lần để có $A^c \cap B^c$.
2. Hai biến cố bất kỳ có $\mathbb{P}(E_i \cap E_j) = \frac14 = \mathbb{P}(E_i) \, \mathbb{P}(E_j)$, nên phần 1 cho ba cặp. Ba σ-đại số không độc lập, vì $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac18$.
:::

::: solution exr:indep-xor-family
1. Các hạt giống $(B_1, B_2) = (0, 0), (1, 0), (0, 1), (1, 1)$ cho $(Y_{\{1\}}, Y_{\{2\}}, Y_{\{1,2\}}) = (0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 0)$. Trong hai cột bất kỳ, mỗi cặp giá trị trong bốn cặp xuất hiện đúng một lần.
2. Mã hóa các tập thành các mặt nạ từ $1$ đến $7$. Các tập là $\{S, T, S \mathbin{\triangle} T\}$, với mặt nạ $s \oplus t$ cho tập thứ ba. Có $7 \cdot 6$ cặp có thứ tự $(S, T)$, và mỗi bộ ba đến từ $6$ cặp trong số đó, nên có $7$ bộ ba. Đó là các mặt nạ $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{2, 4, 6\}$, $\{2, 5, 7\}$, $\{3, 4, 7\}$ và $\{3, 5, 6\}$, bảy đường thẳng của mặt phẳng Fano.
3. Xem các mặt nạ như các vectơ của $\{0, 1\}^k$ với phép cộng theo môđun $2$. Ba mặt nạ khác không, phân biệt, với $u \ne s \oplus t$ là độc lập tuyến tính. Ánh xạ $x \mapsto (Y_S, Y_T, Y_U)$ tuyến tính và có hạng $3$, nên nó là toàn ánh lên $\{0, 1\}^3$, và mỗi giá trị có $2^{k-3}$ hạt giống. Vậy ba bit có phân phối đều trên $\{0, 1\}^3$, và chúng độc lập toàn phần.
:::

::: solution exr:indep-tail-examples
1. Mỗi $\sigma(X_{n+1}, X_{n+2}, \ldots)$ là $\{\varnothing, \Omega\}$, nên σ-đại số đuôi là tầm thường.
2. $\mathcal{T} = \sigma(X)$, như trong @chk:indep-tail.
3. σ-đại số $\sigma(X_{n+1}, X_{n+2}, \ldots)$ được sinh bởi các biến cố $\{X > m\}$ với $m > n$. Mỗi biến cố của nó hoặc chứa $\{X \le n + 1\}$ hoặc không giao với tập này. Cho $A$ là một biến cố đuôi. Nếu $A$ giao với $\{X \le n\}$ với một $n$ nào đó, thì $A$ chứa $\{X \le n'\}$ với mọi $n' \ge n$, nên $A = \Omega$, vì $X$ hữu hạn. Nếu không thì $A = \varnothing$. Vậy σ-đại số đuôi là tầm thường.

Các hằng số trong phần 1 độc lập. Trong phần 2, các $X_n$ độc lập chỉ khi $X$ là hằng số hầu chắc chắn. Trong phần 3, nói chung chúng không độc lập. Nếu $\mathbb{P}(X \le 1) > 0$ và $\mathbb{P}(X > 2) > 0$, thì $\mathbb{P}(X_1 = 0, X_2 = 1) = \mathbb{P}(X \le 1, X > 2) = 0$, trong khi $\mathbb{P}(X_1 = 0) \, \mathbb{P}(X_2 = 1) > 0$. Vậy một σ-đại số đuôi tầm thường không kéo theo tính độc lập: mệnh đề đảo của luật 0-1 là sai.
:::

::: hint exr:indep-tail-examples
Trong phần 3, một biến cố của $\sigma(X_{n+1}, \ldots)$ có dạng $\{X \in B\}$ với $B$ là hợp của một số tập trong các tập $(0, n + 1]$, $(n + 1, n + 2]$, $(n + 2, n + 3]$, và cứ thế.
:::

::: solution exr:indep-joint-cdf
1. Lớp $\mathcal{P}_X = \{\{X \le x\} : x \in \mathbb{R}\} \cup \{\Omega\}$ là một π-hệ, vì $\{X \le x\} \cap \{X \le x'\} = \{X \le \min(x, x')\}$, và nó sinh ra $\sigma(X)$. Điều tương tự đúng với $Y$. Quy tắc tích với $\Omega$ là hiển nhiên, và với các biến cố khác thì đó là giả thiết. Vậy @thm:indep-pi-system cho tính độc lập. Chiều ngược lại là quy tắc tích cho hai biến cố.
2. Nếu $X$ và $Y$ độc lập thì phân phối đồng thời của chúng là $\mu_X \otimes \mu_Y$ theo @prop:indep-product-law. Theo định lý Tonelli (@thm:fub-tonelli), phân phối này có hàm mật độ $g(x) h(y)$, và hai hàm mật độ của cùng một phân phối bằng nhau hầu khắp nơi. Ngược lại, nếu $f = g h$ hầu khắp nơi thì định lý Tonelli cho $\mathbb{P}(X \le x, Y \le y) = \int_{-\infty}^x g \cdot \int_{-\infty}^y h$, và phần 1 áp dụng được.
3. Không. $F(x, y) = \min(x, y)$ là hàm phân phối của $(U, U)$ với $U$ có phân phối đều trên $[0, 1]$, vì $\mathbb{P}(U \le x, U \le y) = \min(x, y)$. Nó không phải là một tích: $F(\frac12, \frac12) = \frac12 \ne \frac14$.
:::

::: solution exr:indep-pairwise-variance
1. $\mathbb{E}[Z] = 1023 / 2 = 511.5$, và $\operatorname{Var}(Z) = 1023 / 4 = 255.75$, tức là tổng các phương sai.
2. Biến cố là $\lvert Z - 511.5 \rvert \ge 102.3$, nên bất đẳng thức Chebyshev cho cận trên $255.75 / 102.3^2 \approx 0.0244$.
3. Như trong @ex:indep-sum-pairwise, $Z = 0$ với hạt giống $x = 0$, và $Z = 2^{k-1} = 512$ với mỗi hạt giống trong $1023$ hạt giống còn lại. Vậy $\mathbb{P}(Z = 0) = 2^{-10}$ và $\mathbb{P}(Z = 512) = 1 - 2^{-10}$. Vì $512 / 1023 \approx 0.5005$, chỉ $Z = 0$ nằm trong biến cố, và xác suất chính xác của nó là $2^{-10} \approx 0.000977$. Cận lớn hơn $25$ lần. Với $1023$ bit cân đối độc lập toàn phần, phân phối nhị thức cho khoảng $1.6 \cdot 10^{-10}$.
:::

::: solution exr:indep-positive-io
1. Cho $\pi$ là một hoán vị hữu hạn, và gọi $N$ là vị trí lớn nhất mà nó di chuyển. Các tổng riêng của $x \circ \pi$ và $x$ bằng nhau khi $n \ge N$, nên $S_n > 0$ với vô hạn $n$ ở cả hai dãy hoặc ở không dãy nào.
2. Lấy $x = (-1, +1, -1, +1, \ldots)$, với các tổng riêng $-1, 0, -1, 0, \ldots$, không bao giờ dương. Chỉ thay đổi bước đầu tiên: $x' = (+1, +1, -1, +1, -1, \ldots)$ có các tổng riêng $1, 2, 1, 2, \ldots$, luôn dương. Một biến cố đuôi nằm trong $\sigma(X_2, X_3, \ldots)$, nên nó có dạng $\{(X_2, X_3, \ldots) \in B\}$ với một tập $B$, và nó không thể tách $x$ khỏi $x'$.
3. Các bước có phân phối đối xứng và khác $0$, nên phần 3 của @prop:indep-walk-return-01 cho $\limsup_n S_n = +\infty$ hầu chắc chắn. Vậy xác suất bằng $1$.
:::

::: solution exr:indep-limsup-tail
1. Với mỗi $m$, $\limsup_n X_n = \limsup_{n \ge m} X_n$ đo được đối với $\sigma(X_m, X_{m+1}, \ldots)$. Với các trung bình, $S_n / n = S_{m-1} / n + (S_n - S_{m-1}) / n$, và số hạng thứ nhất dần tới $0$, vì $S_{m-1}$ hữu hạn. Vậy $\limsup_n S_n / n = \limsup_n (S_n - S_{m-1}) / n$, và biến này đo được đối với $\sigma(X_m, X_{m+1}, \ldots)$.
2. Chứng minh tương tự vẫn đúng, vì $S_{m-1} / \sqrt{n} \to 0$.
3. Lấy $X_1$ là một bit cân đối và $X_n = 0$ với $n \ge 2$. Khi đó $\limsup_n S_n = X_1$, trong khi σ-đại số đuôi là tầm thường, nên $X_1$ không phải là một biến đuôi. Trong trường hợp tổng quát, một hoán vị hữu hạn giữ nguyên $S_n$ với $n$ lớn, nên mỗi biến cố $\{\limsup_n S_n > a\}$ có dạng $\{X \in B\}$ với một tập đối xứng $B$, và nó hoán đổi được.
4. Với các bước độc lập cùng phân phối, @prop:indep-tail-constant làm cho các biến của phần 1 và phần 2 là hằng số hầu chắc chắn. @thm:indep-hewitt-savage làm cho $\limsup_n S_n$ là hằng số hầu chắc chắn, như trong @prop:indep-walk-return-01.
:::

::: solution exr:indep-max-cut
1. Cho $\{a, b\}$ là một cạnh. Các mặt nạ $a + 1$ và $b + 1$ khác nhau và nằm giữa $1$ và $2^k - 1$, nên theo @prop:indep-xor hai bit là các bit cân đối độc lập, và chúng khác nhau với xác suất $\frac12$. Lát cắt là tổng các hàm chỉ thị của $m$ cạnh, nên trung bình của nó theo hạt giống đều là $m / 2$. Hạt giống có phân phối đều trên $2^k$ hạt giống, nên đây đúng là trung bình trên các hạt giống.
2. Với các đỉnh $0, \ldots, 4$ và các cạnh $\{j, j + 1 \bmod 5\}$, các hạt giống $0, \ldots, 7$ cho các lát cắt $0, 4, 2, 2, 2, 4, 2, 4$. Trung bình của chúng là $20 / 8 = 2.5 = 5/2$. Lát cắt tốt nhất là $4$. Một chu trình lẻ không có lát cắt nào chứa cả $5$ cạnh, vì khi đó các màu sẽ xen kẽ quanh chu trình. Vậy $4$ là một lát cắt lớn nhất.
:::

::: solution exr:indep-radius-laws
1. Theo công thức đuôi (@prop:fub-tail-formula), $\mathbb{E}[\log^+ \lvert X_1 \rvert] = \int_0^\infty \mathbb{P}(\lvert X_1 \rvert > e^u) \, du$. Với phân phối Cauchy, $\mathbb{P}(\lvert X_1 \rvert > t) \le 2 / (\pi t)$, nên tích phân hữu hạn và $R = 1$ hầu chắc chắn.
2. $\mathbb{E}[\log^+ \lvert X_1 \rvert] \ge \int_1^\infty \mathbb{P}(\lvert X_1 \rvert > e^u) \, du = \int_1^\infty \frac{du}{u} = \infty$, nên $R = 0$ hầu chắc chắn.
3. $\log^+ \lvert X_1 \rvert = 0$, và $X_1$ không bằng $0$ hầu chắc chắn, nên $R = 1$ hầu chắc chắn. Phần lớn các hệ số bằng $0$, nhưng vô hạn hệ số bằng $1$.
:::

::: solution exr:indep-infinite-mean
1. Với $Y \ge 0$, $\mathbb{E}[Y] \le \sum_{n \ge 0} \mathbb{P}(Y > n)$, vì $Y \le \sum_{n \ge 0} \mathbf{1}\{Y > n\}$. Lấy $Y = \lvert X_1 \rvert / K$. Khi đó $\sum_{n \ge 0} \mathbb{P}(\lvert X_1 \rvert > Kn) = \infty$, và các $X_n$ có cùng một phân phối, nên $\sum_{n \ge 1} \mathbb{P}(\lvert X_n \rvert > Kn) = \infty$.
2. Các biến cố $\{\lvert X_n \rvert > Kn\}$ độc lập, nên theo @thm:borel-cantelli-second vô hạn biến cố trong số đó xảy ra, với xác suất $1$. Khi đó $\limsup_n \lvert X_n \rvert / n \ge K$ hầu chắc chắn. Lấy $K = 1, 2, \ldots$ và lấy giao của đếm được các biến cố này.
3. Trên biến cố $S_n / n \to c$ với $c$ hữu hạn, gợi ý cho $X_n / n \to c - c = 0$. Theo phần 2, biến cố này có xác suất $0$.
:::

::: solution exr:indep-grouping-proof
1. Cho $\mathcal{P}_k$ là lớp các giao hữu hạn $A_{i_1} \cap \cdots \cap A_{i_r}$ với các $i_j \in I_k$ phân biệt và $A_{i_j} \in \mathcal{F}_{i_j}$. Giao của hai tập như vậy lại là một tập như vậy, vì hai biến cố của cùng một $\mathcal{F}_i$ giao nhau thành một biến cố của $\mathcal{F}_i$. Vậy $\mathcal{P}_k$ là một π-hệ. Nó chứa mỗi $\mathcal{F}_i$ với $i \in I_k$ và nằm trong $\mathcal{G}_k$, nên nó sinh ra $\mathcal{G}_k$. Với các $k_1, \ldots, k_s$ phân biệt và $C_j \in \mathcal{P}_{k_j}$, các tập chỉ số của các $C_j$ rời nhau, vì các $I_k$ rời nhau. Tính độc lập của các $\mathcal{F}_i$ cho $\mathbb{P}(C_1 \cap \cdots \cap C_s)$ bằng tích các xác suất của mọi biến cố $A_i$ trong các $C_j$, và tích này bằng $\mathbb{P}(C_1) \cdots \mathbb{P}(C_s)$. Bây giờ @thm:indep-pi-system áp dụng được.
2. Lấy các khối $\{1, 2\}$, $\{3, 4, 5\}$ và $\{6, 7, \ldots\}$. Ánh xạ $\omega \mapsto (X_6(\omega), X_7(\omega), \ldots)$ đo được từ $\sigma(X_6, X_7, \ldots)$ vào σ-đại số tích, nên $h(X_6, X_7, \ldots)$ đo được đối với $\mathcal{G}_3$. Tương tự, $f(X_1, X_2)$ đo được đối với $\mathcal{G}_1$ và $g(X_3, X_4, X_5)$ đo được đối với $\mathcal{G}_2$. Phần 1 cho tính độc lập.
3. Lấy các bit $B_1$, $B_2$ và $B_3 = B_1 \oplus B_2$ của @ex:indep-xor, chúng độc lập từng đôi. Các khối $\{1, 2\}$ và $\{3\}$ rời nhau, nhưng $B_3$ là một hàm của $(B_1, B_2)$, và nó không phải là hằng số. Vậy $\sigma(B_1, B_2)$ và $\sigma(B_3)$ không độc lập.
:::

::: solution exr:indep-kochen-stone
1. Theo bất đẳng thức Cauchy-Schwarz, $\mathbb{E}[Z]^2 = \mathbb{E}[Z \mathbf{1}\{Z > 0\}]^2 \le \mathbb{E}[Z^2] \, \mathbb{P}(Z > 0)$.
2. Cố định $k$ và lấy $Z = N_n - N_{k-1}$, số các $A_j$ với $k \le j \le n$ xảy ra. Khi đó $\{Z > 0\} = \bigcup_{j=k}^n A_j$, $\mathbb{E}[Z] = m_n - m_{k-1}$, và $0 \le Z \le N_n$ cho $\mathbb{E}[Z^2] \le \mathbb{E}[N_n^2]$. Vậy
$$ \mathbb{P}\Big( \bigcup_{j \ge k} A_j \Big) \ge \frac{(m_n - m_{k-1})^2}{\mathbb{E}[N_n^2]} = \Big(1 - \frac{m_{k-1}}{m_n}\Big)^2 \frac{m_n^2}{\mathbb{E}[N_n^2]} $$
với mọi $n \ge k$. Vì $m_n \to \infty$, thừa số thứ nhất dần tới $1$, nên vế trái ít nhất bằng $\limsup_n m_n^2 / \mathbb{E}[N_n^2]$. Cho $k \to \infty$: các hợp giảm về $\limsup_n A_n$.
3. $\mathbb{E}[N_n^2] = \operatorname{Var}(N_n) + m_n^2$, nên $m_n^2 / \mathbb{E}[N_n^2] = 1 / (1 + \operatorname{Var}(N_n) / m_n^2) \to 1$. Phần 2 cho $\mathbb{P}(\limsup_n A_n) = 1$.
:::

::: solution exr:indep-hewitt-savage-iid
1. Các biến hằng độc lập với nhau và với $X_1$. Tập $B = \{x : x_n = 1 \text{ với ít nhất một } n\}$ đối xứng, nên biến cố $\{X \in B\} = \{X_1 = 1\}$ hoán đổi được, và xác suất của nó bằng $\frac12$. Các biến không có cùng một phân phối.
2. Chứng minh dùng sự kiện hoán vị $\pi$ đổi chỗ hai khối giữ nguyên phân phối của dãy. Điều này cho $\mathbb{P}(A \mathbin{\triangle} A'_n) = \mathbb{P}(A \mathbin{\triangle} A_n)$ và $\mathbb{P}(A'_n) = \mathbb{P}(A_n)$. Ở đây phép đổi chỗ đưa $X_1$ tới vị trí $n + 1$, và phân phối thay đổi.
3. Một hoán vị hữu hạn giữ nguyên $S_n$ với $n$ lớn hơn vị trí lớn nhất mà nó di chuyển, nên biến cố này hoán đổi được. Theo @thm:indep-hewitt-savage, xác suất của nó bằng $0$ hoặc $1$.
:::

::: solution exr:indep-longest-run-biased
Đặt $\ell(n) = \log_{1/p} n$, để $p^{\ell(n)} = 1/n$. Cố định $\varepsilon \in (0, 1)$.

Cận trên. Gọi $A_k$ là biến cố các lần tung $k, \ldots, k + r_k - 1$ đều ra mặt ngửa, với $r_k = \lceil (1 + \varepsilon) \ell(k) \rceil$. Khi đó $\mathbb{P}(A_k) = p^{r_k} \le k^{-(1 + \varepsilon)}$, có tổng hữu hạn, nên theo @thm:borel-cantelli-first chỉ hữu hạn biến cố $A_k$ xảy ra. Như trong chứng minh của @prop:indep-longest-run, nếu $L_n \ge (1 + \varepsilon) \ell(n)$ với vô hạn $n$ thì vô hạn biến cố $A_k$ xảy ra.

Cận dưới. Đặt $m = \lceil (1 - \varepsilon) \ell(n) \rceil$ và cắt $n$ lần tung đầu tiên thành $\lfloor n/m \rfloor$ khối có độ dài $m$. Khi đó $p^m \ge p \, n^{-(1 - \varepsilon)}$, và
$$ \mathbb{P}(L_n < m) \le (1 - p^m)^{\lfloor n/m \rfloor} \le \exp\big( - p \, n^{-(1 - \varepsilon)} \lfloor n/m \rfloor \big) \le \exp\Big( - \frac{p \, n^{\varepsilon}}{2m} \Big) $$
với $n$ lớn. Vì $m$ tăng như $\log n$, các cận này có tổng hữu hạn. Theo @thm:borel-cantelli-first, $L_n \ge (1 - \varepsilon) \ell(n)$ với mọi $n$ đủ lớn, hầu chắc chắn. Lấy $\varepsilon = 1/j$ với $j = 2, 3, \ldots$.
:::

::: solution exr:indep-grundbegriffe
Phụ lục phát biểu luật cho một hàm $f(x_1, x_2, \ldots)$ của các biến độc lập, sao cho xác suất có điều kiện của một biến cố về $f$, khi biết $x_1, \ldots, x_n$, bằng xác suất của biến cố đó, với mọi $n$. Trong ngôn ngữ của chương này, biến cố độc lập với $\sigma(X_1, \ldots, X_n)$ với mọi $n$, và kết luận là xác suất của nó bằng $0$ hoặc $1$. Một biến cố đuôi có tính chất này theo @thm:indep-grouping, nên @thm:indep-kolmogorov-01 là một trường hợp riêng của nó. Cả hai lập luận kết thúc theo cùng một cách: biến cố độc lập với mọi biến cố phụ thuộc vào hữu hạn biến, nên, bằng xấp xỉ hoặc bằng @thm:indep-pi-system, nó độc lập với chính nó, và $\mathbb{P}(A) = \mathbb{P}(A)^2$.

Biến cố $\sum_n X_n$ hội tụ không thay đổi khi một số hữu hạn số hạng thay đổi, nên nó nằm trong $\sigma(X_{m+1}, X_{m+2}, \ldots)$ với mọi $m$. Nó là một biến cố đuôi, và xác suất của nó bằng $0$ hoặc $1$.
:::

::: solution exr:indep-hewitt-savage-1955
Chứng minh của @thm:indep-hewitt-savage xấp xỉ biến cố bằng một biến cố của hữu hạn vị trí và đổi chỗ hai khối. Chứng minh ngắn này là chứng minh trong các sách giáo khoa sau này, chẳng hạn [@durrett2019, Section 4.1]. Hewitt và Savage lập luận theo một cách khác, qua các tập lồi của độ đo. Các phân phối đối xứng trên không gian tích tạo thành một tập lồi, và các điểm cực biên của nó đúng là các phân phối tích $\nu^{\mathbb{N}}$. Cho $A$ là một tập đối xứng với $0 < \nu^{\mathbb{N}}(A) < 1$. Khi đó các phân phối của $X$ khi biết $A$ và khi biết $A^c$ là đối xứng, và $\nu^{\mathbb{N}}$ là một hỗn hợp của chúng với các trọng số $\nu^{\mathbb{N}}(A)$ và $\nu^{\mathbb{N}}(A^c)$. Hai phân phối này khác nhau, nên $\nu^{\mathbb{N}}$ không phải là điểm cực biên, điều này sai. Vậy luật 0-1 suy ra từ định lý cấu trúc, trong khi chứng minh bằng xấp xỉ chỉ dùng tính độc lập và một phân phối chung cho mọi số hạng.

Với các bit, định lý de Finetti, mà Hewitt và Savage mở rộng, phát biểu như sau. Nếu $X_1, X_2, \ldots$ là một dãy bit hoán đổi được thì có một phân phối $\mu$ trên $[0, 1]$ với
$$ \mathbb{P}(X_1 = x_1, \ldots, X_n = x_n) = \int_0^1 \theta^{s} (1 - \theta)^{n - s} \, \mu(d\theta), \quad s = x_1 + \cdots + x_n , $$
với mọi $n$ và mọi $x \in \{0, 1\}^n$. Vậy khi biết một tham số ngẫu nhiên $\Theta$ có phân phối $\mu$, dãy là độc lập cùng phân phối.

Với $X_n = B$, trong đó $B$ là một bit cân đối, dãy là hoán đổi được, và $\mu$ đặt $\frac12$ tại $0$ và $\frac12$ tại $1$. Tập $\{x : x_n = 1 \text{ với mọi } n\}$ đối xứng, và biến cố tương ứng $\{B = 1\}$ có xác suất $\frac12$. Với bình Pólya, bắt đầu với một bi đỏ và một bi đen và thêm một bi cùng màu với bi được rút, $\mu$ là phân phối đều. Biến cố giới hạn của tỉ lệ các lần rút được bi đỏ không vượt quá $\frac12$ là hoán đổi được, và xác suất của nó bằng $\frac12$. Vậy một dãy hoán đổi được không độc lập cùng phân phối có thể có các biến cố hoán đổi được với xác suất nằm ngặt giữa $0$ và $1$.
:::

::: solution exr:indep-longest-run-compute
Phép kiểm thử `TestLongestRunCompute` cho các giá trị sau của $L_n - \log_2 n$ với các hạt giống $2, \ldots, 11$.

| $n$ | nhỏ nhất | lớn nhất |
|---|---|---|
| $10^3$ | $-1.97$ | $1.03$ |
| $10^4$ | $-3.29$ | $3.71$ |
| $10^5$ | $-2.61$ | $3.39$ |
| $10^6$ | $-2.93$ | $5.07$ |
| $10^7$ | $-3.25$ | $8.75$ |

Giá trị lớn nhất tại $10^7$ là chuỗi liên tiếp dài $32$ của hạt giống $2$ trong @ex:indep-longest-run-numbers. Bỏ nó đi thì giá trị lớn nhất là $1.75$. Các kỳ vọng chính xác là $\mathbb{E}[L_{1000}] = 9.3001$, $\mathbb{E}[L_{10^4}] = 12.6206$ và $\mathbb{E}[L_{10^5}] = 15.9424$, cách $\log_2 n - \frac23$ không quá $0.001$.

Độ phân tán không tăng theo $n$: phân phối của $L_n - \log_2 n$ giữ nguyên độ rộng, vài đơn vị, nếu không kể các chuỗi dài hiếm gặp. Vậy $L_n / \log_2 n - 1$ có cấp $1 / \log_2 n$, và sự hội tụ là chậm. Tại $n = 10^7$, một hiệu bằng $2$ vẫn ứng với $0.09$ trong tỉ số.
:::

::: solution exr:indep-lean
```lean
open MeasureTheory ProbabilityTheory Filter

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {m : ℕ → MeasurableSpace Ω} (h_le : ∀ n, m n ≤ m0) (h_indep : iIndep m μ)
    {t : Set Ω} (ht : MeasurableSet[limsup m atTop] t) :
    μ t = 0 ∨ μ t = 1 :=
  measure_eq_zero_or_one_of_indepSet_self
    ((indep_limsup_atTop_self h_le h_indep).indepSet_of_measurableSet ht ht)

example {Ω : Type*} {m0 : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    {s : ℕ → Set Ω} (hs : ∀ n, MeasurableSet (s n)) (h : iIndepSet s μ) :
    μ (limsup s atTop) = 0 ∨ μ (limsup s atTop) = 1 := by
  by_cases hsum : ∑' n, μ (s n) = ⊤
  · exact Or.inr (measure_limsup_eq_one hs h hsum)
  · exact Or.inl (measure_limsup_atTop_eq_zero hsum)
```

Chứng minh thứ nhất là chứng minh của @thm:indep-kolmogorov-01: `indep_limsup_atTop_self` nói rằng σ-đại số đuôi độc lập với chính nó, và `measure_eq_zero_or_one_of_indepSet_self` biến $\mathbb{P}(A) = \mathbb{P}(A)^2$ thành hai giá trị. Mathlib có toàn bộ phát biểu dưới tên `measure_zero_or_one_of_measurableSet_limsup_atTop`. Chứng minh thứ hai dùng hai bổ đề Borel và Cantelli, `measure_limsup_atTop_eq_zero` và `measure_limsup_eq_one`, và chia trường hợp theo tổng các xác suất. Một chứng minh qua ví dụ thứ nhất cần sự kiện $\limsup_n A_n$ đo được đối với σ-đại số đuôi của các biến cố, như trong @chk:indep-tail.
:::
