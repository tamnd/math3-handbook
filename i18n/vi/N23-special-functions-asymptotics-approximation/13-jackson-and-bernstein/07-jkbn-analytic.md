---
title: "Các đầu mút, và các hàm chỉnh hình"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/07-jkbn-analytic.md
source_hash: "3805128b"
translator: agent
reviewed_by: ""
---

## Các đầu mút có ích

Đối với một đoạn, tình hình khác đi. Theo phần 1 của @cor:jkbn-jackson-interval, $E_n(f) = E_n^*(g)$ với $g(\theta) = f(\cos \theta)$. Vậy tốc độ ứng với $g$ chứ không phải với $f$. Ở gần $x = \pm 1$, hàm $g$ có thể trơn hơn $f$, vì $1 - \cos \theta$ xấp xỉ bằng $\frac{\theta^2}{2}$.

::: example ex:jkbn-square-root (Một căn bậc hai ở đầu mút)
Cho $f(x) = \sqrt{1 - x}$. Hàm này liên tục Hölder với số mũ $\frac12$ và không với số mũ nào lớn hơn. Vậy $\omega(f, \delta) = \sqrt\delta$, và phần 2 của hệ quả chỉ cho $E_n(f) = O(n^{-1/2})$. Nhưng
$$ g(\theta) = \sqrt{1 - \cos \theta} = \sqrt2 \, \Big| \sin \frac\theta2 \Big| $$
là một hàm Lipschitz với hằng số $\frac{\sqrt2}{2}$. Vậy $E_n(f) \le \frac{\pi \sqrt2}{4(n+1)} < \frac{1.12}{n+1}$. Các giá trị đúng là $0.0490587$ với $n = 4$ và $0.0123743$ với $n = 16$. Tích $n E_n(f)$ gần bằng $0.2$. Với $\theta = 2\varphi$ ta được $E_n(f) = \sqrt2 \, E_{2n}(|x|)$, nên tốc độ $\frac1n$ là chính xác theo @prop:jkbn-absolute.

Nếu căn bậc hai nằm ở bên trong đoạn thì không có cái lợi như vậy. Đối với $\sqrt{|x|}$, hàm $g(\theta) = \sqrt{|\cos \theta|}$ chỉ liên tục Hölder với số mũ $\frac12$. Theo @thm:jkbn-inverse, không thể cải thiện tốc độ $n^{-1/2}$ thành $n^{-\alpha}$ với $\alpha > \frac12$.
:::

Một định lý của Timan cho thấy rõ điều này tại từng điểm. Có một số $C$ sao cho với mỗi $f \in C[-1, 1]$ và mỗi $n \ge 1$, có một $p \in \mathcal{P}_n$ thỏa mãn
$$ |f(x) - p(x)| \le C \, \omega \Big( f, \, \frac{\sqrt{1 - x^2}}{n} + \frac{1}{n^2} \Big) \qquad (-1 \le x \le 1) . $$
Ta phát biểu định lý này mà không chứng minh; xem [@kopotun2011, Mục 6.1], một bài được truy cập tự do, hoặc [@devorelorentz1993, Chương 8]. Khoảng cách là $\frac1n$ ở giữa và $\frac{1}{n^2}$ ở hai đầu. Đó là hai cỡ của các bất đẳng thức của Bernstein và Markov.

## Các hàm chỉnh hình

Nếu $f$ có tính chất mạnh hơn việc có các đạo hàm, thì tốc độ tốt hơn một lũy thừa. Trong tiểu mục này, các hàm và các đa thức có thể có giá trị phức, và $E_n(f)$ là khoảng cách đến các đa thức phức bậc nhiều nhất là $n$. Đối với $f$ thực, đó là cùng một số, vì phần thực của một đa thức là một xấp xỉ ít nhất cũng tốt bằng đa thức ấy trên $[-1, 1]$.

Với $\rho > 1$, gọi $D_\rho$ là tập mở ở bên trong elip có các tiêu điểm $\pm 1$ và các nửa trục $\frac12 (\rho + \frac1\rho)$ và $\frac12 (\rho - \frac1\rho)$. Đường cong này thường được gọi là elip Bernstein. Ánh xạ
$$ z = \tfrac12 \Big( w + \frac1w \Big) $$ {#eq:jkbn-joukowski}
đưa mỗi đường tròn $|w| = R$ với $R > 1$ thành elip ứng với $R$, và đưa đường tròn $|w| = 1$ thành $[-1, 1]$. Vậy hình vành khăn $\frac1\rho < |w| < \rho$ được đưa thành $D_\rho$, trong đó $w$ và $\frac1w$ cho cùng một điểm.

::: theorem thm:jkbn-analytic (Cận của Bernstein cho các hàm chỉnh hình) {lean="none: Mathlib không có tốc độ nào của xấp xỉ bằng đa thức; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $\rho > 1$, và cho $f$ chỉnh hình trong $D_\rho$ với $|f| \le M$ ở đó. Khi đó với mọi $n \ge 0$
$$ E_n(f) \le \frac{2M}{\rho - 1} \, \rho^{-n} . $$
:::

::: proof
Hàm $F(w) = f \big( \frac12 (w + \frac1w) \big)$ chỉnh hình trong hình vành khăn $\frac1\rho < |w| < \rho$, với $|F| \le M$. Gọi $F(w) = \sum_{k \in \mathbb{Z}} c_k w^k$ là chuỗi Laurent của nó (@thm:laur-laurent). Vì $F(\frac1w) = F(w)$ nên $c_{-k} = c_k$. Công thức $c_k = \frac{1}{2\pi i} \int_{|w| = R} F(w) w^{-k-1} \, dw$ cho $|c_k| \le M R^{-k}$ với mỗi $R < \rho$, nên $|c_k| \le M \rho^{-k}$ với $k \ge 0$. Với $w = e^{i\theta}$ và $x = \cos \theta$ ta được
$$ f(x) = c_0 + 2 \sum_{k=1}^\infty c_k \cos k\theta = c_0 + 2 \sum_{k=1}^\infty c_k T_k(x) . $$
Tổng đến $k = n$ là một đa thức bậc nhiều nhất là $n$. Sai số không vượt quá $2 \sum_{k > n} M \rho^{-k} = \frac{2M}{\rho - 1} \rho^{-n}$.
:::

Chuỗi trong chứng minh là chuỗi Chebyshev của $f$. Đối với chiều ngược lại, ta cần biết một đa thức tăng nhanh đến đâu trong mặt phẳng. @thm:chba-growth có câu trả lời chính xác cho $x$ thực. Đối với các điểm phức, điều sau đây là đủ.

::: lemma lem:jkbn-walsh (Độ tăng trên một elip) {lean="none: Mathlib không có bổ đề như vậy; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $p$ là một đa thức phức bậc nhiều nhất là $n$ với $|p| \le 1$ trên $[-1, 1]$. Nếu $z = \frac12 (w + \frac1w)$ với $|w| \ge 1$, thì $|p(z)| \le |w|^n$.
:::

::: proof
Hàm $G(u) = u^n \, p \big( \frac12 (u + \frac1u) \big)$ là một đa thức theo $u$. Với $|u| = 1$, điểm $\frac12 (u + \frac1u)$ thuộc $[-1, 1]$, nên $|G(u)| \le 1$. Theo nguyên lý cực đại (@cor:cif-maximum-boundary), $|G(u)| \le 1$ với $|u| \le 1$. Ta đặt $u = \frac1w$ và được $|w|^{-n} |p(z)| \le 1$.
:::

::: theorem thm:jkbn-analytic-converse (Định lý đảo của Bernstein) {lean="none: Mathlib không có định lý ngược nào của lý thuyết xấp xỉ; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ liên tục trên $[-1, 1]$ và $\rho > 1$ với $\limsup_{n \to \infty} E_n(f)^{1/n} \le \frac1\rho$. Khi đó $f$ là hạn chế của một hàm chỉnh hình trên $D_\rho$.
:::

::: proof
Cho $1 < R < R' < \rho$. Có một $C$ sao cho $E_n(f) \le C R'^{-n}$ với mọi $n \ge 0$. Gọi $p_n$ là một xấp xỉ tốt nhất bậc nhiều nhất là $n$. Trên $[-1, 1]$ ta có $|p_{n+1} - p_n| \le 2 C R'^{-n}$. Vậy $|p_{n+1} - p_n| \le 2 C R'^{-n} R^{n+1}$ trên $D_R$ theo @lem:jkbn-walsh. Vì $R < R'$, chuỗi $p_0 + \sum_{n \ge 0} (p_{n+1} - p_n)$ hội tụ đều trên $D_R$. Tổng của chuỗi chỉnh hình ở đó (@thm:cif-weierstrass), và bằng $f$ trên $[-1, 1]$. Các hàm ứng với hai $R$ khác nhau trùng nhau trên $[-1, 1]$, nên chúng trùng nhau trên tập nhỏ hơn theo định lý đồng nhất (@thm:cif-identity). Cùng nhau, chúng xác định một hàm chỉnh hình trên $D_\rho$.
:::

Hai định lý khớp với nhau. Nếu $\rho > 1$ là số lớn nhất sao cho $f$ chỉnh hình trong $D_\rho$, thì $\limsup E_n(f)^{1/n} = \frac1\rho$. Đối với cận trên, ta dùng @thm:jkbn-analytic với mỗi $R < \rho$. Để tìm tốc độ, ta tìm điểm kỳ dị nằm trên elip nhỏ nhất.

::: example ex:jkbn-pole-rate (Một hàm có hai cực điểm)
Hàm $\frac{1}{1 + 25 x^2}$ có các cực điểm $\pm \frac i5$. Một elip đi qua hai điểm này nếu $\frac12 (\rho - \frac1\rho) = \frac15$. Vậy $\rho = \frac{1 + \sqrt{26}}{5} = 1.2198039$, và $E_n^{1/n}$ có giới hạn trên $\frac1\rho = 0.8198039$. Công thức chính xác trong @ex:chba-pole có cùng số này. Trên đường thẳng thực, hàm này có đạo hàm mọi cấp, và không có gì trên đường thẳng cho thấy vì sao số ứng với hàm này là 1.22 mà không phải là 2. @fig:jkbn-ellipse cho thấy lý do.
:::

::: figure fig:jkbn-ellipse {fig=n23-jkbn-ellipse width=0.8}
Các elip có các tiêu điểm $\pm 1$ (chấm tròn) với $\rho = 1.1$ (chấm chấm), $1.2198$ (nét liền) và $1.5$ (nét đứt). Elip nét liền đi qua các cực điểm $\pm \frac i5$ của $\frac{1}{1 + 25 x^2}$ (dấu chéo).
:::

Ta nhìn lại @fig:jkbn-rates. Khi cả hai trục có thang lôgarit, một lũy thừa của $n$ là một đường thẳng, còn $\rho^{-n}$ cong xuống. Với $n$ vừa phải, một lũy thừa có thể tốt hơn một cấp số nhân với $\rho$ gần 1. Đường cong nét đứt chỉ xuống dưới đường của $|x|^3$ ở gần $n = 60$.

::: check chk:jkbn-analytic
1. Với những $\rho$ nào thì $\frac{1}{x - 2}$ chỉnh hình trong $D_\rho$?
2. Giả sử $E_n(f) \le 3^{-n}$ với mọi $n$. Điều này nói gì về $f(x)$ tại $x = 1.5$?
3. Vì sao @ex:jkbn-square-root không mâu thuẫn với @thm:jkbn-inverse?
:::
