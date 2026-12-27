---
title: "Tính toán"
source: content/C7-combinatorial-optimization/01-graph-problems/09-gopt-computing.md
source_hash: "00231b1f"
translator: agent
reviewed_by: ""
---

## Tìm kiếm vét cạn

Tìm kiếm vét cạn thì chậm, nhưng nó vẫn có ích. Nó không cần lý thuyết nào, nên nó là trọng tài cho mọi thuật toán nhanh: hãy chạy cả hai trên hàng nghìn thể hiện nhỏ rồi so sánh. Gói `examples/C7/bruteforce` làm việc này cho cả chương.

::: algorithm alg:gopt-brute-force (Tìm kiếm vét cạn)
Đầu vào: một thủ tục liệt kê các tập chấp nhận được của một thể hiện, mỗi tập ít nhất một lần, và các chi phí $c$.

1. đặt $B$ là “chưa có gì”
2. với mỗi tập chấp nhận được $F$ của danh sách: tính $c(F)$; nếu $B$ là “chưa có gì” hoặc $c(F) < c(B)$, đặt $B = F$
3. trả về $B$
:::

Danh sách hữu hạn, nên việc tìm kiếm dừng. Sau mỗi vòng, $B$ là một tập rẻ nhất trong những tập mà danh sách đã đưa ra cho tới lúc đó. Vậy cuối cùng $B$ là một nghiệm tối ưu, hoặc là “chưa có gì” nếu họ rỗng. Với $N$ tập trong danh sách và nhiều nhất $k$ phần tử trong mỗi tập, việc tìm kiếm cần nhiều nhất $kN$ phép cộng và $N$ phép so sánh chi phí, cộng với thời gian liệt kê. Trong Go, một danh sách các tập là một bộ lặp, và vòng lặp có năm dòng.

```go file=examples/C7/bruteforce/search.go region=brute-force
for F := range family {
    if cost := Cost(c, F); !ok || cost < value {
        best, value, ok = append([]int(nil), F...), cost, true
    }
}
```

Năm câu hỏi chỉ khác nhau ở bộ lặp. Với đường đi và mạng đường, bộ lặp chạy qua cả $2^{12} = 4096$ tập con của tập các con đường và kiểm tra từng tập. Các cách ghép cặp, các lộ trình và các cách chia nhóm được liệt kê trực tiếp. Bảng sau cho kết quả với tám thị trấn.

| Câu hỏi | Số tập chấp nhận được | Giá trị tối ưu | Số tập tối ưu |
| --- | --- | --- | --- |
| đường đi từ A đến G | 18 | 15 | 1 |
| mạng đường | 814 | 31 | 12 |
| ghép cặp | 105 | 18 | 2 |
| lộ trình | 2520 | 38 | 3 |
| chia nhóm | 128 | 48 | 1 |

Cột cuối cảnh báo về cách nói “nghiệm tốt nhất”: chương trình tìm ra một trong 12 mạng đường, và một chương trình khác có thể tìm ra một mạng khác. Một phép kiểm thử nên so sánh các giá trị, và nên kiểm tra rằng tập thu được là chấp nhận được.

## Đặt thủ tục cho giá trị lên trên

Chương trình cho @alg:gopt-self-reduction nhận một thủ tục cho giá trị và không bao giờ nhìn thấy họ các tập chấp nhận được. Ta đưa cho nó tìm kiếm vét cạn làm thủ tục và bỏ qua tập mà việc tìm kiếm tìm ra. Với câu hỏi ghép cặp, điều này cho 29 lần chạy qua 105 cách ghép cặp, và kết quả là $\{AH, BE, CF, DG\}$. Các phép kiểm thử chạy nó trên 2000 họ ngẫu nhiên gồm các tập con của một tập nhỏ, có chi phí âm, có các giá trị bằng nhau, và có những tập chứa nhau. Trong mỗi lần chạy, kết quả là một tập chấp nhận được đạt giá trị tối ưu. Một phép kiểm thử không chứng minh điều gì về các họ khác, nhưng nó tìm ra những lỗi thường gặp.

## Thời gian tăng như thế nào

Bảng tiếp theo, lấy từ chương trình, đếm xem với $n$ thị trấn có bao nhiêu lộ trình và bao nhiêu cách chia nhóm. Nó cũng đếm các phép cộng của việc tìm lộ trình, $n$ phép cho mỗi lộ trình. Cột cuối là số phép cộng của thuật toán Held-Karp trong D12 (@alg:dyp-held-karp). Thuật toán này tìm lộ trình ngắn nhất bằng một bảng theo các tập con của tập thị trấn.

| $n$ | Lộ trình | Phép cộng, mọi lộ trình | Cách chia nhóm | Phép cộng, Held-Karp |
| --- | --- | --- | --- | --- |
| 6 | 60 | 360 | 32 | 165 |
| 7 | 360 | 2520 | 64 | 486 |
| 8 | 2520 | 20160 | 128 | 1351 |
| 9 | 20160 | 181440 | 256 | 3592 |
| 10 | 181440 | 1814400 | 512 | 9225 |
| 11 | 1814400 | 19958400 | 1024 | 23050 |

Từ 10 lên 11 thị trấn, việc tìm lộ trình tăng 11 lần, và thị trấn tiếp theo nhân nó với 12. Với Held-Karp, thừa số là 2.5 và dần tới 2. Số cách chia nhóm tăng gấp đôi với mỗi thị trấn. Vì vậy 40 thị trấn nằm ngoài tầm với của phương pháp thứ nhất, và là khó với phương pháp thứ hai, vì bảng cần bộ nhớ cho $2^{39}$ tập con. Ta in ra kết quả đếm chứ không in số giây, vì số giây khác nhau trên mỗi máy tính. Các thừa số thì không khác: với một máy tính nhanh hơn 1000 lần, trong cùng thời gian, tìm kiếm vét cạn trên các lộ trình được thêm hai hoặc ba thị trấn, còn Held-Karp được thêm khoảng chín.

Chương 12 giải các thể hiện lớn hơn của câu hỏi về lộ trình. Nó không liệt kê các lộ trình. Nó dùng các bài toán nới lỏng như trong @sec:gopt-ratio, và loại ngay một lúc những phần rất lớn của họ này, vì cận dưới của chúng đã quá cao.

::: check chk:gopt-computing
1. Tìm kiếm vét cạn trên 4096 tập con của tập các con đường tìm ra mạng đường rẻ nhất. Với 30 con đường thì có bao nhiêu tập con?
2. Hai chương trình trả về hai cách ghép cặp khác nhau với cùng các chi phí. Có phải một trong hai sai không?
3. Trong bảng, hãy tính thừa số giữa hàng 8 và hàng 9 cho các lộ trình và cho Held-Karp.
:::
