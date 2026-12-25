---
title: Đa thức bậc năm x⁵ − 4x + 2
source: content/A5-galois-theory/09-quintic/03-quin-example.md
source_hash: "34bb2185"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng $f = x^5 - 4x + 2$ có nhóm Galois $S_5$ trên $\mathbb{Q}$. A3 đã cho phần lý thuyết nhóm và lấy hai sự kiện từ lý thuyết trường (@sec:solv-galois). Giờ cả hai đều được chứng minh. Lập luận có bốn bước: tính bất khả quy, các nghiệm thực, phép liên hợp phức, và một bổ đề về các phần tử sinh của $S_p$.

## Tính bất khả quy và các nghiệm thực

Đa thức $f$ là một đa thức Eisenstein tại 2: số nguyên tố 2 chia hết $-4$ và $2$, nó không chia hết hệ số cao nhất 1, và 4 không chia hết 2. Vậy $f$ bất khả quy trên $\mathbb{Q}$ (@thm:irrt-eisenstein). Trong đặc số 0 nó tách được (@thm:sepn-char-zero), nên nó có năm nghiệm phân biệt trong $\mathbb{C}$.

::: proposition prop:quin-real-roots (Ba nghiệm thực)
Đa thức $f = x^5 - 4x + 2$ có đúng ba nghiệm thực, mỗi nghiệm nằm trong một trong các khoảng $(-2, -1)$, $(0, 1)$ và $(1, 2)$.
:::

::: proof
Các giá trị $f(-2) = -22$, $f(-1) = 5$, $f(0) = 2$, $f(1) = -1$ và $f(2) = 26$ đổi dấu trên mỗi khoảng trong ba khoảng đó. Theo định lý giá trị trung gian (@thm:intermediate-value), $f$ có một nghiệm trong mỗi khoảng. Giả sử $f$ có bốn nghiệm thực $a < b < c < d$. Theo định lý Rolle (@thm:rolle), $f'$ sẽ triệt tiêu trong $(a, b)$, trong $(b, c)$ và trong $(c, d)$, tại ba điểm phân biệt. Nhưng $f'(x) = 5x^4 - 4$ chỉ có hai không điểm thực $\pm(4/5)^{1/4}$. Vậy $f$ có đúng ba nghiệm thực.
:::

::: lean prop:quin-real-roots
:::

Hai nghiệm còn lại không thực. Vì $f$ có hệ số thực, $f(\bar z) = \overline{f(z)}$, nên chúng lập thành một cặp liên hợp $z, \bar z$. Về số, các nghiệm xấp xỉ $-1.5185$, $0.5085$, $1.2436$ và $-0.1168 \pm 1.4384\,i$ (@fig:quin-x5-roots).

::: figure fig:quin-x5-roots {fig=a5-quin-x5-roots width=0.95}
Các nghiệm của $x^5 - 4x + 2$. Trái: đồ thị cắt trục ba lần, và các điểm tới hạn $\pm(4/5)^{1/4} \approx \pm 0.9457$ được đánh dấu. Phải: năm nghiệm trong mặt phẳng, đánh số $\alpha_1, \dots, \alpha_5$. Phép liên hợp phức cố định $\alpha_1, \alpha_2, \alpha_3$ và đổi chỗ $\alpha_4$ và $\alpha_5$, tức là chuyển vị $(4\ 5)$.
:::

Đếm các nghiệm thực bằng đạo hàm có hiệu quả khi đạo hàm đơn giản. Dãy Sturm đếm chúng một cách chính xác cho mọi đa thức có hệ số hữu tỉ. Cho $p$ là một đa thức trên $\mathbb{Q}$ không có nghiệm bội. Đặt $p_0 = p$ và $p_1 = p'$, và cho $p_{k+1}$ là số đối của phần dư khi chia $p_{k-1}$ cho $p_k$, cho đến khi phần dư bằng 0. Với $a \in \mathbb{R}$, cho $V(a)$ là số lần đổi dấu trong $p_0(a), p_1(a), \dots$, bỏ qua các số 0. Định lý Sturm [@sturm1835] nói rằng nếu $a < b$ và không số nào là nghiệm, thì $p$ có đúng $V(a) - V(b)$ nghiệm trong $(a, b)$. Cùng với dấu của các hệ số cao nhất, nó đếm mọi nghiệm thực.

::: algorithm alg:quin-sturm (Đếm các nghiệm thực bằng một dãy Sturm)
Đầu vào: $p$ không có nghiệm bội, và $a < b$ không là nghiệm của $p$.

1. $p_0 \gets p$ và $p_1 \gets p'$
2. trong khi phần dư $r$ của phép chia $p_{k-1}$ cho $p_k$ khác 0, đặt $p_{k+1} \gets -r$
3. trả về $V(a) - V(b)$, độ giảm của số lần đổi dấu
:::

```go file=examples/A5/quintic/quintic.go region=sturm
seq := []Poly{p.trim(), p.Derivative()}
for {
    r := rem(seq[len(seq)-2], seq[len(seq)-1])
    if len(r) == 0 {
        break // the last entry is a gcd of p and p'
    }
    for i := range r {
        r[i].Neg(r[i]) // the next entry is minus the remainder
    }
    seq = append(seq, r)
}
```

```go file=examples/A5/quintic/quintic.go region=count
seq := Sturm(p)
return variations(signsAt(seq, a)) - variations(signsAt(seq, b))
```

Với $f = x^5 - 4x + 2$, dãy này ngắn. Phần dư khi chia $f$ cho $5x^4 - 4$ là $-\tfrac{16}{5}x + 2$, nên $p_2 = \tfrac{16}{5}x - 2$. Nghiệm của nó là $x = 5/8$, và $p_1(5/8) = -13259/4096$, nên $p_3 = 13259/4096$. Tại $-\infty$, các dấu là $-, +, -, +$, với ba lần đổi dấu. Tại $+\infty$, chúng là $+, +, +, +$, không có lần nào. Vậy $f$ có $3 - 0 = 3$ nghiệm thực, như @prop:quin-real-roots đã tìm ra.

## Phép liên hợp phức

Cho $L \subseteq \mathbb{C}$ là trường phân rã của $f$ trên $\mathbb{Q}$, sinh bởi năm nghiệm.

::: proposition prop:quin-conjugation (Phép liên hợp phức trong nhóm Galois)
Cho $f \in \mathbb{Q}[x]$ tách được, với trường phân rã $L \subseteq \mathbb{C}$. Khi đó phép liên hợp phức ánh xạ $L$ lên chính nó, và hạn chế $c$ của nó lên $L$ nằm trong $\operatorname{Gal}(L/\mathbb{Q})$. Như một hoán vị của các nghiệm, $c$ cố định các nghiệm thực và đổi chỗ mỗi nghiệm không thực với liên hợp của nó. Nếu $f$ có đúng hai nghiệm không thực, thì $c$ là một chuyển vị.
:::

::: proof
Phép liên hợp $z \mapsto \bar z$ là một tự đẳng cấu của $\mathbb{C}$ cố định $\mathbb{Q}$. Vì $f$ có hệ số hữu tỉ, $f(\bar\alpha) = \overline{f(\alpha)} = 0$ với mọi nghiệm $\alpha$, nên phép liên hợp hoán vị các nghiệm. Trường $L$ được sinh bởi các nghiệm, nên phép liên hợp ánh xạ $L$ vào $L$. Nó là nghịch đảo của chính nó, nên nó ánh xạ $L$ lên $L$, và hạn chế của nó là một tự đẳng cấu của $L$ trên $\mathbb{Q}$. Một nghiệm được cố định đúng khi nó là số thực. Với đúng hai nghiệm không thực, $c$ đổi chỗ chúng và cố định các nghiệm còn lại.
:::

::: lean prop:quin-conjugation
:::

## Một chu trình và một chuyển vị

::: proposition prop:quin-cycle-transposition (Một $p$-chu trình và một chuyển vị sinh ra $S_p$)
Cho $p$ là một số nguyên tố. Một $p$-chu trình và một chuyển vị bất kỳ sinh ra $S_p$.
:::

::: proof
Cho $\sigma$ là một $p$-chu trình và $\tau = (a\ b)$ là một chuyển vị. Các lũy thừa của $\sigma$ tác động bắc cầu lên $\{1, \dots, p\}$, nên $\sigma^k(a) = b$ với một $k$ nào đó thỏa $0 < k < p$. Vì $p$ nguyên tố, $\sigma^k$ có cấp $p$, nên nó lại là một $p$-chu trình. Nó sinh ra cùng nhóm cyclic với $\sigma$, nên $\sigma$ và $\tau$ sinh ra cùng nhóm với $\sigma^k$ và $\tau$. Đánh số lại các điểm sao cho $\sigma^k = (1\ 2\ \dots\ p)$, với $a = 1$ và $b = 2$. Phép liên hợp cho $\sigma^{kj}(1\ 2)\sigma^{-kj} = (1 + j\ \ 2 + j)$ (@eq:alt-relabel). Vậy nhóm chứa mọi chuyển vị kề nhau $(1\ 2), (2\ 3), \dots, (p - 1\ \ p)$, và chúng sinh ra $S_p$ (@prop:alt-transpositions-generate).
:::

::: lean prop:quin-cycle-transposition
:::

Tính nguyên tố là quan trọng. Trong $S_4$, 4-chu trình $(1\ 2\ 3\ 4)$ và chuyển vị $(1\ 3)$ sinh ra nhóm nhị diện cấp 8, nhóm các phép đối xứng của một hình vuông có các đỉnh $1, 2, 3, 4$ (@exr:quin-s4-not-generated). @fig:quin-generate cho thấy chứng minh với $p = 5$.

::: figure fig:quin-generate {fig=a5-quin-generate width=0.95}
Sinh ra $S_5$. Trái: 5-chu trình $\sigma = (1\ 2\ 3\ 4\ 5)$ quay ngũ giác, và $\tau = (1\ 2)$ đổi chỗ hai đỉnh kề nhau. Phải: các liên hợp $\sigma^j\tau\sigma^{-j}$ với $j = 0, 1, 2, 3$ là bốn chuyển vị kề nhau $(1\ 2)$, $(2\ 3)$, $(3\ 4)$ và $(4\ 5)$, và chúng sinh ra $S_5$.
:::

Máy tính tìm cấp của nhóm sinh bởi các hoán vị cho trước bằng thuật toán Schreier-Sims của A3. Gói mã bọc thuật toán đó.

::: algorithm alg:quin-generate (Cấp của một nhóm các hoán vị)
1. phân tích các phần tử sinh từ ký hiệu chu trình
2. dựng một chuỗi ổn định bằng thuật toán Schreier-Sims
3. trả về tích các cỡ quỹ đạo dọc theo chuỗi
:::

```go file=examples/A5/quintic/quintic.go region=generate
ps := make([]perm.Perm, len(gens))
for i, g := range gens {
    ps[i] = perm.MustParse(g, n)
}
return schreiersims.New(n, ps).Order() // the product of the orbit sizes
```

Nó xác nhận rằng $(1\ 2\ 3\ 4\ 5)$ và mỗi chuyển vị trong mười chuyển vị của $S_5$ sinh ra một nhóm cấp 120, và rằng $(1\ 2\ 3\ 4)$ và $(1\ 3)$ sinh ra một nhóm cấp 8.

## Nhóm là $S_5$

::: theorem thm:quin-example (Nhóm Galois của x⁵ − 4x + 2)
Nhóm Galois của $f = x^5 - 4x + 2$ trên $\mathbb{Q}$ là $S_5$, tác động lên năm nghiệm bằng mọi hoán vị. Vậy $f$ không giải được bằng căn thức trên $\mathbb{Q}$.
:::

::: proof
Cho $G = \operatorname{Gal}(L/\mathbb{Q})$, xem như một nhóm các hoán vị của năm nghiệm. Vì $f$ bất khả quy bậc 5, 5 chia hết $\lvert G\rvert$ (@prop:ftgt-transitive). Theo định lý Cauchy (@thm:act-cauchy), $G$ có một phần tử cấp 5. Trong $S_5$, một phần tử cấp 5 là một 5-chu trình, vì các độ dài chu trình của nó có bội chung nhỏ nhất là 5. Theo @prop:quin-real-roots, $f$ có đúng hai nghiệm không thực, nên theo @prop:quin-conjugation, $G$ chứa một chuyển vị. Theo @prop:quin-cycle-transposition, $G = S_5$. Vì $S_5$ không giải được (@thm:solv-sn), $f$ không giải được bằng căn thức theo tiêu chuẩn Galois (@thm:kumm-criterion).
:::

::: lean thm:quin-example
:::

Vậy $[L : \mathbb{Q}] = 120$. Trường $\mathbb{Q}(\alpha_1)$ của một nghiệm có bậc 5, và $L$ lớn hơn nhiều. Mỗi phần tử của $L$ là một đa thức theo các nghiệm, và không có tháp căn nào trên $\mathbb{Q}$ chứa $\alpha_1$. Một mở rộng căn chứa $\alpha_1$ sẽ nằm trong một mở rộng căn Galois (@prop:kumm-radical-galois-closure), mở rộng này chứa mọi nghiệm của $f$ và do đó chứa $L$.

::: pitfall pit:quin-one-real-root (Một nghiệm thực là không đủ)
Lập luận cần đúng hai nghiệm không thực. Đa thức bậc năm $x^5 - x - 1$ có một nghiệm thực và hai cặp liên hợp, nên phép liên hợp là tích của hai chuyển vị. Nhóm của nó vẫn là $S_5$, nhưng chứng minh cần một công cụ khác, phép rút gọn modulo một số nguyên tố (@thm:cgal-dedekind, @exr:quin-x5-x-1).
:::

::: check chk:quin-example
1. Chứng tỏ rằng $x^5 - 6x + 3$ bất khả quy trên $\mathbb{Q}$.
2. Tìm dấu của $x^5 - 6x + 3$ tại $-2, -1, 0, 1, 2$. Nó có bao nhiêu nghiệm thực?
3. Vì sao một phần tử cấp 5 trong $S_5$ là một 5-chu trình?
:::
