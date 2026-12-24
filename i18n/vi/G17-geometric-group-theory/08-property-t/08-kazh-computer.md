---
title: "Tính chất (T) bằng máy tính"
source: content/G17-geometric-group-theory/08-property-t/08-kazh-computer.md
source_hash: "981609a9"
translator: agent
reviewed_by: ""
---

Một phương trình trong vành nhóm chứng minh tính chất (T), và một máy tính có thể tìm nghiệm của nó.

## Một phương trình trong vành nhóm

Cho $S$ là một tập phần tử sinh hữu hạn đối xứng của $G$ với $1 \notin S$. Vành nhóm $\mathbb{R}[G]$ gồm các tổng hữu hạn $\xi = \sum_g \xi_g\,g$ với hệ số thực. Cho $\xi^* = \sum_g \xi_g\,g^{-1}$. Khi đó $(\xi\eta)^* = \eta^*\xi^*$. Một *tổng các bình phương* là một phần tử có dạng $\xi_1^*\xi_1 + \dots + \xi_n^*\xi_n$. *Phần tử Laplace* của $S$ là
$$ \Delta = |S| - \sum_{s \in S} s = \frac12 \sum_{s \in S} (1 - s)^*(1 - s) , $$ {#eq:kazh-laplace}
vì $(1 - s)^*(1 - s) = 2 - s - s^{-1}$. Trong mục này, ta không chia cho $|S|$, nên $\Delta$ bằng $|S|$ lần toán tử của Chương 3.

Một biểu diễn unita $\pi$ cho một toán tử $\pi(\xi) = \sum_g \xi_g\,\pi(g)$ với mỗi $\xi$. Khi đó $\pi(\xi^*)$ là toán tử liên hợp của $\pi(\xi)$, và $\langle \pi(\xi^*\xi)v, v \rangle = \|\pi(\xi)v\|^2 \geq 0$. Vậy một tổng các bình phương cho một toán tử dương.

::: proposition prop:kazh-ozawa (Tính chất (T) từ một tổng các bình phương)
Cho $\varepsilon > 0$. Nếu $\Delta^2 - \varepsilon\Delta$ là một tổng các bình phương trong $\mathbb{R}[G]$, thì $\big( S, \sqrt{2\varepsilon/|S|} \big)$ là một cặp Kazhdan của $G$.
:::

::: proof
Cho $\pi$ là một biểu diễn unita và $T = \pi(\Delta)$. Theo @eq:kazh-laplace,
$$ \langle Tv, v \rangle = \frac12 \sum_{s \in S} \|\pi(s)v - v\|^2 . $$
Vậy $T$ là một toán tử dương, và hạt nhân của nó là không gian các vectơ bất động. Giả thiết cho $\|Tv\|^2 - \varepsilon\langle Tv, v \rangle \geq 0$ với mọi $v$. Nếu không có vectơ $\neq 0$ nào bất động, thì $\ker T = 0$, và @lem:kazh-gap nói rằng
$$ \varepsilon\|v\|^2 \leq \langle Tv, v \rangle \leq \frac{|S|}{2} \max_{s \in S} \|\pi(s)v - v\|^2 \qquad \text{với mọi } v . $$
Vậy có một $s \in S$ dịch chuyển $v$ một khoảng ít nhất là $\sqrt{2\varepsilon/|S|}\,\|v\|$.
:::

Ozawa chứng minh điều ngược lại: với mỗi nhóm có tính chất (T), có một phương trình như vậy. Giả sử $\varepsilon$ là hữu tỉ và nhỏ hơn khe phổ của $\Delta$ trong mọi biểu diễn. Khi đó thậm chí có một tổng $\sum r_i\,\xi_i^*\xi_i$ với các số hữu tỉ $r_i > 0$ và các hệ số hữu tỉ trong các $\xi_i$ [@ozawa2016]. Vậy tính chất (T) luôn có một chứng minh gồm hữu hạn số.

::: example ex:kazh-integers-squares (Không có phương trình nào cho các số nguyên)
Cho $G = \mathbb{Z}$ và $S = \{ 1, -1 \}$. Trong đặc trưng $k \mapsto e^{ik\theta}$, phần tử $\Delta$ là số $x = 2 - 2\cos\theta$, và $\Delta^2 - \varepsilon\Delta$ là $x^2 - \varepsilon x$. Với $0 < x < \varepsilon$, số này âm (@fig:kazh-squares), nhưng một tổng các bình phương thì $\geq 0$ trong mỗi đặc trưng. Vậy không có phương trình nào với bất kỳ $\varepsilon > 0$ nào.
:::

::: figure fig:kazh-squares {fig=g17-kazh-squares width=0.85}
Giá trị của $\Delta^2 - \varepsilon\Delta$ tại các đặc trưng của $\mathbb{Z}$ với $\varepsilon = 1$. Nó âm với $0 < |\theta| < \frac\pi3$. Với một $\varepsilon$ nhỏ hơn, phần âm trở nên nhỏ hơn, nhưng nó không biến mất.
:::

Với nhóm của @ex:kazh-seven, phép tính trong chứng minh của @thm:kazh-zuk có thể được thực hiện trong vành nhóm mà không cần tìm kiếm. Với $\lambda = \frac{28}{53} < \lambda_1$ thay cho $\lambda_1$, nó cho thấy rằng $\Delta^2 - \frac32\Delta$ là một tổng các bình phương, với các phân số chính xác.

## Từ các số gần đúng đến một chứng minh

Làm thế nào để tìm một phương trình như vậy? Chọn một tập hữu hạn $E \subseteq G$, chẳng hạn hình cầu $B(2)$. Các tổng bình phương của các phần tử $\xi_i$ chỉ có hệ số trên $E$ là các phần tử
$$ \sum_{g, h \in E} P_{gh}\,g^{-1}h \qquad \text{với một ma trận nửa xác định dương } P . $$
Vậy ta tìm một ma trận $P \geq 0$ và một số $\varepsilon$ lớn sao cho với mỗi $x \in G$, tổng của các $P_{gh}$ có $g^{-1}h = x$ là hệ số của $x$ trong $\Delta^2 - \varepsilon\Delta$. Làm cho một hàm tuyến tính lớn nhất dưới các phương trình tuyến tính và điều kiện $P \geq 0$ là một *bài toán quy hoạch nửa xác định*. Phần mềm cho bài toán này cho các số dấu phẩy động, và các phương trình chỉ đúng với một sai số nhỏ. Kết quả tiếp theo biến sai số này thành một mất mát nhỏ của $\varepsilon$.

::: proposition prop:kazh-rounding (Được phép có sai số)
Cho $b \in \mathbb{R}[G]$ với $b = b^*$ và $\sum_g b_g = 0$, và đặt $R = \sum_g |b_g|\,|g|_S^2$. Khi đó $b + R\Delta$ là một tổng các bình phương.

Vậy nếu $\Delta^2 - \varepsilon\Delta = \sum_i \xi_i^*\xi_i + b$, thì $\Delta^2 - (\varepsilon - R)\Delta$ là một tổng các bình phương.
:::

::: proof
*Một phần tử.* Cho $g = s_1 \cdots s_n$ với $n = |g|_S$ và $s_j \in S$. Đặt $a_j = s_1 \cdots s_{j-1}(1 - s_j)$. Tổng của các $a_j$ là $1 - g$, và $a_j^*a_j = (1 - s_j)^*(1 - s_j)$. Đồng nhất thức
$$ n \sum_j a_j^*a_j - \Big( \sum_j a_j \Big)^* \Big( \sum_j a_j \Big) = \sum_{i < j} (a_i - a_j)^*(a_i - a_j) $$
cho thấy rằng $n \sum_j (1 - s_j)^*(1 - s_j) - (1 - g)^*(1 - g)$ là một tổng các bình phương. Với mỗi $s \in S$, phần tử $2\Delta - (1 - s)^*(1 - s)$ là một tổng các bình phương theo @eq:kazh-laplace. Vậy $2n^2\Delta - (1 - g)^*(1 - g)$ cũng là một tổng các bình phương.

*Mọi phần tử.* Vì $b = b^*$ và tổng của các $b_g$ là $0$,
$$ b = \frac12 \sum_g b_g(g + g^{-1} - 2) = -\frac12 \sum_g b_g(1 - g)^*(1 - g) . $$
Ta cộng $\frac12\sum_g |b_g|(1 - g)^*(1 - g)$ và được một tổng các bình phương. Theo bước thứ nhất, $R\Delta$ trừ đi tổng vừa cộng này cũng là một tổng các bình phương. Khẳng định thứ hai suy ra ngay.
:::

Vậy một chứng minh bằng máy tính có hai phần. Việc tìm kiếm có thể không chính xác, và không ai phải tin vào nó. Việc kiểm tra là một phép tính hữu hạn với các phân số: làm tròn các $\xi_i$, rồi tính $b$ và $R$ một cách chính xác. Nếu $\varepsilon - R > 0$, thì nhóm có tính chất (T). Với một nhóm hữu hạn thì không cần bài toán quy hoạch nửa xác định nào, vì khi đó $\Delta^2 - \varepsilon\Delta$ có một căn bậc hai trong vành nhóm nếu $\varepsilon$ không vượt quá giá trị riêng dương nhỏ nhất của $\Delta$.

::: algorithm alg:kazh-squares (Một tổng các bình phương với phép làm tròn)
Đầu vào: một nhóm hữu hạn với $S$, một số hữu tỉ $\varepsilon$ nhỏ hơn trị riêng dương nhỏ nhất của $\Delta$, một mẫu số $D$. Đầu ra: một phần tử $\xi = \xi^*$ với hệ số hữu tỉ và một số $\varepsilon'$ sao cho $\Delta^2 - \varepsilon'\Delta$ bằng $\xi^*\xi$ cộng với một tổng các bình phương.

1. Tính các trị riêng và vectơ riêng của ma trận của phép nhân với $\Delta^2 - \varepsilon\Delta$ bằng các số dấu phẩy động. Các căn bậc hai của các trị riêng cho một căn bậc hai gần đúng $q$ trong vành nhóm.
2. Làm tròn $\frac12(q_g + q_{g^{-1}})$ thành một bội $\xi_g$ của $\frac1D$. Thay đổi $\xi_1$ sao cho tổng của các $\xi_g$ là $0$.
3. Tính $b = \Delta^2 - \varepsilon\Delta - \xi^2$ và $R = \sum_g |b_g||g|_S^2$ bằng các phân số chính xác.
4. Trả về $\xi$ và $\varepsilon' = \varepsilon - R$.
:::

Trong bước 3, tổng của các $b_g$ là $0$, vì các hệ số của $\Delta$ và của $\xi$ có tổng $0$. Trong @exr:kazh-frobenius, bạn dùng thuật toán này cho một nhóm có $21$ phần tử.

```go file=examples/G17/property_t/squares.go region=squares
// Certificate takes a floating point candidate q for the square root of
// D^2 - eps D, where D is the Laplacian. It rounds q to an element r with
// denominator d, and returns r and a number e such that D^2 - e D is a sum of
// squares. All steps after the rounding are exact.
func (g *Group) Certificate(eps *big.Rat, q []float64, d int64) (Element, *big.Rat) {
    r, sum := g.zero(), new(big.Rat)
    for x, y := range g.Inv {
        r[x] = big.NewRat(int64(math.Round((q[x]+q[y])/2*float64(d))), d)
        sum.Add(sum, r[x])
    }
    r[0].Sub(r[0], sum) // now the sum of the coefficients is 0

    lap, minus := g.Laplacian(), big.NewRat(-1, 1)
    c := Combine(g.Product(lap, lap), new(big.Rat).Neg(eps), lap)
    b := Combine(c, minus, g.Product(r, r)) // the residual
    loss := new(big.Rat)
    for x := range b {
        n := big.NewRat(int64(g.Len[x]*g.Len[x]), 1)
        loss.Add(loss, n.Mul(n, new(big.Rat).Abs(b[x])))
    }
    return r, new(big.Rat).Sub(eps, loss)
}
```

## Những gì máy tính đã tìm ra

Netzer và Thom là những người đầu tiên dùng phương pháp này. Họ tìm ra một phương trình cho $SL(3, \mathbb{Z})$ với $\varepsilon = \frac16$ cho $12$ ma trận gồm các ma trận sơ cấp và các nghịch đảo của chúng [@netzerthom2015]. Kaluba và Nowak cải thiện nó thành $\varepsilon = 0.5405$ [@kalubanowak2018].

Sau đó đến lượt những nhóm mà khi ấy người ta chưa biết chứng minh nào khác, đó là các nhóm $\operatorname{Aut}(F_n)$ gồm các tự đẳng cấu của các nhóm tự do.

- Với $n = 5$, Kaluba, Nowak và Ozawa chứng minh bằng máy tính rằng $\operatorname{Aut}(F_5)$ có tính chất (T) [@kalubanowakozawa2019].
- Với $n \geq 6$, Kaluba, Kielak và Nowak chứng minh điều này [@kalubakielaknowak2021]. Một phương trình, do máy tính tìm ra, cho các phương trình với mọi $n$ này.
- Với $n = 4$, có một bản thảo của Nitsche với một chứng minh bằng máy tính [@nitsche2020]. Với mọi $n$ lớn, sau đó ông đưa ra một chứng minh không dùng máy tính [@nitsche2026].
- Với $n = 2$ và $n = 3$, nhóm này không có tính chất đó. Với $n = 2$, nó có thương $GL(2, \mathbb{Z})$, và thương này chứa $SL(2, \mathbb{Z})$ với chỉ số $2$. Với $n = 3$, nó có một nhóm con có chỉ số hữu hạn với một toàn cấu lên $\mathbb{Z}$ [@grunewaldlubotzky2009].

Dòng cuối cùng dùng việc tính chất (T) truyền sang các nhóm con có chỉ số hữu hạn (@exr:kazh-index).

::: check chk:kazh-computer
1. Tính $\Delta^2$ với $G = \mathbb{Z}/2$ và $S = \{ s \}$. Với những $\varepsilon$ nào thì $\Delta^2 - \varepsilon\Delta$ là một tổng các bình phương?
2. Vì sao trong @prop:kazh-rounding, tổng các hệ số của sai số $b$ phải là $0$?
3. Một sai số có $|b_g| \leq 10^{-6}$, và nó là $0$ ngoài hình cầu $B(4)$, hình cầu này có $10000$ phần tử. Ta mất nhiều nhất bao nhiêu của $\varepsilon$?
:::
