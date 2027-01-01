---
title: "Đếm từ việc lấy mẫu"
source: content/D15-randomized-algorithms/10-counting-and-sampling/04-cntg-jvv-counting.md
source_hash: "bd2d8a3e"
translator: agent
reviewed_by: ""
---

Một xích Markov chạy trong một số bước cố định cho các mẫu có phân phối gần với phân phối đều, nhưng không bằng nó. Khi đó tỉ lệ các mẫu nằm trong một tập con ước lượng một số hơi sai. Mục này chứng minh rằng sai số là nhỏ khi dung sai của bộ lấy mẫu nhỏ so với $1/\ell$, và mục này cho tất cả các hằng số.

::: lemma lem:cntg-biased-ratios (Các tỉ số bị chệch) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the laws as PMF"}
Cho $A$ là một tập hữu hạn, cho $B \subseteq A$ với $\rho = |B|/|A|$, và cho $u$ là phân phối đều trên $A$. Cho $\nu$ là một phân phối trên $A \cup \{\bot\}$ với $d_{TV}(\nu, u) \le \eta$. Khi đó $|\nu(B) - \rho| \le \eta$. Nếu thêm vào đó $\rho \ge \frac12$ thì
$$
(1 - 2\eta) \, \rho \le \nu(B) \le (1 + 2\eta) \, \rho .
$$
Nói riêng, với $\eta = \varepsilon/(6\ell)$, tỉ lệ $\nu(B)$ nằm giữa $(1 - \frac{\varepsilon}{3\ell})\rho$ và $(1 + \frac{\varepsilon}{3\ell})\rho$.
:::

::: proof
Ta có $u(B) = \rho$. Khoảng cách biến phân toàn phần là giá trị lớn nhất của $|\nu(C) - u(C)|$ trên các tập con $C$ của $A \cup \{\bot\}$ (@def:total-variation). Với $C = B$, điều này cho $|\nu(B) - \rho| \le \eta$. Nếu $\rho \ge \frac12$ thì $\eta \le 2\eta\rho$, nên $\rho - 2\eta\rho \le \nu(B) \le \rho + 2\eta\rho$. Câu cuối cùng là trường hợp $2\eta = \varepsilon/(3\ell)$.
:::

Giả thiết $\rho \ge \frac12$ là quan trọng. Một sai số cộng $\eta$ là một sai số tương đối $\eta/\rho$, và với một tỉ lệ $\rho$ nhỏ, nó có thể lớn hơn chính tỉ lệ đó.

::: theorem thm:cntg-jvv-counting (Đếm từ việc lấy mẫu) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Cho $\ell \ge 1$ và cho $A_0 \subseteq A_1 \subseteq \dots \subseteq A_\ell$ là các tập hữu hạn khác rỗng với
$$
\rho_i = \frac{|A_{i-1}|}{|A_i|} \ge \frac12 \qquad (1 \le i \le \ell).
$$
Cho $0 < \varepsilon \le 1$, $\eta = \varepsilon/(6\ell)$ và $s = \lceil 1152 \ell/\varepsilon^2 \rceil$. Với mỗi $i$, hãy rút $s$ mẫu từ một bộ lấy mẫu cho $A_i$ có đầu ra với phân phối cách phân phối đều trên $A_i$ không quá $\eta$, với các bit ngẫu nhiên độc lập cho cả $\ell s$ lần gọi. Cho $X_i$ là tỉ lệ các mẫu cho $A_i$ nằm trong $A_{i-1}$, và cho $Y = X_1 \cdots X_\ell$. Khi đó với xác suất ít nhất là $\frac78$, cả hai bất đẳng thức
$$
(1 - \varepsilon)|A_0| \le |A_\ell| \, Y \le (1 + \varepsilon)|A_0|
    \quad \text{và} \quad
    (1 - \varepsilon)|A_\ell| \le \frac{|A_0|}{Y}
    \le (1 + \varepsilon)|A_\ell|
$$
đều đúng. Trung vị của $2k + 1 \ge 8 \ln(1/\delta)$ lần chạy độc lập của một trong hai ước lượng là một ước lượng $(\varepsilon, \delta)$.
:::

Dạng thứ nhất đếm đầu nhỏ $A_0$ khi đã biết kích thước của đầu lớn, như với các cách tô màu trong @sec:cntg-colourings. Dạng thứ hai đếm đầu lớn, như với các cặp ghép, ở đó $A_0 = \mathcal{M}(G_0)$ có một phần tử.

::: proof
Chứng minh có ba bước. Thứ nhất, @lem:cntg-biased-ratios đặt mỗi trung bình $\mu_i$ trong phạm vi thừa số $1 \pm \varepsilon/(3\ell)$ của $\rho_i$. Thứ hai, @thm:cntg-product-estimator với độ chính xác $\varepsilon/6$ đặt $Y$ trong phạm vi thừa số $1 \pm \varepsilon/6$ của $\prod \mu_i$ với xác suất ít nhất là $\frac78$. Thứ ba, hai khoảng này nhân với nhau thành một khoảng cho $Y/P$, trong đó $P = |A_0|/|A_\ell|$, và khoảng này cho cả hai ước lượng.

Cho $\nu_i$ là phân phối của một mẫu cho $A_i$ và $\mu_i = \nu_i(A_{i-1})$. Ta có $\eta \le \frac16$, vì $\varepsilon \le 1$ và $\ell \ge 1$. Theo @lem:cntg-biased-ratios,
$$
\Big(1 - \frac{\varepsilon}{3\ell}\Big) \rho_i \le \mu_i
    \le \Big(1 + \frac{\varepsilon}{3\ell}\Big) \rho_i ,
$$
và $\mu_i \ge \rho_i - \eta \ge \frac12 - \frac16 = \frac13$. Các mẫu là độc lập, nên $s X_i$ có phân phối nhị thức với các tham số $s$ và $\mu_i$, và các $X_i$ là độc lập. Khi đó $\mathbb{E} X_i = \mu_i$ và
$$
\operatorname{Var} X_i = \frac{\mu_i (1 - \mu_i)}{s}
    = \frac{\mu_i^2}{s} \Big(\frac{1}{\mu_i} - 1\Big)
    \le \frac{2 \mu_i^2}{s} .
$$
Hãy áp dụng @thm:cntg-product-estimator với $c = 2$ và độ chính xác $\varepsilon/6$. Định lý cần $s \ge 16 \cdot 2 \cdot \ell/(\varepsilon/6)^2 = 1152 \ell/\varepsilon^2$, và điều này đúng. Vậy với xác suất ít nhất là $\frac78$,
$$
\Big(1 - \frac{\varepsilon}{6}\Big) \prod_{i=1}^{\ell} \mu_i \le Y
    \le \Big(1 + \frac{\varepsilon}{6}\Big) \prod_{i=1}^{\ell} \mu_i .
$$ {#eq:cntg-good-event}

Cho $P = \rho_1 \cdots \rho_\ell = |A_0|/|A_\ell|$, theo tích thu gọn. Chúng ta so sánh $\prod \mu_i$ với $P$. Bất đẳng thức Bernoulli $(1 - t)^\ell \ge 1 - \ell t$ với $0 \le t \le 1$ cho $(1 - \frac{\varepsilon}{3\ell})^\ell \ge 1 - \frac{\varepsilon}{3}$. Bất đẳng thức $1 + t \le e^t$ cho $(1 + \frac{\varepsilon}{3\ell})^\ell \le e^{\varepsilon/3}$. Vậy
$$
1 - \frac{\varepsilon}{3} \le \frac{1}{P} \prod_{i=1}^{\ell} \mu_i
    \le e^{\varepsilon/3} .
$$
Trên biến cố @eq:cntg-good-event, cận dưới cho $Y/P$ là
$$
\Big(1 - \frac{\varepsilon}{6}\Big)\Big(1 - \frac{\varepsilon}{3}\Big)
    = 1 - \frac{\varepsilon}{2} + \frac{\varepsilon^2}{18}
    \ge 1 - \frac{\varepsilon}{2} .
$$
Với cận trên, chúng ta dùng $e^t \le 1 + t + t^2$ với $0 \le t \le 1$, từ chứng minh của @thm:cntg-product-estimator, với $t = \varepsilon/3$:
$$
\Big(1 + \frac{\varepsilon}{6}\Big) e^{\varepsilon/3}
    \le \Big(1 + \frac{\varepsilon}{6}\Big)
    \Big(1 + \frac{\varepsilon}{3} + \frac{\varepsilon^2}{9}\Big)
    = 1 + \frac{\varepsilon}{2} + \frac{\varepsilon^2}{6}
    + \frac{\varepsilon^3}{54} .
$$
Vì $\varepsilon \le 1$, vế phải không quá $1 + \varepsilon(\frac12 + \frac16 + \frac{1}{54}) = 1 + \frac{37}{54}\varepsilon$. Vậy trên biến cố @eq:cntg-good-event,
$$
1 - \frac{\varepsilon}{2} \le \frac{Y}{P}
    \le 1 + \frac{37}{54} \, \varepsilon .
$$ {#eq:cntg-ratio-window}

Khẳng định thứ nhất suy ra từ đây, vì $|A_\ell| \, Y = |A_0| \cdot Y/P$. Với khẳng định thứ hai, $|A_0|/Y = |A_\ell| \cdot P/Y$, và theo @eq:cntg-ratio-window, $Y > 0$ và
$$
\frac{1}{1 + \frac{37}{54}\varepsilon} \le \frac{P}{Y}
    \le \frac{1}{1 - \varepsilon/2} .
$$
Vế trái ít nhất là $1 - \frac{37}{54}\varepsilon \ge 1 - \varepsilon$. Vế phải không quá $1 + \varepsilon$, vì $(1 + \varepsilon)(1 - \varepsilon/2) = 1 + \varepsilon(1 - \varepsilon)/2 \ge 1$. Cuối cùng, mỗi lần chạy thất bại với xác suất không quá $\frac18 \le \frac14$, nên mẹo trung vị (@prop:bins-median-trick, với $\theta$ là số đếm thật và sai số bằng $\varepsilon$ nhân với số đó) cho khẳng định về trung vị.
:::

Cái giá của một lần chạy là $\ell s = \lceil 1152 \ell/\varepsilon^2 \rceil \ell$ lần gọi bộ lấy mẫu với dung sai $\varepsilon/(6\ell)$, và cùng số phép kiểm tra thuộc tập. Nếu các tập đến từ một đầu vào $x$ với $\ell$ bị chặn bởi một đa thức theo $|x|$, và bộ lấy mẫu là thời gian đa thức đầy đủ, thì thời gian của một lần gọi là đa thức theo $|x|$ và $\ln(6\ell/\varepsilon)$. Vậy toàn bộ phương pháp là một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ.

::: example ex:cntg-matchings-scheme (Một bộ lấy mẫu cho các cặp ghép cho một sơ đồ)
Với một đồ thị $G$ có $m \ge 1$ cạnh, hãy lấy $A_i = \mathcal{M}(G_i)$ với $0 \le i \le m$. Các tập này lồng nhau, và $\rho_i \ge \frac12$ theo @prop:cntg-matching-ratios. Một cặp ghép của $G_i$ nằm trong $A_{i-1}$ nếu nó không chứa $e_i$, và điều này dễ kiểm tra. Và $|A_0| = 1$. Vậy một bộ lấy mẫu gần đều thời gian đa thức đầy đủ cho các cặp ghép cho một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho $|\mathcal{M}(G)|$, với ước lượng $1/Y$. Với $P_8$ và $\varepsilon = \frac12$, định lý đòi dung sai $\frac{1}{84}$ và $s = 1152 \cdot 7 \cdot 4 = 32256$ mẫu cho mỗi tỉ số. Jerrum chứng minh cùng phép quy dẫn đó với cùng dung sai $\varepsilon/(6m)$ và chỉ $\lceil 74 m/\varepsilon^2 \rceil$ mẫu cho mỗi tỉ số, bằng một cách đếm sai số kỹ hơn [@jerrum2003, Proposition 3.4]. Chương 11 cho một xích Markov trên các cặp ghép trộn trong thời gian đa thức, và do đó cho một bộ lấy mẫu loại này.
:::

Jerrum, Valiant và Vazirani đã chứng minh rằng với các bài toán tự quy dẫn, một sơ đồ xấp xỉ và một [[almost-uniform-sampler|bộ lấy mẫu gần đều]], cả hai đều thời gian đa thức đầy đủ, hoặc cùng tồn tại hoặc cùng không tồn tại [@jerrumvaliantvazirani1986; @jerrum2003, Section 3.2]. Định lý ở trên là một nửa, dưới dạng một dãy các tập lồng nhau; dạng này bao gồm các cặp ghép, các tập độc lập (@exr:cntg-independent-sets) và các cách tô màu. Nửa kia là @thm:cntg-jvv-sampling. Với một nút của một cây có $k$ con, con có số đếm lớn nhất có tỉ lệ ít nhất là $1/k$, và @exr:cntg-bias-constants cho các hằng số với các tỉ lệ ít nhất là $1/k$.

::: pitfall pit:cntg-fixed-tolerance (Một dung sai cố định là không đủ)
Dung sai của bộ lấy mẫu phải giảm như $1/\ell$. Với một dung sai cố định $\eta$, @lem:cntg-biased-ratios cho phép mỗi $\mu_i$ nhỏ đến $(1 - 2\eta)\rho_i$, và một bộ lấy mẫu có thể đạt cận này khi $\rho_i = \frac12$: nó chuyển khối lượng $\eta$ từ $A_{i-1}$ sang $\bot$. Khi đó, nếu mọi $\rho_i$ bằng $\frac12$ thì tích của các trung bình là $(1 - 2\eta)^\ell P$. Với $\eta = 0.01$ và $\ell = 1000$, số này vào khoảng $1.7 \cdot 10^{-9}$ nhân với $P$, và không số mẫu nào sửa được điều đó.
:::

::: check chk:cntg-jvv-counting

1. Hãy cho dung sai và số mẫu $s$ cho mỗi tỉ số mà @thm:cntg-jvv-counting đòi khi $\ell = 10$ và $\varepsilon = \frac12$.
2. Trong chứng minh, cận $\mu_i \ge \frac13$ được dùng ở đâu?
:::
