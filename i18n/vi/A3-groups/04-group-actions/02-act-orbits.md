---
title: Quỹ đạo và nhóm con ổn định
source: content/A3-groups/04-group-actions/02-act-orbits.md
source_hash: "e9171b41"
translator: agent
reviewed_by: ""
---

Quay mặt phẳng từng phần tư vòng quanh gốc tọa độ và quan sát các điểm của một lưới. Điểm $(2, 1)$ đi tới $(-1, 2)$, rồi tới $(-2, -1)$, rồi tới $(1, -2)$, và quay về. Bốn điểm này là những chỗ mà $(2, 1)$ có thể tới được, và 25 điểm của lưới chia thành những nhóm điểm như vậy (@fig:act-grid-orbits).

::: figure fig:act-grid-orbits {fig=a3-act-grid-orbits width=0.5}
Nhóm gồm bốn phép quay một phần tư vòng quanh gốc tọa độ tác động lên 25 điểm $(x, y)$ với $|x|, |y| \leq 2$. Các điểm cùng một màu tạo thành một quỹ đạo. Gốc tọa độ là một quỹ đạo có một điểm, và 24 điểm còn lại tạo thành sáu quỹ đạo, mỗi quỹ đạo bốn điểm. Hình vuông nét đứt nối các điểm của quỹ đạo của $(2, 1)$.
:::

## Quỹ đạo

::: definition def:act-orbit (Quỹ đạo)
Cho $G$ tác động lên $X$ và cho $x \in X$. **Quỹ đạo** của $x$ là tập
$$ G \cdot x = \{ g \cdot x : g \in G \} $$
gồm các điểm mà một phần tử của $G$ di chuyển $x$ tới.
:::

::: lean def:act-orbit
:::

::: proposition prop:act-orbits-partition (Các quỹ đạo tạo thành một phân hoạch)
Cho $G$ tác động lên $X$. Quan hệ $x \sim y$ khi $y = g \cdot x$ với một $g \in G$ nào đó là một [[equivalence-relation|quan hệ tương đương]], và các lớp của nó là các quỹ đạo. Vậy các quỹ đạo tạo thành một [[partition|phân hoạch]] của $X$: mỗi điểm nằm trong đúng một quỹ đạo.
:::

::: proof
Quan hệ có tính phản xạ, vì $x = e \cdot x$. Nó có tính đối xứng: nếu $y = g \cdot x$ thì $x = g^{-1} \cdot y$. Nó có tính bắc cầu: nếu $y = g \cdot x$ và $z = h \cdot y$ thì $z = (hg) \cdot x$. Lớp của $x$ là tập mọi $g \cdot x$, tức là quỹ đạo $G \cdot x$. Các lớp của một quan hệ tương đương tạo thành một phân hoạch (@thm:equivalence-partition).
:::

::: lean prop:act-orbits-partition
:::

Chứng minh dùng mỗi quy tắc của nhóm một lần: phần tử đơn vị cho tính phản xạ, nghịch đảo cho tính đối xứng và tích cho tính bắc cầu. Các lớp kề của một nhóm con là một trường hợp riêng. Nhóm con $H$ tác động lên $G$ bởi $h \cdot x = xh^{-1}$ (@pit:act-right-multiplication), và quỹ đạo của $x$ là lớp kề trái $xH$. Vậy @prop:act-orbits-partition chứng minh lại @prop:cos-cosets-partition.

## Nhóm con ổn định và điểm bất động

::: definition def:act-stabilizer (Nhóm con ổn định)
Cho $G$ tác động lên $X$ và cho $x \in X$. **Nhóm con ổn định** của $x$ là tập
$$ G_x = \{ g \in G : g \cdot x = x \} $$
gồm các phần tử giữ cố định $x$.
:::

::: lean def:act-stabilizer
:::

::: proposition prop:act-stabilizer-subgroup (Nhóm con ổn định là nhóm con)
Cho $G$ tác động lên $X$. Khi đó:

1. mỗi nhóm con ổn định $G_x$ là một nhóm con của $G$;
2. với $g \in G$, nhóm con ổn định của $g \cdot x$ là $g G_x g^{-1}$.
:::

::: proof
1. $e \cdot x = x$, nên $e \in G_x$. Nếu $g, h \in G_x$ thì $(gh) \cdot x = g \cdot (h \cdot x) = g \cdot x = x$, và $g^{-1} \cdot x = g^{-1} \cdot (g \cdot x) = x$. Vậy $G_x$ là một nhóm con theo @prop:cos-subgroup-test.
2. @exr:act-stabilizer-conjugate yêu cầu bạn chứng minh phần này.
:::

::: lean prop:act-stabilizer-subgroup
:::

Vậy các điểm của cùng một quỹ đạo có các nhóm con ổn định liên hợp với nhau. Các nhóm con ổn định của các điểm thuộc các quỹ đạo khác nhau có thể là các nhóm khác nhau, như các ví dụ tiếp theo cho thấy.

::: definition def:act-fixed-points (Điểm bất động và tác động bắc cầu)
Cho $G$ tác động lên $X$.

1. Với $g \in G$, **tập điểm bất động** của $g$ là $X^g = \{ x \in X : g \cdot x = x \}$. Tập các điểm được mọi phần tử của $G$ giữ cố định là $X^G$.
2. Tác động là **bắc cầu** khi chỉ có một quỹ đạo, tức là khi với mọi $x, y \in X$ có một $g \in G$ với $g \cdot x = y$.
:::

::: lean def:act-fixed-points
:::

Một điểm $x$ nằm trong $X^G$ khi và chỉ khi quỹ đạo của nó là $\{x\}$, hay khi $G_x = G$. Hạt nhân của tác động là giao của mọi nhóm con ổn định.

::: example ex:act-orbit-examples (Quỹ đạo và nhóm con ổn định)
1. Các phép quay một phần tư vòng trên lưới (@fig:act-grid-orbits): các quỹ đạo có 1 hoặc 4 điểm. Nhóm con ổn định của gốc tọa độ là toàn bộ nhóm, và nhóm con ổn định của mọi điểm khác là $\{e\}$. Tập điểm bất động của phép quay nửa vòng là gốc tọa độ.
2. $S_n$ tác động lên $\{1, \dots, n\}$ là bắc cầu. Nhóm con ổn định của $n$ là tập các hoán vị giữ cố định $n$, một bản sao của $S_{n - 1}$.
3. Nhóm con $\langle (1\ 2), (3\ 4\ 5) \rangle$ của $S_5$ có hai quỹ đạo $\{1, 2\}$ và $\{3, 4, 5\}$ trên $\{1, \dots, 5\}$.
4. $\mathrm{GL}_n(\mathbb{R})$ tác động lên $\mathbb{R}^n$ có hai quỹ đạo: $\{\mathbf{0}\}$, và tập mọi vectơ khác không, vì mọi vectơ khác không là cột đầu tiên của một ma trận khả nghịch nào đó. Nhóm con ổn định của $\mathbf{e}_1$ là tập các ma trận khả nghịch có cột đầu tiên là $\mathbf{e}_1$.
5. $G$ tác động lên chính nó bằng phép nhân bên trái là bắc cầu, vì $(yx^{-1}) \cdot x = y$. Mọi nhóm con ổn định đều là $\{e\}$, vì $gx = x$ cho $g = e$.
6. $G$ tác động lên các lớp kề trái của $H$ là bắc cầu, vì $(ba^{-1}) \cdot aH = bH$. Nhóm con ổn định của lớp kề $H$ chính là $H$, và nhóm con ổn định của $aH$ là $aHa^{-1}$.
7. $G$ tác động lên chính nó bằng phép liên hợp: quỹ đạo của $x$ là tập các liên hợp của nó, và nhóm con ổn định của $x$ là tập các $g$ với $gx = xg$. Các điểm bất động là các phần tử của tâm. @sec:act-class-equation nghiên cứu tác động này.
:::

## Một chương trình tìm quỹ đạo

Để tìm quỹ đạo của $x$ dưới tác động của nhóm sinh bởi một số hoán vị, ta không cần liệt kê nhóm. Ta bắt đầu từ $x$ và áp dụng các phần tử sinh cho tới khi không còn điểm mới nào xuất hiện. Mỗi phần tử của nhóm là một từ theo các phần tử sinh và nghịch đảo của chúng (@prop:cos-words). Trong một nhóm hữu hạn, nghịch đảo của $s$ là một lũy thừa $s^{m - 1}$, trong đó $m$ là cấp của $s$, nên các từ theo các phần tử sinh tới được mọi điểm $g \cdot x$, và phép tìm kiếm tìm ra toàn bộ quỹ đạo. Trên đường đi, với mỗi điểm mới, ta ghi lại phần tử sinh đã tới được nó và điểm mà nó đi ra từ đó. Bản ghi này là vectơ Schreier.

::: algorithm alg:act-orbit (Quỹ đạo và vectơ Schreier)
Đầu vào: các phần tử sinh $s_1, \dots, s_k$ của một nhóm các hoán vị của $X$, và một điểm $x$. Đầu ra: quỹ đạo $G \cdot x$, và với mỗi điểm $y \neq x$ của nó, một chỉ số phần tử sinh $\mathrm{gen}(y)$ và một điểm $\mathrm{from}(y)$ với $s_{\mathrm{gen}(y)}(\mathrm{from}(y)) = y$.

1. Đưa $x$ vào danh sách $O$, và đánh dấu nó đã thấy.
2. Lần lượt lấy các điểm $y$ của $O$. Với mỗi phần tử sinh $s_j$:
   | nếu $z = s_j(y)$ chưa được thấy, đánh dấu nó đã thấy, đặt $\mathrm{gen}(z) = j$ và $\mathrm{from}(z) = y$, và thêm $z$ vào cuối $O$.
3. Dừng khi mọi điểm của $O$ đã được lấy. Trả về $O$.
:::

```go file=examples/A3/orbit/orbit.go region=orbit
seen := make([]bool, n)
seen[x] = true
orbit = []int{x}
for next := 0; next < len(orbit); next++ {
    y := orbit[next]
    for k, s := range gens {
        z := s[y] // the generator s moves y to z
        if !seen[z] {
            seen[z] = true
            gen[z], from[z] = k, y
            orbit = append(orbit, z)
        }
    }
}
```

Chương trình thực hiện nhiều nhất $k|X|$ bước, dù nhóm lớn đến đâu. Vectơ Schreier cho, với mỗi điểm $y$ của quỹ đạo, một phần tử $u_y$ của nhóm với $u_y \cdot x = y$: lần theo $\mathrm{from}$ ngược từ $y$ về $x$ và nhân các phần tử sinh trên đường đi. Hàm `Transversal` của gói làm việc này. Chương 6 dùng các phần tử này để tìm các phần tử sinh của nhóm con ổn định, bước đầu tiên của phương pháp Schreier-Sims để tìm cấp của một nhóm hoán vị.

::: check chk:act-orbits
1. Hãy tìm các quỹ đạo của $\langle (1\ 3)(2\ 4\ 5) \rangle$ trên $\{1, \dots, 6\}$.
2. Trong $D_4$ tác động lên các đỉnh của một hình vuông, hãy tìm nhóm con ổn định của đỉnh 1 và của đỉnh 2, và kiểm tra phần 2 của @prop:act-stabilizer-subgroup với $g = r$.
3. Tác động của $D_4$ lên các đỉnh có bắc cầu không? Tác động của $\langle r^2 \rangle$ thì sao?
:::
