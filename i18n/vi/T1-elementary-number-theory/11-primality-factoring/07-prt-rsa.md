---
title: Trở lại RSA
source: content/T1-elementary-number-theory/11-primality-factoring/07-prt-rsa.md
source_hash: "76e49a53"
translator: agent
reviewed_by: ""
---

F1 đã dựng RSA từ định lý Fermat (@prop:pc-rsa-correct). Một khóa gồm $n = pq$ với các số nguyên tố $p \neq q$, một số mũ công khai $e$, và một số bí mật $d$ với $ed \equiv 1 \pmod{(p - 1)(q - 1)}$. Một tin nhắn $m$ được gửi đi dưới dạng $c = m^e \bmod n$, và $m = c^d \bmod n$. Chương này cung cấp những gì F1 đã giả định: một cách tìm các số nguyên tố lớn, một cách giải mã nhanh, và một bản tường thuật về những gì phá được lược đồ này.

## Tạo khóa

Một môđun 2048 bit cần hai số nguyên tố 1024 bit. Theo định lý số nguyên tố của Chương 10, một số ngẫu nhiên gần $2^{1024}$ là số nguyên tố với khả năng khoảng $1/(1024 \log 2) \approx 1/710$, nên một số lẻ ngẫu nhiên là số nguyên tố với khả năng khoảng $1/355$. Một chương trình rút các số lẻ ngẫu nhiên 1024 bit, loại những số có một ước nguyên tố nhỏ, và chạy @alg:prt-miller-rabin trên các số còn lại. Với $t$ vòng, @thm:prt-miller-rabin chặn khả năng một hợp số vượt qua bởi $4^{-t}$. Gói `rsa` lấy $e = 65537$ và các số nguyên tố với $p \not\equiv 1 \pmod e$, để $\gcd(e, (p - 1)(q - 1)) = 1$.

## Giải mã bằng định lý phần dư Trung Hoa

Người sở hữu khóa biết $p$ và $q$, và có thể tính riêng modulo từng số.

::: proposition prop:prt-rsa-crt (Giải mã bằng định lý phần dư Trung Hoa)
Cho $n = pq$ với các số nguyên tố $p \neq q$, đặt $d_p = d \bmod (p - 1)$ và $d_q = d \bmod (q - 1)$, và đặt $q' = q^{-1} \bmod p$. Với $c$, đặt
$$
m_1 = c^{d_p} \bmod p, \qquad m_2 = c^{d_q} \bmod q, \qquad h = q'(m_1 - m_2) \bmod p .
$$
Khi đó $m = m_2 + hq$ bằng $c^d \bmod n$.
:::

::: proof
Nếu $p \nmid c$, thì $c^{p-1} \equiv 1 \pmod p$, và $d \equiv d_p \pmod{p - 1}$ cho $c^d \equiv c^{d_p} \pmod p$. Nếu $p \mid c$, cả hai vế bằng 0. Vậy $c^d \equiv m_1 \pmod p$, và tương tự $c^d \equiv m_2 \pmod q$. Bây giờ $m \equiv m_2 \pmod q$, và $m \equiv m_2 + q q'(m_1 - m_2) \equiv m_1 \pmod p$. Ngoài ra $0 \leq m \leq (q - 1) + (p - 1)q = n - 1$. Theo @thm:zn-crt-map, $m = c^d \bmod n$.
:::

::: algorithm alg:prt-rsa-crt (Giải mã RSA bằng định lý phần dư Trung Hoa)
1. cho $c$ và các số bí mật $p$, $q$, $d_p$, $d_q$ và $q'$
2. đặt $m_1 = c^{d_p} \bmod p$ và $m_2 = c^{d_q} \bmod q$
3. đặt $h = q'(m_1 - m_2) \bmod p$
4. trả về $m_2 + hq$
:::

```go file=examples/T1/rsa/rsa.go region=crt
// DecryptCRT returns c^D mod N with two powers of half the size:
// m1 = c^DP mod P and m2 = c^DQ mod Q. Garner's form of the Chinese
// remainder theorem joins them: m = m2 + Q h with h = QInv (m1 - m2) mod P.
func (k *Key) DecryptCRT(c *big.Int) *big.Int {
    m1 := new(big.Int).Exp(c, k.DP, k.P)
    m2 := new(big.Int).Exp(c, k.DQ, k.Q)
    h := new(big.Int).Sub(m1, m2)
    h.Mul(h, k.QInv).Mod(h, k.P)
    return h.Mul(h, k.Q).Add(h, m2)
}
```

Với khóa của @ex:pc-rsa-small, có $p = 61$, $q = 53$, $d = 2753$ và $c = 2790$, ta được $d_p = 53$, $d_q = 49$ và $q' = 38$. Khi đó $m_1 = 2790^{53} \bmod 61 = 4$, $m_2 = 2790^{49} \bmod 53 = 12$, $h = 38 \cdot (4 - 12) \bmod 61 = 1$, và $m = 12 + 53 = 65$, chính là tin nhắn của F1.

Theo @prop:prt-power-cost, một lũy thừa tốn khoảng lập phương của số chữ số. Mỗi lũy thừa trong hai lũy thừa có một nửa số chữ số và một số mũ dài một nửa, nên nó tốn khoảng $1/8$ lũy thừa đầy đủ, và cả hai tốn $1/4$. @fig:prt-rsa-crt so sánh hai cách. Trong Go với 2048 bit, một lần giải mã mất 9.1 ms theo cách thông thường và 3.1 ms với định lý phần dư Trung Hoa. Mức lợi khoảng 3 lần, ít hơn một chút so với dự đoán của phép đếm.

::: figure fig:prt-rsa-crt {fig=t1-prt-rsa-crt width=0.95}
Hai cách giải mã. Trên: một lũy thừa $c^d \bmod n$, với môđun và số mũ $2k$ bit, với chi phí 1. Dưới: hai lũy thừa $c^{d_p} \bmod p$ và $c^{d_q} \bmod q$, mỗi lũy thừa $k$ bit, với chi phí $1/8 + 1/8$, được nối lại bằng định lý phần dư Trung Hoa.
:::

## Những gì phá được RSA

Ai phân tích được $n$ thì tính được $d$, như Bob đã làm trong F1. Các mục ở trên cho thấy nhiều cách để thất bại.

- Các số nguyên tố gần nhau. Nếu $|p - q| < 2n^{1/4}$, phương pháp Fermat phân tích $n$ ngay lập tức (@prop:prt-fermat-factor).
- $p - 1$ trơn. Phương pháp của Pollard tìm ra $p$ (@prop:prt-pollard-p-1). Các số nguyên tố ngẫu nhiên 1024 bit an toàn trước nó với xác suất cao.
- Các số nguyên tố dùng chung. Nếu hai khóa $n_1$ và $n_2$ có chung một số nguyên tố, thì $\gcd(n_1, n_2)$ để lộ nó, chỉ trong chốc lát. Các thiết bị có nguồn số ngẫu nhiên kém đã tạo ra những khóa như thế.
- Các tin nhắn nhỏ. Với $e = 3$ và $m < n^{1/3}$, $c = m^3$ như một số nguyên, và căn bậc ba của nó là $m$. Các hệ thống thực tế độn vào mỗi tin nhắn các bit ngẫu nhiên (@pit:pc-rsa-toy).

Mối đe dọa lớn nhất là một loại máy mới. Năm 1994, Shor tìm ra một thuật toán phân tích $n$ trong thời gian đa thức theo số chữ số của nó trên một máy tính lượng tử [@shor1997]. Nó tìm cấp của một phần tử khả nghịch modulo $n$, và cấp đó cho một ước, gần giống như trong @exr:prt-order-factor. Chưa có máy tính lượng tử nào gần đạt kích cỡ mà việc này cần. Dù vậy, tháng 8 năm 2024, NIST đã công bố FIPS 203, một tiêu chuẩn trao đổi khóa dựa trên lưới thay vì phân tích thừa số [@fips203].

::: check chk:prt-rsa
1. Kiểm tra $d_p$, $d_q$ và $q'$ trong ví dụ ở trên.
2. Các khóa $3233$ và $4087$ có chung một số nguyên tố. Hãy tìm nó, và phân tích cả hai khóa.
3. Vì sao chỉ người sở hữu khóa mới giải mã được bằng @alg:prt-rsa-crt?
:::
