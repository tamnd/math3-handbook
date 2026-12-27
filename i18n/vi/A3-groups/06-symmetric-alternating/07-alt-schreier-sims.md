---
title: Thuật toán Schreier-Sims
source: content/A3-groups/06-symmetric-alternating/07-alt-schreier-sims.md
source_hash: "9320ee4f"
translator: agent
reviewed_by: ""
---

Nhóm khối Rubik của @sec:alt-puzzles được cho bởi sáu phần tử sinh, và nó có hơn $4 \cdot 10^{19}$ phần tử. Không máy tính nào liệt kê hết được chúng. Thế nhưng một chương trình ngắn tìm ra cấp của nhóm, và kiểm tra một hoán vị cho trước có thuộc nhóm hay không, trong khoảng một giây. Ý tưởng là cắt nhóm thành một chuỗi các nhóm con ổn định và đếm từng quỹ đạo một, với thuật toán quỹ đạo của Chương 4 ở mỗi bước.

## Chuỗi ổn định hóa

::: definition def:alt-stabilizer-chain (Chuỗi ổn định hóa)
Cho $G$ là một nhóm các hoán vị của một tập hữu hạn $X$. Một [cơ sở]{.idx} của $G$ là một danh sách $b_1, \dots, b_k$ các điểm của $X$ sao cho chỉ có phần tử đơn vị của $G$ giữ cố định tất cả chúng. **Chuỗi ổn định hóa** của cơ sở là
$$ G = G_0 \geq G_1 \geq \cdots \geq G_k = \{e\} , $$
trong đó $G_i$ là tập các phần tử của $G$ giữ cố định $b_1, \dots, b_i$. Vậy $G_i$ là nhóm con ổn định của $b_i$ trong $G_{i-1}$. Quỹ đạo của $b_i$ dưới $G_{i-1}$ là [quỹ đạo cơ sở]{.idx} thứ $i$, ký hiệu $O_i$.
:::

::: lean def:alt-stabilizer-chain
:::

@fig:alt-stabilizer-chain cho thấy một chuỗi của 24 phép quay của một hình lập phương, tác động lên 8 đỉnh của nó. Điểm cơ sở thứ nhất là đỉnh 1, và quỹ đạo của nó là cả 8 đỉnh. Nhóm con ổn định $G_1$ là nhóm gồm ba phép quay quanh đường chéo đi qua đỉnh 1. Điểm cơ sở thứ hai là đỉnh 2, một đỉnh kề với đỉnh 1, và quỹ đạo của nó dưới $G_1$ là tập $\{2, 4, 5\}$ gồm ba đỉnh kề. Một phép quay giữ cố định các đỉnh 1 và 2 thì giữ cố định hình lập phương, nên $G_2 = \{e\}$, và $24 = 8 \cdot 3$.

::: figure fig:alt-stabilizer-chain {fig=a3-alt-stabilizer-chain width=0.85}
Một chuỗi ổn định hóa của các phép quay của hình lập phương. Bên trái: các điểm cơ sở 1 và 2, và quỹ đạo $\{2, 4, 5\}$ của 2 dưới nhóm con ổn định của 1. Bên phải: chuỗi $G \geq G_1 \geq G_{12} = \{e\}$, với cỡ quỹ đạo 8 và 3 ghi trên các bậc.
:::

::: proposition prop:alt-chain-order (Cấp tính từ một chuỗi)
Với một chuỗi ổn định hóa như trong @def:alt-stabilizer-chain,
$$ |G| = |O_1| \cdot |O_2| \cdots |O_k| . $$ {#eq:alt-chain-order}
:::

::: proof
Theo @thm:act-orbit-stabilizer cho $G_{i-1}$ tác động lên $X$, chỉ số của nhóm con ổn định $G_i$ của $b_i$ trong $G_{i-1}$ là $|O_i|$. Vậy $|G_{i-1}| = |O_i| \cdot |G_i|$ với mỗi $i$. Nhân các đẳng thức này với $i = 1, \dots, k$ và dùng $|G_k| = 1$ ta được @eq:alt-chain-order.
:::

::: lean prop:alt-chain-order
:::

Với mỗi mức $i$ và mỗi điểm $y \in O_i$, chọn một phần tử $u^{(i)}_y \in G_{i-1}$ với $u^{(i)}_y(b_i) = y$, và lấy $u^{(i)}_{b_i} = e$. Các phần tử này tạo thành một [hệ đại diện]{.idx} của mức $i$. Vectơ Schreier của @alg:act-orbit cho ta các phần tử này: hàm `Transversal` của Chương 4 lần theo vectơ ngược từ $y$ về $b_i$ và nhân các phần tử sinh trên đường đi.

## Sàng

Một chuỗi ổn định hóa cùng các hệ đại diện của nó kiểm tra được một hoán vị $g$ của $X$ có thuộc $G$ hay không. Nếu $g \in G$, thì $g(b_1)$ là một điểm của $O_1$, và $(u^{(1)}_{g(b_1)})^{-1} g$ giữ cố định $b_1$, nên nó nằm trong $G_1$. Lặp lại điều này xuống dọc theo chuỗi.

::: algorithm alg:alt-sift (Sàng)
Đầu vào: một chuỗi ổn định hóa của $G$ cùng các hệ đại diện, và một hoán vị $g$ của $X$. Đầu ra: $g \in G$ hay không.

1. Đặt $h = g$.
2. Với $i = 1, \dots, k$:
   | đặt $y = h(b_i)$. Nếu $y \notin O_i$, dừng: $g \notin G$. Nếu không, thay $h$ bằng $(u^{(i)}_y)^{-1} h$.
3. Trả về $g \in G$ khi và chỉ khi $h = e$.
:::

Trong gói `schreiersims`, các mức được đánh số từ 0, và vòng lặp như sau.

```go file=examples/A3/schreiersims/schreiersims.go region=sift
for i := start; i < len(c.Base); i++ {
    y := h[c.Base[i]]
    if !c.inOrbit(i, y) {
        return h, i // h is not in G_i
    }
    u := c.transversal(i, y)
    h = perm.Mul(u.Inv(), h) // now h fixes Base[i]
}
```

Nếu $g \in G$, thì trước bước $i$ phần tử $h$ nằm trong $G_{i-1}$, nên $h(b_i) \in O_i$, và sau bước đó $h$ giữ cố định $b_i$ và nằm trong $G_i$. Ở cuối, $h \in G_k = \{e\}$. Ngược lại, nếu phép sàng đi qua mọi mức và kết thúc với $h = e$, thì
$$ g = u^{(1)} u^{(2)} \cdots u^{(k)} $$ {#eq:alt-sift-product}
với $u^{(i)}$ là phần tử đại diện được dùng ở mức $i$, nên $g \in G$. Các thừa số trong @eq:alt-sift-product được xác định bởi $g$: $u^{(1)}$ là phần tử ứng với điểm $g(b_1)$, và cứ thế xuống dọc theo chuỗi. Vậy mỗi phần tử của $G$ có đúng một biểu diễn như vậy, và đó là một chứng minh thứ hai của @prop:alt-chain-order. Phép sàng mất $k$ bước, mỗi bước có một phép nhân hoán vị, dù $G$ lớn đến đâu.

## Bổ đề Schreier

Để xây dựng một chuỗi ta cần các phần tử sinh của mỗi nhóm con ổn định $G_i$, nhưng ta chỉ được cho các phần tử sinh của $G$. Bổ đề Schreier cho các phần tử sinh của một nhóm con ổn định từ các phần tử sinh của nhóm và một hệ đại diện.

::: lemma lem:alt-schreier (Bổ đề Schreier)
Cho $H = \langle S \rangle$ là một nhóm hữu hạn các hoán vị của $X$, cho $b \in X$, và đặt $O = H \cdot b$. Với mỗi $y \in O$, cho $u_y \in H$ thỏa mãn $u_y(b) = y$, với $u_b = e$. Khi đó nhóm con ổn định $H_b$ được sinh bởi các [phần tử sinh Schreier]{.idx}
$$ u_{s(y)}^{-1}\, s\, u_y \qquad (s \in S,\ y \in O) . $$
:::

::: proof
Mỗi phần tử sinh Schreier giữ cố định $b$: $u_y$ đưa $b$ tới $y$, rồi $s$ đưa $y$ tới $s(y)$, và $u_{s(y)}^{-1}$ đưa $s(y)$ trở về $b$. Vậy chúng nằm trong $H_b$.

Ngược lại, cho $h \in H_b$. Vì $H$ hữu hạn, nghịch đảo của một phần tử sinh là một lũy thừa của nó, nên $h = s_m \cdots s_2 s_1$ với mọi $s_j \in S$. Đặt $y_0 = b$ và $y_j = s_j(y_{j-1})$, khi đó $y_m = h(b) = b$. Ta có
$$ h = \bigl(u_{y_m}^{-1} s_m u_{y_{m-1}}\bigr) \cdots \bigl(u_{y_2}^{-1} s_2 u_{y_1}\bigr) \bigl(u_{y_1}^{-1} s_1 u_{y_0}\bigr) , $$
vì các thừa số bên trong $u_{y_j} u_{y_j}^{-1}$ triệt tiêu và các thừa số ở hai đầu là $u_{y_m}^{-1} = u_b^{-1} = e$ và $u_{y_0} = u_b = e$. Mỗi cặp ngoặc là một phần tử sinh Schreier, vì $y_j = s_j(y_{j-1})$.
:::

::: lean lem:alt-schreier
:::

Với hình lập phương của @fig:alt-stabilizer-chain và $b = 1$, có 8 điểm $y$ và một vài phần tử sinh $s$, nên bổ đề cho vài chục phần tử sinh Schreier của nhóm $G_1$ cấp 3. Phần lớn trong số đó là $e$, và nhiều phần tử còn lại lặp nhau. Thuật toán Schreier-Sims loại bỏ các phần tử thừa bằng phép sàng.

## Thuật toán

Thuật toán giữ một danh sách các điểm cơ sở $b_1, \dots, b_k$ và, với mỗi mức $i$, một tập $S_i$ các phần tử của $G$ giữ cố định $b_1, \dots, b_{i-1}$. Đặt $H_i = \langle S_i \rangle$, với quỹ đạo $O_i = H_i \cdot b_i$ và hệ đại diện của nó từ @alg:act-orbit. Mục tiêu là $H_i = G_{i-1}$ với mọi $i$. Ta gọi mức $i$ là đầy đủ khi mọi phần tử sinh Schreier của mức $i$, được sàng qua các mức $i + 1, \dots, k$, đều kết thúc ở $e$.

::: algorithm alg:alt-schreier-sims (Schreier-Sims)
Đầu vào: các phần tử sinh của một nhóm $G$ các hoán vị của $X$. Đầu ra: một cơ sở và một chuỗi ổn định hóa của $G$.

1. Chọn các điểm cơ sở sao cho mỗi phần tử sinh di chuyển một điểm cơ sở nào đó. Cho $S_1$ là các phần tử sinh, và cho $S_i$ chứa các phần tử sinh giữ cố định $b_1, \dots, b_{i-1}$.
2. Đặt $i = k$, mức cuối cùng.
3. Khi $i \geq 1$:
   | nếu mức $i$ đầy đủ, giảm $i$ đi 1. Nếu không, lấy một phần tử sinh Schreier của mức $i$ mà phép sàng của nó không kết thúc ở $e$, và cho $r \neq e$ là phần dư của nó, tức phần tử $h$ tại chỗ phép sàng dừng, ở mức $j > i$. Nếu $j = k + 1$, tức là phép sàng đã đi qua mọi mức, thêm một điểm bị $r$ di chuyển làm điểm cơ sở mới $b_{k+1}$. Thêm $r$ vào $S_{i+1}, \dots, S_j$, và đặt $i = j$.
4. Trả về cơ sở và các tập $S_i$.
:::

```go file=examples/A3/schreiersims/schreiersims.go region=schreiersims
i := len(c.Base) - 1
for i >= 0 {
    r, j, ok := c.schreier(i)
    if ok {
        i-- // level i is complete
        continue
    }
    if j == len(c.Base) {
        c.addLevel(moved(r)) // r fixes every base point
    }
    for l := i + 1; l <= j; l++ {
        c.Gens[l] = append(c.Gens[l], r)
        c.update(l)
    }
    i = j
}
```

*Vì sao thuật toán đúng.* Phần dư $r$ giữ cố định $b_1, \dots, b_{j-1}$, nên nó có thể được thêm vào $S_{i+1}, \dots, S_j$. Khi vòng lặp rời mức $i$, các mức $i, \dots, k$ đều đầy đủ. Bằng quy nạp từ dưới lên, các mức $i + 1, \dots, k$ khi đó tạo thành một chuỗi ổn định hóa của $H_{i+1}$, nên sàng qua chúng kiểm tra được tính thuộc $H_{i+1}$. Tính đầy đủ của mức $i$ nói rằng mọi phần tử sinh Schreier nằm trong $H_{i+1}$, nên nhóm con ổn định của $b_i$ trong $H_i$ nằm trong $H_{i+1}$ theo @lem:alt-schreier. Bao hàm thức ngược lại đúng vì các phần tử của $S_{i+1}$ giữ cố định $b_i$ và nằm trong $H_i$. Khi vòng lặp kết thúc, $H_1 = G$ và mọi mức đều đầy đủ, nên ta có một chuỗi ổn định hóa của $G$.

*Vì sao thuật toán dừng.* Một phần tử $r$ được thêm vào không nằm trong $H_j$ ở mức $j$ nơi phép sàng của nó dừng, hoặc $j = k + 1$ và $H_{k+1}$ là $\{e\}$. Vậy mỗi bước làm cho một trong các nhóm $H_j$ lớn lên thực sự và không làm nhóm nào nhỏ đi. Có nhiều nhất $|X|$ mức, vì các điểm cơ sở phân biệt, và mỗi $|H_j|$ chia hết $|G|$. Vậy vòng lặp dừng.

Hàm `New` của gói `schreiersims` chạy thuật toán, và `Order` trả về tích các cỡ quỹ đạo theo @prop:alt-chain-order. `Contains` sàng một hoán vị.

## Các trò chơi đố, được tính bằng máy

Phép thử `TestRubik` xây dựng chuỗi cho sáu phép xoay mặt của @fig:alt-rubik-net. Cơ sở có 18 ô màu, và các quỹ đạo cơ sở có cỡ
$$ 24,\ 21,\ 18,\ 15,\ 24,\ 12,\ 9,\ 6,\ 22,\ 20,\ 18,\ 16,\ 14,\ 12,\ 10,\ 8,\ 6,\ 2 . $$
Tích của chúng là $43\,252\,003\,274\,489\,856\,000$, nên cận của @sec:alt-puzzles chính là cấp của nhóm khối Rubik. Phép thử cũng sàng độ xoắn $(1\ 9\ 35)$ và độ lật $(2\ 34)$, và thấy rằng chúng không thuộc nhóm, đúng như các bất biến nói. Để đối chứng, nó kiểm tra rằng hoán tử của $U$ và phép xoay mặt phải được sàng về $e$. Trên một máy tính nhỏ, phép thử chạy trong khoảng một giây.

Phép thử `TestFifteen` lấy chín vòng đi của quân trống quanh chín khối 2 x 2 của bàn, mỗi vòng được đi tới từ ô gốc của quân trống rồi quay về, như ở @sec:alt-puzzles. Mỗi vòng đi là một 3-chu trình của các quân. Chuỗi cho cấp $15!/2 = 653\,837\,184\,000$. Vậy các vòng đi sinh ra một nhóm cấp $|A_{15}|$ gồm các hoán vị chẵn của 15 ô chứa quân theo @prop:alt-fifteen-puzzle, và nhóm này là $A_{15}$. Mọi cách sắp xếp chẵn với quân trống ở ô gốc đều đạt được, và các cách sắp xếp lẻ thì không.

Cùng gói đó kiểm tra những sự kiện nhỏ hơn của chương này: $\langle (1\ 2), (1\ 2\ \dots\ n) \rangle$ có cấp $n!$, các 3-chu trình $(1\ 2\ k)$ sinh ra một nhóm cấp $n!/2$, và nhóm nhị diện có cấp $2n$, với $n \leq 9$. Các dạng hiện đại của thuật toán, với các phần tử ngẫu nhiên và các cận tốt hơn cho khối lượng công việc, là chủ đề của cuốn sách của Seress [@seress2003].

::: check chk:alt-schreier-sims
1. Một nhóm hoán vị có một chuỗi ổn định hóa với các cỡ quỹ đạo 5, 4, 3. Cấp của nó là bao nhiêu? Nó có thể là nhóm hoán vị nào của 5 điểm?
2. Trong hình lập phương của @fig:alt-stabilizer-chain, vì sao quỹ đạo của đỉnh 2 dưới $G_1$ không phải là toàn bộ $\{2, \dots, 8\}$?
3. Trong @lem:alt-schreier, cho $H = \langle (1\ 2\ 3) \rangle$ và $b = 1$, với $u_1 = e$, $u_2 = (1\ 2\ 3)$ và $u_3 = (1\ 3\ 2)$. Tính ba phần tử sinh Schreier.
:::
