---
title: "Tính toán"
source: content/C7-combinatorial-optimization/05-weighted-matchings/09-wmat-computing.md
source_hash: "24596c93"
translator: agent
reviewed_by: ""
---

Gói `examples/C7/matching` có các chương trình cho chương này: phương pháp Hungary, thuật toán bông hoa với các bảng của nó, thuật toán Edmonds, phủ cạnh, T-nối và người đưa thư. Một chương trình có bông hoa phải xử lý nhiều trường hợp, và rất dễ mắc lỗi. Làm sao ta tin được câu trả lời của nó? Ta không cần phải tin. Nó cho một cặp ghép và một nghiệm đối ngẫu, và một chương trình thứ hai kiểm tra cả hai.

## Chỉ dùng số nguyên

Theo @prop:wmat-half-integral, mọi biến đều là bội của $\frac12$ nếu các chi phí là số nguyên. Vậy chương trình lưu $2 y_v$, $2 y_S$ và hai lần độ hở của mỗi cạnh. Tất cả các số này đều nguyên. Trong giới hạn 2, chương trình chia độ hở đã nhân đôi của một cạnh giữa hai nút ngoài cho 2. Chứng minh của mệnh đề cho thấy độ hở đã nhân đôi ấy là số chẵn.

## Bộ kiểm tra

Bộ kiểm tra không biết gì về các cây và các bông hoa. Nó nhận đồ thị, một danh sách cạnh và nghiệm đối ngẫu đã nhân đôi. Nó thử các điều kiện của @prop:wmat-weak-duality: các cạnh tạo thành một cặp ghép hoàn hảo, không có cạnh nào mang nhiều hơn chi phí của nó, và hai giá trị bằng nhau.

```go file=examples/C7/matching/check.go region=check
hit := make([]int, g.N) // the edges of m at each vertex
cost := 0
for _, e := range m {
    hit[g.Edges[e].U]++
    hit[g.Edges[e].V]++
    cost += g.Edges[e].Cost
}
for v, k := range hit {
    if k != 1 {
        return fmt.Errorf("%d edges of the matching are at the vertex %d", k, v)
    }
}
load := make([]int, len(g.Edges)) // the sum of the variables at each edge
for i, e := range g.Edges {
    load[i] = d.Y[e.U] + d.Y[e.V]
}
for _, s := range d.Sets {
    in := make([]bool, g.N)
    for _, v := range s.V {
        in[v] = true
    }
    if size := count(in); s.Y < 0 || size%2 == 0 || size < 3 {
        return fmt.Errorf("the set %v with the number %d is not allowed", s.V, s.Y)
    }
    for i, e := range g.Edges {
        if in[e.U] != in[e.V] {
            load[i] += s.Y
        }
    }
}
for i, e := range g.Edges {
    if load[i] > 2*e.Cost {
        return fmt.Errorf("the edge %v carries %d halves", e, load[i])
    }
}
if d.Value() != 2*cost {
    return fmt.Errorf("the matching costs %d and the dual value is %d halves", cost, d.Value())
}
return nil
```

Các phép thử của gói dùng bộ kiểm tra trên 4000 đồ thị ngẫu nhiên có nhiều nhất tám đỉnh, và chúng so sánh các chi phí với kết quả của một phép tìm kiếm qua mọi cặp ghép. Nếu không có cặp ghép hoàn hảo, một hàm ngắn khác bỏ tập $A$ đi và đếm các thành phần lẻ.

::: example ex:wmat-second-proof (Một chứng minh thứ hai cho các thị trấn)
Với tám thị trấn, chương trình không tìm ra các hình tròn của Mục 5.1. Nó trả về các cặp AB, CF, DG và EH với các bán kính
$$ y_A = y_C = y_F = y_G = \tfrac52, \qquad y_B = y_E = y_H = 2, \qquad y_D = \tfrac32 , $$
và với một con hào rộng $\frac12$ quanh B, E và H. Các bán kính có tổng $\frac{35}{2}$, và cộng thêm hào thì được 18. Hãy kiểm tra một con đường vượt qua hào: AB có $\frac52 + 2 + \frac12 = 5$ km. Có nhiều nghiệm đối ngẫu tối ưu, và chương trình trả về một trong số đó. Vì vậy một phép thử không được so sánh nghiệm đối ngẫu với một nghiệm đã lưu. Nó phải kiểm tra chính nghiệm mà chương trình trả về.
:::

## Chương trình phải làm bao nhiêu việc?

Bảng sau cho các lần chạy với các điểm ngẫu nhiên trong một hình vuông cạnh 1000. Mỗi cặp điểm có chi phí là khoảng cách của nó, làm tròn lên thành số nguyên. Số vòng là số lần thay đổi nghiệm đối ngẫu. Hai cột cuối cho số hào lúc kết thúc và tổng các bề rộng của chúng.

| số điểm | chi phí | số vòng | số lần co lại | số lần mở ra | số hào | bề rộng |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | 1753 | 40 | 10 | 1 | 9 | 132 |
| 40 | 2304 | 66 | 6 | 1 | 5 | 43 |
| 80 | 2819 | 146 | 23 | 1 | 22 | 308 |
| 160 | 3920 | 368 | 33 | 2 | 30 | 377.5 |

Định lý cho phép $\frac{n}{2} \cdot \frac{3n}{2}$ vòng, tức là 19200 với $n = 160$. Chương trình cần 368 vòng. Ở đây hiếm khi phải mở một bông hoa ra, nhưng ví dụ trong Mục 5.5 cần một lần. Các hào chỉ chiếm một phần nhỏ của giá trị đối ngẫu. Nhưng nếu không có chúng thì sẽ không có chứng minh rằng cặp ghép là rẻ nhất.

## Các thuật toán nhanh hơn

Chương trình của ta xét mọi cạnh trong mỗi vòng. Nó cũng xét cả các bông hoa đã được mở ra, cách này đơn giản hơn nhưng chậm hơn so với phép đếm trong Mục 5.6. Với các cấu trúc dữ liệu tốt, Gabow [@gabow2018] tìm được một cặp ghép có trọng số lớn nhất trong $O(n(m + n \log n))$ bước. Với các trọng số nguyên có giá trị tuyệt đối nhiều nhất là $N$, thuật toán của Duan, Pettie và Su [@duanpettiesu2018] tìm được một cặp ghép hoàn hảo có trọng số lớn nhất hoặc nhỏ nhất trong $O(m \sqrt{n} \log(nN))$ bước. Với bài toán tìm một cặp ghép lớn nhất khi không có trọng số, thuật toán của Micali và Vazirani [@micali1980] cần $O(\sqrt{n}\, m)$ bước. Ta nêu các cận này mà không chứng minh.

::: pitfall pit:wmat-rounding (Các khoảng cách không nguyên)
Khoảng cách giữa hai điểm trong mặt phẳng thường là một căn bậc hai. Nếu chương trình làm việc với các số thập phân đã làm tròn thì một cạnh chặt có thể có độ hở $10^{-13}$, và thuật toán phát triển sai cây hoặc không bao giờ dừng. Hãy làm tròn các chi phí một lần lúc bắt đầu thành các số nguyên theo một đơn vị cố định, và giải chính xác bài toán mới này. Nếu mỗi chi phí thay đổi nhiều nhất $\delta$ thì xét theo các chi phí thật, cặp ghép mà bạn tìm được chỉ đắt hơn cặp ghép tốt nhất nhiều nhất là $n \delta$.
:::

::: check chk:wmat-computing
1. Vì sao bộ kiểm tra thử xem mỗi tập có số đỉnh lẻ không?
2. Bộ kiểm tra sẽ nói gì nếu chương trình trả về một cặp ghép hoàn hảo không phải là rẻ nhất?
3. Số $n\delta$ trong cảnh báo ở trên từ đâu mà có?
:::
