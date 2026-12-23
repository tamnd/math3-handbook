---
title: Độ đồng cuối
source: content/F3-set-theory/08-cofinality-konig/01-cof-cofinality.md
source_hash: "4708f0bc"
translator: agent
reviewed_by: ""
---

Một số tập con của một số thứ tự $\alpha$ vươn tới đỉnh của $\alpha$, còn những tập khác dừng lại bên dưới. Độ đồng cuối của $\alpha$ là kiểu thứ tự nhỏ nhất của một tập con vươn tới đỉnh.

::: definition def:cof-cofinal (Tập con đồng cuối)
Cho $\alpha$ là một số thứ tự. Một tập con $X \subseteq \alpha$ là một **tập con đồng cuối** của $\alpha$ nếu với mỗi $\beta < \alpha$ có một $\gamma \in X$ với $\beta \le \gamma$. Một hàm nhận giá trị trong $\alpha$ là đồng cuối trong $\alpha$ nếu tập giá trị của nó là một tập con đồng cuối của $\alpha$.
:::

::: lean def:cof-cofinal
:::

Vậy $X$ đồng cuối trong $\alpha$ khi không phần tử nào của $\alpha$ nằm trên toàn bộ $X$. Tập rỗng đồng cuối trong $0$. Nếu $\alpha = \beta + 1$, một tập con của $\alpha$ là đồng cuối đúng khi nó chứa $\beta$. Nếu $\alpha$ là một số thứ tự giới hạn, một tập con $X$ là đồng cuối đúng khi $\sup X = \alpha$.

::: definition def:cof-cofinality (Độ đồng cuối)
**Độ đồng cuối** của một số thứ tự $\alpha$, ký hiệu $\operatorname{cf} \alpha$, là kiểu thứ tự nhỏ nhất của một tập con đồng cuối của $\alpha$.
:::

::: lean def:cof-cofinality
:::

Số thứ tự $\alpha$ là một tập con đồng cuối của chính nó, nên $\operatorname{cf} \alpha \le \alpha$. Nếu $X$ là một tập con đồng cuối có kiểu $\operatorname{cf} \alpha$, phép liệt kê $X$ theo thứ tự tăng là một ánh xạ đồng cuối tăng ngặt từ $\operatorname{cf} \alpha$ vào $\alpha$.

::: example ex:cof-small (Các độ đồng cuối nhỏ)
1. $\operatorname{cf} 0 = 0$, vì $\emptyset$ đồng cuối trong $0$.
2. $\operatorname{cf} (\beta + 1) = 1$, vì $\{\beta\}$ đồng cuối và một tập con đồng cuối của $\beta + 1$ không rỗng.
3. $\operatorname{cf} \omega = \omega$. Một tập con hữu hạn khác rỗng của $\omega$ có một phần tử lớn nhất $n$, và $n + 1$ nằm trên nó. Vậy mỗi tập con đồng cuối của $\omega$ là vô hạn, và kiểu thứ tự của nó là $\omega$.
4. $\operatorname{cf} (\omega + \omega) = \omega$. Tập $\{\omega + n : n < \omega\}$ đồng cuối, và một tập hữu hạn không đồng cuối, như trong phần 3.
5. $\operatorname{cf} \omega_\omega = \omega$. Tập $\{\omega_n : n < \omega\}$ đồng cuối trong $\omega_\omega$, vì $\omega_\omega$ là cận trên nhỏ nhất của các $\omega_n$.
:::

@fig:cof-cofinal cho thấy phần 4. Số thứ tự $\omega + \omega$ có nhiều tập con đồng cuối, và mỗi tập đó có kiểu thứ tự $\omega$ hoặc lớn hơn.

::: figure fig:cof-cofinal {fig=f3-cof-cofinal width=0.85}
Số thứ tự $\omega + \omega$. Các điểm $\omega + 2n$, được tô màu, tạo thành một tập con đồng cuối có kiểu thứ tự $\omega$. Khối đầu tiên $\omega$ không đồng cuối, vì $\omega$ nằm trên toàn bộ khối đó.
:::

Một ánh xạ đồng cuối không nhất thiết tăng. Bổ đề tiếp theo biến một ánh xạ đồng cuối bất kỳ thành một tập con đồng cuối có kiểu không lớn hơn.

::: lemma lem:cof-any-map (Một ánh xạ đồng cuối cho một tập con đồng cuối)
Cho $\beta$ và $\alpha$ là các số thứ tự. Nếu một hàm $h : \beta \to \alpha$ đồng cuối trong $\alpha$ thì $\operatorname{cf} \alpha \le \beta$.
:::

::: proof
Gọi $\xi < \beta$ là một kỷ lục nếu $h(\eta) < h(\xi)$ với mỗi $\eta < \xi$, và cho $R$ là tập các kỷ lục. Ánh xạ $h$ tăng ngặt trên $R$. Vậy $h[R]$ có kiểu thứ tự của $R$, kiểu này nhiều nhất là $\beta$, vì $R \subseteq \beta$.

Ta chỉ ra rằng $h[R]$ đồng cuối trong $\alpha$. Cho $\gamma < \alpha$. Có một $\xi$ với $h(\xi) \ge \gamma$, vì $h$ đồng cuối. Lấy $\xi$ nhỏ nhất như thế. Với mỗi $\eta < \xi$, ta có $h(\eta) < \gamma \le h(\xi)$, nên $\xi$ là một kỷ lục, và $h(\xi) \in h[R]$ nằm tại hoặc trên $\gamma$. Vậy $\operatorname{cf} \alpha$ nhiều nhất là kiểu của $h[R]$, và kiểu này nhiều nhất là $\beta$.
:::

::: lean lem:cof-any-map
:::

::: proposition prop:cof-cof-cof (Độ đồng cuối là một bản số)
Cho $\alpha$ là một số thứ tự.

1. $\operatorname{cf} \alpha$ là một bản số.
2. $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$.
3. Nếu $\alpha$ là một số thứ tự giới hạn thì $\operatorname{cf} \alpha \ge \omega$.
:::

::: proof
1. Đặt $\theta = \operatorname{cf} \alpha$, và cho $f : \theta \to \alpha$ tăng ngặt và đồng cuối. Cho $g : |\theta| \to \theta$ là một song ánh. Ánh xạ $f \circ g$ có cùng tập giá trị với $f$, nên nó đồng cuối trong $\alpha$, và @lem:cof-any-map cho $\theta \le |\theta|$. Vậy $\theta = |\theta|$, và $\theta$ là một bản số.
2. Đây là @exr:cof-cof-cof.
3. Một tập con hữu hạn khác rỗng của một số thứ tự giới hạn $\alpha$ có một phần tử lớn nhất $\gamma$, và $\gamma + 1 < \alpha$ nằm trên nó. Vậy một tập con đồng cuối của $\alpha$ là vô hạn.
:::

::: lean prop:cof-cof-cof
:::

Với một bản số $\kappa$, ta viết $\operatorname{cf} \kappa$ cho độ đồng cuối của $\kappa$ xem như một số thứ tự, tức số thứ tự đầu của Chương 6. Theo phần 1, $\operatorname{cf} \kappa$ là một bản số, và $\operatorname{cf} \kappa \le \kappa$.

## Các số thứ tự nhỏ hơn epsilon không

Mỗi số thứ tự $\alpha < \varepsilon_0$ có một dạng chuẩn (@thm:oar-cantor-normal-form), và số hạng cuối của dạng chuẩn cho độ đồng cuối. Viết một $\alpha$ khác không dưới dạng $\alpha = \beta + \omega^\gamma$, trong đó $\omega^\gamma$ là một bản sao của số hạng cuối. Nếu $\gamma = 0$ thì $\alpha = \beta + 1$ là một số thứ tự kế tiếp, và $\operatorname{cf} \alpha = 1$. Nếu $\gamma > 0$ thì $\alpha$ là một số thứ tự giới hạn, và các số hạng $\alpha[n]$ sau tạo thành một dãy đồng cuối:

$$\alpha[n] = \beta + \omega^\delta \cdot n \text{ nếu } \gamma = \delta + 1, \qquad \alpha[n] = \beta + \omega^{\gamma[n]} \text{ nếu } \gamma \text{ là số thứ tự giới hạn}.$$

Với $\gamma = \delta + 1$, số thứ tự $\omega^{\delta + 1} = \omega^\delta \cdot \omega$ là cận trên nhỏ nhất của các $\omega^\delta \cdot n$. Với $\gamma$ giới hạn, số thứ tự $\omega^\gamma$ là cận trên nhỏ nhất của các $\omega^\xi$ với $\xi < \gamma$ (@def:oar-exponentiation), và các $\gamma[n]$ đồng cuối trong $\gamma$, theo quy nạp trên $\gamma$. Phép cộng liên tục theo đối số bên phải, nên trong cả hai trường hợp các $\alpha[n]$ đồng cuối trong $\alpha$. Vậy $\operatorname{cf} \alpha = \omega$ với mỗi số thứ tự giới hạn $\alpha < \varepsilon_0$.

::: algorithm alg:cof-ordinal (Độ đồng cuối dưới epsilon không)
Đầu vào: một số thứ tự $\alpha < \varepsilon_0$ ở dạng chuẩn. Đầu ra: $\operatorname{cf} \alpha$, và với $\alpha$ giới hạn, các số hạng $\alpha[n]$ của một dãy đồng cuối.

1. Nếu $\alpha = 0$, trả về $0$. Nếu số mũ cuối của $\alpha$ là $0$, trả về $1$.
2. Nếu không, trả về $\omega$. Tính $\alpha[n]$ bằng hai quy tắc ở trên, và áp dụng chúng một lần nữa cho $\gamma$ khi $\gamma$ là số thứ tự giới hạn.
:::

Mã Go dùng gói `cnf` của Chương 5 cho các dạng chuẩn.

```go file=examples/F3/cof/cof.go region=cof
// Cof returns the cofinality of a below ε₀: 0 for 0, 1 for a successor and ω for a limit.
func Cof(a cnf.Ord) cnf.Ord {
    switch {
    case a.IsZero():
        return cnf.Nat(0)
    case a.IsSucc():
        return cnf.Nat(1)
    default:
        return cnf.Omega()
    }
}

// Seq returns term n of a cofinal sequence of the limit a. Write a = β + ω^γ. Then term n is β + ω^δ·n when
// γ = δ + 1, and β + ω^(γ[n]) when γ is a limit, where γ[n] is term n of the sequence of γ.
func Seq(a cnf.Ord, n uint64) cnf.Ord {
    last := a[len(a)-1]
    beta := append(cnf.Ord{}, a[:len(a)-1]...)
    if last.Coef > 1 {
        beta = append(beta, cnf.Term{Exp: last.Exp, Coef: last.Coef - 1})
    }
    g := last.Exp
    if g.IsSucc() {
        if n == 0 {
            return beta
        }
        return cnf.Add(beta, cnf.Ord{{Exp: pred(g), Coef: n}})
    }
    return cnf.Add(beta, cnf.OmegaPow(Seq(g, n)))
}

// pred returns δ for a successor γ = δ + 1.
func pred(g cnf.Ord) cnf.Ord {
    d := append(cnf.Ord{}, g[:len(g)-1]...)
    if c := g[len(g)-1].Coef; c > 1 {
        d = append(d, cnf.Term{Coef: c - 1})
    }
    return d
}
```

Chẳng hạn, $\alpha = \omega^2 \cdot 3$ có $\beta = \omega^2 \cdot 2$ và $\gamma = 2$, nên $\alpha[n] = \omega^2 \cdot 2 + \omega \cdot n$. Với $\alpha = \omega^\omega$, $\alpha[n] = \omega^n$. Các kiểm thử kiểm tra độ đồng cuối của các dạng chuẩn của Chương 5. Với 3000 dạng chuẩn ngẫu nhiên, chúng kiểm tra rằng các số hạng $\alpha[n]$ nằm dưới $\alpha$, tăng, và vượt qua mỗi số thứ tự ngẫu nhiên nhỏ hơn.

::: check chk:cof-cofinality
1. Hãy tìm $\operatorname{cf} (\omega \cdot 3 + 2)$, $\operatorname{cf} \omega^2$ và $\operatorname{cf} (\omega^\omega + \omega^2)$.
2. Những tập con nào của $\omega + 1$ là đồng cuối?
3. Tập các số chẵn có đồng cuối trong $\omega$ không? Tập các số nguyên tố thì sao?
:::
