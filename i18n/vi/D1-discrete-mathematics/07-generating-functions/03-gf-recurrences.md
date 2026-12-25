---
title: Hệ thức truy hồi và phân thức đơn giản
source: content/D1-discrete-mathematics/07-generating-functions/03-gf-recurrences.md
source_hash: "34aa4b92"
translator: agent
reviewed_by: ""
---

Chương 6 giải các hệ thức truy hồi tuyến tính bằng cách đoán nghiệm dạng $r^n$ và một định lý nói rằng mọi nghiệm là tổng của các số hạng như vậy. Hàm sinh tìm ra cùng các nghiệm đó mà không cần đoán. Phương pháp có bốn bước, và bài toán tháp Hà Nội minh họa chúng.

::: example ex:gf-hanoi (Lại tháp Hà Nội)
Số bước thỏa mãn $T_0 = 0$ và $T_n = 2T_{n-1} + 1$ với $n \ge 1$. Đặt $T(x) = \sum_{n \ge 0} T_n x^n$.

1. Nhân quy tắc cho $n$ với $x^n$ và cộng trên mọi $n \ge 1$: $\sum_{n \ge 1} T_n x^n = 2x \sum_{n \ge 1} T_{n-1} x^{n-1} + \sum_{n \ge 1} x^n$.
2. Viết mỗi tổng qua $T(x)$ và các chuỗi đã biết: $T(x) - T_0 = 2x T(x) + \frac{x}{1 - x}$.
3. Giải ra $T(x)$: $T(x) = \frac{x}{(1 - x)(1 - 2x)}$.
4. Tách phân thức thành các phân thức đơn giản và đọc ra các hệ số. Ở đây $x = (1 - x) - (1 - 2x)$, nên
$$ T(x) = \frac{1}{1 - 2x} - \frac{1}{1 - x} = \sum_{n \ge 0} (2^n - 1) x^n , $$
và $T_n = 2^n - 1$, như trong Chương 6.
:::

## Hàm sinh hữu tỉ

Bước 2 áp dụng được cho mọi hệ thức truy hồi tuyến tính hệ số hằng, và nó luôn cho một phân thức của hai đa thức.

::: theorem thm:gf-rational (Hệ thức truy hồi và phân thức)
Cho $k \ge 1$, cho $c_1, \dots, c_k$ là các số, và đặt $Q(x) = 1 - c_1 x - c_2 x^2 - \dots - c_k x^k$. Một dãy $(a_n)$ thỏa mãn
$$ a_n = c_1 a_{n-1} + c_2 a_{n-2} + \dots + c_k a_{n-k} \qquad \text{với mỗi } n \ge k $$
khi và chỉ khi $A(x) Q(x)$ là một đa thức $P(x)$ bậc nhỏ hơn $k$. Khi đó $A(x) = \frac{P(x)}{Q(x)}$, và các hệ số của $P$ đến từ $a_0, \dots, a_{k-1}$.
:::

::: proof
Đặt $a_m = 0$ với $m < 0$. Theo @eq:gf-convolution, hệ số của $x^n$ trong $A(x) Q(x)$ là $a_n - c_1 a_{n-1} - \dots - c_k a_{n-k}$. Hệ số này bằng 0 với mọi $n \ge k$ khi và chỉ khi quy tắc đúng với mọi $n \ge k$, và đó chính là điều kiện để $A(x)Q(x)$ là một đa thức bậc nhỏ hơn $k$. Vì $Q$ có hệ số tự do 1, nó có nghịch đảo (@prop:gf-inverse), và $A = P/Q$. Các hệ số của $P$ là các hệ số của $x^n$ trong $AQ$ với $n < k$, và chúng chỉ dùng $a_0, \dots, a_{n}$.
:::

::: lean thm:gf-rational
:::

Đa thức $Q$ là đa thức đặc trưng của Chương 6 viết theo thứ tự ngược. Đa thức đặc trưng của quy tắc là $\chi(x) = x^k - c_1 x^{k-1} - \dots - c_k$ (@def:recurrence-characteristic-polynomial), và $Q(x) = x^k \chi(1/x)$. Nếu $\chi(x) = (x - r_1)^{m_1} \cdots (x - r_s)^{m_s}$ với các nghiệm phân biệt $r_i$ thì
$$ Q(x) = x^{m_1}\Bigl(\frac{1}{x} - r_1\Bigr)^{m_1} \cdots \, x^{m_s} \Bigl(\frac{1}{x} - r_s\Bigr)^{m_s} = (1 - r_1 x)^{m_1} \cdots (1 - r_s x)^{m_s} , $$
vì $m_1 + \dots + m_s = k$. Vậy các nghiệm của $\chi$ xuất hiện trong $Q$ dưới dạng các nhân tử $1 - r x$. Nếu $c_k \ne 0$ thì không nghiệm nào bằng 0.

## Phân thức đơn giản

Bước 4 dùng một sự kiện từ đại số đa thức. Ở đây ta dùng nó mà không chứng minh; chứng minh cần phép chia đa thức có dư.

::: remark rem:gf-partial-fractions (Phân thức đơn giản)
Cho $Q(x) = (1 - r_1 x)^{m_1} \cdots (1 - r_s x)^{m_s}$ với các số $r_i$ phân biệt và khác 0, và cho $P$ là một đa thức bậc nhỏ hơn $m_1 + \dots + m_s$. Khi đó có các số $b_{ij}$ với
$$ \frac{P(x)}{Q(x)} = \sum_{i=1}^{s} \sum_{j=1}^{m_i} \frac{b_{ij}}{(1 - r_i x)^j} . $$
:::

Để tìm các số $b_{ij}$, nhân hai vế với $Q(x)$ và so sánh hệ số, hoặc thay các giá trị thích hợp của $x$ vào đẳng thức đa thức nhận được. Theo @eq:gf-negative-powers, mỗi phân thức đơn giản có một chuỗi đã biết:
$$ [x^n] \frac{1}{(1 - r x)^j} = \binom{n + j - 1}{j - 1} r^n , $$
và $\binom{n + j - 1}{j - 1}$ là một đa thức theo $n$ bậc $j - 1$. Vậy $a_n$ là tổng của các số hạng $q_i(n) r_i^n$, trong đó $q_i$ là một đa thức bậc nhỏ hơn $m_i$. Đây lại là @thm:distinct-roots-solution và @thm:repeated-roots-solution của Chương 6, giờ không cần đoán và không cần xử lý riêng nghiệm bội.

::: example ex:gf-fibonacci (Các số Fibonacci)
Quy tắc $F_n = F_{n-1} + F_{n-2}$ với $F_0 = 0$ và $F_1 = 1$ cho $Q(x) = 1 - x - x^2$ và $P(x) = F_0 + (F_1 - F_0) x = x$, nên
$$ F(x) = \sum_{n \ge 0} F_n x^n = \frac{x}{1 - x - x^2} . $$ {#eq:gf-fibonacci}
Đa thức đặc trưng $x^2 - x - 1$ có các nghiệm $\phi$ và $\psi$ (@def:golden-ratio), nên $1 - x - x^2 = (1 - \phi x)(1 - \psi x)$. Vì $\phi - \psi = \sqrt{5}$,
$$ \frac{1}{1 - \phi x} - \frac{1}{1 - \psi x} = \frac{(\phi - \psi) x}{(1 - \phi x)(1 - \psi x)} = \sqrt{5} \, F(x) . $$
Theo @eq:gf-geometric, $F_n = (\phi^n - \psi^n)/\sqrt{5}$, chính là công thức Binet (@thm:binet).
:::

::: example ex:gf-repeated-root (Một nghiệm bội)
Cho $a_0 = 1$, $a_1 = 4$ và $a_n = 4a_{n-1} - 4a_{n-2}$ với $n \ge 2$. Ở đây $Q(x) = 1 - 4x + 4x^2 = (1 - 2x)^2$ và $P(x) = a_0 + (a_1 - 4a_0) x = 1$. Vậy $A(x) = \frac{1}{(1 - 2x)^2}$, và theo @eq:gf-negative-powers $a_n = (n + 1) 2^n$. Các số hạng đầu $1, 4, 12, 32$ khớp với quy tắc.
:::

## Quy tắc có thêm một số hạng

Một số hạng thêm $f(n)$ trong quy tắc thêm hàm sinh của $f$ vào phương trình. Nếu chuỗi đó là một phân thức, như với $f(n) = Q(n) s^n$ với một đa thức $Q$, phương pháp vẫn chạy y như cũ.

::: example ex:gf-extra-term (Một số hạng thêm)
Cho $a_0 = 1$ và $a_n = 2a_{n-1} + 3^n$ với $n \ge 1$. Bước 1 và 2 cho $A(x) - 1 = 2x A(x) + \frac{1}{1 - 3x} - 1$, nên
$$ A(x) = \frac{1}{(1 - 2x)(1 - 3x)} = \frac{3}{1 - 3x} - \frac{2}{1 - 2x} , $$
vì $3(1 - 2x) - 2(1 - 3x) = 1$. Vậy $a_n = 3^{n+1} - 2^{n+1}$. Kiểm tra: $a_1 = 9 - 4 = 5 = 2 \cdot 1 + 3$.
:::

## Đổi tiền

Hàm sinh cũng đếm được khi không thấy hệ thức truy hồi nào. Có bao nhiêu cách trả $n$ xu bằng các đồng 1 xu và 2 xu, khi thứ tự các đồng xu không quan trọng? Một cách trả là một cặp $(e_1, e_2)$ số nguyên $e_1, e_2 \ge 0$ với $e_1 + 2e_2 = n$. Các đồng 1 xu cho chuỗi $\sum_{e} x^{e} = \frac{1}{1 - x}$, các đồng 2 xu cho $\sum_e x^{2e} = \frac{1}{1 - x^2}$, và theo ý nghĩa đếm của tích, câu trả lời là
$$ [x^n] \frac{1}{(1 - x)(1 - x^2)} . $$
Ở đây $(1 - x)(1 - x^2) = (1 - x)^2 (1 + x)$, và các phân thức đơn giản là
$$ \frac{1}{(1 - x)^2 (1 + x)} = \frac{1/2}{(1 - x)^2} + \frac{1/4}{1 - x} + \frac{1/4}{1 + x} . $$
Vậy số cách là $\frac{n + 1}{2} + \frac14 + \frac{(-1)^n}{4}$, tức là $\lfloor n/2 \rfloor + 1$. Đếm trực tiếp cũng cho cùng câu trả lời: số $e_2$ các đồng 2 xu chạy từ 0 tới $\lfloor n/2 \rfloor$.

::: proposition prop:gf-change (Đổi tiền)
Cho $v_1, \dots, v_s$ là các số nguyên dương phân biệt. Số cách trả $n$ bằng các đồng xu mệnh giá $v_1, \dots, v_s$, mỗi loại dùng bao nhiêu lần cũng được và không kể thứ tự, là
$$ [x^n] \frac{1}{(1 - x^{v_1}) (1 - x^{v_2}) \cdots (1 - x^{v_s})} . $$
:::

::: proof
Một cách trả là một bộ $(e_1, \dots, e_s)$ số nguyên $e_i \ge 0$, trong đó $e_i$ là số đồng xu mệnh giá $v_i$, với $e_1 v_1 + \dots + e_s v_s = n$. Nhân tử $\frac{1}{1 - x^{v_i}} = \sum_{e \ge 0} x^{e v_i}$ là hàm sinh của các lựa chọn $e_i$, đếm theo giá trị $e_i v_i$ của chúng. Theo @prop:convolution-product, hệ số của $x^n$ trong tích là số các bộ có tổng giá trị bằng $n$.
:::

::: lean prop:gf-change
:::

Với năm loại đồng xu 1, 5, 10, 25 và 50 xu, máy tính nhân năm chuỗi tới $x^{100}$. Nó tìm được 292 cách trả một đô la, và không có đồng 50 xu thì có 242 cách. Hàm `Change` của `examples/D1/partitions` làm việc này, mỗi lần một nhân tử, như Mục 5 giải thích cho các phân hoạch.

::: check chk:gf-recurrences
1. Tìm $Q(x)$ và $P(x)$ của @thm:gf-rational cho $a_n = 3a_{n-1} - 2a_{n-2}$ với $a_0 = 2$ và $a_1 = 3$.
2. Tách $\frac{1}{(1 - x)(1 - 2x)}$ thành các phân thức đơn giản và tìm các hệ số của nó.
3. Có bao nhiêu cách trả 10 xu bằng các đồng 1 xu và 2 xu?
:::
