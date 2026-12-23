---
title: "Các điểm nhảy"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/08-esst-jumps.md
source_hash: "6b8a999c"
translator: agent
reviewed_by: ""
---

Theo @eq:esst-chromatic, mật độ Turán của một đồ thị là một trong các số $0, \frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \dots$. Không đồ thị nào có mật độ Turán nằm trong khoảng mở từ $0$ đến $\frac{1}{2}$. Với siêu đồ thị, có một khoảng trống như vậy không?

::: corollary cor:esst-jump (Khoảng trống đầu tiên)
Cho $k \ge 2$, và cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có ít nhất một cạnh. Khi đó $\pi(\mathcal{H}) = 0$ hoặc $\pi(\mathcal{H}) \ge \frac{k!}{k^k}$. Trường hợp thứ nhất xảy ra khi và chỉ khi $\mathcal{H}$ là $k$-phần.
:::

::: proof
Nếu $\mathcal{H}$ là $k$-phần, thì $\pi(\mathcal{H}) = 0$ theo @cor:esst-partite-zero. Nếu không, thì không [[complete-partite-hypergraph|siêu đồ thị k-phần đầy đủ]] nào chứa $\mathcal{H}$, vì mỗi siêu đồ thị nằm trong một siêu đồ thị $k$-phần cũng là $k$-phần. Siêu đồ thị $K^{(k)}(a)$ có $n = ka$ đỉnh và $a^k$ cạnh, nên
$$ \pi(\mathcal{H}) \ge \lim_{a \to \infty} \frac{a^k}{\binom{ka}{k}} = \frac{k!}{k^k} . $$
:::

Với $k = 2$, số này là $\frac{1}{2}$. Với $k = 3$ nó là $\frac{6}{27} = \frac{2}{9} \approx 0.222$, và với $k = 4$ nó là $\frac{24}{256} = \frac{3}{32}$. Cận $\frac{2}{9}$ đạt được: siêu đồ thị 3-đều với các cạnh $123$, $124$, $345$ có mật độ Turán $\frac{2}{9}$. Đây là một định lý của Frankl và Füredi [@franklfuredi1983], ta phát biểu mà không chứng minh.

## Các phần dày của siêu đồ thị thưa

Khoảng trống này có một dạng mạnh hơn. Một siêu đồ thị có mật độ dương nhỏ chứa những phần lớn dày hơn nhiều so với toàn bộ siêu đồ thị. Erdős đã hỏi điều này đúng với những mật độ nào.

::: definition def:esst-jump (Điểm nhảy)
Cho $k \ge 2$ và $0 \le \alpha < 1$. Số $\alpha$ là một **điểm nhảy** cho $k$ nếu có một $c > 0$ với tính chất sau. Với mọi $\varepsilon > 0$ và mọi số nguyên $m \ge k$, có một $n_0$ như sau. Nếu một siêu đồ thị $k$-đều trên $n \ge n_0$ đỉnh có mật độ ít nhất $\alpha + \varepsilon$, thì nó có một tập $m$ đỉnh mà trên đó mật độ của nó ít nhất là $\alpha + c$.
:::

Điều cốt yếu là $c$ không phụ thuộc vào $\varepsilon$ và cũng không phụ thuộc vào $m$. Phần mật độ vượt quá $\alpha$ có thể nhỏ tùy ý, nhưng với mỗi kích thước cố định, một tập con nào đó có kích thước ấy dày hơn một lượng cố định.

::: proposition prop:esst-jump-zero (Các số nhỏ hơn $k!/k^k$ là điểm nhảy)
Cho $k \ge 2$. Mỗi $\alpha$ với $0 \le \alpha < \frac{k!}{k^k}$ là một điểm nhảy cho $k$, với $c = \frac{k!}{k^k} - \alpha$.
:::

::: proof
Cho $\varepsilon > 0$ và $m \ge k$. Một siêu đồ thị $\mathcal{G}$ có mật độ ít nhất $\alpha + \varepsilon$ thì có ít nhất $\varepsilon \binom{n}{k}$ cạnh, và số này ít nhất là $\varepsilon n^k/(2 \, k!)$ với $n$ lớn. Theo @cor:esst-partite-zero, $\mathcal{G}$ chứa $K^{(k)}(m)$ khi $n$ đủ lớn theo $k$, $m$ và $\varepsilon$.

Gọi $b(m)$ là số cạnh lớn nhất của một siêu đồ thị $k$-phần trên $m$ đỉnh. Một siêu đồ thị $k$-phần vẫn là $k$-phần khi ta bỏ đi một đỉnh. Vậy chứng minh của @prop:esst-density-exists chỉ ra rằng $b(m)/\binom{m}{k}$ không tăng theo $m$. Với $m = ka$, thương này là $a^k/\binom{ka}{k}$, theo bất đẳng thức giữa trung bình nhân và trung bình cộng của các kích thước lớp, nên giới hạn của nó là $\frac{k!}{k^k}$. Vậy $b(m) \ge \frac{k!}{k^k} \binom{m}{k}$ với mọi $m$. Một siêu đồ thị $k$-phần đầy đủ có $b(m)$ cạnh trên $m$ đỉnh có các lớp với kích thước không quá $m$, nên $K^{(k)}(m)$ chứa nó. Trên $m$ đỉnh của nó, $\mathcal{G}$ có mật độ ít nhất $\frac{k!}{k^k} = \alpha + c$.
:::

Một điểm nhảy cho một khoảng trống giữa các mật độ Turán, kể cả với các họ.

::: proposition prop:esst-jump-gap (Một điểm nhảy cho một khoảng trống)
Cho $\alpha$ là một điểm nhảy cho $k$ với hằng số $c$. Khi đó không có họ khác rỗng $\mathcal{F}$ nào gồm các siêu đồ thị $k$-đều, mỗi siêu đồ thị có ít nhất một cạnh, thỏa mãn $\alpha < \pi(\mathcal{F}) < \alpha + c$.
:::

::: proof
Giả sử $\pi(\mathcal{F}) = \alpha + \varepsilon$ với $0 < \varepsilon < c$. Cho $m \ge k$, và cho $\mathcal{G}$ là một siêu đồ thị trên $n$ đỉnh, không chứa thành viên nào của $\mathcal{F}$ và có $\operatorname{ex}(n, \mathcal{F})$ cạnh. Theo @prop:esst-density-exists, mật độ của nó ít nhất là $\pi(\mathcal{F}) = \alpha + \varepsilon$. Với $n$ lớn, nó có một tập $m$ đỉnh với mật độ ít nhất $\alpha + c$. Phần của $\mathcal{G}$ trên tập này không chứa thành viên nào của $\mathcal{F}$, nên $\operatorname{ex}(m, \mathcal{F})/\binom{m}{k} \ge \alpha + c$. Điều này đúng với mọi $m \ge k$, nên $\pi(\mathcal{F}) \ge \alpha + c$, mâu thuẫn.
:::

## Những số nào là điểm nhảy?

Với đồ thị, mọi số trong $[0, 1)$ đều là điểm nhảy. Điều này suy ra từ định lý Erdős-Stone, và nó là @exr:esst-graph-jumps. Erdős đã nêu giả thuyết rằng điều tương tự đúng với mọi $k \ge 3$. Giả thuyết này sai. Ta phát biểu ba kết quả mà không chứng minh.

- Frankl và Rödl đã chứng minh rằng với $k \ge 3$ và mỗi số nguyên $l > 2k$, số $1 - \frac{1}{l^{k-1}}$ không phải là một điểm nhảy cho $k$ [@franklrodl1984]. Với $k = 3$ và $l = 7$, số này là $\frac{48}{49}$.
- Baber và Talbot đã chứng minh rằng với $k = 3$, mọi số trong $[0.2299, 0.2316)$ và mọi số trong $[0.2871, \frac{8}{27})$ đều là điểm nhảy [@babertalbot2011]. Đây là các điểm nhảy lớn hơn $\frac{2}{9}$. Số $0.2871$ là cận trên của họ cho mật độ Turán của $K_4^{(3)}$ bỏ đi một cạnh, và mật độ này ít nhất là $\frac{2}{7} \approx 0.2857$ theo @exr:esst-minus-edge.
- Füredi, Pikhurko và Simonovits đã chứng minh rằng siêu đồ thị với các cạnh $abc$, $ade$, $bde$, $cde$ có mật độ Turán $\frac{4}{9}$ [@furedipikhurko2003].

Câu hỏi $\frac{2}{9}$ có phải là một điểm nhảy cho $k = 3$ hay không vẫn còn mở. Nếu đúng, thì có một khoảng trống thứ hai ngay trên $\frac{2}{9}$. Về chính số $\frac{2}{9}$, @prop:esst-jump-zero không nói gì.

Một bản thảo của Liu và Mubayi tuyên bố rằng $\frac{4}{9}$ không phải là một điểm nhảy cho $k = 3$ (arXiv 2605.13567, ngày 13 tháng 5 năm 2026) [@liumubayi2026]. Các tác giả nêu giả thuyết rằng đó là số nhỏ nhất không phải là điểm nhảy. Bản thảo này chưa được bình duyệt, và ta không dùng nó ở bất kỳ đâu.

@fig:esst-densities đặt các giá trị đã biết trên hai đường thẳng. Với $k = 2$, bức tranh đã đầy đủ. Với $k = 3$, ta đánh dấu bốn giá trị đã được chứng minh và một khoảng đã biết là trống.

::: figure fig:esst-densities {fig=d7-esst-densities width=1}
Mật độ Turán của các siêu đồ thị đơn lẻ trong $[0, 1]$. Phía trên, $k = 2$: tất cả các giá trị $1 - \frac{1}{r}$ đến $r = 12$. Phía dưới, $k = 3$: bốn trong số các giá trị đã được chứng minh, $0$, $\frac{2}{9}$, $\frac{4}{9}$ và $\frac{3}{4}$, và khoảng từ $\frac{5}{9}$ đến $0.5617$ chứa $\pi(K_4^{(3)})$. Các phần tô đậm là các khoảng trống đầu tiên, từ $0$ đến $\frac{1}{2}$ và từ $0$ đến $\frac{2}{9}$.
:::

::: pitfall pit:esst-gap-open (Khoảng trống kết thúc ở $2/9$, và phần tiếp theo chưa được biết)
Khoảng trống đã được chứng minh với $k = 3$ là khoảng mở từ $0$ đến $\frac{2}{9}$. Bản thân số $\frac{2}{9}$ là một mật độ Turán.
:::

::: check chk:esst-jumps
1. Khoảng trống đầu tiên với $k = 5$ là gì?
2. Một họ các siêu đồ thị 4-đều có thể có mật độ Turán $0.09$ không? Các kết quả đã được chứng minh nói gì về $0.1$?
3. Trong @def:esst-jump, điều gì hỏng nếu $c$ được phép phụ thuộc vào $m$?
:::
