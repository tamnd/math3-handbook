---
title: Phương pháp phân tích thừa số của Lenstra
source: content/T4-elliptic-curves/07-cryptography/04-eccr-ecm.md
source_hash: "6a8129a8"
translator: agent
reviewed_by: ""
---

[[pollard-p-minus-one|Phương pháp $p - 1$ của Pollard]] tìm một ước nguyên tố $p$ của $n$ khi $p - 1$ trơn. Nó tính $a^L$ modulo $n$ với $L = \operatorname{lcm}(1, 2, \dots, B)$, và theo @prop:prt-pollard-p-1, $p$ chia hết $\gcd(a^L - 1, n)$. Phương pháp này làm việc trong nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ mà không cần biết $p$, và cấp $p - 1$ của nhóm là cố định. Khi $p - 1$ có một ước nguyên tố lớn, không có cách nào cứu vãn.

Lenstra thay $(\mathbb{Z}/p\mathbb{Z})^\times$ bằng $E(\mathbb{F}_p)$ [@lenstra1987]. Theo chặn Hasse (@thm:ecff-hasse), $\#E(\mathbb{F}_p)$ nằm giữa $p + 1 - 2\sqrt{p}$ và $p + 1 + 2\sqrt{p}$, và nó thay đổi theo đường cong. Nếu một đường cong thất bại, đường cong tiếp theo có một cấp khác, và một cơ hội khác để cấp đó trơn.

## Số học modulo $n$

Ta tính bằng các công thức của @prop:glaw-formulas modulo $n$, cho đường cong $y^2 = x^3 + ax + b$ với $\gcd(n, 6) = 1$. Một điểm modulo $n$ là $O$ hoặc một cặp $(x, y)$ các thặng dư với $y^2 \equiv x^3 + ax + b$. Để cộng $P_1 = (x_1, y_1)$ và $P_2 = (x_2, y_2)$:

- nếu $x_1 \not\equiv x_2$, dùng dây cung, với mẫu số $d = x_2 - x_1$;
- nếu $x_1 \equiv x_2$ và $y_1 + y_2 \equiv 0$, tổng bằng $O$;
- trong trường hợp còn lại, dùng tiếp tuyến tại $P_1$, với mẫu số $d = y_1 + y_2$.

Mỗi bước cần nghịch đảo của $d$ modulo $n$, và nghịch đảo này tồn tại khi và chỉ khi $\gcd(d, n) = 1$. Nếu $\gcd(d, n) > 1$, phép tính dừng lại, và ta đã tìm được một ước của $n$.

Cho $p$ là một ước nguyên tố của $n$ với $p \nmid 4a^3 + 27b^2$. Khi đó đường cong modulo $p$ là một đường cong eliptic trên $\mathbb{F}_p$. Khi mọi nghịch đảo đều tồn tại, phép tính rút gọn modulo $p$ thành luật nhóm của $E(\mathbb{F}_p)$. Trong trường hợp thứ nhất $p \nmid d$, nên $x_1 \not\equiv x_2 \pmod p$. Trong trường hợp thứ ba $(y_1 - y_2)(y_1 + y_2) \equiv x_1^3 - x_2^3 + a(x_1 - x_2) \equiv 0$ và $y_1 + y_2$ khả nghịch, nên $y_1 \equiv y_2$ và $P_1 = P_2$. Ngoài ra, một điểm afin modulo $n$ rút gọn thành một điểm afin, không bao giờ thành $O$.

## Phương pháp

**Phương pháp đường cong eliptic** của Lenstra chạy trên hết đường cong này đến đường cong khác. Trên mỗi đường cong, nó tính $Q = B!P$ từng bước: $Q \leftarrow kQ$ với $k = 2, 3, \dots, B$.

::: algorithm alg:eccr-ecm (Phương pháp đường cong eliptic của Lenstra)
Đầu vào: một số nguyên $n$ với $\gcd(n, 6) = 1$ không phải là lũy thừa của một số nguyên tố, một chặn $B$, và một số lượng $C$ đường cong.

1. Lặp lại $C$ lần:
2. Chọn ngẫu nhiên các thặng dư $a$, $x_0$, $y_0$ modulo $n$, và đặt $b = y_0^2 - x_0^3 - ax_0$ và $P = (x_0, y_0)$.
3. Đặt $g = \gcd(4a^3 + 27b^2, n)$. Nếu $1 < g < n$, trả về $g$. Nếu $g = n$, quay lại bước 2.
4. Đặt $Q \leftarrow P$. Với $k = 2, 3, \dots, B$, đặt $Q \leftarrow kQ$ bằng @alg:eccr-double-add với số học modulo $n$. Nếu phép nghịch đảo thất bại với một mẫu số $d$, đặt $g = \gcd(d, n)$; trả về $g$ nếu $g < n$, và chuyển sang đường cong tiếp theo nếu $g = n$. Nếu $Q = O$, chuyển sang đường cong tiếp theo.
5. Trả về thất bại.
:::

Cách chọn $b$ đặt $P$ lên đường cong mà không cần căn bậc hai modulo $n$. Định lý tiếp theo cho một điều kiện mà dưới đó bước 4 phải dừng trên một đường cong.

::: theorem thm:eccr-ecm-works (Vì sao ước xuất hiện)
Cho $n$, $a$, $b$ và $P$ như trong @alg:eccr-ecm, và cho $p$ là một ước nguyên tố của $n$ với $p \nmid 4a^3 + 27b^2$. Giả sử cấp của $P$ modulo $p$, trong $E(\mathbb{F}_p)$, chia hết $B!$. Khi đó bước 4 dừng với một phép nghịch đảo thất bại tại một mẫu số $d$ có $\gcd(d, n) > 1$, hoặc nó đi tới $Q = O$ modulo $n$.
:::

Chứng minh là @exr:eccr-ecm-proof. Ý tưởng: chừng nào mọi nghịch đảo còn tồn tại, $Q$ rút gọn modulo $p$ thành $k!P$ trong $E(\mathbb{F}_p)$. Tại $k = B$ điểm này là $O$, mà một điểm afin modulo $n$ không bao giờ rút gọn thành $O$.

Gcd là một ước thực sự, trừ khi cùng một sự kiện xảy ra modulo mọi ước nguyên tố của $n$ tại cùng một bước, điều này hiếm gặp. Khi đó đường cong tiếp theo thử lại.

## Ví dụ với 455 839

Lấy $n = 455839$, đường cong $y^2 = x^3 + 5x - 5$ và $P = (1, 1)$. Các bội đầu tiên, tất cả đều tính modulo $n$, là
$$ 2!P = (14, 455786) , \quad 3!P = (179685, 427131) , \quad 4!P = (67658, 34840) , $$
$$ 5!P = (129563, 249834) , \quad 6!P = (422839, 402728) , \quad 7!P = (70028, 403526) . $$
Đến đây mọi nghịch đảo đều tồn tại. Với $8!P = 8 \cdot 7!P$, phương pháp nhân đôi và cộng nhân đôi ba lần, vì $8 = 1000_2$. Mẫu số tại mỗi điểm là $2y$:

1. tại $7!P$, $d = 351213$, với $\gcd(d, n) = 1$, cho $(141564, 410014)$;
2. tại điểm đó, $d = 364189$, với $\gcd(d, n) = 1$, cho $(42672, 157537)$;
3. tại điểm đó, $d = 315074$, và $\gcd(315074, 455839) = 599$.

Vậy $n = 599 \cdot 761$ (@fig:eccr-ecm).

::: figure fig:eccr-ecm {fig=t4-eccr-ecm width=0.95}
Phương pháp của Lenstra trên $455839$ với $y^2 = x^3 + 5x - 5$ và $P = (1, 1)$. Các ô cho $2!P$ đến $7!P$ modulo $n$. Bước tới $8!P$ nhân đôi ba lần; lần nhân đôi thứ ba cần nghịch đảo của $315074 = 2 \cdot 157537$, và $\gcd(315074, 455839) = 599$.
:::

Vì sao là 599 và vì sao tại $k = 8$? Đếm điểm cho $\#E(\mathbb{F}_{599}) = 640$, và $P$ có cấp $640 = 2^7 \cdot 5$ modulo 599. Vì $7! = 2^4 \cdot 3^2 \cdot 5 \cdot 7$, điểm $7!P$ có cấp $640/80 = 8$ modulo 599. Hai lần nhân đôi cho một điểm cấp 2, và quả thật $157537 = 599 \cdot 263$, nên $y \equiv 0 \pmod{599}$. Lần nhân đôi thứ ba chia cho $2y$.

Modulo 761, phép đếm cho $\#E(\mathbb{F}_{761}) = 777 = 3 \cdot 7 \cdot 37$, và $P$ có cấp 777. Vì $37 \nmid 8!$, không có gì xảy ra modulo 761, và gcd là 599, không phải $n$. Cả hai số đếm đều tuân theo @thm:ecff-hasse: $|600 - 640| = 40 < 2\sqrt{599}$ và $|762 - 777| = 15 < 2\sqrt{761}$.

Với $n$ này, phương pháp của Pollard cũng thành công, với $B = 19$, vì $760 = 2^3 \cdot 5 \cdot 19$. Điểm mạnh của phương pháp Lenstra là một lần thất bại chưa phải là kết thúc: mỗi đường cong mới cho một cấp mới.

Bước của phương pháp tìm ra ước là phép nghịch đảo thất bại. Trong Go, `ellcurve.Mod` báo nó như một lỗi mang theo gcd, và `ECMCurve` trả về gcd đó.

```go file=examples/T4/ecc/ecm.go region=ecm
// ECMCurve runs Lenstra's method on y^2 = x^3 + ax + b over Z/nZ, with b
// chosen so that P = (x0, y0) lies on the curve. It computes Q = k!P for
// k = 2, ..., bound and stops when a denominator d has gcd(d, n) > 1. It
// returns a proper factor of n and the k where it appeared, or nil when
// the bound is reached or the gcd is n itself.
func ECMCurve(n *big.Int, a, x0, y0 int64, bound int) (*big.Int, int) {
    m := ellcurve.ModBig(n)
    x, y := m.Int(x0), m.Int(y0)
    b := m.Sub(m.Mul(y, y), m.Add(m.Mul(m.Mul(x, x), x), m.Mul(m.Int(a), x)))
    E := ellcurve.Short(m, m.Int(a), b)
    Q := E.Point(x, y)
    for k := 2; k <= bound; k++ {
        var err error
        Q, _, _, err = DoubleAdd(E, big.NewInt(int64(k)), Q)
        var bad *ellcurve.NotInvertibleError
        if errors.As(err, &bad) {
            if bad.Factor.Cmp(n) == 0 {
                return nil, k // every prime of n at once: try another curve
            }
            return bad.Factor, k
        }
        if Q.Inf {
            return nil, k
        }
    }
    return nil, bound
}
```

## Thời gian chạy

Phương pháp thường tìm ra $p$ khi có một đường cong mà cấp $\#E(\mathbb{F}_p)$ chia hết $B!$. @fig:eccr-ecm-orders cho thấy các cấp phân bố thế nào với $p = 599$.

::: figure fig:eccr-ecm-orders {fig=t4-eccr-ecm-orders width=0.95}
Các cấp $\#E(\mathbb{F}_{599})$ của 1000 đường cong $y^2 = x^3 + ax + b$ với $1 \leq a \leq 40$ và $1 \leq b \leq 25$, mỗi cột ứng với một cấp nằm giữa 552 và 648. Các cột của những cấp 13-trơn, như 640, được tô đậm: 288 trong 1000 đường cong có cấp như vậy.
:::

Để phát biểu chi phí, ta dùng hàm
$$ L_x[\alpha, c] = \exp\left( (c + o(1)) (\ln x)^{\alpha} (\ln \ln x)^{1 - \alpha} \right) , $$ {#eq:eccr-subexp}
với $0 \leq \alpha \leq 1$ và $c > 0$. Với $\alpha = 0$ nó là một lũy thừa của $\ln x$, và với $\alpha = 1$ là một lũy thừa của $x$; các giá trị ở giữa được gọi là dưới mũ. Mật độ của các số trơn gần $p$ có thể ước lượng được. Với $B = L_p[1/2, 1/\sqrt{2}]$, ta dự đoán cần $L_p[1/2, 1/\sqrt{2}]$ đường cong, mỗi đường cong tốn khoảng $B$ phép toán. Tổng cộng là $L_p[1/2, \sqrt{2}]$ phép toán modulo $n$. Lenstra chứng minh điều này dưới một giả thiết về các số trơn trong các khoảng ngắn, giả thiết này đến nay vẫn còn mở [@lenstra1987].

Chi phí phụ thuộc vào $p$, ước nguyên tố nhỏ nhất, và chỉ phụ thuộc vào $n$ qua chi phí của số học modulo $n$. Vậy phương pháp này là lựa chọn đầu tiên cho các ước nhỏ so với $n$. Các cài đặt thực tế nhân với các lũy thừa nguyên tố đến $B$ thay cho $2, 3, \dots, B$, và chúng thêm giai đoạn thứ hai dưới đây.

## Giai đoạn thứ hai

Giai đoạn một, tức phương pháp của @alg:eccr-ecm, dừng trên một đường cong khi cấp của $P$ modulo $p$ chia hết $B!$ (@thm:eccr-ecm-works). Thường thì cấp đó trơn, trừ một số nguyên tố $\ell$ lớn hơn $B$ một chút. Giai đoạn thứ hai xử lý trường hợp này; bài báo của Montgomery cho dạng được dùng ở đây [@montgomery1987]. Lấy một chặn thứ hai $B_2 > B$ và điểm $Q = B!P$ của giai đoạn một. Nếu cấp của $P$ modulo $p$ chia hết $B! \, \ell$ với một số nguyên tố $\ell \leq B_2$ thì $\ell Q$ là $O$ modulo $p$.

Giai đoạn hai tính $\ell Q$ với các số nguyên tố $B < \ell \leq B_2$ theo thứ tự tăng dần. Các số nguyên tố liên tiếp cách nhau những số chẵn nhỏ, nên nó lưu $dQ$ với các $d$ chẵn đến khoảng cách lớn nhất. Khi đó mỗi số nguyên tố mới $\ell'$ sau $\ell$ tốn một phép cộng,
$$ \ell' Q = \ell Q + (\ell' - \ell) Q . $$ {#eq:eccr-stage-two}
Khi $\ell' Q$ là $O$ modulo $p$, các điểm $\ell Q$ và $-(\ell' - \ell)Q$ trùng nhau modulo $p$. Tọa độ $x$ của chúng cũng trùng nhau, nên mẫu số của phép cộng này chia hết cho $p$.

::: example ex:eccr-stage-two (Giai đoạn thứ hai trên 1421681)
Cho $n = 1421681$, đường cong $y^2 = x^3 + 2x + 1$ và $P = (0, 1)$, với $B = 10$ và $B_2 = 100$. Giai đoạn một cho $Q = 10!P = (821179, 293847)$ và không cho ước nào. Khoảng cách giữa các số nguyên tố từ 11 đến 97 không vượt quá 8, nên giai đoạn hai lưu $2Q$, $4Q$, $6Q$ và $8Q$. Nó đi qua $11Q$, $13Q$, $17Q$, v.v. bằng @eq:eccr-stage-two. Tại $53Q = 47Q + 6Q$, mẫu số là $x(6Q) - x(47Q) \equiv 720426$, và $\gcd(720426, n) = 1009$. Vậy $n = 1009 \cdot 1409$.

Modulo 1009, cấp của $P$ là $530 = 2 \cdot 5 \cdot 53$, nên $Q$ có cấp 53 ở đó. Modulo 1409, cấp của $P$ là $482 = 2 \cdot 241$, nằm ngoài tầm với của cả hai giai đoạn.
:::

Khoản tiết kiệm là lớn. Giai đoạn hai đến $B_2 = 100$ tốn 29 phép toán nhóm: 5 cho $11Q$, 4 cho các điểm được lưu và 20 phép cộng. Nâng $B$ từ 10 lên 100 ở giai đoạn một sẽ tốn thêm 673 phép toán, cho các bước $k = 11, \dots, 100$. Các cài đặt thực tế còn tránh các phép nghịch đảo của giai đoạn hai. Trong tọa độ xạ ảnh, một điểm là $O$ modulo $p$ có tọa độ $Z$ chia hết cho $p$. Vậy ta nhân các tọa độ $Z$ của mọi điểm $\ell Q$ modulo $n$ và lấy một gcd duy nhất ở cuối.

::: check chk:eccr-ecm
1. Trong ví dụ, vì sao phép tính $7!P$ không tìm ra 599?
2. Điều gì sẽ xảy ra nếu cấp của $P$ modulo 761 cũng chia hết $8!$, và cả hai sự kiện đến tại cùng một lần nhân đôi?
3. Chứng minh rằng $L_x[1, c] = x^{c + o(1)}$ và $L_x[0, c] = (\ln x)^{c + o(1)}$.
:::
