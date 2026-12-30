---
title: "Xóa và co"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/03-ttp-recursion.md
source_hash: "4c9738dc"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng đa thức của @def:ttp-tutte tuân theo luật của lượt đi trong @sec:ttp-opening. Mỗi phần tử là một phần tử khuyên, một phần tử đối khuyên, hoặc không thuộc loại nào trong hai loại đó, và mỗi trường hợp có luật riêng của nó.

::: theorem thm:ttp-recursion (Xóa và co) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ và cho $e \in E$.

1. Nếu $e$ là một phần tử khuyên, thì $T(M; x, y) = y \, T(M \setminus e; x, y)$.
2. Nếu $e$ là một phần tử đối khuyên, thì $M \setminus e = M / e$ và $T(M; x, y) = x \, T(M / e; x, y)$.
3. Nếu $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên, thì $T(M; x, y) = T(M \setminus e; x, y) + T(M / e; x, y)$.
:::

::: proof
Kế hoạch: tách tổng @eq:ttp-tutte thành phần của các tập $A \subseteq E \setminus \{e\}$ và phần của các tập $A \cup \{e\}$, và so sánh mỗi phần với tổng cho một minor. Cho $r$ là hàm hạng của $M$ và đặt $E' = E \setminus \{e\}$. Theo @def:mdm-minor, trong phép xóa $M \setminus e$, tập $A \subseteq E'$ có hạng $r(A)$, và trong phép co $M / e$, nó có hạng $r(A \cup \{e\}) - r(\{e\})$. Các tập $A$ và $A \cup \{e\}$ cho các hạng tử
$$ \begin{aligned} t_0(A) &= (x - 1)^{r(E) - r(A)} \, (y - 1)^{\lvert A \rvert - r(A)} , \\ t_1(A) &= (x - 1)^{r(E) - r(A \cup \{e\})} \, (y - 1)^{\lvert A \rvert + 1 - r(A \cup \{e\})} , \end{aligned} $$
và $T(M) = \sum_{A \subseteq E'} \bigl( t_0(A) + t_1(A) \bigr)$.

Phần 1. Cho $e$ là một phần tử khuyên, nên $r(\{e\}) = 0$. Với $A \subseteq E'$ ta có $r(A) \le r(A \cup \{e\}) \le r(A) + r(\{e\}) = r(A)$, theo (R2) và (R3) của @thm:mtd-rank. Vậy $r(A \cup \{e\}) = r(A)$, kể cả với $A = E'$, và $r(E') = r(E)$. Khi đó $t_0(A)$ là hạng tử của $A$ trong $T(M \setminus e)$, và $t_1(A) = (y - 1) \, t_0(A)$. Vậy $T(M) = (1 + (y - 1)) \, T(M \setminus e) = y \, T(M \setminus e)$.

Phần 2. Cho $e$ là một phần tử đối khuyên. Khi đó $e$ nằm trong mọi cơ sở, nên $E'$ không chứa cơ sở nào, và $r(E') < r(E)$. Với một cơ sở $B$, tập $B \setminus \{e\}$ nằm trong $E'$ và có hạng $r(E) - 1$. Vậy $r(E') = r(E) - 1$. Cho $A \subseteq E'$. Nếu $r(A \cup \{e\}) = r(A)$, thì $e \in \operatorname{cl}(A) \subseteq \operatorname{cl}(E')$ theo @def:mtd-closure và @thm:mtd-closure, và $r(E) = r(E' \cup \{e\}) = r(E')$, điều này sai. Vậy $r(A \cup \{e\}) = r(A) + 1$. Vì $r(\{e\}) = 1$, trong phép co tập $A$ có hạng $r(A \cup \{e\}) - 1 = r(A)$, chính là hạng của nó trong phép xóa. Vậy $M / e = M \setminus e$. Trong $T(M \setminus e)$, tập $A$ có hạng tử $(x - 1)^{r(E') - r(A)} (y - 1)^{\lvert A \rvert - r(A)}$. Gọi hạng tử đó là $s(A)$. Khi đó $t_0(A) = (x - 1) \, s(A)$ và $t_1(A) = s(A)$. Vậy $T(M) = ((x - 1) + 1) \, T(M \setminus e) = x \, T(M / e)$.

Phần 3. Bây giờ $e$ không là phần tử khuyên, nên $r(\{e\}) = 1$. Nó không là phần tử đối khuyên, nên có một cơ sở không chứa $e$, và $r(E') = r(E)$. Khi đó $t_0(A)$ là hạng tử của $A$ trong $T(M \setminus e)$, vì hạng của $M \setminus e$ là $r(E') = r(E)$. Phép co có hàm hạng $r''(A) = r(A \cup \{e\}) - 1$, với $r''(E') = r(E) - 1$. Vậy
$$ r(E) - r(A \cup \{e\}) = r''(E') - r''(A) , \qquad \lvert A \rvert + 1 - r(A \cup \{e\}) = \lvert A \rvert - r''(A) , $$
và $t_1(A)$ là hạng tử của $A$ trong $T(M / e)$. Lấy tổng theo $A \subseteq E'$, ta được $T(M) = T(M \setminus e) + T(M / e)$.
:::

Với một phần tử khuyên $e$, ta cũng có $M / e = M \setminus e$, vì $r(A \cup \{e\}) - r(\{e\}) = r(A)$. Vậy với một phần tử khuyên hoặc một phần tử đối khuyên, hai minor trùng nhau, và định lý nhân với $y$ hoặc với $x$ thay vì cộng.

## Thứ tự không quan trọng

Định lý cho một cách tính $T(M)$: chọn một phần tử, áp dụng trường hợp phù hợp, và tiếp tục với các minor cho đến khi không còn phần tử nào. Matroid rỗng có $T = 1$. Các thứ tự khác nhau của các phần tử cho các cây minor khác nhau. Chúng đều cho cùng một đa thức, vì mỗi bước là một đẳng thức giữa các giá trị của một đa thức duy nhất, đa thức được định nghĩa bởi tổng @eq:ttp-tutte, hoàn toàn không dùng thứ tự. Đó chính là ý nghĩa của việc bắt đầu từ tổng.

Hai sự kiện suy ra ngay bằng quy nạp theo $\lvert E \rvert$. Thứ nhất, các hệ số của $T(M)$ là số nguyên và đều $\ge 0$, vì mỗi bước nhân với $x$ hoặc $y$, hoặc cộng. Thứ hai, nếu $M$ gồm $i$ phần tử đối khuyên và $j$ phần tử khuyên, thì $T(M) = x^i y^j$, vì không bước nào cộng.

Với một đa đồ thị $G$, các phần tử khuyên của $M(G)$ là các khuyên của $G$. Các phần tử đối khuyên là các [[bridge|cầu]]: theo @eq:mtd-graph-rank, $r(E \setminus \{e\}) < r(E)$ khi và chỉ khi việc bỏ $e$ làm tăng số thành phần liên thông. Phép xóa và phép co của matroid đi theo phép xóa và phép co của đồ thị, $M(G) \setminus e = M(G \setminus e)$ và $M(G) / e = M(G / e)$, như @sec:mdm-minors chỉ ra. Vậy @fig:ttp-tree tính được $T(G)$: bốn lá của nó có
$$ T = x^3, \quad x^2 + x + y, \quad x(x + y), \quad y(x + y) , $$
và tổng của chúng là @eq:ttp-diamond. Chương trình dưới đây tính $T$ theo cách này, với cách chọn phần tử tiếp theo là một tham số.

```go file=examples/D13/tutte/tutte.go region=recursion
// ByRecursion returns T(M; x, y) by the recursion of Section 11.3. The function
// pick chooses the element to remove from the set of the elements that are left;
// nil means the least element. A loop gives the factor y, a coloop the factor x,
// and any other element e gives T(M \ e) + T(M / e). The empty matroid gives 1.
func ByRecursion(m *matroid.Matroid, pick func(rest Set) int) Poly {
    if pick == nil {
        pick = func(rest Set) int { return least(rest) }
    }
    return recurse(minor{m, 0, 0}, pick)
}

func recurse(q minor, pick func(Set) int) Poly {
    s := q.rest()
    if s == 0 {
        return Poly{{1}}
    }
    e := pick(s)
    bit := Set(1) << uint(e)
    switch {
    case q.isLoop(e):
        return shift(recurse(minor{q.m, q.c, q.d | bit}, pick), 0, 1)
    case q.isColoop(e):
        return shift(recurse(minor{q.m, q.c | bit, q.d}, pick), 1, 0)
    }
    del := recurse(minor{q.m, q.c, q.d | bit}, pick)
    con := recurse(minor{q.m, q.c | bit, q.d}, pick)
    return add(del, con)
}
```

Các phép thử của `examples/D13/tutte` so sánh kết quả này với tổng theo các tập con, kể cả khi phần tử tiếp theo được chọn ngẫu nhiên. Chúng dùng mọi matroid có nhiều nhất năm phần tử, $K_4$, $K_5$, matroid Fano và matroid không Fano, matroid Vámos và 200 đa đồ thị ngẫu nhiên có khuyên và cạnh song song.

## Các bảng

Các matroid đều có nhiều nhất bốn phần tử có các đa thức sau. Cột $r = 0$ là $y^n$ và đường chéo $r = n$ là $x^n$, đúng như các phần tử khuyên và các phần tử đối khuyên cho biết trước.

| $n$ | $r = 0$ | $r = 1$ | $r = 2$ | $r = 3$ | $r = 4$ |
|---|---|---|---|---|---|
| $1$ | $y$ | $x$ | | | |
| $2$ | $y^2$ | $x + y$ | $x^2$ | | |
| $3$ | $y^3$ | $x + y + y^2$ | $x^2 + x + y$ | $x^3$ | |
| $4$ | $y^4$ | $x + y + y^2 + y^3$ | $x^2 + 2x + 2y + y^2$ | $x^3 + x^2 + x + y$ | $x^4$ |

Hàng $n = 4$ đối xứng dưới phép $r \mapsto 4 - r$ khi đổi chỗ $x$ và $y$, đúng như @prop:ttp-duality cho biết trước với $U_{r,n}^{*} = U_{n-r,n}$. Chu trình $C_n$ có $n$ cạnh có matroid $U_{n-1,n}$, nên đường chéo kề với $r = n$ cho $T(C_2) = x + y$, $T(C_3) = x^2 + x + y$ và $T(C_4) = x^3 + x^2 + x + y$.

Với $K_4$, ta xóa và co cạnh $12$. Phép xóa là đồ thị $G$ của @eq:ttp-diamond. Phép co $K_4 / 12$ là một tam giác có hai cạnh được nhân đôi. Trong tam giác đó, ta xóa và co một trong hai cạnh song song của một cạnh kép, và cứ tiếp tục như vậy. Bảng cho thấy các bước, với các đa thức từ chương trình và từ phép tính tay.

| đồ thị | $T$ |
|---|---|
| tam giác có một cạnh kép | $x^2 + x + y + xy + y^2$ |
| $K_4 / 12$, một tam giác có hai cạnh kép | $x^2 + x + y + 2xy + 2y^2 + y^3$ |
| $K_4 \setminus 12 = G$ | $x^3 + 2x^2 + x + 2xy + y + y^2$ |
| $K_4$ | $x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$ |

Hàng cuối là tổng của hai hàng ngay trên nó. @fig:ttp-grid cho thấy các hệ số của nó.

::: check chk:ttp-recursion

1. Tính $T(U_{1,3})$ bằng @thm:ttp-recursion, và ở mỗi bước nói rõ phần tử là phần tử khuyên, phần tử đối khuyên hay không thuộc loại nào trong hai loại đó.
2. Cho $M$ có một phần tử đối khuyên $e$. Từ @thm:ttp-recursion, chỉ ra rằng $T(M; x, y)$ chia hết cho $x$.
3. Kiểm tra hàng đầu tiên của bảng $K_4$: xóa và co cạnh đơn của tam giác có một cạnh kép.
:::
