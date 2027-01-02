---
title: "Các đồng nhất thức Macdonald"
source: content/A20-kac-moody-algebras/08-macdonald-identities/04-macd-affine.md
source_hash: "41571c7a"
translator: agent
reviewed_by: ""
---

Với một ma trận afin không xoắn, đồng nhất thức mẫu thức trở thành một tích trên các nghiệm của $\dot{\mathfrak{g}}$ và các lũy thừa của $q$. Tổng của nó chạy trên một dàn, và mỗi số hạng là một đặc trưng của $\dot{\mathfrak{g}}$.

## Bối cảnh

Trong mục này, $A$ là một ma trận afin kiểu $X_\ell^{(1)}$, với ký hiệu của @sec:afla-roots và @sec:rirt-affine-weyl. Vậy $\dot{\mathfrak{g}}$ là một đại số Lie đơn hạng $\ell$ với các nghiệm $\dot\Delta$ và nhóm Weyl $\dot W$. Nghiệm cao nhất của nó là $\theta$, dàn nghiệm của nó là $\dot Q$, và vectơ Weyl của nó là $\dot\rho$. Cho $M$ là dàn sinh bởi $\dot W\theta$, như trong @sec:rirt-affine-weyl. Dạng là dạng chuẩn hóa, nên $(\theta \mid \theta) = 2$, và ta viết $|\mu|^2 = (\mu \mid \mu)$. Cho $\dot\Lambda$ là dàn trọng của $\dot{\mathfrak{g}}$, mà A9 viết là $\Lambda$, và $\mathbb{Z}[\dot\Lambda]$ là vành nhóm của nó. Với $\nu \in \dot\Lambda$, đặt
$$ J(\nu) = \sum_{\dot w \in \dot W} \varepsilon(\dot w)\, e^{\dot w\nu} , $$
đây là tổng đan dấu mà A9 viết là $A_\nu$ (@eq:wchf-alternating). Ta giữ chữ $A$ cho ma trận. Thay $\dot w$ bởi $\dot w\dot u^{-1}$ trong tổng, ta được $J(\dot u\nu) = \varepsilon(\dot u) J(\nu)$.

Đặt $q = e^{-\delta}$. Theo @prop:afla-roots, các nghiệm dương là các $\alpha + n\delta$ với $n \ge 1$ và $\alpha \in \dot\Delta$, các $\alpha \in \dot\Delta_+$, và các $n\delta$ với $n \ge 1$, có bội $\ell$. Vậy vế tích của @eq:wkch-denominator là
$$ \prod_{\alpha \in \dot\Delta_+} (1 - e^{-\alpha}) \cdot \prod_{n \ge 1} \Big( (1 - q^n)^\ell \prod_{\alpha \in \dot\Delta} (1 - q^n e^{\alpha}) \Big) , $$ {#eq:macd-affine-product}
trong đó ta đã dùng $-\dot\Delta = \dot\Delta$. Theo phần 4 của @prop:afla-weights, $\rho = \dot\rho + h^\vee\Lambda_0$. Các vectơ Weyl khác là $\rho + c\delta$. Vì $\langle \delta, \alpha_i^\vee \rangle = 0$ với mọi $i$, mọi $w \in W$ giữ cố định $\delta$, nên $w(\rho + c\delta) - (\rho + c\delta) = w\rho - \rho$. Đồng nhất thức không phụ thuộc vào cách chọn $c$.

## Đặc trưng của một trọng bất kỳ

::: lemma lem:macd-chi (Các tổng đan dấu) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $\lambda \in \dot\Lambda$.

1. Nếu $(\lambda + \dot\rho \mid \alpha) = 0$ với một $\alpha \in \dot\Delta$ nào đó, thì $J(\lambda + \dot\rho) = 0$.
2. Trong trường hợp ngược lại, có đúng một $\dot w \in \dot W$ sao cho $\mu = \dot w(\lambda + \dot\rho) - \dot\rho$ là trội, và
$$ J(\lambda + \dot\rho) = \varepsilon(\dot w)\, J(\dot\rho)\, \operatorname{ch} L(\mu) . $$
:::

::: proof
Cho $\nu = \lambda + \dot\rho$. Trong phần 1, $r_\alpha\nu = \nu$, nên $J(\nu) = J(r_\alpha\nu) = -J(\nu)$, và $J(\nu) = 0$ trong $\mathbb{Z}[\dot\Lambda]$. Trong phần 2, $\nu$ không nằm trên tường nào, nên nó nằm trong một buồng. Theo @thm:wgrp-regular, có đúng một $\dot w$ biến buồng này thành buồng cơ bản. Khi đó các số $\langle \dot w\nu, \alpha_i^\vee \rangle$ là các số nguyên $> 0$, nên chúng $\ge 1$, và $\mu = \dot w\nu - \dot\rho$ là trội, vì $\langle \dot\rho, \alpha_i^\vee \rangle = 1$. Ngược lại, nếu $\dot w'\nu - \dot\rho$ là trội thì $\dot w'\nu$ nằm trong buồng cơ bản, nên $\dot w' = \dot w$. Bây giờ $J(\nu) = J(\dot w^{-1}(\mu + \dot\rho)) = \varepsilon(\dot w) J(\mu + \dot\rho)$, và @thm:wchf-character-formula cho $J(\mu + \dot\rho) = J(\dot\rho) \operatorname{ch} L(\mu)$.
:::

::: definition def:macd-chi (Đặc trưng $\dot\chi(\lambda)$) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Với $\lambda \in \dot\Lambda$, đặt $\dot\chi(\lambda) = 0$ trong trường hợp 1 của @lem:macd-chi, và $\dot\chi(\lambda) = \varepsilon(\dot w) \operatorname{ch} L(\mu)$ trong trường hợp 2. Ta viết
$$ \dot\chi(\lambda) = \frac{J(\lambda + \dot\rho)}{J(\dot\rho)} . $$ {#eq:macd-chi}
:::

Ký hiệu này là hợp lý. Theo bổ đề, $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$ trong cả hai trường hợp. Vành $\mathbb{Z}[\dot\Lambda]$ là một miền nguyên và $J(\dot\rho) \ne 0$, nên phương trình này xác định $\dot\chi(\lambda)$. Vậy $\dot\chi(\lambda)$ bằng $0$ hoặc bằng $\pm$ một đặc trưng bất khả quy, và $\dot\chi(\lambda) = \operatorname{ch} L(\lambda)$ với $\lambda$ trội. Nếu $\lambda \in \dot Q$ thì $\dot\chi(\lambda) \in \mathbb{Z}[\dot Q]$. Thật vậy, $r_i\dot\rho = \dot\rho - \alpha_i$ cho $\dot w\dot\rho - \dot\rho \in \dot Q$, nên $\mu = \dot w\lambda + (\dot w\dot\rho - \dot\rho) \in \dot Q$, và mọi trọng của $L(\mu)$ nằm trong $\mu - \dot Q_+$.

Với $\mathfrak{sl}_2$, ta có $\dot\rho = \alpha/2$; đặt $z = e^{\alpha/2}$, ta được $\dot\chi(m\alpha/2) = (z^{m+1} - z^{-m-1})/(z - z^{-1})$. Với $m = -1$, giá trị này là $0$. Với $m = -3$, nó là $-(z + z^{-1})$, tức là $-\operatorname{ch} L(\alpha/2)$. Hàm `Chi` tính $\dot\chi(\lambda)$: nó lập $e^{-\dot\rho} J(\lambda + \dot\rho)$ và chia lần lượt cho từng nhân tử $1 - e^{-\alpha}$.

```go file=examples/A20/macdonald/affine.go region=chi
// Chi returns χ̇(λ) = A_{λ+ρ̇} / A_{ρ̇} for any weight λ, as a Laurent polynomial. It forms e^{-ρ̇} A_{λ+ρ̇} and divides
// it by 1 - e^{-α} for each α > 0, one root at a time. Each quotient is exact, since the factors are prime in Z[P].
func (f *Finite) Chi(lambda Weight) Poly {
    ws := f.weyl()
    var mu Weight
    for i := range f.A {
        mu[i] = lambda[i] + 1
    }
    p := Poly{}
    for k, e := range ws {
        v := f.apply(ws, k, mu)
        for i := range f.A {
            v[i]--
        }
        x := int64(1)
        if e.length%2 == 1 {
            x = -1
        }
        p.addAt(v, x)
    }
    for _, r := range f.Pos {
        p = divide(p, f.weight(r))
    }
    return p
}

```

## Đồng nhất thức

Với $\beta \in M$, đặt
$$ n(\beta) = (\dot\rho \mid \beta) + \frac{h^\vee}{2} |\beta|^2 = \frac{|\dot\rho + h^\vee\beta|^2 - |\dot\rho|^2}{2h^\vee} . $$ {#eq:macd-exponent}
Cho $\mathbb{Z}[\dot Q][\![q]\!]$ là vành các chuỗi lũy thừa theo $q$ với hệ số trong $\mathbb{Z}[\dot Q] = \mathbb{Z}[e^{\pm\alpha_1}, \dots, e^{\pm\alpha_\ell}]$.

::: theorem thm:macd-identity (Đồng nhất thức Macdonald) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ là một đại số Lie đơn hạng $\ell$, với dạng chuẩn hóa và [[dual-coxeter-number|số Coxeter đối ngẫu]] $h^\vee$. Trong $\mathbb{Z}[\dot Q][\![q]\!]$,
$$ \prod_{n \ge 1} \Big( (1 - q^n)^\ell \prod_{\alpha \in \dot\Delta} (1 - q^n e^{\alpha}) \Big) = \sum_{\beta \in M} \dot\chi(h^\vee\beta)\, q^{n(\beta)} . $$ {#eq:macd-identity}
Mỗi $n(\beta)$ là một số nguyên $\ge 0$, và với mỗi $N$ chỉ có hữu hạn $\beta \in M$ có $n(\beta) \le N$.
:::

Các đồng nhất thức @eq:macd-identity, mỗi đồng nhất thức ứng với một $\dot{\mathfrak{g}}$ đơn, là **các đồng nhất thức Macdonald**.

Kế hoạch của chứng minh gồm bốn dòng.

1. Gửi đồng nhất thức mẫu thức của $A$ vào một vành các chuỗi lũy thừa theo $q$.
2. Viết mỗi $w \in W$ thành $t_\beta\dot w$, và tính $e^{w\rho - \rho}$.
3. Gom các số hạng ứng với mỗi $\beta$ thành một tổng đan dấu $J$.
4. Chia cho mẫu thức của $\dot{\mathfrak{g}}$.

::: proof
*Bước 1.* Theo phần 1 của @thm:gcmx-form, $A$ đối xứng hóa được, nên @thm:wkch-denominator áp dụng được. Đặt $x_i = e^{-\alpha_i}$ với $i = 0, \dots, \ell$. Như trong @sec:macd-triple, các phần tử của $\mathcal{E}$ có giá trong $-Q_+$ lập thành vành $\mathbb{Z}[\![x_0, \dots, x_\ell]\!]$, và cả hai vế của @eq:wkch-denominator nằm trong vành đó. Theo phần 2 của @prop:gcmx-highest-root, $\theta = \sum_{i \ge 1} a_i\alpha_i$, và $\alpha_0 = \delta - \theta$. Vậy
$$ x_0^{m_0} x_1^{m_1} \cdots x_\ell^{m_\ell} = q^{m_0}\, e^{m_0\theta - m_1\alpha_1 - \dots - m_\ell\alpha_\ell} . $$
Cho $R = \mathbb{Z}[\![x_1, \dots, x_\ell]\!][(x_1 \cdots x_\ell)^{-1}]$. Nó là một miền nguyên và chứa $\mathbb{Z}[\dot Q]$. Định nghĩa $\sigma : \mathbb{Z}[\![x_0, \dots, x_\ell]\!] \to R[\![q]\!]$ bởi công thức ở trên, theo từng số hạng. Hệ số của $q^N$ trong $\sigma(f)$ là $e^{N\theta}$ nhân với một chuỗi lũy thừa theo $x_1, \dots, x_\ell$, nên nó nằm trong $R$. Ánh xạ $(m_0, m_1, \dots, m_\ell) \mapsto (m_0, m_0a_1 - m_1, \dots, m_0a_\ell - m_\ell)$ là một song ánh tuyến tính của $\mathbb{Z}^{\ell+1}$. Vậy $\sigma$ gửi mỗi hệ số của $f$ đến một hệ số của $\sigma(f)$, và nó giữ nguyên các tổng và các tích. Nó cũng giữ nguyên mọi tổng được xác định theo từng hệ số, chẳng hạn tổng trên $W$.

Với tích, để ý rằng đơn thức $e^{-(\alpha + n\delta)}$ chia hết cho $x_0^n$, và chỉ có hữu hạn nghiệm dương có $n \le N$. Vậy modulo $x_0^{N+1}$, tích vô hạn là tích hữu hạn của các nhân tử này, và $\sigma$ gửi $x_0^{N+1}$ vào $q^{N+1}R[\![q]\!]$. Trong $R[\![q]\!]$, điều tương tự đúng modulo $q^{N+1}$. Vậy $\sigma$ gửi vế tích của @eq:wkch-denominator đến @eq:macd-affine-product.

*Bước 2.* Theo @thm:rirt-affine-weyl, mỗi $w \in W$ bằng $t_\beta\dot w$ với đúng một cặp $(\beta, \dot w) \in M \times \dot W$. Nhóm $T$ sinh bởi các $t_{\dot u\theta} = \dot ur_0r_\theta\dot u^{-1}$ (@lem:rirt-translations), và $\varepsilon(r_0r_\theta) = 1$. Vậy $\varepsilon(t_\beta) = 1$ và $\varepsilon(w) = \varepsilon(\dot w)$. Phần tử $\dot w$ giữ cố định $\Lambda_0$, nên $\dot w\rho = \dot w\dot\rho + h^\vee\Lambda_0$, có mức $h^\vee$. Theo @eq:rirt-translation,
$$ w\rho = \dot w\dot\rho + h^\vee\Lambda_0 + h^\vee\beta - \Big( (\dot w\dot\rho \mid \beta) + \frac{h^\vee}{2}|\beta|^2 \Big)\delta . $$
Vậy $e^{w\rho - \rho} = q^{c}\, e^{\dot w\dot\rho + h^\vee\beta - \dot\rho}$ với $c = (\dot w\dot\rho \mid \beta) + \frac{h^\vee}{2}|\beta|^2$. Vì $\rho - w\rho \in Q_+$ và $\alpha_0 = \delta - \theta$, số $c$ là hệ số của $\alpha_0$ trong $\rho - w\rho$, một số nguyên $\ge 0$.

*Bước 3.* Dàn $M$ ổn định dưới $\dot W$, nên $(\beta, \dot w) \mapsto (\dot w\beta, \dot w)$ là một song ánh của $M \times \dot W$. Thay $\beta$ bởi $\dot w\beta$. Khi đó $(\dot w\dot\rho \mid \dot w\beta) = (\dot\rho \mid \beta)$, $|\dot w\beta| = |\beta|$ và $\dot w\dot\rho + h^\vee\dot w\beta = \dot w(\dot\rho + h^\vee\beta)$. Vậy $c$ trở thành $n(\beta)$, và do đó số này là một số nguyên $\ge 0$, và
$$ \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} = \sum_{\beta \in M} q^{n(\beta)}\, e^{-\dot\rho} J(\dot\rho + h^\vee\beta) . $$
Nếu $n(\beta) \le N$, dạng thứ hai của @eq:macd-exponent chặn $|\dot\rho + h^\vee\beta|$. Dạng xác định dương trên bao tuyến tính thực của $\dot Q$, nên chỉ có hữu hạn $\beta \in M$ thỏa điều kiện đó.

*Bước 4.* Nhân @eq:wchf-identity với $e^{-\dot\rho} = \prod_{\alpha \in \dot\Delta_+} e^{-\alpha/2}$. Ta được $\prod_{\alpha \in \dot\Delta_+}(1 - e^{-\alpha}) = e^{-\dot\rho} J(\dot\rho)$. Theo @eq:macd-chi, $e^{-\dot\rho} J(\dot\rho + h^\vee\beta) = e^{-\dot\rho} J(\dot\rho)\, \dot\chi(h^\vee\beta)$. Vậy cả hai vế của đồng nhất thức trong $R[\![q]\!]$ có nhân tử $e^{-\dot\rho} J(\dot\rho) \ne 0$. Ta giản ước nhân tử đó, vì $R[\![q]\!]$ là một miền nguyên. Hai vế còn lại là hai vế của @eq:macd-identity.
:::

Với $\dot{\mathfrak{g}} = \mathfrak{sl}_2$, ta có $h^\vee = 2$, $M = \mathbb{Z}\alpha$ và $n(k\alpha) = 2k^2 + k$. Với $z = e^{\alpha/2}$, @eq:macd-identity trở thành
$$ \prod_{n \ge 1} (1 - q^n)(1 - q^nz^2)(1 - q^nz^{-2}) = \sum_{k \in \mathbb{Z}} q^{2k^2 + k}\, \frac{z^{4k+1} - z^{-4k-1}}{z - z^{-1}} . $$
Đây là @eq:macd-triple với $u = qz^2$ và $v = z^{-2}$, chia cho nhân tử $1 - v$ của nó. Ở vế phải, các số hạng ứng với $j = 2k$ và $j = -2k - 1$ của @eq:macd-triple cho số hạng ứng với $k$. Hàm `AffineSide` khai triển vế trái của @eq:macd-identity, và hàm `SumSide` cộng các số hạng $\dot\chi(h^\vee\beta)\,q^{n(\beta)}$.

```go file=examples/A20/macdonald/affine.go region=affine
// AffineSide returns Π_{n=1}^{N} (1 - q^n)^ℓ Π_{α ∈ Φ} (1 - q^n e^α), the left side of the Macdonald identity,
// up to q^N, as one Laurent polynomial for each power of q.
func (f *Finite) AffineSide(n int) []Poly {
    s := make([]Poly, n+1)
    for k := range s {
        s[k] = Poly{}
    }
    s[0][Weight{}] = 1
    mulBy := func(e int, mu Weight) { // multiply by 1 - q^e e^μ
        for k := n; k >= e; k-- {
            for w, x := range s[k-e] {
                var v Weight
                for i := range v {
                    v[i] = w[i] + mu[i]
                }
                s[k].addAt(v, -x)
            }
        }
    }
    for m := 1; m <= n; m++ {
        for range f.A {
            mulBy(m, Weight{})
        }
        for _, r := range f.Pos {
            a := f.weight(r)
            var neg Weight
            for i := range a {
                neg[i] = -a[i]
            }
            mulBy(m, a)
            mulBy(m, neg)
        }
    }
    return s
}

// SumSide returns Σ_β q^{n(β)} χ̇(h^∨β) up to q^N, the right side of the Macdonald identity.
func (f *Finite) SumSide(n int) []Poly {
    s := make([]Poly, n+1)
    for k := range s {
        s[k] = Poly{}
    }
    for _, t := range f.Terms(n) {
        b := make([]int, len(t.Beta))
        for i, x := range t.Beta {
            b[i] = int(f.HDual) * x
        }
        for w, x := range f.Chi(f.weight(b)) {
            s[t.N].addAt(w, x)
        }
    }
    return s
}

```

Phép kiểm thử `TestMacdonald` kiểm tra @eq:macd-identity như một đẳng thức giữa các đa thức Laurent tại mỗi lũy thừa của $q$: đến $q^{12}$ với $A_2$, đến $q^8$ với $B_2$, đến $q^6$ với $G_2$ và đến $q^5$ với $A_3$.

## Dàn $M$

::: lemma lem:macd-lattice (Dàn của đồng nhất thức) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}

1. Các nghiệm dài của $\dot\Delta$ lập thành một quỹ đạo $\dot W\theta$.
2. $M$ sinh bởi các phần tử $2\alpha_i/|\alpha_i|^2 = \nu(\alpha_i^\vee)$, $i = 1, \dots, \ell$. Vậy $M = \nu(\dot Q^\vee)$ là ảnh của dàn đối nghiệm.
3. $M \subseteq \dot Q$, và $M = \dot Q$ khi và chỉ khi mọi nghiệm có cùng độ dài.
:::

::: proof
*Phần 1.* Mỗi nghiệm liên hợp dưới $\dot W$ với một nghiệm trội (@thm:wgrp-regular). Cho $\beta$ là một nghiệm trội. Khi đó $\theta - \beta \in \dot Q_+$ theo @prop:dynk-highest, nên $(\theta - \beta \mid \theta + \beta) \ge 0$, vì $\theta + \beta$ là trội. Điều này cho $|\theta| \ge |\beta|$, nên $\theta$ là nghiệm dài. Bây giờ cho $\beta \ne \theta$ là một nghiệm dài và trội. Khi đó $(\beta \mid \theta) = |\beta|^2 + (\beta \mid \theta - \beta) > 0$. Theo @prop:rsys-pairs, hai nghiệm có cùng độ dài với $\beta \ne \pm\theta$ có $\langle \beta, \theta^\vee \rangle \in \{0, \pm 1\}$, nên $(\beta \mid \theta) = \frac12|\theta|^2 = \frac12|\beta|^2$. Khi đó $(\beta \mid \theta - \beta) = -\frac12|\beta|^2 < 0$, trái với tính trội của $\beta$. Vậy $\beta = \theta$.

*Phần 2.* Cho $L$ là dàn sinh bởi các $2\alpha_i/|\alpha_i|^2$. Ta có $r_j(2\alpha_i/|\alpha_i|^2) = 2\alpha_i/|\alpha_i|^2 - \langle \alpha_j, \alpha_i^\vee \rangle\, 2\alpha_j/|\alpha_j|^2$, theo @eq:ivbf-coroot. Vậy $L$ ổn định dưới $\dot W$, và nó chứa $2\alpha/|\alpha|^2$ với mọi nghiệm $\alpha = \dot w\alpha_i$. Một nghiệm dài $\alpha$ có $2\alpha/|\alpha|^2 = \alpha$, nên $M \subseteq L$ theo phần 1. Ngược lại, $\alpha_i \in M$ với mỗi nghiệm đơn dài $\alpha_i$. Cho $\alpha$ là một nghiệm đơn ngắn kề với một nghiệm đơn dài $\gamma$ trong sơ đồ Dynkin. Theo @prop:rsys-pairs, $\langle \alpha, \gamma^\vee \rangle = -1$, nên $(\alpha \mid \gamma) = -1$, và
$$ r_\alpha\gamma - \gamma = -\frac{2(\gamma \mid \alpha)}{|\alpha|^2}\,\alpha = \frac{2\alpha}{|\alpha|^2} \in M . $$
Hai nghiệm đơn ngắn kề nhau $\alpha, \alpha'$ có $r_\alpha r_{\alpha'}\alpha = \alpha'$. Vậy $2\alpha'/|\alpha'|^2 = r_\alpha r_{\alpha'}(2\alpha/|\alpha|^2)$, và $M$ ổn định dưới $\dot W$. Sơ đồ liên thông, nên mỗi nghiệm đơn ngắn đạt được bởi một dãy các bước như vậy, và $L \subseteq M$.

*Phần 3.* Các bình phương độ dài là $2$ và $2/r$ với $r \in \{1, 2, 3\}$, nên $2\alpha_i/|\alpha_i|^2 \in \{\alpha_i, r\alpha_i\} \subset \dot Q$. Nếu mọi nghiệm đều dài thì $M = L = \dot Q$. Nếu $\alpha$ ngắn thì $\alpha \notin M$. Thật vậy, với các nghiệm dài $\gamma, \gamma'$ ta có $|\gamma|^2 = 2$ và $(\gamma \mid \gamma') = \langle \gamma, \gamma'^\vee \rangle \in \mathbb{Z}$, nên mọi phần tử của $M$ có bình phương độ dài chẵn. Nhưng $|\alpha|^2 = 2/r$ với $r \in \{2, 3\}$.
:::

Vậy $M$ là dàn của các đối nghiệm, được $\nu$ chuyển vào $\dot{\mathfrak{h}}^*$. Demazure phát biểu các đồng nhất thức với dàn này [@demazure1977, p. 192]. Với $B_2$, lấy các nghiệm $\pm e_1 \pm e_2$ (dài) và $\pm e_1$, $\pm e_2$ (ngắn). Khi đó $\dot Q = \mathbb{Z}^2$, và $M$ là tập các $(a, b)$ với $a + b$ chẵn, có chỉ số $2$. Với $G_2$ và $\alpha_1$ ngắn, $M = \mathbb{Z}\,3\alpha_1 + \mathbb{Z}\alpha_2$, có chỉ số $3$. Phép kiểm thử `TestLattice` tính chỉ số với mọi kiểu đơn có hạng không quá $8$. Nó tìm được $2$ với $B_\ell$, $2^{\ell - 1}$ với $C_\ell$, $4$ với $F_4$ và $3$ với $G_2$, và $1$ với các kiểu $A$, $D$ và $E$.

::: check chk:macd-affine

1. Với $\mathfrak{sl}_2$, tính $\dot\chi(-2\alpha)$ và $n(-\alpha)$.
2. Vì sao vế trái của @eq:macd-identity không thay đổi dưới $e^\alpha \mapsto e^{\dot w\alpha}$? Điều này nói gì về vế phải?
:::
