---
title: "Phủ phổ dụng"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/03-hfib-universal.md
source_hash: "c209e3c2"
translator: agent
reviewed_by: ""
---

Phủ của đường tròn trong Chương 8 có thớ $\mathbb{Z}$ và có không gian toàn phần co rút được. Nó là phủ lớn nhất của $S^1$ theo nghĩa sau: có một ánh xạ từ nó tới mỗi phủ có một điểm được chọn trên $\mathrm{base}$. Với một kiểu có điểm gốc $(A, a_0)$, họ các lớp đường $a \mapsto \lVert a_0 = a \rVert_0$ đóng cùng vai trò đó. Trên $a_0$, thớ của nó là nhóm $\pi_1(A, a_0)$.

::: proposition prop:hfib-universal (Phủ phổ dụng) {lean="none: Mathlib has no universal cover, and univalence is false in Lean, so this family has no counterpart there"}
Cho $A : \mathcal{U}_i$ và $a_0 : A$, và đặt $U(a) := \lVert a_0 = a \rVert_0$, một phủ của $A$.

1. Không gian toàn phần $\sum_{a : A} U(a)$ là $1$-liên thông.
2. Cho $P$ là một phủ của $A$ và $x_0 : P(a_0)$. Kiểu của các ánh xạ giữa hai phủ $h : \prod_{a : A} (U(a) \to P(a))$ kèm một đường $h_{a_0}(\lvert \mathrm{refl} \rvert_0) = x_0$ là co rút được. Tâm của nó là $h_a(\lvert p \rvert_0) := \mathrm{transport}^P(p, x_0)$.
3. Nếu $A$ là $0$-liên thông thì $\Phi(U)$ là nhóm $G := \pi_1(A, a_0)$ với tác động $g \cdot k := k g^{-1}$.

Phần 1 dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$. Các phần 2 và 3 dùng tính ngoại diên của hàm.
:::

::: proof
Với $r : a = b$ và $p : a_0 = a$, có một đường $\mathrm{transport}^U(r, \lvert p \rvert_0) = \lvert p \bullet r \rvert_0$, theo quy nạp đường có gốc theo $r$, như trong @eq:hfib-transport-quotient. Ta gọi đường này là $(\ast)$.

Phần 1. Viết $T := \sum_a U(a)$ và $t_0 := (a_0, \lvert \mathrm{refl} \rvert_0)$. Theo @prop:trnc-point-connected với $n = 1$, chỉ cần chỉ ra rằng $\hat t_0 : \mathbf{1} \to T$ là $0$-liên thông. Thớ của $\hat t_0$ trên $(a, s)$ tương đương với kiểu đường $t_0 = (a, s)$, theo @lem:hits-contract-base. Theo @thm:pths-sigma-paths và $(\ast)$,
$$ \bigl(t_0 = (a, s)\bigr) \ \simeq \ \sum_{p : a_0 = a} \bigl(\lvert p \rvert_0 = s\bigr) . $$
Ta chỉ ra rằng kiểu này là $0$-liên thông. Đó là một mệnh đề theo phần 5 của @thm:ntyp-closure, nên nhờ quy nạp trên phép chặt cụt ta có thể lấy $s \equiv \lvert q \rvert_0$. Khi đó @thm:trnc-paths với $n = -1$ biến kiểu này thành $D := \sum_{p} \lVert p = q \rVert_{-1}$. Kiểu này có điểm $d_0 := (q, \lvert \mathrm{refl} \rvert_{-1})$. Mỗi $(p, w) : D$ bằng $d_0$ theo nghĩa tồn tại thuần túy: tồn tại thuần túy một đường $p = q$, và khi đó $(p, w) = d_0$ theo @prop:ntyp-subtype-paths. Bây giờ $\lVert D \rVert_0$ có tâm $\lvert d_0 \rvert_0$. Với mỗi $z : \lVert D \rVert_0$, kiểu $z = \lvert d_0 \rvert_0$ là một mệnh đề, nên quy nạp trên phép chặt cụt đưa khẳng định về $z \equiv \lvert d \rvert_0$, và ở đó @thm:trnc-paths với $n = -1$ cho $\lvert d \rvert_0 = \lvert d_0 \rvert_0$ từ $\lVert d = d_0 \rVert_{-1}$.

Phần 2. Mỗi $P(a)$ là một tập hợp, nên phần 2 của @prop:trnc-universal và tính ngoại diên của hàm cho một tương đương từ $\prod_a (U(a) \to P(a))$ tới $\prod_a ((a_0 = a) \to P(a))$, là phép hợp thành với $\lvert \cdot \rvert_0$ áp dụng trước. Phép lấy giá trị $k \mapsto k_{a_0}(\mathrm{refl})$ là một tương đương từ $\prod_a ((a_0 = a) \to P(a))$ tới $P(a_0)$. Nghịch đảo của nó đưa $x$ tới $\lambda a.\, \lambda p.\, \mathrm{transport}^P(p, x)$. Một hợp thành là ánh xạ đồng nhất theo một phán đoán, và hợp thành kia đồng luân với ánh xạ đồng nhất theo tính ngoại diên của hàm và quy nạp đường có gốc theo $p$. Vậy hợp thành $\mathrm{ev} : h \mapsto h_{a_0}(\lvert \mathrm{refl} \rvert_0)$ là một tương đương. Kiểu của phần 2 là $\mathrm{fib}_{\mathrm{ev}}(x_0)$, co rút được theo @thm:eqvt-contractible-fibres. Nghịch đảo của $\mathrm{ev}$ cho tâm của nó.

Phần 3. Với $g \equiv \lvert p \rvert_0$ và $k \equiv \lvert q \rvert_0$, $(\ast)$ cho $g \cdot k \equiv \mathrm{transport}^U(p^{-1}, \lvert q \rvert_0) = \lvert q \bullet p^{-1} \rvert_0 = k g^{-1}$. Quy nạp trên phép chặt cụt cho điều này với mọi $g$ và $k$.
:::

Trong tôpô, @thm:covr-universal của G5 dựng một không gian phủ đơn liên cho mỗi không gian liên thông, liên thông đường địa phương và nửa địa phương đơn liên. Ở đây ta không cần điều kiện nào như thế. Theo phần 1, không gian toàn phần là đơn liên theo nghĩa của lý thuyết kiểu: nó là $1$-liên thông, nên nó là $0$-liên thông (@lem:trnc-connected-lower) và $\pi_1$ của nó tầm thường (@prop:scir-vanishing). Phần 3 là tác động của @pit:act-right-multiplication của A3. Tác động này bắc cầu và tự do, nên phủ phổ dụng tương ứng với nhóm tác động lên chính nó. Theo phần 2, với mỗi phủ có một điểm $x_0$ được chọn trên $a_0$, có đúng một ánh xạ từ phủ phổ dụng đưa $\lvert \mathrm{refl} \rvert_0$ tới $x_0$.

## Các phủ hữu hạn

Một phủ $P$ của $A$ là một phủ $n$ lá nếu tồn tại thuần túy một tương đương $P(a_0) \simeq \mathrm{Fin}(n)$. Ta đếm các phủ này cho đường tròn và cho hình số tám, với $n = 3$, và coi hai phủ là một nếu chúng bằng nhau theo nghĩa tồn tại thuần túy. Với đường tròn, ta không dùng @thm:hfib-coverings. @exr:hfib-circle-route hỏi về con đường thứ hai.

::: example ex:hfib-circle-three (Các phủ ba lá của đường tròn)
Theo phần 2 của @thm:hits-circle-universal với kiểu $\mathcal{U}_0^{\leq 0}$ của $\mathcal{U}_1$, một phủ của $S^1$ cũng chính là một tập hợp $X$ với một vòng $X = X$ trong $\mathcal{U}_0^{\leq 0}$. Theo @thm:ntyp-type-of-types, vòng này là một tương đương $e : X \simeq X$. Cặp này là một phần tử của kiểu $\mathrm{Act}(\mathbf{1})$ của @lem:hfib-action-paths, với $m(\star) := e$ và luật $L(X, m) := \mathrm{biinv}(m(\star))$. Vậy một đường $(X, e) = (Y, e')$ là một tương đương $f : X \simeq Y$ với $f \circ e \sim e' \circ f$.

Mỗi cặp $(X, e)$ với $f : X \simeq \mathrm{Fin}(3)$ bằng $(\mathrm{Fin}(3), f \circ e \circ f^{-1})$, theo bổ đề. Với một phủ ba lá, một $f$ như thế tồn tại thuần túy, nên phủ đó bằng $(\mathrm{Fin}(3), \sigma)$ theo nghĩa tồn tại thuần túy, với một hoán vị $\sigma$. Hai cặp $(\mathrm{Fin}(3), \sigma)$ và $(\mathrm{Fin}(3), \sigma')$ bằng nhau theo nghĩa tồn tại thuần túy khi và chỉ khi tồn tại thuần túy một hoán vị $f$ với $f \sigma = \sigma' f$, tức là khi $\sigma$ và $\sigma'$ liên hợp với nhau (@def:act-conjugacy-class). Vậy các lớp của những phủ ba lá tương ứng với các lớp liên hợp của $S_3$. Có ba lớp: lớp của hoán vị đồng nhất, lớp của $(0\ 1)$ và lớp của $(0\ 1\ 2)$, với $1$, $3$ và $2$ phần tử.

@fig:hfib-coverings vẽ một không gian toàn phần từ mỗi lớp. Với hoán vị đồng nhất, đó là ba đường tròn. Với $(0\ 1)$, đó là một đường tròn quay hai lần và một đường tròn quay một lần. Với $(0\ 1\ 2)$, đó là một đường tròn quay ba lần, và chỉ không gian toàn phần này là $0$-liên thông. Đoạn mã `classes` của gói dưới đây chia các bộ hoán vị thành các lớp dưới phép liên hợp; bài kiểm thử áp dụng nó cho sáu hoán vị. Chương trình đếm trên một mô hình hữu hạn và không chứng minh định lý nào của lý thuyết kiểu.
:::

::: figure fig:hfib-coverings {fig=f11-hfib-coverings width=0.95}
Các phủ ba lá của đường tròn gồm ba lớp. Mỗi khung vẽ không gian toàn phần ở phía trên đường tròn, với ba điểm của thớ trên $\mathrm{base}$ được đánh dấu. Phép vận chuyển dọc theo $\mathrm{loop}$ đưa mỗi điểm được đánh dấu tới điểm tiếp theo dọc theo các mũi tên: theo hoán vị đồng nhất, theo chuyển vị $(0\ 1)$, và theo chu trình $(0\ 1\ 2)$.
:::

```go file=examples/F11/coverings/coverings.go region=classes
// Orbits returns the number of orbits of the tuples ts under the conjugation of all entries by one permutation of
// the group conj. With conj the full symmetric group these are the classes of coverings without a chosen sheet;
// with the permutations that fix 0 they are the classes of coverings with the sheet 0 chosen.
func Orbits(ts [][]Perm, conj []Perm) int {
    seen := map[string]bool{}
    orbits := 0
    for _, t := range ts {
        if seen[key(t)] {
            continue
        }
        orbits++
        for _, c := range conj {
            u := make([]Perm, len(t))
            for i, p := range t {
                u[i] = Conj(c, p)
            }
            seen[key(u)] = true
        }
    }
    return orbits
}
```

::: example ex:hfib-figure-eight-three (Các phủ ba lá của hình số tám)
Cho $W_{\mathbf{2}}$ là hình số tám của @thm:scir-bouquet, với các vòng $\ell_{0}$ và $\ell_{1}$. Theo @prop:hits-coequalizer-universal và @thm:ntyp-type-of-types, một phủ của $W_{\mathbf{2}}$ là một tập hợp $X$ với hai tương đương $X \simeq X$, mỗi vòng cho một tương đương. Như trong @ex:hfib-circle-three, với $G := \mathbf{2}$ trong @lem:hfib-action-paths, các lớp của những phủ ba lá tương ứng với các cặp $(\sigma, \tau)$ gồm hai hoán vị của $\mathrm{Fin}(3)$, sai khác phép liên hợp cả hai bởi cùng một hoán vị.

Có $36$ cặp. Chương trình tìm được $11$ lớp. Một không gian toàn phần là $0$-liên thông khi và chỉ khi $\sigma$ và $\tau$ sinh ra một nhóm bắc cầu, theo @ex:hfib-transitive dưới đây. Điều này đúng với $26$ cặp, thuộc $7$ lớp. Đó là bảy không gian phủ ba lá liên thông của hình số tám trong @ex:covr-figure-eight-covers của G5. @fig:hfib-figure-eight vẽ không gian toàn phần cho $\sigma = (0\ 1)$ và $\tau = (1\ 2)$. @exr:hfib-count yêu cầu bạn tìm các số này bằng tay.
:::

::: figure fig:hfib-figure-eight {fig=f11-hfib-figure-eight width=0.85}
Một phủ ba lá của hình số tám. Ở phía dưới là hình số tám với các vòng $\ell_0$ và $\ell_1$. Ở phía trên là ba điểm của thớ trên $\mathrm{pt}$. Phép vận chuyển dọc theo $\ell_0$ tác động bởi $\sigma = (0\ 1)$ và dọc theo $\ell_1$ bởi $\tau = (1\ 2)$. Mỗi cạnh của không gian toàn phần nằm trên vòng có cùng màu với nó, và không gian toàn phần là $0$-liên thông.
:::

::: check chk:hfib-universal

1. Thớ của phủ phổ dụng của $S^1$ trên $\mathrm{base}$ là gì?
2. Vì sao phần 3 của @prop:hfib-universal dùng $k g^{-1}$ mà không dùng $k g$?
3. Có bao nhiêu phủ ba lá của $S^1$ có không gian toàn phần $0$-liên thông, nếu coi các phủ bằng nhau theo nghĩa tồn tại thuần túy là một?
:::
