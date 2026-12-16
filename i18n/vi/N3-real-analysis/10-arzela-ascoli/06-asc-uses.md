---
title: Những ứng dụng khác
source: content/N3-real-analysis/10-arzela-ascoli/06-asc-uses.md
source_hash: "24da8434"
translator: agent
reviewed_by: ""
---

Mục này áp dụng định lý Arzelà-Ascoli ở ba chỗ khác. Nó tìm các tập compact của không gian dãy $c_0$, nó chứng minh rằng trong số các đường cong Lipschitz có một đường cong có độ dài nhỏ nhất, và nó chỉ hướng tới các họ chuẩn tắc của giải tích phức.

## Các tập compact của không gian dãy

Một không gian dãy có thể là một không gian các hàm liên tục trên một tập compact. Đặt
$$ K = \{ 0 \} \cup \{ 1/n : n \ge 1 \} , $$
một tập con compact của $\mathbb{R}$. Với mỗi dãy $x \in c_0$, gán hàm $f_x$ trên $K$ với $f_x(1/n) = x_n$ và $f_x(0) = 0$. Hàm $f_x$ liên tục tại các điểm cô lập $1/n$, và nó liên tục tại $0$ vì $x_n \to 0$. Ngược lại, mỗi $f \in C(K)$ với $f(0) = 0$ đến từ dãy $x_n = f(1/n)$ trong $c_0$. Ánh xạ $x \mapsto f_x$ tuyến tính và giữ chuẩn sup. Vậy nó đồng nhất $c_0$ với không gian con $\{ f \in C(K) : f(0) = 0 \}$, không gian con này đóng trong $C(K)$.

::: proposition prop:asc-c0-compact (Các tập compact của $c_0$)
Một tập $A \subseteq c_0$ compact tương đối khi và chỉ khi nó bị chặn và có phần đuôi nhỏ đều: với mỗi $\varepsilon > 0$ có một $N$ sao cho $|x_n| < \varepsilon$ với mọi $n > N$ và mọi $x \in A$.
:::

::: proof
Không gian con của $C(K)$ ứng với $c_0$ là đóng, nên một tập của $c_0$ compact tương đối trong $c_0$ khi và chỉ khi ảnh của nó compact tương đối trong $C(K)$. Theo @thm:asc-arzela-ascoli, điều này đúng khi và chỉ khi ảnh bị chặn và đồng liên tục. Một điểm $1/n$ có một hình cầu trong $K$ không chứa điểm nào khác của $K$, nên mỗi họ đều đồng liên tục tại $1/n$. Tại điểm $0$, tính đồng liên tục đòi, với mỗi $\varepsilon > 0$, một $\delta > 0$ sao cho $|f_x(t)| < \varepsilon$ với mọi $x \in A$ và mọi $t \in K$ mà $t < \delta$. Với $N \ge 1/\delta$, điều này nói rằng $|x_n| < \varepsilon$ với mọi $n > N$ và mọi $x \in A$.
:::

Cho $c_n \ge 0$ với $c_n \to 0$. Tập các $x \in c_0$ với $|x_n| \le c_n$ với mỗi $n$ là đóng, bị chặn bởi $\max c_n$, và các phần đuôi của nó nhỏ hơn $\sup_{n > N} c_n$. Vậy nó compact. Trong $\ell^2$, cùng tập đó chỉ compact khi $\sum c_n^2$ hội tụ (@exr:cpt-l2-tails). Các vectơ đơn vị $e_k$ của $c_0$ tạo thành một tập bị chặn có phần đuôi không nhỏ, vì $e_k$ có phần tử $1$ ở vị trí $k$. Điều này khớp với @cor:nsp-compact-ball.

Trong $\ell^p$ với $1 \le p < \infty$, cùng phép thử đó đúng, với phần đuôi được đo bằng $\sum_{n > N} |x_n|^p$. Một tập $A \subseteq \ell^p$ compact tương đối khi và chỉ khi nó bị chặn và với mỗi $\varepsilon > 0$ có một $N$ sao cho $\sum_{n > N} |x_n|^p < \varepsilon^p$ với mọi $x \in A$. Chứng minh bằng tính hoàn toàn bị chặn là @exr:asc-lp-compact. Không gian $\ell^p$ không phải là một không gian $C(K)$, nên phép thử này không suy ra từ định lý Arzelà-Ascoli. Nhưng hai chứng minh có cùng một kế hoạch: một lưới hữu hạn cho $N$ phần tử đầu và một cận đều cho phần còn lại.

## Một đường cong có độ dài nhỏ nhất

Cho $\gamma \colon [0, 1] \to \mathbb{R}^n$ liên tục. [Độ dài]{.idx} của nó là
$$ \ell(\gamma) = \sup \Big\{ \sum_{i = 1}^{m} |\gamma(t_i) - \gamma(t_{i-1})| : 0 = t_0 < t_1 < \dots < t_m = 1 \Big\} , $$ {#eq:asc-length}
với giá trị trong $[0, \infty]$. Một đường cong với $|\gamma(s) - \gamma(t)| \le L |s - t|$ có $\ell(\gamma) \le L$, vì mỗi tổng nhiều nhất là $L \sum (t_i - t_{i-1})$. Độ dài không liên tục đối với hội tụ đều. Đường bậc thang từ $(0, 0)$ tới $(1, 1)$ với $m$ bậc cỡ $1/m$ có độ dài $2$, và các đường bậc thang hội tụ đều tới đường chéo có độ dài $\sqrt2$ khi $m \to \infty$. Độ dài có thể giảm trong một giới hạn đều, nhưng không thể tăng.

::: lemma lem:asc-length-lsc (Độ dài nửa liên tục dưới)
Cho $\gamma_j$ và $\gamma$ là các đường cong liên tục $[0, 1] \to \mathbb{R}^n$ với $\gamma_j \to \gamma$ đều. Khi đó $\ell(\gamma) \le \liminf_j \ell(\gamma_j)$.
:::

::: proof
Cố định một phân hoạch $0 = t_0 < \dots < t_m = 1$. Mỗi tổng trong @eq:asc-length phụ thuộc liên tục vào $m + 1$ điểm $\gamma(t_i)$, nên
$$ \sum_{i = 1}^m |\gamma(t_i) - \gamma(t_{i-1})| = \lim_{j \to \infty} \sum_{i = 1}^m |\gamma_j(t_i) - \gamma_j(t_{i-1})| \le \liminf_{j \to \infty} \ell(\gamma_j) . $$
Lấy cận trên đúng theo mọi phân hoạch, ta được khẳng định.
:::

::: theorem thm:asc-shortest-curve (Một đường cong có độ dài nhỏ nhất)
Cho $K \subseteq \mathbb{R}^n$ compact, cho $p, q \in K$ và $L > 0$. Cho $\Gamma$ là tập các đường cong $\gamma \colon [0, 1] \to K$ với $\gamma(0) = p$, $\gamma(1) = q$ và $|\gamma(s) - \gamma(t)| \le L |s - t|$ với mọi $s, t$. Nếu $\Gamma$ không rỗng, thì có một đường cong trong $\Gamma$ có độ dài nhỏ nhất trong số các đường cong của $\Gamma$.
:::

::: proof
Xem $\Gamma$ như một tập con của $C([0, 1], \mathbb{R}^n)$ với chuẩn sup. Nó bị chặn, vì mọi giá trị đều nằm trong tập bị chặn $K$. Nó đồng liên tục, với $\delta = \varepsilon/L$ cho mọi đường cong của nó. Nó đóng: một giới hạn đều $\gamma$ của các đường cong trong $\Gamma$ có giá trị trong tập đóng $K$, có cùng các điểm đầu mút, và thỏa cận Lipschitz, vì $|\gamma_j(s) - \gamma_j(t)| \le L|s - t|$ chuyển qua giới hạn. Theo @thm:asc-arzela-ascoli với giá trị trong $\mathbb{R}^n$, tập $\Gamma$ compact.

Đặt $\lambda = \inf_{\gamma \in \Gamma} \ell(\gamma)$, một số trong $[0, L]$. Chọn $\gamma_j \in \Gamma$ với $\ell(\gamma_j) \to \lambda$. Một dãy con hội tụ đều tới một $\gamma \in \Gamma$ nào đó, và @lem:asc-length-lsc cho $\ell(\gamma) \le \lambda$. Vậy $\ell(\gamma) = \lambda$.
:::

Cận $L$ không hạn chế câu trả lời nhiều. Một đường cong có độ dài hữu hạn $\ell$ có thể được vẽ lại với tốc độ không đổi, với tham số tỉ lệ với độ dài cung. Cách này cho một đường cong có cùng ảnh và hằng số Lipschitz $\ell$. Ta không chứng minh điều này ở đây. Cho $L$ ít nhất bằng độ dài của một đường cong từ $p$ tới $q$ trong $K$. Khi đó định lý tìm được một đường cong có độ dài nhỏ nhất trong số mọi đường cong có độ dài hữu hạn từ $p$ tới $q$ trong $K$.

::: example ex:asc-shortest-curve (Vòng quanh một vật cản)
Cho $K$ là hình vuông $[-1, 1]^2$ bỏ đi hình tròn mở bán kính $\tfrac12$ tâm tại gốc tọa độ, và cho $p = (-1, -1)$ và $q = (1, 1)$. Đoạn thẳng từ $p$ tới $q$ đi qua hình tròn, nên nó không nằm trong $K$. Theo @thm:asc-shortest-curve, có một đường cong có độ dài nhỏ nhất. Ta có thể chứng minh rằng một đường cong ngắn nhất chạy dọc một đoạn thẳng tiếp xúc với đường tròn, rồi dọc một cung của đường tròn, rồi dọc một đoạn tiếp tuyến thứ hai. Có hai đường cong như thế, mỗi đường ở một phía của hình tròn, và phép đối xứng $(x, y) \mapsto (y, x)$ đổi chỗ chúng. Vậy một đường cong có độ dài nhỏ nhất không nhất thiết duy nhất.
:::

Chứng minh không cho biết cách tìm đường cong ngắn nhất. Nó chỉ cho thấy một dãy cực tiểu hóa có một dãy con hội tụ. Đây là [phương pháp trực tiếp]{.idx} của phép tính biến phân: tính compact lấy từ Arzelà-Ascoli, và tính nửa liên tục dưới của đại lượng cần cực tiểu hóa.

## Các họ chuẩn tắc

Trong giải tích phức, một họ các hàm chỉnh hình trên một tập mở $U \subseteq \mathbb{C}$ là một [họ chuẩn tắc]{.idx} khi mỗi dãy trong họ có một dãy con hội tụ đều trên mỗi tập con compact của $U$. Định lý Montel trong N5 phát biểu rằng một họ bị chặn trên mỗi tập con compact của $U$ là chuẩn tắc. Công thức tích phân Cauchy chặn các đạo hàm của các hàm trên một tập compact nhỏ hơn, nên họ đồng liên tục ở đó. Khi đó định lý Arzelà-Ascoli và một lập luận đường chéo trên một dãy tăng các tập compact cho dãy con. Định lý ánh xạ Riemann trong N5 tìm một ánh xạ bảo giác như giới hạn của một dãy con như thế, giống cách chứng minh @thm:asc-shortest-curve.

::: check chk:asc-uses
1. Tập các dãy $(1, \tfrac12, \dots, \tfrac1k, 0, 0, \dots)$ với $k \ge 1$ có compact tương đối trong $c_0$ không? Còn tập các dãy $(0, \dots, 0, 1, 1, 0, \dots)$ với hai phần tử $1$ ở các vị trí $k$ và $k + 1$ thì sao?
2. Tìm độ dài của đường bậc thang với $m$ bậc từ $(0, 0)$ tới $(1, 1)$, và khoảng cách lớn nhất từ một điểm của đường bậc thang tới đường chéo.
3. Trong @thm:asc-shortest-curve, chứng minh dùng việc $K$ đóng ở chỗ nào?
:::
