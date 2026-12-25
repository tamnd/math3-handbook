---
title: "Phạm trù đồng luân là tam giác"
source: content/A10-homological-algebra/11-triangulated-categories/03-tria-homotopy-category.md
source_hash: "ec6eaebb"
translator: agent
reviewed_by: ""
---

## Định lý

Cho $\mathcal{A}$ là một phạm trù cộng tính. Trong $\mathsf{K}(\mathcal{A})$, ta gọi một tam giác là phân biệt nếu nó đẳng cấu, trong $\mathsf{K}(\mathcal{A})$, với một tam giác nón
$$ A \xrightarrow{\ f\ } B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] $$
như trong @eq:lexh-triangle.

::: theorem thm:tria-homotopy-category (Phạm trù đồng luân)
Với phép dịch chuyển của các phức và các tam giác phân biệt này, $\mathsf{K}(\mathcal{A})$ là một phạm trù tam giác. Điều tương tự đúng với $\mathsf{K}^+(\mathcal{A})$, $\mathsf{K}^-(\mathcal{A})$ và $\mathsf{K}^b(\mathcal{A})$.
:::

::: proof
*TR1.* Lớp này đóng dưới đẳng cấu, và mỗi cấu xạ có một tam giác nón. Theo @ex:lexh-cones, $\operatorname{cone}(1_A)$ là co rút được, nên tam giác nón của $1_A$ đẳng cấu với $A \xrightarrow{1} A \to 0 \to A[1]$.

*TR2.* Nếu $(u, v, w)$ đẳng cấu với một tam giác nón, thì $(v, w, -u[1])$ đẳng cấu với phép xoay của tam giác nón đó, và phép xoay này là phân biệt theo @thm:lexh-rotation. Ngược lại, cho $(v, w, -u[1])$ là phân biệt. Ta xoay nó thêm hai lần, và $(-u[1], -v[1], -w[1])$ là phân biệt. Vậy có một đẳng cấu $(a, b, c)$ từ tam giác này đến một tam giác nón $(g, \iota, \pi)$. Khi đó $(a, b, -c)$ là một đẳng cấu từ $(u[1], v[1], w[1])$ đến $(-g, \iota, \pi)$. Dịch chuyển nó đi $-1$. Vì $\operatorname{cone}(g)[-1] = \operatorname{cone}(-g[-1])$, với cùng $\iota$ và $\pi$, tam giác $(u, v, w)$ đẳng cấu với tam giác nón của $-g[-1]$.

*TR3.* Chỉ cần xét hai tam giác nón, của $f\colon A \to B$ và $f'\colon A' \to B'$. Cho $bf - f'a = ds + sd$ với $s^i\colon A^i \to B'^{i-1}$. Đặt
$$ c(x, y) = (ax,\ by + sx) . $$ {#eq:tria-fill}
Khi đó $cd(x, y) - dc(x, y) = (0,\ bfx - sdx - f'ax - dsx) = 0$, nên $c$ là một cấu xạ phức. Ta cũng có $c\iota = \iota' b$ và $\pi' c = a[1]\pi$.

*TR4.* Chúng ta chỉ dùng TR1 đến TR3 cho @prop:tria-five. Theo chứng minh của nó, ba tam giác trong @eq:tria-three đẳng cấu với các tam giác nón, với cấu xạ đồng nhất trên hai vật đầu tiên. Vậy cho $u\colon X \to Y$ và $v\colon Y \to Z$ là các cấu xạ phức, với $P = \operatorname{cone}(u)$, $R = \operatorname{cone}(vu)$ và $Q = \operatorname{cone}(v)$. Đặt
$$ f(x, y) = (x,\ vy), \qquad g(x, z) = (ux,\ z) . $$ {#eq:tria-octahedron-maps}
Cả hai giao hoán với các vi phân. Bốn phương trình của @eq:tria-octahedron đúng với các cấu xạ phức. Ánh xạ thứ ba là $h = i[1]q\colon Q \to P[1]$, với $h(y, z) = (0, y)$.

Ta so sánh $(f, g, h)$ với tam giác nón $(f, \iota, \pi)$ của $f$. Phức $\operatorname{cone}(f)$ có các phần tử $(x', y', x, z)$, trong đó $(x', y')$ đến từ $P[1]$ và $(x, z)$ đến từ $R$. Vi phân của nó là
$$ d(x', y', x, z) = \bigl(dx',\ -ux' - dy',\ x' - dx,\ vy' + vux + dz\bigr) . $$
Đặt
$$ \psi(x', y', x, z) = (y' + ux,\ z), \qquad \sigma(y, z) = (0, y, 0, z) . $$ {#eq:tria-octahedron-inverse}
Khi đó $\psi$ và $\sigma$ là các cấu xạ phức giữa $\operatorname{cone}(f)$ và $Q$. Với $\psi$, cả $\psi d$ và $d\psi$ cho $(-dy' - udx,\ vy' + vux + dz)$. Với $\sigma$, cả $\sigma d$ và $d\sigma$ cho $(0, -dy, 0, vy + dz)$. Ta có $\psi\sigma = 1$. Với $H(x', y', x, z) = (x, 0, 0, 0)$, ta được
$$ \begin{aligned} (dH + Hd)(x', y', x, z) &= (dx,\ -ux,\ x,\ 0) + (x' - dx,\ 0,\ 0,\ 0) \\ &= (x', -ux, x, 0) = (1 - \sigma\psi)(x', y', x, z) . \end{aligned} $$
Vậy $\psi$ là một tương đương đồng luân. Cuối cùng, $\psi\iota = g$ và $\pi\sigma = h$. Vậy $(1, 1, \psi)$ là một đẳng cấu từ tam giác nón của $f$ đến $(f, g, h)$ trong $\mathsf{K}(\mathcal{A})$.

Một nón của các phức bị chặn thì bị chặn ở cùng phía, nên chứng minh đúng với ba phạm trù con.
:::

::: lean thm:tria-homotopy-category
:::

Hình bát diện đúng cho các phức với các phương trình nghiêm ngặt. Chỉ bước cuối cùng cần một đồng luân.

## Hai ví dụ

::: example ex:tria-octahedron (Phép nhân với 2 và với 3)
Cho $u = 2$ và $v = 3$ trên $\mathbb{Z}$ ở bậc $0$. Các vật thứ ba là các phức $P_n = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ ở các bậc $-1$ và $0$, với $n = 2$, $3$ và $6$. Theo @eq:tria-octahedron-maps, với thành phần ở bậc $-1$ đứng trước,
$$ P_2 \xrightarrow{\ f = (1, 3)\ } P_6 \xrightarrow{\ g = (2, 1)\ } P_3 \xrightarrow{\ h\ } P_2[1] . $$
Trên $H^0$, đây là $0 \to \mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/6 \to \mathbb{Z}/3 \to 0$. Ánh xạ $h$ là $1$ từ $P_3^{-1} = \mathbb{Z}$ đến $P_2^0 = \mathbb{Z}$. Một đồng luân từ $0$ đến $h$ là một cặp số nguyên với $h = 3s^0 - 2s^{-1}$, và $s^0 = s^{-1} = 1$ dùng được. Vậy $h = 0$ trong $\mathsf{K}(\mathsf{Ab})$, và $P_6 \cong P_2 \oplus P_3$ theo @prop:tria-mono-splits. Đây là $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$.

Với $u = v = 2$, điều kiện là $1 = 2s^0 - 2s^{-1}$, và nó không có nghiệm. Vậy $h \neq 0$, và $P_4$ không là $P_2 \oplus P_2$.
:::

::: example ex:tria-vector-spaces (Các không gian vectơ, với phép dịch chuyển là đồng nhất)
Cho $k$ là một trường, $\mathcal{T} = \mathsf{Vect}_k$, và $X[1] = X$. Gọi $X \xrightarrow{u} Y \xrightarrow{v} Z \xrightarrow{w} X$ là phân biệt nếu nó khớp tại $Y$, tại $Z$ và tại $X$. Đây là một phạm trù tam giác.

Để thấy điều này, lấy các *phức tuần hoàn*: các không gian $C$ với một ánh xạ $d\colon C \to C$ và $d^2 = 0$. Phép dịch chuyển là $(C, -d)$, và các đồng luân là $ds + sd$. Không dấu nào trong chứng minh ở trên phụ thuộc vào một bậc, nên các phức tuần hoàn cũng cho một phạm trù tam giác. Mỗi $C$ là tổng của $H(C) = \ker d/\operatorname{im} d$ và một phức co rút được. Vậy $H$ là một tương đương đến $\mathsf{Vect}_k$, và phép dịch chuyển trở thành đồng nhất. Nón của $u\colon X \to Y$ có đối đồng điều $\ker u \oplus \operatorname{coker} u$. Các tam giác khớp trên $u$ là các tam giác đẳng cấu với $X \to Y \to \operatorname{coker} u \oplus \ker u \to X$.
:::

Các vật của ví dụ thứ hai không chứa phức nào. Một phạm trù tam giác là một phạm trù với cấu trúc bổ sung, và cấu trúc này không nhớ nó đến từ đâu. Phạm trù của @exr:tria-no-model hoàn toàn không đến từ các phức.

## Ba nón

::: algorithm alg:tria-octahedron (Tam giác thứ tư)
Đầu vào: các phức bị chặn $X$, $Y$, $Z$ các không gian vectơ trên $\mathbb{F}_p$, với các ma trận của $u$ và $v$. Đầu ra: tam giác $(f, g, h)$, và các cấu xạ so sánh nó với tam giác nón của $f$.

1. Lập $P$, $R$ và $Q$ bằng @alg:lexh-cone.
2. Viết $f$, $g$ và $h$ dưới dạng ma trận khối, từ @eq:tria-octahedron-maps.
3. Lập $\operatorname{cone}(f)$, và viết $\psi$, $\sigma$ và $H$ dưới dạng ma trận khối.
:::

```go file=examples/A10/tria/octahedron.go region=octahedron
    o.F = func(i int) Matrix { // (x, y) -> (x, vy)
        return blocks([]int{X(i + 1), Z(i)}, []int{X(i + 1), Y(i)},
            one(X(i+1)), nil,
            nil, v(i))
    }
    o.G = func(i int) Matrix { // (x, z) -> (ux, z)
        return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 1), Z(i)},
            u(i+1), nil,
            nil, one(Z(i)))
    }
    o.H = func(i int) Matrix { // (y, z) -> (0, y)
        return blocks([]int{X(i + 2), Y(i + 1)}, []int{Y(i + 1), Z(i)},
            nil, nil,
            one(Y(i+1)), nil)
    }
    o.C = lexh.Cone(o.P, o.R, o.F)
    o.Psi = func(i int) Matrix { // (x', y', x, z) -> (y' + ux, z)
        return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 2), Y(i + 1), X(i + 1), Z(i)},
            nil, one(Y(i+1)), u(i+1), nil,
            nil, nil, nil, one(Z(i)))
    }
```

Bài kiểm thử lấy $500$ cặp ngẫu nhiên $(u, v)$. Nó kiểm tra rằng mọi ánh xạ là cấu xạ phức, các phương trình @eq:tria-octahedron, và $1 - \sigma\psi = dH + Hd$.

::: check chk:tria-homotopy-category
1. Trong TR3, cho $bf = f'a$ như các cấu xạ phức. Chứng minh cho $c$ nào với $s = 0$, và các cách chọn $s$ khác thay đổi nó như thế nào?
2. Tìm $f$, $g$ và $h$ với $u = 1$ và $v$ tùy ý.
3. Với các $m$ và $n$ nào thay cho $2$ và $3$ ta có $h = 0$ trong @ex:tria-octahedron?
:::
