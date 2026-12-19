---
title: Ứng dụng
source: content/N10-dynamical-systems/11-ergodic-basics/05-erg-applications.md
source_hash: "e9ede868"
translator: agent
reviewed_by: ""
---

Các lũy thừa của $2$ bắt đầu bằng $2, 4, 8, 16, 32, 64, 128, 256, 512, 1024$. Các chữ số đầu của chúng không phân bố đều: @fig:erg-benford đếm chúng với $n \le 1000$, và chữ số $1$ đứng đầu $301$ lần, chữ số $9$ chỉ $45$ lần.

::: figure fig:erg-benford {fig=n10-erg-benford panels=1 width=1.0}
Tần suất của các chữ số đầu $d$ của $2^n$, $n = 1, \ldots, 1000$, dưới dạng cột, và các số $\log_{10}(1 + 1/d)$ dưới dạng chấm. Các số đếm là $301, 176, 125, 97, 79, 69, 56, 52, 45$, mỗi số cách $1000 \log_{10}(1 + 1/d)$ không quá $0.0025 \cdot 1000$.
:::

::: definition def:erg-benford (Luật Benford)
Một dãy các số dương tuân theo **luật Benford** khi điều sau đúng với mỗi $d = 1, \ldots, 9$. Tỉ lệ các số hạng trong $N$ số hạng đầu tiên có chữ số thập phân đầu là $d$ dần tới $\log_{10}(1 + 1/d)$ khi $N \to \infty$.
:::

Các số $\log_{10}(1 + 1/d)$ có tổng bằng $\log_{10} 10 = 1$. Chúng là $0.30103$, $0.17609$, $0.12494$, $0.09691$, $0.07918$, $0.06695$, $0.05799$, $0.05115$ và $0.04576$.

::: proposition prop:erg-benford (Các chữ số đầu của các lũy thừa của hai)
Dãy $2^n$, $n \ge 1$, tuân theo luật Benford.
:::

::: proof
Viết $2^n = 10^{m + s}$ với $m$ nguyên và $s = n \log_{10} 2 \bmod 1$. Chữ số đầu của $2^n$ là phần nguyên của $10^s$, nên nó bằng $d$ đúng khi $\log_{10} d \le s < \log_{10}(d + 1)$. Số $\log_{10} 2$ là vô tỉ: từ $\log_{10} 2 = p/q$ với $p, q \ge 1$ ta sẽ có $2^q = 10^p$, nhưng $5$ chia hết $10^p$ và không chia hết $2^q$. Vậy $n \log_{10} 2$ phân bố đều modulo $1$ (@sec:erg-weyl), và tỉ lệ các $n \le N$ có $s$ thuộc $[\log_{10} d, \log_{10}(d + 1))$ dần tới độ dài của khoảng này.
:::

Chứng minh gợi ý hai cách đếm, và gói so sánh chúng. Một cách giữ $2^n$ chính xác; cách kia đọc chữ số từ $n \log_{10} 2$ trong số dấu phẩy động.

::: algorithm alg:erg-benford (Các chữ số đầu của các lũy thừa của hai)
1. đầu vào: một cận $N$
2. chính xác: giữ $2^n$ dưới dạng các khối cơ số $10^9$; với $n = 1, \ldots, N$ nhân đôi nó có tính số nhớ, và đọc chữ số đầu từ khối cao nhất
3. bằng lôgarit: với $n = 1, \ldots, N$ cho $s \leftarrow n \log_{10} 2 \bmod 1$, và đếm chữ số $\lfloor 10^s \rfloor$
4. so sánh hai bảng số đếm
:::

Hàm `LeadingDigits` của gói `ergodic` là phương pháp chính xác.

```go file=examples/N10/ergodic/ergodic.go region=benford
var c [10]int
limbs := []uint64{1}
for n := 1; n <= N; n++ {
    carry := uint64(0)
    for i, v := range limbs {
        v = 2*v + carry
        limbs[i], carry = v%1e9, v/1e9
    }
    if carry > 0 {
        limbs = append(limbs, carry)
    }
    top := limbs[len(limbs)-1] // 1 <= top < 10^9
    for top >= 10 {
        top /= 10
    }
    c[top]++
}
return c
```

Với $N = 10^5$ các số đếm là $30102$, $17611$, $12492$, $9692$, $7919$, $6695$, $5797$, $5116$ và $4576$, so với $10^5 \log_{10}(1 + 1/d)$ trong danh sách ở trên. Phép thử kiểm tra các khối với `math/big` của Go cho $N = 2000$, và kiểm tra hai phương pháp với nhau cho $N = 10^5$. Phương pháp lôgarit có một cái bẫy. Với $n = 1, 2, 3$, lũy thừa $2^n$ tự nó là một chữ số, nên $s$ bằng đúng $\log_{10} d$, và phép làm tròn có thể đặt $10^s$ hơi thấp hơn $d$. Với $4 \le n \le 10^5$, phần lẻ không bao giờ đến gần bất kỳ $\log_{10} d$ nào hơn $1.66 \times 10^{-6}$, lớn hơn nhiều so với sai số làm tròn khoảng $10^{-11}$.

Cùng lập luận chứng minh được nhiều hơn. Một đồng phôi đường tròn (@def:rotn-circle-homeomorphism) với số quay vô tỉ không nhất thiết liên hợp với một phép quay, theo ví dụ của Denjoy ở Chương 6. Các trung bình của nó vẫn có dáng điệu tốt.

::: theorem thm:erg-circle-homeo (Các đồng phôi đường tròn)
Một đồng phôi đường tròn $f$ với số quay vô tỉ $\rho$ là ergodic duy nhất.
:::

::: proof
Cho $h$ là phép nửa liên hợp của @thm:rotn-poincare, với $h \circ f = R_\rho \circ h$, và cho $J$ là một tích phân bất biến của $f$. Với $\psi \in C(\mathbb{S})$ đặt $K(\psi) = J(\psi \circ h)$. Khi đó $K$ dương, $K(1) = 1$, và $K(\psi \circ R_\rho) = J(\psi \circ h \circ f) = K(\psi)$. Theo @thm:erg-rotation, $K(\psi) = \int_0^1 \psi \, dt$.

Còn lại là kẹp một hàm $\varphi \in C(\mathbb{S})$ cho trước giữa các hàm $\psi \circ h$. Các thớ $h^{-1}(t)$ là các điểm và các cung đóng rời nhau, nên chỉ có đếm được thớ là cung. Cố định $\varepsilon > 0$, và chọn $\delta > 0$ với $|\varphi(x) - \varphi(y)| < \varepsilon$ mỗi khi $x$ và $y$ cách nhau không quá $\delta$. Cho $m \ge 2$, và chọn $c$ sao cho các điểm $s_j = c + j/m$, $0 \le j < m$, có thớ một điểm $\{x_j\}$. Vì $h$ có một phép nâng không giảm, nghịch ảnh của cung $[s_j, s_{j+1}]$ là cung $I_j$ từ $x_j$ tới $x_{j+1}$. $m$ cung này phủ đường tròn và chỉ gặp nhau tại các đầu mút, nên có ít hơn $1/\delta$ cung dài hơn $\delta$.

Cho $M_j^+$ và $M_j^-$ là giá trị lớn nhất và giá trị nhỏ nhất của $\varphi$ trên $I_j$. Khi đó $M_j^+ - M_j^- < \varepsilon$, trừ ít hơn $1/\delta$ giá trị của $j$, ở đó hiệu này không quá $2\|\varphi\|$. Lấy $\psi^+$ tuyến tính từng khúc, bằng $M_j^+$ trên $[s_j + \eta, s_{j+1} - \eta]$ và bằng $\max(M_{j-1}^+, M_j^+)$ tại $s_j$, với $\eta > 0$ đủ nhỏ để $\int_0^1 \psi^+ \, dt \le \frac1m \sum_j M_j^+ + \frac\varepsilon2$. Khi đó $\psi^+ \ge M_j^+$ trên $[s_j, s_{j+1}]$, nên $\psi^+ \circ h \ge \varphi$ trên mỗi $I_j$, tức là ở mọi nơi. Dựng $\psi^-$ tương tự từ các $M_j^-$, sao cho $\psi^- \circ h \le \varphi$. Theo tính dương của $J$,
$$ \int_0^1 \psi^- \, dt \le J(\varphi) \le \int_0^1 \psi^+ \, dt , \qquad \int_0^1 (\psi^+ - \psi^-) \, dt \le \varepsilon + \frac{2\|\varphi\|}{m \delta} + \varepsilon . $$
Với $m$ lớn, vế phải nhỏ hơn $3\varepsilon$. Các chặn không phụ thuộc vào $J$, nên $J(\varphi)$ được xác định duy nhất.
:::

Với chính phép quay, mọi quỹ đạo ghé thăm một cung $[a, b)$ với tần suất $b - a$, theo @sec:erg-weyl, và độ lệch chặn sai số. Với $\alpha$ vàng, $x = 0$ và $N = 10^5$, $N D_N^* = 2.6133$, nên cung nhận được phần $10^5 (b - a)$ của nó với sai số không quá $5.23$ điểm.

::: check chk:erg-applications
1. $2^{10}$ có chữ số đầu nào, và $10 \log_{10} 2 \bmod 1$ nằm trong khoảng nào?
2. Dãy $3^n$ có tuân theo luật Benford không? Còn $10^n$ thì sao?
3. Trong chứng minh của @thm:erg-circle-homeo, vì sao chỉ có đếm được thớ $h^{-1}(t)$ là cung?
:::
