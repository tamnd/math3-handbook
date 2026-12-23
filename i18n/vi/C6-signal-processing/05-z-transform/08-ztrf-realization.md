---
title: "Làm tròn các hệ số"
source: content/C6-signal-processing/05-z-transform/08-ztrf-realization.md
source_hash: "d6347734"
translator: agent
reviewed_by: ""
---

Ta thiết kế một bộ lọc thông thấp dốc đứng bậc 8, làm tròn các hệ số của nó đến bốn chữ số thập phân, rồi cho nó chạy. Đầu ra tăng không giới hạn. Sai ở đâu?

## Một bộ lọc dốc đứng

Bộ lọc cho các tần số đến $\omega_c = 0.05\pi$ đi qua. Ta dùng bình phương độ lợi
$$ |G(i\Omega)|^2 = \frac{1}{1 + e^2\, T_8(\Omega/\Omega_c)^2} , \qquad \Omega_c = \tan\frac{\omega_c}{2} , $$ {#eq:ztrf-chebyshev}
trong đó $T_8$ là [[chebyshev-polynomial|đa thức Chebyshev]] bậc 8 (@def:bap-chebyshev-t). Với $|\Omega| \le \Omega_c$ bình phương độ lợi dao động giữa $1$ và $\frac{1}{1 + e^2}$, còn ở ngoài khoảng này $T_8$ tăng nhanh. Ta chọn giá trị dưới là $-0.5$ dB so với độ lợi 1, tức là $1 + e^2 = 10^{0.05}$ và $e = 0.34931$. Đây là một bộ lọc Chebyshev.

Các cực điểm của nó suy ra từ $T_8(\cos u) = \cos 8u$, đẳng thức này cũng đúng với $u$ phức. Với $\mu = \frac18 \operatorname{arsinh}\frac1e$ và $\theta_k = \frac{(2k-1)\pi}{16}$, các cực điểm trong nửa mặt phẳng bên trái là
$$ s_k = \Omega_c\, (-\sinh\mu\, \sin\theta_k + i\cosh\mu\, \cos\theta_k) , \qquad k = 1, \dots, 8 . $$ {#eq:ztrf-chebyshev-poles}
Quả vậy, $s_k = i\Omega_c \cos(\theta_k - i\mu)$, và $\cos(8\theta_k - 8i\mu) = \pm i\sinh 8\mu = \pm\frac ie$, nên $1 + e^2 T_8^2 = 0$ ở đó. Biến đổi song tuyến tính cho bộ lọc đệ quy. Mọi cực điểm của nó nằm gần $z = 1$, vì dải thông hẹp. Môđun lớn nhất là $0.9932$, nên bộ lọc ổn định.

## Hai dạng của một bộ lọc

::: definition def:ztrf-sections (Dạng trực tiếp, khâu bậc hai) {lean="none: the direct form and the second-order sections are a description of a computation, a cascade of recursions with real coefficients, and not a mathematical statement to state in Lean"}
*Dạng trực tiếp* của một bộ lọc đệ quy tính @eq:ztrf-recursion đúng như công thức đã viết. Một **khâu bậc hai** là một bộ lọc đệ quy với $M \le 2$, $N \le 2$ và các hệ số thực. Một bộ lọc chia thành các khâu cho tín hiệu đi qua nhiều khâu, hết khâu này đến khâu khác.
:::

Theo @prop:ztrf-rules[(e)] hàm truyền của một dãy khâu nối tiếp là tích các hàm truyền. Mọi bộ lọc đệ quy thực đều viết được theo cách này, vì các đa thức thực $A$ và $B$ là tích của các thừa số thực có bậc nhiều nhất là 2.

::: algorithm alg:ztrf-sections (Chạy một bộ lọc bằng các khâu bậc hai)
1. đầu vào: một tín hiệu $x$ và các khâu với các hệ số $b_0, b_1, b_2$ và các hệ số $a_1, a_2$.
2. với mỗi khâu: bắt đầu với $u = v = 0$, và với mỗi mẫu $x$ theo thứ tự:
3. | đặt $y = b_0 x + u$
4. | thay $u$ bằng $b_1 x + a_1 y + v$, và $v$ bằng $b_2 x + a_2 y$
5. | đầu ra $y$ là đầu vào của khâu tiếp theo
6. đầu ra: đầu ra của khâu cuối cùng.
:::

```go file=examples/C6/ztransform/sections.go region=sections
y := append([]float64(nil), x...)
for _, s := range sections {
    u, v := 0.0, 0.0
    for n, in := range y {
        out := s.B[0]*in + u
        u = s.B[1]*in + s.A[0]*out + v
        v = s.B[2]*in + s.A[1]*out
        y[n] = out
    }
}
return y
```

Một khâu giữ hai số và cần năm phép nhân cho mỗi mẫu, nên bậc 8 cần $20$, so với $17$ ở dạng trực tiếp.

Bây giờ ta chỉ làm tròn các số $a_j$. (Các hệ số ở tử có một thừa số chung, và ta để nó ra ngoài.) Ở dạng trực tiếp, với bốn chữ số thập phân, đó là $7.7714, -26.4727, 51.6260, \dots, -0.8353$. Cực điểm lớn nhất chuyển từ môđun $0.9932$ sang $1.1839$, và bộ lọc không ổn định. Ở dạng các khâu thì môđun lớn nhất vẫn là $0.9932$. Xem @fig:ztrf-rounding.

::: figure fig:ztrf-rounding {fig=c6-ztrf-rounding width=1}
Các cực điểm của bộ lọc bậc 8 ở gần $z = 1$, cùng một phần của đường tròn đơn vị. Vòng tròn nhỏ: các cực điểm chính xác. Dấu chéo: các cực điểm sau khi làm tròn đến bốn chữ số thập phân. (a) Dạng trực tiếp. Ba cực điểm đã làm tròn nằm ngoài đường tròn đơn vị, và một cực điểm nằm tại $1$. (b) Các khâu. Các dấu chéo nằm trong các vòng tròn nhỏ của các cực điểm chính xác.
:::

## Một cực điểm dịch chuyển bao xa

::: proposition prop:ztrf-sensitivity (Sự dịch chuyển của một nghiệm đơn) {lean="none: the motion of a simple root under small changes of the coefficients needs the implicit function theorem for polynomials with a bound in a disc, which Mathlib does not give in this form"}
Cho $P(z) = z^N + c_1 z^{N-1} + \dots + c_N$ có nghiệm đơn $p$ và các nghiệm khác $p_2, \dots, p_N$. Có $\varepsilon_0 > 0$, $\rho > 0$ và $C$ với tính chất sau. Nếu các hệ số đổi thành $c_k + e_k$ với $\varepsilon = \max_k |e_k| \le \varepsilon_0$ thì đa thức mới có đúng một nghiệm $\tilde p$ với $|\tilde p - p| < \rho$, và
$$ \Big|\, \tilde p - p + \frac{\sum_{k=1}^{N} e_k\, p^{N-k}}{\prod_{j=2}^{N} (p - p_j)} \,\Big| \le C \varepsilon^2 . $$ {#eq:ztrf-sensitivity}
:::

Vậy một sai số $e$ trong một hệ số $c_k$ làm nghiệm dịch đi khoảng $-e\, p^{N-k}$ chia cho tích các khoảng cách đến các nghiệm khác. Với bộ lọc đệ quy thì $c_k = -a_k$, và một sai số trong $a_k$ làm cực điểm dịch đi cùng số đó với dấu $+$. Đây là độ dịch nghiệm @eq:flp-root-shift kèm theo phần dư của nó. Chứng minh là @exr:ztrf-sensitivity.

::: example ex:ztrf-sensitivity (Hai dạng, hai tích)
Với bộ lọc bậc 8, cực điểm $0.9656 + 0.0304i$ có bảy cực điểm lân cận ở những khoảng cách nhỏ, và $1/\prod_j |p - p_j| = 6.4 \cdot 10^6$. Bốn chữ số thập phân cho phép một sai số $5 \cdot 10^{-5}$ trong mỗi hệ số. Khi đó số hạng bậc nhất có thể lớn hơn $300$, nên ước lượng này không nói lên điều gì, và cực điểm có thể đi xa. Chương trình tìm được một dạng trực tiếp ổn định kể từ chín chữ số thập phân trở lên. Trong khâu của nó, chính cực điểm ấy chỉ có một cực điểm lân cận, là liên hợp của nó, ở khoảng cách $2 \cdot 0.0304 = 0.0608$. Thừa số là $16.4$, và cực điểm dịch đi chưa đến $0.002$.
:::

Ánh xạ từ các hệ số đến các nghiệm có [[condition-number|số điều kiện]] lớn khi các nghiệm nằm sát nhau. Vì vậy hãy thiết kế bằng thừa số, lưu bằng thừa số và chạy bằng thừa số.

::: check chk:ztrf-realization
1. Khâu $y[n] = 1.8\, y[n-1] - 0.8181\, y[n-2] + x[n]$ có các cực điểm $0.9 \pm 0.09i$. Một sai số $0.001$ trong $a_2$ làm cực điểm $0.9 + 0.09i$ dịch đi bao nhiêu, tính đến bậc nhất?
2. Vì sao mệnh đề đòi hỏi một nghiệm đơn? Hãy xét $z^2 - e$ với $e > 0$ nhỏ.
3. Mười khâu cần bao nhiêu phép nhân cho mỗi mẫu, và dạng trực tiếp của cùng bộ lọc đó cần bao nhiêu?
:::
