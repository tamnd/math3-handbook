---
title: "sl_2 của một nghiệm"
source: content/A9-lie-algebras/06-root-space-decomposition/06-rtsp-sl2.md
source_hash: "84fbbccc"
translator: agent
reviewed_by: ""
---

Trong $\mathfrak{sl}_3$ các ma trận $E_{12}$, $E_{21}$ và $E_{11} - E_{22}$ sinh ra một bản sao của $\mathfrak{sl}_2$. Nó thuộc về cặp nghiệm $\pm(\varepsilon_1 - \varepsilon_2)$. Mục này tìm một bản sao như vậy cho mọi nghiệm của $L$, rồi nghiên cứu $L$ như một môđun của bản sao đó.

## Một nghiệm và nghiệm đối của nó

Nhắc lại từ @cor:rtsp-form-on-h phần tử $t_\lambda \in H$ với $\kappa(t_\lambda, h) = \lambda(h)$ với mọi $h \in H$.

::: lemma lem:rtsp-root-facts (Các sự kiện đầu tiên về nghiệm)
Cho $\Phi$ là tập các nghiệm của $L$ đối với $H$.

1. $\Phi$ sinh ra $H^*$.
2. Nếu $\alpha \in \Phi$, thì $-\alpha \in \Phi$.
3. Nếu $\alpha \in \Phi$, $x \in L_\alpha$ và $y \in L_{-\alpha}$, thì $[x, y] = \kappa(x, y)t_\alpha$. Vậy $[L_\alpha, L_{-\alpha}] = \mathbb{C}t_\alpha$.
4. Nếu $\alpha \in \Phi$, thì $\alpha(t_\alpha) = \kappa(t_\alpha, t_\alpha) \neq 0$.
:::

::: proof
1. Nếu $\Phi$ không sinh ra $H^*$, thì có $h \neq 0$ trong $H$ với $\alpha(h) = 0$ với mọi $\alpha \in \Phi$. Khi đó $h$ giao hoán với $H$ và với mọi $L_\alpha$, nên $h$ nằm trong tâm của $L$. Tâm của một đại số nửa đơn là $0$ (@prop:nsol-no-abelian), một mâu thuẫn.

2. Theo @prop:rtsp-orthogonality, $\dim L_{-\alpha} = \dim L_\alpha \neq 0$.

3. Theo @prop:rtsp-decomposition, $[x, y] \in H$. Cho $h \in H$. Dạng này bất biến, nên
$$ \kappa(h, [x, y]) = \kappa([h, x], y) = \alpha(h)\kappa(x, y) = \kappa(h, t_\alpha)\kappa(x, y) = \kappa(h, \kappa(x, y)t_\alpha) . $$
Hạn chế của $\kappa$ lên $H$ không suy biến, nên $[x, y] = \kappa(x, y)t_\alpha$. Điều này chỉ ra rằng $[L_\alpha, L_{-\alpha}] \subseteq \mathbb{C}t_\alpha$. Với $x \neq 0$ trong $L_\alpha$ có $y \in L_{-\alpha}$ với $\kappa(x, y) \neq 0$ (@prop:rtsp-orthogonality). Vậy hai không gian bằng nhau.

4. Đẳng thức là định nghĩa của $t_\alpha$ với $h = t_\alpha$. Giả sử $\alpha(t_\alpha) = 0$. Chọn $x \in L_\alpha$ và $y \in L_{-\alpha}$ với $\kappa(x, y) = 1$. Khi đó $[x, y] = t_\alpha$, $[t_\alpha, x] = \alpha(t_\alpha)x = 0$ và $[t_\alpha, y] = -\alpha(t_\alpha)y = 0$. Vậy $K = \mathbb{C}x + \mathbb{C}y + \mathbb{C}t_\alpha$ là một đại số con với $[K, K] = \mathbb{C}t_\alpha$ và $[K, [K, K]] = 0$. Nó giải được, và $\operatorname{ad}_L K$ cũng vậy. Theo @cor:nsol-triangular, $L$ có một cơ sở mà trong đó mọi $\operatorname{ad} z$ với $z \in K$ là tam giác trên. Khi đó $\operatorname{ad} t_\alpha = [\operatorname{ad} x, \operatorname{ad} y]$ là tam giác trên với đường chéo $0$, nên nó lũy linh. Nhưng $t_\alpha \in H$, nên $\operatorname{ad} t_\alpha$ cũng chéo hóa được. Vậy $\operatorname{ad} t_\alpha = 0$, và $t_\alpha$ nằm trong tâm, mà tâm là $0$. Điều này mâu thuẫn với $\alpha \neq 0$.
:::

::: lean lem:rtsp-root-facts
:::

Vậy với một nghiệm $\alpha$ ta có thể chia cho $\alpha(t_\alpha)$.

::: definition def:rtsp-coroot (Đối nghiệm)
Cho $\alpha \in \Phi$. **Đối nghiệm** của $\alpha$ là phần tử
$$ h_\alpha = \frac{2}{\kappa(t_\alpha, t_\alpha)}\,t_\alpha \in H . $$ {#eq:rtsp-coroot}
:::

::: lean def:rtsp-coroot
:::

Thừa số này làm cho $\alpha(h_\alpha) = 2$, như với $h$ và $e$ trong $\mathfrak{sl}_2$. Vì $t_{-\alpha} = -t_\alpha$, ta có $h_{-\alpha} = -h_\alpha$. Đối nghiệm là phần tử duy nhất của đường thẳng $[L_\alpha, L_{-\alpha}]$ mà tại đó $\alpha$ có giá trị $2$. Điều này cho một cách tính nó không cần dạng Killing.

::: theorem thm:rtsp-sl2-of-root (Bản sao của $\mathfrak{sl}_2$ của một nghiệm)
Cho $\alpha \in \Phi$, và cho $e_\alpha \in L_\alpha$ khác không. Khi đó có $f_\alpha \in L_{-\alpha}$ với
$$ [h_\alpha, e_\alpha] = 2e_\alpha, \qquad [h_\alpha, f_\alpha] = -2f_\alpha, \qquad [e_\alpha, f_\alpha] = h_\alpha . $$ {#eq:rtsp-triple}
Vậy $S_\alpha = \mathbb{C}e_\alpha \oplus \mathbb{C}h_\alpha \oplus \mathbb{C}f_\alpha$ là một đại số con của $L$ đẳng cấu với $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
Theo @prop:rtsp-orthogonality có $y \in L_{-\alpha}$ với $\kappa(e_\alpha, y) \neq 0$. Nhân $y$ với một số để được $f_\alpha$ có $\kappa(e_\alpha, f_\alpha) = 2/\kappa(t_\alpha, t_\alpha)$. Theo phần 3 của @lem:rtsp-root-facts, $[e_\alpha, f_\alpha] = \kappa(e_\alpha, f_\alpha)t_\alpha = h_\alpha$. Hai phương trình còn lại đúng vì $\alpha(h_\alpha) = 2$, và $e_\alpha$ và $f_\alpha$ là các vectơ nghiệm của $\alpha$ và $-\alpha$. Ba phần tử này khác $0$ và nằm trong ba hạng tử khác nhau của @eq:rtsp-decomposition, nên chúng độc lập tuyến tính. Các phương trình là các phương trình của $e, h, f$ trong $\mathfrak{sl}_2$.
:::

::: lean thm:rtsp-sl2-of-root
:::

Vậy mỗi nghiệm cho một [[sl2-triple|bộ ba $\mathfrak{sl}_2$]] trong $L$. Trong $\mathfrak{sl}_n$ nghiệm $\alpha = \varepsilon_i - \varepsilon_j$ có bộ ba
$$ e_\alpha = E_{ij}, \qquad f_\alpha = E_{ji}, \qquad h_\alpha = E_{ii} - E_{jj} . $$ {#eq:rtsp-sln-triple}
@fig:rtsp-sl2-of-root cho thấy ba bản sao trong $\mathfrak{sl}_3$.

::: figure fig:rtsp-sl2-of-root {fig=a9-rtsp-sl2-of-root width=0.85}
Ba bản sao của $\mathfrak{sl}_2$ trong $\mathfrak{sl}_3$ cho các cặp nghiệm $\pm(\varepsilon_1 - \varepsilon_2)$, $\pm(\varepsilon_2 - \varepsilon_3)$ và $\pm(\varepsilon_1 - \varepsilon_3)$. Mỗi khung tô bốn vị trí của ma trận mà bản sao dùng.
:::

::: example ex:rtsp-coroot-sl3 (Các đối nghiệm trong $\mathfrak{sl}_3$)
Với $\alpha = \varepsilon_1 - \varepsilon_2$ ta đã tìm được $t_\alpha = \tfrac16(E_{11} - E_{22})$ trong @ex:rtsp-t-sl3. Vậy $\kappa(t_\alpha, t_\alpha) = \alpha(t_\alpha) = \tfrac13$, và $h_\alpha = 6t_\alpha = E_{11} - E_{22}$. Điều này khớp với @eq:rtsp-sln-triple. Ở đây $\kappa(e_\alpha, f_\alpha) = 6\operatorname{tr}(E_{12}E_{21}) = 6 = 2/\tfrac13$, như trong chứng minh.

Các đối nghiệm của $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$ và $\varepsilon_1 - \varepsilon_3$ là $\operatorname{diag}(1, -1, 0)$, $\operatorname{diag}(0, 1, -1)$ và $\operatorname{diag}(1, 0, -1)$. Ở đây đối nghiệm thứ ba là tổng của hai đối nghiệm đầu. Trong Mục 6.9 ta gặp một nghiệm $\alpha + \beta$ với $h_{\alpha + \beta} \neq h_\alpha + h_\beta$.
:::

## Các không gian nghiệm là các đường thẳng

Bây giờ $L$ là một môđun của $S_\alpha$, qua $\operatorname{ad}$. Ta biết mọi môđun như vậy: chúng là các tổng của các môđun $V(m)$. Trong $V(m)$ các trị riêng của $h$ là $m, m - 2, \dots, -m$, mỗi trị riêng có bội $1$ (@thm:sltw-classification). Ta áp dụng điều này cho phần của $L$ thuộc về đường thẳng của $\alpha$.

::: theorem thm:rtsp-dim-one (Các không gian nghiệm là các đường thẳng, và các bội duy nhất là $\pm\alpha$)
Cho $\alpha \in \Phi$.

1. $\dim L_\alpha = 1$.
2. Nếu $c \in \mathbb{C}$ và $c\alpha \in \Phi$, thì $c = 1$ hoặc $c = -1$.
:::

::: proof
Cho $e_\alpha, h_\alpha, f_\alpha$ và $S_\alpha$ như trong @thm:rtsp-sl2-of-root, với một cách chọn $e_\alpha$ nào đó. Cho $M$ là tổng trực tiếp của mọi không gian trọng $L_{c\alpha}$ với $c \in \mathbb{C}$. Với $c = 0$ không gian này là $H$, và chỉ hữu hạn không gian trong số đó khác $0$. Theo @prop:rtsp-additive, $\operatorname{ad} e_\alpha$ đưa $L_{c\alpha}$ vào $L_{(c + 1)\alpha}$ và $\operatorname{ad} f_\alpha$ đưa nó vào $L_{(c - 1)\alpha}$. Vậy $M$ là một môđun trên $S_\alpha$. Trên $L_{c\alpha}$ phần tử $h_\alpha$ tác động bằng $c\alpha(h_\alpha) = 2c$. Các trị riêng của $h_\alpha$ trên $M$ là các số nguyên, nên $2c \in \mathbb{Z}$ mỗi khi $c\alpha$ là một nghiệm. Không gian riêng ứng với $0$ là $H$.

*Hai môđun con mà ta biết.* Đặt $H' = \ker\alpha \subseteq H$, có số chiều $\dim H - 1$. Với $h \in H'$ ta có $[h, e_\alpha] = \alpha(h)e_\alpha = 0$, $[h, f_\alpha] = 0$ và $[h, h_\alpha] = 0$. Vậy $S_\alpha$ tác động lên $H'$ bằng $0$, và $H'$ là một môđun con. Môđun con thứ hai là $S_\alpha$. Vì $\alpha(h_\alpha) = 2$, $h_\alpha \notin H'$. Vậy tổng $H' \oplus S_\alpha$ là trực tiếp, và nó chứa $H = H' \oplus \mathbb{C}h_\alpha$.

*Phần còn lại chỉ có các trọng lẻ.* Theo tính hoàn toàn khả quy (@prop:sltw-complete-reducibility) có một môđun con $N$ với $M = H' \oplus S_\alpha \oplus N$. Không gian riêng của $h_\alpha$ trên $M$ ứng với $0$ là $H$, và nó nằm trong $H' \oplus S_\alpha$. Vậy $0$ không phải là một trị riêng của $h_\alpha$ trên $N$. Mỗi $V(m)$ với $m$ chẵn có trị riêng $0$. Vậy $N$ là một tổng các môđun $V(m)$ với $m$ lẻ, và nó chỉ có các trị riêng lẻ.

*Kết luận.* Trị riêng $2$ của $h_\alpha$ trên $M$ thuộc về $L_\alpha$. Nó không xuất hiện trong $N$ hay $H'$, nên $L_\alpha = \mathbb{C}e_\alpha$. Đây là phần 1. Trị riêng $4$ thuộc về $L_{2\alpha}$, và nó không xuất hiện trong không gian nào trong $H'$, $S_\alpha$, $N$. Vậy $2\alpha$ không phải là một nghiệm. Ta đã chỉ ra điều này cho mọi nghiệm $\alpha$: gấp đôi của một nghiệm không bao giờ là một nghiệm. Vậy $\tfrac12\alpha$ không phải là một nghiệm, vì gấp đôi của nó là nghiệm $\alpha$. Điều này nói rằng trị riêng $1$, thuộc về $L_{\alpha/2}$, không xuất hiện trên $M$. Nhưng mọi $V(m)$ với $m$ lẻ có trị riêng $1$. Vậy $N = 0$ và $M = H' \oplus S_\alpha = H \oplus \mathbb{C}e_\alpha \oplus \mathbb{C}f_\alpha$. Các nghiệm duy nhất trong các bội $c\alpha$ là $\alpha$ và $-\alpha$.
:::

::: lean thm:rtsp-dim-one
:::

Định lý có hai hệ quả trực tiếp. Thứ nhất, $\dim L = \dim H + |\Phi|$, với $|\Phi|$ chẵn. Thứ hai, bộ ba của một nghiệm là duy nhất sai khác một phép nhân: $e_\alpha$ có thể nhân với một số $c \neq 0$, và khi đó $f_\alpha$ được chia cho $c$. Vậy đại số con $S_\alpha$ chỉ phụ thuộc vào $\alpha$, và $S_{-\alpha} = S_\alpha$.

## Tính nghiệm và đối nghiệm

::: algorithm alg:rtsp-root-spaces (Nghiệm, bộ ba và đối nghiệm)
Đầu vào: các không gian trọng từ @alg:rtsp-weights cho một $L \subseteq \mathfrak{gl}_n$ nửa đơn và một đại số con xuyến tối đại $H$ gồm các ma trận đường chéo. Đầu ra: với mỗi nghiệm $\alpha$, một bộ ba $e, f, h_\alpha$.

1. Bỏ đi trọng $0$. Mỗi trọng $\alpha$ khác là một nghiệm.
2. Lấy vectơ cơ sở duy nhất $e$ của $L_\alpha$ và vectơ cơ sở duy nhất $f$ của $L_{-\alpha}$. Nếu một trong hai không gian không phải là một đường thẳng, báo lỗi ở đầu vào.
3. Tính $c = [e, f] = ef - fe$ và số $\alpha(c)$ từ $[c, e] = \alpha(c)e$.
4. Trả về $e$, $f$ và $h_\alpha = \tfrac{2}{\alpha(c)}\,c$.
:::

Trong bước 3, $c = \kappa(e, f)t_\alpha$ với $\kappa(e, f) \neq 0$, vì hai đường thẳng được ghép cặp. Vậy $\alpha(c) \neq 0$, và $h_\alpha$ là phần tử của đường thẳng có $\alpha(h_\alpha) = 2$. Đoạn mã giữ lại đường chéo của $h_\alpha$.

```go file=examples/A9/roots/roots.go region=roots
for _, s := range spaces {
    if s.Weight.isZero() {
        continue
    }
    t := spaces[s.Weight.Neg().key()]
    if t == nil || len(s.Basis) != 1 || len(t.Basis) != 1 {
        return nil, fmt.Errorf("roots: the weight %v has no line, or its negative has none", s.Weight)
    }
    e, f := s.Basis[0], t.Basis[0]
    c := algebras.Bracket(e, f)
    two := new(big.Rat).Quo(big.NewRat(2, 1), value(c, e)) // value(c, e) is alpha(c)
    h := make([]*big.Rat, len(c))
    for i := range c {
        h[i] = new(big.Rat).Mul(two, c[i][i])
    }
    out = append(out, Root{Weight: s.Weight, E: e, F: f, Coroot: h})
}
```

::: example ex:rtsp-root-so3 (Đối nghiệm của $\mathfrak{so}_3$)
Trong @ex:rtsp-so3-weights lấy $e = E_{13} - E_{32}$ và $f = E_{23} - E_{31}$. Khi đó $ef = -E_{11} - E_{33}$ và $fe = -E_{22} - E_{33}$, nên $c = [e, f] = E_{22} - E_{11}$. Với $a = E_{11} - E_{22}$ và $\alpha(a) = 1$ ta được $\alpha(c) = -1$ và $h_\alpha = -2c = 2a = \operatorname{diag}(2, -2, 0)$. Bộ ba là $e, -2f, h_\alpha$. Các trị riêng của $h_\alpha$ trên $\mathbb{C}^3$ là $2, 0, -2$, nên $\mathbb{C}^3$ là môđun $V(2)$ của bản sao này.
:::

::: check chk:rtsp-sl2
1. Cho $\alpha \in \Phi$ và $e_\alpha \in L_\alpha$, $e_\alpha \neq 0$. Có thể chọn $f_\alpha$ trong @thm:rtsp-sl2-of-root theo hai cách không?
2. Tính $\kappa(h_\alpha, h_\alpha)$ theo $\kappa(t_\alpha, t_\alpha)$, và kiểm tra kết quả cho $\mathfrak{sl}_3$.
3. Một $L$ nửa đơn có $\dim H = 1$. Chứng tỏ rằng $\dim L = 3$.
:::
