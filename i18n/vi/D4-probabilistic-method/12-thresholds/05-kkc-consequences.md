---
title: "Các hệ quả"
source: content/D4-probabilistic-method/12-thresholds/05-kkc-consequences.md
source_hash: "ceb86e98"
translator: agent
reviewed_by: ""
---

@cor:kkc-fknp biến một độ đo trải thành một ngưỡng. Với một tính chất có các phần tử tối tiểu gồm $\ell$ điểm, một độ đo $\tau$-trải trên chúng cho $p_c \le 16 \, \tau \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. Trong mục này, độ đo luôn là bản sao ngẫu nhiên đều của cấu trúc, và việc cần làm là chặn $\mathbb{P}(T \subseteq S)$ cho một bản sao ngẫu nhiên $S$. Một ước lượng về giai thừa giảm làm được phần lớn việc đó.

::: lemma lem:kkc-falling (Một cận cho giai thừa giảm)
Với các số nguyên $0 \le s \le m$ có $m \ge 1$, ta có $m^{\underline{s}} = m (m - 1) \cdots (m - s + 1) \ge (m/e)^s$.
:::

::: proof
Hàm lôgarit $\ln x$ tăng, nên $\ln j \ge \int_{j-1}^{j} \ln x \, dx$ với mỗi $j \ge 1$. Lấy tổng theo $j = m - s + 1, \dots, m$,
$$ \ln m^{\underline{s}} \ge \int_{m-s}^{m} \ln x \, dx = m \ln m - (m - s) \ln (m - s) - s , $$
với $0 \ln 0 = 0$. Vì $\ln (m - s) \le \ln m$, vế phải ít nhất là $m \ln m - (m - s) \ln m - s = s \ln m - s$.
:::

::: lean lem:kkc-falling
:::

## Chu trình Hamilton

::: theorem thm:kkc-hamilton (Chu trình Hamilton) {lean="none: rests on cor:kkc-fknp"}
Cho $n \ge 3$, và cho $\mathcal{F}$ là họ tăng gồm các đồ thị trên $[n]$ có một chu trình Hamilton. Khi đó
$$ p_c(\mathcal{F}) \le \frac{32 e \big( \lfloor \log_2 n \rfloor + 1 \big)}{n - 1} . $$
:::

::: proof
Các phần tử tối tiểu là $(n - 1)!/2$ chu trình Hamilton của $K_n$, mỗi chu trình có $n$ cạnh, nên $\ell = n$. Cho $C$ là một chu trình Hamilton ngẫu nhiên đều, xem như một tập cạnh. Ta chứng minh rằng luật của nó là $\tau$-trải với $\tau = 2e/(n - 1)$. Khi đó @cor:kkc-fknp cho định lý.

Cho $T$ là một tập gồm $s$ cạnh. Nếu $s = n$ thì $T \subseteq C$ buộc $T = C$, và $\mathbb{P}(T \subseteq C) \le 2/(n - 1)!$. Theo @lem:kkc-falling, $(n - 1)! \ge \big( (n - 1)/e \big)^{n-1}$, nên xác suất này nhiều nhất là $2 e^{n-1} / (n - 1)^{n-1}$, nhỏ hơn $\tau^n = 2^n e^n / (n - 1)^n$ vì $2(n - 1) < 2^n e$.

Với $s = 0$, cận là $1 \le 1$. Bây giờ cho $1 \le s \le n - 1$. Nếu $T$ nằm trong một chu trình Hamilton thì $T$ là một *rừng tuyến tính*: một hợp rời của $c \ge 1$ đường đi, không có đỉnh bậc $3$ trở lên và không có chu trình. Các đường đi này phủ $s + c$ đỉnh. Co mỗi đường đi thành một khối duy nhất. Mỗi đỉnh trong $n - s - c$ đỉnh còn lại cũng là một khối, nên có $n - s$ khối. Một chu trình Hamilton chứa $T$ là một thứ tự vòng của các khối, cùng với một hướng cho mỗi đường đi. Có $(n - s - 1)!/2$ thứ tự vòng nếu không phân biệt chiều đảo ngược và $2^c$ cách chọn hướng, nên có $2^{c-1} (n - s - 1)!$ chu trình chứa $T$. Công thức này cũng đúng khi $n - s \le 2$, như một phép đếm trực tiếp cho thấy. Do đó, với $c \le s$ và @lem:kkc-falling cho $m = n - 1$,
$$ \mathbb{P}(T \subseteq C) = \frac{2^{c-1} (n - s - 1)!}{(n - 1)!/2} = \frac{2^c}{(n - 1)^{\underline{s}}} \le \frac{2^s e^s}{(n - 1)^s} = \tau^s . $$
Nếu $T$ không là một rừng tuyến tính và $s < n$ thì $\mathbb{P}(T \subseteq C) = 0$.
:::

Cận này có đúng cấp. Một chu trình Hamilton cần mỗi đỉnh có bậc ít nhất là $2$, nên cũng như với cặp ghép hoàn hảo, $p_c(\mathcal{F}) > \ln n / n$ khi $n$ lớn. Giá trị thật là $(\ln n + \ln \ln n + O(1))/n$ theo @prop:gnp-hamilton. Hằng số $32e$ còn xa $1$, như @fig:kkc-hamilton cho thấy, nhưng chứng minh không dùng gì về chu trình Hamilton ngoài một phép đếm. Ngưỡng kỳ vọng có cấp $1/n$: các cặp cạnh tại đỉnh $1$ tạo thành một phủ có chi phí $\binom{n-1}{2} p^2$, nên $q(\mathcal{F}) \ge 1/\sqrt{(n - 1)(n - 2)} > 1/(n - 1)$, và @prop:kkc-spread-bound cho $q(\mathcal{F}) < 2e/(n - 1)$.

::: figure fig:kkc-hamilton {fig=d4-kkc-hamilton width=1}
Chu trình Hamilton trong $G(n, p)$, với $n p$ theo $n$ trên các trục lôgarit. Đường cong trên cùng là cận của @thm:kkc-hamilton nhân với $n$. Đường cong nét đứt là dạng giới hạn $\ln n + \ln \ln n - \ln \ln 2$ của $n \, p_c$ từ @prop:gnp-hamilton, và đường cong thấp nhất là $\ln n$. Tại $n = 100$, cận là $615$ và dạng giới hạn là $6.50$. Tại $n = 10^6$, chúng là $1740$ và $16.8$. Hai đường cong trên có tỉ số bị chặn.
:::

## Cặp ghép hoàn hảo trong siêu đồ thị

Phần mở đầu hỏi về ngưỡng của một cặp ghép hoàn hảo trong một siêu đồ thị $3$-đều ngẫu nhiên. Cùng phương pháp đó trả lời câu hỏi này, sai khác một thừa số hằng, cho siêu đồ thị $k$-đều bất kỳ.

::: theorem thm:kkc-hypergraph-matching (Cặp ghép hoàn hảo của siêu đồ thị đều) {lean="none: rests on cor:kkc-fknp"}
Cho $k \ge 2$ và cho $n \ge k$ là một bội của $k$. Cho $\mathcal{F}$ là họ tăng gồm các siêu đồ thị $k$-đều trên $[n]$ có một cặp ghép hoàn hảo, trên tập $X$ gồm $\binom{n}{k}$ tập con có kích thước $k$. Khi đó
$$ p_c(\mathcal{F}) \le 16 \Big( \frac{e k}{n} \Big)^{k-1} \Big( \Big\lfloor \log_2 \frac{n}{k} \Big\rfloor + 1 \Big) . $$
:::

::: proof
Gọi $\Phi(n)$ là số cặp ghép hoàn hảo của siêu đồ thị $k$-đều đầy đủ trên $n$ đỉnh. Cạnh của một cặp ghép hoàn hảo chứa đỉnh $1$ có thể chọn theo $\binom{n-1}{k-1}$ cách, và phần còn lại là một cặp ghép hoàn hảo của $n - k$ đỉnh khác. Vậy $\Phi(n) = \binom{n-1}{k-1} \Phi(n - k)$. Mỗi cặp ghép hoàn hảo có $\ell = n/k$ cạnh.

Cho $M$ là một cặp ghép hoàn hảo ngẫu nhiên đều, và $T$ là một tập gồm $s$ cạnh. Nếu $T$ không là một cặp ghép thì $\mathbb{P}(T \subseteq M) = 0$. Nếu nó là một cặp ghép, các cặp ghép hoàn hảo chứa $T$ là các cặp ghép hoàn hảo của $n - ks$ đỉnh còn lại. Với $m_j = n - jk$,
$$ \mathbb{P}(T \subseteq M) = \frac{\Phi(n - ks)}{\Phi(n)} = \prod_{j=0}^{s-1} \binom{m_j - 1}{k - 1}^{-1} . $$
Từ $\binom{m}{k} \ge (m/k)^k$ ta được $\binom{m - 1}{k - 1} = \frac{k}{m} \binom{m}{k} \ge (m/k)^{k-1}$. Vậy mỗi thừa số nhiều nhất là $(k/m_j)^{k-1}$, và
$$ \mathbb{P}(T \subseteq M) \le \Big( \prod_{j=0}^{s-1} \frac{k}{n - jk} \Big)^{k-1} = \Big( \frac{1}{(n/k)^{\underline{s}}} \Big)^{k-1} \le \Big( \frac{e k}{n} \Big)^{(k-1)s} , $$
theo @lem:kkc-falling với $m = n/k$. Vậy luật của $M$ là $\tau$-trải với $\tau = (ek/n)^{k-1}$, và @cor:kkc-fknp cho cận.
:::

Với $k = 3$, cận có cấp $\ln n / n^2$, đúng cấp mà phần mở đầu tìm được từ các đỉnh cô lập. Với $k = 2$, nó cho $p_c \le 32 e \big( \lfloor \log_2 (n/2) \rfloor + 1 \big)/n$ cho các cặp ghép hoàn hảo của $G(n, p)$. Johansson, Kahn và Vu đã chứng minh nhiều hơn.

::: proposition prop:kkc-jkv (Bài toán Shamir, phát biểu không chứng minh) {lean="none: a cited result, stated without proof in the book"}
Với mỗi $k \ge 2$, có một hằng số $C_k$ như sau. Đặt $p = C_k \ln n / n^{k-1}$, và cho $n \to \infty$ qua các bội của $k$. Khi đó siêu đồ thị $k$-đều ngẫu nhiên trên $[n]$ có một cặp ghép hoàn hảo với xác suất dần tới $1$ [@johanssonkahnvu2008].
:::

@thm:kkc-hypergraph-matching chặn $p_c$, nơi xác suất bằng $1/2$. Cùng với @thm:gnp-bollobas-thomason, nó cho một cặp ghép hoàn hảo whp khi $p \, n^{k-1} / \ln n \to \infty$. Johansson, Kahn và Vu đạt xác suất gần $1$ tại một bội hằng của $\ln n / n^{k-1}$.

## Cây khung có bậc bị chặn

Cho $Y$ là một cây trên $[n]$ với $n \ge 2$ và bậc lớn nhất $\Delta$. Một *bản sao* của $Y$ là tập cạnh $\sigma(Y) = \{ \sigma(u) \sigma(v) : uv \in Y \}$ với một hoán vị $\sigma$ của $[n]$. Cho $\mathcal{F}$ là họ tăng gồm các đồ thị trên $[n]$ chứa một bản sao của $Y$. Các phần tử tối tiểu của nó là các bản sao, mỗi bản sao có $\ell = n - 1$ cạnh.

::: proposition prop:kkc-spanning-tree (Cây khung) {lean="none: rests on cor:kkc-fknp"}
Với một cây $Y$ trên $[n]$ có $n \ge 2$ và bậc lớn nhất $\Delta$,
$$ p_c(\mathcal{F}) \le \frac{16 e^2 \Delta \big( \lfloor \log_2 (n - 1) \rfloor + 1 \big)}{n} . $$
:::

::: proof
Cho $\sigma$ là một hoán vị ngẫu nhiên đều và $S = \sigma(Y)$. Luật của nó là một độ đo xác suất trên các bản sao. Cho $T$ là một tập gồm $s \ge 1$ cạnh. Nếu $T$ có một chu trình thì $\mathbb{P}(T \subseteq S) = 0$. Ngược lại, $T$ là một rừng. Gọi $c$ là số thành phần có cạnh của nó, và $V(T)$ là tập $s + c$ đỉnh của nó.

Biến cố $T \subseteq \sigma(Y)$ nói rằng $\varphi = \sigma^{-1}$, thu hẹp trên $V(T)$, biến mỗi cạnh của $T$ thành một cạnh của $Y$. Ta đếm các ánh xạ như vậy. Trong mỗi thành phần của $T$, chọn một gốc và liệt kê các đỉnh sao cho mỗi đỉnh sau gốc có một láng giềng đứng trước nó trong danh sách. Gốc có nhiều nhất $n$ ảnh. Mỗi đỉnh sau phải được biến thành một láng giềng của ảnh của láng giềng đứng trước đó, nên nó có nhiều nhất $\Delta$ ảnh. Một thành phần có $v$ đỉnh thì có $v - 1$ cạnh, nên có nhiều nhất $n^c \Delta^s$ ánh xạ như vậy. Mỗi đơn ánh từ $V(T)$ vào $[n]$ là thu hẹp của $\sigma^{-1}$ với xác suất $1 / n^{\underline{s+c}}$. Theo @lem:kkc-falling, và với $c \le s$,
$$ \mathbb{P}(T \subseteq S) \le \frac{n^c \Delta^s}{n^{\underline{s+c}}} \le \frac{n^c \Delta^s e^{s+c}}{n^{s+c}} = \Big( \frac{e \Delta}{n} \Big)^s e^c \le \Big( \frac{e^2 \Delta}{n} \Big)^s . $$
Vậy luật của $S$ là $\tau$-trải với $\tau = e^2 \Delta / n$, và @cor:kkc-fknp cho cận.
:::

Với một đường đi, $\Delta = 2$, và cận có cấp $\ln n / n$, đúng cấp vì một đồ thị có đường đi khung thì không có đỉnh cô lập. Với một hình sao, $\Delta = n - 1$, và cận vô dụng, đúng như phải thế: hình sao cần một đỉnh bậc $n - 1$, mà đỉnh này chỉ xuất hiện khi $p$ gần $1$. Montgomery đã chứng minh cận đúng cấp trong trường hợp bậc bị chặn, điều mà Kahn đã đưa ra như một giả thuyết.

::: proposition prop:kkc-montgomery (Cây khung, phát biểu không chứng minh) {lean="none: a cited result, stated without proof in the book"}
Với mỗi $\Delta$, có một hằng số $C_\Delta$ như sau. Với mỗi $n$, cho $Y_n$ là một cây trên $[n]$ có bậc lớn nhất nhiều nhất là $\Delta$. Khi đó đồ thị ngẫu nhiên $G(n, C_\Delta \ln n / n)$ chứa một bản sao của $Y_n$ với xác suất dần tới $1$ [@montgomery2019].
:::

::: check chk:kkc-consequences
1. Với $n = 4$, hãy đếm các chu trình Hamilton của $K_4$ chứa một cạnh cố định, và so sánh với công thức $2^{c-1} (n - s - 1)!$.
2. @thm:kkc-hypergraph-matching cho gì khi $k = 2$ và $n = 4$, và kết quả đó có hữu ích không?
3. Vì sao chứng minh của @prop:kkc-spanning-tree cần $c \le s$?
:::
