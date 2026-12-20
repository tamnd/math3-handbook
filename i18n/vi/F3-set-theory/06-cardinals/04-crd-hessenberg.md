---
title: Tích của một bản số với chính nó
source: content/F3-set-theory/06-cardinals/04-crd-hessenberg.md
source_hash: "526fedb9"
translator: agent
reviewed_by: ""
---

Phép ghép cặp của mục trước chứng tỏ rằng $\aleph_0 \cdot \aleph_0 = \aleph_0$. Định lý chính của mục này là cùng sự kiện đó cho mỗi bản số vô hạn: $\kappa \cdot \kappa = \kappa$. Chứng minh đặt một thứ tự tốt lên các cặp số thứ tự, và chứng tỏ bằng quy nạp rằng các cặp từ $\omega_\alpha$ có kiểu $\omega_\alpha$.

## Thứ tự chính tắc

Cách liệt kê của Cantor sắp các cặp theo đường chéo $x + y$ của chúng. Với các số thứ tự lớn hơn, tổng của Chương 5 không đối xứng, và ta dùng giá trị lớn nhất thay thế. Các cặp được liệt kê theo từng hình vuông, như trong @fig:crd-opening.

::: definition def:crd-canonical-order (Thứ tự chính tắc)
Với các cặp số thứ tự, $(\alpha, \beta) \lhd (\gamma, \delta)$ khi

1. $\max(\alpha, \beta) < \max(\gamma, \delta)$, hoặc
2. $\max(\alpha, \beta) = \max(\gamma, \delta)$ và $\alpha < \gamma$, hoặc
3. $\max(\alpha, \beta) = \max(\gamma, \delta)$, $\alpha = \gamma$ và $\beta < \delta$.

Quan hệ này là thứ tự chính tắc của các cặp số thứ tự.
:::

::: lean def:crd-canonical-order
:::

Thứ tự này so sánh các lớp vỏ trước, và bên trong một lớp vỏ nó là thứ tự từ điển. Vậy nó sắp các cặp theo bộ ba $(\max(\alpha, \beta), \alpha, \beta)$, so sánh từ trái sang phải.

::: proposition prop:crd-canonical-order (Thứ tự chính tắc là một thứ tự tốt)
1. Với mỗi số thứ tự $\theta$, thứ tự chính tắc là một thứ tự tốt trên $\theta \times \theta$.
2. Nếu $\delta = \max(\beta, \gamma)$, thì mỗi phần tử đứng trước $(\beta, \gamma)$ nằm trong $(\delta + 1) \times (\delta + 1)$.
3. Tập $\theta \times \theta$ là một đoạn đầu của thứ tự chính tắc trên mọi cặp số thứ tự.
:::

::: proof
1. Ánh xạ $(\alpha, \beta) \mapsto (\max(\alpha, \beta), \alpha, \beta)$ là đơn ánh, và nó chuyển thứ tự chính tắc thành thứ tự từ điển trên $\theta \times \theta \times \theta$. Thứ tự này là một thứ tự tốt, theo @prop:wo-lex-product dùng hai lần. Một tập con của một thứ tự tốt được sắp thứ tự tốt.
2. Một phần tử đứng trước $(\alpha, \alpha')$ có $\max(\alpha, \alpha') \le \delta$, nên $\alpha \le \delta$ và $\alpha' \le \delta$.
3. Nếu $(\alpha, \alpha') \lhd (\beta, \gamma)$ và $\beta, \gamma < \theta$, thì $\max(\alpha, \alpha') \le \max(\beta, \gamma) < \theta$, nên $(\alpha, \alpha') \in \theta \times \theta$.
:::

::: lean prop:crd-canonical-order
:::

Trên $\omega \times \omega$, hình vuông $n \times n$ chứa $n^2$ cặp đầu tiên. Lớp vỏ của $m$ chứa $m$ cặp $(0, m), \dots, (m - 1, m)$, rồi $m + 1$ cặp $(m, 0), \dots, (m, m)$. Điều này cho vị trí của mỗi cặp.

::: algorithm alg:crd-canonical-order (Vị trí trong thứ tự chính tắc của $\omega \times \omega$)
1. đầu vào: một cặp $(x, y)$ các số tự nhiên
2. đặt $m = \max(x, y)$, lớp vỏ của cặp
3. nếu $x < m$: trả về $m^2 + x$
4. ngược lại: trả về $m^2 + m + y$
:::

Trong Go, vị trí và hàm ngược của nó là

```go file=examples/F3/pairing/pairing.go region=canonical
m := max(x, y) // the shell of the pair
if x < m {
    return m*m + x // (0, m), (1, m), ..., (m-1, m)
}
return m*m + m + y // then (m, 0), (m, 1), ..., (m, m)
```

```go file=examples/F3/pairing/pairing.go region=canonical-inverse
m := isqrt(z) // the shell: m*m <= z < (m+1)*(m+1)
r := z - m*m
if r < m {
    return r, m
}
return m, r - m
```

Các phép kiểm thử kiểm tra rằng vị trí khớp với thứ tự, tức là $(a, b) \lhd (c, d)$ đúng khi vị trí của $(a, b)$ nhỏ hơn. Chúng cũng kiểm tra rằng mỗi hình vuông $n \times n$ chiếm các vị trí dưới $n^2$, với $n \le 300$. Vậy thứ tự chính tắc trên $\omega \times \omega$ có kiểu $\omega$.

## Định lý Hessenberg

::: theorem thm:crd-hessenberg (Định lý Hessenberg)
Với mỗi số thứ tự $\alpha$, thứ tự chính tắc trên $\omega_\alpha \times \omega_\alpha$ có kiểu thứ tự $\omega_\alpha$. Do đó $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$, và $\kappa \cdot \kappa = \kappa$ với mỗi bản số vô hạn $\kappa$.
:::

::: proof
Ta dùng quy nạp trên $\alpha$, theo @thm:tfr-induction. Giả sử kết quả đúng với mỗi $\xi < \alpha$, và gọi $\theta$ là kiểu của thứ tự chính tắc trên $\omega_\alpha \times \omega_\alpha$.

Trước hết, $\omega_\alpha \le \theta$. Ánh xạ $\beta \mapsto (\beta, \beta)$ gửi $\omega_\alpha$ vào $\omega_\alpha \times \omega_\alpha$, và nó giữ thứ tự. Một ánh xạ bảo toàn thứ tự từ một thứ tự tốt vào một thứ tự tốt không thể hạ kiểu xuống. Ảnh của nó có kiểu $\omega_\alpha$, và một tập con của một thứ tự tốt có kiểu nhiều nhất bằng kiểu của toàn bộ.

Giờ giả sử $\omega_\alpha < \theta$. Khi đó đẳng cấu từ $\theta$ lên $\omega_\alpha \times \omega_\alpha$ gửi số thứ tự $\omega_\alpha$ tới một cặp $(\beta, \gamma)$ nào đó. Các phần tử đứng trước nó tạo thành một tập có kiểu $\omega_\alpha$, nên số lượng của chúng là $\aleph_\alpha$. Đặt $\delta = \max(\beta, \gamma)$. Theo @prop:crd-canonical-order, mọi phần tử đứng trước này nằm trong $(\delta + 1) \times (\delta + 1)$.

Vì $\delta < \omega_\alpha$ và $\omega_\alpha$ là một số thứ tự giới hạn vô hạn, cũng có $\delta + 1 < \omega_\alpha$. Đặt $\mu = |\delta + 1|$, sao cho $\mu < \aleph_\alpha$, vì $\omega_\alpha$ là số thứ tự đầu. Nếu $\mu$ hữu hạn, thì $\mu \cdot \mu$ hữu hạn. Nếu $\mu$ vô hạn, thì $\mu = \aleph_\xi$ với một $\xi < \alpha$ nào đó, theo @prop:crd-alephs, và $\mu \cdot \mu = \mu$ theo giả thiết quy nạp. Trong cả hai trường hợp $|(\delta + 1) \times (\delta + 1)| < \aleph_\alpha$. Thế nhưng tập này chứa $\aleph_\alpha$ phần tử đứng trước, điều này sai. Vậy $\theta = \omega_\alpha$.

Một kiểu thứ tự $\omega_\alpha$ cho một song ánh từ $\omega_\alpha \times \omega_\alpha$ lên $\omega_\alpha$, nên $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$. Mỗi bản số vô hạn là một $\aleph_\alpha$ nào đó.
:::

::: lean thm:crd-hessenberg
:::

@fig:crd-canonical-square cho thấy bước của chứng minh. Cặp ở vị trí $\omega_\alpha$ sẽ có $\aleph_\alpha$ phần tử đứng trước, nhưng chúng nằm gọn trong một hình vuông quá nhỏ.

::: figure fig:crd-canonical-square {fig=f3-crd-canonical-square width=0.45}
Các phần tử đứng trước một cặp trong thứ tự chính tắc của $\omega_\alpha \times \omega_\alpha$. Khi $\max(\beta, \gamma) = \delta$, mỗi cặp đứng trước $(\beta, \gamma)$ nằm trong hình vuông tô bóng $(\delta + 1) \times (\delta + 1)$.
:::

Định lý giải quyết tổng và tích của hai bản số bất kỳ, nếu một trong hai là vô hạn.

::: proposition prop:crd-max (Tổng và tích là giá trị lớn nhất)
Cho $\kappa$ và $\lambda$ là các bản số, với ít nhất một trong hai là vô hạn. Khi đó

$$
\kappa + \lambda = \max(\kappa, \lambda),
$$

và nếu cả hai khác không, thì $\kappa \cdot \lambda = \max(\kappa, \lambda)$.
:::

::: proof
Đặt $\mu = \max(\kappa, \lambda)$, một bản số vô hạn. Theo phần 5 của @prop:crd-laws, và với $2 \le \mu$,

$$
\mu \le \kappa + \lambda \le \mu + \mu = 2 \cdot \mu \le \mu \cdot \mu = \mu,
$$

dùng @thm:crd-hessenberg ở cuối. Nếu $\kappa$ và $\lambda$ khác không, thì $\mu = \mu \cdot 1 \le \kappa \cdot \lambda \le \mu \cdot \mu = \mu$.
:::

::: lean prop:crd-max
:::

Vậy $\aleph_3 + \aleph_5 = \aleph_3 \cdot \aleph_5 = \aleph_5$, và $\aleph_0 \cdot \aleph_1 = \aleph_1$. Một tập có lực lượng $\aleph_\alpha$ là hợp rời của hai tập có lực lượng $\aleph_\alpha$, và của $\aleph_\alpha$ tập có lực lượng $\aleph_\alpha$. Bằng quy nạp, $\kappa^n = \kappa$ với mỗi $\kappa$ vô hạn và mỗi số tự nhiên $n \ge 1$, trong đó $\kappa^n$ là tích của $n$ thừa số $\kappa$.

::: pitfall
Mỗi bước của mục này dùng một thứ tự tốt. Với một tập $A$ không có thứ tự tốt, ZF không chứng minh được $A \times A \approx A$. Tarski chứng minh rằng phát biểu “$A \times A \approx A$ với mỗi tập vô hạn $A$” kéo theo tiên đề chọn.
:::

::: check chk:crd-hessenberg
1. Liệt kê mười cặp đầu tiên của $\omega \times \omega$ trong thứ tự chính tắc.
2. Cặp nào có vị trí $30$ trong thứ tự chính tắc, theo @alg:crd-canonical-order?
3. Tính $\aleph_2 + \aleph_0 \cdot \aleph_1$ và $\aleph_\omega \cdot 5$.
:::
