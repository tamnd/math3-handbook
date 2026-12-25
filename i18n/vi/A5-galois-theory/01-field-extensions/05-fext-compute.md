---
title: Tính toán trong K(α)
source: content/A5-galois-theory/01-field-extensions/05-fext-compute.md
source_hash: "367c476c"
translator: agent
reviewed_by: ""
---

Theo @thm:fext-simple-structure, mọi phần tử của $K(\alpha)$ đều là $f(\alpha)$ với đúng một đa thức $f$ có bậc nhỏ hơn $n = \deg m_\alpha$. Vậy một máy tính có thể lưu một phần tử dưới dạng danh sách $n$ hệ số của $f$. Mục này đưa ra các phương pháp tính tích và nghịch đảo, và gắn với mỗi phần tử hai số, chuẩn và vết của nó.

## Tích

Để nhân $f(\alpha)$ và $g(\alpha)$, hãy nhân các đa thức và chia cho $m = m_\alpha$: nếu $fg = qm + r$ với $\deg r < n$, thì $f(\alpha)g(\alpha) = r(\alpha)$, vì $m(\alpha) = 0$.

::: algorithm alg:fext-arith (Số học trong K[x]/(m))
1. cộng $f$ và $g$ theo từng hệ số, để được tổng
2. nhân $f$ và $g$ như các đa thức
3. chia $fg$ cho $m$ có dư, để được $fg = qm + r$ với $\deg r < n$
4. trả về $r$ làm tích
:::

Trong $\mathbb{Q}(\sqrt[3]{2})$, với $m = x^3 - 2$, tích của $1 + \theta$ và $1 - \theta + \theta^2$ là $1 + \theta^3 = 3$. Gói `numfield` lưu một phần tử của một mở rộng có nhiều phần tử sinh theo cùng cách đó, dưới dạng các tọa độ của nó trong cơ sở gồm các tích lũy thừa $x_1^{e_1} \cdots x_r^{e_r}$. Để nhân hai đơn thức cơ sở, gói cộng các số mũ, và thay mỗi lũy thừa $x_k^{e}$ bằng số dư của nó modulo đa thức $m_k$ của phần tử sinh $x_k$, lần lượt từng phần tử sinh một.

```go file=examples/A5/numfield/numfield.go region=arith
// the coefficients of x^(e_i + e_j), one variable at a time
terms := map[int]*big.Rat{0: c}
stride := 1
for k, d := range a.deg {
    r := a.red[k][ei[k]+ej[k]]
    next := map[int]*big.Rat{}
    for pos, w := range terms {
        for s := 0; s <= r.Degree(); s++ {
            if r[s].Sign() == 0 {
                continue
            }
            q := pos + s*stride
            if next[q] == nil {
                next[q] = new(big.Rat)
            }
            next[q].Add(next[q], t.Mul(w, r[s]))
        }
    }
    terms = next
    stride *= d
}
```

## Nghịch đảo

Chứng minh của A4, @prop:rquo-irreducible-maximal, cũng là một phương pháp, và A4 đã chạy nó trên $\mathbb{F}_p$ dưới dạng @alg:rquo-quotient-field. Trên một trường bất kỳ, nó vẫn như vậy. Cho $f(\alpha) \neq 0$. Khi đó $m$ không chia hết $f$, và vì $m$ bất khả quy, $\gcd(m, f) = 1$. [[extended-euclidean-algorithm|Thuật toán Euclid mở rộng]] cho $s$ và $t$ với $sm + tf = 1$. Tại $\alpha$ điều này nói rằng $t(\alpha)f(\alpha) = 1$.

::: algorithm alg:fext-inverse (Nghịch đảo trong K[x]/(m))
1. chạy thuật toán Euclid mở rộng trên $m$ và $f$, để được $d$, $s$ và $t$ với $sm + tf = d$ và $d$ monic
2. nếu $\deg d \geq 1$
3. | trả về “không có nghịch đảo”: $f(\alpha) = 0$, hoặc $m$ không bất khả quy
4. trả về số dư của $t$ khi chia cho $m$
:::

::: example ex:fext-inverse-cbrt2 (Hai nghịch đảo trong Q(∛2))
Cho $\theta = \sqrt[3]{2}$. Để nghịch đảo $1 + \theta + \theta^2$, hãy chia $x^3 - 2$ cho $x^2 + x + 1$:
$$ x^3 - 2 = (x - 1)(x^2 + x + 1) - 1 . $$
Vậy $(x - 1)(x^2 + x + 1) - (x^3 - 2) = 1$, và $t = x - 1$. Điều này cho $(1 + \theta + \theta^2)^{-1} = \theta - 1$, chính là @eq:fext-cbrt-inverse. Để nghịch đảo $1 + \theta$, hãy chia $x^3 - 2$ cho $x + 1$:
$$ x^3 - 2 = (x^2 - x + 1)(x + 1) - 3 . $$
Vậy $(x^2 - x + 1)(x + 1) - (x^3 - 2) = 3$, và
$$ \frac{1}{1 + \sqrt[3]{2}} = \frac{1 - \sqrt[3]{2} + \sqrt[3]{4}}{3} . $$
:::

Hàm `InvEuclid` của gói làm các bước này với các đa thức của A2 và các hệ số hữu tỉ chính xác của chúng.

```go file=examples/A5/numfield/numfield.go region=inverse
g := poly.FromRats(u)
d, _, t := poly.ExtGCD(a.mods[0], g)
if d.Degree() != 0 {
    return nil, ErrNotInvertible
}
return a.FromPoly(t), nil
```

## Phép nhân với α là một ánh xạ tuyến tính

Với $\beta \in L$, phép nhân với $\beta$ là một ánh xạ $K$-tuyến tính
$$ \mu_\beta \colon L \to L, \qquad x \mapsto \beta x . $$
Nó tuyến tính vì $\beta(x + y) = \beta x + \beta y$ và $\beta(cx) = c(\beta x)$ với $c \in K$. A2 đã gắn một đa thức tối tiểu với mọi toán tử trên một không gian hữu hạn chiều (A2, @def:minp-minimal-polynomial). Với $\mu_\alpha$, đó là đa thức tối tiểu của phần tử.

::: proposition prop:fext-operator-minpoly (Đa thức tối tiểu của một phần tử là đa thức tối tiểu của một toán tử)
Cho $L/K$ là một mở rộng hữu hạn và $\alpha \in L$. Khi đó $\alpha$ đại số trên $K$, và đa thức tối tiểu $m_{\mu_\alpha}$ của toán tử $\mu_\alpha$ là $m_\alpha$. Trên $K(\alpha)$, với cơ sở $1, \alpha, \dots, \alpha^{n-1}$, ma trận của $\mu_\alpha$ là [[companion-matrix|ma trận đồng hành]] $C(m_\alpha)$, và đa thức đặc trưng của nó là $m_\alpha$.
:::

::: proof
Với $f \in K[x]$, toán tử $f(\mu_\alpha)$ là $\mu_{f(\alpha)}$, vì $\mu_\alpha^k = \mu_{\alpha^k}$ và ánh xạ $\beta \mapsto \mu_\beta$ là $K$-tuyến tính. Mà $\mu_{f(\alpha)}$ gửi $1$ tới $f(\alpha)$, nên nó bằng không khi và chỉ khi $f(\alpha) = 0$. Vậy các đa thức triệt tiêu toán tử là các đa thức có nghiệm $\alpha$. Toán tử có một đa thức tối tiểu khác không vì $L$ hữu hạn chiều, nên $\alpha$ đại số và hai phần tử sinh monic trùng nhau. Trên $K(\alpha)$, vectơ $1$ có các ảnh $\alpha, \alpha^2, \dots$ qua $\mu_\alpha$, nên $1$ sinh ra $K(\alpha)$ như một không gian con cyclic, và ma trận trong cơ sở $1, \alpha, \dots, \alpha^{n-1}$ là $C(m_\alpha)$ theo A2, @thm:rcf-cyclic-companion.
:::

::: lean prop:fext-operator-minpoly
:::

Với $\theta = \sqrt[3]{2}$, ảnh của $1, \theta, \theta^2$ là $\theta, \theta^2, 2$ (@fig:fext-companion), nên
$$ \mu_\theta = \begin{pmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad \det(xI - \mu_\theta) = x^3 - 2 . $$

::: figure fig:fext-companion {fig=a5-fext-companion width=0.85}
Phép nhân với $\theta = \sqrt[3]{2}$ trên cơ sở $1, \theta, \theta^2$ của $\mathbb{Q}(\theta)$. Bên trái: các vectơ cơ sở như các điểm, với một mũi tên từ mỗi vectơ tới ảnh của nó: $1 \mapsto \theta$, $\theta \mapsto \theta^2$, và $\theta^2 \mapsto 2$, tức là hai lần vectơ thứ nhất. Bên phải: ma trận, mà các cột là các ảnh. Đó là ma trận đồng hành của $x^3 - 2$.
:::

## Chuẩn và vết

::: definition def:fext-norm-trace (Chuẩn của mở rộng và vết của mở rộng)
Cho $L/K$ là một mở rộng hữu hạn và $\beta \in L$. **Chuẩn của mở rộng** tại $\beta$ là $N_{L/K}(\beta) = \det \mu_\beta$, và **vết của mở rộng** tại $\beta$ là $\operatorname{Tr}_{L/K}(\beta) = \operatorname{tr} \mu_\beta$. Ta cũng gọi $N_{L/K}$ là chuẩn từ $L$ xuống $K$.
:::

::: lean def:fext-norm-trace
:::

Định thức và vết không phụ thuộc vào cơ sở, nên chuẩn và vết được định nghĩa tốt, và chúng nằm trong $K$. Khi các trường đã rõ, ta viết $N$ và $\operatorname{Tr}$.

::: proposition prop:fext-norm-multiplicative (Các quy tắc cho chuẩn và vết)
Cho $L/K$ là một mở rộng hữu hạn bậc $n$, cho $\beta, \gamma \in L$ và $c \in K$.

1. $N(\beta\gamma) = N(\beta)N(\gamma)$ và $\operatorname{Tr}(\beta + \gamma) = \operatorname{Tr}(\beta) + \operatorname{Tr}(\gamma)$.
2. $N(c) = c^n$ và $\operatorname{Tr}(c) = nc$.
3. $N(\beta) \neq 0$ khi và chỉ khi $\beta \neq 0$.
4. Nếu $L = K(\alpha)$ và $m_\alpha = x^n + a_{n-1}x^{n-1} + \dots + a_0$, thì $N(\alpha) = (-1)^n a_0$ và $\operatorname{Tr}(\alpha) = -a_{n-1}$.
:::

::: proof
1. $\mu_{\beta\gamma} = \mu_\beta \circ \mu_\gamma$ và $\mu_{\beta + \gamma} = \mu_\beta + \mu_\gamma$. Định thức có tính nhân và vết có tính cộng.
2. $\mu_c$ là $c$ lần ánh xạ đồng nhất của một không gian có số chiều $n$.
3. Nếu $\beta \neq 0$, thì $\mu_{\beta^{-1}}$ là một nghịch đảo của $\mu_\beta$, nên $\det \mu_\beta \neq 0$. Và $\mu_0 = 0$.
4. Theo @prop:fext-operator-minpoly, đa thức đặc trưng $\det(xI - \mu_\alpha)$ là $m_\alpha$. Hạng tử tự do của nó là $\det(-\mu_\alpha) = (-1)^n N(\alpha)$, và hệ số của $x^{n-1}$ của nó là $-\operatorname{tr} \mu_\alpha$.
:::

::: lean prop:fext-norm-multiplicative
:::

::: example ex:fext-norms (Chuẩn và vết)
1. Trong $\mathbb{Q}(\sqrt d)$ với $d$ không phải là một số chính phương, ma trận của $\mu_{a + b\sqrt d}$ trên cơ sở $1, \sqrt d$ có các cột $(a, b)$ và $(bd, a)$. Vậy $N(a + b\sqrt d) = a^2 - db^2$, tức là [[ring-norm|chuẩn]] của A4, và $\operatorname{Tr}(a + b\sqrt d) = 2a$.
2. Trong $\mathbb{Q}(\sqrt[3]{2})$, $m_\theta = x^3 - 2$ cho $N(\theta) = 2$ và $\operatorname{Tr}(\theta) = 0$. Phần tử $1 + \theta$ có đa thức tối tiểu $(x - 1)^3 - 2 = x^3 - 3x^2 + 3x - 3$, nên $N(1 + \theta) = 3$ và $\operatorname{Tr}(1 + \theta) = 3$. Số 3 ở mẫu số của @ex:fext-inverse-cbrt2 chính là chuẩn này.
3. Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, chuẩn của $1 + \sqrt 2 + \sqrt 3$ là $-8$, tích của bốn số $1 \pm \sqrt 2 \pm \sqrt 3$. @exr:fext-norm-conjugates chỉ ra vì sao chuẩn là một tích như vậy.
4. Trong $\mathbb{F}_4/\mathbb{F}_2$, $m_\alpha = x^2 + x + 1$ cho $N(\alpha) = 1$ và $\operatorname{Tr}(\alpha) = 1$.
:::

Chuẩn giải thích các mẫu số của các nghịch đảo. Theo định lý Cayley-Hamilton, đa thức đặc trưng $\chi$ của $\mu_\beta$ triệt tiêu nó, và $\chi(0) = (-1)^n N(\beta)$. Vậy $\beta^{-1}$ là một đa thức theo $\beta$ chia cho $N(\beta)$. Hàm `Inv` của gói dùng đa thức tối tiểu của $\beta$ theo cùng cách đó. Các hàm `Norm` và `Trace` dựng ma trận như dưới đây, rồi tính định thức và vết của nó với các số hữu tỉ chính xác.

::: algorithm alg:fext-norm-trace (Chuẩn và vết qua ma trận của phép nhân)
1. với mỗi vectơ cơ sở $b_j$ của $L$ trên $K$
2. | tính $\beta b_j$, và viết các tọa độ của nó thành cột $j$ của một ma trận $M$
3. trả về $\det M$, bằng phép khử Gauss, và $\operatorname{tr} M$
:::

```go file=examples/A5/numfield/numfield.go region=matrix
for j := 0; j < a.dim; j++ {
    b := a.Zero()
    b[j].SetInt64(1)
    c := a.Mul(u, b)
    for i := range m {
        m[i][j] = c[i]
    }
}
```

Các phép thử của gói kiểm tra $N(1 + \sqrt[3]{2}) = 3$, $\operatorname{Tr}(\sqrt[3]{2}) = 0$ và $N(1 + \sqrt 2 + \sqrt 3) = -8$, và chúng kiểm tra quy tắc 1 của @prop:fext-norm-multiplicative trên hai phần tử mẫu của $\mathbb{Q}(\sqrt 2, \sqrt 3)$. Chúng cũng kiểm tra rằng $N(a + b\sqrt d) = a^2 - db^2$ với năm giá trị của $d$.

::: pitfall pit:fext-norm-depends (Chuẩn phụ thuộc vào cả hai trường)
Chuẩn của $\sqrt 2$ từ $\mathbb{Q}(\sqrt 2)$ xuống $\mathbb{Q}$ là $-2$, nhưng từ $\mathbb{Q}(\sqrt 2, \sqrt 3)$ xuống $\mathbb{Q}$ nó là $4$, và từ $\mathbb{Q}(\sqrt 2)$ xuống chính nó thì nó là $\sqrt 2$. Hãy luôn viết hai trường của chuẩn khi có nhiều hơn hai trường tham gia.
:::

::: check chk:fext-compute
1. Trong $\mathbb{Q}(\sqrt[3]{2})$, viết $(1 + \theta)^2$ và $\theta^4$ theo cơ sở $1, \theta, \theta^2$.
2. Tính $N(\theta^2)$ và $\operatorname{Tr}(\theta^2)$ với $\theta = \sqrt[3]{2}$.
3. Trong $\mathbb{Q}(i)$, tính $N(3 + 4i)$. Tìm một phần tử $\beta$ với $\beta^2 = 3 + 4i$, và kiểm tra rằng $N(\beta)^2 = N(3 + 4i)$.
:::
