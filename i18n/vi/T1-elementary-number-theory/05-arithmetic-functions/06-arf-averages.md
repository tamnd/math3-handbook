---
title: Tổng của các hàm số học
source: content/T1-elementary-number-theory/05-arithmetic-functions/06-arf-averages.md
source_hash: "71a87cc9"
translator: agent
reviewed_by: ""
---

Các giá trị của $\tau(n)$ nhảy lung tung (@fig:arf-opening), nhưng tổng của chúng lại đều đặn. Mục này tìm độ lớn của
$$
D(x) = \sum_{n \leq x} \tau(n) \qquad \text{and} \qquad \Phi(x) = \sum_{n \leq x} \varphi(n)
$$
với $x \geq 1$ thực, cùng các chặn tường minh cho sai số. Các tổng chạy qua các số nguyên $n$ với $1 \leq n \leq x$. Công cụ là việc đổi thứ tự lấy tổng và so sánh với một tích phân.

## Bài toán ước

Tổng $D(x)$ đếm các cặp số nguyên dương $(d, e)$ với $de \leq x$: mỗi $n \leq x$ đóng góp $\tau(n)$ cặp với $de = n$. Đó là các điểm nguyên nằm trên hoặc dưới hypebol $de = x$. Ta đếm chúng theo cột. Với một $d \leq x$ cố định, các giá trị có thể của $e$ là $1, \dots, \lfloor x/d \rfloor$. Vậy
$$
D(x) = \sum_{d \leq x} \Big\lfloor \frac{x}{d} \Big\rfloor .
$$
Mà $\lfloor x/d \rfloor$ bằng $x/d$ trừ đi một số trong $[0, 1)$, nên $D(x)$ gần với $x$ nhân tổng điều hòa $H(x) = \sum_{n \leq x} 1/n$.

::: lemma lem:arf-harmonic (Tổng điều hòa)
Với $x \geq 1$ thực, $\ \log x < H(x) \leq 1 + \log x$.
:::

::: proof
Đặt $m = \lfloor x \rfloor$. Vì $1/t$ giảm, $1/n > \int_n^{n+1} dt/t$ với mỗi $n \geq 1$, và $1/n < \int_{n-1}^{n} dt/t$ với $n \geq 2$. Lấy tổng trên $n \leq m$ ta được
$$
H(x) > \int_1^{m+1} \frac{dt}{t} = \log(m + 1) > \log x , \qquad H(x) \leq 1 + \int_1^m \frac{dt}{t} = 1 + \log m \leq 1 + \log x .
$$
:::

::: theorem thm:arf-divisor-sum (Tổng của hàm số ước)
Với $x \geq 1$ thực,
$$
x \log x - x < D(x) \leq x \log x + x .
$$
Vậy trung bình $D(x)/x$ của $\tau(n)$ với $n \leq x$ sai khác $\log x$ ít hơn 1.
:::

::: proof
Viết $\lfloor x/d \rfloor = x/d - \theta_d$ với $0 \leq \theta_d < 1$. Khi đó $D(x) = x H(x) - \sum_{d \leq x} \theta_d$, và tổng các $\theta_d$ nằm trong $[0, x)$. Cùng với @lem:arf-harmonic, $D(x) \leq x H(x) \leq x \log x + x$ và $D(x) > x H(x) - x > x \log x - x$.
:::

Chặn sai số $x$ còn thô. Năm 1849, Dirichlet tìm ra một cách đếm tốt hơn [@dirichlet1849]. Miền $de \leq x$ đối xứng theo $d$ và $e$, và mỗi điểm có $d \leq \sqrt{x}$ hoặc $e \leq \sqrt{x}$. Vậy chỉ cần đếm hai dải gần các trục, rồi trừ đi hình vuông nơi chúng chồng lên nhau, như trong @fig:arf-hyperbola.

::: proposition prop:arf-hyperbola (Phương pháp hyperbol)
Cho $x \geq 1$ và $s = \lfloor \sqrt{x} \rfloor$. Khi đó
$$
D(x) = 2 \sum_{d \leq s} \Big\lfloor \frac{x}{d} \Big\rfloor - s^2 .
$$
:::

::: proof
Gọi $A$ là tập các cặp $(d, e)$ với $de \leq x$ và $d \leq s$, và $B$ là tập các cặp với $e \leq s$. Nếu $d > s$ và $e > s$, thì $d, e \geq s + 1 > \sqrt{x}$ và $de > x$. Vậy mọi cặp đều nằm trong $A$ hoặc trong $B$, và $D(x) = |A| + |B| - |A \cap B|$. Theo cách đếm theo cột, $|A| = \sum_{d \leq s} \lfloor x/d \rfloor$, và $|B| = |A|$ do tính đối xứng. Một cặp với $d, e \leq s$ có $de \leq s^2 \leq x$, nên $A \cap B$ là toàn bộ hình vuông $\{1, \dots, s\}^2$, gồm $s^2$ điểm.
:::

Mẹo đếm này là **phương pháp hyperbol**. Nó tính $D(x)$ trong khoảng $\sqrt{x}$ bước thay vì $x$ bước. Nó cũng cho một ước lượng chặt hơn. Trong tổng trên $d \leq s$, sai số do lấy phần nguyên nhỏ hơn $s \leq \sqrt{x}$, chứ không phải $x$, và với một dạng tinh hơn của @lem:arf-harmonic, Dirichlet thu được
$$
D(x) = x \log x + (2\gamma - 1) x + R(x), \qquad |R(x)| \leq C \sqrt{x} ,
$$
với một hằng số $C$. Ở đây $\gamma = 0.5772\ldots$ là hằng số Euler, giới hạn của $H(x) - \log x$ (@sec:arf-link-limits). @exr:arf-dirichlet-divisor yêu cầu các chi tiết, và @fig:arf-tau-average cho thấy kết quả.

::: figure fig:arf-hyperbola {fig=t1-arf-hyperbola width=0.5}
111 điểm nguyên với $de \leq 30$. Ở đây $s = 5$. Dải $d \leq 5$ (xanh dương và đậm) có $30 + 15 + 10 + 7 + 6 = 68$ điểm, dải $e \leq 5$ (cam và đậm) cũng có 68 điểm, và chúng có chung hình vuông $5 \times 5$ (đậm). Vậy $D(30) = 2 \cdot 68 - 25 = 111$.
:::

::: figure fig:arf-tau-average {fig=t1-arf-tau-average width=0.85}
Đại lượng $(D(x) - x \log x)/x$ với $x \leq 1000$. Theo @thm:arf-divisor-sum, nó nằm giữa $-1$ và 1. Thực ra nó ổn định gần $2\gamma - 1 = 0.1544\ldots$ (nét đứt), và các dao động thu hẹp như $1/\sqrt{x}$.
:::

Có thể làm $R(x)$ nhỏ đến mức nào? Chặn $C\sqrt{x}$ đã được hạ xuống nhiều lần, đến các lũy thừa $x^{\theta}$ với $\theta$ nhỏ hơn $1/3$ một chút. Năm 1916, Hardy chứng minh rằng không có số mũ nào nhỏ hơn $1/4$ dùng được. Số mũ tốt nhất chưa được biết, và việc tìm nó là bài toán ước của Dirichlet. [@hardy2008, Section 18.2] chứng minh ước lượng với $\sqrt{x}$.

## Tổng của hàm Euler

Với $\varphi$, số hạng chính đến từ nghịch đảo Möbius. Ta dùng hai sự kiện từ N1: chuỗi $\sum_{d \geq 1} \mu(d)/d^2$ hội tụ tuyệt đối, và
$$
\sum_{d=1}^{\infty} \frac{\mu(d)}{d^2} = \frac{6}{\pi^2} .
$$
Sự kiện thứ hai suy ra từ $\sum_{m \geq 1} 1/m^2 = \pi^2/6$, một kết quả của Euler. Nhân hai chuỗi hội tụ tuyệt đối và gom các số hạng với $md = n$; hệ số của $1/n^2$ là $\sum_{d \mid n} \mu(d) = \varepsilon(n)$, nên tích bằng 1.

::: proposition prop:arf-phi-sum (Tổng của hàm Euler)
Với $x \geq 1$ thực,
$$
\Big| \Phi(x) - \frac{3}{\pi^2} x^2 \Big| \leq x (2 + \log x) .
$$
:::

::: proof
Theo @prop:arf-phi-mobius, $\varphi(n) = \sum_{de = n} \mu(d) \, e$. Lấy tổng trên $n \leq x$ và gom các số hạng với một $d$ cố định; khi đó $e$ chạy qua $1, \dots, \lfloor x/d \rfloor$:
$$
\Phi(x) = \sum_{d \leq x} \mu(d) \sum_{e \leq x/d} e = \sum_{d \leq x} \mu(d) \, \frac{\lfloor y_d \rfloor (\lfloor y_d \rfloor + 1)}{2}, \qquad y_d = \frac{x}{d} .
$$
Viết $\lfloor y \rfloor = y - \theta$ với $0 \leq \theta < 1$. Khi đó $\lfloor y \rfloor (\lfloor y \rfloor + 1)/2 = y^2/2 + E$ với $E = y(1 - 2\theta)/2 + (\theta^2 - \theta)/2$, nên $|E| \leq y/2 + 1/8 \leq y$ với $y \geq 1$. Do đó
$$
\Phi(x) = \frac{x^2}{2} \sum_{d \leq x} \frac{\mu(d)}{d^2} + E', \qquad |E'| \leq \sum_{d \leq x} \frac{x}{d} \leq x (1 + \log x) ,
$$
theo @lem:arf-harmonic. Cuối cùng, đặt $m = \lfloor x \rfloor$. Phần đuôi thỏa $\big| \sum_{d > m} \mu(d)/d^2 \big| \leq \sum_{d > m} \frac{1}{d(d-1)} = \frac{1}{m} \leq \frac{2}{x}$. Vậy thay tổng riêng bằng $6/\pi^2$ làm thay đổi số hạng chính nhiều nhất là $\frac{x^2}{2} \cdot \frac{2}{x} = x$.
:::

Vậy $\Phi(x)$ bằng $3x^2/\pi^2$ với sai số cỡ $x \log x$, và trung bình của $\varphi(n)/n$ trên $n \leq x$ gần $6/\pi^2$. Sai số thực sự nhỏ hơn nhiều: với $x \leq 1000$, nó luôn nhỏ hơn $0.7x$.

## Các cặp nguyên tố cùng nhau

Xác suất để hai số nguyên nguyên tố cùng nhau là bao nhiêu? Gọi $C(N)$ là số các cặp $(a, b)$ với $1 \leq a, b \leq N$ và $\gcd(a, b) = 1$. Với một $b$ cố định, có $\varphi(b)$ giá trị $a \leq b$ nguyên tố cùng nhau với $b$, và $a = b$ chỉ xảy ra với $b = 1$. Vậy số các cặp với $a \leq b$ là $\Phi(N)$, số các cặp với $a \geq b$ cũng vậy, và chỉ có $(1, 1)$ thuộc cả hai:
$$
C(N) = 2 \Phi(N) - 1 .
$$
Theo @prop:arf-phi-sum, $C(N)/N^2$ sai khác $6/\pi^2 = 0.6079\ldots$ nhiều nhất là $(5 + 2\log N)/N$. Vậy một cặp được chọn ngẫu nhiên từ $\{1, \dots, N\}^2$ nguyên tố cùng nhau với xác suất gần $6/\pi^2$, khoảng 61 phần trăm. @fig:arf-coprime-grid cho thấy trường hợp $N = 40$, với $C(40) = 979$ cặp, tức 61.2 phần trăm.

::: figure fig:arf-coprime-grid {fig=t1-arf-coprime-grid width=0.5}
Một chấm tại mỗi cặp nguyên tố cùng nhau $(a, b)$ với $1 \leq a, b \leq 40$: 979 trong 1600 điểm. Các hàng và cột của số chẵn chỉ giữ lại các số đi cùng lẻ, và đường chéo trống trừ tại $(1, 1)$.
:::

::: check chk:arf-averages
1. Hãy tính $D(10)$ từ bảng của @sec:arf-functions, và tính lại bằng @prop:arf-hyperbola.
2. Hãy kiểm tra các chặn của @thm:arf-divisor-sum tại $x = 10$.
3. Hãy tính $\Phi(10)$ và $C(10)$, và so sánh $C(10)/100$ với $6/\pi^2$.
:::
