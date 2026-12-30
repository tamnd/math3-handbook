---
title: "Các mặt"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/04-pldy-faces.md
source_hash: "b4e2347b"
translator: agent
reviewed_by: ""
---

Một hình lập phương có các góc, các cạnh và các mặt vuông. Ta có thể tìm ra từng thứ bằng một hàm tuyến tính. Trên hình lập phương $[0, 1]^3$, hàm $x_1$ có giá trị lớn nhất là 1, và nó có giá trị này trên cả một mặt vuông. Hàm $x_1 + x_2$ lớn nhất trên một cạnh, và $x_1 + x_2 + x_3$ lớn nhất tại một góc. Ta định nghĩa các phần như thế cho mọi tập đa diện theo cách này.

## Bất đẳng thức hợp lệ và mặt

Nhắc lại rằng một [[polyhedron-convex|tập đa diện]] là một tập $P = \{x \in \mathbb{R}^n : Ax \le b\}$ với hữu hạn hàng (@def:cvxs-polyhedron). Nó có thể rỗng và có thể không bị chặn.

::: definition def:pldy-face (Bất đẳng thức hợp lệ, mặt)
Cho $P$ là một tập đa diện trong $\mathbb{R}^n$, $c$ là một vectơ hàng và $\delta$ là một số.

1. Bất đẳng thức $cx \le \delta$ là một **bất đẳng thức hợp lệ** của $P$ nếu nó đúng với mỗi $x \in P$.
2. Một **mặt của tập đa diện** $P$ là một tập $\{x \in P : cx = \delta\}$, trong đó $cx \le \delta$ là một bất đẳng thức hợp lệ của $P$. Ta nói rằng bất đẳng thức *xác định* mặt này.
:::

::: lean def:pldy-face
:::

Hàng $c = 0$ được phép dùng. Bất đẳng thức $0x \le 0$ xác định mặt $P$, và $0x \le 1$ xác định mặt rỗng. *Vậy trong tập sách này, $P$ và $\emptyset$ là các mặt của $P$.* Các mặt còn lại là các mặt *thực sự*. Với $P$ khác rỗng, bất đẳng thức cũng có thể quá yếu: $x_1 \le 5$ hợp lệ với hình lập phương và xác định mặt rỗng.

Các bất đẳng thức hợp lệ của một tập đa diện là những bất đẳng thức mà các hàng của nó chứng minh được.

::: corollary cor:pldy-valid (Mọi bất đẳng thức hợp lệ)
Cho $P = \{x : Ax \le b\}$ khác rỗng. Khi đó $cx \le \delta$ hợp lệ với $P$ khi và chỉ khi có $y \ge 0$ với $yA = c$ và $yb \le \delta$.
:::

::: proof
Nếu $y$ là một vectơ như thế và $x \in P$, thì $cx = yAx \le yb \le \delta$. Ngược lại, cho bất đẳng thức hợp lệ. Khi đó $\max \{cx : x \in P\}$ hữu hạn, và dạng chính của tính đối ngẫu (@prop:pldy-duality) cho $y \ge 0$ với $yA = c$ và $yb = \max \{cx : x \in P\} \le \delta$.
:::

::: lean cor:pldy-valid
:::

Với một $P$ rỗng, mọi bất đẳng thức đều hợp lệ, và hệ quả có thể sai. Chẳng hạn, không bội nào của $0x \le -1$ cho $c = 1$.

## Cấu trúc của các mặt

Hãy xét hình vuông $[0, 1]^2$ với các hàng $x_1 \le 1$, $x_2 \le 1$, $-x_1 \le 0$, $-x_2 \le 0$. Hãy làm cho một tập hàng trở thành chặt, tức là thay $\le$ bằng $=$. Không chọn hàng nào thì được hình vuông. Một hàng cho một cạnh. Các hàng 1 và 2 cho góc $(1, 1)$, còn các hàng 1 và 3 cho tập rỗng. Đó là tất cả các mặt: hình vuông, 4 cạnh, 4 góc và $\emptyset$. Định lý sau nói rằng cách này luôn dùng được.

Với một tập $I$ gồm các số thứ tự của hàng, gọi $A_I x \le b_I$ là hệ gồm các hàng đó. Một *mặt cực tiểu* là một mặt khác rỗng không chứa mặt khác rỗng nào khác.

::: theorem thm:pldy-faces (Các mặt của một tập đa diện) {lean="none: Mathlib có IsExposed, không có các mặt của một hệ bất đẳng thức"}
Cho $P = \{x \in \mathbb{R}^n : Ax \le b\}$, trong đó $A$ có $m$ hàng.

1. Một tập khác rỗng $F$ là một mặt của $P$ khi và chỉ khi $F = \{x \in P : A_I x = b_I\}$ với một tập hàng $I$ nào đó. Vậy $P$ có nhiều nhất $2^m$ mặt khác rỗng, và mỗi mặt là một tập đa diện.
2. Cho $F$ là một mặt của $P$. Các mặt của $F$ là đúng các mặt của $P$ nằm trong $F$.
3. Một mặt khác rỗng $F$ là cực tiểu khi và chỉ khi nó là một không gian con afin. Khi đó $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$ với một $I$ nào đó, và $F$ là một tịnh tiến của $\{x : Ax = 0\}$. Vậy mọi mặt cực tiểu đều có số chiều $n - \operatorname{rank} A$.
4. Mỗi mặt khác rỗng chứa một mặt cực tiểu.
5. Một tập $\{v\}$ là một mặt của $P$ khi và chỉ khi $v$ là một góc (một điểm cực biên) của $P$. Nếu $P$ khác rỗng, thì nó có một góc khi và chỉ khi $\operatorname{rank} A = n$.
:::

::: proof
1. Với một tập hàng $I$, gọi $c$ là tổng của các $a_i$ và $\delta$ là tổng của các $b_i$ với $i \in I$. Khi đó $cx \le \delta$ hợp lệ với $P$. Dấu bằng xảy ra khi và chỉ khi mỗi hàng của $I$ là chặt. Với $I = \emptyset$, bất đẳng thức là $0x \le 0$. Ngược lại, cho $F = \{x \in P : cx = \delta\}$ là một mặt khác rỗng. Khi đó $\delta = \max \{cx : x \in P\}$. Theo tính đối ngẫu, có $y \ge 0$ với $yA = c$ và $yb = \delta$. Đặt $I = \{i : y_i > 0\}$. Với $x \in P$ ta có
$$ \delta - cx = yb - yAx = \sum_{i \in I} y_i (b_i - a_i x) . $$
Mỗi số hạng ít nhất bằng 0. Vậy $cx = \delta$ khi và chỉ khi $a_i x = b_i$ với mỗi $i \in I$.
2. Tập rỗng là một mặt của cả hai. Cho $F = \{x \in P : A_I x = b_I\}$ khác rỗng. Nó là tập đa diện có các hàng của $P$ và các hàng $-A_I x \le -b_I$. Theo phần 1, ta được một mặt khác rỗng của $F$ khi làm cho một số trong các hàng đó trở thành chặt. Các hàng mới vốn đã chặt. Vậy ta được $\{x \in P : A_{I \cup J} x = b_{I \cup J}\}$ với một tập $J$ gồm các hàng của $P$, và đây là một mặt của $P$. Ngược lại, cho $G = \{x \in P : cx = \delta\}$ là một mặt của $P$ với $G \subseteq F$. Bất đẳng thức này cũng hợp lệ với $F$, và $G = \{x \in F : cx = \delta\}$.
3. Cho $F$ là cực tiểu, và gọi $I$ là tập *mọi* hàng chặt tại mỗi điểm của $F$. Theo phần 1, $F = \{x \in P : A_I x = b_I\}$. Giả sử có một $z$ với $A_I z = b_I$ và $z \notin F$. Lấy $x \in F$ và đi từ $x$ đến $z$. Trên đường đi, các hàng của $I$ vẫn chặt. Vì $z \notin P$, trên đoạn thẳng có một điểm cuối cùng $x'$ của $P$, và tại đó có một hàng $j$ chặt mà sau $x'$ thì bị vi phạm. Vậy $j \notin I$. Bây giờ $\{u \in F : a_j u = b_j\}$ là một mặt của $P$. Nó chứa $x'$, và nó không phải là cả $F$ vì $j \notin I$. Điều này trái với cách chọn $F$. Vậy $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$, một không gian con afin.

   Ngược lại, cho mặt $F$ là một không gian con afin, và cho $F' = \{x \in F : cx = \delta\}$ là một mặt khác rỗng của $P$ nằm trong $F$, với $cx \le \delta$ trên $F$. Trên một không gian con afin, một hàm tuyến tính bị chặn trên thì là hằng. Vậy $F' = F$, và $F$ là cực tiểu.

   Về các tịnh tiến, cho $F = \{x : A_I x = b_I\}$ là cực tiểu, $x \in F$, và $A_I u = 0$. Khi đó $x + tu \in F \subseteq P$ với mỗi số thực $t$. Vậy $a_j x + t\, a_j u \le b_j$ với mỗi hàng $j$ và mọi $t$, và điều này buộc $a_j u = 0$. Do đó $\{u : A_I u = 0\} = \{u : Au = 0\}$.
4. Theo phần 1, có hữu hạn mặt khác rỗng nằm trong $F$, và $F$ là một trong số đó. Mặt nào không chứa mặt nào khác thì là cực tiểu.
5. Cho $\{v\} = \{x \in P : cx = \delta\}$, và cho $v$ là trung điểm của $p, q \in P$. Khi đó $cp \le \delta$ và $cq \le \delta$ có trung bình là $\delta$, nên cả hai là đẳng thức, và $p = q = v$. Ngược lại, cho $v$ là một góc. Theo @prop:cvxs-extreme-active, có $n$ hàng độc lập $I$ chặt tại $v$. Vậy $\{x \in P : A_I x = b_I\} = \{v\}$ là một mặt. Khẳng định cuối cùng suy ra từ các phần 3 và 4: một mặt cực tiểu là một điểm khi và chỉ khi $\operatorname{rank} A = n$, và một mặt gồm một điểm thì là cực tiểu.
:::

@fig:pldy-faces cho thấy các mặt của ba tập đa diện.

::: figure fig:pldy-faces {fig=c7-pldy-faces width=0.95}
Bên trái: một hình chóp có đáy vuông. Nó có 5 góc, 8 cạnh và 5 mặt hai chiều. Bốn mặt hai chiều gặp nhau tại đỉnh chóp. Ở giữa: một tập đa diện không bị chặn trong mặt phẳng, có 2 góc, 3 cạnh, và chính nó là mặt cuối cùng. Hai trong các cạnh là tia. Bên phải: dải $0 \le x_1 \le 1$ trong mặt phẳng không có góc. Các mặt cực tiểu của nó là hai đường nét đứt.
:::

::: example ex:pldy-pyramid (Các mặt của một hình chóp)
Hình chóp của @fig:pldy-faces là tập các $x \in \mathbb{R}^3$ với
$$ -x_3 \le 0, \qquad x_1 + x_3 \le 1, \quad -x_1 + x_3 \le 1, \quad x_2 + x_3 \le 1, \quad -x_2 + x_3 \le 1 . $$
Đáy là hình vuông có các góc $(\pm 1, \pm 1, 0)$, và đỉnh chóp là $(0, 0, 1)$. Chương trình dưới đây thử cả $2^5 = 32$ tập hàng. Nó tìm được các mặt khác rỗng sau.

| số chiều | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| số mặt | 5 | 8 | 5 | 1 |

Kể cả mặt rỗng thì có 20 mặt. Tại một góc của đáy có ba hàng chặt. Tại đỉnh chóp có bốn hàng 2, 3, 4, 5 chặt. Có nhiều tập hàng khác nhau cùng cho đỉnh chóp: các tập $\{2, 3\}$ và $\{4, 5\}$, bốn tập gồm ba trong các hàng đó, và cả bốn hàng cùng lúc. Đó là 7 trong 32 tập. Nói như C4, đỉnh chóp là một góc suy biến.
:::

```go file=examples/C7/polyhedra/faces.go region=faces
for set := 0; set < 1<<len(rows); set++ {
    var f Face
    var points [][]*big.Rat
    for k, v := range corners { // the corners on which all rows of the set are tight
        on := true
        for i, r := range rows {
            on = on && (set>>i&1 == 0 || Dot(r.A, v).Cmp(r.B) == 0)
        }
        if on {
            f.Corners, points = append(f.Corners, k), append(points, v)
        }
    }
    if len(points) == 0 || seen[fmt.Sprint(f.Corners)] {
        continue // the empty face, or a face that another set of rows gave
    }
    seen[fmt.Sprint(f.Corners)] = true
    f.Dim = Dim(points)
    out = append(out, f)
}
```

Chương trình lưu một mặt bằng danh sách các góc của nó. Cách này đúng với một đa diện lồi, vì theo các phần 2 và 5, một mặt của một đa diện lồi là một đa diện lồi có các góc cũng là góc của $P$. Chương trình xét $2^m$ tập, nên nó là một công cụ cho khoảng 20 hàng.

## Mặt tối ưu

::: corollary cor:pldy-optimal-face (Các điểm tối ưu tạo thành một mặt) {lean="none: một hệ quả ngắn của định lý"}
Cho $P$ là một tập đa diện, và cho $\delta = \max \{cx : x \in P\}$ hữu hạn. Khi đó giá trị lớn nhất đạt được, các điểm tối ưu tạo thành một mặt khác rỗng của $P$, và có một mặt cực tiểu mà mọi điểm trên đó đều tối ưu.
:::

::: proof
Giá trị lớn nhất đạt được theo @prop:pldy-duality. Bất đẳng thức $cx \le \delta$ hợp lệ, và nó xác định tập các điểm tối ưu. Theo phần 4 của @thm:pldy-faces, mặt này chứa một mặt cực tiểu.
:::

Với một đa diện lồi, điều này nói rằng có một góc tối ưu. Ta cần dạng cho mọi tập đa diện vì nhiều tập đa diện của tập sách này không bị chặn. Chẳng hạn, nếu mọi chi phí không âm và ta cực tiểu hóa, thì ta có thể cộng vào mỗi điểm chấp nhận được mọi vectơ có tọa độ không âm. Giá trị nhỏ nhất không thay đổi, và tập đa diện lớn hơn này thường có một mô tả ngắn hơn.

::: check chk:pldy-faces
1. Hãy cho một bất đẳng thức hợp lệ của dải $0 \le x_1 \le 1$ trong $\mathbb{R}^2$ xác định mặt $x_1 = 1$. Những hàng $c$ nào có giá trị lớn nhất hữu hạn trên dải này?
2. Hình lập phương $[0, 1]^3$ có bao nhiêu mặt, kể cả $\emptyset$ và chính hình lập phương? Những tập hàng nào cho mặt rỗng?
3. Tập $\{x \in \mathbb{R}^n : Ax = b\}$ là một tập đa diện. Các mặt của nó là gì, nếu nó khác rỗng?
:::
