---
title: "Tính toán với các poset hữu hạn"
source: content/F9-forcing/04-forcing-posets/09-fpos-computing.md
source_hash: "a1ccc024"
translator: agent
reviewed_by: ""
---

Máy tính không thể dựng một bộ lọc generic trên một mô hình. Nhưng nó có thể làm từng bước của phép dựng, và với một poset hữu hạn, nó có thể liệt kê mọi phản xích và mọi tập mở chính quy. Các chương trình nằm trong `examples/F9/posets`.

## Một lần chạy của phép dựng

Mỗi điều kiện của $\operatorname{Fn}(\omega, 2)$ được gán một số viết trong hệ cơ số 3. Chữ số ở vị trí $k$ là $0$ nếu $k$ không thuộc miền xác định, và là $1 + p(k)$ nếu $k$ thuộc miền xác định. Ví dụ, $\{(1, 1)\}$ có số $2 \cdot 3 = 6$. Vậy mọi điều kiện tạo thành một danh sách, và ta có thể lấy điều kiện đầu tiên làm được việc ta cần. Ở đây ta không cần đến tiên đề chọn.

::: algorithm alg:fpos-generic (Một bộ lọc cho hữu hạn tập trù mật)
Đầu vào: một điều kiện $p_0$ và các phép thử cho các tập trù mật $D_1, \dots, D_n$ của $\operatorname{Fn}(\omega, 2)$. Đầu ra: các điều kiện $p_0 \ge p_1 \ge \dots \ge p_n$ với $p_k \in D_k$.

1. Đặt $p = p_0$.
2. Với $k = 1, \dots, n$:
   1. duyệt các điều kiện $q$ theo thứ tự tăng dần của các số được gán, và dừng lại ở $q$ đầu tiên thỏa mãn $q \le p$ và $q \in D_k$;
   2. đặt $p = q$, và đưa $p$ ra làm $p_k$.
:::

Mỗi lần tìm đều kết thúc vì $D_k$ trù mật. Bộ lọc là $\{q : p_n \le q\}$. Với vô hạn tập trù mật, cùng các bước này cho một dãy không kết thúc. Trong chương trình, `Decode(n, 2)` là điều kiện có số `n`.

```go file=examples/F9/posets/cohen.go region=generic
p := start
for _, d := range dense {
    n := 0
    for !Decode(n, 2).Extends(p) || !d.Has(Decode(n, 2)) {
        n++
    }
    p = Decode(n, 2)
    run = append(run, p)
}
```

Với năm yêu cầu của @ex:fpos-run, chương trình cho đúng bảng ở ví dụ đó, từ $\emptyset$ đến $110001$.

## Phản xích và tập mở chính quy

Trong một poset hữu hạn, ta đánh số các điều kiện, và lưu một tập điều kiện dưới dạng một số mà các bit của số đó cho biết những điều kiện nào thuộc tập. Với mỗi điều kiện $p$, đặt $n(p) = \{q \in \mathbb{P} : q \perp p\}$.

Để liệt kê các phản xích, ta thêm các điều kiện theo thứ tự tăng dần của các số được gán. Cùng với một phản xích $a$, ta giữ tập `free` gồm mọi điều kiện không tương thích với bất kỳ phần tử nào của $a$. Tập này là giao của các tập $n(p)$ với $p \in a$. Phản xích là tối đại khi và chỉ khi `free` rỗng.

```go file=examples/F9/posets/posets.go region=antichains
// a is an antichain, free is the set of the conditions that are incompatible with each member of a.
var grow func(a, free uint64, from int)
grow = func(a, free uint64, from int) {
    visit(a, free == 0)
    for p := from; p < P.Len(); p++ {
        if free>>p&1 == 1 {
            grow(a|1<<p, free&neg[p], p+1)
        }
    }
}
grow(0, P.All(), 0)
```

Các tập mở chính quy cũng đến từ các tập $n(p)$ này.

::: proposition prop:fpos-regular-open-finite (Tập mở chính quy từ các điều kiện không tương thích)
Cho $\mathbb{P}$ là một poset forcing. Một tập $U \subseteq \mathbb{P}$ là mở chính quy khi và chỉ khi $U = \{q \in \mathbb{P} : q \perp a \text{ với mọi } a \in A\}$ với một $A \subseteq \mathbb{P}$ nào đó.
:::

::: proof
Nếu $U$ là mở chính quy thì $U = \neg W$ với $W = \neg U$ (@lem:fpos-regular-open), và $\neg W = \{q : q \perp a \text{ với mọi } a \in W\}$. Bây giờ cho $A$ là một tập bất kỳ. Một điều kiện không tương thích với bất kỳ $a \in A$ nào khi và chỉ khi nó không tương thích với bất kỳ phần tử nào của $\mathord{\downarrow} A$. Vậy tập ứng với $A$ là $\neg \mathord{\downarrow} A$, và tập này là mở chính quy.
:::

Vậy chương trình bắt đầu với toàn bộ poset, tức là giao của họ rỗng, rồi lần lượt với từng $p$, thêm các giao với $n(p)$.

```go file=examples/F9/posets/posets.go region=regular
list := []uint64{P.All()}
seen := map[uint64]bool{P.All(): true}
for p := range P.Down {
    n := P.Neg(p)
    for _, a := range list { // the sets that the conditions before p give
        if b := a & n; !seen[b] {
            seen[b] = true
            list = append(list, b)
        }
    }
}
```

| Poset | Số điều kiện | Số phản xích | Số phản xích tối đại | Số tập mở chính quy | Số nguyên tử |
|---|---|---|---|---|---|
| $\{\mathbb{1}, a, b\}$ với $a \perp b$ | 3 | 5 | 2 | 4 | 2 |
| $\operatorname{Fn}(1, 3)$ | 4 | 9 | 2 | 8 | 3 |
| cây nhị phân có chiều cao 2 | 7 | 26 | 5 | 16 | 4 |
| $\operatorname{Fn}(2, 2)$ | 9 | 35 | 8 | 16 | 4 |
| $\operatorname{Fn}(3, 2)$ | 27 | 2089 | 154 | 256 | 8 |

Số phản xích ở đây kể cả phản xích rỗng và các phản xích một phần tử. Cây có chiều cao 2 có cùng bổ sung đầy đủ với $\operatorname{Fn}(2, 2)$, như Mục 4.7 dự đoán, nhưng có các phản xích khác.

Trong mỗi hàng, số các tập mở chính quy là $2^a$, trong đó $a$ là số nguyên tử. Điều này đúng với mỗi poset hữu hạn, vì một đại số Boole hữu hạn là đại số gồm mọi tập con của tập các nguyên tử của nó. Với các poset hữu hạn, mỗi bộ lọc generic ứng với một nguyên tử, và tất cả các bộ lọc này thuộc $M$. Các đối tượng mới chỉ đến từ các poset vô hạn.

::: check chk:fpos-computing
1. Điều kiện nào của $\operatorname{Fn}(\omega, 2)$ có số 19? Điều kiện $\{(0, 1), (2, 0)\}$ có số nào?
2. Trong poset $\{\mathbb{1}, a, b\}$ với $a \perp b$, hãy cho các tập $n(\mathbb{1})$, $n(a)$, $n(b)$ và mọi giao của chúng.
3. Vì sao nói chung thuật toán không dừng nếu có một $D_k$ không trù mật?
:::
