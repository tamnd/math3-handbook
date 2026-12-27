---
title: "Định lý Razborov và Rudich"
source: content/D14-computational-complexity/09-barriers/05-barr-razborov-rudich.md
source_hash: "7c5b2759"
translator: agent
reviewed_by: ""
---

Một tính chất tự nhiên là một phép thử: nó chấp nhận nhiều hàm ngẫu nhiên và không chấp nhận hàm dễ nào. Nhưng có thể có những hàm dễ mà không phép thử nhanh nào phân biệt được với các hàm ngẫu nhiên. Khi đó không có tính chất tự nhiên nào hữu ích.

## Các hàm trông như ngẫu nhiên

Với các hàm có khóa, một mạch tính được mọi hàm của họ.

::: definition def:barr-family (Giả ngẫu nhiên đối với các mạch) {lean="none: Mathlib chưa có mạch Boole"}
Với mỗi $k \geq 1$, cho $F_k \colon \{0, 1\}^k \times \{0, 1\}^k \to \{0, 1\}$ là một hàm. Với một *khóa* $y \in \{0, 1\}^k$, đặt $f_y(x) = F_k(y, x)$. Họ $F$ *thuộc $\mathrm{P/poly}$* nếu cỡ của $F_k$ bị chặn bởi một đa thức theo $k$.

Một *phép thử* là một mạch $C$ không có đầu vào, có thể có các cổng cho một lời sấm với $k$ nút đầu vào. Một cổng như vậy được tính là $k + 1$ cổng. Ta viết $C^g$ cho giá trị của mạch nếu mỗi cổng lời sấm áp dụng hàm $g$ của $k$ biến. Cho $\varepsilon > 0$. Họ này là một [[pseudorandom-circuit-family|**họ hàm giả ngẫu nhiên đối với các mạch**]] có cỡ $2^{k^\varepsilon}$ nếu với mọi $k$ đủ lớn và mọi phép thử $C$ có cỡ không quá $2^{k^\varepsilon}$,
$$ \left| \Pr_y [ C^{f_y} = 1 ] - \Pr_g [ C^g = 1 ] \right| < 2^{-k^\varepsilon} . $$ {#eq:barr-gap}
Ở đây $y$ phân phối đều trên $\{0, 1\}^k$, và $g$ phân phối đều trên mọi hàm của $k$ biến.
:::

Chỉ có $2^k$ hàm $f_y$ trong số $2^{2^k}$ hàm. Một phép thử không bị chặn về cỡ nhận ra chúng bằng một danh sách dài. Vì vậy cận này là cần thiết.

O. Goldreich, S. Goldwasser và S. Micali dựng các hàm giả ngẫu nhiên từ một bộ sinh giả ngẫu nhiên bất kỳ [@goldreichgoldwassermicali1986]. Cuốn sách về mật mã học (C9) trình bày cách dựng này và chứng minh của nó. Cũng bằng chứng minh đó, một bộ sinh khó đối với các mạch có cỡ $2^{k^{\varepsilon}}$ cho một họ như trong @def:barr-family, có thể với một $\varepsilon$ nhỏ hơn. Ta chỉ dùng họ này như một giả thiết. Đó là một giả thiết mạnh: nó kéo theo $\mathrm{NP} \not\subseteq \mathrm{P/poly}$. Để thấy điều này, cố định $2k$ từ $x_i$, với $k \geq 3$. Câu hỏi “có một khóa $y$ nào cho các giá trị $f_y(x_i) = b_i$ với mọi $i$ không?” thuộc $\mathrm{NP}$, nếu mạch của $F_k$ là một phần của đầu vào. Nếu $\mathrm{NP}$ có các mạch nhỏ, thì có một phép thử nhỏ hỏi các giá trị $b_i$ và trả lời câu hỏi này. Phép thử đó chấp nhận mỗi $f_y$. Nó chấp nhận một hàm ngẫu nhiên với xác suất không quá $2^k \cdot 2^{-2k} = 2^{-k}$.

::: example ex:barr-toy (Một họ gồm tám hàm)
Với $k = 3$, đặt $f_y(x) = (x_1 \oplus y_1)(x_2 \oplus y_2) \oplus x_3 \oplus y_3$. Tám hàm này khác nhau, và mỗi hàm chỉ cần hai cổng. Làm phép thử, lấy tính chất “cỡ của $f$ lớn hơn $2$” của @ex:barr-small. Phép thử này chấp nhận một hàm ngẫu nhiên với xác suất $\frac{13}{32}$ và không chấp nhận $f_y$ nào, nên hiệu của hai xác suất là $\frac{13}{32}$ (@fig:barr-distinguish).
:::

::: figure fig:barr-distinguish {fig=d14-barr-distinguish width=0.9}
Các bảng chân trị của các hàm của ba biến, mỗi hàng một bảng. Bên trái là tám hàm ngẫu nhiên. Bên phải là tám hàm $f_y$ của @ex:barr-toy. Một dấu cho biết phép thử “nhiều hơn hai cổng” chấp nhận.
:::

Chương trình tính hai xác suất này. Một `Table` giữ tám giá trị của một hàm của ba biến dưới dạng các bit của một số. Hàm `keyed` trả về bảng của $f_y$ cho khóa có số thứ tự `key`.

```go file=examples/D14/barriers/distinguish.go region=gap
// Gap returns how often the test accepts a random function of three variables, and how often it
// accepts the function of a random key with k letters.
func Gap(test func(Table) bool, k int, keyed func(key int) Table) (random, family float64) {
    for f := range 256 {
        if test(Table(f)) {
            random += 1.0 / 256
        }
    }
    for y := range 1 << k {
        if test(keyed(y)) {
            family += 1 / float64(int(1)<<k)
        }
    }
    return random, family
}
```

## Định lý

::: theorem thm:barr-razborov-rudich (Razborov và Rudich) {lean="none: Mathlib chưa có mạch Boole"}
Giả sử với một $\varepsilon > 0$ nào đó có một họ trong $\mathrm{P/poly}$ là giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$. Khi đó không có tính chất tự nhiên nào hữu ích đối với $\mathrm{P/poly}$.
:::

Một tính chất tự nhiên đọc toàn bộ bảng chân trị. Với các hàm của $k$ biến, việc này cần thời gian $2^{O(k)}$, trong khi một phép thử chỉ được có cỡ $2^{k^\varepsilon}$. Vì vậy ta cắt các hàm xuống còn ít biến $m$ đến mức $2^{O(m)}$ được phép. Nhưng $m$ vẫn là một lũy thừa của $k$, nên một cỡ đa thức theo $k$ cũng là đa thức theo $m$.

::: proof
Một $\varepsilon$ nhỏ hơn cho một điều kiện yếu hơn, nên ta cho $\varepsilon \leq 1$. Giả sử $\mathcal{P}$ là tự nhiên và hữu ích đối với $\mathrm{P/poly}$.

*Phép cắt.* Với $k \geq 1$, đặt $m = \lceil k^{\varepsilon/2} \rceil$, nên $m \leq k \leq m^{2/\varepsilon}$. Một hàm $g$ của $k$ biến cho hàm $g'(z) = g(z \, 0^{k-m})$ của $m$ biến. Nếu $g$ phân phối đều, thì $g'$ cũng phân phối đều, vì các giá trị của nó là $2^m$ giá trị khác nhau của $g$.

*Phép thử.* Cho $C^g$ tính bảng của $g'$ bằng $2^m$ cổng lời sấm, rồi quyết định $g' \in \mathcal{P}_m$ có đúng hay không. Các cổng lời sấm được tính là $2^m (k + 1)$ cổng. Điều kiện 1 và @thm:ckts-from-machines cho một mạch có cỡ $2^{O(m)}$ để quyết định điều đó. Vì $k \leq m^{2/\varepsilon}$, có một hằng số $a$ sao cho $C$ có không quá $2^{am}$ cổng với mọi $k$ đủ lớn. Và $a m \leq a (k^{\varepsilon/2} + 1) \leq k^\varepsilon$ với mọi $k$ đủ lớn. Vậy $C$ là một phép thử được phép.

*Các hàm ngẫu nhiên.* Theo Điều kiện 2, ta có $\Pr_g[C^g = 1] \geq 2^{-cm}$ với mọi $k$ đủ lớn.

*Các hàm của họ.* Cho $F_k$ có cỡ không quá $k^b$ với mọi $k$ đủ lớn. Đưa khóa $y$ và các chữ cái $0^{k-m}$ vào mạch này như các hằng. Việc này không tốn cổng nào. Vậy $f_y'$ có cỡ không quá $k^b \leq m^{2b/\varepsilon}$, với mọi khóa $y$. Theo Điều kiện 3 với một số mũ ít nhất bằng $2b/\varepsilon$, không có $f_y'$ nào thuộc $\mathcal{P}_m$ nếu $k$ đủ lớn. Vậy $\Pr_y[C^{f_y} = 1] = 0$.

Hiệu trong @eq:barr-gap ít nhất là $2^{-cm}$. Với $k$ đủ lớn ta có $c m \leq k^\varepsilon$, nên hiệu này ít nhất là $2^{-k^\varepsilon}$. Đây là một mâu thuẫn.
:::

Razborov và Rudich bắt đầu từ một bộ sinh giả ngẫu nhiên, và hai ông dựng họ hàm ngay trong chứng minh của mình [@razborovrudich1997]. Ta lấy họ hàm làm giả thiết.

Chứng minh chỉ cần một $k$ đủ lớn. Với mỗi $m$, có một $k$ với $\lceil k^{\varepsilon/2} \rceil = m$. Vì vậy định lý vẫn đúng nếu một tính chất chỉ hữu ích với vô hạn số $n$.

::: pitfall pit:barr-natural (Điều mà định lý không nói)
Định lý không nói rằng các cận dưới là sai hoặc không thể chứng minh được. Dưới giả thiết của nó, ngay cả $\mathrm{NP} \not\subseteq \mathrm{P/poly}$ cũng đúng, như ta đã thấy ở trên. Định lý nói rằng một chứng minh cho một cận lớn hơn mọi đa thức phải tránh một trong các điều kiện: tính chất của nó hiếm, hoặc khó quyết định từ bảng.
:::

Bản thân giả thiết là một cận dưới, cho nhiệm vụ nhận ra họ hàm. Vì vậy một cận dưới mạnh, nếu nó đúng, đóng lại một con đường để chứng minh các cận dưới khác.

::: check chk:barr-razborov-rudich
1. Vì sao chứng minh không lấy $m = k$? Bước nào không còn đúng?
2. Vì sao điều kiện “hữu ích” phải nói về mọi số mũ, chứ không chỉ về một số mũ?
3. Cho $\varepsilon = \frac12$ và $k = 10^8$. Tính $m$, và so sánh $2^m$ với $2^{k^\varepsilon}$.
:::
