---
title: "Nhóm Weyl afin"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/08-rirt-affine-weyl.md
source_hash: "5a1ecbcb"
translator: agent
reviewed_by: ""
---

Với một ma trận afin không xoắn, $W$ là một nhóm Weyl hữu hạn cùng với một dàn các phép tịnh tiến. Trên các trọng có $\langle \lambda, K \rangle = 1$, nó tác động bằng các ánh xạ afin, và có đúng một phần tử đưa một hốc cho trước đến một hốc bất kỳ khác.

Trong mục này, $A$ là một ma trận afin không phân tích được kiểu $X_\ell^{(1)}$, với các ký hiệu của Mục 4.7 và dạng chuẩn hóa. Nhóm Weyl $W$ của nó là **nhóm Weyl afin** kiểu $X_\ell$. Ta có $a_0 = a_0^\vee = 1$, nên $(\theta \mid \theta) = (\alpha_0 \mid \alpha_0) = 2$ theo @prop:ivbf-normalized, và $r_\theta(\lambda) = \lambda - (\lambda \mid \theta)\theta$.

## Tọa độ

Cho $\dot{\mathfrak{h}}^*$ là bao tuyến tính của $\alpha_1, \dots, \alpha_\ell$. Vì $\alpha_0 = \delta - \theta$, các phần tử $\alpha_1, \dots, \alpha_\ell, \delta, \Lambda_0$ lập thành một cơ sở của $\mathfrak{h}^*$, và
$$ \mathfrak{h}^* = \dot{\mathfrak{h}}^* \oplus \mathbb{C}\delta \oplus \mathbb{C}\Lambda_0 . $$
Theo @prop:ivbf-normalized, $\delta$ và $\Lambda_0$ trực giao với $\dot{\mathfrak{h}}^*$, $(\delta \mid \delta) = (\Lambda_0 \mid \Lambda_0) = 0$ và $(\delta \mid \Lambda_0) = 1$. Vì $\nu(K) = \delta$, ta được $\langle \lambda, K \rangle = (\lambda \mid \delta)$, và đó là hệ số của $\Lambda_0$ trong $\lambda$. Dạng này xác định dương trên bao tuyến tính thực của $\alpha_1, \dots, \alpha_\ell$.

Với $\beta \in \dot{\mathfrak{h}}^*$, định nghĩa $t_\beta$ trên $\mathfrak{h}^*$ bởi
$$ t_\beta(\lambda) = \lambda + \langle \lambda, K \rangle\beta - \bigl((\lambda \mid \beta) + \tfrac12(\beta \mid \beta)\langle \lambda, K \rangle\bigr)\delta . $$ {#eq:rirt-translation}

::: lemma lem:rirt-translations (Các quy tắc cho $t_\beta$) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $\beta, \gamma \in \dot{\mathfrak{h}}^*$ và $\dot w \in \dot W$.

1. $t_\beta t_\gamma = t_{\beta + \gamma}$, và $t_0 = 1$.
2. $\dot wt_\beta\dot w^{-1} = t_{\dot w\beta}$.
3. $r_0r_\theta = t_\theta$.
:::

::: proof
Đặt $k = \langle \lambda, K \rangle$. Vì $(\beta \mid \delta) = (\delta \mid \delta) = 0$, phần tử $t_\gamma\lambda$ có cùng $k$, và $(t_\gamma\lambda \mid \beta) = (\lambda \mid \beta) + k(\gamma \mid \beta)$. Vậy
$$ \begin{aligned} t_\beta t_\gamma\lambda &= \lambda + k(\beta + \gamma) - \bigl((\lambda \mid \gamma) + \tfrac12(\gamma \mid \gamma)k + (\lambda \mid \beta) + k(\gamma \mid \beta) + \tfrac12(\beta \mid \beta)k\bigr)\delta \\ &= \lambda + k(\beta + \gamma) - \bigl((\lambda \mid \beta + \gamma) + \tfrac12(\beta + \gamma \mid \beta + \gamma)k\bigr)\delta . \end{aligned} $$
Với phần 2, $\dot w$ cố định $\delta$ và $\Lambda_0$, vì $\langle \Lambda_0, \alpha_i^\vee \rangle = 0$ với $i \ge 1$, và nó giữ nguyên dạng. Vậy nó giữ nguyên $k$, và $\dot wt_\beta\dot w^{-1}\lambda = \lambda + k\dot w\beta - ((\lambda \mid \dot w\beta) + \frac12(\dot w\beta \mid \dot w\beta)k)\delta$. Với phần 3, cho $\mu = r_\theta\lambda = \lambda - (\lambda \mid \theta)\theta$, nên $(\mu \mid \theta) = -(\lambda \mid \theta)$. Vì $(\alpha_0 \mid \alpha_0) = 2$, $r_0\mu = \mu - (\mu \mid \delta - \theta)(\delta - \theta) = \mu - (k + (\lambda \mid \theta))(\delta - \theta)$. Đây là $\lambda + k\theta - ((\lambda \mid \theta) + k)\delta = t_\theta\lambda$.
:::

Chương trình kiểm tra các quy tắc này trên các trọng ngẫu nhiên cho $A_1^{(1)}$, $A_2^{(1)}$ và $C_2^{(1)}$. Nó viết $\beta$ thành một tổng của các $c\,u(\theta)$ và so sánh $t_\beta$ với từ $\prod u(r_0r_\theta)^cu^{-1}$ của $W$.

```go file=examples/A20/roots/roots_test.go region=translations
var word []int
beta := af.FromRoot(make(Root, len(a)))
for k := 0; k < 3; k++ {
    u := randWord(r, l, r.Intn(5))
    c := r.Intn(5) - 2
    ut := af.ApplyWord(u, theta)
    for i := range beta {
        beta[i].Add(beta[i], new(big.Rat).Mul(big.NewRat(int64(c), 1), ut[i]))
    }
    word = append(word, u...)
    for m := 0; m < abs(c); m++ {
        if c > 0 {
            word = append(word, t0...)
        } else {
            word = append(word, inverse(t0)...)
        }
    }
    word = append(word, inverse(u)...)
}
x := randVec(r, len(a)+1)
if !Equal(af.ApplyWord(word, x), af.Translate(beta, x)) {
    t.Errorf("%v: the word does not act as t_beta", a)
}
```

## Định lý

Cho $M$ là dàn sinh bởi $\dot W\theta$, và $T = \{t_\beta : \beta \in M\}$. Chú ý rằng $\theta = \nu(\theta^\vee)$, vì $(\theta \mid \theta) = 2$.

::: theorem thm:rirt-affine-weyl (Nhóm Weyl afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Với một ma trận afin không phân tích được kiểu $X_\ell^{(1)}$, $T$ là một nhóm con chuẩn tắc của $W$, $\beta \mapsto t_\beta$ là một đẳng cấu $M \to T$, và $W = T \rtimes \dot W$.
:::

Kế hoạch chứng minh có bốn ý.

1. $t_\theta = r_0r_\theta$ nằm trong $W$, và các liên hợp $t_{\dot w\theta}$ của nó cũng vậy.
2. Quy tắc hợp thành làm cho $T$ là một nhóm con đẳng cấu với $M$.
3. $\dot W$ chuẩn hóa $T$, và $T\dot W$ chứa mọi $r_i$.
4. $\dot W$ cố định $\Lambda_0$, còn không có $t_\beta \neq 1$ nào cố định nó, nên $T \cap \dot W = 1$.

::: proof
Theo @lem:rirt-translations, $t_\theta \in W$, $t_{\dot w\theta} = \dot wt_\theta\dot w^{-1} \in W$, và $\beta \mapsto t_\beta$ là một đồng cấu từ $M$ vào $W$. Ảnh của nó là $T$. Vì $t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$, hạt nhân là $0$. Theo phần 2 của bổ đề, $\dot W$ chuẩn hóa $T$, nên $T\dot W$ là một nhóm con. Nó chứa $r_1, \dots, r_\ell$ và $r_0 = t_\theta r_\theta$, nên $T\dot W = W$, và $T$ là chuẩn tắc trong $W$. Mỗi $\dot w$ cố định $\Lambda_0$, nên $T \cap \dot W = 1$. Bây giờ @thm:sdp-internal-semidirect cho $W = T \rtimes \dot W$.
:::

| $m$ | $t_{m\alpha_1}\Lambda_0$ | $\langle \cdot, \alpha_0^\vee \rangle$ | $\langle \cdot, \alpha_1^\vee \rangle$ |
| --- | --- | --- | --- |
| $-2$ | $\Lambda_0 - 2\alpha_1 - 4\delta$ | $5$ | $-4$ |
| $-1$ | $\Lambda_0 - \alpha_1 - \delta$ | $3$ | $-2$ |
| $0$ | $\Lambda_0$ | $1$ | $0$ |
| $1$ | $\Lambda_0 + \alpha_1 - \delta$ | $-1$ | $2$ |
| $2$ | $\Lambda_0 + 2\alpha_1 - 4\delta$ | $-3$ | $4$ |

Với $A_1^{(1)}$, $\theta = \alpha_1$ và $M = \mathbb{Z}\alpha_1$, và $t_{m\alpha_1}\Lambda_0 = \Lambda_0 + m\alpha_1 - m^2\delta$. Bảng liệt kê các giá trị đầu tiên; chúng nằm trên parabol của @fig:ivbf-light-cone. Với $A_2$, quỹ đạo $\dot W\theta$ có đủ sáu nghiệm, nên $M = \dot Q$. Với $C_2$, nó có bốn nghiệm dài $\pm\alpha_2$ và $\pm(2\alpha_1 + \alpha_2)$, nên $M$ là tập các $x\alpha_1 + y\alpha_2$ có $x$ chẵn, và dàn này có chỉ số $2$ trong $\dot Q$. Phép kiểm thử `TestLatticeM` kiểm tra cả hai quỹ đạo.

## Mức một

Cho $\mathfrak{h}^*_{\mathbb{R}}$ là bao tuyến tính thực của $\alpha_0, \dots, \alpha_\ell, \Lambda_0$, và $V$ là bao tuyến tính thực của $\alpha_1, \dots, \alpha_\ell$, với dạng xác định dương. Vì $W$ cố định $K$ và $\delta$, nó đưa siêu phẳng $E_1 = \{\lambda : \langle \lambda, K \rangle = 1\}$ vào chính nó và tác động trên $E_1$ modulo $\mathbb{R}\delta$. Ta đồng nhất $E_1$ modulo $\mathbb{R}\delta$ với $V$ bằng $\Lambda_0 + x + c\delta \mapsto x$. Theo @eq:rirt-translation, $t_\beta$ tác động trên $V$ như $x \mapsto x + \beta$. Với $i \ge 1$, $r_i$ tác động như phép phản xạ qua $(x \mid \alpha_i) = 0$, và $r_0 = t_\theta r_\theta$ tác động như $x \mapsto x - ((x \mid \theta) - 1)\theta$, phép phản xạ qua siêu phẳng afin $(x \mid \theta) = 1$.

Vậy $W$ tác động trên $V$ bằng các ánh xạ afin, với các phép tịnh tiến theo các phần tử của $M$ và các phần tuyến tính là $\dot W$. Các trọng có $\langle \lambda, K \rangle = 0$ không cho thấy điều này: ở đó $t_\beta\lambda = \lambda - (\lambda \mid \beta)\delta$, và phần tử này bằng $\lambda$ modulo $\mathbb{R}\delta$. Trên $\langle \lambda, K \rangle = k \neq 0$, các phép tịnh tiến là theo $kM$, và $k = 1$ cho chính $M$.

## Các hốc

Cho $\alpha = \beta + n\delta$ là một nghiệm thực, với $\beta \in \dot\Delta$. Với $\lambda = \Lambda_0 + x + c\delta$, ta có $(\lambda \mid \alpha) = (x \mid \beta) + n$. Theo @prop:rirt-real, $r_\alpha$ tác động trên $V$ như phép phản xạ qua siêu phẳng $H_{\beta, -n} = \{x : (x \mid \beta) = -n\}$. Các siêu phẳng $H_{\beta, k}$ với $\beta \in \dot\Delta$ và $k \in \mathbb{Z}$ là các *tường*. Mỗi tường đến từ đúng một nghiệm thực dương, vì $H_{\beta, k} = H_{-\beta, -k}$ và một trong hai nghiệm $\beta - k\delta$ và $-\beta + k\delta$ dương. Mỗi tập bị chặn chỉ cắt hữu hạn tường.

::: definition def:rirt-alcove (Hốc) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Một **hốc** (alcove) là một thành phần liên thông của phần bù trong $V$ của hợp mọi tường.
:::

Cho $A_0 = \{x \in V : (x \mid \alpha_i) > 0 \text{ với } i \ge 1, (x \mid \theta) < 1\}$. Vì $(\Lambda_0 + x \mid \alpha_0) = 1 - (x \mid \theta)$, bao đóng của $A_0$ tương ứng với $\nu(C) \cap E_1$.

::: proposition prop:rirt-alcoves (Các hốc và nhóm Weyl afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
1. $A_0$ là một hốc.
2. Với mỗi hốc $U$, có đúng một $w \in W$ thỏa $w(A_0) = U$.
3. Số các tường nằm giữa $A_0$ và $w(A_0)$ là $\ell(w)$.
:::

::: proof
*Phần 1.* Cho $x \in A_0$ và $\beta \in \dot\Delta_+$. Khi đó $(x \mid \beta) > 0$, và $(x \mid \beta) \le (x \mid \theta) < 1$ vì $\theta - \beta \in \dot Q_+$. Vậy $A_0$ không cắt tường nào, vì $0 < (x \mid \beta) < 1$. Nó lồi và khác rỗng. Cho $U$ là hốc chứa $A_0$. Nếu $U \neq A_0$, thì $U$ cắt biên của $A_0$, vì $U$ liên thông. Nhưng mỗi điểm biên nằm trên một tường $H_{\alpha_i, 0}$ hoặc $H_{\theta, 1}$. Vậy $U = A_0$.

*Phần 2.* Vì $r_{w\alpha} = wr_\alpha w^{-1}$ (@prop:rirt-real), $w$ đưa tường của $\alpha$ đến tường của $w\alpha$, nên $W$ hoán vị các tường và các hốc. Cho $x \in U$. Theo @cor:rirt-affine-tits, $X$ chứa mọi $h$ có $\langle \delta, h \rangle = 1$, và $\nu$ đưa tập các phần tử này lên $E_1$. Theo @prop:rirt-tits, $\Lambda_0 + x = w\mu$ với $\mu \in \nu(C) \cap E_1$, nên $x = wy$ với $y$ thuộc bao đóng của $A_0$. Vì $x$ không nằm trên tường nào, $y$ cũng vậy, nên $y \in A_0$ và $U = w(A_0)$. Nếu $w(A_0) = A_0$, lấy $y \in A_0$. Phần tử $h = \nu^{-1}(\Lambda_0 + y)$ có $\langle \alpha_i, h \rangle > 0$ với mọi $i$, và $wh \in C$, vì cộng thêm một bội của $\delta$ không làm thay đổi các tích với các $\alpha_i$. Theo @lem:rirt-chamber, $w$ là một tích của các phép phản xạ đơn cố định $h$, nên $w = 1$.

*Phần 3.* Với một nghiệm thực dương $\alpha$, hàm afin $f_\alpha(x) = (\Lambda_0 + x \mid \alpha)$ dương trên $A_0$, và $f_\alpha(wy) = f_{w^{-1}\alpha}(y)$ với $y \in A_0$. Vậy tường của $\alpha$ nằm giữa $A_0$ và $w(A_0)$ khi và chỉ khi $w^{-1}\alpha$ âm. Theo @prop:rirt-length, có $\ell(w^{-1}) = \ell(w)$ nghiệm như vậy.
:::

@fig:rirt-alcoves cho thấy các hốc kiểu $A_2$ gần $A_0$, và @fig:rirt-translation cho thấy $t_\theta$ như hợp thành của hai phép phản xạ qua hai tường song song. Phép kiểm thử `TestA2Lengths` đếm được $1, 3, 6, 9, 12, 15, 18, 21$ phần tử có độ dài từ $0$ đến $7$.

::: figure fig:rirt-alcoves {fig=a20-rirt-alcoves width=0.8}
Các hốc kiểu $A_2$ gần $A_0$ (tô bóng). Các tường của $A_0$ là các gương của $r_1$, $r_2$ và $r_0$. Số trong mỗi hốc $w(A_0)$ là $\ell(w)$, tìm được bằng cách đếm các tường giữa hốc ấy và $A_0$.
:::

::: figure fig:rirt-translation {fig=a20-rirt-translation width=0.8}
Phép tịnh tiến $t_\theta = r_0r_\theta$ kiểu $A_2$ ở mức một: một điểm $x$, ảnh đối xứng $r_\theta x$ của nó qua $H_{\theta, 0}$, và ảnh đối xứng $x + \theta$ của điểm ấy qua $H_{\theta, 1}$.
:::

::: check chk:rirt-affine-weyl
1. Với $A_1^{(1)}$, tính $t_{\alpha_1}(\alpha_1)$ và $t_{\alpha_1}(\delta)$ từ @eq:rirt-translation.
2. Với $A_2^{(1)}$, có bao nhiêu tường dạng $H_{\theta, k}$ nằm giữa $A_0$ và $A_0 + 2\theta$?
:::
