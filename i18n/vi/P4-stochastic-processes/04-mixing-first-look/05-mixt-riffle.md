---
title: Phép xáo bài kiểu riffle
source: content/P4-stochastic-processes/04-mixing-first-look/05-mixt-riffle.md
source_hash: "d1dccf6f"
translator: agent
reviewed_by: ""
---

Một lần xáo bài kiểu riffle cắt bộ bài thành hai xấp rồi để chúng rơi đan vào nhau. Ta cần một mô hình cho biết mỗi kết quả có khả năng xảy ra đến đâu. Mô hình đang được dùng do Edgar Gilbert và Claude Shannon đề xuất, và Jim Reeds đề xuất độc lập [@levin2017].

::: definition def:mixt-riffle (Xáo bài kiểu riffle)
Một lần **xáo bài kiểu riffle** $n$ lá gán cho mỗi vị trí của bộ bài mới một bit cân đối, một cách độc lập. Nếu có $M$ bit bằng $0$ thì $M$ lá trên cùng của bộ bài cũ là xấp thứ nhất. Chúng đi vào các vị trí có bit $0$, còn $n - M$ lá kia đi vào các vị trí có bit $1$. Bên trong mỗi xấp, thứ tự không thay đổi.
:::

::: lean def:mixt-riffle
:::

Vậy cỡ của xấp trên có phân phối nhị thức với các tham số $n$ và $\frac12$, và khi biết cỡ này, mọi cách đan xen hai xấp đều có khả năng như nhau (@fig:mixt-riffle). Mỗi danh sách trong $2^n$ danh sách bit có xác suất $2^{-n}$. Xích trên $n!$ thứ tự là tối giản, vì một lần xáo có thể đổi chỗ hai lá kề nhau bất kỳ và để yên các lá còn lại. Nó không tuần hoàn, vì dãy bit $0 \cdots 0 1 \cdots 1$ không thay đổi gì. Nó là một bước ngẫu nhiên trên nhóm các hoán vị, nên phân phối đều là dừng.

::: figure fig:mixt-riffle {fig=p4-mixt-riffle width=1.0}
Một lần xáo bài kiểu riffle 8 lá, với các bit $0, 1, 0, 0, 1, 1, 0, 1$. Các lá từ 1 đến 4 đi vào các vị trí có bit $0$, còn các lá từ 5 đến 8 đi vào các vị trí có bit $1$. Đọc từ dưới lên trên, hình vẽ là phép xáo ngược.
:::

## Phép xáo ngược

Nghịch đảo của một lần xáo kiểu riffle dễ theo dõi hơn. Gán cho mỗi lá bài trong bộ một bit cân đối, chuyển các lá có bit $0$ lên trên, và giữ thứ tự bên trong hai nhóm. Với cùng danh sách bit, việc này hoàn tác lần xáo kiểu riffle. Phép xáo ngược là một xích khác, nhưng nó trộn với cùng tốc độ.

::: lemma lem:mixt-inverse (Một phép xáo và nghịch đảo của nó) {lean="none: thư viện này chưa phát biểu phân phối của nghịch đảo của một tích các bước"}
Cho $g_1, g_2, \ldots$ là các hoán vị ngẫu nhiên độc lập có cùng phân phối. Khi đó với mỗi $t$, các tích $g_1 g_2 \cdots g_t$ và $g_1^{-1} g_2^{-1} \cdots g_t^{-1}$ có cùng khoảng cách biến phân toàn phần đến phân phối đều trên các hoán vị, và cùng khoảng cách tách.
:::

::: proof
Tích thứ hai là nghịch đảo của $h = g_t \cdots g_2 g_1$. Vì các $g_i$ độc lập và có cùng phân phối, $h$ có phân phối của $g_1 g_2 \cdots g_t$. Vậy tích thứ hai có phân phối của $(g_1 \cdots g_t)^{-1}$. Ánh xạ $g \mapsto g^{-1}$ là một song ánh của $n!$ hoán vị. Nó hoán vị các số hạng $|\mu(g) - \frac{1}{n!}|$ của khoảng cách biến phân toàn phần, và các tỉ số $n! \, \mu(g)$ của khoảng cách tách. Vậy không khoảng cách nào thay đổi.
:::

Một phép xáo áp dụng một hoán vị ngẫu nhiên của các vị trí lên bộ bài. Sau $t$ lần xáo, bộ bài là bộ bài ban đầu được di chuyển bởi một tích của $t$ hoán vị độc lập có cùng phân phối. Thứ tự nhân không ảnh hưởng đến phân phối. Từ một điểm xuất phát khác, các tích được nhân với một hoán vị cố định, và đây lại là một song ánh. Vậy $d(t)$ và $s(t)$ là các khoảng cách trong bổ đề, cho phép xáo kiểu riffle và cho phép xáo ngược của nó.

::: proposition prop:mixt-riffle-sst (Xáo kiểu riffle $n$ lá bài) {lean="none: chứng minh cần cận thời gian trộn đầy đủ theo một thời điểm đạt phân phối dừng mạnh, mà Lean chưa có"}
Viết các bit mà một lá bài nhận được trong các lần xáo ngược $1, \ldots, t$ thành một xâu độ dài $t$. Cho $\tau$ là thời điểm đầu tiên mà $n$ xâu đôi một khác nhau. Khi đó $\tau$ là một thời điểm đạt phân phối dừng mạnh cho phép xáo ngược. Với phép xáo kiểu riffle và phép xáo ngược của nó, và với $n \ge 2$,
$$ d(t) \le s(t) = \mathbb{P}(\tau > t) = 1 - \prod_{k = 1}^{n - 1} \Big( 1 - \frac{k}{2^t} \Big)^+ \le \binom n2 2^{-t} . $$
:::

::: proof
Hướng chứng minh: các lần xáo ngược sắp xếp các lá bài theo xâu của chúng, và các xâu ngẫu nhiên sắp xếp bộ bài một cách ngẫu nhiên.

*Bộ bài được sắp xếp.* Sau $t$ lần xáo ngược, các lá bài được sắp xếp theo xâu của chúng. Khi so sánh hai xâu, bit cuối được so sánh trước, rồi đến bit kế cuối, và cứ thế. Các lá có xâu bằng nhau nằm theo thứ tự ban đầu của chúng. Điều này suy ra bằng quy nạp: lần xáo thứ $t$ đặt các lá có bit cuối bằng $0$ lên trước, và giữ trong mỗi nhóm thứ tự mà các bit trước đó đã tạo ra.

*Một thời điểm đạt phân phối dừng mạnh.* Các xâu sau $t$ bước là $n$ phần tử độc lập có phân phối đều trên $\{0, 1\}^t$. Ta hoán đổi các xâu giữa các lá bài theo một hoán vị cố định. Việc này không thay đổi phân phối đồng thời của chúng. Nó cũng không thay đổi biến cố $\{\tau = t\}$, vì biến cố này chỉ hỏi các xâu có đôi một khác nhau tại $t$ hay không, và chưa khác nhau trước đó. Trên biến cố này, các xâu quyết định thứ tự của bộ bài, và việc hoán đổi chúng hoán đổi các lá bài theo cùng cách. Vậy trên $\{\tau = t\}$, mọi $n!$ thứ tự có cùng xác suất. Đây chính là @eq:mixt-sst, cho bộ lọc của các bit. Khi $t \to \infty$, theo cận dưới đây, xác suất để mọi xâu khác nhau tiến đến 1. Vậy $\tau$ hữu hạn hầu chắc chắn.

*Đuôi.* Khi biết $k$ xâu đầu đôi một khác nhau, xâu tiếp theo khác tất cả chúng với xác suất $1 - \frac{k}{2^t}$. Đây là bài toán ngày sinh của D1 với $2^t$ ngày (@prop:birthday). Tích là xác suất để các xâu đôi một khác nhau, và nó bằng $0$ nếu $2^t < n$. Có $\binom n2$ cặp lá bài, và mỗi cặp có hai xâu bằng nhau với xác suất $2^{-t}$, nên cận hợp cho bất đẳng thức cuối.

*Đẳng thức cho khoảng cách tách.* Theo @thm:mixt-sst-bound, $s(t) \le \mathbb{P}(\tau > t)$. Với chiều ngược lại, xét bộ bài có thứ tự đảo ngược. Các lá có xâu bằng nhau nằm theo thứ tự ban đầu, nên bộ bài đảo ngược cần $n$ xâu khác nhau. Theo @eq:mixt-after-tau, nó có xác suất $\mathbb{P}(\tau \le t) \frac{1}{n!}$. Vậy tỉ số của nó với phân phối đều đúng bằng $\mathbb{P}(\tau \le t)$, và $s(t) \ge \mathbb{P}(\tau > t)$. Hai xích có cùng các khoảng cách, theo @lem:mixt-inverse.
:::

Với $n = 52$ có $1326$ cặp. Cận $1326 \cdot 2^{-t}$ bằng $0.324$ khi $t = 12$ và bằng $0.162$ khi $t = 13$. Vậy 13 lần xáo đưa khoảng cách xuống dưới $\frac14$. Tích chính xác cho $0.278$ và $0.150$, và không làm thay đổi câu trả lời này. Tổng quát, cận không vượt quá $\varepsilon$ khi $t \ge 2 \log_2 n + \log_2 \frac{1}{2 \varepsilon}$.

Theo mệnh đề, 13 cũng là $t$ đầu tiên với $s(t) \le \frac14$. Vậy theo khoảng cách tách, bộ bài cần đủ cả 13 lần xáo: sau 10 lần, bộ bài đảo ngược vẫn chỉ có $0.27$ lần cơ hội công bằng của nó. Theo biến phân toàn phần, bảng của Mục 4.1 cho con số 8. Các thứ tự hiếm hoi có khả năng quá thấp sau 8 lần xáo gộp lại chỉ có trọng số nhỏ.

## Đếm các dãy đi lên

Vì sao bốn lần xáo đầu dường như không làm gì? Một dãy đi lên của một bộ bài là một dãy dài nhất các lá $a, a + 1, \ldots, b$ đứng theo thứ tự này từ trên xuống dưới, không nhất thiết kề nhau. Bộ bài $1, 5, 2, 3, 6, 7, 4, 8$ của @fig:mixt-riffle có hai dãy như vậy, $1, 2, 3, 4$ và $5, 6, 7, 8$. Mỗi thứ tự có một hoặc nhiều dãy đi lên, và chúng chia các lá bài thành các nhóm rời nhau.

Một lần xáo kiểu riffle làm số dãy đi lên tăng nhiều nhất gấp đôi, vì nó cắt mỗi dãy thành nhiều nhất hai phần. Vậy sau 4 lần xáo có nhiều nhất 16 dãy. Nhưng trong một bộ 52 lá có phân phối đều, hai số $c$ và $c + 1$ nằm sai thứ tự với xác suất $\frac12$, nên trung bình có $26.5$ dãy đi lên. Tỉ lệ các thứ tự có nhiều nhất 16 dãy là $4.67 \cdot 10^{-7}$. Do đó $d(4) > 0.999999$. Số dãy đi lên là một bản ghi đầy đủ về những gì các lần xáo đã làm:

::: proposition prop:mixt-bayer-diaconis (Bayer và Diaconis) {lean="none: công thức Bayer-Diaconis cần phép đếm các thứ tự theo số dãy đi lên, một chứng minh tổ hợp dài mà Lean chưa có"}
Sau $k$ lần xáo kiểu riffle $n$ lá bài, mỗi thứ tự có $r$ dãy đi lên có xác suất
$$ \frac{1}{2^{nk}} \binom{2^k + n - r}{n} . $$
Nếu $a(n, r)$ là số thứ tự của $n$ lá bài có $r$ dãy đi lên thì
$$ d(k) = \frac12 \sum_{r = 1}^{n} a(n, r) \, \Big| \frac{1}{2^{nk}} \binom{2^k + n - r}{n} - \frac{1}{n!} \Big| . $$ {#eq:mixt-bd-distance}
:::

Ta phát biểu kết quả này mà không chứng minh. Đó là định lý chính trong bài báo của Bayer và Diaconis [@bayerdiaconis1992]. Cuốn sách của Levin, Peres và Wilmer trình bày nó trong Bài tập 8.10 và Nhận xét 8.14 [@levin2017]. @exr:mixt-bayer-diaconis dẫn qua một chứng minh ngắn bằng phép xáo ngược. Với $n = 3$ và một lần xáo, công thức cho $\frac{4}{8}$ với thứ tự ban đầu và $\frac18$ với mỗi thứ tự trong bốn thứ tự có hai dãy đi lên. Thứ tự đảo ngược có xác suất $0$. Các xác suất này có tổng bằng 1, và $d(1) = \frac12 (\frac13 + 4 \cdot \frac1{24} + \frac16) = \frac13$.

Các số $a(n, r)$ tuân theo một hệ thức truy hồi ngắn. Lấy một bộ $n - 1$ lá bài và đặt một lá mới xuống dưới đáy, mang một số $c$ bất kỳ từ 1 đến $n$. Các lá cũ mang số từ $c$ trở lên được tăng thêm một. Với một số giá trị của $c$, việc này tạo thêm một dãy đi lên, còn với các giá trị khác, số dãy không đổi. Phép đếm trong @exr:mixt-eulerian cho
$$ a(n, r) = r \, a(n - 1, r) + (n - r + 1) \, a(n - 1, r - 1) . $$ {#eq:mixt-eulerian}

::: algorithm alg:mixt-riffle (Khoảng cách chính xác sau $k$ lần xáo kiểu riffle)
Tổng @eq:mixt-bd-distance chỉ có $n$ số hạng. Các số hạng của nó là tích của những số cực lớn và cực nhỏ, nên chương trình dùng phân số chính xác, và chỉ làm tròn kết quả cuối cùng.

```go file=examples/P4/mixing/mixing.go region=riffle
// Eulerian returns a[r], the number of orders of n cards with exactly r rising sequences, for r = 1, ..., n.
func Eulerian(n int) []*big.Int {
    a := []*big.Int{big.NewInt(0), big.NewInt(1)}
    for m := 2; m <= n; m++ {
        b := make([]*big.Int, m+1)
        b[0] = big.NewInt(0)
        for r := 1; r <= m; r++ {
            b[r] = new(big.Int).Mul(big.NewInt(int64(m-r+1)), a[r-1])
            if r < m {
                b[r].Add(b[r], new(big.Int).Mul(big.NewInt(int64(r)), a[r]))
            }
        }
        a = b
    }
    return a
}

// RiffleTV returns the exact total variation distance between n cards after k riffle shuffles and the uniform law.
// Each order with r rising sequences has the probability C(2^k + n - r, n) / 2^(nk).
func RiffleTV(n, k int) *big.Rat {
    uniform := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).MulRange(1, int64(n)))
    all := new(big.Int).Lsh(big.NewInt(1), uint(n*k))
    sum := new(big.Rat)
    for r, count := range Eulerian(n) {
        if r == 0 {
            continue
        }
        ways := new(big.Int)
        if top := int64(1)<<k + int64(n-r); top >= int64(n) {
            ways.Binomial(top, int64(n))
        }
        q := new(big.Rat).SetFrac(ways, all)
        q.Sub(q, uniform).Abs(q)
        sum.Add(sum, q.Mul(q, new(big.Rat).SetInt(count)))
    }
    return sum.Mul(sum, big.NewRat(1, 2))
}
```
:::

::: lean alg:mixt-riffle
:::

Với $n = 52$, hàm này cho bảng của Mục 4.1. Phép thử của nó so sánh hàm với các ma trận đầy đủ của các phép xáo 4 lá và 5 lá, cho cả phép xáo xuôi và phép xáo ngược. Phần tóm tắt của bài báo nói rằng $\frac32 \log_2 n + \theta$ lần xáo là cần và đủ để trộn đều $n$ lá bài [@bayerdiaconis1992]. Với $n = 52$, số hạng đầu bằng $8.55$. Vậy với $n$ lớn, khoảng cách ở gần 1 trước thời điểm này và giảm xuống gần 0 trong một cửa sổ có độ rộng bị chặn quanh nó. Một cú sụt đột ngột như vậy có lý thuyết riêng, và P14 sẽ tiếp tục với nó.

::: check chk:mixt-riffle
1. Theo cận dùng các cặp, bao nhiêu lần xáo kiểu riffle bảo đảm $s(t) \le 0.01$ cho 52 lá bài?
2. Bộ bài $3, 1, 4, 2, 5$ có bao nhiêu dãy đi lên?
3. Vì sao một bộ 52 lá phải được xáo ít nhất 6 lần trước khi mọi thứ tự đều có thể xảy ra?
:::
