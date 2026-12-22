---
title: Hệ thức truy hồi có thêm một số hạng
source: content/D1-discrete-mathematics/06-recurrence-relations/04-inhomogeneous.md
source_hash: "99e46bec"
translator: agent
reviewed_by: ""
---

Quy tắc tháp Hà Nội $T_n = 2T_{n-1} + 1$ và quy tắc $L_n = L_{n-1} + n$ cho các đường thẳng có thêm một số hạng $f(n)$ không chứa dãy. Một quy tắc như vậy là không thuần nhất. Phương pháp của mục này trước hết tìm một nghiệm, rồi tìm mọi nghiệm khác từ quy tắc thuần nhất.

## Nghiệm riêng

Cho một hệ thức truy hồi tuyến tính @eq:rec-linear, phần thuần nhất của nó là cùng quy tắc đó với $f(n)$ được thay bằng 0. Nó có cùng đa thức đặc trưng.

::: theorem thm:inhomogeneous-solution (Hệ thức truy hồi không thuần nhất)
Cho $(u_n)$ là một nghiệm của một hệ thức truy hồi tuyến tính. Khi đó một dãy $(a_n)$ là một nghiệm khi và chỉ khi $(a_n - u_n)$ là một nghiệm của phần thuần nhất của nó.
:::

::: proof
Viết quy tắc cho $a_n$ và cho $u_n$ rồi trừ đi. Các số hạng $f(n)$ triệt tiêu nhau, và phần còn lại là quy tắc thuần nhất cho $a_n - u_n$. Cũng phép tính đó đọc theo chiều ngược lại chứng minh chiều đảo: nếu $a_n - u_n$ tuân theo quy tắc thuần nhất, thì cộng thêm quy tắc cho $u_n$ ta được quy tắc đầy đủ cho $a_n$.
:::

::: lean thm:inhomogeneous-solution
:::

Một nghiệm $(u_n)$ đơn lẻ được gọi là một nghiệm riêng. Vậy các nghiệm là
$$ a_n = u_n + h_n , $$
trong đó $(h_n)$ chạy qua các nghiệm của phần thuần nhất, mà Mục 2 và Mục 3 đã mô tả. Các giá trị ban đầu xác định các hằng số trong $h_n$ ở bước cuối, sau khi đã tìm được nghiệm riêng.

Làm thế nào để tìm một nghiệm riêng? Với trường hợp thường gặp khi $f(n)$ là một đa thức nhân với một lũy thừa, lý thuyết của Mục 3 cho ta biết nên thử gì.

::: proposition prop:rec-particular (Một nghiệm riêng)
Cho số hạng thêm là $f(n) = Q(n) s^n$, trong đó $Q$ là một đa thức bậc $d$ và $s \ne 0$. Cho $m$ là bội của $s$ như một nghiệm của đa thức đặc trưng $p$, với $m = 0$ khi $p(s) \ne 0$. Khi đó hệ thức truy hồi có một nghiệm riêng dạng $u_n = n^m q(n) s^n$, với một đa thức $q$ bậc không quá $d$.
:::

::: proof
Cho $(a_n)$ là một nghiệm bất kỳ. Quy tắc @eq:rec-linear với $n + k$ thay cho $n$ nói rằng $L_p a$ là dãy $g$ với $g_n = f(n + k) = Q(n + k) s^k \cdot s^n$, một đa thức bậc $d$ nhân với $s^n$. Theo phần 2 của @lem:rec-step, áp dụng $\Delta_s$ cho $g$ làm giảm bậc của đa thức, nên sau $d + 1$ bước ta được dãy không. Theo @lem:rec-peel, dùng $d + 1$ lần,
$$ L_{p(x)(x - s)^{d+1}} \, a = \Delta_s \bigl( \Delta_s ( \cdots \Delta_s (L_p a) \cdots ) \bigr) = 0 , $$
nên $a$ tuân theo $p(x)(x - s)^{d+1}$, trong đó $s$ là một nghiệm bội $m + d + 1$. Theo @thm:repeated-roots-solution, $a_n$ là tổng của $q^*(n) s^n$, với $\deg q^* < m + d + 1$, và của các số hạng $q_j(n) r_j^n$ ứng với các nghiệm khác $r_j$ của $p$, với $\deg q_j$ nhỏ hơn bội của chúng trong $p$. Các số hạng này, và các số hạng $c_i n^i s^n$ của $q^*(n) s^n$ với $i < m$, là nghiệm của phần thuần nhất, lại theo @thm:repeated-roots-solution. Bỏ chúng khỏi $a_n$. Phần còn lại vẫn là một nghiệm, theo @thm:inhomogeneous-solution, và nó có dạng $\sum_{i=m}^{m+d} c_i n^i s^n = n^m q(n) s^n$.
:::

::: lean prop:rec-particular
:::

Trong thực hành, ta thay $n^m q(n) s^n$ với các hệ số chưa biết vào quy tắc, rồi so sánh hai vế. Mệnh đề bảo đảm rằng các phương trình có nghiệm.

## Ví dụ

::: example ex:rec-hanoi-again (Lại tháp Hà Nội)
Với $T_n = 2T_{n-1} + 1$, số hạng thêm là $1 = 1 \cdot 1^n$, với $d = 0$ và $s = 1$. Đa thức đặc trưng $x - 2$ không triệt tiêu tại 1, nên ta thử một hằng số $u_n = c$. Khi đó $c = 2c + 1$ cho $c = -1$. Phần thuần nhất $T_n = 2T_{n-1}$ có các nghiệm $b 2^n$, nên $T_n = b 2^n - 1$, và $T_0 = 0$ cho $b = 1$. Đây lại là @prop:hanoi-moves, lần này tìm được mà không cần đoán.
:::

::: example ex:rec-lines-again (Lại các đường thẳng)
Với $L_n = L_{n-1} + n$, số hạng thêm là $n = n \cdot 1^n$, với $d = 1$ và $s = 1$. Bây giờ 1 là nghiệm của $x - 1$ với $m = 1$, nên ta thử $u_n = n(\alpha n + \beta)$. Quy tắc đòi hỏi
$$ n(\alpha n + \beta) - (n - 1)\bigl(\alpha (n - 1) + \beta\bigr) = \alpha (2n - 1) + \beta = n , $$
nên $2\alpha = 1$ và $\beta - \alpha = 0$, tức là $\alpha = \beta = \frac12$. Các nghiệm thuần nhất là các hằng số, nên $L_n = b + \frac{n(n+1)}{2}$, và $L_0 = 1$ cho $b = 1$, như trong @prop:lines-regions. Nếu ta thử $u_n = \alpha n + \beta$ mà không có nhân tử $n^m$, các phương trình đã không có nghiệm.
:::

::: example ex:rec-exponential-term (Một lũy thừa làm số hạng thêm)
Giải $a_n = 3a_{n-1} + 2^n$ với $a_0 = 0$. Ở đây $s = 2$ không là nghiệm của $x - 3$, nên ta thử $u_n = c 2^n$. Quy tắc đòi hỏi $c 2^n = 3c 2^{n-1} + 2^n$, nên $c = \frac32 c + 1$ và $c = -2$. Do đó $a_n = b 3^n - 2^{n+1}$, và $a_0 = 0$ cho $b = 2$:
$$ a_n = 2 \cdot 3^n - 2^{n+1} . $$
Kiểm tra: $a_1 = 0 + 2 = 2 = 6 - 4$, và $a_2 = 6 + 4 = 10 = 18 - 8$.
:::

Số hạng thêm $2^n$ trong ví dụ cuối là trường hợp $m = 0$. Với quy tắc $a_n = 2a_{n-1} + 2^n$, trong đó 2 là một nghiệm, phép thử $c 2^n$ thất bại, còn $c n 2^n$ thì thành công (@exr:rec-inhomogeneous). Khi $f(n)$ là tổng của nhiều số hạng dạng $Q(n) s^n$, hãy tìm một nghiệm riêng cho mỗi số hạng rồi cộng chúng lại, vì quy tắc là tuyến tính.

::: pitfall pit:rec-constants-first
Chỉ xác định các hằng số của nghiệm thuần nhất sau khi đã cộng nghiệm riêng. Trong @ex:rec-hanoi-again, nếu bạn khớp $b 2^n$ với $T_0 = 0$ trước, bạn được $b = 0$, và khi đó $0 - 1$ không phải là đáp số. Các giá trị ban đầu áp dụng cho toàn bộ nghiệm $u_n + h_n$, không phải cho một phần của nó.
:::

::: check chk:rec-inhomogeneous
1. @prop:rec-particular cho dạng nghiệm riêng nào với $a_n = 5a_{n-1} + 3$? Hãy tìm nó.
2. Nó cho dạng nào với $a_n = a_{n-1} + n^2$, và tại sao phép thử $\alpha n^2 + \beta n + \gamma$ thất bại?
3. Giải $a_n = 2a_{n-1} + 3$ với $a_0 = 1$.
:::
