---
title: "Các thuật toán tổng quát"
source: content/C9-cryptography/06-discrete-logarithms/06-dlgc-generic.md
source_hash: "d3cb0381"
translator: agent
reviewed_by: ""
---

Có thể tìm $x$ từ $g^x$ nhanh đến mức nào? Mục này xét các phương pháp chỉ dùng phép toán nhóm, và vì vậy dùng được trong mọi nhóm. Ba trong số các phương pháp này cần khoảng $\sqrt{q}$ phép toán trong một nhóm cấp $q$. Sau đó định lý của Shoup chỉ ra rằng không phương pháp nào thuộc loại này làm tốt hơn nhiều. Mục tiếp theo trình bày một phương pháp không thuộc loại này.

## Ba phương pháp căn bậc hai

Phương pháp bước nhỏ bước lớn của T1 (@alg:ord-bsgs) lưu các bước nhỏ $g^j$ với $0 \le j < m$, trong đó $m = \lceil \sqrt{q} \rceil$, rồi tính các bước lớn $h g^{-im}$ cho đến khi một bước lớn nằm trong bảng. Phương pháp dùng nhiều nhất là $2m$ phép toán và một bảng gồm $m$ phần tử. Với $q$ gần $2^{256}$, bảng phải chứa khoảng $2^{128}$ phần tử, và không máy nào lưu được ngần ấy phần tử.

Phương pháp rho của T4 gần như không cần bộ nhớ. Phương pháp này đi qua các phần tử có dạng $g^{a_i} h^{b_i}$, trong đó mỗi bước chỉ phụ thuộc vào phần tử hiện tại, cho đến khi một phần tử lặp lại. Một lần lặp lại $g^{a_i} h^{b_i} = g^{a_j} h^{b_j}$ cho $(a_i - a_j) \equiv x (b_j - b_i) \pmod q$, và đồng dư thức này cho $x$ khi $b_i \ne b_j$. Nếu đường đi hành xử như một ánh xạ ngẫu nhiên, thì số phần tử phân biệt trước lần lặp lại đầu tiên có trung bình $\sqrt{\pi q/2} + O(1)$, theo @thm:eccr-rho-bound. Với nhóm mẫu, giá trị này là $\sqrt{\pi \cdot 1019/2} \approx 40.0$. Đường đi không phải là một ánh xạ ngẫu nhiên, nên ta đo đường đi trực tiếp. @fig:dlgc-generic cho thấy trung bình trên 300 đường đi với mười cấp nguyên tố từ $2^{11}$ đến $2^{20}$. Mỗi đường đi nhân với một trong 32 phần tử cố định $g^a h^b$, và một giá trị băm của phần tử hiện tại chọn phần tử để nhân. Cả mười giá trị trung bình đều nằm trong khoảng 5 phần trăm quanh $\sqrt{\pi q/2}$.

```go file=examples/C9/dlog/dlog.go region=rho
// RhoLength runs a walk with 32 multipliers g^a h^b from a random start
// g^a0 h^b0 in the subgroup of order q modulo p, and returns the number of
// distinct elements before the first repeat: the length of the tail and the
// cycle of the rho.
func RhoLength(p, q, g, h int64, rnd *rand.Rand) int {
    var mult [32]int64
    for i := range mult {
        mult[i] = powMod(g, rnd.Int63n(q), p) * powMod(h, rnd.Int63n(q), p) % p
    }
    y := powMod(g, rnd.Int63n(q), p) * powMod(h, rnd.Int63n(q), p) % p
    seen := make(map[int64]bool)
    for !seen[y] {
        seen[y] = true
        y = y * mult[(uint64(y)*0x9E3779B1&0xFFFFFFFF)>>27] % p
    }
    return len(seen)
}
```

::: figure fig:dlgc-generic {fig=c9-dlgc-generic width=0.8}
Số phần tử phân biệt đo được trước lần lặp lại đầu tiên của một đường đi rho, lấy trung bình trên 300 đường đi. Mười số nguyên tố $q$ là các số nhỏ nhất lớn hơn $2^{11}, \ldots, 2^{20}$ sao cho $2q + 1$ cũng là số nguyên tố. Các thang đo là thang lôgarit. Đường liền là $\sqrt{\pi q/2}$, giá trị trung bình với một ánh xạ ngẫu nhiên. Đường nét đứt là $\sqrt{q}$: theo @thm:dlgc-generic-bound, một thuật toán tổng quát với ít phép toán hơn thành công với xác suất không vượt quá khoảng $\frac12$.
:::

Đôi khi ta biết lôgarit nằm trong một khoảng ngắn $[\ell, u]$ có độ rộng $w = u - \ell$, chẳng hạn khi lôgarit chỉ có ít bit. Khi đó phương pháp rho không được lợi gì, vì phương pháp này không biết tìm ở đâu. **Phương pháp chuột túi** của Pollard [@pollard1978] dùng khoảng $2\sqrt{w}$ phép toán và ít bộ nhớ. Phương pháp này thả hai con chuột túi đi dọc theo nhóm. Mỗi bước nhảy chỉ phụ thuộc vào chỗ con chuột túi đang đứng, nên hai con chuột túi đáp xuống cùng một chỗ sẽ đi theo cùng một đường từ đó trở đi. Một con chuột túi thuần xuất phát ở chỗ đã biết $g^u$, nhảy một lúc, và đặt một cái bẫy ở chỗ dừng lại. Một con chuột túi hoang xuất phát ở chỗ chưa biết $h = g^x$ và nhảy theo cùng cách. Nếu con chuột túi hoang đáp xuống một chỗ bất kỳ trên đường đi của con chuột túi thuần, thì con chuột túi hoang đi theo đường đó vào bẫy, và hai quãng đường cho $x$.

::: algorithm alg:dlgc-kangaroo (Phương pháp chuột túi)
1. đầu vào: phần tử $g$ có cấp $q$, một phần tử $h = g^x$ với $\ell \le x \le u$, số lượng $k$ của các cỡ bước nhảy, số lượng $N$ của các bước nhảy thuần
2. đặt $s_j = 2^j$ với $0 \le j < k$, và với một phần tử $y$, gọi $j(y)$ là số dư của $y$ modulo $k$
3. đặt $y := g^u$ và $d := 0$; lặp lại $N$ lần: $d := d + s_{j(y)}$ và $y := y\, g^{s_{j(y)}}$
4. đặt $\mathit{trap} := y$
5. đặt $z := h$ và $D := 0$
6. trong khi $D \le u - \ell + d$:
7. $\quad$ nếu $z = \mathit{trap}$: trả về $(u + d - D) \bmod q$
8. $\quad$ đặt $D := D + s_{j(z)}$ và $z := z\, g^{s_{j(z)}}$
9. trả về thất bại, và thử lại với các cỡ bước nhảy khác
:::

Nếu thuật toán trả về một giá trị, thì giá trị đó đúng: khi đó $g^{x + D} = z = \mathit{trap} = g^{u + d}$, nên $x \equiv u + d - D \pmod q$. Khi $D > u - \ell + d$, con chuột túi hoang đứng ở $x + D > u + d$, đã vượt qua bẫy, và không thể đáp xuống bẫy nữa. Vì sao con chuột túi hoang lại gặp đường đi thuần? Với bước nhảy trung bình có cỡ $\mu$, con chuột túi thuần đáp xuống khoảng một chỗ trong mỗi $\mu$ chỗ. Khi con chuột túi hoang đã tới đoạn có đường đi thuần, mỗi bước nhảy của con chuột túi hoang đáp xuống một chỗ thuần với xác suất khoảng $1/\mu$. Với $x$ phân phối đều, con chuột túi hoang xuất phát ở phía sau con chuột túi thuần khoảng $w/2$. Vậy con chuột túi hoang cần khoảng $w/(2\mu)$ bước nhảy để tới đường đi thuần và khoảng $\mu$ bước nhảy nữa để đáp xuống đường đó, trong khi con chuột túi thuần nhảy khoảng $\mu$ bước. Tổng $w/(2\mu) + 2\mu$ nhỏ nhất tại $\mu = \sqrt{w}/2$, và khi đó tổng bằng $2\sqrt{w}$. Đây là một phép đếm theo lập luận kinh nghiệm, không phải một định lý, nên ta lại đo.

::: example ex:dlgc-kangaroo (Một lượt chạy của các con chuột túi)
Trong nhóm mẫu, ta tìm $x$ với $4^x = 572$, và ta chỉ dùng $0 \le x \le 1018$. Lấy $k = 7$, vậy các bước nhảy là $1, 2, 4, \ldots, 64$ với trung bình $127/7 \approx 18.1$, gần $\sqrt{1018}/2 \approx 16$, và lấy $N = 48$. Con chuột túi thuần xuất phát ở $4^{1018}$. Sau 48 bước nhảy, con chuột túi thuần đã đi quãng đường $d = 1008$ và đứng ở $4^{2026} = 837$, tức là cái bẫy. Con chuột túi hoang xuất phát ở $572$. Bước nhảy thứ mười một đưa con chuột túi hoang tới $4^{123 + 108} = 4^{231}$, và $231 \equiv 1250 \pmod{1019}$ là chỗ thứ năm của con chuột túi thuần. Từ đó con chuột túi hoang đi theo đường đi thuần, và tới bẫy sau tổng cộng 54 bước nhảy, ở quãng đường $D = 884$. Vậy
$$ x = (1018 + 1008 - 884) \bmod 1019 = 1142 \bmod 1019 = 123 , $$
sau $48 + 54 = 102$ bước nhảy. @fig:dlgc-kangaroos cho thấy cả hai đường đi. Trên toàn bộ 1019 phần tử đích, cùng các tham số này tìm được mọi lôgarit, với trung bình $89.3$ bước nhảy, tức là $2.80\sqrt{q}$, và nhiều nhất là 123 bước nhảy.
:::

::: figure fig:dlgc-kangaroos {fig=c9-dlgc-kangaroos width=0.7}
Các con chuột túi của @ex:dlgc-kangaroo. Các chỗ là các số mũ modulo 1019, theo chiều kim đồng hồ từ 0 ở đỉnh, và một dấu chấm đánh dấu mỗi chỗ đáp. Con chuột túi thuần (vòng tròn ngoài) xuất phát ở $4^{1018}$ và đi gần trọn một vòng tới bẫy $837 = 4^{2026}$. Con chuột túi hoang (vòng tròn trong) xuất phát ở $h = 572 = 4^{123}$. Tại 231, con chuột túi hoang đáp xuống một chỗ thuần, và từ đó nhảy cùng các bước nhảy tới bẫy.
:::

```go file=examples/C9/dlog/dlog.go region=kangaroo
// Kangaroo looks for x in [lo, hi] with g^x = h modulo p, where g has order
// q. The jumps are 1, 2, 4, ..., 2^(k-1), and an element y jumps by the entry
// y mod k. The tame kangaroo starts at g^hi and makes n jumps; its last place
// is the trap. The wild kangaroo starts at h and jumps until it lands on the
// trap or has gone past it. The result is x mod q, whether it was found, and
// the number of jumps of both kangaroos.
func Kangaroo(p, q, g, h, lo, hi int64, k, n int) (x int64, ok bool, jumps int) {
    step := make([]int64, k)
    mult := make([]int64, k)
    for j := range step {
        step[j] = int64(1) << j
        mult[j] = powMod(g, step[j], p)
    }
    y, d := powMod(g, hi, p), int64(0)
    for i := 0; i < n; i++ {
        j := y % int64(k)
        y, d = y*mult[j]%p, d+step[j]
    }
    trap, dtrap := y, d
    w, dw := h, int64(0)
    jumps = n
    for dw <= hi-lo+dtrap {
        if w == trap {
            return ((hi+dtrap-dw)%q + q) % q, true, jumps
        }
        j := w % int64(k)
        w, dw = w*mult[j]%p, dw+step[j]
        jumps++
    }
    return 0, false, jumps
}

func powMod(b, e, m int64) int64 {
    r := int64(1)
    b %= m
    for ; e > 0; e >>= 1 {
        if e&1 == 1 {
            r = r * b % m
        }
        b = b * b % m
    }
    return r
}
```

## Cận dưới của Shoup

Ba phương pháp ở trên chỉ dùng các phần tử qua phép toán nhóm và các phép kiểm tra bằng nhau. Bây giờ ta làm cho điều này chính xác và chứng minh rằng mọi phương pháp như vậy cần $\sqrt{q}$ phép toán. Mô hình này là của Shoup [@shoup1997].

Cho $S$ là một tập các xâu bit có ít nhất là $q$ phần tử. Một phép gán mã là một đơn ánh $\sigma : \mathbb{Z}/q\mathbb{Z} \to S$, và $\sigma(i)$ là mã của phần tử $g^i$. Một **thuật toán tổng quát** nhận hai xâu $\sigma(1)$ và $\sigma(x)$, là mã của $g$ và $h$. Thuật toán được phép gọi một máy tiên tri: với hai xâu $\sigma(i)$ và $\sigma(j)$ mà thuật toán đã nhận và một dấu, máy tiên tri trả về $\sigma(i + j)$ hoặc $\sigma(i - j)$. Mỗi lần gọi được tính là một phép toán nhóm. Thuật toán được phép so sánh các xâu mình đang giữ, và được phép tính toán với các xâu đó theo ý muốn, nhưng không biết thêm điều gì khác về nhóm. Trong trò chơi lôgarit rời rạc tổng quát, $\sigma$ phân phối đều trong số mọi đơn ánh, $x$ phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$, và thuật toán thắng nếu trả về $x$. Đây là **mô hình nhóm tổng quát**. Các phương pháp bước nhỏ bước lớn, rho và chuột túi là các thuật toán tổng quát: các phương pháp này chỉ nhân các phần tử và so sánh các phần tử, và một giá trị băm của một phần tử là một hàm của xâu của phần tử đó.

::: theorem thm:dlgc-generic-bound (Cận của Shoup)
Cho $q$ là một số nguyên tố. Một thuật toán tổng quát gọi máy tiên tri nhiều nhất là $m$ lần tìm được lôgarit rời rạc trong mô hình nhóm tổng quát với xác suất không vượt quá
$$ \frac{(m + 2)^2/2 + 1}{q} . $$ {#eq:dlgc-generic-bound}
Vậy một thuật toán tổng quát thành công với xác suất ít nhất là $\frac12$ phải gọi máy tiên tri ít nhất là $\sqrt{q - 2} - 2$ lần.
:::

Kế hoạch của chứng minh có ba bước.

1. Mỗi xâu mà thuật toán giữ ứng với một đa thức $a + bX$ theo một biến chưa biết $X$, lấy giá trị tại $X = x$. Trong một trò chơi thứ hai, máy tiên tri trả lời theo các đa thức này và không bao giờ dùng $x$, và chỉ rút $x$ ở cuối.
2. Hai trò chơi chỉ khác nhau khi hai đa thức khác nhau có cùng giá trị tại $x$. Hiệu của chúng là một đa thức khác không, có bậc không vượt quá 1. Hiệu này có nhiều nhất là một nghiệm, nên mỗi cặp tốn không quá $1/q$.
3. Trong trò chơi thứ hai, câu trả lời độc lập với $x$, nên câu trả lời đúng với xác suất $1/q$.

::: proof
Bước 1. Trong trò chơi $\mathsf{G}_0$, máy tiên tri giữ một danh sách các cặp $(F_k, s_k)$, trong đó $F_k = a_k + b_k X$ là một đa thức trên $\mathbb{Z}/q\mathbb{Z}$ và $s_k$ là một xâu. Danh sách bắt đầu với $(1, s_1)$ và $(X, s_2)$, trong đó $s_1$ phân phối đều trên $S$. Nếu $x = 1$ thì $s_2 = s_1$, và trong trường hợp còn lại, $s_2$ phân phối đều trong số các xâu khác của $S$. Với một lần gọi có $s_i$, $s_j$ và một dấu, máy tiên tri lập $F = F_i \pm F_j$. Nếu $F(x) = F_k(x)$ với một $k$ nào đó trong danh sách, máy tiên tri trả về $s_k$. Trong trường hợp còn lại, máy tiên tri trả về một xâu rút theo phân phối đều trong số các xâu của $S$ chưa được dùng. Trong cả hai trường hợp, máy tiên tri thêm $(F, \cdot)$ vào danh sách, cùng với xâu đã trả về. Đây là trò chơi tổng quát: rút $\sigma$ từng giá trị một, khi cần đến, cho cùng phân phối như rút đơn ánh phân phối đều trước, và $F(x)$ là số mũ của câu trả lời.

Trò chơi $\mathsf{G}_1$ giống hệt, trừ một điểm: phép kiểm tra là $F = F_k$ như các đa thức, thay cho $F(x) = F_k(x)$. Trò chơi này không bao giờ nhìn vào $x$, và rút $x$ sau khi thuật toán đã trả về câu trả lời. Chạy cả hai trò chơi với cùng $x$, cùng các lựa chọn ngẫu nhiên của thuật toán và cùng các xâu mới. Gọi $E$ là biến cố trong $\mathsf{G}_1$ có hai đa thức khác nhau $F_j \ne F_k$ trong danh sách cuối cùng với $F_j(x) = F_k(x)$. Nếu $E$ không xảy ra, thì với mọi cặp trong danh sách, phép kiểm tra của $\mathsf{G}_0$ và phép kiểm tra của $\mathsf{G}_1$ cho cùng một kết quả. Vậy hai trò chơi cho cùng các xâu, cùng danh sách và cùng câu trả lời. Theo bổ đề về hiệu (@lem:secd-difference), hiệu của các xác suất thắng trong hai trò chơi không vượt quá $\Pr[E]$.

Bước 2. Danh sách có nhiều nhất là $m + 2$ mục, nên có nhiều nhất là $\binom{m+2}{2} = (m + 2)(m + 1)/2$ cặp. Trong $\mathsf{G}_1$, danh sách không phụ thuộc vào $x$, và $x$ phân phối đều và được rút sau cùng. Cố định một cặp với $F_j \ne F_k$. Khi đó $F_j - F_k = a + bX$ không phải là đa thức không. Nếu $b = 0$, thì $a \ne 0$ và không có nghiệm. Nếu $b \ne 0$, nghiệm duy nhất là $-a/b$, vì $q$ là số nguyên tố và $b$ khả nghịch. Vậy $\Pr[F_j(x) = F_k(x)] \le 1/q$, và cận hợp cho $\Pr[E] \le (m + 2)(m + 1)/(2q)$.

Bước 3. Trong $\mathsf{G}_1$, câu trả lời của thuật toán đã cố định trước khi $x$ được rút, nên câu trả lời bằng $x$ với xác suất $1/q$. Do đó xác suất thắng trong $\mathsf{G}_0$ không vượt quá
$$ \frac{1}{q} + \frac{(m + 2)(m + 1)}{2q} \le \frac{(m + 2)^2/2 + 1}{q} . $$
Với khẳng định cuối, một cận ít nhất là $\frac12$ có nghĩa là $(m + 2)^2 \ge q - 2$.
:::

Với $q = 1019$, cận bằng $0.503$ tại $m = 30$ và bằng $0.9946$ tại $m = 43$, nên không thuật toán tổng quát nào với 43 phép toán chắc chắn thắng. Phương pháp rho cần trung bình khoảng 40 bước, và con số này gần với cận. Với $q$ gần $2^{256}$, một thuật toán tổng quát cần khoảng $2^{128}$ phép toán để có cơ hội đáng kể. Đây là lý do người ta dùng các nhóm 256 bit cho mức an toàn 128 bit. Một cận cùng dạng đúng với bài toán tính toán (@exr:dlgc-generic-cdh).

Định lý không nói gì về các thuật toán nhìn vào các xâu. Trong $(\mathbb{Z}/p\mathbb{Z})^\times$, một phần tử là một số, và một số có thể phân tích ra thừa số. Đó là phương pháp của mục tiếp theo. Trên các đường cong trên trường nguyên tố mà Chương 7 khuyến nghị, tính đến năm 2026 chưa ai biết phương pháp nào như vậy, và các thuật toán tốt nhất đã biết là các thuật toán tổng quát. Đây là một nhận định về những gì đã biết tại một thời điểm, không phải một định lý.

::: check chk:dlgc-generic
Công thức @eq:dlgc-generic-bound cho giá trị nào với $q = 1019$ và $m = 20$ phép toán? Giá trị $\sqrt{\pi q/2}$ lớn bao nhiêu với $q = 1048889$, cấp lớn nhất trong @fig:dlgc-generic?
:::
