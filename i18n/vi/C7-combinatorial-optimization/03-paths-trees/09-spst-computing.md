---
title: "Tính toán"
source: content/C7-combinatorial-optimization/03-paths-trees/09-spst-computing.md
source_hash: "4199a877"
translator: agent
reviewed_by: ""
---

Một chương trình in ra “15” có thể sai, còn một chương trình in ra một đường đi và một thế thì kiểm tra được. Bộ kiểm tra cho đường đi đủ ngắn để đọc trong một phút. Nó không biết đường đi đã được tìm ra như thế nào.

```go file=examples/C7/paths/check.go region=check-path
for _, a := range d.Arcs {
    if pi[a.To]-pi[a.From] > a.Cost {
        return fmt.Errorf("the arc %v is shorter than the difference of the potential", a)
    }
}
at, cost := s, 0
for _, i := range p {
    if d.Arcs[i].From != at {
        return fmt.Errorf("the arc %v does not start at %d", d.Arcs[i], at)
    }
    at, cost = d.Arcs[i].To, cost+d.Arcs[i].Cost
}
if at != t || cost != pi[t]-pi[s] {
    return fmt.Errorf("the path ends at %d with the cost %d, the bound is %d", at, cost, pi[t]-pi[s])
}
return nil
```

Theo @eq:spst-telescope, một cặp vượt qua phép thử này là tối ưu. Gói chương trình `examples/C7/paths` làm theo cách này cho cả chương. Trừ hàng cuối của bảng, mỗi thuật toán trả về một nghiệm cùng với một nghiệm đối ngẫu, và một hàm riêng kiểm tra cả hai.

| bài toán | nghiệm | chứng chỉ | thời gian |
| --- | --- | --- | --- |
| đường đi ngắn nhất | đường đi | thế, hoặc các tầng lát cắt | $O(n^2 + m)$ |
| trung bình nhỏ nhất | chu trình | thế cho $c - \mu^*$ | $O(nm)$ |
| cây khung rẻ nhất | cây | các số $z_U$ | $O(m \log m)$ |
| cây có hướng từ gốc rẻ nhất | cây có hướng từ gốc | các số $y_U$ | $O(nm)$ |
| $k$ cây có hướng từ gốc | các tập cung | một tập có ít hơn $k + 1$ cung đi vào | $km$ luồng |

Thời gian $O(n^2 + m)$ là cho các chi phí không âm, hoặc cho một ước đoán làm cho chúng không âm. Thời gian cho cây khung không kể việc ghi ra tất cả các tập, vốn có thể cần $O(n^2)$ bước.

## Không làm tròn

Mọi chương trình đều dùng số nguyên. Trong công thức Karp, hai thương $p/q$ và $p'/q'$ có mẫu số dương được so sánh bằng $p q' < p' q$. Thế cho các chi phí $c - \mu^*$ có phân số, nhưng $\mu^* = c(C) / \lvert C \rvert$. Vậy bộ kiểm tra nhân với độ dài của chu trình, và nó thử các chi phí nguyên $\lvert C \rvert \, c(a) - c(C)$. Nếu một chứng chỉ được thử bằng các số đã làm tròn, một nghiệm sai có thể lọt qua, và khi đó phép thử chẳng có mấy giá trị.

## So sánh với tìm kiếm vét cạn

Các phép thử của gói chương trình so sánh các thuật toán, trên các đầu vào ngẫu nhiên nhỏ, với một phép tìm kiếm vét cạn hoặc với cận của nghiệm đối ngẫu. Nhiều chi phí là số âm ở những chỗ định lý cho phép, như trong @thm:spst-karp và @thm:spst-arborescence.

| thuật toán | số đầu vào ngẫu nhiên | số đỉnh | so sánh với |
| --- | --- | --- | --- |
| tìm kiếm có ước đoán | 2000 | 2 đến 6 | mọi đường đi |
| các tầng lát cắt | 1000 | 2 đến 6 | khoảng cách |
| công thức Karp | 2000 | 1 đến 6 | mọi chu trình |
| Kruskal với $z$ | 1000 | 2 đến 7 | cận của nghiệm đối ngẫu |
| cây có hướng từ gốc với $y$ | 3000 | 1 đến 6 | mọi cây có hướng từ gốc |
| các cây có hướng từ gốc rời nhau | 300 | 2 đến 5 | tập yếu nhất |

Cũng cần thử chính các bộ kiểm tra. Gói chương trình đưa cho mỗi loại bộ kiểm tra một chứng chỉ sai, chẳng hạn một thế bị đổi một số hoặc một cây có chu trình, và bộ kiểm tra phải bác bỏ nó. Một bộ kiểm tra chấp nhận mọi thứ cũng sẽ vượt qua mọi phép thử khác.

::: example ex:spst-random-guess (Một ước đoán tiết kiệm được bao nhiêu)
Trên bản đồ, với đích là G, chúng tôi đã tạo 1000 ước đoán ngẫu nhiên thỏa @eq:spst-guess. Khi đó phép tìm kiếm hoàn tất 4 thị trấn với 24 ước đoán trong số đó, 5 thị trấn với 33, 6 thị trấn với 135, 7 thị trấn với 364, và cả 8 thị trấn với 444. Vậy một ước đoán ngẫu nhiên không giúp được nhiều, dù mỗi ước đoán ấy đều được phép. Ước đoán dùng hai trục có biết đôi điều về bản đồ, và nó chỉ hoàn tất bốn thị trấn của đường đi ngắn nhất. Cả 1001 lần tìm kiếm đều trả về 15.
:::

::: check chk:spst-computing
1. Bộ kiểm tra đường đi nhận đường đi A, C, D, G và thế $0, 4, 6, 11, 8, 10, 15, 4$. Nó có chấp nhận không?
2. Bộ kiểm tra không thử xem $\pi$ có đến từ một phép tìm kiếm hay không. Vì sao đó không phải là một lỗ hổng?
3. Hai chu trình có chi phí 7 và 12 và độ dài 5 và 9. Trung bình nào nhỏ hơn? Hãy so sánh mà không dùng phép chia.
:::
