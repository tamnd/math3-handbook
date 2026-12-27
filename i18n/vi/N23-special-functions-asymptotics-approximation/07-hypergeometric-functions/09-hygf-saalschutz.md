---
title: "Các tổng có ba tham số, và việc tính toán"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/09-hygf-saalschutz.md
source_hash: "641136b3"
translator: agent
reviewed_by: ""
---

## Thêm tham số

::: definition def:hygf-general (Chuỗi siêu bội tổng quát) {lean="none: Mathlib có chuỗi này chia cho các thừa số gamma; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Cho $p, q \ge 0$, và giả sử không $c_j$ nào thuộc $\{0, -1, -2, \dots\}$. **Chuỗi siêu bội tổng quát** là
$$ {}_pF_q(a_1, \dots, a_p; c_1, \dots, c_q; z) = \sum_{n=0}^{\infty} \frac{(a_1)_n \cdots (a_p)_n}{(c_1)_n \cdots (c_q)_n \, n!} \, z^n $$ {#eq:hygf-general}
với mọi $z$ mà chuỗi hội tụ.
:::

Vậy $F = {}_2F_1$ và $M = {}_1F_1$. Theo tiêu chuẩn tỉ số, chuỗi hội tụ với mọi $z$ nếu $p \le q$, và với $|z| < 1$ nếu $p = q + 1$. Nếu $p > q + 1$ thì chuỗi chỉ hội tụ tại 0, trừ khi chuỗi là hữu hạn. Nếu có một $a_j = -n$ là số nguyên $\le 0$ thì tổng dừng ở chỉ số $n$, và khi đó chỉ cần mỗi $c_j$ không thuộc $\{0, -1, \dots, -(n - 1)\}$. Phương pháp của @sec:hygf-transformations dùng được cho mỗi tổng mà tỉ số của hai số hạng liên tiếp là một hàm hữu tỉ của $k$.

Tại $z = 1$, không có công thức nào cho một ${}_3F_2$ tổng quát. Một số trường hợp đặc biệt có công thức.

::: theorem thm:hygf-saalschutz (Định lý Pfaff-Saalschütz) {lean="none: Mathlib không có tổng này"}
Cho $n \ge 0$ là một số nguyên và $a, b, c \in \mathbb{C}$. Giả sử cả $c$ và $c - a - b$ đều không thuộc $\{0, -1, \dots, -(n - 1)\}$. Khi đó
$$ {}_3F_2(-n, a, b; c, 1 + a + b - c - n; 1) = \frac{(c - a)_n (c - b)_n}{(c)_n (c - a - b)_n} . $$ {#eq:hygf-saalschutz}
:::

::: proof
Đặt $e = c - a - b$. Ta viết phép biến đổi Euler (@thm:hygf-pfaff-euler) dưới dạng
$$ (1 - z)^{-e} F(a, b; c; z) = F(c - a, c - b; c; z) $$
và so sánh các hệ số của $z^n$, trước hết với $c \notin \{0, -1, -2, \dots\}$. Hệ số của $z^m$ trong $(1 - z)^{-e}$ là $\frac{(e)_m}{m!}$. Vậy
$$ \sum_{k=0}^{n} \frac{(a)_k (b)_k}{(c)_k \, k!} \cdot \frac{(e)_{n-k}}{(n - k)!} = \frac{(c - a)_n (c - b)_n}{(c)_n \, n!} . $$
Ta có $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$. Nếu đảo ngược thứ tự của $k$ thừa số cuối của $(e)_n$ thì ta được $(e)_n = (e)_{n-k} \, (-1)^k (1 - e - n)_k$. Theo giả thiết, $(e)_n \ne 0$, nên ta có thể chia cho $\frac{(e)_n}{n!}$, và tổng trở thành
$$ \sum_{k=0}^{n} \frac{(-n)_k (a)_k (b)_k}{(c)_k (1 - e - n)_k \, k!} = \frac{(c - a)_n (c - b)_n}{(c)_n (e)_n} . $$
Vì $1 - e - n = 1 + a + b - c - n$, đây là @eq:hygf-saalschutz. Cả hai vế là các hàm hữu tỉ của $c$, nên đẳng thức cũng đúng với $c = -n, -n - 1, \dots$.
:::

Các tham số của tổng thỏa mãn một hệ thức: tổng của hai tham số dưới bằng $1$ cộng với tổng của ba tham số trên. Khi gặp một tổng thuộc loại này, trước hết nên kiểm tra điều kiện đó.

::: example ex:hygf-saalschutz (Một tổng có ba số hạng)
Cho $n = 2$, $a = b = 1$, $c = 3$. Tham số dưới thứ hai là $1 + 1 + 1 - 3 - 2 = -2$. Ba số hạng là $1$, $\frac{(-2) \cdot 1 \cdot 1}{3 \cdot (-2) \cdot 1} = \frac13$ và $\frac{2 \cdot 2 \cdot 2}{12 \cdot 2 \cdot 2} = \frac16$, với tổng $\frac32$. Vế phải là $\frac{(2)_2 (2)_2}{(3)_2 (1)_2} = \frac{36}{24} = \frac32$.
:::

Một trường hợp khác là tổng Dixon. Với $\operatorname{Re}(a - 2b - 2c) > -2$, và nếu không hàm gamma nào ở tử số có cực điểm, ta có
$$ {}_3F_2(a, b, c; 1 + a - b, 1 + a - c; 1) = \frac{\Gamma(1 + \frac a2) \, \Gamma(1 + \frac a2 - b - c) \, \Gamma(1 + a - b) \, \Gamma(1 + a - c)}{\Gamma(1 + a) \, \Gamma(1 + a - b - c) \, \Gamma(1 + \frac a2 - b) \, \Gamma(1 + \frac a2 - c)} . $$ {#eq:hygf-dixon}
Ta không chứng minh công thức này ở đây; xem [@andrewsaskeyroy1999, Chương 2]. @exr:hygf-cubes chứng minh một công thức cho tổng các lập phương của các hệ số nhị thức, là một trường hợp giới hạn.

## Với z nào thì dùng công thức nào?

Các phép thế $z \to 1 - z$ và $z \to \frac1z$ sinh ra một nhóm gồm sáu ánh xạ phân tuyến tính. Các ánh xạ này hoán vị các điểm $0, 1, \infty$. Với mỗi đối số trong sáu đối số, ta có một công thức cho $F$.

| Đối số | Công thức | Điều kiện |
| --- | --- | --- |
| $z$ | chuỗi | |
| $\frac{z}{z - 1}$ | Pfaff, @eq:hygf-pfaff | |
| $1 - z$ | @eq:hygf-connection-one | $c - a - b \notin \mathbb{Z}$ |
| $1 - \frac1z$ | @eq:hygf-connection-one, rồi Pfaff | $c - a - b \notin \mathbb{Z}$ |
| $\frac1z$ | @eq:hygf-connection-infinity | $a - b \notin \mathbb{Z}$ |
| $\frac{1}{1 - z}$ | @eq:hygf-connection-pfaff | $a - b \notin \mathbb{Z}$ |

Tốc độ hội tụ của một chuỗi phụ thuộc vào giá trị tuyệt đối của đối số. Vì vậy ta lấy đối số có giá trị tuyệt đối nhỏ nhất. @fig:hygf-arguments cho thấy các miền. Có phải luôn có một trong sáu đối số có giá trị tuyệt đối nhỏ hơn 1 không? Nếu không có thì $|z| \ge 1$ và $|\frac1z| \ge 1$, nên $|z| = 1$. Tương tự, $|1 - z| = 1$. Khi đó chỉ còn lại hai điểm $e^{\pm i \pi/3}$. Tại hai điểm này, mỗi đối số trong sáu đối số là $e^{i\pi/3}$ hoặc $e^{-i\pi/3}$, và ở gần hai điểm này, cả sáu chuỗi đều hội tụ chậm.

::: figure fig:hygf-arguments {fig=n23-hygf-arguments width=0.85}
Các miền của mặt phẳng trong đó mỗi đối số trong sáu đối số có giá trị tuyệt đối nhỏ nhất. Các biên là các đường tròn $|z| = 1$ và $|z - 1| = 1$ và đường thẳng $\operatorname{Re} z = \frac12$. Cả sáu miền gặp nhau tại các điểm $e^{i \pi/3}$ và $e^{-i\pi/3}$ (các dấu chấm).
:::

Phương trình vi phân giúp ta tại các điểm này. Với $\operatorname{Re} z \le 2$, hàm $F$ chỉnh hình trong đĩa có tâm $\frac z2$ và bán kính $|1 - \frac z2|$, vì điểm kỳ dị hữu hạn duy nhất của $F$ là 1. Với $z = e^{i\pi/3}$, bán kính này là $\frac{\sqrt3}{2}$, còn khoảng cách từ $z$ đến tâm là $\frac12$. Vậy chuỗi Taylor tại $\frac z2$ hội tụ như một cấp số nhân với công bội $\frac{1}{\sqrt3} = 0.577$. Phương trình cho một hệ thức truy hồi đối với các hệ số của chuỗi này. Giá trị và đạo hàm tại $\frac z2$ được tính từ chuỗi tại 0.

::: algorithm alg:hygf-choice (Tính F bằng đối số tốt nhất)
Đầu vào: $a$, $b$, $c$ với $c \notin \{0, -1, -2, \dots\}$, và $z \in \mathbb{C} \setminus [1, \infty)$. Đầu ra: một giá trị gần đúng của $F(a, b; c; z)$.

1. Liệt kê sáu đối số. Bỏ đi những đối số mà điều kiện tương ứng không đúng hoặc gần như không đúng.
2. Lấy đối số có giá trị tuyệt đối nhỏ nhất.
3. Nếu giá trị tuyệt đối này lớn hơn $0.8$, và $z$ gần $e^{\pm i \pi/3}$, hãy dùng chuỗi Taylor tại $\frac z2$.
4. Trong trường hợp còn lại, hãy dùng công thức trong bảng. Cộng các số hạng của mỗi chuỗi cho đến khi một số hạng không làm thay đổi tổng.
:::

Trong gói Go `examples/N23/hypergeometric`, các bước từ 2 đến 4 có dạng sau.

```go file=examples/N23/hypergeometric/hypergeometric.go region=choice
best := all[0]
for _, m := range all[1:] {
    if m.ok && cmplx.Abs(m.arg) < cmplx.Abs(best.arg) {
        best = m
    }
}
if cmplx.Abs(best.arg) > 0.8 && cmplx.Abs(z) < 1.2 && real(z) < 0.8 {
    return Taylor(a, b, c, z/2, z), "Taylor"
}
return best.sum(), best.name
```

Các phép kiểm thử so sánh kết quả với tích phân Euler tại hơn 1400 điểm $z$ và thấy sai số tương đối dưới $2 \cdot 10^{-11}$. Các phép kiểm thử này cũng kiểm tra @eq:hygf-saalschutz bằng phân số chính xác.

::: pitfall pit:hygf-near-integer (Một tham số gần như là số nguyên)
Các điều kiện trong bảng chỉ loại trừ các số nguyên. Trong số học dấu phẩy động, lân cận của một số nguyên cũng gây khó khăn. Cho $c - a - b = \varepsilon$ nhỏ. Khi đó $C_1$ và $C_2$ trong @eq:hygf-connection-one gần bằng $\frac{1}{\varepsilon}$ và $-\frac{1}{\varepsilon}$, nhân với cùng một thừa số. Hai số hạng đều lớn, còn tổng của chúng thì không lớn. Vậy có khoảng $\log_{10} \frac{1}{\varepsilon}$ chữ số bị mất. Với $a = b = \frac12$, $c = 1 + \varepsilon$ và $z = 0.9$, giá trị của hàm gần bằng $1.6413$. Phép tính với độ chính xác kép cho các sai số tương đối $8 \cdot 10^{-12}$ với $\varepsilon = 10^{-4}$, $1.5 \cdot 10^{-7}$ với $\varepsilon = 10^{-8}$, và $1.3 \cdot 10^{-4}$ với $\varepsilon = 10^{-12}$.

Công thức không đưa ra cảnh báo nào. Hãy dùng một đối số khác, hoặc công thức giới hạn @eq:hygf-logarithm cùng với các số hạng tiếp theo của khai triển theo $\varepsilon$, hoặc dùng nhiều chữ số hơn.
:::

::: check chk:hygf-saalschutz
1. Viết $\sum_{n \ge 1} \frac{1}{n^2}$ thành một ${}_3F_2$ tại 1.
2. Nếu mọi điều kiện đều đúng thì @alg:hygf-choice lấy đối số nào với $z = -4$, với $z = 2 + i$, và với $z = 0.9 + 0.1i$?
3. Chỉ ra rằng ${}_3F_2(-n, a, b; c, 1 + a + b - c - n; 1)$ tiến tới $F(a, b; c; 1)$ khi $n \to \infty$, xét trong từng số hạng. Giới hạn của vế phải của @eq:hygf-saalschutz có phải là giá trị trong định lý Gauss không?
:::
