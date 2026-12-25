---
title: "Không gian tiếp xúc xạ ảnh và định lý Bertini"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/06-tspc-bertini.md
source_hash: "1f1a99fa"
translator: agent
reviewed_by: ""
---


## Không gian tiếp xúc trong không gian xạ ảnh

Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh và $p = [a]$ là một điểm của $X$, với $a \in k^{n + 1}$. Ta có thể chuyển sang một mảnh afin chuẩn $U_i \cong \mathbb{A}^n$, mà ta cũng gọi là một *bản đồ*. Nhưng các tọa độ thuần nhất cho một công thức không phụ thuộc vào bản đồ.

::: definition def:tspc-projective (Không gian tiếp xúc xạ ảnh)
Ta gọi **không gian tiếp xúc xạ ảnh** của $X$ tại $p = [a]$ là không gian con tuyến tính
$$ \mathbb{T}_pX = \Big\{ [v] \in \mathbb{P}^n : \sum_{j = 0}^n \frac{\partial F}{\partial x_j}(a) \, v_j = 0 \text{ với mọi dạng } F \in I(X) \Big\} . $$
:::

::: lean def:tspc-projective
:::

Một vectơ $a$ khác của $p$ nhân mỗi phương trình với một hằng số. Như trước, chỉ cần các dạng sinh ra $I(X)$. Điểm $p$ nằm trong $\mathbb{T}_pX$ theo đồng nhất thức Euler: một dạng $F$ bậc $d$ thỏa mãn
$$ \sum_{j = 0}^n x_j \frac{\partial F}{\partial x_j} = d \cdot F . $$ {#eq:tspc-euler}
Với một đơn thức, vế trái đếm các biến của nó, và có $d$ biến.

::: lemma lem:tspc-chart (Không gian tiếp xúc trong một bản đồ) {lean="none: Mathlib has no projective closure of an affine subspace, so the comparison of the projective and affine tangent spaces has no statement there"}
Cho $p \in X \cap U_0$. Khi đó $\mathbb{T}_pX$ là bao đóng xạ ảnh của không gian afin $p + T_p(X \cap U_0)$ trong $U_0 = \mathbb{A}^n$. Nói riêng $\dim \mathbb{T}_pX = \dim T_pX$.
:::

::: proof
Cho $a = (1, a_1, \dots, a_n)$. Iđêan của $X \cap U_0$ gồm các đa thức $f(x_1, \dots, x_n) = F(1, x_1, \dots, x_n)$ với các dạng $F \in I(X)$. Thật vậy, một $f$ như thế triệt tiêu trên $X \cap U_0$. Đảo lại, nếu $f$ triệt tiêu ở đó thì $x_0f^{\mathrm{h}}$ triệt tiêu trên $X$. Với $j \ge 1$ ta có $\partial f/\partial x_j(a_1, \dots, a_n) = \partial F/\partial x_j(a)$. Theo @eq:tspc-euler và $F(a) = 0$, ta được $\partial F/\partial x_0(a) = -\sum_{j \ge 1} a_j \, \partial F/\partial x_j(a)$. Vậy phương trình của $F$ trong @def:tspc-projective là
$$ \sum_{j = 1}^n \frac{\partial f}{\partial x_j}(a_1, \dots, a_n) \, (v_j - a_jv_0) = 0 . $$
Với $v_0 = 1$ đó là các phương trình của $p + T_p(X \cap U_0)$. Các phương trình này xác định một không gian con tuyến tính của $\mathbb{P}^n$ chứa $p \in U_0$, vậy nó là bao đóng của phần của nó trong $U_0$.
:::

Vậy $X$ trơn tại $p$ khi và chỉ khi $\dim \mathbb{T}_pX = \dim_p X$, và ta có thể kiểm tra điều này bằng tọa độ thuần nhất. Với một phương trình điều này cho kết quả sau. Ta gọi một dạng $F$ bậc $d \ge 1$ theo $x_0, \dots, x_n$ là một *dạng trơn* nếu $F$ và mọi đạo hàm riêng của nó không có không điểm chung trong $\mathbb{P}^n$. Nếu không thì nó là một *dạng kỳ dị*.

::: proposition prop:tspc-smooth-form (Các dạng trơn) {lean="none: Mathlib has no Jacobian criterion for hypersurfaces and no smooth hypersurfaces in P^n, so this criterion has no statement there"}
Cho $n \ge 1$, và cho $F$ là một dạng bậc $d \ge 1$. Khi đó $F$ là một dạng trơn khi và chỉ khi $F$ không có nhân tử bội và siêu mặt $V(F)$ là một đa tạp đại số trơn. Với một dạng trơn, $I(V(F)) = (F)$, và $V(F)$ có số chiều thuần $n - 1$.
:::

::: proof
Nếu $F = G^2H$ với $\deg G \ge 1$ thì $F$ và các đạo hàm của nó triệt tiêu trên $V(G)$, mà tập này không rỗng. Vậy một dạng trơn không có nhân tử bội. Bây giờ cho $F$ không có nhân tử bội. Khi đó $V(F)$ không rỗng và có số chiều thuần $n - 1$ (@thm:vdim-hypersurface). Theo @thm:pvar-nullstellensatz iđêan $I(V(F))$ là căn của $(F)$. Theo tính phân tích duy nhất trong $k[x_0, \dots, x_n]$ căn này là $(F)$. Vậy $\mathbb{T}_pV(F)$ được cho bởi một phương trình, và số chiều của nó là $n - 1$ khi và chỉ khi có một $\partial F/\partial x_j$ khác $0$ tại $p$.
:::

::: example ex:tspc-fermat (Mặt bậc ba Fermat)
Cho $F = x^3 + y^3 + z^3 + w^3$. Các đạo hàm là $3x^2, 3y^2, 3z^2, 3w^2$. Nếu $\operatorname{char} k \ne 3$ thì chúng không có không điểm chung trong $\mathbb{P}^3$. Vậy $F$ là một dạng trơn và $V(F)$ là một mặt trơn. Nếu $\operatorname{char} k = 3$ thì $F = (x + y + z + w)^3$. Dạng này kỳ dị tại mỗi điểm của $V(F)$. Khi đó tập $V(F)$ là một mặt phẳng. Vậy mặt bậc ba Fermat là trơn khi và chỉ khi đặc số khác $3$.
:::

Nếu $d$ khác $0$ trong $k$ thì một không điểm chung của các đạo hàm cũng là một không điểm của $F$ (@exr:tspc-euler). Nếu không thì điều này có thể sai.

::: pitfall pit:tspc-euler (Đồng nhất thức Euler trong đặc số p)
Cho $\operatorname{char} k = 2$ và $F = x^2 + yz$ trong $\mathbb{P}^2$. Các đạo hàm riêng là $0$, $z$ và $y$. Chúng có không điểm chung $[1 : 0 : 0]$. Nhưng $F = 1$ ở đó, vậy điểm này không nằm trên đường conic, và $F$ là một dạng trơn. Nếu đặc số chia hết bậc, hãy luôn kiểm tra cả $F = 0$.
:::

## Các thiết diện siêu phẳng tổng quát

Một mặt phẳng tổng quát cắt một mặt bậc hai trơn trong $\mathbb{P}^3$ theo một đường conic trơn. Chỉ các mặt phẳng tiếp xúc là xấu: chúng cắt nó theo hai đường thẳng (@fig:tspc-bertini). Các mặt phẳng xấu lập thành một họ có số chiều $2$, mỗi điểm cho một mặt phẳng, còn họ của mọi mặt phẳng có số chiều $3$.

Một siêu phẳng $c_0x_0 + \dots + c_nx_n = 0$ của $\mathbb{P}^n$ là một điểm $[c_0 : \dots : c_n]$ của *không gian xạ ảnh đối ngẫu* $\check{\mathbb{P}}^n$, một bản sao khác của $\mathbb{P}^n$. Ta nói rằng một siêu phẳng *tổng quát* có một tính chất nếu có một tập con mở khác rỗng của $\check{\mathbb{P}}^n$ mà trong đó mọi siêu phẳng đều có tính chất ấy.

::: figure fig:tspc-bertini {fig=g7-tspc-bertini width=0.95}
Các thiết diện phẳng của mặt bậc hai $x^2 + y^2 - z^2 = 1$. Bên trái: một mặt phẳng tổng quát cắt nó theo một đường conic trơn. Bên phải: mặt phẳng tiếp xúc tại $p$ cắt nó theo hai đường thẳng cắt nhau tại $p$.
:::

::: theorem thm:tspc-bertini (Định lý Bertini) {lean="none: Mathlib has no theorem on the dimension of fibres and no incidence varieties of hyperplanes, which Bertini's theorem needs"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy trơn có số chiều $r \ge 1$. Có một tập mở khác rỗng $U \subseteq \check{\mathbb{P}}^n$ sao cho với mọi siêu phẳng $H \in U$ đa tạp $X \cap H$ là khác rỗng và trơn, có số chiều thuần $r - 1$.
:::

Ta gọi kết quả này là **định lý Bertini**, và nó đúng trong mọi đặc số. Chứng minh đếm các cặp gồm một điểm và một siêu phẳng xấu.

::: proof
Đặt $Z = \{ (p, H) \in X \times \check{\mathbb{P}}^n : \mathbb{T}_pX \subseteq H \}$.

*Tập $Z$ là đóng.* Cho $F_1, \dots, F_m$ là các dạng sinh ra $I(X)$, và $J(a)$ là ma trận các đạo hàm riêng của chúng tại $p = [a]$. Hạng của nó là $n - r$, vì $X$ trơn. Siêu phẳng có vectơ hệ số $c$ chứa $\mathbb{T}_pX$ khi và chỉ khi $c$ là một tổ hợp của các hàng của $J(a)$. Điều này nói rằng ma trận $J(a)$ thêm hàng $c$ có hạng nhiều nhất là $n - r$. Vậy mọi định thức con cỡ $n - r + 1$ triệt tiêu, và đó là các đa thức thuần nhất theo $a$ và theo $c$. Theo @prop:mrat-product chúng xác định một tập con đóng của $X \times \check{\mathbb{P}}^n$.

*Số chiều của nó.* Thớ của $Z \to X$ trên $p$ gồm các $c \ne 0$ trong không gian hàng của $J(a)$. Đó là một không gian tuyến tính có số chiều $n - r - 1$. Nếu $r = n$ thì nó rỗng. Cho $Z'$ là một thành phần của $Z$. Theo @thm:vdim-fibres, áp dụng cho ánh xạ từ $Z'$ đến bao đóng của ảnh của nó trong $X$, ta có $\dim Z' \le r + (n - r - 1) = n - 1$. Vậy $\dim Z \le n - 1$.

*Các siêu phẳng xấu.* Ảnh của $Z$ trong $\check{\mathbb{P}}^n$ là đóng (@cor:mrat-image), và số chiều của nó nhiều nhất là $n - 1$. Vậy phần bù $U$ của nó là mở và không rỗng.

*Các siêu phẳng tốt.* Cho $H \in U$. Khi đó $X \not\subseteq H$, vì nếu không thì $\mathbb{T}_pX \subseteq H$ với mọi $p \in X$. Theo @thm:vdim-hypersurface, $X \cap H$ không rỗng và có số chiều thuần $r - 1$. Cho $p \in X \cap H$. Không gian $\mathbb{T}_pX$ không nằm trong $H = \mathbb{T}_pH$. Trong một bản đồ điều này nói rằng $T_pX$ không nằm trong siêu phẳng $T_pH$ của $T_p\mathbb{P}^n$. Vậy tổng của chúng là $T_p\mathbb{P}^n$, và $X$ và $H$ cắt nhau hoành tại $p$. Theo @prop:tspc-transversal $p$ là một điểm trơn của $X \cap H$.
:::

Nếu $X$ là một điểm thì một siêu phẳng tổng quát không gặp nó, vậy ta giả thiết $r \ge 1$. Nếu $X$ nằm trong một siêu phẳng $H_0$ thì $H_0$ là một trong các siêu phẳng xấu. Định lý không nói rằng $X \cap H$ là bất khả quy. Một đường thẳng tổng quát gặp một đường conic trơn tại hai điểm, và chúng là một đa tạp đại số trơn có số chiều $0$. Với $r \ge 2$ thiết diện lại là bất khả quy [@hartshorne1977], nhưng ta không dùng điều này.

Các dạng bậc $d$ trên $X$ trở thành các dạng tuyến tính sau phép nhúng Veronese (@prop:mrat-veronese). Vậy định lý cũng đúng cho các thiết diện với một siêu mặt tổng quát bậc $d$.

## Các siêu mặt tổng quát

Các dạng bậc $d$ theo $x_0, \dots, x_n$, sai khác nhân tử hằng, là các điểm của một không gian xạ ảnh $\mathbb{P}^N$ với $N = \binom{n + d}{d} - 1$. Có bao nhiêu dạng trong số đó là kỳ dị?

::: proposition prop:tspc-general-hypersurface (Các dạng trơn là tổng quát) {lean="none: Mathlib has no discriminant of forms of degree d and no incidence variety of singular forms, so this statement is not there"}
Cho $n \ge 1$ và $d \ge 1$. Các dạng trơn là một tập con mở khác rỗng của $\mathbb{P}^N$. Nếu $d \ge 2$ thì các dạng kỳ dị là một tập con đóng bất khả quy có số chiều $N - 1$, và chúng là tập không điểm của một đa thức theo các hệ số.
:::

::: proof
Với $d = 1$ mọi dạng đều trơn. Cho $d \ge 2$, và cho $\Sigma \subseteq \mathbb{P}^n \times \mathbb{P}^N$ là tập các cặp $(p, F)$ sao cho $F$ và mọi đạo hàm của nó triệt tiêu tại $p$. Tập này đóng. Xét thớ trên $p = [1 : 0 : \dots : 0]$. Giá trị tại $p$ là hệ số của $x_0^d$ trong $F$, và với $i \ge 1$ giá trị của $\partial F/\partial x_i$ là hệ số của $x_0^{d - 1}x_i$. Giá trị của $\partial F/\partial x_0$ là $d$ lần con số thứ nhất. Vậy thớ được cho bởi sự triệt tiêu của $n + 1$ hệ số. Nó là một không gian tuyến tính có số chiều $N - n - 1 \ge 0$, trong mọi đặc số. Một phép đổi tọa độ tuyến tính đưa mỗi điểm đến mỗi điểm khác và giữ nguyên điều kiện. Vậy mọi thớ đều bất khả quy có số chiều này. Theo @thm:vdim-irreducible $\Sigma$ là bất khả quy, và $\dim \Sigma = n + N - n - 1 = N - 1$.

Tập $D \subseteq \mathbb{P}^N$ các dạng kỳ dị là ảnh của $\Sigma$. Vậy nó đóng và bất khả quy, và $\dim D \le N - 1$. Do đó các dạng trơn tồn tại, với mọi $n \ge 1$ và $d \ge 1$.

*Số chiều của $D$.* Ta tìm một dạng có đúng một điểm kỳ dị. Cho $G$ là một dạng trơn bậc $d$ theo các biến $x_1, \dots, x_n$, và đặt $F = G$ như một dạng theo $x_0, \dots, x_n$. Với $n = 1$ ta lấy $G = x_1^d$. Nếu $F$ kỳ dị tại $[v_0 : v_1 : \dots : v_n]$ thì $G$ và các đạo hàm của nó triệt tiêu tại $(v_1, \dots, v_n)$. Vậy vectơ này bằng $0$, và điểm đó là $[1 : 0 : \dots : 0]$. Do đó thớ của $\Sigma \to D$ trên $F$ là một điểm. Theo phần 1 của @thm:vdim-fibres số chiều của nó ít nhất là $\dim \Sigma - \dim D$. Vậy $\dim D = N - 1$. Theo @exr:vdim-codimension-one tập đóng $D$ là tập không điểm của một dạng trên $\mathbb{P}^N$.
:::

Với $n = 1$ và $d = 2$ dạng này là $ax^2 + bxy + cy^2$. Nó kỳ dị khi và chỉ khi nó là một bình phương, và phương trình của $D$ là $b^2 - 4ac = 0$. Trong đặc số $2$ phương trình này là $b^2 = 0$, vậy $D$ là đường thẳng $b = 0$ trong $\mathbb{P}^2$, vẫn có số chiều $N - 1 = 1$. Nói chung đa thức của $D$ được gọi là *biệt thức*. Một chương trình có thể tìm các điểm kỳ dị có tọa độ trong một trường hữu hạn.

::: algorithm alg:tspc-singular (Các điểm kỳ dị trên một trường hữu hạn)
*Đầu vào:* một dạng $F$ theo $n + 1$ biến trên $\mathbb{F}_p$, cho bởi các số hạng của nó. *Đầu ra:* các điểm kỳ dị của dạng này có tọa độ trong $\mathbb{F}_p$.

1. Duyệt qua các điểm của $\mathbb{P}^n(\mathbb{F}_p)$, mỗi điểm có tọa độ khác không đầu tiên là $1$.
2. Giữ lại điểm đó nếu $F$ và mọi đạo hàm riêng của nó triệt tiêu ở đó.
:::

`Points(n, p)` liệt kê các điểm, và `Partial(f, i)` là đạo hàm theo $x_i$.

```go file=examples/G7/tangent/tangent.go region=singular
var sing [][]int
for _, a := range Points(n, p) {
    ok := Eval(f, a, p) == 0
    for i := range a {
        ok = ok && Eval(Partial(f, i), a, p) == 0
    }
    if ok {
        sing = append(sing, a)
    }
}
return sing
```

Với mặt bậc ba Fermat chương trình không tìm thấy điểm kỳ dị nào trên $\mathbb{F}_2$, $\mathbb{F}_5$ và $\mathbb{F}_7$, và tìm thấy cả $13$ điểm của mặt phẳng $x + y + z + w = 0$ trên $\mathbb{F}_3$. Một câu trả lời rỗng không phải là một chứng minh của tính trơn. Một điểm kỳ dị có thể có tọa độ trong một trường lớn hơn, như trong @exr:tspc-cubic-count.

::: check chk:tspc-bertini
1. Cho $X = V(xz - y^2) \subseteq \mathbb{P}^2$. Tìm $\mathbb{T}_pX$ tại $p = [1 : 1 : 1]$, và mọi đường thẳng $H$ mà $X \cap H$ là một điểm, trong đặc số $\ne 2$.
2. Với những $d$ nào và những đặc số nào thì $x^d + y^d + z^d$ là một dạng trơn?
3. Cho $X \subseteq \mathbb{P}^3$ là mặt nón bậc hai $xz = y^2$. Chứng tỏ rằng một thiết diện phẳng tổng quát là trơn, mặc dù $X$ kỳ dị. Vì sao chứng minh của @thm:tspc-bertini không áp dụng được?
:::
