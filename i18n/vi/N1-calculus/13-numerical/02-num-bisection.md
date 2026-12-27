---
title: Phương pháp chia đôi và tốc độ hội tụ
source: content/N1-calculus/13-numerical/02-num-bisection.md
source_hash: "37549304"
translator: agent
reviewed_by: ""
---

Chương 6 đã tìm nghiệm $p = 1.3247\ldots$ của $f(x) = x^3 - x - 1$ bằng phương pháp chia đôi trên $[1, 2]$: 20 bước của @alg:bisection cho một khoảng có độ dài $2^{-20} < 10^{-6}$. Trong @fig:num-digits, sai số của các trung điểm không giảm một cách đều đặn: trung điểm sau 10 bước gần $p$ hơn trung điểm sau 11 bước. Cận thì giảm một cách đều đặn.

::: proposition prop:bisection-rate (Tốc độ của phương pháp chia đôi)
Cho $f$ liên tục trên $[a, b]$ với $f(a) < 0 < f(b)$, và gọi $m_n$ là trung điểm của khoảng $[a_n, b_n]$ mà @alg:bisection có sau $n$ lần chia đôi, với $[a_0, b_0] = [a, b]$. Khi đó có một nghiệm $p$ của $f$ trong $[a, b]$ với
$$ \lvert m_n - p \rvert \le \frac{b - a}{2^{n+1}} \qquad \text{với mọi } n \ge 0 . $$ {#eq:num-bisection-rate}
:::

::: proof
Các khoảng lồng nhau, $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$, và $b_n - a_n = (b - a)/2^n$. Chứng minh của @thm:intermediate-value cho thấy chúng có một điểm chung $p$ và $f(p) = 0$. Vì $p$ và $m_n$ đều nằm trong $[a_n, b_n]$ và $m_n$ là trung điểm của khoảng này, $\lvert m_n - p \rvert \le (b_n - a_n)/2 = (b - a)/2^{n+1}$.
:::

::: lean prop:bisection-rate
:::

Cận $B_n = (b - a)/2^{n+1}$ thỏa mãn $B_{n+1} = B_n/2$. Một cận co lại theo một hệ số cố định ở mỗi bước là tốc độ chậm nhất còn có ích trong thực hành. Định nghĩa sau đặt tên cho các tốc độ như vậy, với $e_n = x_n - p$ là sai số của số hạng thứ $n$.

::: definition def:order-of-convergence (Bậc hội tụ)
Cho $x_n \to p$ và $e_n = x_n - p$. Dãy có **bậc hội tụ** $q \ge 1$ nếu có một hằng số $C > 0$ và một chỉ số $N$ với
$$ \lvert e_{n+1} \rvert \le C \lvert e_n \rvert^q \qquad \text{với mọi } n \ge N , $$ {#eq:num-order}
trong đó với $q = 1$ ta đòi hỏi $C < 1$. Bậc 1 là **hội tụ tuyến tính** với tỉ số $C$, và bậc 2 là **hội tụ bậc hai**.
:::

::: lean def:order-of-convergence
:::

::: example ex:num-orders (Các bậc hội tụ)
1. $x_n = 2^{-n}$ dần tới $0$ với $e_{n+1} = e_n/2$: tuyến tính, với tỉ số $\tfrac12$. Các cận $B_n$ của phương pháp chia đôi cũng như vậy.
2. $x_n = 2^{-2^n}$ dần tới 0 với $e_{n+1} = 2^{-2^{n+1}} = e_n^2$: bậc hai, với $C = 1$. Số chữ số nhị phân đúng tăng gấp đôi ở mỗi bước.
3. Một phản ví dụ: $x_n = 1/n$ dần tới 0, nhưng $e_{n+1}/e_n = n/(n+1) \to 1$, nên không có $C < 1$ nào đúng với mọi $n$ lớn. Sự hội tụ chậm hơn tuyến tính.
:::

Đặt $d_n = -\log_{10} \lvert e_n \rvert$ là số chữ số thập phân đúng. Lấy $-\log_{10}$ hai vế của @eq:num-order ta được
$$ d_{n+1} \ge q \, d_n - \log_{10} C . $$ {#eq:num-digits}
Với $q = 1$, mỗi bước thêm ít nhất $-\log_{10} C > 0$ chữ số: $\log_{10} 2 \approx 0.30$ chữ số với tỉ số $\tfrac12$ của phương pháp chia đôi, tức khoảng $3.3$ bước cho mỗi chữ số thập phân. Với $q = 2$, mỗi bước xấp xỉ nhân đôi số chữ số.

Cận của phương pháp chia đôi đúng ngay từ bước đầu tiên, với mọi hàm $f$ liên tục có đổi dấu; các phương pháp nhanh hơn ở các mục sau không có tính chất này. Gần nghiệm, giá trị tính được của $f(m)$ nhỏ, và sai số làm tròn của nó có thể lớn hơn chính giá trị đó, nên dấu tính được có thể sai. Mệnh đề sau cho thấy điều gì vẫn còn đúng.

::: proposition prop:num-bisection-rounding (Phương pháp chia đôi với một hàm tính được)
Cho $f$ liên tục trên $[a, b]$, và cho $F$ là một hàm trên $[a, b]$ với $\lvert F(x) - f(x) \rvert \le \eta$ với mọi $x$; hãy hình dung $F$ là chương trình tính $f$. Chạy @alg:bisection với dấu của $F$ thay cho dấu của $f$, bắt đầu từ $F(a) < 0 < F(b)$, và gọi $[a_n, b_n]$ là khoảng của thuật toán sau $n$ bước.

1. Có một điểm $c \in [a_n, b_n]$ với $\lvert f(c) \rvert \le \eta$.
2. Nếu thêm vào đó $f(a) < 0 < f(b)$, và $f$ khả vi trên $(a, b)$ với $\lvert f'(x) \rvert \ge \mu > 0$ với mọi $x$, thì $f$ có đúng một nghiệm $p$ trong $[a, b]$, và trung điểm $m_n$ của $[a_n, b_n]$ thỏa mãn
$$ \lvert m_n - p \rvert \le \frac{b - a}{2^{n+1}} + \frac{\eta}{\mu} . $$ {#eq:num-bisection-computed}
:::

::: proof
1. Vòng lặp giữ $F(a_n) < 0 \le F(b_n)$. Vậy $f(a_n) < F(a_n) + \eta < \eta$ và $f(b_n) \ge F(b_n) - \eta \ge -\eta$. Nếu $\lvert f(a_n) \rvert \le \eta$, lấy $c = a_n$; nếu $\lvert f(b_n) \rvert \le \eta$, lấy $c = b_n$. Trong trường hợp còn lại, $f(a_n) < -\eta$ và $f(b_n) > \eta$, và @thm:intermediate-value cho một điểm $c \in [a_n, b_n]$ với $f(c) = 0$.
2. @thm:intermediate-value cho một nghiệm $p$. Với $x < y$ trong $[a, b]$, định lý giá trị trung bình (@thm:mean-value) cho một điểm $\xi$ nằm giữa chúng với $\lvert f(y) - f(x) \rvert = \lvert f'(\xi) \rvert (y - x) \ge \mu (y - x)$. Vậy $f$ là đơn ánh, và $p$ là nghiệm duy nhất của nó. Với điểm $c$ của phần 1,
$$ \mu \lvert c - p \rvert \le \lvert f(c) - f(p) \rvert = \lvert f(c) \rvert \le \eta , $$
nên $\lvert c - p \rvert \le \eta/\mu$. Vì $c$ và $m_n$ nằm trong $[a_n, b_n]$, $\lvert m_n - c \rvert \le (b - a)/2^{n+1}$, và bất đẳng thức tam giác cho cận cần tìm.
:::

::: lean prop:num-bisection-rounding
:::

Vậy phương pháp chia đôi có làm tròn tìm được nghiệm với sai số $\eta/\mu$, và không tốt hơn. Với $f(x) = x^3 - x - 1$ trên $[1, 2]$, ta có $f'(x) = 3x^2 - 1 \ge 2$, nên $\mu = 2$. Đếm các lần làm tròn trong bốn phép toán của `x*x*x - x - 1` cho cận $\eta = 30u < 4 \cdot 10^{-15}$, với đơn vị làm tròn $u = 2^{-53}$ của @prop:num-rounding; một phép thử tại nhiều điểm của $[1, 2]$ tìm thấy các sai số lên tới khoảng $11.5u$. Vậy các trung điểm tiến tới cách $p$ không quá $2 \cdot 10^{-15}$, và các bước tiếp theo không cải thiện cận này. Mọi phương pháp chỉ thấy các giá trị tính được của $f$ đều có cùng giới hạn này.

Nếu $f'$ nhỏ gần nghiệm thì $\eta/\mu$ lớn: đồ thị phẳng, và nhiều điểm có giá trị nhỏ hơn sai số làm tròn. Một nghiệm kép, với $f(p) = f'(p) = 0$, là trường hợp xấu nhất (@exr:num-double-root).

::: pitfall pit:num-tolerance (Một dung sai nhỏ hơn khoảng cách giữa các số dấu phẩy động)
Một vòng lặp dừng khi $b - a \le 10^{-20}$ không bao giờ dừng với một nghiệm gần $1.3$. Các số dấu phẩy động ở đó cách nhau $2^{-52} \approx 2.2 \cdot 10^{-16}$, nên sau khoảng 52 bước, $a$ và $b$ là hai số kề nhau, và trung điểm tính được bằng $a$ hoặc $b$. Một vòng lặp an toàn đếm số bước của nó, như @eq:int-bisection-steps, hoặc dừng khi trung điểm bằng một đầu mút.
:::

::: check chk:num-bisection
1. Cần bao nhiêu bước chia đôi để cận @eq:num-bisection-rate nhỏ hơn $10^{-9}$ trên $[1, 2]$?
2. Một dãy thỏa mãn $\lvert e_{n+1} \rvert \le 10 \lvert e_n \rvert^2$ và $\lvert e_0 \rvert = 10^{-2}$. Hãy chặn $\lvert e_3 \rvert$.
3. Dãy $x_n = 3^{-n^2}$ có hội tụ tuyến tính về 0 không? Có hội tụ bậc hai không?
:::
