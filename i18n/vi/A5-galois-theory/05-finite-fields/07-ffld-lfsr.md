---
title: Thanh ghi dịch và trường có 256 phần tử
source: content/A5-galois-theory/05-finite-fields/07-ffld-lfsr.md
source_hash: "4eaa5d71"
translator: agent
reviewed_by: ""
---

Các trường hữu hạn được dựng sẵn trong phần cứng. Một hàng bit dịch chuyển và phản hồi, tức thanh ghi dịch phản hồi tuyến tính, tính các lũy thừa của $x$ trong $\mathbb{F}_2[x]/(f)$. Trường có 256 phần tử biến các byte thành một trường, và mật mã AES tính toán trong trường đó.

## Thanh ghi dịch phản hồi tuyến tính

::: definition def:ffld-lfsr (Thanh ghi dịch phản hồi tuyến tính)
Cho $f = x^n + c_{n-1}x^{n-1} + \dots + c_1x + c_0 \in \mathbb{F}_2[x]$. **Thanh ghi dịch phản hồi tuyến tính** với đa thức phản hồi $f$ có $n$ ô $s_0, \dots, s_{n-1}$, mỗi ô chứa một bit. Một bước thay trạng thái $(s_0, \dots, s_{n-1})$ bởi
$$ (c_0s_{n-1},\ s_0 + c_1s_{n-1},\ s_1 + c_2s_{n-1},\ \dots,\ s_{n-2} + c_{n-1}s_{n-1}) . $$
:::

::: lean def:ffld-lfsr
:::

Mỗi bit dịch lên một ô, và bit rời khỏi ô trên cùng được cộng vào các ô $i$ có $c_i = 1$. Trong phần cứng, đây là một hàng mạch lật (flip-flop) và vài cổng XOR.

Về mặt đại số, đây là phép nhân với $x$. Đọc trạng thái như lớp $s = s_0 + s_1x + \dots + s_{n-1}x^{n-1}$ trong $\mathbb{F}_2[x]/(f)$. Khi đó
$$ xs = s_0x + \dots + s_{n-2}x^{n-1} + s_{n-1}x^n , $$
và $x^n = c_0 + c_1x + \dots + c_{n-1}x^{n-1}$ modulo $f$, vì $-1 = 1$. Vậy một bước của thanh ghi là ánh xạ $s \mapsto xs$, và sau $k$ bước trạng thái là $x^ks$. @fig:ffld-lfsr cho thấy thanh ghi của $x^4 + x + 1$, trong đó một bước là $(s_0, s_1, s_2, s_3) \mapsto (s_3, s_0 + s_3, s_1, s_2)$.

::: figure fig:ffld-lfsr {fig=a5-ffld-lfsr width=0.95}
Trên: thanh ghi của $f = x^4 + x + 1$, với các ô $s_0, \dots, s_3$. Bit của $s_3$ quay về $s_0$ và được cộng vào $s_1$. Dưới: mười lăm trạng thái từ $1000$, tức lớp 1, viết là $s_0s_1s_2s_3$. Trạng thái sau $k$ bước là $x^k$ modulo $f$, thanh ghi đi qua mỗi trạng thái khác không đúng một lần, và sau 15 bước nó trở về $1000$.
:::

::: proposition prop:ffld-lfsr-period (Chu kỳ của một thanh ghi) {lean="none: phát biểu cần cấp của x trong F_2[x]/(f) và chu kỳ của một thanh ghi, và chứng minh được để lại cho một lượt sau"}
Cho $f \in \mathbb{F}_2[x]$ có bậc $n$ và $f(0) = 1$.

1. Lớp của $x$ là một phần tử khả nghịch trong $\mathbb{F}_2[x]/(f)$, và thanh ghi khởi đầu ở trạng thái $1$ trở về trạng thái đó lần đầu tiên sau $e$ bước, trong đó $e$ là cấp của $x$.
2. Nếu $f$ bất khả quy thì mọi trạng thái khác không có chu kỳ $e$, và $e$ chia hết $2^n - 1$.
3. Chu kỳ bằng $2^n - 1$, và thanh ghi chạy qua mọi trạng thái khác không, đúng khi $f$ bất khả quy và $x$ sinh ra $\mathbb{F}_{2^n}^\times$.
:::

::: proof
1. Vì $c_0 = 1$, $x(x^{n-1} + c_{n-1}x^{n-2} + \dots + c_1) = f - 1 \equiv 1$ trong vành thương, nên $x$ là một phần tử khả nghịch. Vành hữu hạn, nên $x$ có một cấp hữu hạn $e$. Sau $k$ bước, trạng thái $1$ trở thành $x^k$, bằng $1$ đúng khi $e$ chia hết $k$.
2. Nếu $f$ bất khả quy thì vành thương là trường $\mathbb{F}_{2^n}$. Với $s \neq 0$, $x^ks = s$ đúng khi $x^k = 1$, nên chu kỳ của $s$ là $e$. Cấp $e$ chia hết $\lvert\mathbb{F}_{2^n}^\times\rvert = 2^n - 1$ theo định lý Lagrange.
3. Các trạng thái tạo thành một tập $2^n$ phần tử, và $0$ giữ nguyên là $0$, nên chu kỳ $2^n - 1$ nghĩa là quỹ đạo của 1 chứa mọi trạng thái khác không. Khi đó mọi lớp khác không là một lũy thừa của $x$, nên nó khả nghịch, và vành thương là một trường. Vậy $f$ bất khả quy và $x$ sinh ra nhóm các phần tử khả nghịch. Chiều ngược lại là phần 2 với $e = 2^n - 1$.
:::

::: algorithm alg:ffld-lfsr (Một bước của một thanh ghi)
1. $t \gets s_{n-1}$, bit rời khỏi thanh ghi
2. với $i = 0, \dots, n - 1$: $s'_i \gets s_{i-1} - t\,f_i$, với $s_{-1} = 0$, trong đó $f_i$ là hệ số của $x^i$ trong $f$
3. trả về $s'$
:::

```go file=examples/A5/gf/gf.go region=lfsr
top := s[n-1] // the cell that leaves the register
next := make([]int, n)
for i := range n {
    prev := 0
    if i > 0 {
        prev = s[i-1] // each cell moves up by one
    }
    next[i] = ((prev-top*f.Coeff(i))%p + p) % p // x^n = -(f_0 + ... ) feeds back
}
return next
```

Gói này làm việc trên một $\mathbb{F}_p$ bất kỳ, nên nó trừ $t f_i$, trong đó $f_i$ là hệ số của $x^i$ trong $f$. Trên $\mathbb{F}_2$, phép trừ là phép cộng, và $-f_i = c_i$.

::: example ex:ffld-lfsr-four (Mọi thanh ghi độ dài bốn)
Các đa thức phản hồi bậc 4 với $f(0) = 1$ là tám đa thức $x^4 + ax^3 + bx^2 + cx + 1$. Các chu kỳ của chúng từ trạng thái 1 là các cấp của $x$ (@fig:ffld-lfsr-period). Chỉ $x^4 + x + 1$ và $x^4 + x^3 + 1$ đạt chu kỳ cực đại 15. Đa thức bất khả quy $x^4 + x^3 + x^2 + x + 1$ có chu kỳ 5, vì nó chia hết $x^5 - 1$, như trong @pit:ffld-generator-words. Các đa thức còn lại khả quy. Chẳng hạn $x^4 + x^2 + 1 = (x^2 + x + 1)^2$ có chu kỳ 6.
:::

::: figure fig:ffld-lfsr-period {fig=a5-ffld-lfsr-period width=0.95}
Chu kỳ, tức cấp của $x$ modulo $f$, của tám đa thức phản hồi $f = x^4 + ax^3 + bx^2 + cx + 1$, cùng các nhân tử của chúng trên $\mathbb{F}_2$. Các đa thức bất khả quy $x^4 + x + 1$ và $x^4 + x^3 + 1$ có chu kỳ 15. Tích $(x + 1)(x^3 + x^2 + 1)$ và tích $(x + 1)(x^3 + x + 1)$ có chu kỳ 7. $(x^2 + x + 1)^2$ và $(x + 1)^2(x^2 + x + 1)$ có chu kỳ 6. Đa thức bất khả quy $x^4 + x^3 + x^2 + x + 1$ có chu kỳ 5, và $(x + 1)^4$ có chu kỳ 4.
:::

Một thanh ghi độ dài 64 với một $f$ được chọn tốt có chu kỳ $2^{64} - 1$, và các bit đầu ra của nó trông ngẫu nhiên qua nhiều phép thử. Sách của Golomb [@golomb1967] nghiên cứu các dãy này. Tự nó, một thanh ghi là một mật mã kém, vì $2n$ bit đầu ra xác định $f$ bằng đại số tuyến tính. Nhưng thanh ghi rẻ, và chúng xuất hiện trong các tổng kiểm tra và các bộ xáo trộn của nhiều giao thức.

## Trường của AES

Mật mã AES, do Daemen và Rijmen thiết kế [@daemen2002], làm việc trên các byte. Một byte $b_7b_6\dots b_0$ đại diện cho lớp $b_7x^7 + \dots + b_1x + b_0$ trong
$$ \mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1) . $$
Phép cộng các byte là phép XOR theo bit. Để nhân với $x$, dịch byte sang trái một bit. Nếu một bit rơi khỏi đỉnh, cộng $x^4 + x^3 + x + 1$, tức byte $\texttt{1B}$ trong hệ thập lục phân. Khi đó một tích $ab$ là tổng của các phép dịch $x^ka$ trên các bit $k$ của $b$ bằng 1.

::: algorithm alg:ffld-arith (Phép nhân các byte trong trường của AES)
1. $r \gets 0$
2. trong khi $b \neq 0$:
3. | nếu bit cuối của $b$ là 1: $r \gets r + a$
4. | $a \gets xa$, bằng một phép dịch và, nếu một bit rơi ra, một phép XOR với $\texttt{1B}$
5. | $b \gets$ $b$ dịch sang phải một bit
6. trả về $r$
:::

```go file=examples/A5/gf/gf.go region=aesmul
for b != 0 {
    if b&1 == 1 {
        r ^= a // add a x^k when the bit k of b is 1
    }
    hi := a & 0x80
    a <<= 1 // a times x
    if hi != 0 {
        a ^= AESPoly & 0xFF // x^8 = x^4 + x^3 + x + 1
    }
    b >>= 1
}
```

Chuẩn AES cho phép kiểm tra $\texttt{57} \cdot \texttt{83} = \texttt{C1}$. Nghịch đảo của một byte khác không là $a^{254}$, vì $a^{255} = 1$ theo @prop:ffld-roots-xq. Chẳng hạn $\texttt{53}^{-1} = \texttt{CA}$. Bước thay thế của AES lấy nghịch đảo này rồi áp dụng một ánh xạ afin trên $\mathbb{F}_2$. Phép nghịch đảo rất xa với tuyến tính, và đó là mục đích của nó (@fig:ffld-aes).

::: figure fig:ffld-aes {fig=a5-ffld-aes width=0.65}
Bảng nghịch đảo của $\mathbb{F}_{256}$ dưới dạng một lưới 16 nhân 16. Ô ở hàng $h$ và cột $l$ được tô theo nghịch đảo của byte có nửa cao $h$ và nửa thấp $l$, trong hệ thập lục phân, và 0 được gửi tới 0. Ô có viền là $\texttt{53}$, với nghịch đảo $\texttt{CA}$. Các sắc độ không cho thấy mẫu nào.
:::

Đa thức $x^8 + x^4 + x^3 + x + 1$ bất khả quy, như phép thử Rabin xác nhận, nhưng $x$ không sinh ra $\mathbb{F}_{256}^\times$: cấp của nó là 51. Phần tử $x + 1$, tức byte $\texttt{03}$, là một phần tử sinh, và phần mềm thường nhân bằng các bảng lôgarit theo cơ số $\texttt{03}$.

::: check chk:ffld-lfsr
1. Chạy thanh ghi của $x^4 + x + 1$ từ $1000$ trong năm bước, và kiểm tra rằng trạng thái là $x^5 = x^2 + x$.
2. Chu kỳ của thanh ghi của $x^3 + x + 1$ là bao nhiêu? Của $x^3 + x^2 + x + 1$?
3. Trong trường của AES, tính $\texttt{02} \cdot \texttt{80}$ và $\texttt{03} \cdot \texttt{03}$.
:::
