---
title: Thành phần liên thông
source: content/N3-real-analysis/06-connectedness/04-mcon-components.md
source_hash: "4f0978e5"
translator: agent
reviewed_by: ""
---

Một không gian có một phép tách thì rã thành các mảnh. Mục này tìm các mảnh liên thông lớn nhất, và sau đó một dạng thô hơn của chúng mà một chương trình có thể tính được.

## Thành phần liên thông và các tính chất của chúng

::: definition def:mcon-component (Thành phần liên thông)
Cho $X$ là một không gian mêtric và cho $x \in X$. **Thành phần liên thông** của $x$ là hợp $C(x)$ của mọi tập con liên thông của $X$ chứa $x$.
:::

::: lean def:mcon-component
:::

::: theorem thm:mcon-components (Các thành phần liên thông)
Cho $X$ là một không gian mêtric.

1. Mỗi thành phần liên thông $C(x)$ là liên thông, và mỗi tập liên thông chứa $x$ nằm trong $C(x)$.
2. Hai thành phần liên thông thì bằng nhau hoặc rời nhau, nên các thành phần liên thông tạo thành một phân hoạch của $X$.
3. Mỗi tập con liên thông của $X$ nằm trong một thành phần liên thông.
4. Mỗi thành phần liên thông là đóng. Nếu có hữu hạn thành phần liên thông, thì mỗi thành phần cũng là mở.
:::

::: proof
*Phần 1.* Tập $\{ x \}$ liên thông, nên $C(x)$ là một hợp của các tập liên thông có điểm chung $x$. Nó liên thông theo @prop:mcon-unions. Khẳng định thứ hai là định nghĩa.

*Phần 2.* Giả sử $z \in C(x) \cap C(y)$. Theo @prop:mcon-unions, tập $C(x) \cup C(y)$ liên thông. Nó chứa $x$, nên nó nằm trong $C(x)$ theo phần 1, và $C(y) \subseteq C(x)$. Tương tự, $C(x) \subseteq C(y)$. Mỗi điểm $x$ nằm trong thành phần liên thông của chính nó, nên các thành phần liên thông phủ $X$.

*Phần 3.* Một tập liên thông $A$ chứa một điểm $x$ thì nằm trong $C(x)$ theo phần 1.

*Phần 4.* Bao đóng của $C(x)$ liên thông theo @prop:mcon-closure, và nó chứa $x$. Vậy nó nằm trong $C(x)$, và $C(x)$ đóng. Nếu có hữu hạn thành phần liên thông, phần bù của một thành phần là hợp của các thành phần còn lại. Nó là một hợp hữu hạn của các tập đóng, và do đó nó đóng. Vậy thành phần đó là mở.
:::

::: lean thm:mcon-components
:::

@fig:mcon-components cho thấy một tập có ba thành phần liên thông.

::: figure fig:mcon-components {fig=n3-mcon-components width=0.75}
Một tập có ba thành phần liên thông: một miền $C_1$, một đường tròn $C_2$ và một đoạn thẳng $C_3$. Mỗi thành phần là một tập liên thông, và không tập con liên thông nào của tập này giao với hai trong số chúng.
:::

Một không gian là liên thông khi và chỉ khi nó có nhiều nhất một thành phần liên thông. Các thành phần liên thông là các lớp của quan hệ “có một tập liên thông chứa cả $x$ và $y$”. Theo các phần 1 và 2, quan hệ này là một quan hệ tương đương.

::: example ex:mcon-open-line (Các tập mở của đường thẳng)
Cho $U \subseteq \mathbb{R}$ mở. Thành phần liên thông $C(x)$ của một điểm $x \in U$ là liên thông, nên nó là một khoảng theo @thm:mcon-intervals. Nó là mở: với $y \in C(x)$ có một $r > 0$ với $(y - r, y + r) \subseteq U$, và khoảng này giao với $C(x)$, nên nó nằm trong $C(x)$ theo @prop:mcon-unions và phần 1. Vậy $U$ là một hợp rời của các khoảng mở. Mỗi khoảng chứa một số hữu tỉ, và các khoảng khác nhau chứa các số hữu tỉ khác nhau. Vậy có đếm được các khoảng như vậy.
:::

Phần cuối của @thm:mcon-components cần hữu hạn thành phần liên thông. Trong ví dụ tiếp theo, mỗi thành phần liên thông là một điểm, và không điểm nào là một tập mở.

## Không gian hoàn toàn không liên thông

::: definition def:mcon-totally-disconnected (Không gian hoàn toàn không liên thông)
Một không gian mêtric là **hoàn toàn không liên thông** khi mỗi thành phần liên thông của nó là một điểm đơn lẻ.
:::

::: lean def:mcon-totally-disconnected
:::

Một cách tương đương, không tập con liên thông nào có hai điểm trở lên. Một tập con liên thông $A$ của một không gian con $Y \subseteq X$ là liên thông khi xem như một tập con của $X$, vì nó có cùng mêtric. Ta dùng điều này trong các ví dụ.

::: example ex:mcon-totally-disconnected (Các không gian hoàn toàn không liên thông)
1. Không gian $\mathbb{Q}$ hoàn toàn không liên thông. Một tập liên thông $A \subseteq \mathbb{Q}$ là một tập con liên thông của $\mathbb{R}$, nên nó là một khoảng. Nếu nó có hai điểm $x < y$, nó sẽ chứa các số vô tỉ nằm giữa chúng.
2. Tập Cantor $C$ hoàn toàn không liên thông. Một tập con liên thông của $C$ là một khoảng, và $C$ không chứa khoảng nào có độ dài dương theo @thm:cpt-cantor-set.
3. Một không gian với một siêu mêtric, chẳng hạn $\mathbb{Q}_p$ của @def:cmpl-p-adic-numbers, là hoàn toàn không liên thông. Cho $A$ chứa hai điểm $x \ne y$, và đặt $r = d(x, y)$. Theo @thm:ms-ultrametric-balls, mỗi điểm của hình cầu mở $B = B(x, r)$ là một tâm của nó. Vậy hai hình cầu như vậy thì bằng nhau hoặc rời nhau, và phần bù của $B$ là một hợp của các hình cầu mở bán kính $r$. Vậy $B$ vừa mở vừa đóng, và nó chứa $x$ nhưng không chứa $y$. Vậy $(A \cap B, A \setminus B)$ là một phép tách của $A$.
4. Một không gian với mêtric rời rạc là hoàn toàn không liên thông, theo @ex:mcon-not-connected.
:::

Trong $\mathbb{Q}$ và trong tập Cantor, các thành phần liên thông không mở. Vậy một không gian hoàn toàn không liên thông có thể có các điểm không cô lập. Tập Cantor compact, không có điểm cô lập, và hoàn toàn không liên thông. Một định lý của Brouwer nói rằng mỗi không gian mêtric compact khác rỗng có ba tính chất này đều đồng phôi với tập Cantor. Cuốn sách này không chứng minh định lý đó.

## Xích các bước nhỏ

Một cách thứ hai để tách một không gian là xét các mảnh của nó cách nhau bao xa.

::: definition def:mcon-epsilon-chain (ε-xích)
Cho $\varepsilon > 0$. Một **ε-xích** từ $x$ tới $y$ trong một không gian mêtric $X$ là một danh sách hữu hạn các điểm $x = x_0, x_1, \dots, x_m = y$ của $X$ với $d(x_{k-1}, x_k) < \varepsilon$ với $k = 1, \dots, m$.
:::

Viết $x \sim_\varepsilon y$ khi một ε-xích nối $x$ với $y$. Đây là một quan hệ tương đương: ta có thể đảo ngược một xích, và ta có thể nối hai xích tiếp nhau. Các lớp của nó là các [ε-thành phần]{.idx} của $X$.

::: proposition prop:mcon-epsilon-chain (Xích trong một không gian liên thông)
Cho $\varepsilon > 0$. Mỗi ε-thành phần của một không gian mêtric $X$ vừa mở vừa đóng. Nếu $X$ liên thông, thì một ε-xích nối hai điểm bất kỳ của nó.
:::

::: proof
Cho $E$ là ε-thành phần của $x$. Nếu $y \in E$ và $d(y, z) < \varepsilon$, thì một xích từ $x$ tới $y$, nối thêm $z$, là một xích từ $x$ tới $z$. Vậy $B(y, \varepsilon) \subseteq E$, và $E$ mở. Phần bù của $E$ là hợp của các ε-thành phần còn lại, nên nó mở, và $E$ đóng. Nếu $X$ liên thông, thì $E = X$ theo @prop:mcon-two-values.
:::

Mỗi thành phần liên thông là một tập liên thông theo phần 1 của @thm:mcon-components, nên theo mệnh đề nó nằm trong một ε-thành phần. Chiều đảo của mệnh đề không đúng. Hai điểm bất kỳ của $\mathbb{Q}$ được nối bởi một ε-xích với mỗi $\varepsilon$, với các bước có độ dài hữu tỉ nhỏ hơn $\varepsilon$, nhưng $\mathbb{Q}$ không liên thông. Với các không gian compact, chiều đảo đúng (@exr:mcon-epsilon-chains).

Một chương trình có thể tính các ε-thành phần của một tập hữu hạn điểm. Tập này là một đồ thị trong đó hai điểm kề nhau khi khoảng cách của chúng nhỏ hơn $\varepsilon$, và các ε-thành phần là các phần liên thông của đồ thị này. Một rừng union-find giữ các lớp đã tìm được cho tới lúc đó. Mỗi lớp là một cây, và gốc của cây là tên của lớp.

::: algorithm alg:mcon-epsilon-chains (Các ε-thành phần của một tập hữu hạn)
1. cho các điểm $p_1, \dots, p_n$ của một không gian mêtric và $\varepsilon > 0$
2. tạo $n$ lớp $\{ p_1 \}, \dots, \{ p_n \}$, và đặt $c = n$
3. với mỗi cặp $i < j$
4. | nếu $d(p_i, p_j) < \varepsilon$ và $p_i$, $p_j$ nằm trong các lớp khác nhau
5. | | hợp hai lớp lại, và giảm $c$ đi $1$
6. trả về các lớp và số lượng $c$ của chúng
:::

Sau khi xét mọi cặp, hai điểm cùng một lớp khi và chỉ khi có một xích các điểm kề nhau nối chúng, nên các lớp là các ε-thành phần. Chương trình Go duyệt các cặp như dưới đây. Lời gọi `f.union(i, j)` hợp các lớp của $i$ và $j$, và nó báo lại chúng có khác nhau hay không.

```go file=examples/N3/components/components.go region=chains
for j := i + 1; j < len(pts); j++ {
    if Dist(pts[i], pts[j]) < eps && f.union(i, j) {
        count-- // two ε-components merge into one
    }
}
```

Chương trình kiểm tra mọi cặp, nên khối lượng công việc của nó tăng theo $n^2$. Với các điểm của đường thẳng theo thứ tự tăng dần, chỉ cần so sánh các điểm liền kề, và các phép kiểm thử kiểm tra rằng hai phương pháp cho cùng kết quả trên $300$ điểm ngẫu nhiên.

Các phép kiểm thử cũng chạy chương trình trên $2^{11}$ đầu mút của các khoảng ở bước $10$ của cách dựng tập Cantor trong @sec:cpt-cantor-set. Hai khoảng ở bước $j$ cách nhau ít nhất $3^{-j}$. Vậy với $3^{-(j+1)} < \varepsilon \le 3^{-j}$ và $j < 10$, các khe có độ dài $3^{-j}$ trở lên vẫn hở, các khe nhỏ hơn khép lại, và có $2^j$ ε-thành phần. Khi $\varepsilon \to 0$, số lượng này tăng không bị chặn, và điều này khớp với sự kiện tập Cantor hoàn toàn không liên thông. @exr:mcon-epsilon-components-compute áp dụng chương trình cho các mẫu của các tập khác.

::: check chk:mcon-components
1. Tìm các thành phần liên thông của $\{ x \in \mathbb{R} : \sin x \ne 0 \}$.
2. Các thành phần liên thông của $\mathbb{Z}$ là gì? Của $\mathbb{R} \setminus \mathbb{Z}$ là gì?
3. Tìm các ε-thành phần của $\{ 0, 1, 3, 7 \} \subseteq \mathbb{R}$ với $\varepsilon = 1.5$, $2.5$ và $5$.
:::
