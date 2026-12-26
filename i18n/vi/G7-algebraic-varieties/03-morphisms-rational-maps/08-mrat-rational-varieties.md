---
title: "Đa tạp hữu tỉ"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/08-mrat-rational-varieties.md
source_hash: "2849f28b"
translator: agent
reviewed_by: ""
---

Các điểm của $\mathbb{P}^n$ dễ liệt kê. Nếu một đa tạp là song hữu tỉ với $\mathbb{P}^n$ thì gần như mọi điểm của nó có thể được liệt kê bằng $n$ tham số tự do, như với đường tròn.

::: definition def:mrat-rational-variety (Đa tạp hữu tỉ) {lean="none: Mathlib has no birational equivalence of quasi-projective varieties, so rational varieties have no statement there"}
Một đa tạp tựa xạ ảnh bất khả quy $X$ là một **đa tạp hữu tỉ** nếu nó song hữu tỉ với $\mathbb{P}^n$ với một $n \ge 0$ nào đó. Theo @cor:mrat-birational điều này có nghĩa là $k(X)$ là một mở rộng siêu việt thuần túy $k(t_1, \dots, t_n)$ của $k$.
:::

## Mặt bậc hai

Các đường thẳng đi qua một điểm của một đường tròn tìm ra mọi điểm khác. Với một mặt bậc hai trong không gian ta làm như vậy (@fig:mrat-projection).

::: proposition prop:mrat-quadric (Mặt bậc hai bất khả quy là hữu tỉ) {lean="none: Mathlib has no birational equivalence of quasi-projective varieties, so the rationality of a quadric has no statement there"}
Cho $\operatorname{char} k \ne 2$, và cho $X \subseteq \mathbb{P}^n$ là một mặt bậc hai hạng $r \ge 3$. Khi đó $X$ bất khả quy, và nó song hữu tỉ với $\mathbb{P}^{n - 1}$.
:::

::: proof
Theo @thm:pvar-quadrics dạng của $X$ không là tích của các dạng tuyến tính, vì $r \ge 3$. Vậy nó bất khả quy, nó sinh ra iđêan nguyên tố $I(X)$, và $X$ bất khả quy (@exr:pvar-irreducible-cone). Theo @thm:pvar-quadrics ta có thể giả sử rằng $X$ là tập không điểm của
$$ Q = x_0x_1 + g(x_2, \dots, x_n) , \qquad g \ne 0 , $$ {#eq:mrat-quadric}
vì một tổng của hai bình phương là một tích $x_0x_1$ trong các tọa độ thích hợp. Dạng $g$ có hạng $r - 2 \ge 1$. Mặt bậc hai chứa điểm $p = [1 : 0 : \dots : 0]$. Phép chiếu từ $p$ và nghịch đảo của nó là
$$ \begin{aligned} \pi &: X \dashrightarrow \mathbb{P}^{n - 1} , & [x_0 : x_1 : \dots : x_n] &\mapsto [x_1 : \dots : x_n] , \\ \rho &: \mathbb{P}^{n - 1} \dashrightarrow X , & [u_1 : \dots : u_n] &\mapsto [-g(u_2, \dots, u_n) : u_1^2 : u_1u_2 : \dots : u_1u_n] . \end{aligned} $$ {#eq:mrat-projection}
Điểm $\rho([u])$ nằm trên $X$, vì $-g(u) \cdot u_1^2 + g(u_1u_2, \dots, u_1u_n) = 0$. Trên tập mở $u_1 \ne 0$ ta có $\pi \circ \rho = \mathrm{id}$. Trên tập mở $x_1 \ne 0$ của $X$ ta có $-g(x_2, \dots, x_n) = x_0x_1$. Vậy $\rho(\pi([x])) = [x_0x_1 : x_1^2 : x_1x_2 : \dots : x_1x_n] = [x]$. Cả hai tập mở là khác rỗng, nên hai ánh xạ là các đẳng cấu giữa chúng.
:::

Chứng minh bao gồm cả các mặt bậc hai kỳ dị. Nếu $r \le n$ thì $X$ là một mặt nón, và $p$ là một điểm ngoài đỉnh của nó. Một mặt bậc hai hạng $1$ là một siêu phẳng được đếm hai lần, và một mặt bậc hai hạng $2$ là hợp của hai siêu phẳng.

::: figure fig:mrat-projection {fig=g7-mrat-projection width=0.62}
Một mặt cầu được chiếu từ điểm cao nhất $p$ của nó xuống một mặt phẳng. Đường thẳng đi qua $p$ và một điểm $u$ của mặt phẳng gặp mặt cầu tại thêm một điểm $\rho(u)$. Các đường thẳng đi qua $p$ tiếp xúc với mặt cầu song song với mặt phẳng, nên chúng không cho điểm nào của hình vẽ.
:::

Điều gì xảy ra ngoài các tập mở? Với mặt bậc hai $xw = yz$ trong $\mathbb{P}^3$ và điểm $p = [1 : 0 : 0 : 0]$ các ánh xạ là
$$ \pi([x : y : z : w]) = [y : z : w] , \qquad \rho([u : v : w]) = [uv : uw : vw : w^2] . $$ {#eq:mrat-segre-plane}
Hai đường thẳng $y = w = 0$ và $z = w = 0$ của mặt bậc hai đi qua $p$. Ánh xạ $\pi$ chuyển mọi điểm của đường thẳng thứ nhất trừ $p$ thành $[0 : 1 : 0]$, và mọi điểm như vậy của đường thẳng thứ hai thành $[1 : 0 : 0]$. Tại hai điểm này $\rho$ không xác định, vì bốn dạng của nó không có nhân tử chung và đều bằng $0$ ở đó (@exr:mrat-pgln). Tương tự $\pi$ không xác định tại $p$, vì nó có các giá trị hằng khác nhau trên hai đường thẳng. Mọi điểm khác của đường thẳng $w = 0$ trong mặt phẳng được chuyển thành $p$. Vậy một ánh xạ song hữu tỉ có thể co các đường cong thành các điểm, và nghịch đảo của nó làm điều đó với các đường cong khác.

Cách làm tổng quát cho một mặt bậc hai bắt đầu với một điểm $p$ và dùng các đường thẳng đi qua nó. Cho $B(p, v) = Q(p + v) - Q(p) - Q(v)$. Nếu $Q(p) = 0$ thì $Q(\lambda p + v) = \lambda B(p, v) + Q(v)$. Vậy điểm thứ hai trên đường thẳng đi qua $p$ và $v$ là
$$ B(p, v)\,v - Q(v)\,p . $$ {#eq:mrat-second-point}
Nếu $B(p, v) = 0$ và $Q(v) \ne 0$ thì đường thẳng tiếp xúc với mặt bậc hai tại $p$, và công thức lại cho $p$.

::: algorithm alg:mrat-param (Một mặt bậc hai từ một điểm của nó)
Đầu vào: một dạng $Q$ bậc $2$ với các hệ số trong $\mathbb{Z}$ hoặc $\mathbb{F}_m$ với $m$ nguyên tố, một điểm $p$ với $Q(p) = 0$, và một vectơ $v$ không là bội của $p$. Đầu ra: điểm thứ hai của mặt bậc hai trên đường thẳng đi qua $p$ và $v$.

1. Tính $Q(v)$ và $B(p, v) = Q(p + v) - Q(v)$.
2. Tính $B(p, v)\,v - Q(v)\,p$. Nếu kết quả là $0$ thì cả đường thẳng nằm trên mặt bậc hai, và không có câu trả lời.
3. Chia cho ước chung lớn nhất của các phần tử, hoặc trên $\mathbb{F}_m$ chia cho phần tử đầu tiên khác $0$.
:::

```go file=examples/G7/maps/maps.go region=second
b := make([]int, len(p))
for i := range p {
    b[i] = p[i] + v[i]
}
qv := q.At(v)
bpv := q.At(b) - qv // Q(p) = 0
for i := range p {
    b[i] = bpv*v[i] - qv*p[i]
}
return normal(b, m)
```

Với đường tròn $x^2 + y^2 - z^2$, điểm $p = (-1, 0, 1)$ và $v = (2, 1, 0)$ hàm trả về $(3, 4, 5)$ sai khác dấu, và $v = (3, 2, 0)$ cho $(5, 12, 13)$. @exr:mrat-quadric-f7 dùng thuật toán trên $\mathbb{F}_7$.

## Phép biến đổi Cremona bậc hai

::: proposition prop:mrat-cremona (Phép biến đổi Cremona bậc hai) {lean="none: thư viện này chỉ có đẳng thức của các vectơ tọa độ, chưa có ánh xạ hữu tỉ và miền xác định của nó"}
Ánh xạ hữu tỉ
$$ \kappa : \mathbb{P}^2 \dashrightarrow \mathbb{P}^2 , \qquad \kappa([x : y : z]) = [yz : xz : xy] $$ {#eq:mrat-cremona}
thỏa mãn $\kappa \circ \kappa = \mathrm{id}$, nên nó là song hữu tỉ. Miền xác định của nó là $\mathbb{P}^2$ bỏ đi ba điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[0 : 0 : 1]$.
:::

::: proof
Nếu $xyz \ne 0$ thì $\kappa([x : y : z]) = [\tfrac1x : \tfrac1y : \tfrac1z]$. Vậy $\kappa$ là nghịch đảo của chính nó trên tập này. Các dạng $yz, xz, xy$ chỉ có ba đỉnh làm không điểm chung, nên $\kappa$ xác định tại mọi điểm khác.

Giả sử $\kappa$ xác định tại $[0 : 0 : 1]$. Gần điểm này nó được cho bởi ba dạng $F_0, F_1, F_2$ cùng bậc, không cùng bằng $0$ tại điểm đó. Cả hai công thức cho cùng một ánh xạ, nên $F_0 \cdot xz = F_1 \cdot yz$ và $F_0 \cdot xy = F_2 \cdot yz$ với tư cách các dạng. Do đó $xF_0 = yF_1$ và $xF_0 = zF_2$. Vậy $F_0$ chia hết cho $y$ và cho $z$, $F_1$ cho $x$, và $F_2$ cho $x$. Cả ba bằng $0$ tại $[0 : 0 : 1]$, mâu thuẫn. Các đỉnh khác suy ra theo tính đối xứng.
:::

Ánh xạ $\kappa$ là **phép biến đổi Cremona bậc hai**. Nó chuyển mỗi cạnh của tam giác $xyz = 0$, bỏ đi các đỉnh của cạnh, thành đỉnh đối diện. Một đường thẳng $ax + by + cz = 0$ với $abc \ne 0$ được chuyển thành đường conic $ayz + bxz + cxy = 0$ đi qua ba đỉnh (@fig:mrat-cremona). Với một đường thẳng đi qua một đỉnh thì đường conic này tách ra, và chỉ một phần của nó là ảnh (@exr:mrat-cremona-line).

::: figure fig:mrat-cremona {fig=g7-mrat-cremona width=0.95}
Bên trái, ba đường thẳng, không đường nào đi qua một đỉnh của tam giác $xyz = 0$. Bên phải, các ảnh của chúng qua $\kappa$, ba đường conic đi qua ba đỉnh. Mỗi đường conic có màu của đường thẳng của nó. Hai đường thẳng gặp nhau tại một điểm, và các ảnh của chúng gặp nhau tại ảnh của điểm đó và tại các đỉnh.
:::

Một hợp của các ánh xạ cho bởi các dạng thường có một nhân tử chung. Với $\kappa \circ \kappa$ phép thế cho $[x^2yz : xy^2z : xyz^2]$, với nhân tử chung $xyz$. Chừng nào nhân tử đó còn ở đấy, công thức che giấu một phần của miền xác định.

::: algorithm alg:mrat-compose (Hợp của các ánh xạ hữu tỉ)
Đầu vào: các dạng $F_0, \dots, F_m$ cùng bậc theo $n + 1$ biến, và các dạng $G_0, \dots, G_l$ cùng bậc theo $m + 1$ biến. Đầu ra: các dạng không có nhân tử chung cho $G \circ F$, hoặc câu trả lời rằng mọi $G_i(F_0, \dots, F_m)$ bằng $0$.

1. Thế: $H_i = G_i(F_0, \dots, F_m)$. Nếu mọi $H_i$ bằng $0$ thì dừng.
2. Tính ước chung lớn nhất $D$ của mọi $H_i$. Trả về $H_0/D, \dots, H_l/D$.
:::

```go file=examples/G7/maps/maps.go region=compose
h := make(Map, len(g))
var d Poly
for i := range g {
    h[i] = g[i].Subst(f)
    d = Gcd(d, h[i])
}
if d.IsZero() {
    return nil, false // the image of f lies where g is not defined
}
for i := range h {
    h[i], _ = h[i].Div(d)
}
return h, true
```

Với $\mathbb{P}^n$ câu trả lời quyết định miền xác định: vì $S$ có tính phân tích duy nhất, miền xác định của ánh xạ là tập mà các dạng không có nhân tử chung không cùng triệt tiêu. Lập luận chính là lập luận mà ta đã dùng cho $\kappa$ (@exr:mrat-pgln).

## Các đường cong được phủ bởi một đường thẳng

Một đa tạp $X$ là *đơn hữu tỉ* nếu có một ánh xạ hữu tỉ trội $\mathbb{P}^n \dashrightarrow X$ với một $n$ nào đó. Với $n = 1$ điều này không tổng quát hơn hữu tỉ.

::: corollary cor:mrat-luroth (Các đường cong có một ánh xạ từ đường thẳng) {lean="none: Mathlib has Luroth's theorem only for fields, not for rational maps from P^1 to a variety"}
Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy không là một điểm. Nếu có một ánh xạ hữu tỉ trội $\mathbb{P}^1 \dashrightarrow X$ thì $X$ song hữu tỉ với $\mathbb{P}^1$.
:::

::: proof
Theo @thm:mrat-function-fields có một đồng cấu $k(X) \to k(\mathbb{P}^1) = k(t)$ của các $k$-đại số. Vậy $k(X)$ đẳng cấu với một trường $M$ với $k \subseteq M \subseteq k(t)$. Nếu $M = k$ thì mọi tọa độ là hằng trên một tập mở afin của $X$, và $X$ là một điểm. Vậy $M \ne k$, và $M = k(u) \cong k(t)$ theo định lý Lüroth (A5, @thm:aclo-luroth).
:::

## Một đường bậc ba không hữu tỉ

Đường bậc ba có điểm nút $y^2 = x^3 + x^2$ có phép tham số hóa $(t^2 - 1, t^3 - t)$ (@prop:avar-node-points). Đường cong $y^2 = x^3 - x$ trông tương tự, nhưng nó không có phép tham số hóa nào.

::: proposition prop:mrat-cubic-not-rational (Một đường bậc ba không hữu tỉ) {lean="none: Mathlib has no rational maps to a curve, and the proof needs the four squares lemma for polynomials, which is not there either"}
Cho $\operatorname{char} k \ne 2$. Đường cong $X = V(y^2 - x^3 + x) \subseteq \mathbb{A}^2$ bất khả quy, và nó không hữu tỉ.
:::

Chứng minh là phép xuống thang của Fermat. Nó tạo ra các nghiệm nhỏ hơn của một phương trình từ các nghiệm lớn hơn, với các đa thức thay cho các số nguyên. Bậc đo độ lớn.

::: lemma lem:mrat-four-squares (Bốn bình phương trong một chùm) {lean="none: the descent argument with square roots in k[t] and the degrees of p and q is a long proof that Mathlib does not give"}
Cho $\operatorname{char} k \ne 2$, và cho $p, q \in k[t]$ nguyên tố cùng nhau. Giả sử $\lambda p + \mu q$ là một bình phương trong $k[t]$ với bốn điểm khác nhau $[\lambda : \mu] \in \mathbb{P}^1$. Khi đó $p$ và $q$ là hằng.
:::

::: proof
Giả sử có những cặp như vậy mà $p$ và $q$ không cùng là hằng. Trong số đó hãy chọn một cặp có $m = \max(\deg p, \deg q)$ nhỏ nhất có thể. Ta có thể thay $p$ và $q$ bằng hai tổ hợp tuyến tính độc lập của chúng. Điều này giữ nguyên các giả thiết và số $m$. Sau khi nhân với các hằng số ta có thể giả sử rằng ba trong bốn bình phương là $p$, $q$ và $p - q$, vì mọi hằng số là một bình phương trong $k$. Cũng vì lý do đó ta có thể viết bình phương thứ tư là $p - c^2q$ với $c \in k$ và $c^2 \ne 0, 1$, sai khác một nhân tử hằng.

Viết $p = a^2$ và $q = b^2$. Khi đó $a$ và $b$ nguyên tố cùng nhau, và
$$ p - q = (a - b)(a + b) , \qquad p - c^2q = (a - cb)(a + cb) $$
là các bình phương. Các nhân tử $a - b$ và $a + b$ nguyên tố cùng nhau, vì tổng của chúng là $2a$ và hiệu của chúng là $2b$ sai khác dấu. Vậy mỗi nhân tử là một bình phương. Tương tự $a - cb$ và $a + cb$ là các bình phương, vì $c \ne 0$. Bốn tổ hợp $a \pm b$, $a \pm cb$ ứng với bốn điểm khác nhau của $\mathbb{P}^1$, vì $c \ne 0$, $c \ne \pm 1$ và $1 \ne -1$. Vậy $a, b$ là một cặp cùng loại, và $\max(\deg a, \deg b) = m/2$. Số này nhỏ hơn $m$ và khác $0$, mâu thuẫn.
:::

::: proof (Chứng minh của @prop:mrat-cubic-not-rational)
Đa thức $x^3 - x = x(x - 1)(x + 1)$ không là một bình phương trong $k(x)$. Vậy $y^2 - (x^3 - x)$ bất khả quy trong $k(x)[y]$, và theo bổ đề Gauss nó bất khả quy trong $k[x, y]$. Do đó $X$ bất khả quy. Không có đa thức khác không nào theo $x$ triệt tiêu trên $X$, nên $x$ siêu việt trên $k$ trong $k(X)$, và $k(X)$ là một mở rộng hữu hạn của $k(x)$.

Giả sử $X$ hữu tỉ. Bậc siêu việt của $k(X)$ là $1$, nên $k(X) \cong k(t)$. Các ảnh của $x$ và $y$ là các thương $p/q$ và $r/s$ của các đa thức trong $k[t]$ ở dạng tối giản, với $r^2/s^2 = (p/q)^3 - p/q$, và $p/q$ không là hằng. Ta nhân với các mẫu:
$$ r^2q^3 = s^2\,p\,(p - q)(p + q) . $$ {#eq:mrat-descent}
Vì $p$ và $q$ nguyên tố cùng nhau, $q^3$ nguyên tố cùng nhau với $p(p - q)(p + q)$. Hơn nữa $r^2$ nguyên tố cùng nhau với $s^2$. Vậy $q^3 = cs^2$ và $c\,r^2 = p(p - q)(p + q)$ với một hằng số $c \ne 0$. Trong $q^3$ mọi nhân tử nguyên tố có số mũ chẵn, và vì vậy nó có số mũ chẵn trong $q$. Do đó $q$ là một bình phương. Các nhân tử $p$, $p - q$ và $p + q$ đôi một nguyên tố cùng nhau, vì $\operatorname{char} k \ne 2$. Tích của chúng là một bình phương, nên mỗi nhân tử là một bình phương. Bây giờ $p$, $q$, $p - q$ và $p + q$ là các bình phương, và @lem:mrat-four-squares nói rằng $p$ và $q$ là hằng. Nhưng $p/q$ không là hằng, mâu thuẫn.
:::

::: pitfall pit:mrat-char-two (Đặc số 2)
Trong đặc số $2$ đường cong là $y^2 = x(x + 1)^2$. Khi đó $u = y/(x + 1)$ thỏa mãn $u^2 = x$, nên $k(X) = k(u)$, và $X$ hữu tỉ.
:::

Các tập con đóng của $X$ khác $X$ là hữu hạn (@prop:avar-plane-closed), nên một ánh xạ hữu tỉ khác hằng từ $\mathbb{P}^1$ đến $X$ sẽ là trội. Theo @cor:mrat-luroth không có ánh xạ nào như vậy. Với các mặt có một khẳng định tương tự, mà chúng tôi không chứng minh: nếu $\operatorname{char} k = 0$ thì mọi mặt đơn hữu tỉ là hữu tỉ. Với số chiều $3$ nó sai: một siêu mặt bậc ba trơn trong $\mathbb{P}^4$ là đơn hữu tỉ khi $\operatorname{char} k \ne 2$ (@exr:mrat-cubic-threefold), và trên $\mathbb{C}$ nó không bao giờ hữu tỉ, theo một định lý của Clemens và Griffiths [@clemensgriffiths1972].

::: check chk:mrat-rational-varieties
1. Tìm một ánh xạ song hữu tỉ từ mặt nón bậc hai $xz = y^2$ trong $\mathbb{P}^3$ (với các tọa độ $x, y, z, w$) đến $\mathbb{P}^2$.
2. Tính $\kappa([1 : 2 : 3])$ và $\kappa([0 : 1 : 1])$.
3. Chứng minh của @prop:mrat-cubic-not-rational hỏng ở đâu với $y^2 = x^3 + x^2$?
:::
