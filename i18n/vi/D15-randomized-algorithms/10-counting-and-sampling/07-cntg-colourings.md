---
title: "Đếm các cách tô màu"
source: content/D15-randomized-algorithms/10-counting-and-sampling/07-cntg-colourings.md
source_hash: "c7f0eb75"
translator: agent
reviewed_by: ""
---

Chương 9 đã cho một bộ lấy mẫu cho các cách tô màu đúng bằng $q$ màu của một đồ thị có bậc lớn nhất $\Delta$ khi $q > 2\Delta$ (@thm:mcmc-colourings). Bây giờ chúng ta biến nó thành một bộ đếm. Dãy các tập đi theo chiều ngược với dãy cho các cặp ghép. Chúng ta bắt đầu từ tất cả các ánh xạ $V \to [q]$, là các ánh xạ mà chúng ta biết số lượng $q^n$ của chúng, và chúng ta thêm các cạnh lần lượt từng cạnh một. Mỗi cạnh loại bỏ một số ánh xạ, và tỉ lệ còn lại là tỉ số mà chúng ta ước lượng.

Cho $G = (V, E)$ có $n$ đỉnh và $m \ge 1$ cạnh $e_1, \dots, e_m$ theo một thứ tự cố định. Như trong @sec:cntg-schemes, $G_i$ là đồ thị trên $V$ với các cạnh $e_1, \dots, e_i$. Chúng ta viết $\Omega_q(H)$ cho tập các cách tô màu đúng bằng $q$ màu của một đồ thị $H$, nên $\Omega_q(G_0) = [q]^V$ và $\Omega_q(G_m) = \Omega_q(G)$. Một cạnh là thêm một điều kiện, nên $\Omega_q(G_i) \subseteq \Omega_q(G_{i-1})$.

## Các tỉ số

::: proposition prop:cntg-colouring-ratios (Các tỉ số cho các cách tô màu) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Cho $H$ là một đồ thị có bậc lớn nhất không quá $\Delta$, cho $q \ge \Delta + 1$, và cho $e = uv$ là một cạnh của $H$. Khi đó
$$
\frac{|\Omega_q(H)|}{|\Omega_q(H - e)|}
    \ge \frac{q - \Delta}{q - \Delta + 1} \ge \frac12 .
$$
:::

::: proof
Cho $B$ là tập các cách tô màu $x \in \Omega_q(H - e)$ với $x(u) = x(v)$. Đây chính là các cách tô màu của $H - e$ không đúng trên $H$, nên $|\Omega_q(H - e)| = |\Omega_q(H)| + |B|$.

Lấy $x \in B$. Trong $H - e$, đỉnh $v$ có nhiều nhất $\Delta - 1$ láng giềng, vì $u$ là một trong nhiều nhất $\Delta$ láng giềng của nó trong $H$. Cho $F(x)$ là tập các màu mà không láng giềng nào của $v$ trong $H - e$ có dưới $x$ và khác $x(u)$. Khi đó $|F(x)| \ge q - (\Delta - 1) - 1 = q - \Delta$. Với $c \in F(x)$, cho $y$ là $x$ với màu của $v$ được đổi thành $c$. Khi đó $y$ đúng trên $H - e$, vì $c$ khác các màu của các láng giềng của $v$ ở đó, và $y(v) = c \ne x(u) = y(u)$. Vậy $y \in \Omega_q(H)$.

Điều này cho một ánh xạ từ các cặp $(x, c)$ với $x \in B$ và $c \in F(x)$ vào $\Omega_q(H)$. Ánh xạ này là đơn ánh. Thật vậy, $y$ cho lại $c = y(v)$, và $x$ là $y$ với màu của $v$ được đổi thành $y(u)$, vì $x(v) = x(u) = y(u)$. Có ít nhất $(q - \Delta)|B|$ cặp, nên $(q - \Delta)|B| \le |\Omega_q(H)|$. Do đó
$$
|\Omega_q(H - e)| = |\Omega_q(H)| + |B|
    \le \Big(1 + \frac{1}{q - \Delta}\Big) |\Omega_q(H)|
    = \frac{q - \Delta + 1}{q - \Delta} \, |\Omega_q(H)| ,
$$
và đây là bất đẳng thức thứ nhất. Bất đẳng thức thứ hai đúng vì $q - \Delta \ge 1$.
:::

@fig:cntg-colourings cho thấy ánh xạ của chứng minh với $C_4$ và $q = 3$. Cận này là chặt. Với đồ thị đầy đủ $K_{\Delta + 1}$ và cạnh cuối cùng, tỉ số bằng $(q - \Delta)/(q - \Delta + 1)$ (@exr:cntg-colouring-sharp). Chương trình `TestColouringRatios` kiểm tra mệnh đề trên $100$ đồ thị ngẫu nhiên có nhiều nhất $6$ đỉnh, với $q = \Delta + 1, \Delta + 2, \Delta + 3$, và nó kiểm tra rằng $K_{\Delta + 1}$ đạt cận với $1 \le \Delta \le 4$.

::: figure fig:cntg-colourings {fig=d15-cntg-colourings width=0.95}
Chứng minh của @prop:cntg-colouring-ratios với $C_4$, $q = 3$ và cạnh cuối cùng $e = \{4, 1\}$. Đường đi $1, 2, 3, 4$ có $24$ cách tô màu đúng bằng các màu $a$, $b$, $c$, và $6$ cách trong số đó cho các đỉnh $1$ và $4$ cùng một màu. Trong mỗi cặp trong sáu cặp, đồ thị bên trái là một trong $6$ cách tô màu này, với cạnh thiếu $e$ được vẽ chấm. Đồ thị bên phải là ảnh của nó: một cách tô màu của $C_4$ với một màu mới tại đỉnh $4$ (được khoanh tròn), là màu duy nhất khác các màu của $3$ và $1$. $6$ ảnh là khác nhau, nên $|B| = 6 \le 18 = |\Omega_3(C_4)|$, và tỉ số là $\frac{18}{24} = \frac34 \ge \frac12$.
:::

::: example ex:cntg-cycle-ratios (Các tỉ số cho các chu trình $C_5$ và $C_6$)
Lấy $C_5$ với các đỉnh $1, \dots, 5$, các cạnh của đường đi $12, 23, 34, 45$ đứng trước và cạnh $51$ đứng cuối, và $q = 3$. Một rừng có $c$ cây và $k$ cạnh có $q^c (q - 1)^k$ cách tô màu đúng. Để thấy điều này, hãy tô màu tự do một gốc của mỗi cây. Sau đó tô mỗi đỉnh khác bằng một trong $q - 1$ màu khác màu của cha của nó. Khi đồ thị còn là một rừng, một cạnh mới nối hai cây, nên nó đổi $c$ thành $c - 1$ và $k$ thành $k + 1$, và tỉ số là $(q - 1)/q = \frac23$. Vậy các kích thước là $243, 162, 108, 72, 48$, và cạnh cuối cùng cho $30$, là số cách tô màu bằng $3$ màu của $C_5$. Các tỉ số là $\frac23, \frac23, \frac23, \frac23, \frac{30}{48} = \frac58$. Với $C_6$, tỉ số cuối cùng là $\frac{66}{96} = \frac{11}{16}$. Ở đây $\Delta = 2$, và mệnh đề hứa hẹn $\frac12$. Chương trình `TestNumbersColourings` tính các số này bằng cách thử mọi ánh xạ.
:::

## Sơ đồ

::: theorem thm:cntg-colourings (Đếm các cách tô màu) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Cho $G$ có $n$ đỉnh, $m \ge 1$ cạnh và bậc lớn nhất $\Delta$, và cho $q > 2\Delta$. Cho $0 < \varepsilon \le 1$, và đặt
$$
\eta = \frac{\varepsilon}{6m} , \qquad
    s = \Big\lceil \frac{1152 \, m}{\varepsilon^2} \Big\rceil , \qquad
    T = \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n
    \Big(\ln n + \ln \frac1\eta\Big) \Big\rceil .
$$
Với mỗi $i = 1, \dots, m$, hãy rút $s$ mẫu của $\Omega_q(G_{i-1})$, với các bit ngẫu nhiên mới cho mỗi mẫu. Với $i = 1$, một mẫu là một ánh xạ đều $V \to [q]$. Với $i \ge 2$, nó là trạng thái của động lực học Glauber trên $\Omega_q(G_{i-1})$ sau $T$ bước từ một cách tô màu tham lam của $G_{i-1}$. Cho $X_i$ là tỉ lệ các mẫu cho $i$ đúng trên cạnh $e_i$. Khi đó với xác suất ít nhất là $\frac78$,
$$
(1 - \varepsilon) |\Omega_q(G)| \le q^n X_1 \cdots X_m
    \le (1 + \varepsilon) |\Omega_q(G)| .
$$
Trung vị của $2k + 1 \ge 8 \ln(1/\delta)$ lần chạy độc lập là một ước lượng $(\varepsilon, \delta)$. Một lần chạy thực hiện nhiều nhất $msT$ bước của xích. Vì $(q - \Delta)/(q - 2\Delta) \le \Delta + 1 \le n$, số này là $O(m^2 n^2 \varepsilon^{-2} \ln(nm/\varepsilon))$ bước, và là $O(m^2 n \varepsilon^{-2} \ln(nm/\varepsilon))$ bước với $\Delta$ cố định. Mỗi bước tốn thời gian $O(q)$. Vậy với $q$ không quá một đa thức theo $n$, trung vị là một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ (@def:cntg-fpras).
:::

::: proof
*Dãy các tập.* Đặt $A_j = \Omega_q(G_{m-j})$ với $0 \le j \le m$. Các tập này lồng nhau, $A_0 \subseteq A_1 \subseteq \dots \subseteq A_m$, với $A_0 = \Omega_q(G)$ và $|A_m| = q^n$. Chúng khác rỗng: phương pháp tham lam tô các đỉnh lần lượt từng đỉnh một bằng màu đầu tiên mà không láng giềng nào đã được tô có, và nó không bao giờ hết màu, vì $q > \Delta$. Với $1 \le j \le m$, đồ thị $G_{m-j+1}$ là $G_{m-j}$ có thêm cạnh $e_{m-j+1}$, và bậc lớn nhất của nó không quá $\Delta$. Vậy @prop:cntg-colouring-ratios cho
$$
\rho_j = \frac{|A_{j-1}|}{|A_j|}
    = \frac{|\Omega_q(G_{m-j+1})|}{|\Omega_q(G_{m-j})|} \ge \frac12 .
$$

*Các bộ lấy mẫu.* Các mẫu cho $i$ là các mẫu của $A_{m-i+1}$, và một mẫu nằm trong $A_{m-i}$ khi và chỉ khi nó đúng trên $e_i$. Với $i = 1$, mẫu là đều chính xác trên $A_m$. Với $i \ge 2$, đồ thị $G_{i-1}$ có ít nhất một cạnh, nên bậc lớn nhất $\Delta'$ của nó thỏa mãn $1 \le \Delta' \le \Delta$, và $q > 2\Delta \ge 2\Delta'$. Hàm $t \mapsto (q - t)/(q - 2t)$ có đạo hàm $q/(q - 2t)^2 > 0$ trên $[0, q/2)$, nên nó tăng ở đó, và $(q - \Delta')/(q - 2\Delta') \le (q - \Delta)/(q - 2\Delta)$. Vậy @thm:mcmc-colourings cho $G_{i-1}$ cho $t_{\mathrm{mix}}(\eta) \le T$. Vì $d(t)$ không tăng theo $t$ (@def:mixt-mixing-time), $d(T) \le \eta$. Vì $d(T)$ là khoảng cách lớn nhất trên mọi trạng thái xuất phát, phân phối của trạng thái sau $T$ bước từ cách tô màu tham lam cách phân phối đều trên $A_{m-i+1}$ không quá $\eta$.

*Ước lượng.* Viết $X'_j = X_{m-j+1}$, là tỉ lệ các mẫu cho $A_j$ nằm trong $A_{j-1}$. Cả $ms$ mẫu dùng các bit độc lập. Vậy @thm:cntg-jvv-counting với $\ell = m$ áp dụng được, và dạng thứ nhất của nó nói rằng với xác suất ít nhất là $\frac78$,
$$
(1 - \varepsilon)|A_0| \le |A_m| \, X'_1 \cdots X'_m
    \le (1 + \varepsilon)|A_0| .
$$
Ở đây $|A_m| \, X'_1 \cdots X'_m = q^n X_1 \cdots X_m$ và $|A_0| = |\Omega_q(G)|$. Khẳng định về trung vị là câu cuối cùng của cùng định lý đó.

*Thời gian.* Có $m$ giá trị của $i$ và $s$ mẫu cho mỗi giá trị, và mỗi mẫu tốn nhiều nhất $T$ bước. Một bước chọn một đỉnh, đọc các màu của nhiều nhất $\Delta$ láng giềng của nó và chọn một trong nhiều nhất $q$ màu, trong thời gian $O(q)$, vì $\Delta < q$. Các cách tô màu tham lam và các phép kiểm tra trên $e_i$ tốn thêm thời gian $O(mn + ms)$. Với $s = O(m/\varepsilon^2)$ và $T = O(n \ln(nm/\varepsilon))$ khi $\Delta$ cố định, vì $(q - \Delta)/(q - 2\Delta) \le \Delta + 1$, cận suy ra từ đây. Nó là một đa thức theo $n$, $m$ và $1/\varepsilon$, và trung vị nhân nó với $O(\ln(1/\delta))$.
:::

Với các đồ thị liên thông và với $\Delta$ và $q$ cố định, Jerrum chứng minh cùng bậc đó: một thời gian chạy không quá $c \, n m^2 \varepsilon^{-2} \max\{\ln(m/\varepsilon), 1\}$ với một hằng số $c$ khi $q \ge 2\Delta + 1$ [@jerrum2003, Corollary 4.6]. Một đồ thị liên thông có $n \le m + 1$, nên ở đó $\ln(nm/\varepsilon) = O(\ln(m/\varepsilon))$.

```go file=examples/D15/counting/colour.go region=colour-estimate
// ProductColourings estimates the number of proper q-colourings of g as q^N
// times the product of the sample means. For each i it draws s colourings of
// G_{i-1} and counts those that are proper on the edge e_i. If chain is true,
// a sample of G_{i-1} with i >= 2 is the state of Glauber dynamics after T
// steps from the greedy colouring, with T the bound of thm:mcmc-colourings
// for the tolerance tol and the largest degree of g; the sample of G_0 is a
// uniform map. If chain is false, the samples are exactly uniform, by
// rejection from uniform maps.
func ProductColourings(g *Graph, q, s int, tol float64, chain bool,
    rng *rand.Rand) float64 {
    est := math.Pow(float64(q), float64(g.N))
    x := make([]int, g.N)
    for i := 1; i <= len(g.Edges); i++ {
        h := g.Prefix(i - 1)
        e := g.Edges[i-1]
        t := 0
        if chain && i >= 2 {
            t = MixingBound(g.N, g.MaxDegree(), q, tol)
        }
        start := Greedy(h, q)
        hit := 0
        for k := 0; k < s; k++ {
            if chain && i >= 2 {
                copy(x, start)
                for j := 0; j < t; j++ {
                    GlauberStep(h, q, x, rng)
                }
            } else {
                for {
                    for v := range x {
                        x[v] = rng.IntN(q)
                    }
                    if proper(h, x) {
                        break
                    }
                }
            }
            if x[e[0]] != x[e[1]] {
                hit++
            }
        }
        est *= float64(hit) / float64(s)
    }
    return est
}

```

::: example ex:cntg-c6-colourings (Các cách tô màu bằng năm màu của chu trình có sáu đỉnh)
Với $C_6$ và $q = 5$, ta có $n = m = 6$ và $\Delta = 2$, và $|\Omega_5(C_6)| = 4^6 + 4 = 4100$. Lấy $\varepsilon = \frac12$. Khi đó $\eta = \frac{1}{72}$, $s = \lceil 1152 \cdot 6 \cdot 4 \rceil = 27648$, và
$$
T = \Big\lceil \frac{3}{1} \cdot 6 \cdot (\ln 6 + \ln 72) \Big\rceil
    = \lceil 18 \ln 432 \rceil = \lceil 109.23 \rceil = 110 .
$$
Chương trình `TestNumbersColourings` chạy bộ ước lượng $10$ lần với bộ sinh `rand.NewPCG(2026, 80)`. Trung bình của $10$ ước lượng là $4096.7$, với khoảng tin cậy $95\%$ của xấp xỉ chuẩn là $4096.7 \pm 16.3$, và sai số tương đối lớn nhất là $0.0115$. Định lý hứa hẹn sai số $\frac12$ với xác suất $\frac78$. Các hằng số của chứng minh rất dư dả, cả về $s$ lẫn về $T$: Chương 9 đã tìm được $t_{\mathrm{mix}}(\frac14) = 17$ cho xích này (@ex:mcmc-c6-five).
:::

::: pitfall pit:cntg-colouring-degree (Bậc của các đồ thị con)
Các bộ lấy mẫu chạy trên các đồ thị $G_{i-1}$, không phải trên $G$. Một cận thời gian trộn cho chính $G$ không nói gì về các đồ thị đó, vì một xích trên ít cạnh hơn là một xích khác. Chứng minh dùng hai sự kiện: bậc lớn nhất của $G_{i-1}$ không quá $\Delta$, và cận của @thm:mcmc-colourings tăng theo bậc. Sự kiện thứ hai cần một phép tính ngắn. Nếu không có nó, chúng ta sẽ cần một cận riêng cho mỗi $G_{i-1}$.
:::

::: check chk:cntg-colourings

1. Lấy đường đi $P_3$ với các cạnh $12$ và $23$, và $q = 3$. Hãy cho $|\Omega_3(G_0)|$, $|\Omega_3(G_1)|$ và $|\Omega_3(G_2)|$, và hai tỉ số. Hãy so sánh chúng với cận của @prop:cntg-colouring-ratios.
2. Các tỉ số chỉ cần $q > \Delta$. Chứng minh của @thm:cntg-colourings dùng $q > 2\Delta$ ở đâu?
:::
