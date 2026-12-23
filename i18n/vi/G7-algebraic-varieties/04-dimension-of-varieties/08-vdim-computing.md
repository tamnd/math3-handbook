---
title: "Giao đầy đủ và phép đếm"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/08-vdim-computing.md
source_hash: "63f5aeb8"
translator: agent
reviewed_by: ""
---

## Số các phương trình

Một đa tạp có số chiều $r$ trong $\mathbb{P}^n$ cần ít nhất $n - r$ phương trình (@cor:vdim-many-equations). Khi nào con số này là đủ? Có hai câu trả lời, vì một đa tạp và iđêan của nó là hai thứ khác nhau.

::: definition def:vdim-complete-intersection (Giao đầy đủ)
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh khác rỗng có số chiều $r$.

1. $X$ là một **giao đầy đủ** nếu iđêan $I(X)$ của nó được sinh bởi $n - r$ dạng.
2. $X$ là một *giao đầy đủ theo nghĩa tập hợp* nếu $X = V(F_1, \dots, F_{n - r})$ với các dạng $F_1, \dots, F_{n - r}$ nào đó.
:::

::: lean def:vdim-complete-intersection
:::

Tính chất thứ nhất kéo theo tính chất thứ hai. Một giao đầy đủ theo nghĩa tập hợp có số chiều thuần $r$, theo @cor:vdim-many-equations. Đường bậc ba xoắn cho thấy hai tính chất này khác nhau (@fig:vdim-twisted).

::: figure fig:vdim-twisted {fig=g7-vdim-twisted width=0.62}
Mặt nón bậc hai $xz = y^2$ và mặt bậc ba $xw^2 - 2yzw + z^3 = 0$ trong mảnh $x = 1$. Mặt bậc ba tiếp xúc với mặt nón dọc theo đường bậc ba xoắn, và chúng không có điểm chung nào khác. Của mỗi mặt bạn thấy một dải dọc theo đường cong.
:::

::: proposition prop:vdim-twisted-cubic (Hai phương trình cho đường bậc ba xoắn) {lean="none: the zero set of the two equations is a computation with points of P^3, and that the twisted cubic is not a complete intersection needs the minimal number of generators of its ideal, which Mathlib does not give"}
Cho $C = \{ [s^3 : s^2t : st^2 : t^3] \} \subseteq \mathbb{P}^3$ là đường bậc ba xoắn, trên một trường $k$ có đặc số bất kỳ.

1. $C = V(xz - y^2, \ xw^2 - 2yzw + z^3)$. Vậy $C$ là một giao đầy đủ theo nghĩa tập hợp.
2. $C$ không là một giao đầy đủ.
:::

::: proof
1. Với $(x, y, z, w) = (s^3, s^2t, st^2, t^3)$ cả hai đa thức bằng $0$: đa thức thứ hai là $s^3t^6(1 - 2 + 1)$. Bây giờ cho $p = [x : y : z : w]$ là một điểm mà cả hai triệt tiêu. Nếu $x = 0$ thì $y^2 = 0$, nên $y = 0$, và khi đó $z^3 = 0$. Vậy $p = [0 : 0 : 0 : 1]$, nằm trên $C$ với $s = 0$. Nếu $x \ne 0$ thì ta có thể lấy $x = 1$. Khi đó $z = y^2$, và đa thức thứ hai trở thành $w^2 - 2y^3w + y^6 = (w - y^3)^2$. Vậy $w = y^3$ và $p = [1 : y : y^2 : y^3] \in C$.
2. Iđêan $I(C)$ được sinh bởi ba dạng bậc hai $xz - y^2$, $xw - yz$ và $yw - z^2$ của @eq:vdim-three-quadrics (@prop:pvar-twisted-cubic). Không thể sinh ra nó bằng hai phần tử (A7, @prop:kpit-twisted-cubic).
:::

Bình phương trong chứng minh là lý do của sự khác nhau. Mặt bậc ba tiếp xúc với mặt nón $xz = y^2$ tại mọi điểm của $C$ trừ $[1 : 0 : 0 : 0]$ và $[0 : 0 : 0 : 1]$. Tại điểm thứ nhất trong hai điểm này mặt bậc ba có kỳ dị, và điểm thứ hai là đỉnh của mặt nón. Vậy mặt bậc ba cắt ra $C$ hai lần. Không có hai mặt bậc hai nào là đủ (@exr:vdim-two-quadrics). Vào năm 2021 người ta chưa biết mọi đường cong bất khả quy trong $\mathbb{P}^3$ có là một giao đầy đủ theo nghĩa tập hợp hay không [@hartshornepolini2021]. Với đặc số $0$ câu trả lời còn để ngỏ ngay cả cho đường cong gồm các điểm $[s^4 : s^3t : st^3 : t^4]$ [@hartshornepolini2021].

## Các tập đơn thức

Nếu mọi phương trình là các đơn thức thì số chiều là một phép tìm kiếm qua hữu hạn trường hợp. Một tập đơn thức triệt tiêu trên không gian con tọa độ mà ở đó các biến trong $S$ là tự do và các biến khác bằng $0$ khi và chỉ khi không đơn thức nào có mọi biến của nó trong $S$. Tập không điểm là hợp của các không gian con này, như các ví dụ đầu tiên trong @sec:vdim-opening cho thấy.

::: algorithm alg:vdim-monomial (Số chiều của tập không điểm của các đơn thức)
*Đầu vào:* các đơn thức $f_1, \dots, f_m$ theo $x_1, \dots, x_n$. *Đầu ra:* $\dim V(f_1, \dots, f_m) \subseteq \mathbb{A}^n$, và $-1$ cho tập rỗng.

1. Duyệt qua mọi tập con $S$ của tập các biến.
2. Gọi $S$ là tốt nếu mọi $f_i$ chứa một biến không nằm trong $S$.
3. Trả về số phần tử lớn nhất của một $S$ tốt, và $-1$ nếu không có tập nào.
:::

Một tập biến được lưu dưới dạng các bit của một số nguyên. Các số `mons` giữ các biến của các đơn thức.

```go file=examples/G7/dimension/dimension.go region=monomial
best := -1
for s := uint(0); s < 1<<n; s++ { // s is the set of the variables that are free
    ok := true
    for _, m := range mons {
        if m&^s == 0 { // all variables of m are free, so m is not 0 on the subspace
            ok = false
        }
    }
    if ok {
        best = max(best, bits.OnesCount(s))
    }
}
return best
```

## Đếm điểm

Trên một trường hữu hạn $\mathbb{F}_q$ có $q$ phần tử ta có thể đếm. Không gian $\mathbb{A}^r$ có $q^r$ điểm với các tọa độ trong $\mathbb{F}_q$. Vậy một đa tạp có số chiều $r$ nên có khoảng $q^r$ điểm. Ta hãy thử điều này với các đa tạp định thức.

::: example ex:vdim-rank-count (Đếm các ma trận có hạng nhỏ)
Đếm các cặp $(B, C)$ gồm một ma trận $m \times s$ và một ma trận $s \times n$ trên $\mathbb{F}_q$, cả hai có hạng $s$. Các cột của $B$ được chọn lần lượt, mỗi cột nằm ngoài không gian sinh bởi các cột trước nó. Vậy có $\prod_{i < s} (q^m - q^i)$ ma trận $B$, và tương tự có $\prod_{i < s}(q^n - q^i)$ ma trận $C$. Theo song ánh @eq:vdim-rank-fibre, trên $\mathbb{F}_q$, mỗi ma trận có hạng $s$ đến từ đúng $\lvert \mathrm{GL}_s(\mathbb{F}_q) \rvert$ cặp. Vậy số các ma trận $m \times n$ có hạng nhiều nhất là $r$ là
$$ \sum_{s = 0}^{r} \ \prod_{i = 0}^{s - 1} \frac{(q^m - q^i)(q^n - q^i)}{q^s - q^i} . $$ {#eq:vdim-rank-count}
Với các ma trận $2 \times 3$ có hạng nhiều nhất là $1$ ta được
$$ 1 + \frac{(q^2 - 1)(q^3 - 1)}{q - 1} = q^4 + q^3 - q . $$
Số này là $22$ với $q = 2$ và $105$ với $q = 3$. Hạng tử cao nhất $q^4$ phù hợp với $\dim M_1 = 4$ từ @prop:vdim-determinantal.
:::

::: algorithm alg:vdim-rank-count (Số các ma trận có hạng nhiều nhất là r)
*Đầu vào:* $m$, $n$, $r$ và $q$ với $0 \le r \le \min(m, n)$. *Đầu ra:* số các ma trận $m \times n$ trên $\mathbb{F}_q$ có hạng nhiều nhất là $r$.

1. Với $s = 0, \dots, r$ nhân các nhân tử $(q^m - q^i)(q^n - q^i)$ và các nhân tử $q^s - q^i$ với $i < s$.
2. Chia tích thứ nhất cho tích thứ hai, và cộng các thương.
:::

```go file=examples/G7/dimension/dimension.go region=rank
total := 0
for s := 0; s <= r; s++ {
    pairs, group := 1, 1 // the pairs (B, C) of rank s, and the group GL_s
    for i := range s {
        pairs *= (pow(q, m) - pow(q, i)) * (pow(q, n) - pow(q, i))
        group *= pow(q, s) - pow(q, i)
    }
    total += pairs / group
}
return total
```

Phép thử của chương trình này liệt kê mọi ma trận $2 \times 3$ với $q = 2, 3, 5$ và tìm hạng của mỗi ma trận bằng phép khử. Nó được $22$, $105$ và $745$ ma trận có hạng nhiều nhất là $1$, giống như công thức. Các con số cho các đơn thức $xy$, $yz$, $zx$ được tìm theo cùng cách: $4$, $7$ và $13$ điểm trong $\mathbb{A}^3$. Đó là $3q - 2$, nên số chiều là $1$, như phép tìm kiếm nói. @fig:vdim-count so sánh sự tăng trưởng.

::: figure fig:vdim-count {fig=g7-vdim-count width=0.72}
Số điểm trên $\mathbb{F}_q$ với thang lôgarit trên cả hai trục. Từ dưới lên: $V(xy, yz, zx)$, mặt nón $xz = y^2$, và các ma trận có hạng nhiều nhất là $1$ với các cỡ $2 \times 2$ và $2 \times 3$. Độ dốc của mỗi dãy điểm tiến dần đến số chiều.
:::

Quy tắc này là một định lý của Lang và Weil [@langweil1954]. Cho $k$ là một bao đóng đại số của $\mathbb{F}_q$. Cho $X \subseteq \mathbb{A}^n$ hoặc $X \subseteq \mathbb{P}^n$ là một đa tạp có số chiều $r$, là tập không điểm của các đa thức với các hệ số trong $\mathbb{F}_q$. Giả sử $X$ bất khả quy *trên $k$*. Viết $X(\mathbb{F}_{q^m})$ cho tập các điểm của $X$ với các tọa độ trong $\mathbb{F}_{q^m}$. Khi đó có một hằng số $c$ với
$$ \bigl\lvert \, \lvert X(\mathbb{F}_{q^m}) \rvert - q^{mr} \, \bigr\rvert \le c\, q^{m(r - 1/2)} \qquad \text{với mọi } m \ge 1 . $$ {#eq:vdim-lang-weil}
Hằng số này chỉ phụ thuộc vào $n$, vào $r$ và vào bậc của $X$, một con số mà Chương 7 định nghĩa. Ta không chứng minh điều này ở đây. @exr:vdim-lang-weil cho một cận sơ cấp, và nó cho thấy vì sao $X$ phải bất khả quy trên $k$ chứ không chỉ trên $\mathbb{F}_q$.

::: pitfall pit:vdim-counting (Một trường là không đủ)
Các điểm trên một trường hữu hạn nói rất ít về số chiều. Đường cong $x^2 + y^2 = 0$ trên $\mathbb{F}_3$ có điểm $(0, 0)$ và không có điểm nào khác với các tọa độ trong $\mathbb{F}_3$. Trên $\mathbb{F}_9$, là trường chứa $i$ với $i^2 = -1$, nó có $17$ điểm.
:::

::: check chk:vdim-computing
1. Mọi siêu mặt trong $\mathbb{P}^n$ có là một giao đầy đủ không? Hợp của một mặt phẳng và một đường thẳng không nằm trong nó, trong $\mathbb{P}^3$, có là một giao đầy đủ theo nghĩa tập hợp không?
2. Dùng @alg:vdim-monomial bằng tay cho $xy$, $yz$, $zw$ trong $\mathbb{A}^4$.
3. Một đa tạp thỏa mãn các giả thiết của định lý Lang và Weil có $q^{3m} + q^{2m}$ điểm trên $\mathbb{F}_{q^m}$ với mọi $m$. Số chiều của nó là gì?
:::
