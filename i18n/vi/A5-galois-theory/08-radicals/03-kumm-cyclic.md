---
title: Mở rộng cyclic
source: content/A5-galois-theory/08-radicals/03-kumm-cyclic.md
source_hash: "7cfaced1"
translator: agent
reviewed_by: ""
---

@thm:kumm-pure nói rằng ghép thêm một căn bậc $n$ cho một mở rộng cyclic, khi có mặt các căn bậc $n$ của đơn vị. Mục này chứng minh chiều ngược lại: mọi mở rộng cyclic bậc $n$ đều sinh bởi một căn bậc $n$. Căn đó được dựng từ mở rộng bằng một tổng có trọng số của các liên hợp, gọi là giải thức Lagrange.

## Giải thức Lagrange

::: definition def:kumm-resolvent (Giải thức Lagrange)
Cho $L/K$ là một mở rộng Galois có nhóm là cyclic cấp $n$, sinh bởi $\sigma$. Cho $\zeta \in K$ với $\zeta^n = 1$, và cho $\theta \in L$. **Giải thức Lagrange** của $\theta$ ứng với $\zeta$ là
$$ (\zeta, \theta) = \theta + \zeta\sigma(\theta) + \zeta^2\sigma^2(\theta) + \dots + \zeta^{n-1}\sigma^{n-1}(\theta) . $$
:::

::: lean def:kumm-resolvent
:::

Giải thức là một tổng các liên hợp của $\theta$, mỗi liên hợp có trọng số là một căn của đơn vị (@fig:kumm-resolvent). Áp dụng $\sigma$ dịch mỗi liên hợp đi một chỗ. Vì $\sigma$ giữ cố định $\zeta \in K$, $\sigma^n = 1$ và $\zeta^n = 1$,
$$ \sigma((\zeta, \theta)) = \sum_{k=0}^{n-1} \zeta^k\sigma^{k+1}(\theta) = \zeta^{-1}\sum_{k=0}^{n-1} \zeta^{k+1}\sigma^{k+1}(\theta) = \zeta^{-1}(\zeta, \theta) . $$
Vậy $\sigma$ nhân giải thức với $\zeta^{-1}$, và $\sigma((\zeta, \theta)^n) = \zeta^{-n}(\zeta, \theta)^n = (\zeta, \theta)^n$. Lũy thừa bậc $n$ được cả nhóm giữ cố định, nên nó nằm trong $K$.

::: figure fig:kumm-resolvent {fig=a5-kumm-resolvent width=0.85}
Giải thức Lagrange của $\theta = 2\cos(2\pi/9)$ trong trường bậc ba cyclic của $x^3 - 3x + 1$, ứng với $\omega$. Ba liên hợp $\theta$, $\sigma(\theta)$, $\sigma^2(\theta)$ nằm trên trục thực. Với các trọng số $1$, $\omega$, $\omega^2$, tổng của chúng là $(\omega, \theta) = 3e^{2\pi i/9}$, có lập phương $27\omega$ nằm trong $\mathbb{Q}(\omega)$.
:::

## Mở rộng cyclic là mở rộng Kummer

::: theorem thm:kumm-cyclic (Mở rộng cyclic)
Cho $K$ là một trường có đặc số 0 chứa một căn nguyên thủy bậc $n$ của đơn vị $\zeta$. Cho $L/K$ là một mở rộng Galois có nhóm cyclic cấp $n$. Khi đó $L = K(\beta)$ với một $\beta \in L$ nào đó có $\beta^n \in K$.
:::

::: proof
Cho $\sigma$ sinh ra $\operatorname{Gal}(L/K)$. Các tự đẳng cấu $1, \sigma, \dots, \sigma^{n-1}$ phân biệt, và mỗi tự đẳng cấu thu hẹp thành một đặc trưng $L^\times \to L^\times$ của nhóm $L^\times$. Theo định lý Dedekind (@thm:ftgt-dedekind), tổ hợp
$$ \theta \mapsto \theta + \zeta\sigma(\theta) + \dots + \zeta^{n-1}\sigma^{n-1}(\theta) $$
không bằng 0 trên toàn bộ $L^\times$, vì các hệ số của nó không đồng thời bằng 0. Vậy có $\theta \in L^\times$ với $\beta = (\zeta, \theta) \neq 0$. Như đã tính ở trên, $\sigma^j(\beta) = \zeta^{-j}\beta$ với mỗi $j$, và $\beta^n \in K$. Vì $\zeta$ nguyên thủy và $\beta \neq 0$, các phần tử $\zeta^{-j}\beta$ với $j = 0, \dots, n - 1$ phân biệt. Vậy chỉ có phần tử đơn vị của $\operatorname{Gal}(L/K)$ giữ cố định $\beta$. Theo định lý cơ bản (@thm:ftgt-fundamental), $\operatorname{Gal}(L/K(\beta)) = 1$ cho $K(\beta) = L$.
:::

::: lean thm:kumm-cyclic
:::

Gộp lại, @thm:kumm-pure và @thm:kumm-cyclic nói điều sau. Trên một trường có đặc số 0 chứa một căn nguyên thủy bậc $n$ của đơn vị, các mở rộng cyclic bậc $n$ đúng là các trường $K(\sqrt[n]{a})$ với $x^n - a$ bất khả quy. Chứng minh cũng cho biết cách tìm $\sqrt[n]{a}$: thử các giải thức $(\zeta, \theta)$ cho tới khi gặp một giải thức khác 0. Thường thì $\theta$ có thể là một phần tử sinh của $L$.

::: example ex:kumm-cyclic-cubic (Một trường bậc ba cyclic như một mở rộng Kummer)
Cho $K = \mathbb{Q}(\omega)$ và cho $L$ là trường phân rã của $x^3 - 3x + 1$ trên $K$. Các nghiệm của nó là $a_1 = 2\cos(2\pi/9)$, $a_2 = a_1^2 - 2$ và $a_4 = a_2^2 - 2$, như trong @pit:kumm-contained. Đa thức bậc ba này bất khả quy trên $K$, vì $a_1$ có bậc 3 trên $\mathbb{Q}$ và $K$ có bậc 2. Vậy $L = K(a_1)$ là cyclic bậc 3 trên $K$, với $\sigma(a_1) = a_2$, $\sigma(a_2) = a_4$ và $\sigma(a_4) = a_1$. Các giải thức của $\theta = a_1$ là
$$ r_1 = a_1 + \omega a_2 + \omega^2 a_4, \qquad r_2 = a_1 + \omega^2 a_2 + \omega a_4 . $$
Cho $\zeta = e^{2\pi i/9}$, để $a_k = \zeta^k + \zeta^{-k}$ và $\omega = \zeta^3$. Khi đó $\omega a_2 = \zeta^5 + \zeta$ và $\omega^2 a_4 = \zeta + \zeta^2$, nên
$$ r_1 = 3\zeta + \zeta^2 + \zeta^5 + \zeta^8 = 3\zeta + \zeta^2(1 + \omega + \omega^2) = 3\zeta . $$
Phép liên hợp phức cho $r_2 = \bar r_1 = 3\zeta^{-1}$. Vậy $r_1^3 = 27\omega$, $r_2^3 = 27\omega^2$ và $r_1 r_2 = 9$. Vì $a_1 + a_2 + a_4 = 0$, cộng các giải thức cho
$$ a_1 = \frac{r_1 + r_2}{3} = \frac{\sqrt[3]{27\omega} + \sqrt[3]{27\omega^2}}{3} , $$
với các căn bậc ba được chọn sao cho tích của chúng bằng 9. Vậy $L = K(\zeta) = K(\sqrt[3]{\omega})$, như @thm:kumm-cyclic hứa hẹn: $\zeta = r_1/3$ nằm trong $L$, và $a_1 = \zeta + \zeta^{-1}$ nằm trong $K(\zeta)$.
:::

Thuật toán dưới đây tính các giải thức của các nghiệm dạng số. Cho các liên hợp $\theta, \sigma(\theta), \dots, \sigma^{n-1}(\theta)$ theo thứ tự cyclic của chúng, nó lập $(\zeta, \theta)$ và lũy thừa bậc $n$ của nó. Lũy thừa bậc $n$ phải nằm trong $K$, và điều này cho một cách kiểm tra thứ tự của các liên hợp.

::: algorithm alg:kumm-resolvent (Giải thức Lagrange của các liên hợp dạng số)
1. đặt $r_0, \dots, r_{n-1}$ là các liên hợp của $\theta$, với $r_k = \sigma^k(\theta)$
2. đặt $s \gets 0$ và $z \gets 1$
3. với $k = 0, \dots, n - 1$: $s \gets s + z r_k$, rồi $z \gets z\zeta$
4. trả về $s$ và $s^n$
:::

```go file=examples/A5/radicals/radicals.go region=resolvent
var s complex128
zk := complex(1, 0)
for _, x := range r {
    s += zk * x // the weight z^k on the k-th root
    zk *= z
}
return s
```

Lagrange phát minh ra các giải thức năm 1771 để giải thích vì sao đa thức bậc ba và đa thức bậc bốn giải được [@lagrange1771]. Với đa thức bậc ba, lập phương $r_1^3$ của giải thức chỉ nhận hai giá trị, $r_1^3$ và $r_2^3$, dưới sáu hoán vị của các nghiệm (@exr:splf-lagrange). Hai giá trị này là các nghiệm của một đa thức bậc hai. Với đa thức bậc năm, giải thức tương tự nhận quá nhiều giá trị, và Lagrange ngờ rằng không có công thức nào.

::: check chk:kumm-cyclic
1. Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ và $K = \mathbb{Q}(\sqrt 2)$, với $\sigma(\sqrt 3) = -\sqrt 3$. Tính $(-1, \sqrt 2 + \sqrt 3)$ và bình phương của nó.
2. Với $\zeta = 1$, $(1, \theta)$ là gì? Vì sao nó vô dụng khi làm phần tử sinh?
3. Trong @ex:kumm-cyclic-cubic, tính $\sigma(r_1)$ và $\sigma(r_2)$ theo $r_1$ và $r_2$.
:::
