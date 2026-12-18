---
title: Entropy tô pô
source: content/N10-dynamical-systems/10-chaos/02-chao-entropy.md
source_hash: "3f983c6d"
translator: agent
reviewed_by: ""
---

Giả sử ta quan sát một quỹ đạo của $f$ trong $n$ bước bằng một dụng cụ không phân biệt được hai điểm gần nhau hơn $\varepsilon$. Ta có thể phân biệt được bao nhiêu quỹ đạo? Với ánh xạ nhân đôi $D$, @fig:chao-separated cho thấy $16$ điểm $j/16$ đều có thể phân biệt được trong $3$ bước ở độ phân giải $\frac14$, dù một số điểm gần nhau hơn $\frac14$. Mỗi bước nhân đôi một khoảng cách nhỏ, nên số quỹ đạo phân biệt được nhân đôi sau mỗi bước thêm vào. Entropy tô pô là tốc độ của sự tăng này.

::: figure fig:chao-separated {fig=n10-chao-separated panels=1 width=0.8}
Các điểm $j/16$, $0 \le j \le 15$, dưới ánh xạ nhân đôi trên đường tròn, được cắt mở tại $0$. Hàng $i$ chỉ ra $D^i(j/16)$ với $i = 0, 1, 2$. Mỗi cặp điểm cách nhau ít nhất $\frac14$ ở một hàng nào đó, nên chúng tạo thành một tập $(3, \frac14)$-tách; hai hàng là không đủ. Cặp $0$, $\frac1{16}$ được tô màu nhấn đạt khoảng cách $\frac14$, dấu ngoặc, ở hàng $2$.
:::

Cho $f \colon X \to X$ là một ánh xạ liên tục của một không gian mêtric compact. Với $n \ge 1$ đặt
$$ d_n(x, y) = \max_{0 \le i < n} d(f^i(x), f^i(y)) , $$ {#eq:chao-bowen-metric}
khoảng cách lớn nhất giữa hai quỹ đạo trong $n$ bước đầu tiên. Đây là một mêtric trên $X$, và nó cho cùng tô pô như $d$, vì mỗi $f^i$ liên tục.

::: definition def:chao-separated (Tập tách và tập phủ)
Cho $n \ge 1$ và $\varepsilon > 0$. Một tập $E \subseteq X$ là một **tập tách** $(n, \varepsilon)$ nếu $d_n(x, y) \ge \varepsilon$ với mọi $x \ne y$ trong $E$. Một tập $F \subseteq X$ là một **tập phủ** $(n, \varepsilon)$ nếu với mỗi $x \in X$ có một $y \in F$ với $d_n(x, y) < \varepsilon$. Gọi $s(n, \varepsilon)$ là số điểm lớn nhất của một tập $(n, \varepsilon)$-tách, và $r(n, \varepsilon)$ là số điểm nhỏ nhất của một tập $(n, \varepsilon)$-phủ.
:::

Cả hai số đều hữu hạn, vì $X$ compact đối với $d_n$. Một tập tách mà không thể thêm điểm nào vào nữa là một tập phủ, và hai điểm của một tập tách không thể cùng nằm trong khoảng $\frac\varepsilon2$ quanh một điểm. Vậy
$$ r(n, \varepsilon) \le s(n, \varepsilon) \le r(n, \tfrac\varepsilon2) . $$ {#eq:chao-r-s}

::: definition def:chao-entropy (Entropy tô pô)
Đặt
$$ h(f, \varepsilon) = \limsup_{n \to \infty} \frac1n \log s(n, \varepsilon) . $$
Nó không giảm khi $\varepsilon$ giảm. **Entropy tô pô** của $f$ là $h(f) = \lim_{\varepsilon \to 0} h(f, \varepsilon) = \sup_{\varepsilon > 0} h(f, \varepsilon)$, một số trong $[0, \infty]$.
:::

Theo @eq:chao-r-s, ta được cùng giới hạn khi thay $s(n, \varepsilon)$ bằng $r(n, \varepsilon)$. Các cận trên thường được chứng minh bằng các tập phủ và các cận dưới bằng các tập tách, như trong ví dụ sau.

::: example ex:chao-doubling-entropy (Ánh xạ nhân đôi)
Trên đường tròn với $d(x, y) = \min(|x - y|, 1 - |x - y|)$, ánh xạ nhân đôi nhân đôi mọi khoảng cách nhỏ hơn $\frac14$. Hai điểm $j 2^{-n-1} \ne k 2^{-n-1}$ cách nhau ít nhất $2^{-n-1}$, và nhân đôi khoảng cách đó nhiều nhất $n - 1$ lần đưa nó tới $\frac14$ hoặc hơn. Vậy $2^{n+1}$ điểm này tạo thành một tập $(n, \frac14)$-tách, như trong @fig:chao-separated với $n = 3$, và $h(D) \ge \log 2$. Ngược lại, cho $\varepsilon \le \frac14$. Nếu $d(x, y) < \varepsilon 2^{1-n}$, thì $d(D^i x, D^i y) = 2^i d(x, y) < \varepsilon$ với $i < n$. Vậy các điểm $k \varepsilon 2^{1-n}$ tạo thành một tập $(n, \varepsilon)$-phủ, $r(n, \varepsilon) \le 2^{n-1}/\varepsilon + 1$, và $h(D) = \log 2$.
:::

Entropy chỉ phụ thuộc vào tô pô. Lý do là nó không tăng qua một phép nửa liên hợp, và một mêtric khác có cùng tô pô cho một phép liên hợp, đó là ánh xạ đồng nhất.

::: theorem thm:chao-entropy-conjugacy (Entropy và phép nửa liên hợp)
Cho $f \colon X \to X$ và $g \colon Y \to Y$ là các ánh xạ liên tục của các không gian mêtric compact, và cho $\varphi$ là một phép nửa liên hợp từ $f$ tới $g$. Khi đó $h(g) \le h(f)$. Nếu $\varphi$ là một phép liên hợp, thì $h(g) = h(f)$.
:::

::: proof
Cho $\varepsilon > 0$. Ánh xạ $\varphi$ liên tục đều, nên có một $\eta > 0$ với $d(\varphi(x), \varphi(x')) < \varepsilon$ mỗi khi $d(x, x') < \eta$. Cho $F$ là một tập $(n, \eta)$-phủ đối với $f$. Mỗi $y \in Y$ là $\varphi(x)$ với một $x$ nào đó, và có một $x' \in F$ với $d(f^i x, f^i x') < \eta$ với $i < n$. Khi đó
$$ d(g^i(\varphi(x)), g^i(\varphi(x'))) = d(\varphi(f^i x), \varphi(f^i x')) < \varepsilon \qquad (0 \le i < n) . $$
Vậy $\varphi(F)$ là $(n, \varepsilon)$-phủ đối với $g$, và $r_g(n, \varepsilon) \le r_f(n, \eta)$. Cùng với @eq:chao-r-s điều này cho $s_g(n, 2\varepsilon) \le r_g(n, \varepsilon) \le r_f(n, \eta) \le s_f(n, \eta)$, nên $h(g, 2\varepsilon) \le h(f, \eta) \le h(f)$ với mỗi $\varepsilon$. Với một phép liên hợp, áp dụng điều tương tự cho $\varphi^{-1}$.
:::

Vậy theo @prop:orb-tent-logistic, ánh xạ logistic $L$ có cùng entropy với ánh xạ lều. Các phép đẳng cự nằm ở thái cực kia.

::: proposition prop:chao-rotation (Các phép quay có entropy bằng không)
Mọi phép đẳng cự của một không gian mêtric compact có entropy $0$. Nói riêng mọi phép quay $R_\alpha$ của đường tròn có $h(R_\alpha) = 0$.
:::

::: proof
Với một phép đẳng cự $d_n = d$, nên $s(n, \varepsilon) = s(1, \varepsilon)$ với mọi $n$, và $\frac1n \log s(n, \varepsilon) \to 0$.
:::

Một phép quay vô tỉ có các quỹ đạo trù mật nhưng vẫn có entropy $0$: entropy dương cần sự tách xa, và một phép quay không tách gì cả.

Với các dịch con, entropy là tốc độ tăng của số từ mà Chương 8 đã tính.

::: theorem thm:chao-sft-entropy (Entropy của một dịch con kiểu hữu hạn)
Cho $A$ là một ma trận bất khả quy cỡ $N \times N$ gồm các số $0$ và $1$, với nghiệm Perron $\lambda$. Phép dịch của $\Sigma_A$ có entropy $\log \lambda$. Nói riêng phép dịch đầy đủ trên $N$ ký hiệu có entropy $\log N$.
:::

::: proof
Cho $W_m$ là số các từ được phép độ dài $m$. Mọi hàng của $A$ có một số $1$, nên mọi từ được phép mở rộng được thành một điểm của $\Sigma_A$. Cố định $k \ge 1$ và đặt $\varepsilon = 2^{-(k-1)}$. Theo @prop:symb-cylinders, các điểm khác nhau tại một vị trí $i < k$ có $d \ge \varepsilon$, và các điểm trùng nhau tại mọi vị trí $i \le k$ có $d < \varepsilon$.

Chọn một điểm của $\Sigma_A$ trong mỗi tập trụ được phép độ dài $n + k - 1$. Hai điểm trong số đó khác nhau tại một vị trí $j < n + k - 1$ nào đó, và với $i = \max(0, j - k + 1) \le n - 1$ các điểm $\sigma^i(s)$ và $\sigma^i(t)$ khác nhau tại vị trí $j - i < k$. Vậy các điểm này là $(n, \varepsilon)$-tách, và $s(n, \varepsilon) \ge W_{n + k - 1}$. Theo cùng cách đó, một điểm trong mỗi tập trụ được phép độ dài $n + k$ cho một tập $(n, \varepsilon)$-phủ, nên $r(n, \varepsilon) \le W_{n + k}$. Theo @eq:symb-growth, $\frac1n \log W_{n + m} \to \log \lambda$ với mỗi $m$ cố định, nên $h(\sigma, \varepsilon) = \log \lambda$ với mọi $\varepsilon$ như vậy.
:::

Với phép dịch tỉ lệ vàng của @ex:symb-golden-mean, entropy là $\log \frac{1 + \sqrt5}{2} = 0.4812$. Phép dịch đầy đủ trên $2$ ký hiệu có entropy $\log 2$, và các chữ số nhị phân cho một phép nửa liên hợp từ nó lên ánh xạ nhân đôi, điều này phù hợp với @ex:chao-doubling-entropy và @thm:chao-entropy-conjugacy. Tương tự, một phân hoạch Markov của ánh xạ con mèo, mà chương này không dựng, cho $h(f_A) = \log \lambda = 0.9624$ với $\lambda = \frac{3 + \sqrt5}{2}$ [@adler1970].

::: check chk:chao-entropy
1. Chứng minh rằng $d_n(x, y) \le d_{n+1}(x, y)$, và suy ra rằng $s(n, \varepsilon) \le s(n + 1, \varepsilon)$.
2. Tìm $h(f)$ với $f(x) = x/2$ trên $[0, 1]$.
3. Entropy của phép dịch đầy đủ trên $3$ ký hiệu là bao nhiêu, và của dịch con của $\Sigma_3$ trong đó ký hiệu $2$ không bao giờ đi sau chính nó là bao nhiêu?
:::
