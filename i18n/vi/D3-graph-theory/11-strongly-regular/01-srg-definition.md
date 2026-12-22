---
title: "Đồ thị chính quy mạnh"
source: content/D3-graph-theory/11-strongly-regular/01-srg-definition.md
source_hash: "db22c52d"
translator: agent
reviewed_by: ""
---

Một đồ thị chính quy có cùng số đỉnh kề tại mỗi đỉnh. Một đồ thị chính quy mạnh đòi hỏi nhiều hơn: cùng số đỉnh kề chung tại mỗi cặp đỉnh cùng một loại.

::: definition def:srg-strongly-regular (Đồ thị chính quy mạnh)
Cho $G$ là một đồ thị có $n$ đỉnh, không đầy đủ và không phải là đồ thị không có cạnh. $G$ là một **đồ thị chính quy mạnh** với các tham số $(n, k, a, c)$ nếu:

1. mọi đỉnh có bậc $k$;
2. hai đỉnh kề nhau bất kỳ có đúng $a$ đỉnh kề chung;
3. hai đỉnh phân biệt không kề nhau bất kỳ có đúng $c$ đỉnh kề chung.
:::

::: lean def:srg-strongly-regular
:::

Ta loại $K_n$ và phần bù của nó, vì một trong hai số $a$ và $c$ không có nghĩa với chúng.

## Các ví dụ

Chu trình $C_5$ là chính quy mạnh với các tham số $(5, 2, 0, 1)$. Hai đỉnh kề nhau không có đỉnh kề chung nào, và hai đỉnh không kề nhau có đỉnh nằm giữa chúng.

Các đỉnh của đồ thị Petersen là các tập con 2 phần tử của $\{1, \dots, 5\}$, và hai tập con rời nhau thì kề nhau (@def:graph-petersen). Hai tập con rời nhau $A$ và $B$ phủ bốn trong năm phần tử, nên không có tập con 2 phần tử nào rời với cả hai. Hai tập con $A$ và $B$ có một phần tử chung phủ ba phần tử, và hai phần tử còn lại tạo thành tập con 2 phần tử duy nhất rời với cả hai. Vậy đồ thị Petersen có các tham số $(10, 3, 0, 1)$.

**Đồ thị quân xe** của bàn cờ $m \times m$ có $m^2$ ô làm các đỉnh, và hai ô kề nhau khi chúng nằm trên cùng một hàng hoặc cùng một cột. Vậy một quân xe đi dọc theo các cạnh. Mỗi ô có $2(m - 1)$ đỉnh kề. Hai ô trên cùng một hàng có $m - 2$ ô còn lại của hàng làm các đỉnh kề chung. Các ô $(i, j)$ và $(i', j')$ với $i \ne i'$ và $j \ne j'$ có hai đỉnh kề chung $(i, j')$ và $(i', j)$. Vậy các tham số là $(m^2, 2(m - 1), m - 2, 2)$.

**Đồ thị tam giác** $T(m)$ với $m \ge 4$ là đồ thị đường của $K_m$ (@def:ecol-line-graph). Các đỉnh của nó là các tập con 2 phần tử của $\{1, \dots, m\}$, và hai tập con kề nhau khi chúng giao nhau. Tập con $\{i, j\}$ giao với $2(m - 2)$ tập con khác. Hai đỉnh kề nhau $\{i, j\}$ và $\{i, l\}$ có các đỉnh kề chung $\{j, l\}$ và $\{i, x\}$ với $m - 3$ phần tử $x \notin \{i, j, l\}$. Hai tập con rời nhau $\{i, j\}$ và $\{l, x\}$ có bốn đỉnh kề chung $\{i, l\}$, $\{i, x\}$, $\{j, l\}$ và $\{j, x\}$. Vậy $T(m)$ có các tham số $(m(m - 1)/2, 2(m - 2), m - 2, 4)$. Hai tập con giao nhau trong $T(5)$ đúng khi chúng không kề nhau trong đồ thị Petersen, nên $T(5)$ là phần bù của đồ thị Petersen. @fig:srg-examples cho thấy ba đồ thị này.

::: figure fig:srg-examples {fig=d3-srg-examples width=0.9}
Ba đồ thị chính quy mạnh và các tham số của chúng. Bên trái: chu trình $C_5$, $(5, 2, 0, 1)$. Ở giữa: đồ thị quân xe của bàn cờ $3 \times 3$, $(9, 4, 1, 2)$. Bên phải: đồ thị tam giác $T(5)$, $(10, 6, 3, 4)$, với đỉnh $ij$ ứng với tập con $\{i, j\}$.
:::

Đồ thị Clebsch có 16 từ nhị phân độ dài 4 làm các đỉnh, và hai từ kề nhau khi chúng khác nhau ở một vị trí hoặc ở cả bốn vị trí. Nó có các tham số $(16, 5, 0, 2)$ (@exr:srg-clebsch). Hai họ đồ thị là chính quy mạnh theo một nghĩa suy biến. Hợp rời của hai hay nhiều bản sao của $K_r$ với $r \ge 2$ có $c = 0$, và phần bù của nó, một đồ thị đa phía đầy đủ, có $c = k$ (@exr:srg-disconnected).

## Phần bù và hệ thức giữa các tham số

::: proposition prop:srg-complement (Phần bù)
Phần bù của một đồ thị chính quy mạnh với các tham số $(n, k, a, c)$ là chính quy mạnh với các tham số $(n, n - k - 1, n - 2k + c - 2, n - 2k + a)$.
:::

::: proof
Phần bù $\bar G$ là $(n - k - 1)$-chính quy, và nó không đầy đủ và cũng có cạnh. Cho $u$ và $v$ phân biệt. Một đỉnh kề chung của $u$ và $v$ trong $\bar G$ là một đỉnh khác $u$ và $v$ nằm ngoài $N(u) \cup N(v)$. Nếu $u$ và $v$ kề nhau trong $\bar G$, thì $N(u) \cup N(v)$ có $2k - c$ phần tử, không phần tử nào là $u$ hay $v$, và còn lại $n - 2 - (2k - c)$ đỉnh. Nếu $u$ và $v$ kề nhau trong $G$, thì $N(u) \cup N(v)$ có $2k - a$ phần tử, hai trong số đó là $u$ và $v$, và còn lại $n - 2 - (2k - a - 2)$ đỉnh.
:::

::: lean prop:srg-complement
:::

Đồ thị Petersen cho $(10, 6, 3, 4)$, các tham số của $T(5)$, đúng như phải thế. Bốn tham số không độc lập với nhau.

::: theorem thm:srg-parameter-relation (Hệ thức giữa các tham số)
Một đồ thị chính quy mạnh với các tham số $(n, k, a, c)$ thỏa
$$ k(k - a - 1) = (n - k - 1)c . $$ {#eq:srg-relation}
:::

::: proof
Cố định một đỉnh $v$. Cho $N$ là tập $k$ đỉnh kề của nó và $M$ là tập $n - k - 1$ đỉnh còn lại không kề với $v$. Ta đếm các cạnh giữa $N$ và $M$ theo hai cách (@fig:srg-double-count). Một đỉnh $w \in N$ có $k$ đỉnh kề: $v$, rồi $a$ đỉnh trong $N$, vì đó là các đỉnh kề chung của $v$ và $w$, và $k - a - 1$ đỉnh còn lại trong $M$. Một đỉnh $x \in M$ có đúng $c$ đỉnh kề trong $N$, là các đỉnh kề chung của $v$ và $x$. Vậy số cạnh là $k(k - a - 1) = (n - k - 1)c$.
:::

::: lean thm:srg-parameter-relation
:::

::: figure fig:srg-double-count {fig=d3-srg-double-count width=0.55}
Phép đếm hai cách của @thm:srg-parameter-relation với đồ thị Petersen. Mỗi đỉnh trong $k = 3$ đỉnh kề của $v$ có $k - a - 1 = 2$ cạnh đi xuống sáu đỉnh còn lại, và mỗi đỉnh này có $c = 1$ cạnh đi lên. Vậy $3 \cdot 2 = 6 \cdot 1$.
:::

Vậy $n = 1 + k + k(k - a - 1)/c$ khi $c > 0$, và ba tham số xác định tham số thứ tư.

## Một phép kiểm tra

Hàm `Parameters` trong `examples/D3/srg` kiểm tra một đồ thị có chính quy mạnh hay không. Nó đếm các đỉnh kề chung của mỗi cặp đỉnh và giữ lại số đếm đầu tiên của mỗi loại:

```go file=examples/D3/srg/srg.go region=parameters
for u := 0; u < n; u++ {
    if g.Degree(u) != p.K {
        return p, false
    }
    for v := u + 1; v < n; v++ {
        common := 0
        for w := 0; w < n; w++ {
            common += m[u][w] * m[v][w]
        }
        x := &p.C // the slot for this pair: a if u and v are adjacent, c if not
        if m[u][v] == 1 {
            x = &p.A
        }
        if *x >= 0 && *x != common {
            return p, false
        }
        *x = common
    }
}
```

Việc này mất thời gian tỉ lệ với $n^3$. Các phép thử chạy nó trên các ví dụ của mục này, và trên phần bù của chúng để đối chiếu với @prop:srg-complement.

::: check chk:srg-definition
1. $K_{3,3}$ có chính quy mạnh không? Nếu có, tìm các tham số của nó.
2. Tìm các tham số của phần bù của $C_5$. Đó là đồ thị nào?
3. Một đồ thị chính quy mạnh có $k = 4$, $a = 1$ và $c = 2$. Tìm $n$.
:::
