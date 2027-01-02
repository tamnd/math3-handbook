---
title: "Xích trên các cặp ghép"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/04-canp-monomer-dimer.md
source_hash: "723cf972"
translator: agent
reviewed_by: ""
---

Trong mục này, $G = (V, E)$ là một đồ thị có $n$ đỉnh và $m \ge 1$ cạnh, và $\mathcal{M}(G)$ là tập mọi cặp ghép của nó, kể cả cặp ghép rỗng. Chúng ta đánh số các đỉnh là $0, 1, \dots, n - 1$, và dùng thứ tự này ở phần dưới. Một cặp ghép có nhiều nhất $n/2$ cạnh, vì các cạnh của nó có $2|M|$ đầu mút khác nhau. @exr:canp-lean-matching chứng minh điều này trong Lean.

::: definition def:canp-monomer-dimer (Mô hình monome-đime) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a PMF on the matchings of a SimpleGraph"}
Cho $\lambda > 0$. **Mô hình monome-đime** trên $G$ với *hoạt độ* $\lambda$ là phân phối
$$
\pi_\lambda(M) = \frac{\lambda^{|M|}}{Z(\lambda)} \quad (M \in \mathcal{M}(G)) , \qquad
    Z(\lambda) = \sum_{M \in \mathcal{M}(G)} \lambda^{|M|} = \sum_{k \ge 0} m_k \lambda^k ,
$$
trong đó $m_k$ là số cặp ghép có $k$ cạnh. Đa thức $Z$ là *hàm phân hoạch* của mô hình.
:::

Các tên này đến từ vật lý: một cạnh của $M$ là một đime, một phân tử nằm trên hai vị trí, và một đỉnh không được $M$ phủ là một monome. Với $\lambda = 1$, phân phối là đều trên $\mathcal{M}(G)$ và $Z(1) = |\mathcal{M}(G)|$. Một $\lambda$ lớn ưu tiên các cặp ghép lớn, và $m_k \lambda^k / Z(\lambda)$ là xác suất để một cặp ghép ngẫu nhiên có $k$ cạnh. Chúng ta viết $\pi$ thay cho $\pi_\lambda$ khi $\lambda$ cố định, và
$$
\bar\lambda = \max\{1, \lambda\} .
$$

::: definition def:canp-js-chain (Xích Jerrum-Sinclair) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Matrix.rowStochastic matrix indexed by the finite set of matchings"}
**Xích Jerrum-Sinclair** trên $\mathcal{M}(G)$ với hoạt độ $\lambda$ đi từ $M$ như sau. Với xác suất $\frac12$, nó ở lại $M$. Nếu không, nó chọn một cạnh $e = uv$ của $G$ một cách ngẫu nhiên đều và đề xuất cặp ghép $M'$ dưới đây:

1. nếu $e \in M$ thì $M' = M - e$ (một *nước đi xuống*);
2. nếu cả $u$ và $v$ đều không được $M$ phủ thì $M' = M + e$ (một *nước đi lên*);
3. nếu một trong hai đỉnh $u, v$ không được $M$ phủ và đỉnh kia được một cạnh $e' \in M$ phủ thì $M' = M + e - e'$ (một *nước đi trượt*);
4. nếu không thì $M' = M$.

Nó đi tới $M'$ với xác suất $\min\{1, \pi(M') / \pi(M)\} = \min\{1, \lambda^{|M'| - |M|}\}$, và nếu không thì nó ở lại $M$.
:::

@fig:canp-moves cho thấy ba nước đi. Mỗi đề xuất $M'$ lại là một cặp ghép. Xích này là một [[metropolis-chain|xích Metropolis]] lười cho phân phối $\pi_\lambda$, với các đề xuất ở trên.

::: figure fig:canp-moves {fig=d15-canp-moves width=0.95}
Ba nước đi của xích Jerrum-Sinclair. Các cạnh đậm thuộc cặp ghép, và cạnh được chọn $e$ là nét đứt trước nước đi. Một nước đi xuống xóa $e$, một nước đi lên thêm $e$ giữa hai đỉnh tự do, và một nước đi trượt thêm $e$ và xóa cạnh $e'$ phủ một đầu mút của $e$.
:::

::: proposition prop:canp-js-reversible (Xích là khả nghịch) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with detailed balance over the finite set of matchings"}
Xích Jerrum-Sinclair là lười, tối giản và không tuần hoàn, và nó khả nghịch đối với $\pi_\lambda$. Với $M \ne M'$ mà $P(M, M') > 0$, luồng của nó là
$$
Q(M, M') = \frac{1}{2m} \min\{\pi(M), \pi(M')\} .
$$
:::

::: proof
Cho $M' \ne M$ là một đề xuất từ $M$. Có đúng một cạnh cho đề xuất này: cạnh $M - M'$ với một nước đi xuống, và cạnh $M' - M$ với một nước đi lên hoặc một nước đi trượt. Vậy $P(M, M') = \frac{1}{2m} \min\{1, \pi(M') / \pi(M)\}$, và $\pi(M) P(M, M') = \frac{1}{2m} \min\{\pi(M), \pi(M')\}$.

Mỗi nước đi có một nước đi ngược. Nước đi ngược của một nước đi xuống với $e$ là nước đi lên với $e$, và ngược lại. Với một nước đi trượt, cho $e = uv$, trong đó $u$ tự do và $v$ được $e' = vx$ phủ. Trong $M' = M + e - e'$, đỉnh $v$ được $e$ phủ, và $x$ tự do, vì $e'$ là cạnh duy nhất của $M$ tại $x$. Vậy cạnh $e'$ đề xuất nước đi trượt từ $M'$ tới $M' + e' - e = M$. Do đó $P(M', M) > 0$ khi và chỉ khi $P(M, M') > 0$, và luồng ở trên đối xứng theo $M$ và $M'$. Đây là điều kiện cân bằng chi tiết, và $\pi$ là dừng theo @prop:detailed-balance-stationary.

Các nước đi xuống dẫn từ mọi cặp ghép tới $\emptyset$, và các nước đi lên dẫn từ $\emptyset$ tới mọi cặp ghép, tất cả đều với xác suất dương. Vậy xích là tối giản. Theo bước đầu tiên, nó là lười, nên nó không tuần hoàn.
:::

## Các đường chính tắc

Cho $I, F$ là hai cặp ghép, cặp ghép *đầu* và cặp ghép *cuối*. Trong hiệu đối xứng $I \oplus F$, mỗi đỉnh có nhiều nhất một cạnh của $I$ và nhiều nhất một cạnh của $F$. Vậy mỗi thành phần của đồ thị $(V, I \oplus F)$ là một đường đi hoặc một chu trình mà các cạnh của nó luân phiên giữa $I$ và $F$, và mỗi chu trình có độ dài chẵn, ít nhất là $4$. @fig:canp-symmetric-difference cho thấy một ví dụ.

::: figure fig:canp-symmetric-difference {fig=d15-canp-symmetric-difference width=0.95}
Hai cặp ghép $I$ (nét liền) và $F$ (nét đứt) trên $12$ đỉnh. Hiệu đối xứng của chúng có ba thành phần. Theo thứ tự của các đỉnh nhỏ nhất của chúng, đó là một đường đi bắt đầu bằng một cạnh của $I$, một chu trình độ dài $4$, và một đường đi bắt đầu bằng một cạnh của $F$. Cạnh chung $\{10, 11\}$ thuộc $I \cap F$ và ở nguyên chỗ.
:::

Đường chính tắc $\Gamma_{IF}$ xử lý các thành phần của $I \oplus F$ lần lượt từng thành phần, theo thứ tự của các đỉnh nhỏ nhất của chúng. Nó *tháo* mỗi thành phần $C$ như sau.

1. Nếu $C$ là một đường đi, hãy liệt kê các cạnh $e_1, e_2, \dots, e_r$ của nó từ đầu mút nhỏ hơn. Nếu $e_1 \in I$, trước hết hãy thực hiện nước đi xuống xóa $e_1$. Sau đó, lần lượt với mỗi cạnh $e_j \in F$, hãy thêm $e_j$: bằng một nước đi trượt xóa $e_{j+1}$ nếu $j < r$, và bằng một nước đi lên nếu $j = r$.
2. Nếu $C$ là một chu trình, hãy bắt đầu tại đỉnh nhỏ nhất $v_0$ của nó, và liệt kê các cạnh $e_1, e_2, \dots, e_{2k}$ của nó sao cho $e_1 \in I$. Trước hết hãy xóa $e_1$ bằng một nước đi xuống. Sau đó hãy thực hiện các nước đi trượt thêm $e_{2i}$ và xóa $e_{2i + 1}$ với $i = 1, \dots, k - 1$. Cuối cùng, hãy thêm $e_{2k}$ bằng một nước đi lên.

Chúng ta kiểm tra rằng mỗi bước là một nước đi của xích. Trong khi xử lý $C$, cặp ghép hiện tại $M$ bằng $F$ trên các thành phần đứng trước $C$, bằng $I$ trên các thành phần đứng sau $C$, và chứa $I \cap F$. Một cạnh của $I \cap F$ không gặp cạnh nào của $I \oplus F$, vì các đầu mút của nó không có cạnh nào khác của $I$ hoặc của $F$. Vậy chỉ các cạnh của $C$ là quan trọng. Xét một nước đi trượt thêm $e_j = \{a, b\}$, trong đó $a$ là đầu mút mà $e_j$ chung với $e_{j-1}$. Khi đó đỉnh $a$ tự do: cạnh $e_{j-1}$ của nó đã bị xóa trước đó, hoặc $a$ là đầu mút nhỏ hơn của đường đi và không có cạnh nào của $I$. Đầu mút kia $b$ được $e_{j+1} \in I$ phủ, và cạnh này vẫn còn trong $M$. Vậy việc thêm $e_j$ và xóa $e_{j+1}$ là một nước đi trượt. Nước đi lên cuối cùng thêm $e_r$ hoặc $e_{2k}$ giữa hai đỉnh tự do theo cùng cách đó. Trên một chu trình, nước đi xuống đầu tiên giải phóng $v_0$, và nước đi lên cuối cùng lại phủ nó.

Mỗi bước thêm hoặc xóa một cạnh của $C$ mà chưa bước nào chạm tới trước đó, và cặp ghép hiện tại được xác định bởi tập các cạnh đã được xử lý. Vậy các trạng thái của $\Gamma_{IF}$ đôi một khác nhau, như @def:canp-canonical-path yêu cầu. Một đường đi có $r$ cạnh cần nhiều nhất $\lceil r/2 \rceil + 1 \le r + 1$ bước, và một chu trình có $2k$ cạnh cần $k + 1 \le 2k$ bước. Trong cả hai trường hợp, một thành phần có $j$ đỉnh cần nhiều nhất $j$ bước. Các thành phần rời nhau, nên
$$
\ell \le n .
$$

```go file=examples/D15/matchings/paths.go region=canonical-path
// CanonicalPath returns the transitions of the canonical path from I to F.
// The components of I xor F are taken in the order of their smallest
// vertices, with all the paths first if pathsFirst holds. Each is unwound
// by a down move if its first edge is in I, then slides, then an up move
// if its last edge is in F and no slide has used it. At each transition
// (M, M') the encoding is I xor F xor (M or M'), without the first edge of
// the cycle when the transition is a slide on a cycle.
func (g *Graph) CanonicalPath(i, f uint64, pathsFirst bool) []Step {
    d := i ^ f
    m := i
    var steps []Step
    emit := func(to uint64, cyc bool, first int) {
        eta := d ^ (m | to)
        tau := cyc && Size(m) == Size(to)
        if tau {
            eta &^= 1 << uint(first)
        }
        steps = append(steps, Step{From: m, To: to, Eta: eta, Tau: tau})
        m = to
    }
    for _, c := range g.components(d, pathsFirst) {
        w := g.orient(c, i)
        j := 0
        if i>>uint(w[0])&1 == 1 {
            emit(m&^(1<<uint(w[0])), c.cycle, w[0])
            j = 1
        }
        for ; j < len(w); j += 2 {
            add := m | 1<<uint(w[j])
            if j+1 < len(w) {
                emit(add&^(1<<uint(w[j+1])), c.cycle, w[0])
            } else {
                emit(add, c.cycle, w[0])
            }
        }
    }
    return steps
}
```

Cờ `pathsFirst` dành cho @sec:canp-broder, nơi các thành phần là đường đi đứng trước. Ở đây cờ này có giá trị false.

## Cách mã hóa

Bây giờ chúng ta chặn độ tắc nghẽn. Cố định một bước chuyển $t = (M, M')$. Các cặp $(I, F)$ mà đường của chúng dùng $t$ có thể nhiều, và các trọng số $\pi(I) \pi(F)$ của chúng có thể lớn. Ý tưởng của Jerrum và Sinclair là đặt tên cho mỗi cặp như vậy bằng một cặp ghép $\eta_t(I, F)$, theo một cách sao cho có thể tìm lại cặp đó từ $t$ và tên của nó. Khi đó tổng trên các cặp không quá một tổng trên các cặp ghép, và tổng này không quá $1$ sau khi chúng ta chia cho $Z(\lambda)$.

Chúng ta nói rằng $t$ là một *nước đi trượt trên một chu trình* đối với $(I, F)$ nếu $t$ là một nước đi trượt và thành phần hiện tại của $\Gamma_{IF}$ tại $t$ là một chu trình. Trong trường hợp này chúng ta đặt $\tau = 1$, và $\tau = 0$ trong trường hợp còn lại. Với một chu trình, $e_1$ chỉ cạnh đầu tiên của nó, cạnh của $I$ tại đỉnh nhỏ nhất của nó.

::: lemma lem:canp-encoding (Cách mã hóa) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Finset.card_le_card_of_injOn for the injective encoding"}
Cho $t = (M, M')$ là một bước chuyển của xích Jerrum-Sinclair, và cho $(I, F)$ là một cặp mà đường chính tắc của nó dùng $t$. Đặt
$$
\eta = \eta_t(I, F) = I \oplus F \oplus (M \cup M') , \quad \text{bỏ đi cạnh } e_1 \text{ nếu } \tau = 1 .
$$
Khi đó các điều sau đúng.

1. $\eta$ là một cặp ghép của $G$.
2. $|I| + |F| = |M \cup M'| + |\eta| + \tau$.
3. $\pi(I) \, \pi(F) \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} \, \pi(\eta)$.
4. Cặp $(I, F)$ được xác định bởi $t$ và $\eta$: ánh xạ $(I, F) \mapsto \eta_t(I, F)$ là đơn ánh trên các cặp mà đường của chúng dùng $t$.
:::

::: proof
Mọi trạng thái của $\Gamma_{IF}$ nằm trong $I \cup F$ và chứa $I \cap F$, nên $I \cap F \subseteq M \cup M' \subseteq I \cup F$. Do đó
$$
\eta_0 := I \oplus F \oplus (M \cup M') = \big((I \cup F) - (M \cup M')\big) \cup (I \cap F) ,
$$
và $\eta = \eta_0$ hoặc $\eta = \eta_0 - e_1$.

Phần 1. Trên một thành phần đứng trước thành phần hiện tại $C$, cả $M$ và $M'$ đều trùng với $F$, nên $\eta$ chứa các cạnh của $I$ tại đó. Trên một thành phần đứng sau $C$, $\eta$ chứa các cạnh của $F$. Trên chính $C$, hãy liệt kê các cạnh như trong cách dựng đường. Tại một nước đi xuống ở đầu, $\eta \cap C$ là tập các cạnh của $F$ trong $C$, và tại nước đi lên cuối cùng, nó là tập các cạnh của $I$ trong $C$. Tại một nước đi trượt thêm $e_j$ và xóa $e_{j+1}$ trên một đường đi, $\eta \cap C$ gồm các cạnh $e_i \in I$ với $i < j$ và các cạnh $e_i \in F$ với $i > j + 1$. Không có hai cạnh nào trong số đó có chung một đỉnh, vì hai cạnh $e_j, e_{j+1}$ nằm giữa hai nhóm. Tại nước đi trượt trên một chu trình thêm $e_{2i}$ và xóa $e_{2i+1}$, tập $M \cup M'$ chứa các cạnh $e_2, e_4, \dots, e_{2i}$ và $e_{2i+1}, e_{2i+3}, \dots, e_{2k-1}$. Vậy $\eta_0 \cap C$ gồm các cạnh $e_1, e_3, \dots, e_{2i-1}$ và $e_{2i+2}, e_{2i+4}, \dots, e_{2k}$. Như trên một đường đi, không có hai cạnh nào trong số đó có chung một đỉnh, trừ $e_1$ và $e_{2k}$, hai cạnh gặp nhau tại $v_0$. Đây là lý do chúng ta xóa $e_1$. Vậy trong mọi trường hợp, $\eta \cap C$ là một cặp ghép. Các thành phần và các cạnh của $I \cap F$ không có đỉnh chung, nên $\eta$ là một cặp ghép.

Phần 2. Các tập $M \cup M'$, $(I \cup F) - (M \cup M')$ và $I \cap F$ cho
$$
|I| + |F| = |I \cup F| + |I \cap F| = |M \cup M'| + |\eta_0| ,
$$
và $|\eta_0| = |\eta| + \tau$.

Phần 3. Theo phần 2, $\pi(I) \pi(F) = \lambda^{|M \cup M'| + \tau} \, \pi(\eta) / Z(\lambda)$. Chúng ta so sánh $\lambda^{|M \cup M'| + \tau}$ với $Z(\lambda) \min\{\pi(M), \pi(M')\} = \min\{\lambda^{|M|}, \lambda^{|M'|}\}$. Với một nước đi lên hoặc một nước đi xuống, hai cặp ghép có $k$ và $k + 1$ cạnh, $|M \cup M'| = k + 1$ và $\tau = 0$. Tỉ số là $\lambda^{k+1} / \min\{\lambda^k, \lambda^{k+1}\} = \max\{\lambda, 1\}$. Với một nước đi trượt, cả hai cặp ghép đều có $k$ cạnh và $|M \cup M'| = k + 1$, nên tỉ số là $\lambda^{1 + \tau} \le \bar\lambda^2$.

Phần 4. Chúng ta tìm $(I, F)$ từ $t$ và $\eta$. Cho $X = \eta \oplus (M \cup M')$. Khi đó $\eta \cap (M \cup M') = I \cap F$, và $X = I \oplus F$, hoặc $X = (I \oplus F) - e_1$ nếu $\tau = 1$. Trước hết chúng ta tìm $\tau$ và $e_1$. Nếu $t$ là một nước đi lên hoặc một nước đi xuống thì $\tau = 0$. Nếu $t$ là một nước đi trượt, cho $e$ là cạnh được thêm và $e'$ là cạnh bị xóa. Cả hai nằm trong một thành phần của $X$, và thành phần này là một đường đi: đường đi $C$, hoặc chu trình $C$ bỏ đi $e_1$. Hãy đi theo đường đi này từ $e$ qua $e'$ tới đầu mút $w$ của nó.

- Nếu $C$ là một đường đi, các nước đi trượt chạy từ đầu mút nhỏ hơn của $C$, và $e$ đứng trước $e'$. Vậy $w$ là đầu mút lớn hơn của $C$.
- Nếu $C$ là một chu trình thì $e = e_{2i}$ và $e' = e_{2i+1}$, và chúng ta tới đầu mút $v_0$ của đường đi $e_2, \dots, e_{2k}$. Đây là đỉnh nhỏ nhất của $C$.

Vậy $\tau = 1$ khi và chỉ khi $w$ là đầu mút nhỏ hơn của đường đi, và khi đó $e_1$ là cạnh nối hai đầu mút. Bây giờ chúng ta biết $I \oplus F$ và $I \cap F$. Chúng ta sắp thứ tự các thành phần của $I \oplus F$ theo các đỉnh nhỏ nhất của chúng, và cho $C$ là thành phần chứa các cạnh của $M \oplus M'$. Trên các thành phần đứng trước $C$, các cạnh của $F$ là các cạnh nằm trong $M$. Trên các thành phần đứng sau $C$, các cạnh của $I$ là các cạnh nằm trong $M$. Trên $C$, các cạnh luân phiên giữa $I$ và $F$, và một cạnh đã biết: một cạnh bị xóa thuộc $I$, và một cạnh được thêm thuộc $F$. Vậy $I$ và $F$ được xác định.
:::

Chương trình kiểm tra cả bốn phần với mọi cặp và mọi bước chuyển trên một số đồ thị nhỏ (phép thử `TestJSChain`). Nó giải mã mỗi tên bằng hàm `Decode`, và kiểm tra rằng không có hai cặp nào đi qua một bước chuyển nhận cùng một tên.

::: theorem thm:canp-monomer-dimer (Xích trên các cặp ghép trộn nhanh) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-canonical-paths and lem:canp-encoding"}
Cho $G$ có $n$ đỉnh và $m \ge 1$ cạnh, và cho $\lambda > 0$. Các đường chính tắc ở trên cho xích Jerrum-Sinclair có
$$
\rho \le 2 m \bar\lambda^2 \qquad \text{và} \qquad \ell \le n .
$$
Vậy xích có khe phổ $\gamma \ge 1/(2 n m \bar\lambda^2)$, và với $0 < \varepsilon < \frac12$
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil 2 n m \bar\lambda^2 \Big( \ln \frac{1}{\varepsilon} + m \ln 2 + \frac{n}{2} \, |\ln \lambda| \Big) \Big\rceil .
$$
:::

Kế hoạch của chứng minh ngắn. Phần 3 của @lem:canp-encoding chặn trọng số của mỗi cặp bởi trọng số của tên của nó, và phần 4 nói rằng các cặp khác nhau có các tên khác nhau. Vậy tải trên $t$ không quá $\bar\lambda^2 \min\{\pi(M), \pi(M')\}$ nhân với một tổng của $\pi$ trên các cặp ghép đôi một khác nhau, và tổng này không quá $1$. Sau đó @thm:canp-canonical-paths và @eq:canp-paths-mixing hoàn tất chứng minh.

::: proof
Cố định một bước chuyển $t = (M, M')$. Theo các phần 3 và 4 của @lem:canp-encoding,
$$
\sum_{(I, F) \, : \, t \in \Gamma_{IF}} \pi(I) \pi(F)
    \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} \sum_{(I, F) \, : \, t \in \Gamma_{IF}} \pi\big(\eta_t(I, F)\big)
    \le \bar\lambda^2 \min\{\pi(M), \pi(M')\} ,
$$
vì các tên $\eta_t(I, F)$ là các cặp ghép đôi một khác nhau và $\pi$ là một phân phối xác suất. Chúng ta chia cho $Q(t) = \frac{1}{2m} \min\{\pi(M), \pi(M')\}$ từ @prop:canp-js-reversible, và được $\rho \le 2 m \bar\lambda^2$. Chúng ta đã chứng minh $\ell \le n$ ở trên. Vậy @thm:canp-canonical-paths cho $1/\gamma \le 2 n m \bar\lambda^2$.

Với thời gian trộn, chúng ta cần $\pi_{\min}$. Một cặp ghép có nhiều nhất $n/2$ cạnh, và $G$ có nhiều nhất $2^m$ cặp ghép. Vậy $Z(\lambda) \le 2^m \max\{1, \lambda\}^{n/2}$ và $\lambda^{|M|} \ge \min\{1, \lambda\}^{n/2}$. Thương của chúng cho
$$
\frac{1}{\pi_{\min}} \le 2^m \Big(\frac{\max\{1, \lambda\}}{\min\{1, \lambda\}}\Big)^{n/2} = 2^m e^{(n/2) |\ln \lambda|} .
$$
Theo @prop:canp-js-reversible, xích là lười, tối giản và khả nghịch, nên @eq:canp-paths-mixing áp dụng được và cho cận.
:::

Với $\lambda$ cố định, cận là $O(n m (m + n + \ln(1/\varepsilon)))$ bước, và mỗi bước cần thời gian đa thức theo $n$. Vậy xích cho một bộ lấy mẫu gần đều (@def:cntg-fpaus) cho mô hình monome-đime, và với $\lambda = 1$ cho chính các cặp ghép. Nó là một [[monte-carlo-algorithm|thuật toán Monte Carlo]]: nó luôn dừng sau số bước đã nêu. Phân phối của đầu ra của nó nằm trong một khoảng cách biến phân toàn phần nhỏ của phân phối đích, nhưng nói chung không bằng phân phối đó. Năm 1989, Jerrum và Sinclair chứng minh một cận đa thức qua độ dẫn cho một dạng bể nhiệt của xích [@jerrumsinclair1989, Theorem 4.2], và sách của Jerrum cho chứng minh bằng cách mã hóa [@jerrum2003, Proposition 5.16].

Cận còn xa giá trị thật trên các đồ thị nhỏ. Với $K_{3, 3}$ và $\lambda = 1$, $34$ cặp ghép cho $\rho \approx 10.06$ so với cận $18$, và $\ell = 4$ so với cận $6$. Khe phổ chính xác là $0.1176$, trong khi định lý hứa hẹn $1/108 \approx 0.0093$. Phép thử `TestJSChain` tính các số này, và cùng phép so sánh đó với $\lambda = \frac13$ và $\lambda = \frac52$ và với một số đồ thị nhỏ khác.

::: example ex:canp-c8 (Tháo một chu trình)
Lấy chu trình $C_8$ với các đỉnh $0, \dots, 7$ và các cạnh $01, 12, \dots, 67, 70$. Cho $I = \{01, 23, 45, 67\}$ và $F = \{12, 34, 56, 70\}$. Khi đó $I \oplus F$ là toàn bộ chu trình, $v_0 = 0$, $e_1 = 01$, và đường có $k + 1 = 5$ bước
$$
\text{xuống } 01, \quad +12 - 23, \quad +34 - 45, \quad +56 - 67, \quad \text{lên } 70 .
$$
Tại bước thứ ba, $t = (M, M')$ với $M = \{12, 45, 67\}$ và $M' = \{12, 34, 67\}$. Ở đây $M \cup M' = \{12, 34, 45, 67\}$, nên $\eta_0 = \{01, 23, 56, 70\}$. Các cạnh $01$ và $70$ gặp nhau tại $0$. Đây là một nước đi trượt trên một chu trình, nên $\tau = 1$ và
$$
\eta = \{23, 56, 70\} .
$$
Phần 2 của bổ đề thành $4 + 4 = 4 + 3 + 1$. Để giải mã, $X = \eta \oplus (M \cup M')$ là đường đi $1, 2, \dots, 7, 0$. Từ cạnh được thêm $34$ qua cạnh bị xóa $45$, chúng ta đi tới đầu mút $0$, đầu mút nhỏ hơn. Vậy thành phần đó là một chu trình, và chúng ta thêm lại cạnh $01$. @fig:canp-encoding cho thấy bước này.
:::

::: figure fig:canp-encoding {fig=d15-canp-encoding width=0.95}
Bước thứ ba của đường trong @ex:canp-c8. Từ trái sang phải: cặp ghép $M$ trước nước đi trượt, cặp ghép $M'$ sau nước đi đó, và tên $\eta = \{23, 56, 70\}$ của cặp $(I, F)$. Cạnh $01$ của $I$ bị bỏ ra khỏi tên, vì nó sẽ gặp cạnh $70$ tại đỉnh $0$.
:::

::: check chk:canp-monomer-dimer

1. Trên đường đi với các đỉnh $0, 1, 2$ và các cạnh $01, 12$, hãy liệt kê mọi cặp ghép và mọi nước đi của xích Jerrum-Sinclair với $\lambda = 1$.
2. Trong @ex:canp-c8, hãy tìm $\eta$ tại bước đầu tiên, nước đi xuống của $01$.
:::
