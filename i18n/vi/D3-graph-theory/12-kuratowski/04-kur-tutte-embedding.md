---
title: "Cách vẽ lò xo của Tutte"
source: content/D3-graph-theory/12-kuratowski/04-kur-tutte-embedding.md
source_hash: "867937e5"
translator: agent
reviewed_by: ""
---

D1 vẽ các cạnh bằng các cung gấp khúc. Mục này chỉ ra rằng các đoạn thẳng là đủ, và một đồ thị phẳng 3-liên thông thậm chí có một hình vẽ trong đó mọi mặt là một đa giác lồi. Phương pháp này là của W. T. Tutte [@tutte1963]. Cố định các đỉnh của một mặt trên một đa giác lồi, và hình dung các cạnh là các lò xo. Khi đó mỗi đỉnh khác dừng lại tại trung bình của các đỉnh kề của nó.

## Cách vẽ lồi

::: definition def:kur-convex-drawing (Cách vẽ lồi) {lean="none: needs the faces of straight-line drawings, which Mathlib does not have"}
Một **cách vẽ lồi** của một đồ thị $G$ là một hình vẽ trong đó mỗi cạnh là một đoạn thẳng và mỗi mặt trong là phần bên trong của một đa giác lồi. Mặt ngoài phải là phần bên ngoài của một đa giác lồi.
:::

Cho $G$ là một đồ thị liên thông, và cho $C$ là một chu trình $c_1 c_2 \dots c_k$ của $G$. Đặt $c_1, \dots, c_k$ tại các đỉnh $q_1, \dots, q_k$ của một đa giác lồi, theo thứ tự này, sao cho không có ba đỉnh đa giác nào thẳng hàng. Ta gọi các đỉnh còn lại là các đỉnh trong, và ta tìm các điểm $p_v$ trong mặt phẳng, mỗi điểm cho một đỉnh $v$, sao cho $p_{c_i} = q_i$ và
$$ \deg(v)\, p_v = \sum_{w \in N(v)} p_w \qquad \text{với mỗi đỉnh trong } v . $$ {#eq:kur-barycentre}
Vậy mỗi đỉnh trong nằm tại [trọng tâm]{.idx} của các đỉnh kề của nó. Hai tọa độ cho hai hệ phương trình tuyến tính có cùng một ma trận.

::: proposition prop:kur-barycentre-solution (Các phương trình lò xo có một nghiệm) {lean="none: needs the spring equations and the faces of a drawing; the proof is long"}
Cho $G$ liên thông. Khi đó @eq:kur-barycentre có đúng một nghiệm. Nếu $G$ là 3-liên thông, mọi đỉnh trong nằm hẳn bên trong đa giác.
:::

::: proof
Cho $I$ là tập các đỉnh trong, và cho $M$ là ma trận của hệ cho các tọa độ $x$, đánh chỉ số bởi $I$. Phần tử $(v, v)$ là $\deg(v)$, và phần tử $(v, w)$ là $-1$ nếu $vw$ là một cạnh và $0$ trong trường hợp ngược lại. Với $\mathbf{x} \in \mathbb{R}^I$, như trong @eq:gmx-laplacian-form,
$$ \mathbf{x}^{\mathsf T} M \mathbf{x} = \sum_{vw \in E(G[I])} (x_v - x_w)^2 + \sum_{v \in I} d_C(v)\, x_v^2 , $$
trong đó $d_C(v)$ là số đỉnh kề của $v$ trên $C$. Nếu biểu thức này bằng 0, thì $\mathbf{x}$ là hằng trên mỗi thành phần $D$ của $G[I]$, và $x_v = 0$ khi $v$ có một đỉnh kề trên $C$. Mỗi $D$ có một đỉnh như vậy, vì $G$ liên thông. Vậy $\mathbf{x} = 0$, ma trận $M$ xác định dương và khả nghịch, và hệ có một nghiệm.

Bây giờ cho $G$ là 3-liên thông, và cho $\ell$ là một hàm tuyến tính trên mặt phẳng có giá trị lớn nhất $\mu$ trên đa giác. Nhiều nhất hai đỉnh đa giác có $\ell = \mu$, vì không có ba đỉnh nào thẳng hàng. Giả sử có một đỉnh trong với $\ell(p_v) \ge \mu$, và cho $\nu \ge \mu$ là giá trị lớn nhất của $\ell(p_v)$ trên mọi đỉnh. Cho $D$ là một thành phần của $G[I]$ có một đỉnh tại giá trị $\nu$. Một đỉnh tại giá trị $\nu$ là trung bình của các đỉnh kề của nó, nên mọi đỉnh kề của nó cũng ở tại $\nu$. Do đó toàn bộ $D$ và mọi đỉnh kề của $D$ trên $C$ ở tại $\nu$. Các đỉnh kề này là các đỉnh đa giác, nên $\nu = \mu$ và $D$ có nhiều nhất hai đỉnh kề trên $C$. Chúng tách $D$ khỏi các đỉnh khác của $C$, trái với tính 3-liên thông. Vậy $\ell(p_v) < \mu$ với mọi đỉnh trong $v$ và mọi $\ell$, nghĩa là $p_v$ nằm hẳn bên trong đa giác.
:::

Phần còn lại của định lý Tutte cần một lập luận dài hơn về thứ tự của các đỉnh kề quanh mỗi đỉnh, và ta chỉ phát biểu nó.

::: theorem thm:kur-tutte-embedding (Định lý Tutte) {lean="none: Tutte's embedding theorem is not in Mathlib, and it needs the faces of drawings"}
Cho $G$ là một đồ thị phẳng 3-liên thông, và cho $C$ là biên của một mặt của một hình vẽ nào đó của $G$. Đặt các đỉnh của $C$ trên một đa giác lồi theo thứ tự của chúng, và giải @eq:kur-barycentre. Khi đó các đoạn $p_v p_w$ ứng với các cạnh $vw$ tạo thành một cách vẽ lồi của $G$ với $C$ là mặt ngoài.
:::

Chứng minh có trong [@tutte1963] và trong [@diestel2017, Chapter 4]. Làm ví dụ, lấy khối lập phương $Q_3$, vẽ với hình vuông ngoài tại các đỉnh $u_1, \dots, u_4$ của một hình vuông có tâm $0$. Mỗi đỉnh trong $v_i$ có các đỉnh kề $u_i$, $v_{i-1}$ và $v_{i+1}$. Thử $p_{v_i} = t u_i$. Khi đó $u_{i-1} + u_{i+1} = 0$, và @eq:kur-barycentre trở thành $3 t u_i = u_i$, nên $t = 1/3$. Hình vuông trong là hình vuông ngoài thu nhỏ theo tỉ lệ $1/3$, như trong @fig:kur-tutte-embedding.

::: algorithm alg:kur-tutte-embedding (Cách vẽ của Tutte)
Đầu vào: một đồ thị phẳng 3-liên thông $G$ và một chu trình mặt $c_1 \dots c_k$ của một hình vẽ của $G$.

1. đặt $c_1, \dots, c_k$ tại các đỉnh của một đa giác lồi, theo thứ tự này
2. với mỗi đỉnh khác $v$, viết hai phương trình của @eq:kur-barycentre cho các tọa độ của $p_v$
3. giải hai hệ tuyến tính
4. vẽ mỗi cạnh $vw$ là đoạn thẳng từ $p_v$ tới $p_w$
:::

Hàm `Tutte` trong `examples/D3/planarity` đặt các đỉnh ngoài tại các điểm $(k, k^2)$ với $k = 0, 1, 2, \dots$, các điểm này nằm trên một parabol và vì vậy tạo thành một đa giác lồi. Hàm giải hệ một cách chính xác, trên các số hữu tỉ:

```go file=examples/D3/planarity/planarity.go region=tutte
idx, free := map[int]int{}, []int{}
for v := 0; v < n; v++ {
    if !fixed[v] {
        idx[v] = len(free)
        free = append(free, v)
    }
}
k := len(free)
// row i: deg(v) x_v - (sum of x_w over free neighbours w) = sum of x_w over fixed neighbours w
a := make([][]*big.Rat, k)
for i, v := range free {
    a[i] = make([]*big.Rat, k+2)
    for j := range a[i] {
        a[i][j] = new(big.Rat)
    }
    a[i][i].SetInt64(int64(g.Degree(v)))
    for _, w := range g.Neighbors(v) {
        if fixed[w] {
            a[i][k].Add(a[i][k], pt[w].X)
            a[i][k+1].Add(a[i][k+1], pt[w].Y)
        } else {
            a[i][idx[w]].Sub(a[i][idx[w]], big.NewRat(1, 1))
        }
    }
}
solve(a)
for i, v := range free {
    pt[v] = Point{a[i][k], a[i][k+1]}
}
```

Các phép kiểm thử kiểm tra, bằng số học chính xác, rằng không có hai cạnh nào cắt nhau với 200 tam giác phân ngẫu nhiên có tới 20 đỉnh, và với khối lập phương và khối mười hai mặt.

::: figure fig:kur-tutte-embedding {fig=d3-kur-tutte-embedding width=0.8}
Các cách vẽ Tutte. (a) Khối lập phương: hình vuông trong là hình vuông ngoài thu nhỏ theo tỉ lệ $1/3$. (b) Khối mười hai mặt với một ngũ giác ngoài: các đỉnh trong dồn về phía tâm, nhưng mọi mặt đều lồi.
:::

## Cạnh thẳng cho mọi đồ thị phẳng

::: theorem thm:kur-fary (Định lý Fáry) {lean="none: Fáry's theorem is not in Mathlib, and it needs straight-line drawings"}
Mọi đồ thị phẳng có một hình vẽ trong đó mọi cạnh là một đoạn thẳng.
:::

::: proof
Các đồ thị có nhiều nhất ba đỉnh có các hình vẽ như vậy. Cho $G$ phẳng với $n \ge 4$ đỉnh. Theo @prop:kur-triangulation-edges, $G$ là một đồ thị con bao trùm của một đồ thị phẳng cực đại $T$, và $T$ là 3-liên thông. Mỗi hình vẽ của $T$ là một tam giác phân, nên một mặt của nó được bao bởi một tam giác $C$. @thm:kur-tutte-embedding vẽ $T$ với các cạnh thẳng và $C$ là tam giác ngoài. Xóa các cạnh của $T$ không thuộc $G$.
:::

I. Fáry chứng minh điều này năm 1948 bằng một phép quy nạp trực tiếp [@fary1948]. Phương pháp của Tutte cho nhiều hơn: hình vẽ đến từ một hệ tuyến tính, và các mặt của nó lồi. Điểm yếu của nó là độ lớn của các số. Các đỉnh xa mặt ngoài nằm sát nhau, như trong khối mười hai mặt của @fig:kur-tutte-embedding.

## Một hình vẽ cho mỗi đồ thị 3-liên thông

Với một đồ thị phẳng 3-liên thông, các mặt không phụ thuộc vào hình vẽ. Một chu trình $C$ của một đồ thị phẳng đã vẽ 3-liên thông bao một mặt khi và chỉ khi $C$ là một chu trình cảm sinh và $G - V(C)$ liên thông [@diestel2017, Chapter 4]. Điều kiện này không nhắc tới hình vẽ, và nó cho định lý sau của H. Whitney.

::: theorem thm:kur-whitney-unique (Định lý Whitney về hình vẽ duy nhất) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Trong mọi hình vẽ của một đồ thị phẳng 3-liên thông, cùng các chu trình đó bao các mặt.
:::

Vậy một đồ thị phẳng 3-liên thông có một tập mặt duy nhất, và một đồ thị đối ngẫu duy nhất. Một đồ thị 2-liên thông có thể có nhiều: lật một phía của một tập tách 2 đỉnh, và một số mặt thay đổi. Khối lập phương có 6 mặt trong mỗi hình vẽ, và phương pháp của Tutte có thể dùng bất kỳ mặt nào trong số đó làm mặt ngoài.

::: check chk:kur-tutte
1. Vẽ $K_4$ bằng @alg:kur-tutte-embedding với một tam giác làm mặt ngoài. Đỉnh thứ tư nằm ở đâu?
2. Vì sao mặt ngoài phải là một mặt của một hình vẽ nào đó để áp dụng @thm:kur-tutte-embedding?
3. Bánh xe $W_5$ có một tâm nối với một chu trình độ dài 5. Những chu trình nào bao các mặt của nó?
:::
