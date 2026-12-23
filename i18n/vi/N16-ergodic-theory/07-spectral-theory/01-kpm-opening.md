---
title: "Lắng nghe một hệ"
source: content/N16-ergodic-theory/07-spectral-theory/01-kpm-opening.md
source_hash: "dfd4b499"
translator: agent
reviewed_by: ""
---

Cho $s_0, s_1, s_2, \dots$ là một dãy gồm các số $1$ và $-1$. Tương quan của nó ở khoảng cách $n \ge 0$ là
$$ \gamma(n) = \lim_{N \to \infty} \frac1N \sum_{k=0}^{N-1} s_{k+n} s_k , $$ {#eq:kpm-correlation}
nếu giới hạn này tồn tại. Đó là tỉ lệ các vị trí $k$ có $s_{k+n} = s_k$ trừ đi tỉ lệ các vị trí còn lại, và $\gamma(0) = 1$. Các giới hạn cho ba dãy như sau.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| phép quay | $1$ | $-0.5279$ | $0.0557$ | $0.4164$ | $-0.8885$ | $0.6393$ | $-0.1672$ | $-0.3050$ | $0.7771$ |
| đồng xu | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| tính chẵn lẻ | $1$ | $-\frac13$ | $-\frac13$ | $\frac13$ | $-\frac13$ | $0$ | $\frac13$ | $0$ | $-\frac13$ |

*Phép quay.* Đặt $f = 1$ trên $[0, \frac12)$ và $f = -1$ trên $[\frac12, 1)$, khi đó $s_k = f(k\alpha)$. Các điểm $k\alpha$ phân bố đều (@thm:erg-weyl), nên $\gamma(n) = \int_0^1 f(x + n\alpha) f(x) \, dx$. Gọi $\delta$ là khoảng cách từ $n\alpha$ đến số nguyên gần nhất. Tập các $x$ sao cho $x$ và $x + n\alpha$ nằm trong hai nửa khác nhau của đường tròn có độ đo $2\delta$. Vậy $\gamma(n) = 1 - 4\delta$. Giá trị này lớn khi $n = 8$, vì $8\alpha = 4.944$ gần với $5$.

*Đồng xu.* Các số hạng $s_{k+n}$ và $s_k$ độc lập với $n \ge 1$, và @thm:bkh-birkhoff áp dụng cho một phép dịch Bernoulli cho ta $\gamma(n) = 0$ với xác suất $1$.

*Tính chẵn lẻ.* Đây là [[thue-morse-sequence|dãy Thue-Morse]], bắt đầu bằng $1, -1, -1, 1, -1, 1, 1, -1$. Trong cơ số $2$, số $2k$ có cùng số các chữ số một như $k$, và số $2k + 1$ có thêm một chữ số một. Vậy $s_{2k} = s_k$ và $s_{2k+1} = -s_k$. Từ đó @sec:kpm-morse tìm ra một quy tắc cho mọi $\gamma(n)$ dưới dạng phân số.

## Ba độ đo

Hàm $f$ của phép quay có chuỗi Fourier $\sum c_j e_j$ với $c_j = \frac{2}{\pi i j}$ khi $j$ lẻ và $c_j = 0$ khi $j$ chẵn. Chuỗi của $x \mapsto f(x + n\alpha)$ có các hệ số $c_j e^{2\pi i n j\alpha}$. Theo đẳng thức Parseval
$$ \gamma(n) = \sum_{j \text{ lẻ}} \frac{4}{\pi^2 j^2} \, e^{2\pi i n j\alpha} = \int e^{2\pi i n x} \, d\sigma(x) , \qquad \sigma = \sum_{j \text{ lẻ}} \frac{4}{\pi^2 j^2} \, \delta_{j\alpha} . $$ {#eq:kpm-rotation-measure}
Vậy $\sigma$ gồm các khối lượng điểm. Các khối lượng lớn nhất bằng $\frac{4}{\pi^2} = 0.4053$, tại $\alpha$ và $-\alpha$.

Với đồng xu, độ đo này là độ đo Lebesgue, vì $\int e^{2\pi i n x} \, dx = 0$ với $n \ne 0$. Với dãy chẵn lẻ cũng có một độ đo, không có khối lượng điểm và không có mật độ. Nói theo ngôn ngữ âm học, dãy thứ nhất là một hợp âm, dãy thứ hai là nhiễu trắng, và dãy thứ ba không phải là loại nào trong hai loại ấy.

## Câu hỏi của chương

Ba dãy này đến từ các hệ. Với $f \in L^2(\mu)$, các số $\langle U^n f, f \rangle = \int f(T^n x) \overline{f(x)} \, d\mu(x)$ là các tương quan của $f$. Trong một hệ ergodic, @thm:bkh-birkhoff tìm được chúng dọc theo hầu mọi quỹ đạo. @sec:kpm-herglotz chứng tỏ rằng chúng luôn là các hệ số Fourier của một độ đo $\sigma_f$. Độ đo $\sigma_f$ nói gì về hệ? Và nếu hai hệ có cùng toán tử $U$, thì chúng có phải là cùng một hệ không? Ta bắt đầu với câu hỏi thứ hai.

::: check chk:kpm-opening
1. Tìm $\gamma(n)$ cho $1, -1, 1, -1, \dots$ và một độ đo có các hệ số Fourier này.
2. Viết các số hạng $s_8, \dots, s_{15}$ của dãy chẵn lẻ.
3. Một dãy có $\gamma(1) = 1$. Nó có nhất thiết là dãy hằng không?
:::
