---
title: "Các đặc trưng hoán vị"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/04-indr-permutation.md
source_hash: "51cd793c"
translator: agent
reviewed_by: ""
---

Cho $G$ tác động lên một tập hữu hạn $X$. Biểu diễn hoán vị $\mathbb{C}X$ của @def:rgal-permutation có một cơ sở $e_x$ với $ge_x = e_{gx}$. Ma trận của $g$ là một ma trận hoán vị, và vết của nó đếm số điểm mà $g$ giữ cố định. Mục này xem các đặc trưng như vậy là những đặc trưng cảm sinh, và dùng luật thuận nghịch để phân tích chúng.

## Điểm bất động

::: definition def:indr-permutation-character (Đặc trưng hoán vị)
Cho $G$ tác động lên một tập hữu hạn $X$. **Đặc trưng hoán vị** của tác động là đặc trưng $\pi$ của $\mathbb{C}X$, với
$$ \pi(g) = |\{x \in X : gx = x\}|. $$
:::

::: lean def:indr-permutation-character
:::

Giả sử tác động là bắc cầu, lấy $x_0 \in X$, và gọi $H$ là nhóm con ổn định của $x_0$. Ánh xạ $gH \mapsto gx_0$ là một song ánh $G/H \to X$, và nó giao hoán với tác động của $G$. Theo @prop:indr-induced-perm,
$$ \pi = \operatorname{Ind}_H^G 1. $$
Nếu tác động có nhiều quỹ đạo, thì $\pi$ là tổng các đặc trưng hoán vị của các quỹ đạo. Theo luật thuận nghịch, $\langle \pi, 1 \rangle_G = \langle 1, \operatorname{Res}1 \rangle_H = 1$ với một tác động bắc cầu. Trong trường hợp tổng quát, $\langle \pi, 1 \rangle$ là số quỹ đạo, và đó chính là bổ đề Burnside (A3, @thm:act-burnside) phát biểu bằng ngôn ngữ đặc trưng.

## Hạng của một tác động

Nhóm $G$ tác động lên $X \times X$ bởi $g(x, y) = (gx, gy)$. Đường chéo $\{(x, x)\}$ là một quỹ đạo khi $G$ bắc cầu trên $X$.

::: definition def:indr-rank (Hạng)
Cho $G$ tác động bắc cầu lên một tập hữu hạn $X$. **Hạng của tác động bắc cầu** là số quỹ đạo của $G$ trên $X \times X$.
:::

::: lean def:indr-rank
:::

::: definition def:indr-doubly-transitive (Tác động bắc cầu kép)
Cho $G$ tác động lên một tập hữu hạn $X$ với $|X| \ge 2$. Tác động là một **tác động bắc cầu kép**, hay $2$-bắc cầu, nếu với hai cặp bất kỳ $(x, y)$ và $(x', y')$ gồm các điểm phân biệt, có một $g \in G$ với $gx = x'$ và $gy = y'$.
:::

::: lean def:indr-doubly-transitive
:::

Một tác động bắc cầu kép thì bắc cầu. Nó có hạng $2$: các quỹ đạo trên $X \times X$ là đường chéo và tập các cặp điểm phân biệt. Ngược lại, một tác động bắc cầu có hạng $2$ thì bắc cầu kép.

::: proposition prop:indr-rank (Chuẩn của một đặc trưng hoán vị)
Cho $G$ tác động bắc cầu lên một tập hữu hạn $X$, với đặc trưng hoán vị $\pi$, và gọi $H$ là nhóm con ổn định của một điểm. Khi đó $\langle \pi, \pi \rangle$ là hạng của tác động, và nó cũng là số quỹ đạo của $H$ trên $X$.
:::

::: proof
Các giá trị của $\pi$ là số nguyên. Phần tử $g$ giữ cố định cặp $(x, y)$ đúng khi nó giữ cố định cả $x$ và $y$, nên $g$ giữ cố định $\pi(g)^2$ điểm của $X \times X$. Theo bổ đề Burnside trên $X \times X$,
$$ \langle \pi, \pi \rangle = \frac{1}{|G|}\sum_{g \in G}\pi(g)^2 $$
là số quỹ đạo của $G$ trên $X \times X$. Với khẳng định thứ hai, dùng luật thuận nghịch với $\pi = \operatorname{Ind}_H^G 1$:
$$ \langle \pi, \pi \rangle_G = \langle 1, \operatorname{Res}\pi \rangle_H = \frac{1}{|H|}\sum_{h \in H}\pi(h). $$
Đây là số quỹ đạo của $H$ trên $X$, theo bổ đề Burnside cho $H$.
:::

::: lean prop:indr-rank
:::

::: theorem thm:indr-doubly-transitive (Các tác động bắc cầu kép) {lean="none: chứng minh cần việc một đặc trưng hoán vị hạng 2 bằng 1 cộng một đặc trưng bất khả quy, điều này dựa vào phân tích thành các đặc trưng bất khả quy và được để lại cho một lượt sau"}
Cho $G$ tác động bắc cầu lên một tập hữu hạn $X$ với $|X| \ge 2$, với đặc trưng hoán vị $\pi$. Khi đó $\pi - 1$ là một đặc trưng, và nó bất khả quy đúng khi tác động là bắc cầu kép.
:::

::: proof
Vì $\langle \pi, 1 \rangle = 1$, đặc trưng tầm thường là một thành phần của $\pi$ với bội $1$. Vậy $\theta = \pi - 1$ là một đặc trưng, có bậc $|X| - 1 \ge 1$. Gọi $r$ là hạng. Theo @prop:indr-rank,
$$ \langle \theta, \theta \rangle = \langle \pi, \pi \rangle - 2\langle \pi, 1 \rangle + \langle 1, 1 \rangle = r - 2 + 1 = r - 1. $$
Theo @thm:chor-irreducibility, $\theta$ bất khả quy đúng khi $r - 1 = 1$, tức là khi tác động có hạng $2$.
:::

Cùng phép đếm này cho nhiều hơn thế. Nếu hạng bằng $3$, thì $\langle \pi, \pi \rangle = 3$ là một tổng các bình phương của các bội, trong đó có một bội bằng $1$ ứng với đặc trưng tầm thường. Vậy $\pi$ là tổng của $1$ và hai đặc trưng bất khả quy phân biệt.

## Tính các đặc trưng hoán vị

::: algorithm alg:indr-perm-char (Đặc trưng hoán vị và hạng)
Đầu vào: các lớp của $G$ cùng cỡ của chúng và một phần tử đại diện của mỗi lớp, viết dưới dạng các hoán vị của một tập hữu hạn chứa $X$, và các điểm của $X$. Đầu ra: đặc trưng hoán vị $\pi$ trên các lớp, và $\langle \pi, \pi \rangle$.

1. Bắt đầu với $s = 0$.
2. Với mỗi lớp $C$ có phần tử đại diện $g$, đếm các điểm $x \in X$ với $gx = x$. Đây là $\pi(C)$. Cộng $|C|\,\pi(C)^2$ vào $s$.
3. Trả về $\pi$ và $s/|G|$.
:::

```go file=examples/A8/induce/induce.go region=perm-char
pi := make([]characters.Cyc, len(cl.Rep))
var sum int64
for c, x := range cl.Rep {
    var fixed int64
    for _, p := range pts {
        if cl.G.Elems[x][p] == p {
            fixed++
        }
    }
    pi[c] = characters.Int(m, fixed)
    sum += int64(cl.Size[c]) * fixed * fixed
}
return pi, sum / int64(len(cl.G.Elems))
```

Chi phí là một phép thử cho mỗi lớp và mỗi điểm. Một phép kiểm thử của gói tính tác động của $S_5$ lên $10$ cặp điểm, đó là @exr:indr-compute.

## Ba tác động của $S_4$

Ta dùng các lớp $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$ có các cỡ $1, 6, 3, 8, 6$, và năm đặc trưng bất khả quy của $S_4$ từ @sec:chor-decompose. @fig:indr-permutation cho thấy ba tác động, và các đối tượng mà $(1\ 2)$ giữ cố định.

::: figure fig:indr-permutation {fig=a8-indr-permutation width=0.95}
Ba tác động của $S_4$ lên các phần của một tứ diện đều có các đỉnh $1, 2, 3, 4$: lên các đỉnh, lên các cạnh, và lên ba cặp cạnh đối nhau. Các đối tượng mà $(1\ 2)$ giữ cố định được vẽ bằng màu nhấn. Bên dưới mỗi tác động là đặc trưng hoán vị của nó trên năm lớp và hạng của nó.
:::

Trên bốn điểm, $\pi = 4, 2, 0, 1, 0$ và $\langle \pi, \pi \rangle = \frac{1}{24}(16 + 6 \cdot 4 + 8 \cdot 1) = 2$. Tác động của $S_n$ lên $\{1, \dots, n\}$ là bắc cầu kép với $n \ge 2$, nên $\pi - 1$ bất khả quy. Với $S_4$ đây là $\chi_3$.

Trên sáu cạnh, $\pi = 6, 2, 2, 0, 0$ và $\langle \pi, \pi \rangle = \frac{1}{24}(36 + 6 \cdot 4 + 3 \cdot 4) = 3$. Có thể thấy ba quỹ đạo trên các cặp cạnh có thứ tự trong @fig:indr-rank: hai cạnh trùng nhau ($6$ cặp), hai cạnh có chung một đỉnh ($24$ cặp), và hai cạnh đối nhau ($6$ cặp). Nhóm con ổn định của cạnh $\{1, 2\}$ là $\{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$. Các quỹ đạo của nó trên các cạnh là $\{1, 2\}$, $\{3, 4\}$, và bốn cạnh còn lại. Vậy $\pi$ là tổng của $1$ và hai đặc trưng bất khả quy phân biệt. @sec:chor-decompose đã tìm ra chúng: $\pi = 1 + \chi_2 + \chi_3$.

::: figure fig:indr-rank {fig=a8-indr-rank width=0.95}
Các quỹ đạo của $S_4$ trên các cặp có thứ tự. Bên trái: $16$ cặp điểm $(i, j)$, trong hai quỹ đạo, $i = j$ và $i \ne j$. Bên phải: $36$ cặp cạnh, trong ba quỹ đạo: các cạnh trùng nhau, các cạnh có chung một đỉnh, và các cạnh đối nhau. Mỗi quỹ đạo có màu riêng, và các con số là cỡ của các quỹ đạo.
:::

Trên ba cặp cạnh đối nhau, $\pi = 3, 1, 3, 0, 1$, và $\langle \pi, \pi \rangle = \frac{1}{24}(9 + 6 + 27 + 6) = 2$. Vậy tác động này của $S_4$ là bắc cầu kép, và $\pi - 1 = 2, 0, 2, -1, 0 = \chi_2$.

## Các nhóm con Sylow của $A_5$

Nhóm $A_5$ có $24$ phần tử cấp $5$, nên nó có $6$ nhóm con cấp $5$, và $A_5$ tác động lên chúng bằng phép liên hợp. Tác động này bắc cầu theo định lý Sylow thứ hai (A3, @thm:syl-second). Theo định lý Sylow thứ ba (A3, @thm:syl-third), nhóm con ổn định $N(P)$ của một nhóm con $P$ trong số đó có cấp $60/6 = 10$. Các phần tử của nó là $5$ phần tử của $P$ và $5$ phần tử cấp $2$.

Một phần tử $g$ giữ cố định nhóm con $Q$ đúng khi $g \in N(Q)$. Có $6$ chuẩn hóa tử, và chúng chứa $6 \cdot 5 = 30$ cặp gồm một phần tử đối hợp và một chuẩn hóa tử. Cả $15$ phần tử đối hợp của $A_5$ liên hợp với nhau, nên mỗi phần tử nằm trong $2$ chuẩn hóa tử. Một phần tử cấp $3$ không nằm trong chuẩn hóa tử nào, vì $3$ không chia hết $10$. Một phần tử cấp $5$ chỉ nằm trong chuẩn hóa tử của nhóm con mà nó sinh ra. Trên các lớp của $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4\ 5)$ và $(1\ 3\ 5\ 2\ 4)$, có các cỡ $1, 15, 20, 12, 12$,
$$ \pi = 6, 2, 0, 1, 1, \qquad \langle \pi, \pi \rangle = \tfrac{1}{60}(36 + 15 \cdot 4 + 12 + 12) = 2. $$
Vậy tác động là bắc cầu kép, và $\pi - 1 = 5, 1, -1, 0, 0$ là một đặc trưng bất khả quy bậc $5$ của $A_5$. Nó là một hàng của bảng của $A_5$ trong Chương 4.

## Các đường thẳng trong một mặt phẳng trên một trường hữu hạn

Cho $q$ là một lũy thừa của số nguyên tố, và cho $\mathrm{GL}_2(\mathbb{F}_q)$ tác động lên $q + 1$ đường thẳng qua $0$ trong $\mathbb{F}_q^2$. Hai đường thẳng phân biệt $\langle u \rangle$ và $\langle v \rangle$ cho một cơ sở $u, v$, và mỗi cơ sở có thể được chuyển thành bất kỳ cơ sở nào khác. Vậy tác động là bắc cầu kép, và $\pi - 1$ là một đặc trưng bất khả quy bậc $q$.

Với $q = 3$, có $4$ đường thẳng và $|\mathrm{GL}_2(\mathbb{F}_3)| = 48$ (@fig:indr-lines). Nhóm con ổn định của đường thẳng $\langle (1, 0) \rangle$ là nhóm các ma trận tam giác trên, có cấp $2 \cdot 2 \cdot 3 = 12$, và $48/12 = 4$. Một ma trận giữ cố định một đường thẳng đúng khi đường thẳng đó được sinh bởi một vectơ riêng. Các ma trận $\pm I$ giữ cố định cả $4$ đường thẳng. Mỗi ma trận trong số $12$ ma trận có các trị riêng $1$ và $-1$ giữ cố định $2$ đường thẳng. Mỗi ma trận trong số $16$ ma trận có một trị riêng và một đường thẳng riêng giữ cố định $1$ đường thẳng, còn $18$ ma trận không có trị riêng nào trong $\mathbb{F}_3$ thì không giữ cố định đường thẳng nào. Khi đó $\langle \pi, \pi \rangle = \frac{1}{48}(2 \cdot 16 + 12 \cdot 4 + 16) = 2$, đúng như định lý dự đoán. Hạt nhân của tác động là $\{I, -I\}$, nên tác động cho một ánh xạ lên một nhóm con cấp $24$ của $S_4$, và nhóm con đó là $S_4$.

::: figure fig:indr-lines {fig=a8-indr-lines width=0.8}
Chín điểm của $\mathbb{F}_3^2$ và bốn đường thẳng qua $0$. Ma trận $U = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ giữ cố định đường thẳng $\langle (1, 0) \rangle$, được vẽ bằng màu nhấn, và hoán vị vòng quanh ba đường thẳng còn lại, như các mũi tên cho thấy. Vậy $\pi(U) = 1$.
:::

::: check chk:indr-permutation
1. Nhóm con ổn định trong $S_4$ của cặp cạnh đối nhau $\{\{1, 2\}, \{3, 4\}\}$ có cấp $8$. Tìm các quỹ đạo của nó trên ba cặp, và hạng của tác động.
2. Tìm hạng của tác động của $C_n$ lên chính nó bằng phép nhân trái.
3. Cho $G$ tác động bắc cầu kép lên một tập gồm $n$ điểm. Chứng minh rằng $n(n - 1)$ chia hết $|G|$.
:::
