---
title: "Bó nhão và phép dán"
source: content/A10-homological-algebra/04-derived-functors/07-drvf-flasque.md
source_hash: "c2f7e69e"
translator: agent
reviewed_by: ""
---

## Các lát cắt luôn mở rộng được

Để tính $H^i(X, \mathcal{F})$, ta cần các bó acyclic mà ta có thể nhận ra ngay khi nhìn.

::: definition def:drvf-flasque (Bó nhão)
Một bó $\mathcal{F}$ trên $X$ là một **bó nhão** khi ánh xạ thu hẹp $\mathcal{F}(X) \to \mathcal{F}(U)$ là toàn ánh với mọi tập mở $U \subseteq X$.
:::

::: lean def:drvf-flasque
:::

Nếu $\mathcal{F}$ là nhão, thì $\mathcal{F}|_U$ cũng vậy với mỗi tập mở $U$: một lát cắt trên $V \subseteq U$ mở rộng lên $X$, và do đó lên $U$. Mọi bó nằm trong một bó nhão. Bó $\prod_{x \in X} x_\ast\mathcal{F}_x$ có các lát cắt $\prod_{x \in U} \mathcal{F}_x$ trên $U$, và một lát cắt trên $U$ mở rộng bằng $0$. Các mầm cho một đơn cấu từ $\mathcal{F}$ vào nó. Vậy mọi bó có một giải thức nhão, tức là một giải thức như trong @thm:drvf-acyclic có các số hạng là bó nhão. Tên tiếng Pháp là "flasque", nghĩa là "nhão".

::: lemma lem:drvf-flasque-sequence (Hạt nhân nhão)
Cho $0 \to \mathcal{F} \to \mathcal{G} \xrightarrow{p} \mathcal{H} \to 0$ là một dãy khớp các bó trên $X$ với $\mathcal{F}$ nhão.

1. Với mỗi tập mở $U$, ánh xạ $\mathcal{G}(U) \to \mathcal{H}(U)$ là toàn ánh.
2. Nếu $\mathcal{G}$ là nhão, thì $\mathcal{H}$ là nhão.
3. Mọi bó nội xạ là nhão.
:::

::: proof
*Phần 1.* Cho $h \in \mathcal{H}(U)$. Xét các cặp $(V, g)$ với $V \subseteq U$ mở và $g \in \mathcal{G}(V)$ sao cho $p(g) = h|_V$. Sắp thứ tự chúng theo sự mở rộng. Các lát cắt của một dây chuyền dán thành một lát cắt trên hợp, nên mọi dây chuyền có một cận trên. Theo [[zorn-lemma|bổ đề Zorn]], có một cặp cực đại $(V, g)$. Giả sử có một điểm $x \in U \setminus V$. Vì $p$ là toàn ánh trên các thớ, có một tập mở $W \subseteq U$ với $x \in W$ và $g' \in \mathcal{G}(W)$ với $p(g') = h|_W$. Trên $V \cap W$, hiệu $g - g'$ nằm trong hạt nhân của $p$, nên nó là một lát cắt của $\mathcal{F}$. Vì $\mathcal{F}$ là nhão, nó mở rộng thành $e \in \mathcal{F}(W)$. Khi đó $g' + e$ là một lát cắt nâng của $h|_W$ trùng với $g$ trên $V \cap W$. Vậy hai lát cắt dán thành một lát cắt nâng trên $V \cup W$, và $(V, g)$ không cực đại. Vậy $V = U$. @fig:drvf-flasque cho thấy bước này.

*Phần 2.* Hợp thành $\mathcal{G}(X) \to \mathcal{G}(U) \to \mathcal{H}(U)$ là toàn ánh theo phần 1. Nó phân tích qua $\mathcal{H}(X)$, nên $\mathcal{H}(X) \to \mathcal{H}(U)$ là toàn ánh.

*Phần 3.* Cho $\mathcal{I}$ là nội xạ, và cho $u\colon \mathcal{I} \to \mathcal{P}$ là một đơn cấu vào một bó nhão. Vì $\mathcal{I}$ là nội xạ, có $r\colon \mathcal{P} \to \mathcal{I}$ với $ru = 1$. Với $s \in \mathcal{I}(U)$, mở rộng $u(s)$ thành $t \in \mathcal{P}(X)$. Khi đó $r(t)|_U = r(u(s)) = s$.
:::

::: lean lem:drvf-flasque-sequence
:::

::: figure fig:drvf-flasque {fig=a10-drvf-flasque width=0.95}
Mở rộng một lát cắt nâng trong hai bước. Trái: lát cắt nâng $g$ trên $V$ và lát cắt nâng địa phương $g'$ trên $W$ khác nhau trên $V \cap W$ bởi một lát cắt của $\mathcal{F}$. Giữa: lát cắt này mở rộng thành $e$ trên $W$. Phải: $g$ và $g' + e$ trùng nhau trên $V \cap W$, và chúng dán lại được.
:::

::: theorem thm:drvf-flasque (Các bó nhão là acyclic) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
1. Nếu $\mathcal{F}$ là nhão, thì $H^i(X, \mathcal{F}) = 0$ với mọi $i > 0$.
2. Cho $\mathcal{F} \to \mathcal{G}$ là một giải thức gồm các bó nhão $\mathcal{G}^n$. Khi đó $H^i(U, \mathcal{F}) \cong H^i(\mathcal{G}(U))$ với mọi tập mở $U$ và mọi $i$. Với các tập mở $U \subseteq V$, phép thu hẹp các lát cắt của $\mathcal{G}$ cảm sinh ánh xạ $\alpha \mapsto \alpha|_U$ từ $H^i(V, \mathcal{F})$ đến $H^i(U, \mathcal{F})$.
:::

::: proof
*Phần 1.* Cho $0 \to \mathcal{F} \to \mathcal{I} \to \mathcal{Q} \to 0$ là khớp với $\mathcal{I}$ nội xạ. Theo @lem:drvf-flasque-sequence, $\mathcal{I}$ và $\mathcal{Q}$ là nhão, và $\mathcal{I}(X) \to \mathcal{Q}(X)$ là toàn ánh. Vậy $H^1(X, \mathcal{F}) = 0$ theo @eq:drvf-sheaf-long, và $H^{i+1}(X, \mathcal{F}) \cong H^i(X, \mathcal{Q})$ với $i \geq 1$. Nhóm này là $0$ theo quy nạp, vì $\mathcal{Q}$ là nhão.

*Phần 2.* Các bó $\mathcal{G}^n|_U$ là nhão, nên chúng là acyclic theo phần 1. Chúng lập thành một giải thức của $\mathcal{F}|_U$, và @thm:drvf-acyclic cho đẳng cấu. Với phép thu hẹp, ta có thể lấy $V = X$. Hàm tử $\mathcal{F} \mapsto \mathcal{F}|_U$ là khớp, và nó gửi các bó nội xạ đến các bó nhão. Theo @prop:drvf-exact-composite, các hàm tử $\mathcal{F} \mapsto H^i(U, \mathcal{F})$ là các hàm tử dẫn xuất của $\mathcal{F} \mapsto \mathcal{F}(U)$ trên $\mathsf{Sh}(X, \mathsf{Ab})$. Phép biến đổi tự nhiên $\mathcal{F}(X) \to \mathcal{F}(U)$ cảm sinh các ánh xạ giữa các hàm tử dẫn xuất. Trên một giải thức nội xạ $\mathcal{I}$ của $\mathcal{F}$, đó là các ánh xạ $H^i(\mathcal{I}(X)) \to H^i(\mathcal{I}(U))$, và chúng giao hoán với $\delta$. Theo tính duy nhất trong @prop:drvf-pullback, chúng là các ánh xạ $\alpha \mapsto \alpha|_U$. Các đẳng cấu $H^i(\mathcal{I}(U)) \cong H^i(U, \mathcal{F})$ của @thm:drvf-acyclic tự nhiên theo $\mathcal{F}$, giao hoán với $\delta$, và là đồng nhất ở bậc $0$. Vậy chúng là các đẳng cấu của @prop:drvf-exact-composite. Một cấu xạ nâng $\mathcal{G} \to \mathcal{I}$ của đồng nhất của $\mathcal{F}$ giao hoán với phép thu hẹp, nên khẳng định cũng đúng với $\mathcal{G}$.
:::

## Hai tập mở

::: theorem thm:drvf-mayer-vietoris (Mayer-Vietoris cho hai tập mở)
Cho $X = U \cup V$ với $U$ và $V$ mở, và cho $\mathcal{F}$ là một bó nhóm abel trên $X$. Có một dãy khớp dài
$$ \cdots \to H^i(X, \mathcal{F}) \to H^i(U, \mathcal{F}) \oplus H^i(V, \mathcal{F}) \to H^i(U \cap V, \mathcal{F}) \xrightarrow{\ \delta\ } H^{i+1}(X, \mathcal{F}) \to \cdots . $$ {#eq:drvf-mayer-vietoris}
Ánh xạ thứ nhất là $\alpha \mapsto (\alpha|_U, \alpha|_V)$, và ánh xạ thứ hai là $(\beta, \gamma) \mapsto \beta|_{U \cap V} - \gamma|_{U \cap V}$.
:::

::: proof
Cho $\mathcal{F} \to \mathcal{G}$ là một giải thức nhão. Các dãy
$$ 0 \to \mathcal{G}^n(X) \to \mathcal{G}^n(U) \oplus \mathcal{G}^n(V) \to \mathcal{G}^n(U \cap V) \to 0 , $$
với các ánh xạ $s \mapsto (s|_U, s|_V)$ và $(s, t) \mapsto s|_{U \cap V} - t|_{U \cap V}$, là khớp. Ở hai vị trí đầu, đây là điều kiện bó cho phủ gồm $U$ và $V$. Ở vị trí cuối, mỗi lát cắt mở rộng lên $U$, vì $\mathcal{G}^n$ là nhão. Vậy ta có một dãy khớp ngắn các phức. Dãy khớp dài của nó là khẳng định cần chứng minh, theo @thm:drvf-flasque.
:::

::: lean thm:drvf-mayer-vietoris
:::

Đây là **dãy Mayer-Vietoris cho bó**.

::: example ex:drvf-finite-circle (Một đường tròn có bốn điểm)
Cho $X = \{a, b, c, d\}$ với các lân cận mở nhỏ nhất $U_a = \{a\}$, $U_b = \{b\}$, $U_c = \{a, b, c\}$ và $U_d = \{a, b, d\}$. Lấy $U = U_c$ và $V = U_d$. Theo @ex:drvf-one-point, cả hai không có đối đồng điều ở các bậc dương. Giao $\{a, b\}$ của chúng là rời rạc. Các lát cắt toàn cục trên đó là tích của các thớ, nên nó cũng không có đối đồng điều ở các bậc dương. Với bó hằng của một nhóm $A$, @eq:drvf-mayer-vietoris là
$$ 0 \to H^0(X, A) \to A \oplus A \to A \oplus A \to H^1(X, A) \to 0 , \qquad (x, y) \mapsto (x - y, x - y) , $$
và $H^i(X, A) = 0$ với $i \geq 2$. Vậy $H^0(X, A) \cong A$ và $H^1(X, A) \cong A$. Bốn điểm là đủ cho một lớp bậc $1$.
:::

## Hai tập đóng

Cho $i\colon Z \to X$ là phép nhúng của một tập con đóng. Ảnh trực tiếp $i_\ast\mathcal{G}$ của một bó trên $Z$ có thớ $\mathcal{G}_x$ tại $x \in Z$. Tại $x \notin Z$, thớ là $0$, vì tập mở $X \setminus Z$ không giao với $Z$. Vậy $i_\ast$ là khớp.

::: proposition prop:drvf-closed (Đối đồng điều của một tập con đóng) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $i\colon Z \to X$ là phép nhúng của một tập con đóng. Với các bó $\mathcal{G}$ trên $Z$, có các đẳng cấu tự nhiên $H^n(X, i_\ast\mathcal{G}) \cong H^n(Z, \mathcal{G})$. Với một bó $\mathcal{F}$ trên $X$, hợp thành $H^n(X, \mathcal{F}) \to H^n(X, i_\ast(\mathcal{F}|_Z)) \cong H^n(Z, \mathcal{F})$ là ánh xạ $\alpha \mapsto \alpha|_Z$.
:::

::: proof
Nếu $\mathcal{G}$ là nhão, thì $i_\ast\mathcal{G}$ cũng vậy, vì $i_\ast\mathcal{G}(U) = \mathcal{G}(U \cap Z)$. Vậy $i_\ast$ là khớp và gửi các bó nội xạ đến các bó acyclic, và $\Gamma(X, i_\ast\mathcal{G}) = \Gamma(Z, \mathcal{G})$. Bây giờ @prop:drvf-exact-composite cho các đẳng cấu, và chúng giao hoán với $\delta$. Hợp thành là tự nhiên theo $\mathcal{F}$ và giao hoán với $\delta$, vì $\mathcal{F} \mapsto i_\ast(\mathcal{F}|_Z)$ là khớp. Ở bậc $0$, nó là phép thu hẹp các lát cắt. Theo @prop:drvf-pullback, nó là $\alpha \mapsto \alpha|_Z$.
:::

::: proposition prop:drvf-mayer-vietoris-closed (Mayer-Vietoris cho hai tập đóng) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $X = Z_1 \cup Z_2$ với $Z_1$ và $Z_2$ đóng. Với mọi bó $\mathcal{F}$ các nhóm abel trên $X$ có một dãy khớp dài
$$ \cdots \to H^i(X, \mathcal{F}) \to H^i(Z_1, \mathcal{F}) \oplus H^i(Z_2, \mathcal{F}) \to H^i(Z_1 \cap Z_2, \mathcal{F}) \xrightarrow{\ \delta\ } H^{i+1}(X, \mathcal{F}) \to \cdots $$ {#eq:drvf-mayer-vietoris-closed}
với cùng các công thức cho các ánh xạ như trong @thm:drvf-mayer-vietoris.
:::

::: proof
Với một tập đóng $Z$ có phép nhúng $e\colon Z \to X$, đặt $\mathcal{F}_Z = e_\ast(\mathcal{F}|_Z)$, và cho $D = Z_1 \cap Z_2$. Các phép thu hẹp lập thành một dãy
$$ 0 \to \mathcal{F} \to \mathcal{F}_{Z_1} \oplus \mathcal{F}_{Z_2} \to \mathcal{F}_D \to 0 $$
với ánh xạ thứ hai là một hiệu. Trên thớ tại $x \in D$, nó là $0 \to \mathcal{F}_x \to \mathcal{F}_x \oplus \mathcal{F}_x \to \mathcal{F}_x \to 0$ với $s \mapsto (s, s)$ và $(s, t) \mapsto s - t$. Tại một điểm chỉ thuộc một trong hai tập, nó là $0 \to \mathcal{F}_x \to \mathcal{F}_x \to 0 \to 0$. Vậy nó là khớp. Dãy khớp dài của nó cùng các đẳng cấu của @prop:drvf-closed là khẳng định cần chứng minh. Ánh xạ thứ nhất gồm các phép thu hẹp, theo cùng mệnh đề đó. Ánh xạ $H^i(Z_k, \mathcal{F}) \to H^i(D, \mathcal{F})$ từ dãy này tự nhiên theo $\mathcal{F}|_{Z_k}$, giao hoán với $\delta$, và là phép thu hẹp ở bậc $0$. Vậy nó là $\beta \mapsto \beta|_D$, theo @prop:drvf-pullback.
:::

## Không gian hữu hạn

Trên một không gian hữu hạn, mọi điều này có thể được tính. Cho $X$ hữu hạn, và giả sử các điểm $x$ khác nhau có các lân cận mở nhỏ nhất $U_x$ khác nhau. Ta viết $y < x$ khi $y \in U_x$ và $y \neq x$. Theo @prop:shv-finite, một bó $\mathcal{F}$ là một họ các nhóm $\mathcal{F}_x = \mathcal{F}(U_x)$ với các ánh xạ thu hẹp $\mathcal{F}_x \to \mathcal{F}_y$ với $y < x$. Với $z < y < x$, hợp thành $\mathcal{F}_x \to \mathcal{F}_y \to \mathcal{F}_z$ là ánh xạ thu hẹp $\mathcal{F}_x \to \mathcal{F}_z$. Cho
$$ C^n(X, \mathcal{F}) = \prod_{x_0 > x_1 > \cdots > x_n} \mathcal{F}_{x_n} , $$ {#eq:drvf-finite-complex}
$$ (dc)(x_0 > \cdots > x_{n+1}) = \sum_{j=0}^{n} (-1)^j c(\cdots > \widehat{x_j} > \cdots) + (-1)^{n+1} c(x_0 > \cdots > x_n)|_{x_{n+1}} , $$
trong đó dấu mũ bỏ đi một điểm.

::: proposition prop:drvf-finite-space (Đối đồng điều của một không gian hữu hạn) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $X$ là một không gian hữu hạn như trên. Khi đó $H^n(X, \mathcal{F}) \cong H^n(C(X, \mathcal{F}))$ với mọi bó $\mathcal{F}$ các nhóm abel và mọi $n$.
:::

::: proof
Mỗi giá trị của $ddc$ là một tổng trên các cặp điểm bị bỏ đi. Mỗi cặp xuất hiện hai lần, với dấu ngược nhau, nên $dd = 0$. Với hai điểm cuối, điều này dùng tính chất rằng các phép thu hẹp hợp thành được với nhau. Các nhóm $\mathcal{G}^n(U) = C^n(U, \mathcal{F}|_U)$ lập thành một bó trên $X$. Nó là tích, trên mọi dây chuyền, của các bó chọc trời tại $x_0$ với nhóm $\mathcal{F}_{x_n}$, vì $x_0 \in U$ kéo theo cả dây chuyền nằm trong $U$. Vậy $\mathcal{G}^n$ là nhão, và $\mathcal{G}^n(X) = C^n(X, \mathcal{F})$. Ta chỉ ra rằng $\mathcal{F} \to \mathcal{G}$, $s \mapsto (s|_{x_0})$, là một giải thức. Thớ tại $x$ là phức của $U_x$, với $\mathcal{F}_x$ đứng trước nó. Với một đối xích $c$ bậc $n$, cho
$$ (hc)(x_0 > \cdots > x_{n-1}) = \begin{cases} c(x > x_0 > \cdots > x_{n-1}) & \text{nếu } x_0 \neq x, \\ 0 & \text{nếu } x_0 = x, \end{cases} $$
và $hc = c(x) \in \mathcal{F}_x$ nếu $n = 0$. Ta kiểm tra $dh + hd = 1$. Với một dây chuyền có $x_0 \neq x$, số hạng đầu của $(dc)(x > x_0 > \cdots)$ là $c(x_0 > \cdots)$, và các số hạng khác của nó là các số hạng của $-(dhc)(x_0 > \cdots)$. Với $x_0 = x$, giá trị của $hdc$ là $0$. Trong $dhc$ chỉ còn số hạng không có $x_0$, và nó là $c(x > x_1 > \cdots)$, hay $c(x)$ nếu $n = 0$. Vậy các thớ là khớp, và @thm:drvf-flasque cho khẳng định cần chứng minh.
:::

::: algorithm alg:drvf-finite-space (Đối đồng điều của một bó trên một không gian hữu hạn)
Đầu vào: một thứ tự bộ phận hữu hạn, và một bó các không gian vectơ hữu hạn chiều trên $\mathbb{F}_p$, cho bởi các ma trận $\mathcal{F}_x \to \mathcal{F}_y$ với $y < x$ tương thích với phép hợp thành. Đầu ra: các số chiều của mọi $H^n(X, \mathcal{F})$.

1. Liệt kê các dây chuyền $x_0 > \cdots > x_n$ với mỗi $n$, và cho mỗi dây chuyền một khối gồm $\dim \mathcal{F}_{x_n}$ tọa độ.
2. Viết ma trận của $d\colon C^n \to C^{n+1}$ trong @eq:drvf-finite-complex, theo từng khối, và tìm hạng $r_n$ của nó trên $\mathbb{F}_p$.
3. Trả về $\dim C^n - r_n - r_{n-1}$ với mỗi $n$.
:::

Chương trình đặt dấu của điểm bị bỏ đi vào mỗi khối.

```go file=examples/A10/drvf/drvf.go region=differential
for k, c := range dst {
    sign, end := int64(1), len(c)-1
    for j := range c {
        face := slices.Delete(slices.Clone(c), j, j+1)
        block := chcx.Identity(f.Dim[c[end]])
        if j == end { // the last point goes, so restrict to it
            block = f.Res[[2]int{c[end-1], c[end]}]
        }
        l := slices.IndexFunc(src, func(s []int) bool { return slices.Equal(s, face) })
        for r, row := range block {
            for s, v := range row {
                d[to[k]+r][from[l]+s] += sign * v
            }
        }
        sign = -sign
    }
}
```

Với đường tròn có bốn điểm, có bốn dây chuyền gồm một điểm và bốn dây chuyền gồm hai điểm. Hạng của $d$ là $3$, nên $H^0$ và $H^1$ có số chiều $1$, như trong @ex:drvf-finite-circle.

::: check chk:drvf-flasque
1. Bó hằng $\underline{\mathbb{Z}}$ trên $\mathbb{R}$ có nhão không?
2. Cho $X = U \cup V$ với các tập mở $U$ và $V$ rời nhau. @thm:drvf-mayer-vietoris nói gì?
3. Trong @prop:drvf-closed, bước nào hỏng với một tập mở $Z$ không đóng?
:::
