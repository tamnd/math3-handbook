---
title: "Tính toán với matroid"
source: content/C7-combinatorial-optimization/08-matroids/09-mati-computing.md
source_hash: "0790c848"
translator: agent
reviewed_by: ""
---

Một matroid trên 30 phần tử có thể có hơn một tỉ tập độc lập. Vậy không chương trình nào nhận một matroid dưới dạng một danh sách. Thay vào đó, một thuật toán cần gì? Trong chương này, nó chỉ cần các câu trả lời cho một câu hỏi.

## Một câu hỏi là đủ

```go file=examples/C7/matroid/matroid.go region=interface
// Matroid is a matroid on the elements 0, ..., Size()-1.
type Matroid interface {
    Size() int
    Independent(S []int) bool
}
```

Với chương trình của chúng ta, một kiểu có hai phương thức này là một matroid. Các câu trả lời có thể đến từ một đồ thị, từ các màu, từ một ma trận hoặc từ một thuật toán khác. Hàm `Intersect` không bao giờ nhìn vào bên trong. Cùng một đoạn mã ấy dùng được cho các con đường xe đạp, cho một đồ thị hai phía và cho hợp của các matroid. Ta phải bảo đảm rằng các câu trả lời đúng là của một matroid. Nếu không, kết quả có thể sai, và chương trình không nhận ra điều đó.

Thời gian được đo bằng số câu hỏi. Theo @thm:mati-algorithm, số này là $O(r^2 \lvert E \rvert)$, và phần việc còn lại thì nhỏ khi so với nó. Ta đếm xem điều gì xảy ra với các đồ thị ngẫu nhiên. Mỗi đồ thị có $n$ đỉnh, và mỗi cạnh nhận ngẫu nhiên một trong $n - 1$ màu. Các số trong bảng là trung bình trên 20 đồ thị, riêng đường đi dài nhất là giá trị lớn nhất. Ta bắt đầu với tập rỗng.

| $n$ | $\lvert E \rvert$ | Kích thước của $I$ | Đường đi dài nhất | Số câu hỏi |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 20 | 8.25 | 5 | 307 |
| 20 | 40 | 17.20 | 9 | 1651 |
| 40 | 80 | 34.95 | 7 | 9755 |
| 20 | 80 | 18.65 | 5 | 2781 |
| 20 | 160 | 19.00 | 3 | 4531 |

Với hàng cuối, định lý cho phép $20 \cdot 21 \cdot 160 = 67200$ câu hỏi. Chương trình đã hỏi khoảng 4500 câu, vì phần lớn các lần tìm kiếm kết thúc sau vài bước: nhiều phần tử xuất phát cũng là phần tử đích. Khi có nhiều cạnh hơn, các đường đi ngắn hơn. Các lần tìm kiếm khó là các lần cuối, khi chỉ còn ít phần tử tự do.

Các thuật toán nhanh hơn dùng điều này. Cunningham đã chặn tổng độ dài của mọi đường đi ngắn nhất, và xử lý cùng lúc các đường đi có cùng độ dài [@cunningham1986]. Các công trình sau cho thấy $O(\lvert E \rvert \, r \log r)$ câu hỏi là đủ [@chakrabarty2019]. Nếu $r$ gần bằng $\lvert E \rvert$, số này vẫn lớn hơn $\lvert E \rvert^2$, và vào năm 2021, một thuật toán cũng đã xuống dưới ranh giới này [@blikstad2021].

## Tính hợp bằng giao

Chương trình cho hợp của các matroid đi theo chứng minh của @thm:mati-union. Kiểu `Copies` có phần tử $in + e$ cho bản sao thứ $i$ của $e$, trong đó $n$ là số phần tử. Nó hỏi mỗi matroid về phần của riêng matroid đó. Mọi bản sao của $e$ nhận cùng một màu, nên có thể lấy nhiều nhất một bản sao trong số đó.

```go file=examples/C7/matroid/union.go region=union
n := m[0].Size()
class := make([]int, len(m)*n) // all copies of an element have the same class
for e := range class {
    class[e] = e % n
}
common, S, _ := Intersect(Copies{m}, Colors(class))
I = make([][]int, len(m))
for _, e := range common {
    I[e/n] = append(I[e/n], e%n)
}
for e := range n { // T has the elements with all copies in S
    all := true
    for i := range m {
        all = all && slices.Contains(S, i*n+e)
    }
    if all {
        T = append(T, e)
    }
}
```

Với $K_4$ và hai bản sao, kết quả là hai cây khung. Với đồ thị Petersen, chương trình tìm được hai rừng có $9 + 6$ cạnh, như trong @ex:mati-petersen. Với $k = 2$, nó cũng cho thấy rằng không thể có hai cây khung. Khi đó tập $T$ là tập rỗng, và các lớp của nó là mười đỉnh đơn lẻ.

## Ba matroid là quá nhiều

::: proposition prop:mati-three (Ba matroid) {lean="none: tính NP-đầy đủ của các bài toán cụ thể không có trong Mathlib"}
Bài toán sau là NP-đầy đủ. Cho matroid của một đồ thị và hai matroid phân hoạch trên cùng một tập $E$, và cho một số $k$. Có hay không một tập gồm $k$ phần tử độc lập trong cả ba matroid?
:::

::: proof
Bài toán này thuộc NP, vì ta có thể kiểm tra nhanh một tập cho trước. Ta quy dẫn từ bài toán đường đi Hamilton trong một đồ thị vô hướng $G$, là một bài toán NP-đầy đủ (@exr:ckl-ham-path). Gọi $n$ là số đỉnh của $G$. Cho $E$ chứa hai cung với mỗi cạnh $uv$ của $G$: từ $u$ đến $v$ và từ $v$ đến $u$. Trong matroid thứ nhất, một tập cung là độc lập nếu nó không có chu trình khi ta bỏ qua các hướng. Ở đó hai cung của cùng một cạnh là hai phần tử song song. Trong matroid thứ hai, nhiều nhất một cung được đi ra khỏi mỗi đỉnh. Trong matroid thứ ba, nhiều nhất một cung được đi vào mỗi đỉnh. Đặt $k = n - 1$.

Một đường đi Hamilton của $G$, với một trong hai hướng của nó, cho $n - 1$ cung độc lập trong cả ba matroid. Ngược lại, gọi $F$ là một tập độc lập chung có $n - 1$ cung. Theo matroid thứ nhất, $F$ là một cây khung. Theo hai matroid kia, với mỗi đỉnh, trong $F$ có nhiều nhất một cung đi ra khỏi nó và nhiều nhất một cung đi vào nó. Vậy mỗi đỉnh có nhiều nhất hai đỉnh kề trong cây. Một cây trong đó mọi bậc không quá 2 là một đường đi. Vậy $F$ là một đường đi Hamilton của $G$.
:::

Bài toán mới vẫn thuộc lớp bài toán của @def:gopt-problem, và ta có thể dùng cận của hai matroid bất kỳ trong ba matroid. Một lộ trình đi một vòng qua mọi đỉnh, bỏ đi một cung của nó, là một tập độc lập chung của ba matroid trong chứng minh. Lấy hai matroid bất kỳ trong ba matroid này. Nếu không có chi phí nào âm, thì chi phí của một tập rẻ nhất trong các tập độc lập chung có $n - 1$ cung là một cận dưới cho bài toán người du lịch. Nhưng một câu trả lời chính xác cho cả ba matroid trong thời gian đa thức sẽ cho P = NP.

Ranh giới này cũng hiện ra trong các con số. Giả sử không có trọng số nào âm. Nếu ta luôn thêm một phần tử nặng nhất có thể, thì với hai matroid, ta được ít nhất một nửa giá trị tối ưu (@exr:mati-greedy-half), và tương tự, với ba matroid, ta được ít nhất một phần ba.

## Bài toán chẵn lẻ trên matroid

Còn một bài toán nữa nằm ở ranh giới. Trong một đồ thị không có khuyên, một cặp ghép là một tập cạnh, và mỗi cạnh mang theo hai đầu của nó. Trong một bài toán giao, mỗi phần tử phải tốt đối với cả hai matroid. [Bài toán chẵn lẻ trên matroid]{.idx} (matroid parity problem) chứa cả hai loại bài toán này. Cho một matroid và một phân hoạch các phần tử của nó thành các cặp. Hãy tìm nhiều cặp nhất có thể sao cho hợp của các cặp độc lập.

Với hai matroid $M_1$ và $M_2$ trên $E$, lấy hai bản sao $e'$ và $e''$ của mỗi phần tử. Gọi một tập là độc lập nếu các phần tử $e'$ của nó độc lập trong $M_1$ và các phần tử $e''$ của nó độc lập trong $M_2$. Với các cặp $\{e', e''\}$, đây là bài toán giao của hai matroid. Với một cặp ghép trong một đồ thị, lấy cặp $\{(e, u), (e, v)\}$ cho mỗi cạnh $e = uv$, và một matroid phân hoạch trong đó mỗi đỉnh được xuất hiện một lần.

Lovász nghiên cứu bài toán này vào năm 1980 [@lovasz1980]. Trong trường hợp tổng quát, không thuật toán nào giải được nó mà số câu hỏi về tính độc lập bị chặn bởi một đa thức. Nhưng nếu matroid được cho bằng các vectơ, ông đã tìm ra một công thức cho giá trị lớn nhất và một thuật toán chạy trong thời gian đa thức. Với dạng có trọng số, cũng cho các vectơ, mãi về sau Iwata và Kobayashi mới đưa ra một thuật toán chạy trong thời gian đa thức [@iwatakobayashi2021]. Chỉ một câu hỏi ấy là quá yếu cho nhiều việc khác. Jensen và Korte đã chứng minh, với nhiều tính chất của matroid, rằng không thuật toán nào quyết định được chúng mà số câu hỏi bị chặn bởi một đa thức [@jensenkorte1982].

::: check chk:mati-computing
1. Mô tả bằng lời phương thức `Independent` cho matroid đều $U_{k,n}$. Một câu hỏi cần bao nhiêu bước?
2. Trong bảng, vì sao kích thước của $I$ không bao giờ lớn hơn $n - 1$?
3. Vì sao với ba matroid của @prop:mati-three, ta không thể dùng @alg:mati-intersection bằng cách lấy hai matroid và đến cuối mới kiểm tra matroid thứ ba?
4. Matroid nào và các cặp nào mô tả một cặp ghép lớn nhất trong một tam giác? Câu trả lời là gì?
:::
