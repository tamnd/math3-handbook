---
title: "Hàm Lipschitz gần như khả vi liên tục"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/06-lipf-lusin.md
source_hash: "e9e4f4c2"
translator: agent
reviewed_by: ""
---

Ta có thể bỏ đi một tập có độ đo nhỏ để một ánh xạ Lipschitz trở thành một ánh xạ lớp $C^1$. Đạo hàm là một hàm đo được, nên nó liên tục trên một tập compact lớn. Các tỉ sai phân hội tụ đều trên một tập compact lớn. Khi đó định lý Whitney mở rộng ánh xạ.

## Định lý Lusin cho độ đo

N6 có các định lý loại này cho một hàm thực (@thm:mfn-lusin và @prop:rmk-lusin). Ta cần các tập compact nằm trong một tập cho trước, và cần xét các ánh xạ.

::: lemma lem:lipf-lusin-measure (Định lý Lusin trên một tập có độ đo hữu hạn)
Cho $\mu$ là một độ đo Borel trên $\mathbb{R}^n$, hữu hạn trên các tập compact. Cho $A \subseteq \mathbb{R}^n$ là một tập Borel có $\mu(A) < \infty$, cho $h \colon A \to \mathbb{R}^k$ là một ánh xạ Borel, và cho $\varepsilon > 0$. Có một tập compact $K \subseteq A$ với $\mu(A \setminus K) < \varepsilon$ sao cho thu hẹp của $h$ trên $K$ liên tục.
:::

::: proof
Với $j \ge 1$, chia $\mathbb{R}^k$ thành các hình lập phương nửa mở cạnh $2^{-j}$ có các đỉnh tại các điểm của $2^{-j} \mathbb{Z}^k$. Cho $h_j(x)$ là đỉnh dưới của hình lập phương chứa $h(x)$. Khi đó $|h_j - h| \le \sqrt k \, 2^{-j}$, và $h_j$ có một số đếm được các giá trị. Vậy $A$ là hợp của một số đếm được các tập Borel rời nhau $A_{j,1}, A_{j,2}, \dots$ mà trên mỗi tập $h_j$ là hằng.

Vì $\mu(A) < \infty$, có một số $m$ sao cho hợp của các tập $A_{j,i}$ với $i > m$ có độ đo nhỏ hơn $2^{-j-1} \varepsilon$. Theo @thm:rmk-regular, độ đo $\mu$ chính quy trong trên các tập Borel. Vậy với $i \le m$ có các tập compact $K_{j,i} \subseteq A_{j,i}$ thỏa mãn $\mu(A_{j,i} \setminus K_{j,i}) < \frac1m 2^{-j-1} \varepsilon$. Cho $K_j$ là hợp của chúng. Nó compact, và $\mu(A \setminus K_j) < 2^{-j} \varepsilon$. Các tập $K_{j,1}, \dots, K_{j,m}$ compact và rời nhau, nên khoảng cách giữa chúng dương, và $h_j$ liên tục trên $K_j$.

Tập $K = \bigcap_j K_j$ compact, và $\mu(A \setminus K) < \sum_j 2^{-j} \varepsilon = \varepsilon$. Trên $K$ các hàm liên tục $h_j$ hội tụ đều tới $h$, nên $h$ liên tục trên $K$.
:::

Nếu $A$ và $h$ chỉ đo được đối với bổ sung đầy đủ của $\mu$, bổ đề vẫn đúng. Có một tập Borel $A' \subseteq A$ với $\mu(A \setminus A') = 0$ mà trên đó $h$ là một ánh xạ Borel.

## Xấp xỉ

::: theorem thm:lipf-lusin (Xấp xỉ ánh xạ Lipschitz bằng ánh xạ lớp C^1)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}^N$ Lipschitz và $\varepsilon > 0$. Có một ánh xạ $g \colon \mathbb{R}^n \to \mathbb{R}^N$ lớp $C^1$ có tính chất sau. Tập các điểm $x$ mà tại đó $f(x) \ne g(x)$, hoặc $f$ không khả vi, hoặc $Df(x) \ne Dg(x)$, có độ đo nhỏ hơn $\varepsilon$.
:::

Đây là **xấp xỉ Lusin** của một ánh xạ Lipschitz.

::: proof
Cho $D$ là tập các điểm mà tại đó $f$ khả vi. Theo @thm:lipf-rademacher và @lem:lipf-borel, nó là một tập Borel, phần bù của nó có độ đo $0$, và $Df$ là một ánh xạ Borel trên $D$. Với $j \in \mathbb{N}$ và $x \in D$, đặt
$$ \eta_j(x) = \sup \Big\{ \frac{|f(x + v) - f(x) - Df(x) v|}{|v|} : 0 < |v| \le \tfrac1j \Big\} . $$ {#eq:lipf-lusin-remainder}
Thương này liên tục theo $v$, nên các vectơ $v$ có tọa độ hữu tỉ cho cùng một cận trên đúng. Do đó $\eta_j$ là một hàm Borel. Theo định nghĩa của đạo hàm, $\eta_j \to 0$ trên $D$.

*Một tập compact trong mỗi vỏ cầu.* Đặt $A_i = \{x \in D : i - 1 \le |x| < i\}$ với $i \ge 1$. Các tập này rời nhau và bị chặn, và hợp của chúng là $D$. Theo định lý Egorov (@thm:mfn-egorov), có một tập đo được $A_i' \subseteq A_i$ với $|A_i \setminus A_i'| < 2^{-i-1} \varepsilon$ mà trên đó $\eta_j \to 0$ đều. Ta có thể lấy một tập Borel, vì ta được phép bỏ đi một tập có độ đo không. Theo @lem:lipf-lusin-measure, có một tập compact $K_i \subseteq A_i'$ với $|A_i' \setminus K_i| < 2^{-i-1} \varepsilon$ mà trên đó $Df$ liên tục. Cho $F$ là hợp của mọi tập $K_i$. Khi đó $|\mathbb{R}^n \setminus F| \le \sum_i |A_i \setminus K_i| < \sum_i 2^{-i} \varepsilon = \varepsilon$.

*Điều kiện Whitney.* Một tập bị chặn chỉ giao hữu hạn tập trong số các tập $K_i$. Vậy $F$ đóng, và nó khác rỗng, vì phần bù của nó có độ đo hữu hạn. Các tập $K_i$ rời nhau và compact. Vậy mỗi điểm của $K_i$ có một lân cận không giao tập $K_l$ nào khác, và $Df$ liên tục trên $F$. Một tập compact $K \subseteq F$ chỉ giao hữu hạn tập $K_i$, nên $\eta_j \to 0$ đều trên $K$. Với $a, b \in K$ có $0 < |b - a| \le \frac1j$, ta có $\frac{|f(b) - f(a) - Df(a)(b - a)|}{|b - a|} \le \eta_j(a)$. Vậy $\rho_K(t) \to 0$ khi $t \to 0$ trong mỗi tọa độ, với $L = Df$. Theo @thm:lipf-whitney, có một ánh xạ $g$ lớp $C^1$ với $g = f$ và $Dg = Df$ trên $F$. Tập xấu nằm trong $\mathbb{R}^n \setminus F$.
:::

Chứng minh này đúng cho mọi ánh xạ liên tục khả vi tại hầu hết mọi điểm. Theo @thm:lipf-stepanov, chỉ cần các tỉ sai phân của một ánh xạ liên tục bị chặn ở gần hầu hết mọi điểm.

::: example ex:lipf-lusin (Làm tròn một điểm góc)
Cho $f(x) = |x|$ trên đường thẳng và $0 < \delta \le 1$. Đặt
$$ g(x) = \frac{x^2 + \delta^2}{2\delta} \text{ với } |x| < \delta , \qquad g(x) = |x| \text{ với } |x| \ge \delta . $$
Tại $x = \pm\delta$ các giá trị và các đạo hàm khớp nhau, nên $g \in C^1(\mathbb{R})$. Ta có $g(x) - f(x) = \frac{(\delta - |x|)^2}{2\delta} > 0$ với $|x| < \delta$. Vậy $\{f \ne g\} = (-\delta, \delta)$ có độ đo $2\delta$. @fig:lipf-lusin cho thấy điều này với năm điểm góc.

Một hàm $g$ lớp $C^1$ không thể bằng $f$ hầu khắp nơi. Hai hàm liên tục bằng nhau hầu khắp nơi thì bằng nhau ở mọi nơi, và $f$ có một điểm góc. Vậy số $\varepsilon$ trong định lý không thể là $0$.
:::

::: figure fig:lipf-lusin {fig=n20-lipf-lusin width=0.9}
Một hàm Lipschitz có năm điểm góc (nét mảnh) và một hàm lớp $C^1$ (nét đậm). Chúng bằng nhau ở ngoài năm khoảng được đánh dấu, nơi một parabol làm tròn điểm góc như trong @ex:lipf-lusin.
:::

::: check chk:lipf-lusin
1. Vì sao chứng minh dùng các vỏ cầu mà không dùng một tập compact cho toàn bộ $\mathbb{R}^n$?
2. Tập $\{f \ne g\}$ là mở. Nó có thể rỗng với một hàm $f$ không thuộc lớp $C^1$ không?
3. Cho $g$ như trong định lý đối với $f$ và $\varepsilon$, với $N = 1$. Hàm $g$ có Lipschitz ở gần mỗi điểm không? Theo định lý như đã phát biểu, nó có buộc phải Lipschitz trên $\mathbb{R}^n$ không?
:::
