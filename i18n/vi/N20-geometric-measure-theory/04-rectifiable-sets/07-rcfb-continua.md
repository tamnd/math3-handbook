---
title: "Các tập liên thông có độ dài hữu hạn"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/07-rcfb-continua.md
source_hash: "da480a94"
translator: agent
reviewed_by: ""
---

Trong số chiều $1$, tính liên thông là một điều kiện mạnh. Ở đây, một tập compact liên thông khác rỗng được gọi là một *continuum*. Một continuum có độ dài hữu hạn không có phần thuần túy không khả trường nào có độ dài dương, và hơn nữa cả continuum là một đường cong Lipschitz. Sau đó ta dùng điều này để làm cho độ dài nhỏ nhất.

::: lemma lem:rcfb-growth (Tập liên thông có độ dài trong mỗi hình cầu)
Cho $E \subset \mathbb{R}^n$ liên thông, cho $x \in E$ và $r > 0$, và giả sử $E \not\subset B(x, r)$. Khi đó $\mathcal{H}^1(E \cap \overline{B}(x, r)) \ge r$. Nếu $E$ còn compact thì $\mathcal{H}^1(E) \ge \operatorname{diam} E$.
:::

::: proof
Hàm $u(y) = |y - x|$ có hằng số Lipschitz $1$. Tập $u(E)$ là một khoảng theo @cor:mcon-ivt, và nó chứa $0$ cùng một số $\ge r$. Vậy $[0, r] \subset u(E \cap \overline{B}(x, r))$, và @prop:haus-lipschitz cho cận cần tìm. Với khẳng định cuối, chọn $x, y \in E$ với $|x - y| = \operatorname{diam} E$ và lấy $r = |x - y|$.
:::

## Một đường cong qua mọi điểm

::: lemma lem:rcfb-first-path (Đường cong đầu tiên)
Cho $E$ là một continuum với $0 < L = \mathcal{H}^1(E) < \infty$. Khi đó có một ánh xạ $\gamma$ từ $[0, 1]$ lên $E$ (toàn ánh) với hằng số Lipschitz $8L$.
:::

::: proof
Theo @lem:rcfb-growth, $\operatorname{diam} E \le L < \infty$, và $E$ có nhiều hơn một điểm. Cho $0 < \varepsilon < \operatorname{diam} E$. Chọn các điểm $x_1, \dots, x_N \in E$ đôi một cách nhau ít nhất $\varepsilon$, với số điểm nhiều nhất có thể. Khi đó mọi điểm của $E$ cách một $x_i$ nào đó một khoảng nhỏ hơn $\varepsilon$. Không hình cầu $B(x_i, r)$ nào với $r < \frac\varepsilon2$ chứa $E$. Theo @lem:rcfb-growth, cho $r \to \frac\varepsilon2$, mỗi hình cầu trong các hình cầu rời nhau $B(x_i, \frac\varepsilon2)$ chứa một phần của $E$ có độ dài $\ge \frac\varepsilon2$. Vậy $N \le \frac{2L}{\varepsilon}$.

Nối $x_i$ và $x_j$ bằng một cạnh nếu $|x_i - x_j| < 2\varepsilon$. Đồ thị này liên thông. Nếu không, hãy chia các chỉ số thành hai lớp khác rỗng không có cạnh nào giữa chúng. Hợp của các tập $E \cap B(x_i, \varepsilon)$ trên lớp thứ nhất và hợp tương tự trên lớp thứ hai là mở trong $E$, rời nhau và phủ $E$. Điều này không thể xảy ra.

Lấy một cây khung. Một đường đi khép kín dọc theo cây dùng mỗi cạnh trong số $N - 1$ cạnh hai lần (@fig:rcfb-continua). Độ dài của nó nhỏ hơn $2(N - 1) \cdot 2\varepsilon < 8L$. Cho $\gamma_\varepsilon \colon [0, 1] \to \mathbb{R}^n$ là đường đi này với tốc độ không đổi. Theo định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli), một dãy các $\gamma_\varepsilon$ với $\varepsilon \to 0$ hội tụ đều tới một ánh xạ $\gamma$ với hằng số $8L$. Các điểm của $\gamma_\varepsilon([0, 1])$ cách $E$ không quá $\varepsilon$, nên $\gamma([0, 1]) \subset E$. Mọi điểm của $E$ cách $\gamma_\varepsilon([0, 1])$ một khoảng nhỏ hơn $\varepsilon$. Vậy điểm đó nằm trong tập compact $\gamma([0, 1])$.
:::

::: figure fig:rcfb-continua {fig=n20-rcfb-continua width=0.6}
Một cây và một đường khép kín chạy dọc theo mỗi cạnh hai lần, mỗi bên một lần. Đường này dài bằng hai bản sao của cây. Cung được thêm vào sau cùng được vẽ bằng nét đứt. Một đầu mút của nó nằm trong phần cũ, và đường khép kín đi vòng dọc theo nó.
:::

::: lemma lem:rcfb-arcs (Các cung ngắn nhất)
Cho $E$ là một continuum với $\mathcal{H}^1(E) < \infty$ và cho $x \ne y$ là các điểm của $E$. Trong các ánh xạ Lipschitz $\gamma \colon [0, 1] \to E$ với $\gamma(0) = x$ và $\gamma(1) = y$ có một ánh xạ với hằng số Lipschitz nhỏ nhất $\ell$. Nó đơn ánh, và $\mathcal{H}^1(\gamma(I)) = \ell |I|$ với mọi khoảng $I \subset [0, 1]$.
:::

::: proof
Theo @lem:rcfb-first-path có một ánh xạ như vậy: lấy một phần của đường cong ở đó. Theo @thm:asc-arzela-ascoli, cận dưới đúng $\ell$ của các hằng số đạt được tại một ánh xạ $\gamma$, và $\ell > 0$. Giả sử $\gamma(s) = \gamma(t)$ với một cặp $s < t$ nào đó. Bỏ đi khoảng $(s, t)$ và kéo giãn phần còn lại thành $[0, 1]$. Ánh xạ mới có hằng số $\ell (1 - t + s) < \ell$, mâu thuẫn. Vậy $\gamma$ đơn ánh.

Độ dài của đường cong $\gamma$ không quá $\ell$. Nếu độ dài nhỏ hơn thì tham số hóa của đường cong này với tốc độ không đổi sẽ có hằng số nhỏ hơn. Vậy độ dài của nó là $\ell$. Độ dài của $\gamma$ trên một khoảng $I$ không quá $\ell |I|$, và các độ dài cộng lại với nhau. Vậy ta có đẳng thức với mỗi $I$. Theo phần 1 của @prop:arco-surfaces, độ dài của một đường cong Lipschitz đơn ánh là độ đo $\mathcal{H}^1$ của ảnh của nó.
:::

::: theorem thm:rcfb-continua (Các continuum có độ dài hữu hạn)
Cho $E \subset \mathbb{R}^n$ là một tập compact liên thông khác rỗng với $L = \mathcal{H}^1(E) < \infty$. Khi đó có một ánh xạ $\gamma$ từ $[0, 1]$ lên $E$ (toàn ánh) với $\gamma(0) = \gamma(1)$ và với hằng số Lipschitz không quá $2L$. Nói riêng, $E$ là $1$-khả trường, và hai điểm khác nhau bất kỳ của $E$ được nối bằng một đường cong đơn ánh có độ dài hữu hạn trong $E$.
:::

::: proof
Nếu $L = 0$ thì $\operatorname{diam} E = 0$ và $\gamma$ là hằng. Cho $L > 0$. Cho $E_1$ là ảnh của một cung ngắn nhất trong $E$ giữa hai điểm khác nhau. Ta thêm từng cung một. Giả sử $E_k \subset E$ là một hợp hữu hạn các cung và $E_k \ne E$. Cho $y_k$ là một điểm của $E$ có khoảng cách $\delta_k$ lớn nhất đến $E_k$. Lấy một cung ngắn nhất trong $E$ từ $y_k$ đến một điểm của $E_k$, và dừng nó tại điểm đầu tiên $a_k$ thuộc $E_k$. Cho $\Gamma_k$ là phần từ $y_k$ đến $a_k$, và đặt $E_{k+1} = E_k \cup \Gamma_k$.

Cung $\Gamma_k$ chỉ gặp $E_k$ tại điểm $a_k$, nên $\mathcal{H}^1(E_{k+1}) = \mathcal{H}^1(E_k) + \mathcal{H}^1(\Gamma_k)$. Ta cũng có $\mathcal{H}^1(\Gamma_k) \ge |y_k - a_k| \ge \delta_k$. Tổng của tất cả các độ dài này không quá $L$. Vậy $\delta_k \to 0$, hoặc $E_k = E$ với một $k$ nào đó.

Có một đường khép kín $\gamma_k$ từ $[0, 1]$ lên $E_k$ với tốc độ không đổi và có độ dài $2 \mathcal{H}^1(E_k)$. Với $E_1$, hãy đi dọc theo cung rồi quay lại. Nếu đã có $\gamma_k$, hãy dừng tại một thời điểm mà nó ở $a_k$, đi dọc theo $\Gamma_k$ đến $y_k$ rồi quay lại, và đi tiếp. Việc này thêm $2 \mathcal{H}^1(\Gamma_k)$ vào độ dài. Sau đó đổi tham số để có tốc độ không đổi.

Tất cả các $\gamma_k$ có hằng số không quá $2L$. Nếu $E_k = E$ với một $k$ nào đó thì ta đã xong. Nếu không, một dãy con hội tụ đều tới một đường khép kín $\gamma$ trong $E$ với hằng số không quá $2L$. Mỗi $x \in E$ cách $\gamma_k([0, 1])$ không quá $\delta_k$, nên $x \in \gamma([0, 1])$.
:::

Nhân tử $2$ là tốt nhất. Lấy một hình sao gồm $k$ đoạn thẳng có độ dài $\frac1k$ với một đầu mút chung, để $L = 1$. Một đường đi qua tất cả $k$ đầu mút còn lại cần độ dài ít nhất $\frac2k$ giữa hai đầu mút. Vậy độ dài và hằng số của nó ít nhất là $2 - \frac2k$.

## Giới hạn của các continuum

Độ dài của một giới hạn có thể nhỏ hơn giới hạn của các độ dài. Chẳng hạn, các đường gấp khúc zíc zắc có độ dài $2$ hội tụ tới một đoạn thẳng có độ dài $1$. Nó cũng có thể lớn hơn, khi các tập không liên thông. Các tập $\{ \frac1j, \frac2j, \dots, 1 \}$ có độ dài $0$ và hội tụ tới $[0, 1]$ theo khoảng cách Hausdorff (@def:cmap-hausdorff-distance). Với các continuum, trường hợp thứ hai này không thể xảy ra.

::: lemma lem:rcfb-blaschke (Phép chọn Blaschke)
Cho $X$ là một không gian mêtric compact. Mọi dãy các tập con compact khác rỗng của $X$ có một dãy con hội tụ theo khoảng cách Hausdorff tới một tập compact khác rỗng. Nếu mọi tập của dãy liên thông thì giới hạn cũng liên thông.
:::

::: proof
Không gian $\mathcal{K}(X)$ các tập con compact khác rỗng với khoảng cách Hausdorff là đầy đủ (@thm:cmap-hausdorff-complete). Nó hoàn toàn bị chặn: cho $N$ là một tập hữu hạn sao cho mỗi điểm của $X$ cách $N$ không quá $\varepsilon$. Với $K \in \mathcal{K}(X)$, tập mọi điểm của $N$ cách $K$ không quá $\varepsilon$ có khoảng cách Hausdorff đến $K$ không quá $\varepsilon$. Vậy hữu hạn tập con khác rỗng của $N$ là đủ. Theo @thm:cpt-sequential-equivalence, không gian $\mathcal{K}(X)$ compact.

Cho $K_j \to K$ với $K_j$ liên thông, và giả sử $K = A \cup B$ với $A$ và $B$ là các tập compact khác rỗng rời nhau. Gọi $3\delta$ là khoảng cách giữa chúng. Với $j$ lớn, tập $K_j$ nằm trong hợp của các $\delta$-lân cận mở của $A$ và $B$. Hai lân cận này rời nhau, và $K_j$ gặp cả hai. Điều này không thể xảy ra.
:::

::: theorem thm:rcfb-golab (Định lý Gołąb)
Cho $E_j \subset \mathbb{R}^n$ là các tập compact liên thông khác rỗng hội tụ theo khoảng cách Hausdorff tới một tập compact khác rỗng $E$. Khi đó $E$ liên thông, và
$$ \mathcal{H}^1(E) \le \liminf_{j \to \infty} \mathcal{H}^1(E_j) . $$ {#eq:rcfb-golab}
:::

**Định lý Gołąb** cần một chứng minh gồm ba bước. Bước thứ nhất mất một nhân tử $2$, và các tiếp tuyến của $E$ lấy lại nhân tử đó.

::: proof
Mọi tập đều nằm trong một hình cầu đóng, nên $E$ liên thông theo @lem:rcfb-blaschke. Gọi $\ell$ là giới hạn dưới. Ta có thể giả sử $\ell < \infty$ và $\operatorname{diam} E > 0$, và, với một dãy con, giả sử $\mathcal{H}^1(E_j) \to \ell$. Các độ đo $\mu_j = \mathcal{H}^1 \llcorner E_j$ bị chặn. Theo @thm:hcov-weak-compactness, ta có thể giả sử chúng hội tụ yếu-sao tới một độ đo Radon $\mu$. Theo @prop:hcov-weak-limits, $\mu(\mathbb{R}^n) \le \ell$, và $\mu(\overline{B}(x, r)) \ge \limsup_j \mu_j(\overline{B}(x, r))$ với mọi hình cầu đóng.

*Bước 1: $\mathcal{H}^1(E) \le 2\ell$.* Cho $x \in E$ và $0 < s < r < \frac12 \operatorname{diam} E$. Có các $x_j \in E_j$ với $x_j \to x$. Với $j$ lớn, đường kính của $E_j$ lớn hơn $2s$, nên $E_j \not\subset B(x_j, s)$, và $\overline{B}(x_j, s) \subset \overline{B}(x, r)$. Theo @lem:rcfb-growth, $\mu_j(\overline{B}(x, r)) \ge s$. Do đó $\mu(\overline{B}(x, r)) \ge s$, và cho $s \to r$ ta được $\mu(\overline{B}(x, r)) \ge r$. Vậy $\Theta^{*1}(\mu, x) \ge \frac12$ trên $E$, và @thm:hcov-density-comparison cho $\frac12 \mathcal{H}^1(E) \le \mu(E) \le \ell$.

*Bước 2: các dải mỏng.* Bây giờ $E$ là một continuum có độ dài hữu hạn. Theo @thm:rcfb-continua nó là $1$-khả trường, nên nó có đường thẳng tiếp xúc xấp xỉ tại hầu hết mọi điểm. Cho $x$ là một điểm như vậy, đặt $T = T_xE$, cho $e$ là một vectơ đơn vị của $T$, và cho $0 < \varepsilon < \frac14$. Ta khẳng định rằng với mọi $r$ nhỏ ta có
$$ E \cap \overline{B}(x, 2r) \subset \{ y : |P_{T^\perp}(y - x)| \le \varepsilon r \} . $$ {#eq:rcfb-strip}
Giả sử có $r_i \to 0$ và các điểm $y_i \in E \cap \overline{B}(x, 2r_i)$ nằm ngoài các dải. Theo @lem:rcfb-growth, hình cầu $\overline{B}(y_i, \frac12 \varepsilon r_i)$ chứa một phần của $E$ có độ dài ít nhất $\frac12 \varepsilon r_i$. Hình cầu này nằm trong $x + r_i K$ với tập compact $K = \{ w : |w| \le 3, \ |P_{T^\perp} w| \ge \frac\varepsilon2 \}$. Nhưng $K \cap T$ rỗng, nên $r_i^{-1} \mathcal{H}^1(E \cap (x + r_i K)) \to 0$ theo @prop:hcov-weak-limits. Đây là một mâu thuẫn.

Ngoài ra, với mọi $r$ nhỏ và mọi số nguyên $i$ có $|i\varepsilon| \le 1 - \varepsilon$, tập $E$ gặp hình cầu mở $B(x + i\varepsilon r e, \varepsilon r)$. Thật vậy, các độ đo $\mathcal{H}^1 \llcorner \eta_{x,r}(E)$ hội tụ tới $\mathcal{H}^1 \llcorner T$, và $T$ có độ dài dương trong mỗi hình cầu $B(i\varepsilon e, \varepsilon)$.

*Bước 3: các tập $E_j$ đi ngang qua hình cầu.* Cố định một $r < \frac14 \operatorname{diam} E$ như vậy. Với $j$ lớn, các điều sau đúng. Tập $E_j$ không nằm trong $\overline{B}(x, r)$. Nó gặp mỗi hình cầu trong số hữu hạn hình cầu $B(x + i\varepsilon r e, \varepsilon r)$. Và mỗi $y \in E_j \cap \overline{B}(x, r)$ có $|P_{T^\perp}(y - x)| \le 2\varepsilon r$, vì có một điểm của $E$ cách $y$ không quá $\varepsilon r$.

Đặt $p(y) = (y - x) \cdot e$, đặt $A = p(E_j \cap \overline{B}(x, r))$, một tập compact, và đặt $\rho = \sqrt{1 - 4\varepsilon^2} \, r$. Ta khẳng định rằng $(-\rho, \rho) \setminus A$ là rỗng hoặc là một khoảng. Giả sử $s < a < t$ với $a \in A$ và với $s, t \in (-\rho, \rho) \setminus A$. Xét tập
$$ S = \{ y \in E_j \cap \overline{B}(x, r) : s \le p(y) \le t \} = \{ y \in E_j \cap \overline{B}(x, r) : s < p(y) < t \} . $$
Nó compact và khác rỗng. Mỗi $y \in S$ thỏa mãn $|y - x|^2 < \rho^2 + 4\varepsilon^2 r^2 = r^2$. Vậy $S = \{ y \in E_j \cap B(x, r) : s < p(y) < t \}$ cũng mở trong $E_j$. Vì $E_j$ liên thông, ta có $S = E_j$. Nhưng $E_j \not\subset \overline{B}(x, r)$, mâu thuẫn.

Khoảng còn thiếu có độ dài không quá $3\varepsilon r$. Thật vậy, với một khoảng dài hơn $(a, b) \subset (-r, r)$, khoảng $(a + \varepsilon r, b - \varepsilon r)$ dài hơn $\varepsilon r$ và chứa một $i\varepsilon r$ nào đó với $|i\varepsilon| \le 1 - \varepsilon$. Tập $E_j$ có một điểm trong $B(x + i\varepsilon r e, \varepsilon r) \subset B(x, r)$, và ảnh của điểm đó dưới $p$ nằm trong $(a, b)$.

Ánh xạ $p$ có hằng số Lipschitz $1$. Vậy $\mu_j(\overline{B}(x, r)) \ge |A| \ge 2\rho - 3\varepsilon r$ với $j$ lớn, và ta có
$$ \frac{\mu(\overline{B}(x, r))}{2r} \ge \sqrt{1 - 4\varepsilon^2} - \tfrac32 \varepsilon \qquad \text{với mọi số nhỏ } r . $$
Cho $\varepsilon \to 0$, ta được $\Theta_*^1(\mu, x) \ge 1$ tại hầu hết mọi $x \in E$. Theo @thm:hcov-density-comparison, $\mathcal{H}^1(E) \le \mu(E) \le \ell$.
:::

::: corollary cor:rcfb-steiner (Các mạng ngắn nhất)
Cho $p_1, \dots, p_k$ là các điểm của $\mathbb{R}^n$. Trong tất cả các tập compact liên thông chứa các điểm này có một tập với độ dài $\mathcal{H}^1$ nhỏ nhất.
:::

::: proof
Các đoạn thẳng từ $p_1$ đến các điểm còn lại tạo thành một tập như vậy có độ dài hữu hạn, nên cận dưới đúng $\ell$ của các độ dài là hữu hạn. Lấy các tập $E_j$ với $\mathcal{H}^1(E_j) \to \ell$ và $\mathcal{H}^1(E_j) \le \ell + 1$. Theo @lem:rcfb-growth, mọi $E_j$ nằm trong $\overline{B}(p_1, \ell + 1)$. Theo @lem:rcfb-blaschke, một dãy con hội tụ tới một tập compact liên thông $E$. Nó chứa các điểm $p_i$, và $\mathcal{H}^1(E) \le \ell$ theo @thm:rcfb-golab. Vậy $E$ là một trong các tập đang xét, và độ dài của nó là nhỏ nhất.
:::

::: example ex:rcfb-square-net (Các đỉnh của một hình vuông)
Ba cạnh của hình vuông đơn vị tạo thành một mạng có độ dài $3$. Hai đường chéo có tổng độ dài $2\sqrt2 = 2.828\ldots$ Một mạng ngắn hơn có hai điểm nối, tại các điểm $\big( \frac{1}{2\sqrt3}, \frac12 \big)$ và $\big( 1 - \frac{1}{2\sqrt3}, \frac12 \big)$. Mỗi đỉnh cách điểm nối gần hơn một khoảng $\sqrt{\frac{1}{12} + \frac14} = \frac{1}{\sqrt3}$. Hai điểm nối cách nhau $1 - \frac{1}{\sqrt3}$. Vậy độ dài là
$$ \frac{4}{\sqrt3} + 1 - \frac{1}{\sqrt3} = 1 + \sqrt3 = 2.732\ldots $$
Tại mỗi điểm nối, ba đoạn thẳng gặp nhau với các góc $120$ độ. Hệ quả nói rằng có một mạng ngắn nhất. Nó không nói rằng mạng này là ngắn nhất, và ta không chứng minh điều đó ở đây.
:::

::: check chk:rcfb-continua
1. Continuum nào có độ dài vô hạn không phải là ảnh của $[0, 1]$ dưới bất kỳ ánh xạ liên tục nào?
2. Chứng minh của @thm:rcfb-golab dùng ở đâu việc các $E_j$ liên thông?
3. Cho mỗi $E_j$ có không quá hai phần liên thông. Khi đó @eq:rcfb-golab còn đúng không?
:::
