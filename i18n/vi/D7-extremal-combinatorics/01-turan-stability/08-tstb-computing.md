---
title: "Tính toán"
source: content/D7-extremal-combinatorics/01-turan-stability/08-tstb-computing.md
source_hash: "86a2c219"
translator: agent
reviewed_by: ""
---

Bây giờ ta biến cách dựng của @sec:tstb-majorization thành một chương trình, và so sánh kết quả của nó với số chính xác các cạnh phải xóa. Mã nguồn nằm trong `examples/D7/stability`. Một đồ thị có không quá 32 đỉnh là một mảng các số, và các bit của số ứng với $v$ cho tập $N(v)$.

## Phân hoạch dưới dạng một thuật toán

::: algorithm alg:tstb-partition (Phân hoạch theo các đỉnh có bậc lớn nhất)
Đầu vào: một đồ thị $G$ trên một tập đỉnh hữu hạn $V$.

1. đặt $U = V$ và $i = 0$
2. trong khi $U \ne \emptyset$: đặt $i \leftarrow i + 1$, và chọn $x_i \in U$ có nhiều láng giềng nhất trong $U$
3. đặt $V_i = U \setminus N(x_i)$, đặt $U \leftarrow U \cap N(x_i)$, và quay lại bước 2
4. trả về $V_1, \dots, V_i$
:::

Nếu $G$ không chứa $K_{r+1}$ thì vòng lặp chạy nhiều nhất $r$ lần. Theo @eq:tstb-inner, có nhiều nhất $t_r(n) - e(G)$ cạnh của $G$ nằm bên trong các phần. Với một ma trận kề, mỗi vòng cần không quá $n^2$ lần tra cứu để tìm các bậc trong $U$, nên cả thuật toán cần không quá $r n^2$ lần tra cứu. Trong Go, vòng lặp này ngắn, vì phép toán `&` là phép giao của hai tập hợp.

```go file=examples/D7/stability/stability.go region=partition
for u := g.all(); u != 0; {
    best, x := -1, 0
    for t := u; t != 0; t &= t - 1 {
        v := bits.TrailingZeros32(t)
        if d := bits.OnesCount32(g[v] & u); d > best {
            best, x = d, v
        }
    }
    parts = append(parts, u&^g[x])
    u &= g[x]
}
```

::: example ex:tstb-run (Một lần chạy trên 8 đỉnh)
Cho $G$ có các đỉnh $0, \dots, 7$, và cho $i$ kề với $i - 1$, $i + 1$ và $i + 4$ theo modulo 8. Mỗi đỉnh có bậc 3, nên $m = 12$. Đồ thị không có tam giác: không có ba số nào trong các số $\pm 1, 4$, kể cả khi được lặp lại, có tổng chia hết cho 8. Khi có nhiều đỉnh có thể chọn, ta lấy đỉnh nhỏ nhất.

1. Lúc đầu $U = V$. Mọi bậc đều là 3, nên $x_1 = 0$, với $N(0) = \{1, 4, 7\}$. Khi đó $V_1 = \{0, 2, 3, 5, 6\}$ và $U = \{1, 4, 7\}$.
2. Không có cạnh nào bên trong $\{1, 4, 7\}$, nên mọi bậc trong $U$ đều bằng 0 và $x_2 = 1$. Khi đó $V_2 = \{1, 4, 7\}$ và $U = \emptyset$. Thuật toán dừng.

Các cạnh bên trong $V_1$ là $23$, $56$ và $26$, còn $V_2$ không có cạnh nào. Vậy xóa 3 cạnh là đủ. Cận của @thm:tstb-furedi là $16 - 12 = 4$, và @eq:tstb-inner là $12 + 3 \le 5 \cdot 3 \le 16$. Cận của @thm:tstb-efps là $\min(6, 12 - \frac{4 \cdot 144}{64}) = 3$.

Con số đúng là 2. Với hai phía $\{0, 2, 5, 7\}$ và $\{1, 3, 4, 6\}$, chỉ có các cạnh $07$ và $34$ nằm bên trong một phía. Xóa một cạnh là không đủ. Với mỗi $i$, các đỉnh $i, i + 1, i + 2, i + 3, i + 4$ tạo thành một chu trình 5 đỉnh. Một cạnh $\{i, i + 1\}$ nằm trong 4 chu trình trong số 8 chu trình này, và một cạnh $\{i, i + 4\}$ nằm trong 2 chu trình. Vậy dù ta xóa cạnh nào thì vẫn còn lại một chu trình 5 đỉnh.
:::

Vậy thuật toán chạy nhanh và có một cận bảo đảm, nhưng nó không tìm được phân hoạch tốt nhất. Đồ thị trong ví dụ trông như nhau khi nhìn từ mỗi đỉnh, nên một cách chọn $x_1$ khác cũng không giúp được gì.

## Số chính xác các cạnh phải xóa

Để tìm số cạnh ít nhất phải xóa, ta phải so sánh mọi phân hoạch của $V$ thành hai phía. Đây là một bài toán [[max-cut|lát cắt cực đại]], và chưa biết phương pháp nào nhanh cho mọi đồ thị. Với khoảng $n \le 20$, ta có thể thử tất cả $2^{n-1}$ phân hoạch. Chương trình đi qua chúng theo một thứ tự mà ở mỗi bước chỉ có một đỉnh đổi phía. Khi $v$ đổi phía, các cạnh từ $v$ đến phía cũ của nó không còn nằm bên trong một phía, và các cạnh từ $v$ đến phía mới bắt đầu nằm bên trong một phía. Vậy ta không phải đếm lại từ đầu.

```go file=examples/D7/stability/stability.go region=distance
inner, s := g.Edges(), uint32(0)
least, side = inner, s
for i := uint32(1); i < 1<<(len(g)-1); i++ {
    v := bits.TrailingZeros32(i)
    same := g[v] & s
    if s>>v&1 == 0 {
        same = g[v] &^ s
    }
    inner += bits.OnesCount32(g[v]) - 2*bits.OnesCount32(same)
    s ^= 1 << v
    if inner < least {
        least, side = inner, s
    }
}
```

Ở đây `s` là một phía, `inner` là số cạnh nằm bên trong hai phía, và `same` là tập các láng giềng của $v$ ở phía cũ.

## Tất cả các đồ thị nhỏ không có tam giác

Hàm `TriangleFree` liệt kê các đồ thị có $n$ đỉnh và không có tam giác, mỗi lớp đẳng cấu một đồ thị. Nó thêm lần lượt từng đỉnh, và lân cận của một đỉnh mới phải là một tập độc lập. Bảng sau cho thấy những gì ta nhận được từ các danh sách này.

| $n$ | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| đồ thị không có tam giác | 14 | 38 | 107 | 410 | 1897 | 12172 |
| đồ thị hai phía | 13 | 35 | 88 | 303 | 1119 | 5479 |

Với $n = 5$, đồ thị duy nhất không có tam giác và không phải là đồ thị hai phía là chu trình 5 đỉnh. Với $n = 10$, hơn một nửa số đồ thị không phải là đồ thị hai phía, nhưng phần lớn trong số đó gần với một đồ thị hai phía. Lệnh `Table(10)` cho các dấu chấm trong @fig:tstb-landscape, mỗi số cạnh có một giá trị lớn nhất. Giá trị lớn nhất trong tất cả là 4, và nó chỉ xuất hiện khi $m = 20$. Giả thuyết của Erdős nói rằng giá trị này không vượt quá $\frac{100}{25} = 4$, nên với $n = 10$ phép tìm kiếm chứng minh giả thuyết. @exr:tstb-compute-distance làm điều tương tự với các $n$ nhỏ hơn.

::: check chk:tstb-computing
1. Chạy @alg:tstb-partition bằng tay trên chu trình 5 đỉnh thêm một đỉnh mới nối với một đỉnh của chu trình. Có bao nhiêu cạnh nằm bên trong các phần?
2. Thuật toán chạy được trên mọi đồ thị. Các đỉnh $x_1, x_2, \dots$ tạo thành gì, và số lượng của chúng nói gì về $G$?
3. Vì sao `Distance` chỉ cần $2^{n-1}$ bước mà không phải $2^n$?
:::
