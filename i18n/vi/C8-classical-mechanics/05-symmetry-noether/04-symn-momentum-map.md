---
title: "Các ánh xạ động lượng"
source: content/C8-classical-mechanics/05-symmetry-noether/04-symn-momentum-map.md
source_hash: "a7d499ab"
translator: agent
reviewed_by: ""
---

Các phép quay của không gian có ba trục độc lập, nên chúng cho ba tích phân. Một [[lie-group|nhóm Lie]] $G$ có số chiều $d$ cho $d$ tích phân. Chúng là các thành phần của một ánh xạ có giá trị trong một không gian vectơ có số chiều $d$ [@marsdenratiu1999, Chapters 11 and 12; @arnold1989, Appendix 5].

## Định nghĩa

Cho $G$ tác động trơn lên $Q$ từ bên trái. Với $\xi$ trong [[lie-algebra-of-group|đại số Lie]] $\mathfrak{g}$, đặt $\xi_Q$ là phần tử sinh vô cùng bé
$$ \xi_Q(p) = \frac{d}{ds}\Big|_{s=0} \exp(s\xi) \cdot p , $$ {#eq:symn-xi-q}
mà G4 viết là $V_\xi$ (@eq:lgp-generator). Nó là ảnh của $\xi$ qua đạo hàm tại $e$ của ánh xạ $g \mapsto g \cdot p$, nên nó tuyến tính theo $\xi$. Ta nói rằng $G$ giữ nguyên $L$ nếu mỗi ánh xạ $p \mapsto g \cdot p$ là một đối xứng của $(Q, L)$.

::: definition def:symn-momentum-map (Ánh xạ động lượng)
Tác động này có **ánh xạ động lượng** là ánh xạ $J \colon TQ \to \mathfrak{g}^*$ vào [[dual-space|không gian đối ngẫu]] của $\mathfrak{g}$ với
$$ \langle J(p, v), \xi\rangle = \Bigl\langle\frac{\partial L}{\partial v}(p, v), \xi_Q(p)\Bigr\rangle , \qquad \xi \in \mathfrak{g} . $$ {#eq:symn-momentum-map}
:::

::: lean def:symn-momentum-map
:::

Với mỗi $\xi$, số $\langle J, \xi\rangle$ là hàm $I_{\xi_Q}$ của @def:symn-noether-integral. Định nghĩa không cần $G$ giữ nguyên $L$. Định lý tiếp theo thì cần.

::: theorem thm:symn-momentum-map (Ánh xạ động lượng không đổi trên các chuyển động)
Cho $G$ tác động lên $Q$ và giữ nguyên $L$. Khi đó $J$ không đổi dọc theo mỗi chuyển động của $(Q, L)$. Nếu $L$ không phụ thuộc vào $t$ và $W$ khả nghịch trên $TQ$, thì mỗi thành phần của $J$ trong một cơ sở của $\mathfrak{g}^*$ là một tích phân đầu.
:::

::: proof
Cố định $\xi \in \mathfrak{g}$. Theo @thm:lgp-exponential, $s \mapsto \exp(s\xi)$ là một nhóm con một tham số của $G$. Vậy $h_s(p) = \exp(s\xi) \cdot p$ là một nhóm một tham số các đối xứng với phần tử sinh $\xi_Q$. Theo @thm:symn-noether, $\langle J, \xi\rangle$ không đổi dọc theo mỗi chuyển động. Điều này đúng với mọi $\xi$ trong một cơ sở của $\mathfrak{g}$, và các số này xác định $J$.
:::

::: lean thm:symn-momentum-map
:::

::: example ex:symn-so2 (Các phép quay của mặt phẳng)
Cho $G = SO(2)$ tác động lên $Q = \mathbb{R}^2$ bằng các phép quay, và cho $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\lvert\mathbf{x}\rvert)$ với $U(\lvert\mathbf{x}\rvert)$ trơn. Đại số Lie có số chiều $1$. Phần tử $\xi$ của nó là phép quay với tốc độ $\xi$, nên $\exp(s\xi)$ là phép quay một góc $s\xi$ và
$$ \xi_Q(\mathbf{x}) = \xi\,(-x_2, x_1) . $$
Với $\partial L/\partial\mathbf{v} = m\mathbf{v}$, ánh xạ động lượng là
$$ \langle J(\mathbf{x}, \mathbf{v}), \xi\rangle = \xi\,m(x_1v_2 - x_2v_1) . $$ {#eq:symn-so2}
Vậy $J$ là mômen động lượng, khi ta đồng nhất $\mathfrak{g}^*$ với $\mathbb{R}$. Tại gốc tọa độ mọi $\xi_Q$ bằng $0$, và $J = 0$ ở đó. Góc cực không có giá trị tại gốc tọa độ, nhưng $J$ xác định trên cả $TQ$.
:::

## J thay đổi thế nào dưới nhóm

Nếu bạn quay một chuyển động, mômen động lượng của nó quay theo. Với một nhóm tổng quát, phát biểu này cần tác động của $G$ lên chính đại số Lie của nó. Với $g \in G$, đặt $\mathrm{Ad}_g \colon \mathfrak{g} \to \mathfrak{g}$ là đạo hàm tại $e$ của $h \mapsto ghg^{-1}$. Với một nhóm ma trận, $\mathrm{Ad}_g\xi = g\xi g^{-1}$. Nhóm tác động lên $\mathfrak{g}^*$ từ bên trái bởi $(g \cdot \mu)(\xi) = \mu(\mathrm{Ad}_{g^{-1}}\xi)$. Cần có nghịch đảo để được một tác động trái.

::: proposition prop:symn-equivariance (Ánh xạ động lượng đi theo tác động)
Cho $G$ tác động lên $Q$ và giữ nguyên $L$, và đặt $g \cdot (p, v)$ là nâng tiếp xúc của $p \mapsto g \cdot p$. Khi đó
$$ \langle J(g \cdot (p, v)), \xi\rangle = \langle J(p, v), \mathrm{Ad}_{g^{-1}}\xi\rangle , \qquad g \in G , \ \xi \in \mathfrak{g} . $$ {#eq:symn-equivariance}
:::

::: lean prop:symn-equivariance
:::

Nói bằng lời: trước hết tác động lên trạng thái bằng $g$ rồi lấy $J$, hoặc trước hết lấy $J$ rồi tác động bằng $g$ lên $\mathfrak{g}^*$. Kết quả là như nhau. Bạn chứng minh điều này trong @exr:symn-equivariance. Với một nhóm giao hoán, $\mathrm{Ad}_g$ là ánh xạ đồng nhất, và $J$ không thay đổi chút nào. Đây là trường hợp trong @ex:symn-so2.

::: proposition prop:symn-so3 (Ánh xạ động lượng của các phép quay là mômen động lượng)
Cho $Q$ là một tập mở của $(\mathbb{R}^3)^N$ được giữ nguyên bởi $R \cdot (\mathbf{x}_1, \dots, \mathbf{x}_N) = (R\mathbf{x}_1, \dots, R\mathbf{x}_N)$, $R \in SO(3)$. Cho $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x})$. Đồng nhất $\mathfrak{so}(3)$ với $\mathbb{R}^3$ bằng $\mathbf{w} \mapsto \hat{\mathbf{w}}$, và đối ngẫu của nó với $\mathbb{R}^3$ bằng tích vô hướng. Khi đó
$$ J(\mathbf{x}, \mathbf{v}) = \mathbf{M} = \sum_i m_i\,\mathbf{x}_i \times \mathbf{v}_i , \qquad \mathbf{M}(R\mathbf{x}, R\mathbf{v}) = R\,\mathbf{M}(\mathbf{x}, \mathbf{v}) . $$ {#eq:symn-so3}
Nếu $U(R\mathbf{x}) = U(\mathbf{x})$ với mọi $R$, thì $\mathbf{M}$ không đổi dọc theo mỗi chuyển động.
:::

::: proof
Theo @prop:lgp-so3-cross, $\mathbf{w} \mapsto \hat{\mathbf{w}}$ với $\hat{\mathbf{w}}\mathbf{x} = \mathbf{w} \times \mathbf{x}$ là một đẳng cấu từ $\mathbb{R}^3$ lên $\mathfrak{so}(3)$. Vậy phần tử sinh của $\xi = \hat{\mathbf{w}}$ là $\xi_Q(\mathbf{x}) = (\mathbf{w} \times \mathbf{x}_i)_i$. Đối vectơ $\partial L/\partial v$ là $(m_i\mathbf{v}_i)_i$. Như trong @ex:symn-shift-rotation,
$$ \langle J, \hat{\mathbf{w}}\rangle = \sum_i m_i\mathbf{v}_i \cdot (\mathbf{w} \times \mathbf{x}_i) = \mathbf{w} \cdot \mathbf{M} . $$
Đây là công thức thứ nhất. Công thức thứ hai đúng vì $(R\mathbf{a}) \times (R\mathbf{b}) = R(\mathbf{a} \times \mathbf{b})$ với $R \in SO(3)$. Nếu $U$ bất biến, thì $SO(3)$ giữ nguyên $L$, và @thm:symn-momentum-map cho khẳng định cuối cùng.
:::

::: lean prop:symn-so3
:::

Công thức thứ hai khớp với @eq:symn-equivariance. Với các ma trận, $R^{-1}\hat{\mathbf{w}}R$ là ma trận có mũ của $R^{-1}\mathbf{w}$, và $\mathbf{M} \cdot R^{-1}\mathbf{w} = R\mathbf{M} \cdot \mathbf{w}$. Mệnh đề này cũng giải thích vì sao một mômen động lượng chỉ là một vectơ trong số chiều $3$. Trong $\mathbb{R}^n$ nó là một phần tử của đối ngẫu của $\mathfrak{so}(n)$, có số chiều $n(n-1)/2$.

## Mười tích phân

Bây giờ lấy cả nhóm Galileo. Nó có số chiều $10$ (@eq:nwtn-galilean): ba phép tịnh tiến, ba phép quay, một phép tịnh tiến thời gian và ba chuyển động đều.

::: proposition prop:symn-ten-integrals (Mười tích phân của $N$ điểm)
Cho $Q \subseteq (\mathbb{R}^3)^N$ là tập các vị trí không có va chạm. Cho $U \colon Q \to \mathbb{R}$ trơn và cho các lực là $\mathbf{F}_i = -\partial U/\partial\mathbf{x}_i$.

1. Nếu định luật bất biến Galileo (@prop:nwtn-galilean-invariance), thì $U(R\mathbf{x}_1 + \mathbf{b}, \dots, R\mathbf{x}_N + \mathbf{b}) = U(\mathbf{x}_1, \dots, \mathbf{x}_N)$ với mọi $R \in SO(3)$ và $\mathbf{b} \in \mathbb{R}^3$.
2. Nếu $U$ có tính chất này, thì các thành phần của $\mathbf{P}$ và $\mathbf{M}$ và năng lượng $E = T + U$ không đổi dọc theo mỗi chuyển động. Chúng là bảy hàm trên $TQ$.
3. Ba thành phần của $\mathbf{K} = m\mathbf{X} - t\mathbf{P}$ cũng không đổi dọc theo mỗi chuyển động, trong đó $m = \sum_i m_i$ và $\mathbf{X}$ là khối tâm. Chúng phụ thuộc vào $t$, và $\mathbf{K} = m\mathbf{X}(0)$.
:::

::: lean prop:symn-ten-integrals
:::

Bạn chứng minh điều này trong @exr:symn-ten-integrals. Các chuyển động đều cho $\mathbf{K}$, như @prop:symn-boost sẽ chỉ ra. Giả thiết ở đây là có một thế năng. Với các lực không có thế năng ta vẫn có một phần của kết quả. Nếu các lực đi theo từng cặp $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, thì $\mathbf{P}$ và $\mathbf{K}$ không đổi (@prop:nwtn-momentum). Nếu mỗi $\mathbf{F}_{ij}$ còn hướng dọc theo đường thẳng qua hai điểm, thì $\mathbf{M}$ không đổi, vì các mômen lực của một cặp cộng lại thành $(\mathbf{x}_i - \mathbf{x}_j) \times \mathbf{F}_{ij} = \mathbf{0}$. Năng lượng cần nhiều hơn: ma sát giữa hai điểm dọc theo đường nối chúng giữ nguyên $\mathbf{P}$, $\mathbf{K}$ và $\mathbf{M}$, nhưng $E$ giảm.

::: algorithm alg:symn-integrals (Mười tích phân của $N$ điểm)
1. đầu vào: các khối lượng $m_i > 0$, các vị trí phân biệt $\mathbf{x}_i$, các vận tốc $\mathbf{v}_i$, thời gian $t$, và thế năng $u_{ij}(r)$ của mỗi cặp, xác định với $r > 0$
2. đặt $\mathbf{P} = \mathbf{M} = \mathbf{K} = \mathbf{0}$ và $E = 0$
3. với $i = 1, \dots, N$:
4. $\quad$ đặt $\mathbf{q} = m_i\mathbf{v}_i$
5. $\quad$ cộng $\mathbf{q}$ vào $\mathbf{P}$, $\mathbf{x}_i \times \mathbf{q}$ vào $\mathbf{M}$, $m_i\mathbf{x}_i$ vào $\mathbf{K}$ và $\frac12\mathbf{q} \cdot \mathbf{v}_i$ vào $E$
6. $\quad$ với mỗi $j < i$ cộng $u_{ij}(\lvert\mathbf{x}_i - \mathbf{x}_j\rvert)$ vào $E$
7. trả về $\mathbf{P}$, $\mathbf{M}$, $\mathbf{K} - t\mathbf{P}$ và $E$
:::

Gói Go `examples/C8/noether` có thuật toán này. Trong mã, `l` là $\mathbf{M}$, `k` là $\mathbf{K}$, và `u` là thế năng của cặp.

```go file=examples/C8/noether/noether.go region=integrals
for i := range m {
    q := v[i].Scale(m[i])
    p = p.Add(q)
    l = l.Add(x[i].Cross(q))
    k = k.Add(x[i].Scale(m[i]))
    e += q.Dot(v[i]) / 2
    for j := 0; j < i; j++ {
        e += u(i, j, x[i].Add(x[j].Scale(-1)).Norm())
    }
}
return p, l, k.Add(p.Scale(-t)), e
```

::: example ex:symn-three-bodies (Mười tích phân của ba vật)
Ba vật hút nhau với $u_{ij} = -m_im_j/r$. Tại $t = 0$ cho

| Vật | $m_i$ | $\mathbf{x}_i$ | $\mathbf{v}_i$ |
| --- | --- | --- | --- |
| 1 | $3$ | $(0, 0, 0)$ | $(0, 0, 0)$ |
| 2 | $2$ | $(2, 1, 0)$ | $(-1, 1, 0)$ |
| 3 | $1$ | $(-1, 2, 1)$ | $(-1, 0, 1)$ |

Khi đó $\mathbf{P} = (-2, 2, 0) + (-1, 0, 1) = (-3, 2, 1)$ và $\mathbf{M} = (0, 0, 6) + (2, 0, 2) = (2, 0, 8)$. Tiếp theo $\mathbf{K} = (4, 2, 0) + (-1, 2, 1) = (3, 4, 1)$. Năng lượng là
$$ E = 3 - \frac{6}{\sqrt5} - \frac{3}{\sqrt6} - \frac{2}{\sqrt{11}} = -1.51105 . $$
Khối tâm chuyển động trên đường thẳng $\mathbf{X}(t) = \frac16(3, 4, 1) + \frac t6(-3, 2, 1)$. @fig:symn-three-body cho thấy chuyển động đến $t = 5$, được tính bằng phương pháp Runge-Kutta. Động lượng toàn phần không đổi, sai khác sai số làm tròn.
:::

::: figure fig:symn-three-body {fig=c8-symn-three-body width=0.85}
Ba vật của @ex:symn-three-bodies, nhìn dọc theo trục $z$, với $0 \le t \le 5$. Các đường đi uốn quanh nhau. Khối tâm của chúng (đứt nét) chuyển động trên một đường thẳng, và các vạch trên đó cách đều nhau về thời gian.
:::

Vì sao động lượng thì chính xác còn năng lượng thì không? Mỗi giai đoạn của một phương pháp Runge-Kutta cộng các vận tốc và các lực lại, và các lực cộng lại thành $\mathbf{0}$. Vậy phương pháp giữ nguyên mọi tích phân tuyến tính. Mômen động lượng và năng lượng không tuyến tính, và phương pháp mắc một sai số ở chúng mà bạn đo trong @exr:symn-three-bodies.

::: check chk:symn-momentum-map
1. Nhóm $\mathbb{R}^2$ tác động lên mặt phẳng bằng các phép tịnh tiến. Hãy tìm ánh xạ động lượng với $L = \frac12m\lvert\mathbf{v}\rvert^2$.
2. Cho $\mathbf{M} = (0, 0, 2)$ với một trạng thái. Quay trạng thái $90$ độ quanh trục $x$, với $\mathbf{e}_2 \mapsto \mathbf{e}_3$. Hãy tìm $\mathbf{M}$ mới.
3. Ba vật chuyển động trong trường của một mặt trời cố định tại gốc tọa độ, và hút nhau. Những đại lượng nào trong mười đại lượng vẫn không đổi?
:::
