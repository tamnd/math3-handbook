---
title: "Thương tập hợp"
source: content/F11-homotopy-type-theory/07-truncations-and-images/07-trnc-quotients.md
source_hash: "aed0685a"
translator: agent
reviewed_by: ""
---

Trong Lean, các [[quotient-type|kiểu thương]] của @def:sfq-quotient-type là khái niệm nguyên thủy. Nhân của Lean thêm hằng `Quot` với tiên đề `Quot.sound`, và Lean chứng minh `Quotient.exact` bằng tiên đề `propext`. Trong cuốn sách này, ta dựng thương từ hai công cụ đã có: một bộ đối cân bằng của Chương 6 và phép $0$-chặt cụt. Sau đó ta chứng minh rằng các đường giữa hai lớp chính là quan hệ, nếu quan hệ là một quan hệ tương đương.

## Thương và các ánh xạ của nó

::: definition def:trnc-quotient (Thương tập hợp) {lean="none: Lean's Quot is a kernel constant and its types are sets by the proof irrelevant equality of Prop, so the construction by a coequalizer and a truncation has no counterpart there"}
Cho $A : \mathcal{U}_i$ và cho $R : A \to A \to \mathcal{U}_i$ là một họ các mệnh đề. Đặt $E := \sum_{a, b : A} R(a, b)$, với các ánh xạ $\pi_1(a, b, r) := a$ và $\pi_2(a, b, r) := b$ từ $E$ tới $A$. **Thương tập hợp của một kiểu** $A$ theo $R$ (set quotient) là
$$ A / R := \bigl\lVert \mathrm{coeq}(\pi_1, \pi_2) \bigr\rVert_0, $$
một kiểu của $\mathcal{U}_i$. Với $a : A$, đặt $[a] := \lvert \iota(a) \rvert_0$. Với $e \equiv (a, b, r) : E$, đặt $q(e) := \mathrm{ap}_{\lvert \cdot \rvert_0}(\kappa(e))$, một đường $[a] = [b]$.
:::

Ở đây $\iota$ và $\kappa$ là ánh xạ điểm và các đường của @def:hits-coequalizer. Bộ đối cân bằng là một đối tích thớ của các kiểu thuộc $\mathcal{U}_i$, nên nó nằm trong $\mathcal{U}_i$ theo @def:hits-pushout, và phép chặt cụt của nó cũng vậy. Kiểu $A / R$ là một tập hợp nhờ hàm tạo $\tau^0$ của @def:trnc-n. Vậy mỗi kiểu đường $[a] = [b]$ là một mệnh đề.

Phép chặt cụt là cần thiết. Lấy $A := \mathbf{1}$ và $R(\star, \star) := \mathbf{1}$. Bộ đối cân bằng có một điểm $\iota(\star)$ và một vòng $\kappa(\star, \star, \star)$, đúng các hàm tạo của đường tròn trong @def:hits-circle. Thương $A / R$ co rút được: theo phần 1 của mệnh đề tiếp theo, mỗi $x : A / R$ có một đường $[\star] = x$. Cái vòng không còn nữa.

::: proposition prop:trnc-quotient-induction (Các ánh xạ đi ra từ một thương tập hợp) {lean="none: Lean's Quot.ind and Quot.lift do this for its kernel quotient, whose types are sets by the proof irrelevant equality of Prop; the construction here has no counterpart there"}
Cho $A$ và $R$ như trong @def:trnc-quotient.

1. Cho $P : A / R \to \mathcal{U}_j$ là một họ các mệnh đề và $d : \prod_{a : A} P([a])$. Khi đó có $s : \prod_{x : A / R} P(x)$ với $s([a]) \equiv d(a)$. Phần này không dùng tiên đề nào.
2. Cho $Y : \mathcal{U}_j$ là một tập hợp. Khi đó ánh xạ $t \mapsto (t \circ [\cdot], \lambda a.\, \lambda b.\, \lambda r.\, \mathrm{ap}_t(q(a, b, r)))$ là một tương đương
$$ (A / R \to Y) \ \simeq \ \sum_{h : A \to Y} \ \prod_{a, b : A} \bigl( R(a, b) \to h(a) = h(b) \bigr). $$
Phần này dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Phần 1. Mỗi $P(x)$ là một mệnh đề, nên nó là một tập hợp theo @prop:ntyp-cumulative. Quy nạp vào họ $P$, nay xem là một họ các tập hợp (@def:trnc-n), đưa khẳng định về một lát cắt của $P'(z) := P(\lvert z \rvert_0)$ trên bộ đối cân bằng, với giá trị $d(a)$ tại $\iota(a)$. Áp dụng @cor:hits-coequalizer-induction cho $P'$, với $b := d$. Với mỗi $e : E$, hệ quả này cần một đường nằm trên $\kappa(e)$, nghĩa là một đường giữa hai phần tử của một kiểu $P'(\iota(\pi_2(e)))$. Có một đường như thế, vì kiểu này là một mệnh đề. Lát cắt $s$ mà ta được có $s([a]) \equiv d(a)$, vì cả hai quy tắc tính đều là phán đoán.

Phần 2. Ánh xạ $s \mapsto s \circ \lvert \cdot \rvert_0$ là một tương đương $(A / R \to Y) \simeq (\mathrm{coeq}(\pi_1, \pi_2) \to Y)$ theo phần 2 của @prop:trnc-universal, vì $Y$ là một tập hợp. Hợp nó với tương đương của @prop:hits-coequalizer-universal áp dụng sau. Hợp thành đưa $t$ tới $(t \circ [\cdot], \lambda e.\, \mathrm{ap}_{t \circ \lvert \cdot \rvert_0}(\kappa(e)))$. Phần 3 của @prop:pths-ap-laws cho $\mathrm{ap}_{t \circ \lvert \cdot \rvert_0}(\kappa(e)) = \mathrm{ap}_t(q(e))$. Tính ngoại diên của hàm biến các đường này thành một đồng luân giữa hợp thành và ánh xạ $t \mapsto (t \circ [\cdot], \lambda e.\, \mathrm{ap}_t(q(e)))$. Vậy ánh xạ này là một tương đương, theo @lem:eqvt-homotopic-equivalence. Cuối cùng, phần 4 của @cor:uafe-universal-dependent, dùng hai lần, lần thứ hai ở bên trong $\prod_a$ với @cor:uafe-pi-fibrewise, curry hóa $\prod_{e : E}$ thành $\prod_{a, b : A} \prod_{r : R(a, b)}$.
:::

Nói bằng lời: một ánh xạ từ $A / R$ vào một tập hợp là một ánh xạ $h$ trên $A$ tôn trọng $R$. Đây là tính chất phổ dụng của @thm:sfq-lift, với “một tập hợp $Y$” thay cho “một kiểu $\beta$”. Trong Lean, mỗi kiểu là một tập hợp theo nghĩa này, vì đẳng thức của nó không phân biệt chứng minh. Trong bối cảnh đơn trị, hạn chế ở các tập hợp là cần thiết: một ánh xạ vào một kiểu có các vòng không tầm thường có thể thấy nhiều hơn các lớp.

## Tính hữu hiệu

Phần 2 cho một ánh xạ $A / R \to Y$ từ $h$ và một chứng minh rằng $h$ tôn trọng $R$. Ta viết $\bar h$ cho ánh xạ này. Theo tương đương trên, $\bar h \circ [\cdot] = h$, nên có một đường $\bar h([a]) = h(a)$ với mỗi $a$. Đó là một đường chứ không phải một phán đoán, và chứng minh tiếp theo chỉ dùng đường này.

::: theorem thm:trnc-quotient-effective (Các thương là hữu hiệu) {lean="none: Lean's Quotient.exact proves this for its kernel quotient with propext, and univalence, which the proof here needs, is false in Lean"}
Cho $A : \mathcal{U}_i$ và cho $R : A \to A \to \mathcal{U}_i$ là một họ các mệnh đề kèm dữ liệu
$$ \begin{aligned} \rho &: \textstyle\prod_{a} R(a, a), \qquad \sigma : \textstyle\prod_{a, b} R(a, b) \to R(b, a), \\ \theta &: \textstyle\prod_{a, b, c} R(a, b) \to R(b, c) \to R(a, c). \end{aligned} $$
Khi đó với $a, b : A$, có một tương đương $([a] = [b]) \simeq R(a, b)$ mà nghịch đảo của nó đưa $r$ tới $q(a, b, r)$. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

Ta gọi tính chất này là tính hữu hiệu (effectiveness) của thương. Ý tưởng là biến $R$ thành một họ $D$ trên $A / R \times A / R$ có giá trị là các mệnh đề, rồi so sánh $D(x, y)$ với $x = y$ nhờ mã hóa và giải mã, như trong @thm:trnc-paths. Họ $D$ nhận giá trị trong $\mathrm{hProp}_{\mathcal{U}_i}$, và ở đó hai mệnh đề có các ánh xạ theo cả hai chiều thì bằng nhau.

::: proof
Viết $\mathrm{hProp} := \mathrm{hProp}_{\mathcal{U}_i}$, một kiểu của $\mathcal{U}_{i+1}$, như trong @prop:ntyp-prop-extensionality. Với $a, b : A$, cho $u_{a, b} : \mathrm{isProp}(R(a, b))$ là chứng minh đã cho.

Bước 1: $\mathrm{hProp}$ là một tập hợp. Theo @prop:ntyp-prop-extensionality, một kiểu đường $(X, u) = (X', u')$ tương đương với $(X \to X') \times (X' \to X)$. Kiểu này là một mệnh đề theo các phần 3 và 4 của @thm:ntyp-closure, với tính ngoại diên của hàm cho $\mathcal{U}_i$. Vậy các kiểu đường của $\mathrm{hProp}$ là các mệnh đề. Đặt $\mathrm{Rel} := (A / R \to \mathrm{hProp})$. Đó là một tập hợp theo phần 4 của @thm:ntyp-closure, với tính ngoại diên của hàm cho $\mathcal{U}_{i+1}$.

Bước 2: một biến. Cố định $a : A$ và đặt $h_a(b) := (R(a, b), u_{a, b})$. Nếu $s : R(b, b')$ thì giữa $R(a, b)$ và $R(a, b')$ có các ánh xạ theo cả hai chiều, $r \mapsto \theta(r, s)$ và $r' \mapsto \theta(r', \sigma(s))$. Phần 3 của @prop:ntyp-prop-extensionality cho một đường $h_a(b) = h_a(b')$, với tiên đề cho $\mathcal{U}_i$. Phần 2 của @prop:trnc-quotient-induction cho $k(a) := \bar h_a : \mathrm{Rel}$, với các đường $k(a)([b]) = h_a(b)$.

Bước 3: hai biến. Cho $s : R(a, a')$. Ta cần $k(a) = k(a')$ trong $\mathrm{Rel}$. Nhờ tính ngoại diên của hàm, chỉ cần đưa ra $k(a)(y) = k(a')(y)$ với mỗi $y$. Đây là một họ các mệnh đề, vì $\mathrm{hProp}$ là một tập hợp, nên phần 1 của @prop:trnc-quotient-induction đưa khẳng định về $y \equiv [b]$. Ở đó ta dùng các đường của bước 2 và một đường $h_a(b) = h_{a'}(b)$. Đường sau có được từ phần 3 của @prop:ntyp-prop-extensionality, với $r \mapsto \theta(\sigma(s), r)$ từ $R(a, b)$ tới $R(a', b)$ và $r' \mapsto \theta(s, r')$ theo chiều ngược lại. Vậy $k$ tôn trọng $R$. Phần 2 của @prop:trnc-quotient-induction, lần này với tập hợp $\mathrm{Rel}$, cho $\bar k : A / R \to \mathrm{Rel}$ với các đường $\bar k([a]) = k(a)$.

Đặt $D(x, y) := \mathrm{pr}_1(\bar k(x)(y))$, một mệnh đề của $\mathcal{U}_i$. Với $a, b : A$, các đường của các bước 2 và 3 cho một đường $\bar k([a])([b]) = h_a(b)$ trong $\mathrm{hProp}$. Ảnh của nó qua $\mathrm{ap}_{\mathrm{pr}_1}$ là một đường $D([a], [b]) = R(a, b)$, và phép vận chuyển dọc theo đường này là một tương đương $c_{a, b} : D([a], [b]) \simeq R(a, b)$.

Bước 4: mã hóa. Họ $x \mapsto D(x, x)$ là một họ các mệnh đề. Phần 1 của @prop:trnc-quotient-induction cho $\delta : \prod_{x} D(x, x)$ với $\delta([a]) \equiv c_{a, a}^{-1}(\rho(a))$. Với $x, y : A / R$, định nghĩa
$$ \mathrm{encode}_{x, y}(p) := \mathrm{transport}^{D(x, -)}(p, \delta(x)) : D(x, y), \qquad p : x = y. $$

Bước 5: tương đương cần có. Ánh xạ $r \mapsto q(a, b, r)$ đi từ $R(a, b)$ tới $[a] = [b]$, và $p \mapsto c_{a, b}(\mathrm{encode}_{[a], [b]}(p))$ đi theo chiều ngược lại. Cả hai kiểu đều là mệnh đề: $[a] = [b]$ là một kiểu đường của tập hợp $A / R$, và $R(a, b)$ là một mệnh đề theo giả thiết. @lem:ntyp-logical-equivalence biến hai ánh xạ thành một tương đương. Nghịch đảo của nó là ánh xạ $r \mapsto q(a, b, r)$, vì hai ánh xạ bất kỳ $R(a, b) \to ([a] = [b])$ đều bằng nhau, theo tính ngoại diên của hàm.
:::

Quan hệ được dùng ở ba chỗ. Tính phản xạ cho $\delta$, điểm xuất phát của phép mã hóa. Tính đối xứng và tính bắc cầu làm cho $h_a$ và $k$ tôn trọng $R$, nhờ đó mới có $D$. Chứng minh không cần phép chọn nào và không cần luật bài trung. Thiếu dữ liệu trên, kết luận có thể sai. Lấy $A := \mathbf{2}$ và $R(a, b) := \mathbf{0}$. Khi đó $[0] = [0]$ có phần tử $\mathrm{refl}$, nhưng $R(0, 0)$ rỗng. @exr:trnc-generated-relation chỉ ra rằng $A / R$ chỉ phụ thuộc vào quan hệ tương đương do $R$ sinh ra.

## Sáu điểm modulo 3

::: example ex:trnc-quotient-fin (Fin 6 modulo 3)
Cho $m : \mathrm{Fin}(6) \to \mathrm{Fin}(3)$ đưa $k$ tới số dư của $k$ modulo $3$, bằng cách xét từng trường hợp trên sáu phần tử. Đặt $R(a, b) := (m(a) = m(b))$. Đó là một kiểu đường của tập hợp $\mathrm{Fin}(3)$, nên là một mệnh đề. Các dữ liệu $\rho$, $\sigma$ và $\theta$ là $\mathrm{refl}$, phép nghịch đảo và phép nối. @fig:trnc-quotient vẽ ba lớp $\{0, 3\}$, $\{1, 4\}$ và $\{2, 5\}$.

1. Thương là $\mathrm{Fin}(3)$. Ánh xạ $m$ tôn trọng $R$, nhờ ánh xạ đồng nhất của $R(a, b)$. Phần 2 của @prop:trnc-quotient-induction cho $\bar m : \mathrm{Fin}(6) / R \to \mathrm{Fin}(3)$ với $\bar m([a]) = m(a)$. Cho $s(j) := [j]$, trong đó $j : \mathrm{Fin}(3)$ được đọc như một phần tử của $\mathrm{Fin}(6)$. Khi đó $\bar m(s(j)) = m(j) = j$, khi xét từng trường hợp của $j$. Để có $s(\bar m(x)) = x$, dùng phần 1 của @prop:trnc-quotient-induction: tại $x \equiv [a]$, ta cần $[m(a)] = [a]$, và $q$ cho đường này từ $m(m(a)) = m(a)$, có được khi xét từng trường hợp của $a$.
2. Các đường chính là quan hệ. @thm:trnc-quotient-effective cho $([a] = [b]) \simeq (m(a) = m(b))$. Vậy $[0] = [3]$ có một phần tử, và $[0] = [1]$ rỗng.
:::

::: figure fig:trnc-quotient {fig=f11-trnc-quotient width=0.85}
Sáu điểm của $\mathrm{Fin}(6)$, với một đoạn nối $a$ và $b$ khi $R(a, b)$ có một phần tử và $a \ne b$. Ba lớp $\{0, 3\}$, $\{1, 4\}$ và $\{2, 5\}$ trở thành ba điểm $[0]$, $[1]$, $[2]$ của $\mathrm{Fin}(6) / R \simeq \mathrm{Fin}(3)$.
:::

Hàm Go `Quotient` trong `examples/F11/truncation` tính các lớp của một quan hệ trên một tập hợp hữu hạn. Với quan hệ này, nó trả về ba lớp của hình vẽ. Một phép tính như thế kiểm tra sự phân hoạch của một tập hợp hữu hạn. Nó không kiểm tra lý thuyết kiểu: tính chất phổ dụng và các đường của $A / R$ có được từ các chứng minh ở trên.

```go file=examples/F11/truncation/truncation.go region=quotient
// Quotient returns the classes of the equivalence relation that r generates
// on the points 0 to n-1. Each class is sorted, and the classes are sorted
// by their least element.
func Quotient(n int, r func(a, b int) bool) [][]int {
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    find := func(a int) int {
        for parent[a] != a {
            a = parent[a]
        }
        return a
    }
    for a := range n {
        for b := range n {
            if !r(a, b) {
                continue
            }
            pa, pb := find(a), find(b)
            if pa < pb {
                parent[pb] = pa
            } else if pb < pa {
                parent[pa] = pb
            }
        }
    }
    index := map[int]int{}
    var classes [][]int
    for a := range n {
        root := find(a)
        k, ok := index[root]
        if !ok {
            k = len(classes)
            index[root] = k
            classes = append(classes, nil)
        }
        classes[k] = append(classes[k], a)
    }
    return classes
}
```

Các số nguyên là ví dụ thứ hai. Chúng là thương của $\mathbb{N} \times \mathbb{N}$ theo $R((a, b), (c, d)) := (a + d = c + b)$, và @exr:trnc-integers so sánh thương này với các số nguyên của @def:mltt-integers.

::: check chk:trnc-quotients

1. Cho $A := \mathbf{2}$ và $R(a, b) := \mathbf{1}$ với mọi $a$ và $b$. $A / R$ là gì, sai khác một tương đương?
2. Chứng minh của @thm:trnc-quotient-effective dùng tính bắc cầu ở đâu?
3. Vì sao kiểu $[a] = [b]$ là một mệnh đề với mọi $R$?
:::
