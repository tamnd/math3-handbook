---
title: "Tính toán"
source: content/F9-forcing/06-independence-of-ch/09-cnch-computing.md
source_hash: "bee090f2"
translator: agent
reviewed_by: ""
---

Hai phần của chương này là hữu hạn, và một chương trình có thể kiểm tra chúng: việc tìm một hệ Δ trong một họ hữu hạn, và lập luận về tính trù mật cho hai hàng. Các chương trình nằm trong `examples/F9/cohen`. Các phần vô hạn, là ccc và việc bảo toàn các bản số, không thấy được trong bất kỳ poset hữu hạn nào. Trong một poset hữu hạn, mỗi phản xích là hữu hạn.

## Tìm một hệ Δ

Làm thế nào để tìm ba tập có một lõi chung trong số nhiều tập? Ta có thể thử mọi bộ ba tập. Nhưng một hệ Δ được xác định ngay khi ta biết hai thành viên của nó: giao của chúng là lõi. Vậy ta đi qua các cặp.

::: algorithm alg:cnch-delta (Tìm một hệ Δ)
Đầu vào: một danh sách hữu hạn $F$ gồm các tập hữu hạn khác nhau, và một số $k \ge 2$. Đầu ra: $k$ thành viên của $F$ tạo thành một hệ Δ, hoặc câu trả lời “không có”.

1. Với mỗi cặp $A, B$ gồm hai thành viên khác nhau của $F$:
   1. đặt $R = A \cap B$;
   2. cho $F_R$ là danh sách các thành viên của $F$ nhận $R$ làm tập con;
   3. tìm $k$ thành viên của $F_R$ có các phần còn lại $X \setminus R$ đôi một rời nhau: chọn lần lượt từng thành viên, bỏ qua một thành viên nếu phần còn lại của nó gặp các điểm đã dùng, và quay lui khi không còn thành viên nào;
   4. nếu có các thành viên như vậy, đưa ra các thành viên đó và dừng.
2. Đưa ra “không có”.
:::

*Vì sao thuật toán đúng.* Nếu bước 1.4 đưa ra $k$ tập, thì mọi tập đó đều nhận $R$ làm tập con, và các phần còn lại của chúng đôi một rời nhau. Vậy giao của hai tập bất kỳ trong số đó là $R$. Ngược lại, giả sử $k$ thành viên của $F$ tạo thành một hệ Δ với lõi $S$. Khi cặp $A, B$ gồm hai trong số các thành viên đó, ta có $R = S$. Cả $k$ tập đều thuộc $F_R$, và các phần còn lại của chúng rời nhau. Việc tìm kiếm ở bước 1.3 đi qua mọi cách chọn, nên nó tìm thấy các tập này hoặc các tập khác.

Trong chương trình, một tập gồm các điểm trong số $0, \dots, 63$ là một từ 64 bit. Phép giao là một phép toán `&`. Trong đoạn mã dưới đây, vòng lặp thứ nhất là bước 1 và hàm `petals` là bước 1.3. Đối số `used` của hàm này giữ lõi và mọi điểm của các tập đã được chọn.

```go file=examples/F9/cohen/cohen.go region=delta
// Delta looks for k members of the family that form a Δ-system. The members of the family must be
// pairwise different, and k is at least 2. It returns the members and true, or nil and false.
func Delta(family []Set, k int) ([]Set, bool) {
    for i, a := range family {
        for _, b := range family[i+1:] {
            root := a & b
            var with []Set
            for _, s := range family {
                if s&root == root {
                    with = append(with, s)
                }
            }
            if found, ok := petals(with, root, root, k); ok {
                return found, true
            }
        }
    }
    return nil, false
}

// petals picks k sets from the list whose rests outside the root are pairwise disjoint.
// The set used contains the root and all points of the sets that are already picked.
func petals(list []Set, root, used Set, k int) ([]Set, bool) {
    if k == 0 {
        return nil, true
    }
    for i, s := range list {
        if s&used != root {
            continue
        }
        if rest, ok := petals(list[i+1:], root, used|s, k-1); ok {
            return append(rest, s), true
        }
    }
    return nil, false
}
```

Nói chung, tìm các tập đôi một rời nhau là một bài toán khó, và bước 1.3 có thể cần thời gian lũy thừa theo $k$. Với các $k$ nhỏ trong mục này, điều đó không quan trọng.

## Một họ có thể lớn đến đâu?

Với các cặp điểm, trang đầu của Mục 6.2 đã cho câu trả lời bằng tay: sáu cặp có thể không có hệ Δ nào gồm ba thành viên, còn bảy cặp thì không thể. Chương trình xác nhận cả hai điều này. Với hai tam giác, chương trình trả lời “không có”. Với bảy cặp, chương trình dựng từng bước mọi họ, không phân biệt các họ chỉ khác nhau ở tên của các điểm, và nó dừng một nhánh khi có ba thành viên tạo thành một hệ Δ. Không có họ nào đạt đến bảy cặp.

Với các bộ ba, số lớn nhất là $20$, và sau đây là một họ có số phần tử này. Lấy mười bộ ba sau trên các điểm $0, \dots, 5$:
$$ 012,\ 013,\ 024,\ 035,\ 045,\ 125,\ 134,\ 145,\ 234,\ 235 . $$ {#eq:cnch-ten}

::: example ex:cnch-twenty (Hai mươi bộ ba)
Ta kiểm tra bằng tay rằng không có ba bộ nào trong mười bộ ba này tạo thành một hệ Δ.

- *Lõi rỗng.* Hai bộ ba bất kỳ trong mười bộ ba này gặp nhau: phần bù của $012$ là $345$, và bộ này không có trong danh sách. Với chín bộ còn lại cũng vậy.
- *Lõi có một điểm.* Các bộ ba chứa $0$ có các phần còn lại $12, 13, 24, 35, 45$. Đây là các cạnh của chu trình $1 - 2 - 4 - 5 - 3 - 1$. Trong ba cạnh bất kỳ của một chu trình có năm điểm, có hai cạnh gặp nhau. Tại mỗi điểm khác cũng xảy ra như vậy.
- *Lõi có hai điểm.* Mỗi cặp điểm nằm trong đúng hai trong số mười bộ ba: $10 \cdot 3 = 30 = 2 \cdot 15$.

Bây giờ lấy một bản sao thứ hai của mười bộ ba này trên sáu điểm mới. Trong ba bộ bất kỳ của $20$ bộ ba, có hai bộ thuộc cùng một bản sao, và hai bộ này gặp nhau. Vậy lõi khác rỗng, và khi đó cả ba bộ thuộc cùng một bản sao. Vậy họ gồm $20$ bộ ba này không có hệ Δ nào gồm ba thành viên, và chương trình cho cùng kết quả. Nếu ta thêm một bộ ba khác bất kỳ, thì có một hệ Δ như vậy.
:::

Abbott và Gardner đã chứng minh rằng $20$ là số lớn nhất [@abbottgardner1969]. Với $k$ tổng quát và các tập có $w$ phần tử, có một chặn của Paul Erdős và Richard Rado: trong hơn $w!\,(k - 1)^w$ tập có $w$ phần tử, luôn có một hệ Δ gồm $k$ thành viên [@erdosrado1960]. Chứng minh của chặn này là dạng hữu hạn của Trường hợp 1 và Trường hợp 2 của ta. Với $w = 2$ và $k = 3$, chặn này là $8$, và với $w = 3$, nó là $48$. Các số chính xác $6$ và $20$ nhỏ hơn.

## Các điều kiện thấy được sự khác nhau

Xét poset $\operatorname{Fn}(n \times m, 2)$ gồm các điều kiện trên $n$ hàng và $m$ cột, với $n \ge 2$. Tại mỗi vị trí có ba khả năng: $0$, $1$ hoặc không có gì. Vậy poset này có $3^{nm}$ điều kiện. Bao nhiêu điều kiện trong số đó quyết định rằng hàng $0$ và hàng $1$ khác nhau?

Ta đếm các điều kiện còn lại. Trong một cột, hai hàng có $3 \cdot 3 = 9$ trạng thái có thể có. Chỉ hai trạng thái $(0, 1)$ và $(1, 0)$ cho thấy một sự khác nhau. Một điều kiện không cho thấy sự khác nhau nào nếu mỗi cột trong $m$ cột có một trong $7$ trạng thái còn lại. Các hàng khác là tự do. Vậy số mà ta muốn tìm là
$$ (9^m - 7^m) \cdot 3^{(n - 2) m} , $$ {#eq:cnch-count}
và số này chiếm tỉ lệ $1 - (7 / 9)^m$ trong tất cả các điều kiện.

| số cột $m$ | số điều kiện với $n = 2$ | số điều kiện quyết định $g_0 \ne g_1$ | tỉ lệ |
|---:|---:|---:|---:|
| 1 | 9 | 2 | 0.222 |
| 2 | 81 | 32 | 0.395 |
| 10 | 3486784401 | 3204309152 | 0.919 |

Chương trình so sánh công thức với kết quả đếm mọi điều kiện cho các $n$ và $m$ nhỏ. Khi $m$ tăng, tỉ lệ này tiến đến $1$. Nhưng nó không bao giờ bằng $1$: điều kiện rỗng không quyết định gì, với mỗi $m$.

::: pitfall
“Hầu hết các điều kiện quyết định rằng hai hàng khác nhau” và “các điều kiện quyết định điều đó là trù mật” là hai phát biểu khác nhau. Phát biểu thứ hai nói rằng *mỗi* điều kiện có một mở rộng thuộc loại này. Với hữu hạn cột, phát biểu thứ hai sai: một điều kiện có thể điền đầy hai hàng bằng cùng các giá trị. Chỉ khi có vô hạn cột thì mới luôn có một cột còn trống.
:::

::: check chk:cnch-computing
1. Chạy @alg:cnch-delta bằng tay với $k = 3$ và danh sách $\{1, 2\}, \{1, 3\}, \{2, 3\}, \{1, 4\}$. Thuật toán dừng ở cặp nào?
2. Trong @eq:cnch-ten, viết các phần còn lại của các bộ ba chứa điểm $5$ dưới dạng một chu trình.
3. Có bao nhiêu điều kiện của $\operatorname{Fn}(3 \times 2, 2)$ quyết định $g_0 \ne g_1$?
4. Có bao nhiêu điều kiện của $\operatorname{Fn}(2 \times m, 2)$ không có mở rộng nào trong cùng poset quyết định $g_0 \ne g_1$?
:::
