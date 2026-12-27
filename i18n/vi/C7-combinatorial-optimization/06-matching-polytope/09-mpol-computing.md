---
title: "Tính toán"
source: content/C7-combinatorial-optimization/06-matching-polytope/09-mpol-computing.md
source_hash: "ad9a296f"
translator: agent
reviewed_by: ""
---

Hãy cho các người chơi của @sec:mpol-opening chạy qua một vòng lặp. Bài toán quy hoạch đầu tiên chỉ có $x \ge 0$ và các phương trình. Nó trả lời 3 euro với sáu số một nửa. Phép tìm kiếm một lát cắt lẻ trả về lát cắt giữa hai tam giác, có giá trị 0. Thêm bất đẳng thức của nó và giải lại: 12 euro, và mọi giá trị đều là số nguyên. Vòng lặp cần một bất đẳng thức trong mười bất đẳng thức mà hệ có.

## Vòng lặp

Vòng lặp là @alg:pldy-cutting-loop với phép tìm kiếm là @alg:mpol-odd-cut. Ta cần điểm cuối cùng là một *góc* của bài toán quy hoạch. Khi đó nó cũng là một góc của $\operatorname{PM}(G)$, vì nó nằm trong $\operatorname{PM}(G)$ và đa diện lồi này là một phần của tập nghiệm của bài toán quy hoạch. Vậy nó là một cặp ghép hoàn hảo. Phương pháp đơn hình cho các góc như thế.

```go file=examples/C7/matchpoly/loop.go region=loop
c := polyhedra.Vec(cost...)
minus := make([]*big.Rat, len(c)) // the simplex method maximizes −cx
for i := range c {
    minus[i] = new(big.Rat).Neg(c[i])
}
var rows []polyhedra.Row
for v := range g.N {
    rows = append(rows, g.Star(v)...)
}
t := polyhedra.New(minus, rows) // no entry of −c is positive, so the dual method can start
for {
    if err = t.Dual(); err != nil {
        return rounds, t.Pivots, err
    }
    x := t.X()
    cuts := Violated(g, x)
    rounds = append(rounds, Round{x, polyhedra.Dot(c, x), len(cuts)})
    if len(cuts) == 0 {
        return rounds, t.Pivots, nil
    }
    for _, r := range cuts {
        t.Add(r)
    }
}
```

Biến `t` là bảng đơn hình. Với các chi phí $c \ge 0$, phương pháp đối ngẫu có thể bắt đầu ngay. Sau mỗi vòng, nó đi tiếp từ bảng cũ, vì một bất đẳng thức mới chỉ phá hỏng tính chấp nhận được của $x$ chứ không phá hỏng tính chấp nhận được của nghiệm đối ngẫu. Hàm `Violated` dựng một cây Gomory-Hu cho các khả năng thông qua $x$. Nó trả về các bất đẳng thức của mọi cạnh lẻ có nhãn nhỏ hơn 1 của cây, chứ không chỉ bất đẳng thức tốt nhất.

Mọi số đều là phân số chính xác. Vì thế phép kiểm tra “nhỏ hơn 1” là chính xác, và không cần sai số cho phép nào. Một chương trình dùng số thập phân cần một số $\tau$ nhỏ, chẳng hạn $10^{-6}$, và kiểm tra “nhỏ hơn $1 - \tau$”. Nếu không, một sai số làm tròn có thể khiến nó thêm mãi cùng một bất đẳng thức.

Vòng lặp có dừng không? Mỗi vòng thêm ít nhất một bất đẳng thức mà điểm vừa tìm được vi phạm. Vậy không có bất đẳng thức nào xuất hiện hai lần, và chỉ có hữu hạn bất đẳng thức. Cận này là hàm mũ, nhưng các lần chạy thực tế tốt hơn nhiều.

Để lập bảng, ta lấy $n$ điểm ngẫu nhiên trong một hình vuông có cạnh 1000. Chi phí của một cạnh của $K_n$ là khoảng cách, làm tròn lên thành một số nguyên.

| $n$ | số bất đẳng thức lát cắt lẻ | giá trị khi không có chúng | số vòng | số bất đẳng thức được thêm | số phép đổi cơ sở | giá trị lúc kết thúc |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 246 | 1693 | 1 | 0 | 12 | 1693 |
| 20 | 262124 | 1814 | 1 | 0 | 20 | 1814 |
| 30 | $2.7 \cdot 10^8$ | 1748 | 3 | 4 | 33 | 1798 |
| 40 | $2.7 \cdot 10^{11}$ | 1945.5 | 5 | 8 | 53 | 2060 |
| 60 | $2.9 \cdot 10^{17}$ | 2272.5 | 5 | 10 | 84 | 2386 |

Một phép thử so sánh mỗi giá trị cuối cùng với thuật toán bông hoa có trọng số (@alg:wmat-weighted-blossom), và chúng khớp nhau. Thuật toán đó nhanh hơn nhiều. Nhưng trong vòng lặp, ta có thể thay đổi bài toán: một điều kiện mới về các cặp là thêm một hàng.

## Một cặp ghép trong số nhiều cặp ghép

Cho nhiều bộ xử lý cùng lúc tìm một cặp ghép hoàn hảo. Nếu mỗi bộ xử lý nhìn vào phần đồ thị của riêng nó, chúng phải thống nhất về *một* cặp ghép hoàn hảo. Làm sao chúng làm được điều đó mà không nói chuyện với nhau? Hãy cho mỗi cạnh một trọng số ngẫu nhiên. Nếu may mắn, chỉ có một cặp ghép là nhẹ nhất.

Hãy thử với bảng $2 \times 2$ gồm các trọng số $w_{11} = w_{22} = 1$, $w_{12} = 2$, $w_{21} = 3$. Hai cặp ghép hoàn hảo có các trọng số 2 và 5. Đặt $B_{ij} = 2^{w_{ij}}$. Khi đó $\det B = 2 \cdot 2 - 4 \cdot 8 = -28 = -2^2 \cdot 7$. Số mũ của 2 trong định thức là trọng số 2 của cặp ghép nhẹ nhất.

Cách này đúng với mỗi đồ thị hai phía có $k$ đỉnh ở mỗi phía nếu cặp ghép hoàn hảo nhẹ nhất $M$ là duy nhất. Đặt $B_{ij} = 0$ nếu không có cạnh $ij$. Định thức là tổng của các số hạng $\pm 2^{w(N)}$ trên các cặp ghép hoàn hảo $N$. Mọi số hạng, trừ số hạng của $M$, đều chia hết cho $2^{w(M) + 1}$. Vậy $W = w(M)$ là số mũ của 2 trong $\det B$. Tương tự, gọi $B^{ij}$ là $B$ bỏ đi hàng $i$ và cột $j$. Cạnh $ij$ nằm trong $M$ khi và chỉ khi
$$ 2^{w_{ij}} \det(B^{ij}) / 2^{W} \quad \text{là số lẻ} . $$ {#eq:mpol-odd-minor}
Mọi định thức này có thể được tính cùng lúc, và mỗi định thức với nhiều bộ xử lý trong $O(\log^2 k)$ bước. Mulmuley, Vazirani và Vazirani tìm ra thuật toán này, cho cả các đồ thị tổng quát, trong đó một ma trận của Tutte thay cho $B$ [@mulmuley1987]. Nhưng vì sao cặp ghép nhẹ nhất là duy nhất?

*Bổ đề cô lập* (isolation lemma) của họ nói như sau: cho $\mathcal{F}$ là một họ khác rỗng bất kỳ gồm các tập con của một tập $E$ có $m \ge 1$ phần tử. Cho mỗi phần tử một trọng số trong $1, \dots, 2m$, độc lập và với các xác suất bằng nhau. Khi đó, với xác suất ít nhất là $\frac12$, chỉ có một tập của $\mathcal{F}$ có trọng số nhỏ nhất. Bạn chứng minh bổ đề này trong @exr:mpol-isolation. Với ba cặp ghép hoàn hảo của $K_4$ và các trọng số từ 1 đến 12, chương trình đếm mọi trường hợp: 2741508 trong $12^6 = 2985984$ cách cho trọng số cô lập được một cặp ghép, khoảng 92 phần trăm.

Các số ngẫu nhiên có cần thiết không? Với các đồ thị hai phía, Fenner, Gurjar và Thierauf dựng được một họ gồm $n^{O(\log n)}$ cách cho trọng số, trong đó ít nhất một cách cô lập một cặp ghép hoàn hảo. Vậy có thể tìm một cặp ghép hoàn hảo của một đồ thị hai phía mà không cần số ngẫu nhiên, bằng các mạch có cỡ $n^{O(\log n)}$ và độ sâu $O(\log^2 n)$ [@fennergurjarthierauf2021]. Chứng minh dùng đa diện lồi của đồ thị hai phía trong @thm:mpol-bipartite: các điểm có trọng số nhỏ nhất tạo thành một mặt, và mỗi trọng số mới làm cho mặt ấy nhỏ đi. Svensson và Tarnawski làm được điều tương tự cho các đồ thị tổng quát với các mặt của đa diện lồi của Edmonds. Họ cần $O(\log^3 n)$ bước với $n^{O(\log^2 n)}$ bộ xử lý [@svenssontarnawski2017]. Ta phát biểu cả hai kết quả mà không chứng minh.

::: check chk:mpol-computing
1. Vì sao điểm cuối cùng của vòng lặp là một cặp ghép hoàn hảo chứ không phải một tổ hợp lồi?
2. Trong ví dụ $2 \times 2$, hãy kiểm tra cạnh 12 bằng @eq:mpol-odd-minor.
3. Trong ví dụ, điều gì hỏng nếu mọi trọng số đều là 1?
4. Vòng lặp dừng sau một vòng với một điểm vẫn còn các số một nửa. Có thể như vậy không?
:::
