---
title: Tính bội nhanh
source: content/T4-elliptic-curves/07-cryptography/02-eccr-scalar.md
source_hash: "db7cb4a8"
translator: agent
reviewed_by: ""
---

Mọi giao thức của chương này đều tính các bội $nP$ với $n$ dài khoảng 256 bit. Cộng $P$ với chính nó $n - 1$ lần là điều không thể. Phép bình phương lặp của T1 (@alg:zn-power-mod) chuyển sang đường cong, với phép nhân đôi thay cho phép bình phương.

## Nhân đôi và cộng

Viết $n = (d_{L-1} d_{L-2} \dots d_0)_2$ trong hệ nhị phân với $d_{L-1} = 1$, vậy $L$ là số chữ số nhị phân của $n$.

::: algorithm alg:eccr-double-add (Nhân đôi và cộng)
Đầu vào: một điểm $P$ trên một đường cong eliptic và một số nguyên $n \geq 1$ có các chữ số nhị phân $d_{L-1} \dots d_0$.

1. Đặt $R \leftarrow P$.
2. Với $i = L - 2, L - 3, \dots, 0$: đặt $R \leftarrow 2R$, rồi, nếu $d_i = 1$, đặt $R \leftarrow R + P$.
3. Trả về $R$.
:::

::: proposition prop:eccr-double-add-cost (Chi phí của phương pháp nhân đôi và cộng)
Cho $n \geq 1$ có $L$ chữ số nhị phân, trong đó $s$ chữ số bằng 1. Khi đó @alg:eccr-double-add trả về $nP$ sau $L - 1$ phép nhân đôi và $s - 1$ phép cộng. Tổng cộng, nó dùng nhiều nhất $2(L - 1) \leq 2 \log_2 n$ phép toán nhóm.
:::

::: proof
Đặt $m_i = (d_{L-1} \dots d_i)_2$, số tạo bởi các chữ số đầu cho tới $d_i$. Khi đó $m_{L-1} = 1$ và $m_i = 2m_{i+1} + d_i$. Sau bước 1, $R = m_{L-1}P$. Nếu $R = m_{i+1}P$ trước lượt ứng với $i$, thì sau lượt đó $R = (2m_{i+1} + d_i)P = m_iP$. Vậy kết quả là $m_0P = nP$. Mỗi lượt trong $L - 1$ lượt nhân đôi một lần, và cộng một lần cho mỗi chữ số 1 sau chữ số đầu. Cuối cùng $s - 1 \leq L - 1$ và $2^{L-1} \leq n$.
:::

Chứng minh này là chứng minh của @prop:zn-power-cost, với tổng thay cho tích. @fig:eccr-double-add lần theo $n = 89$.

::: figure fig:eccr-double-add {fig=t4-eccr-double-add width=0.95}
Phương pháp nhân đôi và cộng cho $89 = 1011001_2$. Sau chữ số đầu, mỗi chữ số trong sáu chữ số cho một phép nhân đôi (D), và mỗi chữ số 1 cho thêm một phép cộng $P$ (A). Bội của $P$ chứa trong $R$ lần lượt là 1, 2, 4, 5, 10, 11, 22, 44, 88, 89: sáu phép nhân đôi và ba phép cộng.
:::

Với một số $n$ ngẫu nhiên dài 256 bit, khoảng một nửa số chữ số bằng 1. Vậy $nP$ tốn khoảng 255 phép nhân đôi và 128 phép cộng. Đây là thuật toán viết bằng Go. Hàm `Add` là phép cộng của @sec:eccr-ecm, mà trên một trường chính là luật nhóm.

```go file=examples/T4/ecc/scalar.go region=double-add
// DoubleAdd is nP for n >= 0, by doubling and adding along the binary
// digits of n from the left. It also returns the number of doublings and
// the number of additions it made.
func DoubleAdd(E *Curve, n *big.Int, P Point) (Point, int, int, error) {
    if n.Sign() == 0 {
        return E.O(), 0, 0, nil
    }
    R, dbl, add := P, 0, 0 // the leading digit 1 gives R = P
    for i := n.BitLen() - 2; i >= 0; i-- {
        var err error
        if R, err = Add(E, R, R); err != nil {
            return R, dbl, add, err
        }
        dbl++
        if n.Bit(i) == 1 {
            if R, err = Add(E, R, P); err != nil {
                return R, dbl, add, err
            }
            add++
        }
    }
    return R, dbl, add, nil
}
```

## Chữ số có dấu

Trên một đường cong, phép trừ tốn bằng phép cộng, vì $-(x, y) = (x, y')$ với $y' = -y$. Vậy các chữ số có thể là $-1$, $0$ và $1$. Một khai triển nhị phân có dấu $n = \sum_i d_i 2^i$ với $d_i \in \{-1, 0, 1\}$ điều khiển cùng vòng lặp đó, với $R \leftarrow R - P$ khi $d_i = -1$.

Khai triển hữu ích là khai triển không có hai chữ số khác không nào kề nhau. Đó là dạng không kề, và các chữ số được lấy từ bên phải. Nếu $n$ chẵn, chữ số là 0. Nếu $n$ lẻ, chữ số là $d = 2 - (n \bmod 4)$, bằng 1 hoặc $-1$. Trong cả hai trường hợp, ta thay $n$ bởi $(n - d)/2$ và tiếp tục:
$$ d = \begin{cases} 0 , & n \text{ even} , \\ 2 - (n \bmod 4) , & n \text{ odd} , \end{cases} \qquad n \leftarrow \frac{n - d}{2} . $$ {#eq:eccr-naf}
Với $n$ lẻ, cách chọn $d$ làm cho $n - d$ chia hết cho 4. Vậy chữ số tiếp theo là 0, và không có hai chữ số khác không nào kề nhau.

Với $n = 255 = 11111111_2$, phương pháp nhân đôi và cộng thông thường thực hiện 7 phép nhân đôi và 7 phép cộng. Dạng có dấu là $255 = 2^8 - 1$, nên nó thực hiện 8 phép nhân đôi và một phép trừ. Với $n = 1000$, dạng nhị phân có sáu chữ số 1, còn dạng có dấu $2^{10} - 2^5 + 2^3$ có ba chữ số khác không.

Sau mỗi chữ số khác không là một chữ số 0 bắt buộc. Ở các vị trí khác, một số $n$ ngẫu nhiên cho chữ số khác không với xác suất $1/2$. Vậy trung bình sau một chữ số khác không có một chữ số 0 bắt buộc và thêm một chữ số 0 nữa trước chữ số khác không kế tiếp. Cứ ba chữ số thì có một chữ số khác không, so với một trên hai ở dạng nhị phân thông thường. Với $n$ dài 256 bit, điều này nghĩa là khoảng 85 phép cộng thay vì 128.

## Tọa độ không cần phép chia

Mỗi phép cộng trong các công thức afin của @prop:glaw-formulas cần một phép nghịch đảo trong $\mathbb{F}_p$. Một phép nghịch đảo bằng thuật toán Euclid mở rộng chậm hơn một phép nhân nhiều lần. Tọa độ xạ ảnh loại bỏ nó, như ở Chương 1: một điểm là một bộ ba $(X : Y : Z)$, và $Z = 0$ là điểm $O$.

Lựa chọn thông dụng gán cho các tọa độ những trọng số khác nhau. Trong tọa độ Jacobi, bộ ba $(X : Y : Z)$ với $Z \neq 0$ biểu diễn điểm afin $(X/Z^2, Y/Z^3)$. Các bộ ba $(u^2X : u^3Y : uZ)$ với $u \neq 0$ biểu diễn cùng một điểm, và $y^2 = x^3 + ax + b$ trở thành $Y^2 = X^3 + aXZ^4 + bZ^6$. Với một điểm có $Y \neq 0$, đặt
$$ S = 4XY^2 , \quad M = 3X^2 + aZ^4 , \quad X' = M^2 - 2S , \quad Y' = M(S - X') - 8Y^4 , \quad Z' = 2YZ . $$ {#eq:eccr-jacobian-double}
Khi đó $2(X : Y : Z) = (X' : Y' : Z')$. Để kiểm tra điều này, đặt $x = X/Z^2$ và $y = Y/Z^3$. Hệ số góc của tiếp tuyến là $(3x^2 + a)/(2y) = M/Z'$, và $2x = 8XY^2/Z'^2$. Vậy $x(2P) = (M^2 - 2S)/Z'^2$, và công thức cho $y(2P)$ suy ra theo cùng cách.

Với $G = (8 : 4 : 1)$ trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, @eq:eccr-jacobian-double cho $S = 512 \equiv 7$, $M = 193 \equiv 92$, $X' \equiv 67$, $Y' \equiv 7$ và $Z' = 8$. Trở lại tọa độ afin, $x = 67/64 \equiv 67 \cdot 30 \equiv 91$ và $y = 7/512 \equiv 7/7 = 1$. Đây là $2G = (91, 1)$, tìm được với một phép nghịch đảo ở cuối thay vì một phép ở mỗi bước.

Một phép nhân đôi theo @eq:eccr-jacobian-double tốn vài phép nhân và bình phương trong $\mathbb{F}_p$, và một phép cộng tốn thêm vài phép nữa. Trong cả quá trình tính $nP$, một phép nghịch đảo ở cuối thay cho hàng trăm phép.

## Thang Montgomery

Phương pháp nhân đôi và cộng chỉ thực hiện phép cộng ở các chữ số 1. Một kẻ do thám đo thời gian hay điện năng tiêu thụ của mỗi bước có thể đọc ra các chữ số của số bí mật $n$. Thang của Montgomery làm cùng một khối lượng công việc cho mọi chữ số [@montgomery1987].

::: algorithm alg:eccr-ladder (Thang Montgomery)
Đầu vào: một điểm $P$ và một số nguyên $n \geq 1$ có các chữ số nhị phân $d_{L-1} \dots d_0$.

1. Đặt $R_0 \leftarrow O$ và $R_1 \leftarrow P$.
2. Với $i = L - 1, L - 2, \dots, 0$: nếu $d_i = 0$, đặt $(R_0, R_1) \leftarrow (2R_0, R_0 + R_1)$; nếu $d_i = 1$, đặt $(R_0, R_1) \leftarrow (R_0 + R_1, 2R_1)$.
3. Trả về $R_0$.
:::

**Thang Montgomery** giữ hai thanh ghi có hiệu luôn bằng $P$.

::: proposition prop:eccr-ladder-correct (Thang cho kết quả đúng)
Đặt $m_i = (d_{L-1} \dots d_i)_2$, và $m_L = 0$. Sau lượt của bước 2 ứng với chữ số $d_i$, $R_0 = m_iP$ và $R_1 = (m_i + 1)P$. Vậy @alg:eccr-ladder trả về $nP$, sau đúng $L$ phép cộng và $L$ phép nhân đôi.
:::

Chứng minh là @exr:eccr-ladder-proof. Nó dựa trên $m_i = 2m_{i+1} + d_i$, đẳng thức cho thấy cả hai trường hợp đều giữ được cặp bội liên tiếp. @fig:eccr-ladder lần theo $n = 11$.

::: figure fig:eccr-ladder {fig=t4-eccr-ladder width=0.85}
Thang cho $11 = 1011_2$. Hai thanh ghi chứa các bội liên tiếp $(m, m + 1)$ của $P$: $(0, 1)$ lúc đầu, rồi $(1, 2)$, $(2, 3)$, $(5, 6)$ và $(11, 12)$. Một chữ số 0 nhân đôi $R_0$ và một chữ số 1 nhân đôi $R_1$; thanh ghi còn lại nhận tổng.
:::

```go file=examples/T4/ecc/scalar.go region=ladder
// Ladder is nP for n >= 0 by the Montgomery ladder. Every digit of n costs
// one addition and one doubling, whatever its value, and R1 - R0 = P
// before and after each step.
func Ladder(E *Curve, n *big.Int, P Point) (Point, error) {
    R0, R1 := E.O(), P
    for i := n.BitLen() - 1; i >= 0; i-- {
        var err error
        if n.Bit(i) == 0 {
            if R1, err = Add(E, R0, R1); err == nil {
                R0, err = Add(E, R0, R0)
            }
        } else {
            if R0, err = Add(E, R0, R1); err == nil {
                R1, err = Add(E, R1, R1)
            }
        }
        if err != nil {
            return R0, err
        }
    }
    return R0, nil
}
```

Đoạn mã cho thấy thứ tự các bước, chứ không phải một cài đặt được bảo vệ: phép rẽ nhánh theo chữ số và các phép tính trong trường cũng phải chạy trong thời gian cố định. Hiệu cố định $R_1 - R_0 = P$ còn có công dụng thứ hai. Trên một đường cong $By^2 = x^3 + Ax^2 + x$, tọa độ $x$ của $R_0 + R_1$ suy ra được từ các tọa độ $x$ của $R_0$, $R_1$ và $P$. Vậy thang có thể chạy chỉ với các tọa độ $x$ [@montgomery1987]. Curve25519 ở @sec:eccr-ecdsa được dựng cho mục đích này.

::: check chk:eccr-scalar
1. Liệt kê các bội của $P$ mà phương pháp nhân đôi và cộng đi qua với $n = 13$, và đếm số phép nhân đôi và phép cộng.
2. Chứng minh rằng điểm Jacobi $(53 : 62 : 2)$ trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$ là $3G = (89, 33)$.
3. Chạy thang với $n = 6$ và liệt kê các cặp $(m, m + 1)$.
:::
