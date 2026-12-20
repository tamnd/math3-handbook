---
title: Số đồng dư bằng phép xuống thang
source: content/T4-elliptic-curves/05-two-descent/04-tdsc-examples.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mục này chạy phép xuống thang 2 đầy đủ trên các đường cong $E_n : y^2 = x^3 - n^2x$ của các số đồng dư, với $e_1 = 0$, $e_2 = n$, $e_3 = -n$ và $n$ không có ước chính phương. Ảnh của các điểm cấp 2 là
$$ \delta(T_1) = (-1, -n) , \qquad \delta(T_2) = (n, 2) , \qquad \delta(T_3) = (-n, -2n) , $$
sau khi bỏ các bình phương khỏi $(-n^2, -n)$, $(n, 2n^2)$ và $(-n, -2n)$. Khi $n$ chẵn, $-2n$ thay cho phần không có ước chính phương $-n/2$ của nó. Phép thử thực của @sec:tdsc-local giữ các cặp có $d_1d_2 > 0$.

## Tam giác và điểm

Một tam giác vuông có các cạnh hữu tỉ $a$, $b$, $c$ và diện tích $n = ab/2$ cho điểm
$$ (x, y) = \left( \frac{c^2}{4}, \; \frac{c(a^2 - b^2)}{8} \right) $$
trên $E_n$. Thật vậy $x^2 - n^2 = (c^4 - 4a^2b^2)/16 = (a^2 - b^2)^2/16$, nên $x^3 - n^2x = y^2$. Ở đây $a \neq b$, vì $c = a\sqrt{2}$ là vô tỉ, nên $y \neq 0$. Tam giác 3, 4, 5 cho $(25/4, -35/8)$ trên $E_6$, chính là điểm $2P$ ở phần mở đầu. Chương 11 chứng minh chiều ngược lại: một điểm có $y \neq 0$ cho một tam giác.

Vậy nếu $E_n(\mathbb{Q})$ chỉ có bốn điểm $O$, $T_1$, $T_2$, $T_3$, thì $n$ không phải là số đồng dư. Với $n = 1, 2, 3$, phần xoắn không lớn hơn thế. Các số nguyên tố $p = 7$ và $p = 11$ không chia hết $2n$, và $\#\tilde{E}_n(\mathbb{F}_7) = 8$, $\#\tilde{E}_n(\mathbb{F}_{11}) = 12$. Theo @thm:tors-reduction-injective, phần xoắn có cấp là ước của 4.

## Hạng 0

::: proposition prop:tdsc-x3-minus-x (Đường cong $y^2 = x^3 - x$)
Đường cong $y^2 = x^3 - x$ có hạng 0, và $E(\mathbb{Q}) = \{O, (0, 0), (1, 0), (-1, 0)\}$. Vậy 1 không phải là một số đồng dư.
:::

::: proof
Ở đây $(e_1 - e_2)(e_1 - e_3) = -1$ và $(e_2 - e_1)(e_2 - e_3) = 2$. Vậy $d_1 \in \{\pm 1\}$ và $d_2 \in \{\pm 1, \pm 2\}$, tám ứng viên. Phép thử thực giữ $(1, 1)$, $(1, 2)$, $(-1, -1)$ và $(-1, -2)$. Đây là $\delta(O)$, $\delta(T_2)$, $\delta(T_1)$ và $\delta(T_3)$. Vậy ảnh có 4 phần tử, và $r = 0$ theo @thm:tdsc-rank-formula. Phần xoắn có cấp là ước của 4, nên $E(\mathbb{Q})$ có bốn điểm đã liệt kê.
:::

Phép thử thực giải quyết $n = 1$. Đây là định lý của Fermat rằng không tam giác vuông nào có các cạnh hữu tỉ lại có diện tích 1, một trường hợp của @thm:dio-right-triangle. Với $n = 2$ và $n = 3$ cũng cần đến phép thử 2-adic.

::: proposition prop:tdsc-n2-n3 (Các đường cong $y^2 = x^3 - 4x$ và $y^2 = x^3 - 9x$)
Các đường cong $E_2$ và $E_3$ có hạng 0, và các điểm hữu tỉ của chúng là $O$ và ba điểm cấp 2. Vậy 2 và 3 không phải là số đồng dư.
:::

::: proof
Các cặp qua được phép thử thực lập thành một nhóm $G$, và ảnh của $\delta$ là một nhóm con của $G$. Cho $H$ là nhóm con gồm bốn ảnh của $O$, $T_1$, $T_2$, $T_3$. Chúng phân biệt, vì mỗi $\delta(T_i)$ có một tọa độ khác 1. Nếu ảnh lớn hơn $H$, nó chứa trọn một lớp ghép $gH \neq H$, và nói riêng chứa một đại diện tùy ta chọn.

Với $n = 2$ các ứng viên có $d_1, d_2 \in \{\pm 1, \pm 2\}$, nên $G$ có 8 phần tử, và $H = \{(1, 1), (-1, -2), (2, 2), (-2, -1)\}$. Lớp ghép còn lại chứa $(1, 2)$, và @sec:tdsc-local đã chứng tỏ rằng $C_{1,2}$ không có điểm 2-adic.

Với $n = 3$, $d_1 \in \{\pm 1, \pm 3\}$ và $d_2 \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$, nên $G$ có 16 phần tử. Ở đây $H = \{(1, 1), (-1, -3), (3, 2), (-3, -6)\}$, và ba lớp ghép còn lại chứa $(1, 2)$, $(1, 3)$ và $(1, 6)$. Phủ $C_{1, k}$ là
$$ u^2 - kv^2 = 3t^2 , \qquad u^2 - kw^2 = -3t^2 . $$
Lấy một nghiệm nguyên thủy trên $\mathbb{Z}_2$, và nhắc lại rằng các bình phương đồng dư 0, 1 hoặc 4 modulo 8.

- $k = 2$. Modulo 2, $u \equiv t$. Nếu cả hai chẵn, $2v^2 = u^2 - 3t^2 \equiv 0 \pmod 4$ sẽ làm $v$ chẵn, và tương tự $w$. Vậy $u$ và $t$ lẻ, và $2v^2 = u^2 - 3t^2 \equiv 6 \pmod 8$. Khi đó $v^2 \equiv 3 \pmod 4$, điều này không thể.
- $k = 3$. Các giá trị của $u^2 - 3v^2$ modulo 8 là 0, 1, 4, 5 và 6, nên $t$ chẵn. Khi đó $u^2 - 3v^2 \equiv 0 \pmod 4$ buộc $u$ và $v$ chẵn, và tương tự $w$.
- $k = 6$. Các giá trị của $u^2 - 6w^2$ modulo 8 là 0, 1, 2, 3, 4 và 6, không bao giờ là $-3 \equiv 5$, nên $t$ chẵn. Khi đó $u^2 \equiv 2v^2 \pmod 4$ buộc $u$ chẵn rồi $v$ chẵn, và tương tự $w$.

Vậy không lớp ghép nào khác $H$ gặp ảnh, và $r = 0$. Phần xoắn có cấp là ước của 4, điều này kết thúc chứng minh.
:::

## Hạng 1

Với $n = 6$, điểm $P = (-3, 9)$ không có cấp 2, và nó cho tám cặp mà phép xuống thang phải tìm ra.

::: proposition prop:tdsc-n6 (Đường cong $y^2 = x^3 - 36x$)
Đường cong $E_6 : y^2 = x^3 - 36x$ có hạng 1, và $\delta(E_6(\mathbb{Q}))$ là
$$ \{(1, 1), (-1, -6), (6, 2), (-6, -3), (-3, -1), (3, 6), (-2, -2), (2, 3)\} . $$
:::

::: proof
Bốn cặp đầu là ảnh của $O$ và các $T_i$, và chúng lập thành $H$. Ảnh của $P$ là $(-3, -1) \notin H$. Vậy ảnh chứa nhóm con $H'$ gồm 8 phần tử sinh bởi $H$ và $(-3, -1)$, chính là tập đã liệt kê.

Các ứng viên có $d_1, d_2 \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$, và phép thử thực để lại một nhóm $G$ gồm 32 cặp. Vậy $G/H'$ có bốn phần tử, và ba lớp ghép khác $H'$ chứa $(1, 2)$, $(1, 3)$ và $(1, 6)$. Như với $n = 3$, ta loại $C_{1, k}$, giờ với các phương trình $u^2 - kv^2 = 6t^2$ và $u^2 - kw^2 = -6t^2$.

- $k = 2$. Ở đây $u$ chẵn. Với $u = 2u_1$, các phương trình trở thành $2u_1^2 - v^2 = 3t^2$ và $2u_1^2 - w^2 = -3t^2$. Vậy $v \equiv t \equiv w \pmod 2$, và cả ba đều lẻ, vì $u$ chẵn. Khi đó $2u_1^2 = v^2 + 3t^2 \equiv 4 \pmod 8$, và $u_1^2 \equiv 2 \pmod 4$, điều này không thể.
- $k = 3$. Modulo 2, $u \equiv v \equiv w$. Nếu chúng chẵn, $6t^2 \equiv 0 \pmod 4$ sẽ làm $t$ chẵn. Vậy $u$, $v$, $w$ lẻ. Trừ hai phương trình cho $3(w^2 - v^2) = 12t^2$, và $w^2 - v^2 \equiv 0 \pmod 8$, nên $t$ chẵn. Khi đó $u^2 - 3v^2 \equiv 6 \pmod 8$, trong khi $6t^2 \equiv 0 \pmod 8$.
- $k = 6$. Ở đây $u = 2u_1$ chẵn, và $2u_1^2 = 3(v^2 + t^2) = 3(w^2 - t^2)$. Vậy $v$, $w$, $t$ cùng tính chẵn lẻ, và chúng lẻ. Khi đó $v^2 + t^2 \equiv 2 \pmod 8$ cho $2u_1^2 \equiv 6 \pmod 8$, và $u_1^2 \equiv 3 \pmod 4$.

Vậy ảnh là $H'$, với $8 = 2^{1+2}$ phần tử, và $r = 1$ theo @thm:tdsc-rank-formula.
:::

@fig:tdsc-grid cho thấy cả 64 ứng viên của $E_6$ cùng lúc. Thuật toán lưới thấy rằng mọi ứng viên ngoài ảnh đều đã thất bại tại 2, và việc tìm kiếm tìm được một điểm cho mỗi cặp trong tám cặp của ảnh. Chẳng hạn $(2, 3)$ được chạm tới bởi $x = 18$, và $(1, 1)$ bởi $2P$.

::: figure fig:tdsc-grid {fig=t4-tdsc-grid width=0.85}
64 ứng viên $(d_1, d_2)$ của $y^2 = x^3 - 36x$, với $d_1$ theo chiều ngang và $d_2$ theo chiều dọc. Các ô đánh dấu R thất bại ở phép thử thực, các ô đánh dấu 2 thất bại ở phép thử tại 2, và tám ô được tô là các ô được chạm tới bởi các điểm hữu tỉ, ghi bằng hoành độ của chúng.
:::

Số 5 cũng diễn ra như vậy. Trên $E_5$, điểm $(-4, 6)$ có $\delta = (-4, -9) = (-1, -1)$, nằm ngoài bốn ảnh của $O$ và các $T_i$. Phép thử thực để lại 16 trong 32 ứng viên, nên còn lại một lớp ghép, lớp ghép của $(1, 2)$. Trên $C_{1,2}$, $u^2 - 2v^2 = 5t^2$ buộc $u$ và $t$ lẻ như với $n = 3$, và khi đó $2v^2 \equiv -4 \pmod 8$, nên $v^2 \equiv 2 \pmod 4$. Vậy $E_5$ có hạng 1, và 5 là số đồng dư, nhờ tam giác có các cạnh $3/2$, $20/3$ và $41/6$.

## Chương trình

Các bước ghép lại thành một thuật toán. Đầu ra của nó kẹp hạng giữa hai cận.

::: algorithm alg:tdsc-rank (Hạng bằng phép xuống thang 2 đầy đủ)
Đầu vào: các số nguyên phân biệt $e_1$, $e_2$, $e_3$ và một cận tìm kiếm $B$.

1. Chạy @alg:tdsc-grid. Cho $\Sigma$ là tập các cặp được giữ, và cho $\Sigma$ có $2^{s+2}$ phần tử.
2. Với mỗi cặp của $\Sigma$, chạy @alg:tdsc-search với cận $B$.
3. Cho $F$ là nhóm sinh bởi $\delta(E(\mathbb{Q})_{\mathrm{tors}})$ và các cặp đã tìm được điểm, và cho $F$ có $2^{f+2}$ phần tử. Khi không có điểm cấp 4, $\delta(E(\mathbb{Q})_{\mathrm{tors}})$ là tập các ảnh của $O$, $T_1$, $T_2$, $T_3$.
4. Trả về $f \leq r \leq s$, và các cặp của $\Sigma$ nằm ngoài $F$.
:::

Các cận đúng vì $F \subseteq \delta(E(\mathbb{Q})) \subseteq \Sigma$, và cả $F$ lẫn $\Sigma$ đều là nhóm. Khi $f = s$, hạng được biết.

```go file=examples/T4/descent/search.go region=rank
// Rank runs a complete 2-descent. The image of E(Q) contains the group
// generated by the pairs where Search finds a point, and lies in the set
// of locally soluble candidates, so the rank r has Lower <= r <= Upper.
func (c Curve) Rank(bound int64) Result {
    sel := c.Selmer()
    res := Result{Selmer: sel, Points: map[Pair]Point{}}
    gens := c.Torsion()
    for _, d := range sel {
        if p, ok := c.Search(d, bound); ok {
            res.Points[d] = p
            gens = append(gens, d)
        }
    }
    found := Generate(gens)
    for _, d := range sel {
        if !found[d] {
            res.Missing = append(res.Missing, d)
        }
    }
    res.Lower = log2(len(found)) - 2
    res.Upper = log2(len(sel)) - 2
    return res
}

```

Với $n = 1, 2, 3$ chương trình trả về $0 \leq r \leq 0$, và với $n = 5, 6, 7$ nó trả về $1 \leq r \leq 1$. Điểm cho $n = 7$ là $(25, 120)$, với $\delta = (1, 2)$.

::: check chk:tdsc-examples
1. Hãy tính $\delta(T_1)$, $\delta(T_2)$, $\delta(T_3)$ trên $E_{10} : y^2 = x^3 - 100x$.
2. Trên $E_5$, hãy kiểm tra rằng $(-4, 6)$ là một điểm, và hoành độ của $2(-4, 6)$ là $1681/144$. Tam giác nào cho điểm này?
3. Trên $E_6$, hãy kiểm tra rằng $x = 18$ cho một điểm, và tính ảnh của nó qua $\delta$.
:::
