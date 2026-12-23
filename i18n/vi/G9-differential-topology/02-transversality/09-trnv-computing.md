---
title: "Đếm sau một phép đẩy"
source: content/G9-differential-topology/02-transversality/09-trnv-computing.md
source_hash: "06f20686"
translator: agent
reviewed_by: ""
---

Hai đường cong cắt nhau bao nhiêu lần? Mục này tính con số đó và chứng minh nó, cho cả mọi đường cong ở gần.

## Đường cong và hộp

Cho $P$ và $Q$ là các đường cong đóng trơn trong mặt phẳng với tham số trong $[0, 1]$. Các thành phần của chúng là các tổng hữu hạn của các số hạng $a \cos 2\pi kt$ và $b \sin 2\pi kt$. Đặt
$$ F(s, t) = P(s) - Q(t) , \qquad DF(s, t) = \bigl( P'(s) \;\; {-Q'(t)} \bigr) . $$ {#eq:trnv-crossing-map}
Các giao điểm là các không điểm của $F$. Tại một không điểm, $P$ và $Q$ hoành với nhau khi và chỉ khi ma trận $DF$ cỡ $2 \times 2$ khả nghịch. @fig:trnv-count cho thấy hai đường cong cùng với các giao điểm của chúng.

::: figure fig:trnv-count {fig=g9-trnv-count width=0.95}
Hai đường cong đóng và các giao điểm của chúng. (a) Các đường cong trong mặt phẳng, với một chấm tại mỗi giao điểm. (b) Hình vuông của các tham số $(s, t)$. Thành phần thứ nhất của $F$ triệt tiêu trên các đường màu tím, và thành phần thứ hai triệt tiêu trên các đường màu xanh lục. Các hộp là các hộp của chứng chỉ, mỗi hộp bao quanh một không điểm của $F$.
:::

Với các khoảng $s$ và $t$, một chương trình có thể tính hai khoảng chứa các thành phần của $F$ trên hộp $B = s \times t$, và bốn khoảng chứa các phần tử của $DF$. Mỗi phép toán làm tròn đầu dưới của khoảng xuống và đầu trên lên. Vậy các khoảng bao này luôn đúng, bất chấp các sai số làm tròn.

::: algorithm alg:trnv-crossings (Các giao điểm của hai đường cong đóng)
Đầu vào: $F$ như trong @eq:trnv-crossing-map, một bề rộng nhỏ nhất $w$, và một cận $\mu \geq 0$ cho phép đẩy. Mọi khoảng bao được nới rộng thêm $\mu$ ở cả hai đầu.

1. Chia $[0, 1]^2$ thành các hộp và đưa chúng vào một danh sách. Lặp lại các bước 2 đến 4 cho đến khi danh sách rỗng.
2. Lấy một hộp $B$ từ danh sách. Nếu một khoảng bao của $F(B)$ cho thấy một thành phần của $F$ không có không điểm trên $B$, hãy loại $B$.
3. Nếu không, dùng @alg:trnv-certificate cho một hộp $B'$ lớn hơn một chút. Nếu thuật toán đó tìm thấy đúng một không điểm trong $B'$, hãy ghi lại không điểm này, trừ khi nó đã được ghi rồi. Nếu thuật toán đó không tìm thấy không điểm nào trong $B'$, hãy loại $B$.
4. Nếu bước 3 không quyết định được gì, hãy chia $B$ thành bốn hộp và đưa chúng vào danh sách. Nếu $B$ nhỏ hơn $w$, hãy dừng và báo "không quyết định được".

Đầu ra: danh sách các giao điểm, hoặc "không quyết định được".
:::

::: algorithm alg:trnv-certificate (Đúng một không điểm hoành trong một hộp)
Đầu vào: một hộp $B$ với tâm $c$, và các khoảng bao của $F(c)$ và của $DF(B)$.

1. Lấy ma trận các điểm giữa của khoảng bao của $DF(B)$, và tính một ma trận nghịch đảo gần đúng $Y$ của nó bằng số dấu phẩy động. Mọi ma trận khả nghịch $Y$ đều được phép.
2. Tính một hộp chứa
$$ K(B) = c - Y F(c) + \bigl( I - Y \, DF(B) \bigr) (B - c) . $$ {#eq:trnv-krawczyk}

Đầu ra: "đúng một không điểm, và nó hoành" nếu $K(B)$ nằm ở phần trong của $B$. "Không có không điểm" nếu $K(B)$ và $B$ không có điểm chung. Trong các trường hợp còn lại, "chưa quyết định".
:::

*Vì sao đây là một chứng minh.* Đặt $T(z) = z - Y F(z)$. Áp dụng định lý giá trị trung bình cho từng thành phần, ta được $T(B) \subseteq K(B)$. Một không điểm của $F$ trong $B$ là một điểm bất động của $T$, nên nó nằm trong $K(B)$. Điều này cho câu trả lời "không có không điểm". Bây giờ cho $K(B)$ nằm ở phần trong của $B$, và cho $r = (r_1, r_2)$ là các nửa bề rộng của $B$. Các nửa bề rộng của $K(B)$ nhỏ hơn $r$. Vậy với mỗi ma trận $A$ trong khoảng bao của $DF(B)$, các phần tử thỏa mãn $\sum_j |(I - YA)_{ij}| \, r_j < r_i$. Do đó $I - YA$ có chuẩn nhỏ hơn $1$ đối với chuẩn $\max_i |v_i|/r_i$. Vậy $YA$ khả nghịch, và $A$ cũng khả nghịch. Ánh xạ $T$ biến $B$ vào chính nó và là một ánh xạ co, nên nó có đúng một điểm bất động trong $B$. Vì $Y$ khả nghịch, đây là không điểm duy nhất của $F$ trong $B$, và $DF$ khả nghịch ở đó.

Hàm sau tính hộp $K(B)$.

```go file=examples/G9/transversality/curves.go region=krawczyk
// krawczyk encloses c - Y F(c) + (I - Y DF(b)) (b - c), where c is the centre
// of b and Y is an approximate inverse of the middle points of DF(b).
func (p Pair) krawczyk(b Box) (k Box, ok bool) {
    c := Box{Point(b[0].Mid()), Point(b[1].Mid())}
    f, _ := p.at(c)
    _, d := p.at(b)
    y, ok := inverse(d)
    if !ok {
        return b, false
    }
    for i := range k {
        k[i] = c[i]
        for j := range b {
            // e is the entry (i, j) of I - Y DF(b).
            e := Point(0)
            if i == j {
                e = Point(1)
            }
            for l := range f {
                e = e.Sub(Point(y[i][l]).Mul(d[l][j]))
            }
            k[i] = k[i].Sub(Point(y[i][j]).Mul(f[j]))
            k[i] = k[i].Add(e.Mul(b[j].Sub(c[j])))
        }
    }
    return k, true
}
```

Hai không điểm đã ghi là khác nhau nếu các hộp $K$ của chúng không có điểm chung. Chúng trùng nhau nếu hộp $K$ của không điểm này nằm trong hộp $B'$ của không điểm kia. Nếu cả hai điều trên đều không đúng, câu trả lời là "không quyết định được". Ở đây $s$ và $s + 1$ được coi là cùng một tham số, và $t$ và $t + 1$ cũng vậy.

## Phép đếm chứng minh điều gì

Nếu thuật toán kết thúc với một danh sách thì các đường cong hoành với nhau và danh sách này đầy đủ. Với $\mu > 0$, điều này đúng với mọi cặp đường cong có ánh xạ khác $F$ không quá $\mu$, ở mỗi thành phần và ở mỗi đạo hàm riêng cấp một. Tất cả các cặp này có cùng số giao điểm. Các khoảng bao chứa các giá trị ứng với mọi cặp có ánh xạ khác $F$ không quá $\mu$, nên cùng một lần chạy với cùng các hộp là một chứng minh cho từng cặp đó. Phần sau @cor:trnv-constant-count cho thấy có một cận nào đó thuộc loại này, còn ở đây $\mu$ là một số đã biết. Nếu hai đường cong tiếp xúc nhau, câu trả lời luôn là "không quyết định được".

::: example ex:trnv-ellipse (Đếm bằng tay và bằng chương trình)
Cho $P$ là đường tròn đơn vị và cho $Q$ là đường elip $(x/1.5)^2 + (y/0.7)^2 = 1$. *Bằng tay:* các phương trình là tuyến tính theo $x^2$ và $y^2$ và cho $x^2 = 459/704$ và $y^2 = 245/704$. Vậy có bốn giao điểm $(\pm 0.8075, \pm 0.5899)$. *Bằng chương trình:* phép thử tìm thấy bốn hộp được chứng nhận, và mỗi hộp chứa một trong các điểm này. Với $\mu = 2^{-7}$, nó vẫn chứng nhận bốn giao điểm.
:::

Phần kiểm thử của gói `examples/G9/transversality` cũng lấy 200 cặp đường cong ngẫu nhiên có các số hạng đến $k = 3$. Với mỗi cặp, số giao điểm được chứng nhận là số chẵn, đúng như Chương 3 sẽ chứng minh cho mọi cặp đường cong đóng hoành với nhau trong mặt phẳng. Một phép đẩy ngẫu nhiên nhỏ hơn $\mu$ giữ nguyên số này. Các lần chạy này chứng minh kết quả đếm cho những cặp mà chúng xét, nếu chương trình và số học của máy tính là đúng.

::: check chk:trnv-computing
1. Hai đường tròn bán kính $1$ tiếp xúc ngoài với nhau. Chương trình trả lời gì, và nó trả lời gì sau khi ta đẩy một đường tròn một khoảng $0.01$ dọc theo đường nối hai tâm?
2. Vì sao bước 3 của @alg:trnv-crossings dùng một hộp $B'$ lớn hơn $B$?
3. Thuật toán kết thúc với 6 giao điểm khi $\mu = 10^{-3}$. Bạn biết gì về một cặp đường cong có các giá trị và đạo hàm khác các giá trị và đạo hàm của $P$ và $Q$ không quá $10^{-4}$?
:::
