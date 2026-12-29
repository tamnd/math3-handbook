---
title: "Thuật toán của Karger và Stein"
source: content/D15-randomized-algorithms/01-min-cut-contraction/06-mcut-karger-stein.md
source_hash: "57b37ff3"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại @fig:mcut-survive. Các phép co đầu tiên thì an toàn: từ 10 đỉnh xuống 7 đỉnh, lát cắt nhỏ nhất sống sót với xác suất ít nhất là $7 \cdot 6/(10 \cdot 9) = 7/15$, còn năm thừa số sau đó cùng nhau chỉ cho $1/21$. Các lần chạy lặp lại của @alg:mcut-contract lặp lại phần an toàn cũng nhiều lần như phần rủi ro. Karger và Stein làm phần an toàn một lần và lặp lại phần rủi ro [@kargerstein1996]. Họ co các cạnh cho đến khi còn khoảng $n/\sqrt{2}$ đỉnh, lúc đó lát cắt vẫn sống sót với xác suất khoảng $1/2$. Sau đó họ rẽ nhánh thành hai bản sao độc lập của phần còn lại, và họ làm như vậy trong mỗi bản sao.

## Thuật toán

::: algorithm alg:mcut-karger-stein (Thuật toán Karger-Stein)
1. cho một đa đồ thị liên thông $G$ có $n \ge 2$ đỉnh
2. nếu $n \le 6$, trả về lát cắt của một lần chạy @alg:mcut-contract trên $G$
3. đặt $t = \lceil 1 + n/\sqrt{2} \, \rceil$
4. làm hai lần, với các số ngẫu nhiên mới:
5. | co các cạnh ngẫu nhiên như trong @alg:mcut-contract cho đến khi còn $t$ đỉnh, và gọi kết quả là $H$
6. | áp dụng thuật toán này cho $H$, và đổi lát cắt của $H$ thành lát cắt của $G$ giữa cùng các nhóm đó
7. trả về lát cắt nhỏ hơn trong hai lát cắt của $G$
:::

Đây là **thuật toán Karger-Stein**. Dòng 2 phải gồm cả $n = 6$, vì $\lceil 1 + 6/\sqrt{2} \, \rceil = \lceil 5.24 \rceil = 6$ và dòng 5 sẽ không làm gì. Với $n \ge 7$, ta có $n(1 - 1/\sqrt{2}) > 2$, nên $1 + n/\sqrt{2} < n - 1$ và $t \le n - 1$. Ngoài ra $t \ge \lceil 1 + 7/\sqrt{2} \, \rceil = 6$. Chương trình chỉ dùng các số nguyên để tính $t$: $t - 1$ là số nguyên $u$ nhỏ nhất thỏa mãn $2u^2 \ge n^2$.

```go file=examples/D15/mincut/mincut.go region=karger-stein
func KargerStein(g Graph, rnd *rand.Rand) []bool {
    if g.N <= 6 || len(g.Edges) == 0 {
        return Run(g, rnd)
    }
    t := KSSize(g.N)
    var best []bool
    for try := 0; try < 2; try++ { // two independent branches
        h, group := Contract(g, t, rnd)
        s := KargerStein(h, rnd) // a cut of h, as a set of groups
        side := make([]bool, g.N)
        for v := range side {
            side[v] = s[group[v]]
        }
        if best == nil || CutSize(g, side) < CutSize(g, best) {
            best = side
        }
    }
    return best
}
```

Mọi lần gọi ở cùng một độ sâu của phép đệ quy làm việc trên cùng một số đỉnh. Cho $n_0 = n$, cho $n_{d+1} = \lceil 1 + n_d/\sqrt{2} \, \rceil$ chừng nào $n_d \ge 7$, và gọi $D$ là chỉ số đầu tiên có $n_D \le 6$. Các lần gọi tạo thành một cây nhị phân đầy đủ có độ sâu $D$, với $2^d$ lần gọi trên $n_d$ đỉnh ở độ sâu $d$. @fig:mcut-recursion vẽ cây này với $n = 16$.

::: figure fig:mcut-recursion {fig=d15-mcut-recursion width=0.95}
Các lần gọi của thuật toán Karger-Stein với $n = 16$. Mỗi chấm là một lần gọi. Bên trái là số đỉnh ở mỗi độ sâu, từ 16 qua 13, 11, 9, 8 và 7 xuống 6. Bên phải là số lần gọi ở độ sâu đó, từ 1 đến 64. Mỗi lần gọi trong 64 lần gọi ở dưới cùng co đa đồ thị của nó xuống còn 2 đỉnh.
:::

## Thời gian và xác suất thành công

Để tính thời gian, ta cần một dãy phép co tốn $O(n^2)$ bước. Giữ đa đồ thị dưới dạng một bảng $n \times n$ gọi là $M$, gồm số các cạnh song song, cùng với các bậc và số cạnh $m$. Chọn một đỉnh $u$ với xác suất $\deg(u)/2m$, rồi chọn một đỉnh $v$ với xác suất $M[u][v]/\deg(u)$. Cặp $\{u, v\}$ xuất hiện với xác suất $M[u][v]/2m + M[v][u]/2m = M[u][v]/m$, đúng như dòng 3 của @alg:mcut-contract đòi hỏi. Mỗi lựa chọn đọc một hàng, và một lần gộp cộng một hàng và một cột vào một hàng và một cột khác, trong $O(n)$ bước. Vậy việc co từ $n$ đỉnh xuống $t$ đỉnh, với $t$ bất kỳ, mất $O(n^2)$ bước; @exr:mcut-matrix cho các chi tiết.

::: theorem thm:mcut-karger-stein (Karger và Stein) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $G$ là một đa đồ thị liên thông có $n \ge 2$ đỉnh.

1. @alg:mcut-karger-stein trả về một lát cắt nhỏ nhất của $G$ với xác suất ít nhất là $1/(\log_2 n + 19)$.
2. Nếu một lần gọi trên $n_d$ đỉnh thực hiện nhiều nhất $c \, n_d^2$ bước ngoài hai lần gọi đệ quy của nó, thì thuật toán mất $O(n^2 \log n)$ bước.
3. $\lceil (\log_2 n + 19) \ln n \rceil$ lần chạy độc lập, giữ lại lát cắt nhỏ nhất tìm được, cho một lát cắt nhỏ nhất của $G$ với xác suất ít nhất là $1 - 1/n$, trong $O(n^2 \log^3 n)$ bước.
:::

Chứng minh có bốn bước.

1. Một nhánh giữ được một lát cắt nhỏ nhất cố định qua dòng 5 với xác suất lớn hơn $1/2$.
2. Quy nạp theo chiều cao $h$ chỉ ra rằng một lần gọi ở chiều cao $h$ thành công với xác suất ít nhất là $q_h$, trong đó $q_0 = 1/15$ và $q_{h+1} = q_h - q_h^2/4$.
3. Với $y_h = 4/q_h$, mỗi bước cộng $1 + 1/(y_h - 1) \le 2$ vào $y_h$, nên $q_h \ge 2/(30 + h)$.
4. Độ sâu là $D < 2\log_2 n + 6.09$, và các kích thước $n_d$ cho thời gian.

::: proof
Trước hết là một nhánh. Cho $n \ge 7$ và cho $C$ là một lát cắt nhỏ nhất của $G$, với $k = |C|$. Chứng minh của @thm:mcut-karger, được dừng khi còn $t$ đỉnh, chỉ ra rằng $C$ sống sót qua dòng 5 với xác suất ít nhất là
$$ \prod_{i=t+1}^{n} \Bigl(1 - \frac{2}{i}\Bigr) = \prod_{i=t+1}^{n} \frac{i - 2}{i} = \frac{t(t - 1)}{n(n - 1)} , $$
vì mọi thừa số từ $t + 1$ đến $n - 2$ triệt tiêu. Ở đây $t - 1 \ge n/\sqrt{2}$, nên $t(t-1) > (t - 1)^2 \ge n^2/2 > n(n-1)/2$, và tích lớn hơn $1/2$. Nếu $C$ sống sót, thì $C$ là một lát cắt của $H$ có $k$ cạnh. Mỗi lát cắt của $H$ là một lát cắt của $G$ với cùng các cạnh, nên $\lambda(H) = k$, và mỗi lát cắt nhỏ nhất của $H$ là một lát cắt nhỏ nhất của $G$.

Xác suất thành công. Cho $q_0 = 1/15$ và $q_{h+1} = 1 - (1 - q_h/2)^2 = q_h - q_h^2/4$. Ta chỉ ra bằng quy nạp theo $h$ rằng một lần gọi ở chiều cao $h = D - d$ trong cây trả về một lát cắt nhỏ nhất với xác suất ít nhất là $q_h$, với mỗi đa đồ thị liên thông có $n_d$ đỉnh. Với $h = 0$ ta có $2 \le n_D \le 6$, và theo @thm:mcut-karger, dòng 2 thành công với xác suất ít nhất là $2/(6 \cdot 5) = 1/15$. Với $h \ge 1$, hãy xét một nhánh. Dòng 5 của nó giữ được một lát cắt nhỏ nhất cố định với xác suất ít nhất là $1/2$. Khi biết $H$, lần gọi của dòng 6 dùng các số ngẫu nhiên mới, và nó trả về một lát cắt nhỏ nhất của $H$ với xác suất ít nhất là $q_{h-1}$, theo giả thiết quy nạp. Vậy nhánh này trả về một lát cắt nhỏ nhất của $G$ với xác suất ít nhất là $q_{h-1}/2$. Hai nhánh độc lập, và dòng 7 giữ một lát cắt nhỏ nhất nếu một nhánh tìm được. Vậy lần gọi thất bại với xác suất nhiều nhất là $(1 - q_{h-1}/2)^2$, và nó thành công với xác suất ít nhất là $q_h$.

Tiếp theo ta chặn dưới $q_h$. Cho $y_h = 4/q_h$, nên $y_0 = 60$. Từ $q_{h+1} = q_h(1 - q_h/4) = q_h (1 - 1/y_h)$ ta được
$$ y_{h+1} = \frac{y_h}{1 - 1/y_h} = \frac{y_h^2}{y_h - 1} = y_h + 1 + \frac{1}{y_h - 1} . $$
Vậy các $y_h$ tăng, $y_h - 1 \ge 59$, và $y_{h+1} \le y_h + 2$. Do đó $y_h \le 60 + 2h$ và $q_h \ge 4/(60 + 2h) = 2/(30 + h)$.

Độ sâu. Cho $c_0 = 4 + 2\sqrt{2}$, để $c_0 (1 - 1/\sqrt{2}) = 2$. Từ $n_{d+1} \le 2 + n_d/\sqrt{2}$ ta được $n_{d+1} - c_0 \le (n_d - c_0)/\sqrt{2}$, và do đó $n_d - c_0 \le (n - c_0)/2^{d/2}$. Nếu $D \ge 1$, thì $n_{D-1} \ge 7$, và
$$ 3 - 2\sqrt{2} = 7 - c_0 \le n_{D-1} - c_0 < \frac{n}{2^{(D-1)/2}} . $$
Vậy $2^{(D-1)/2} < n/(3 - 2\sqrt{2}) = (1 + \sqrt{2})^2 n$, và
$$ D < 1 + 2\log_2 n + 4 \log_2 (1 + \sqrt{2}) < 2 \log_2 n + 6.09 , $$
vì $4\log_2(1 + \sqrt{2}) \approx 5.086$. Điều này cũng đúng với $D = 0$. Gốc có chiều cao $D$, nên nó thành công với xác suất ít nhất là
$$ q_D \ge \frac{2}{30 + D} > \frac{2}{36.09 + 2\log_2 n} > \frac{1}{\log_2 n + 19} . $$
Điều này chứng minh phần 1.

Thời gian. Theo $(a + b)^2 \le 2a^2 + 2b^2$ và $n_d \le c_0 + n/2^{d/2}$, ta có $n_d^2 \le 2c_0^2 + 2n^2/2^d$. $2^d$ lần gọi ở độ sâu $d$ thực hiện nhiều nhất $c \, 2^d n_d^2$ bước ngoài các lần gọi đệ quy của chúng, nên mọi lần gọi cùng nhau thực hiện nhiều nhất
$$
\begin{aligned} \sum_{d=0}^{D} c \, 2^d \Bigl(2c_0^2 + \frac{2n^2}{2^d}\Bigr) &= 2c \, c_0^2 \, (2^{D+1} - 1) + 2c \, n^2 (D + 1) \\ &< 4c \, c_0^2 \, 2^{6.09} n^2 + 2c \, n^2 (2\log_2 n + 7.09) , \end{aligned}
$$
theo cận của $D$. Đây là $O(n^2 \log n)$, tức là phần 2.

Phần 3. Một lần chạy thành công với xác suất $q \ge 1/(\log_2 n + 19)$, và sai số của nó là một phía. Theo @prop:mcut-amplify, $k = \lceil (\log_2 n + 19) \ln n \rceil$ lần chạy thất bại với xác suất nhiều nhất là $e^{-qk} \le e^{-\ln n} = 1/n$. Ở đây $k = O(\log^2 n)$, và mỗi lần chạy mất $O(n^2 \log n)$ bước.
:::

::: example ex:mcut-ks7 (Bảy đỉnh)
Với $n = 7$, thuật toán co hai lần, một cách độc lập, xuống $\lceil 1 + 7/\sqrt{2} \, \rceil = 6$ đỉnh, rồi mỗi bản sao thực hiện một lần chạy của @alg:mcut-contract theo dòng 2. Một lát cắt nhỏ nhất cố định sống sót qua việc co xuống 6 đỉnh với xác suất ít nhất là $\frac{6 \cdot 5}{7 \cdot 6} = \frac57$. Sau đó lần chạy trên 6 đỉnh trả về nó với xác suất ít nhất là $\frac{1}{15}$. Vậy mỗi nhánh trả về nó với xác suất ít nhất là $\frac57 \cdot \frac{1}{15} = \frac{1}{21}$. Hai nhánh độc lập cho ít nhất $1 - (20/21)^2 = 41/441 \approx 0.093$. Một lần chạy của @alg:mcut-contract trên 7 đỉnh có cận $1/21 \approx 0.048$, và hai nhánh gần như nhân đôi cận này, với khối lượng công việc khoảng gấp đôi.
:::

::: example ex:mcut-ks16 (Phép đệ quy với 16 đỉnh)
Với $n = 16$, các kích thước là $16, 13, 11, 9, 8, 7, 6$, nên $D = 6$, như trong @fig:mcut-recursion. Sáu lần co giữ được một lát cắt nhỏ nhất cố định với các xác suất $\frac{13 \cdot 12}{16 \cdot 15} = \frac{13}{20}$, rồi $\frac{55}{78}$, $\frac{36}{55}$, $\frac79$, $\frac34$ và $\frac57$, mỗi số đều lớn hơn $1/2$. Chương trình của chúng tôi áp dụng hệ thức truy hồi với các thừa số chính xác này và với $2/(6 \cdot 5) = 1/15$ ở dưới cùng, và được một xác suất thành công ít nhất là $0.3657$. Một lần chạy của @alg:mcut-contract có cận $1/120$, và cần 55 lần chạy để đạt $0.3657$ bằng cận đó. Hãy tính một bước cho mỗi ô của một bảng, và cho một lần co từ $n_d$ đỉnh tốn $n_d^2$ bước. Mỗi lần gọi ở trên mức dưới cùng thực hiện hai lần co, và mỗi lần gọi trong 64 lần gọi ở dưới cùng thực hiện một lần chạy trên 6 đỉnh. Vậy cây tốn $\sum_{d=0}^{5} 2^{d+1} n_d^2 + 2^6 \cdot 6^2 = 10940$ bước, so với $55 \cdot 16^2 = 14080$ cho 55 lần chạy.
:::

Lợi ích tăng theo $n$. Với $n = 100$, cây có độ sâu 12, và cùng phép tính đó cho một xác suất thành công ít nhất là $0.3088$. Với dạng chính xác $(1 - 0.3088)^k \le 1/100$, mười ba lần chạy đạt sai số nhiều nhất là $1/100$, so với 22794 lần chạy của @alg:mcut-contract trong @ex:mcut-hundred. Với $n = 10^6$, độ sâu là 39 và cận là $0.1035$, trong khi $1/(\log_2 n + 19)$ chỉ là $0.0257$. @exr:mcut-ks-recurrence chỉ ra rằng hệ thức truy hồi của chứng minh cho khoảng $2/\log_2 n$ với $n$ lớn, nên phần 1 yếu hơn hệ thức truy hồi một thừa số khoảng 2.

Phép đệ quy cũng cần ít bộ nhớ. Hãy chạy hai bản sao lần lượt, và chỉ giữ các bảng trên đường đi từ gốc tới lần gọi hiện tại. Như trong chứng minh, bảng ở độ sâu $d$ có $n_d^2 \le 2c_0^2 + 2n^2/2^d$ ô. Vậy đường đi này giữ nhiều nhất $2c_0^2 (D + 1) + 4n^2 = O(n^2)$ ô, bằng kích thước bảng của $G$ sai khác một thừa số hằng.

Thừa số $1/\sqrt{2}$ cân bằng hai bản sao với rủi ro của mỗi lần co. Giả sử thay vào đó mỗi lần gọi co xuống khoảng $n/2$ đỉnh. Khi đó một lát cắt nhỏ nhất cố định sống sót qua mỗi lần co với xác suất khoảng $1/4$, và hệ thức truy hồi của chứng minh trở thành
$$ p(n) \ge 1 - \Bigl(1 - \frac{p(n/2)}{4}\Bigr)^2 = \frac{p(n/2)}{2} - \frac{p(n/2)^2}{16} . $$
Cận sẽ giảm một nửa ở mỗi mức trong khoảng $\log_2 n$ mức và kết thúc ở cỡ $1/n$. Một lần chạy sẽ mất $O(n^2)$ bước, nhưng sai số $1/n$ sẽ cần cỡ $n \ln n$ lần chạy. Với $1/\sqrt{2}$, mỗi bản sao trong hai bản sao giữ được lát cắt với xác suất khoảng $1/2$, và $2 \cdot \frac12 = 1$. Chứng minh chỉ ra rằng khi đó cận chỉ giảm xuống cỡ $1/\log_2 n$.

::: check chk:mcut-karger-stein

1. Tính các kích thước $n_d$ và độ sâu $D$ với $n = 30$.
2. Tính $q_1$ từ $q_0 = 1/15$, dưới dạng phân số.
3. Vì sao một lát cắt nhỏ nhất của $H$ chỉ cho một lát cắt nhỏ nhất của $G$ khi một lát cắt nhỏ nhất của $G$ đã sống sót?
:::
