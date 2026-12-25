---
title: "Một tập có chu vi nhỏ nhất"
source: content/N20-geometric-measure-theory/06-finite-perimeter/09-fper-existence.md
source_hash: "f53fa424"
translator: agent
reviewed_by: ""
---

Một sợi dây là một đường cong kín, và một màng xà phòng căng trên nó cố có diện tích nhỏ. Ta đặt một câu hỏi thuộc loại này cho các tập hợp. Cố định một tập bên ngoài một tập mở $A$. Ta có thể lấp $A$ thế nào để chu vi nhỏ nhất có thể? Nhờ tính compact và tính nửa liên tục dưới, chứng minh sự tồn tại rất ngắn.

## Sự tồn tại

Cho $A \subset \mathbb{R}^n$ là một tập mở và bị chặn, và cho $E_0$ có chu vi hữu hạn địa phương trong $\mathbb{R}^n$. Tập $E_0$ là *dữ liệu*. Gọi $\mathcal{A}$ là lớp tất cả các tập đo được $E$ trùng với $E_0$ bên ngoài $A$, tức là $|(E \Delta E_0) \setminus A| = 0$. Ta tính phần nào của biên? Chu vi $P(E; A)$ là một lựa chọn tồi. Tập $E_0 \setminus A$ có $P(E_0 \setminus A; A) = 0$, và biên của nó trên $\partial A$ không được tính. Một bước nhảy trên $\partial A$ phải tốn một chi phí nào đó. Vậy ta tính chu vi trong một tập mở lớn hơn $U$.

::: theorem thm:fper-plateau (Các tập có chu vi nhỏ nhất)
Cho $U$ là một tập mở bị chặn với $\overline{A} \subset U$.

1. Có một tập $E \in \mathcal{A}$ với $P(E; U) \le P(F; U)$ với mọi $F \in \mathcal{A}$.
2. Các tập có tính chất này là như nhau với mọi tập mở bị chặn $U$ chứa $\overline{A}$.
:::

::: proof
*Phần 1.* Gọi $m$ là cận dưới đúng của $P(F; U)$ với $F \in \mathcal{A}$. Nó hữu hạn, vì $E_0 \in \mathcal{A}$ và $U$ bị chặn. Lấy $E_h \in \mathcal{A}$ với $P(E_h; U) \to m$. Theo phần 2 của @thm:fper-compactness, một dãy con hội tụ trong $L^1_{\mathrm{loc}}(U)$ đến một tập $E \subset U$. Với một tập compact $K \subset U$, ta có
$$ |(E \Delta E_0) \cap K \setminus A| = \lim_{h \to \infty} |(E_h \Delta E_0) \cap K \setminus A| = 0 . $$ {#eq:fper-keeps-data}
Vậy $E$ trùng với $E_0$ trên $U \setminus A$. Bên ngoài $U$, ta định nghĩa $E$ là $E_0$. Khi đó $E \in \mathcal{A}$, và @prop:fper-semicontinuous cho $P(E; U) \le m$.

*Phần 2.* Cho $U \subset U'$ là hai tập như vậy, và cho $F \in \mathcal{A}$ với $P(F; U) < \infty$. Trong tập mở $W = \mathbb{R}^n \setminus \overline{A}$, tập $F$ bằng $E_0$, sai khác một tập có độ đo không. Các tập $U$ và $W$ phủ $\mathbb{R}^n$, nên với một phân hoạch đơn vị, $F$ có chu vi hữu hạn địa phương trong $\mathbb{R}^n$. Các độ đo $D1_F$ và $D1_{E_0}$ trùng nhau trên $W$, và $U' \setminus U \subset W$. Do đó
$$ P(F; U') = P(F; U) + P(E_0; U' \setminus U) . $$ {#eq:fper-other-window}
Số cuối cùng không phụ thuộc vào $F$, và nó hữu hạn. Nếu $P(F; U) = \infty$ thì cũng có $P(F; U') = \infty$. Vậy $U$ và $U'$ có cùng các tập có chu vi nhỏ nhất. Với hai tập tùy ý $U_1$ và $U_2$, so sánh cả hai với $U_1 \cap U_2$.
:::

Như trong @eq:fper-other-window, ta có $P(F; U) = P(F; \overline{A}) + P(E_0; U \setminus \overline{A})$. Vậy ta cực tiểu hóa $P(F; \overline{A})$, tức là chu vi trong tập đóng.

Định lý không nói gì về tính duy nhất, và biên của $E$ có thể chạm $\partial A$. Cho $A = \{ 1 < |x| < 2 \}$ và $E_0 = B(0, 1)$. Mỗi $F \in \mathcal{A}$ chứa hình cầu $B(0, 1)$, sai khác một tập có độ đo không, và nằm trong $\overline{B}(0, 2)$. Vậy $P(F) \ge P(B(0, 1))$ theo @exr:fper-convex. Vậy $E_0$ là một tập có chu vi nhỏ nhất, và toàn bộ biên của nó nằm trên $\partial A$.

::: example ex:fper-two-arcs (Hai cung trên một đường tròn)
Cho $A$ là hình tròn đơn vị mở và $0 < \alpha < 90°$. Dữ liệu là nón kép $E_0 = \{ |y| < |x| \tan \alpha \}$. Trên đường tròn, $E_0$ có hai cung, với các đầu mút $(\pm c, \pm s)$ trong đó $c = \cos \alpha$ và $s = \sin \alpha$. Hai tập trong $\mathcal{A}$ dùng các dây cung thẳng:

- Tập $E_1$ là $\{ |x| > c \}$ trong $A$. Biên của nó trong $\overline{A}$ là hai dây cung thẳng đứng, với tổng độ dài $4s$.
- Tập $E_2$ là $\{ |y| < s \}$ trong $A$. Biên của nó trong $\overline{A}$ là hai dây cung nằm ngang, với tổng độ dài $4c$.

Chính dữ liệu có độ dài $4$ trong $\overline{A}$. Ta chứng tỏ rằng mọi $E \in \mathcal{A}$ có $P(E; \overline{A}) \ge 4 \min(s, c)$. Vậy $E_1$ là một tập có chu vi nhỏ nhất với $\alpha \le 45°$, và $E_2$ là một tập như thế với $\alpha \ge 45°$. Với $\alpha = 45°$, cả hai đều là tập có chu vi nhỏ nhất.

*Một trường chứng minh điều đó.* Cho $\alpha \le 45°$, nên $s \le c$. Gán cho các điểm $(c, s)$ và $(-c, -s)$ giá trị $s$, và cho các điểm $(c, -s)$ và $(-c, s)$ giá trị $-s$. Hai trong số các điểm này có giá trị khác nhau thì cách nhau ít nhất $2s$. Vậy hàm này trên bốn điểm có hằng số Lipschitz $1$. Theo công thức McShane $\psi(z) = \min_p \big( \psi(p) + |z - p| \big)$, nó mở rộng được thành một hàm $\psi \colon \mathbb{R}^2 \to \mathbb{R}$ có hằng số Lipschitz $1$. Đặt $\psi_\varepsilon = \psi * \rho_\varepsilon$ và
$$ X = (-\partial_y \psi_\varepsilon, \ \partial_x \psi_\varepsilon) , \qquad \operatorname{div} X = 0 , \qquad |X| \le 1 . $$
Cho $\zeta \in C_c^\infty(\mathbb{R}^2)$ bằng $1$ ở gần $\overline{A}$. Cho $E \in \mathcal{A}$ với $P(E; \overline{A})$ hữu hạn. Các tích phân của $\operatorname{div}(\zeta X)$ trên $E$ và trên $E_1$ bằng nhau. Thật vậy, hai tập này chỉ khác nhau trong $A$, sai khác một tập có độ đo không, và ở đó divergence bằng $0$. Bên ngoài $\overline{A}$, các độ đo của $E$ và của $E_1$ trùng nhau. Vậy @eq:fper-normal cho
$$ P(E; \overline{A}) \ge \int_{\overline{A}} X \cdot \nu_E \, d|D1_E| = \int_{\overline{A}} X \cdot \nu_{E_1} \, d|D1_{E_1}| . $$ {#eq:fper-calibration}
Trên dây cung bên phải, $E_1$ có pháp tuyến ngoài $(-1, 0)$, và $X \cdot \nu_{E_1} = \partial_y \psi_\varepsilon$. Trên dây cung bên trái, tích này là $-\partial_y \psi_\varepsilon$. Hai tích phân là các hiệu của các giá trị tại các đầu mút. Vì $|\psi_\varepsilon - \psi| \le \varepsilon$, mỗi tích phân ít nhất là $2s - 2\varepsilon$. Cho $\varepsilon \to 0$.

Với $\alpha > 45°$, xoay mặt phẳng một góc $90°$ và lấy phần bù. Việc này đổi $\alpha$ thành $90° - \alpha$, và đổi $E_2$ thành $E_1$.
:::

Phương pháp của ví dụ này là tổng quát. Cho $X$ là một trường thuộc lớp $C^1$ ở gần $\overline{A}$ với $|X| \le 1$ và $\operatorname{div} X = 0$. Giả sử nó là pháp tuyến ngoài của một tập trong $\mathcal{A}$ trên biên của tập này trong $\overline{A}$. Khi đó tập này có chu vi nhỏ nhất. @fig:fper-cut (a) cho thấy $E_1$ với $\alpha = 35°$.

::: figure fig:fper-cut {fig=n20-fper-cut width=0.95}
(a) Tập $E_1$ của @ex:fper-two-arcs với $\alpha = 35°$. Các đường nét đứt là dữ liệu trong $A$. (b) Cùng bài toán đó cho các điểm ảnh có cạnh $\frac18$. Các điểm ảnh có tâm trong $A$ là tự do, và lát cắt cực tiểu với tám điểm ảnh kề chọn chúng.
:::

## Một lát cắt cực tiểu

Một máy tính có thể giải bài toán này cho các tập điểm ảnh. Chu vi trở thành một tổng trên các cặp điểm ảnh kề nhau: một cặp tốn một chi phí nếu một điểm ảnh nằm trong tập và điểm ảnh kia thì không. Khi đó bài toán trở thành một bài toán về một mạng.

Cho $N$ là một tập hữu hạn các *nút*, ở đây là các điểm ảnh. Với các cặp nút $p, q$ có một *chi phí* $c(p, q) = c(q, p) \ge 0$. Một số nút được cố định là đen và một số được cố định là trắng. Một tập *chấp nhận được* $S \subset N$ chứa mọi nút đen và không chứa nút trắng nào. Chi phí của nó là
$$ c(S) = \sum_{p \in S, \ q \notin S} c(p, q) . $$ {#eq:fper-cut-cost}
Một *lát cắt cực tiểu* là một tập chấp nhận được có chi phí nhỏ nhất. Thuật toán gửi một luồng từ các nút đen đến các nút trắng cho đến khi không gửi thêm được nữa.

::: algorithm alg:fper-min-cut (Lát cắt cực tiểu)
Đầu vào: các nút, các chi phí nguyên $c(p, q) = c(q, p) \ge 0$, và các nút đen cùng các nút trắng. Đầu ra: chi phí nhỏ nhất và lát cắt cực tiểu nhỏ nhất.

1. Đặt $a(p, q) = c(p, q)$ với mọi cặp có thứ tự. Đây là lượng còn gửi được từ $p$ đến $q$. Đặt luồng bằng $0$.
2. Tìm tập $S$ tất cả các nút có thể đến được từ một nút đen bằng các bước từ $p$ đến $q$ với $a(p, q) > 0$. Tìm theo thứ tự của số bước.
3. Nếu $S$ không chứa nút trắng nào thì dừng. Luồng là chi phí nhỏ nhất, và $S$ là lát cắt cực tiểu nhỏ nhất.
4. Nếu không, lấy đường đi vừa tìm được đến một nút trắng. Gọi $\delta$ là $a(p, q)$ nhỏ nhất trên đường đi đó. Trên mỗi bước từ $p$ đến $q$, trừ $\delta$ khỏi $a(p, q)$ và cộng $\delta$ vào $a(q, p)$. Cộng $\delta$ vào luồng, rồi quay lại bước 2.
:::

```go file=examples/N20/perimeter/perimeter.go region=mincut
// Pair joins the nodes A and B. A cut between them costs Cap.
type Pair struct{ A, B, Cap int }

// MinCut returns the least cost of a set of nodes that contains all nodes in
// black and none in white, and the smallest set with this cost.
func MinCut(nodes int, pairs []Pair, black, white []bool) (int, []bool) {
    at := make([][]int, nodes) // the pairs at a node: 2k from A to B, 2k+1 back
    free := make([]int, 2*len(pairs))
    for k, p := range pairs {
        at[p.A], at[p.B] = append(at[p.A], 2*k), append(at[p.B], 2*k+1)
        free[2*k], free[2*k+1] = p.Cap, p.Cap
    }
    end := func(e int) int { // the node to which e goes
        if e%2 == 0 {
            return pairs[e/2].B
        }
        return pairs[e/2].A
    }
    for flow := 0; ; {
        seen, from, queue := make([]bool, nodes), make([]int, nodes), []int{}
        for v := range nodes {
            if black[v] {
                seen[v], from[v], queue = true, -1, append(queue, v)
            }
        }
        last := -1
        for i := 0; i < len(queue) && last < 0; i++ {
            for _, e := range at[queue[i]] {
                if w := end(e); free[e] > 0 && !seen[w] {
                    seen[w], from[w], queue = true, e, append(queue, w)
                    if white[w] {
                        last = w
                        break
                    }
                }
            }
        }
        if last < 0 {
            return flow, seen
        }
        push := math.MaxInt
        for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
            push = min(push, free[from[v]])
        }
        for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
            free[from[v]] -= push
            free[from[v]^1] += push
        }
        flow += push
    }
}
```

::: proposition prop:fper-min-cut (Thuật toán là đúng)
Thuật toán dừng. Luồng ở cuối là chi phí nhỏ nhất của một tập chấp nhận được, và $S$ nằm trong mọi lát cắt cực tiểu.
:::

::: proof
Đặt $f(p, q) = c(p, q) - a(p, q)$. Tại mỗi thời điểm, $f(q, p) = -f(p, q)$ và $f(p, q) \le c(p, q)$. Tổng của $f(p, q)$ theo $q$ là $0$ với mỗi nút $p$ không đen cũng không trắng, vì một đường đi vào $p$ thì cũng ra khỏi nó. Cho $T$ là một tập chấp nhận được. Cộng các tổng này theo mọi $p \in T$. Các cặp bên trong $T$ triệt tiêu, và chỉ các nút đen trong $T$ có tổng khác $0$. Vậy
$$ \text{luồng} = \sum_{p \in T, \ q \notin T} f(p, q) \le c(T) . $$ {#eq:fper-flow-bound}
Luồng tăng ít nhất $1$ trong mỗi vòng và có cận này, nên thuật toán dừng. Ở cuối, không có bước nào với $a(p, q) > 0$ rời khỏi $S$. Vậy $f(p, q) = c(p, q)$ với mọi $p \in S$ và $q \notin S$, và luồng là $c(S)$. Theo @eq:fper-flow-bound, $S$ có chi phí nhỏ nhất. Nếu $T$ là một lát cắt cực tiểu khác thì @eq:fper-flow-bound là một đẳng thức đối với $T$. Vậy không có bước nào với $a(p, q) > 0$ rời khỏi $T$. Mọi nút đen nằm trong $T$, và do đó $S \subset T$.
:::

Nếu ta đổi vai trò của đen và trắng, thuật toán tìm được phần bù nhỏ nhất. Vậy nó cũng tìm được lát cắt cực tiểu lớn nhất. Lát cắt là duy nhất khi và chỉ khi hai tập này như nhau.

## Lưới đo độ dài nào?

Cho các điểm ảnh có cạnh $h$. Với *bốn điểm ảnh kề*, mỗi cặp điểm ảnh có một cạnh chung tốn $h$. Khi đó $c(S)$ là độ dài của biên, tức là độ dài trong @sec:fper-opening. Với *tám điểm ảnh kề*, ta gán chi phí $ah$ cho một cặp có một cạnh chung và $bh$ cho một cặp chỉ có một đỉnh chung, trong đó
$$ a = \sqrt2 - 1 = 0.4142 , \qquad b = 1 - \tfrac{1}{\sqrt2} = 0.2929 . $$ {#eq:fper-eight-weights}
Một cạnh thẳng dài có độ dài $\ell$ với pháp tuyến đơn vị $\nu$ cắt khoảng $\frac{\ell |\nu_1|}{h}$ cặp điểm ảnh kề trong một hàng và $\frac{\ell |\nu_2|}{h}$ cặp trong một cột. Theo hai hướng chéo, nó cắt khoảng $\frac{\ell |\nu_1 + \nu_2|}{h}$ và $\frac{\ell |\nu_1 - \nu_2|}{h}$ cặp. Vậy chi phí của nó là khoảng $\ell \varphi(\nu)$, với
$$ \varphi_4(\nu) = |\nu_1| + |\nu_2| , \qquad \varphi_8(\nu) = a \big( |\nu_1| + |\nu_2| \big) + b \big( |\nu_1 + \nu_2| + |\nu_1 - \nu_2| \big) . $$ {#eq:fper-grid-norms}
Không hàm nào trong hai hàm này là độ dài Euclid, và một lưới mịn hơn không thay đổi điều này. Với $\nu = (\cos \theta, \sin \theta)$ và $0 \le \theta \le 45°$, ta có $\varphi_4 = \cos \theta + \sin \theta$. Giá trị này là $1$ tại $0°$ và $\sqrt2$ tại $45°$, nên sai số lớn nhất là $41.4$ phần trăm. Với tám điểm ảnh kề, $a + 2b = 1$ cho $\varphi_8 = \cos \theta + (\sqrt2 - 1) \sin \theta$. Giá trị này là $1$ tại $0°$ và tại $45°$. Giá trị lớn nhất đạt tại $22.5°$ và bằng $\frac{1}{\cos 22.5°} = 1.0824$. Sai số lớn nhất là $8.2$ phần trăm. Nhiều điểm ảnh kề hơn với các chi phí thích hợp làm cho sai số nhỏ hơn [@boykovkolmogorov2003].

::: example ex:fper-grid (Lát cắt cực tiểu cho một nón kép và cho một nửa mặt phẳng)
Cho $A$ là hình tròn đơn vị. Chương trình lấy các điểm ảnh có tâm trong $A$ làm các điểm ảnh tự do, và dữ liệu cố định các điểm ảnh còn lại. Các chi phí là số nguyên: $ah$ và $bh$ được làm tròn đến năm chữ số thập phân của $h$. Với nón kép có $\alpha = 35°$, với $\alpha = 55°$ và với tám điểm ảnh kề, các chi phí nhỏ nhất nằm trong bảng. Hàng cuối cùng có các độ dài lấy từ @ex:fper-two-arcs. Các dây cung song song với các trục, và ở đó $\varphi_8 = 1$.

| $h$ | $\alpha = 35°$ | $\alpha = 55°$ |
| --- | --- | --- |
| $1/8$ | $2.3535$ | $2.3535$ |
| $1/16$ | $2.2500$ | $2.2500$ |
| $1/32$ | $2.3384$ | $2.3384$ |
| độ dài thật | $2.2943$ | $2.2943$ |

Hai cột trùng nhau. Phần bù của nón với $55°$ là nón đóng với $35°$, xoay đi $90°$. Các cạnh của lát cắt nằm trên các đường lưới còn các dây cung thật thì không, nên các số tăng rồi lại giảm.

Lấy dữ liệu là một nửa mặt phẳng có bờ đi qua tâm và tạo với trục $x$ một góc $\theta$. Khi đó tập có chu vi nhỏ nhất có dây cung độ dài $2$. Lưới cho các chi phí sau đây với $h = \frac{1}{32}$. Các số $2 \varphi$ là các giá trị ứng với một cạnh thẳng.

| $\theta$ | bốn điểm ảnh kề | $2 \varphi_4$ | tám điểm ảnh kề | $2 \varphi_8$ |
| --- | --- | --- | --- | --- |
| $0°$ | $2.0000$ | $2.0000$ | $2.0183$ | $2.0000$ |
| $22.5°$ | $2.6250$ | $2.6131$ | $2.1673$ | $2.1648$ |
| $45°$ | $2.8750$ | $2.8284$ | $2.0238$ | $2.0000$ |

Với $\theta = 0$, chương trình cho thấy lát cắt cực tiểu là duy nhất và là nửa mặt phẳng của dữ liệu. Nó cũng là duy nhất với $\theta = 45°$ và tám điểm ảnh kề. Trong ba trường hợp còn lại, lát cắt cực tiểu nhỏ nhất và lát cắt cực tiểu lớn nhất khác nhau. Vậy trên lưới, dữ liệu không nhất thiết xác định một tập duy nhất có chi phí nhỏ nhất.
:::

::: check chk:fper-existence
1. Vì sao $P(E; A)$ là đại lượng không đúng để cực tiểu hóa trong @thm:fper-plateau?
2. Cho $E_0$ là một nửa mặt phẳng có bờ gặp hình tròn đơn vị mở $A$. Hãy tìm một tập có chu vi nhỏ nhất và một trường chứng minh điều đó.
3. Xoay hình một góc $45°$ trong lưới với bốn điểm ảnh kề. Chi phí của một cạnh nằm ngang dài thay đổi theo hệ số nào?
:::
