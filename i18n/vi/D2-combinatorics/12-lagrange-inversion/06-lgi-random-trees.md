---
title: Cây ngẫu nhiên
source: content/D2-combinatorics/12-lagrange-inversion/06-lgi-random-trees.md
source_hash: "53cc4b6c"
translator: agent
reviewed_by: ""
---

## Kích thước của một cây phả hệ {#sec:lgi-random-trees-link link=P1}

Mục này nối chương với các [[branching-process|quá trình phân nhánh]] của P1 (@def:branching-process). Mỗi thành viên của một gia đình có $\xi$ con, trong đó $\xi$ có phân phối số con $p_k = \mathbb{P}(\xi = k)$, độc lập với mọi thành viên khác. P1 viết $G$ cho hàm sinh xác suất của phân phối số con, còn ta viết $\phi(w) = \sum_k p_k w^k$ cho cùng chuỗi đó, để khớp với phần còn lại của chương. P1 đã hỏi gia đình có tuyệt chủng hay không. Ở đây ta hỏi gia đình lớn đến đâu khi nó tuyệt chủng.

Vẽ gia đình thành một cây, với thành viên đầu tiên là gốc và các con của mỗi thành viên xếp theo thứ tự sinh. Đây là một cây phẳng ngẫu nhiên, **cây Galton-Watson** với phân phối số con $(p_k)$. @fig:lgi-galton-watson cho thấy một cây như vậy với phân phối Poisson có kỳ vọng 1. Một cây phẳng hữu hạn $t$ xuất hiện với xác suất
$$ \mathbb{P}(\text{cây là } t) = \prod_{v} p_{c(v)} , $$ {#eq:lgi-gw-probability}
trong đó $v$ chạy qua các nút của $t$ và $c(v)$ là số con của $v$, vì số con của các thành viên là độc lập.

::: figure fig:lgi-galton-watson {fig=d2-lgi-galton-watson width=1.0}
Một cây Galton-Watson với phân phối số con Poisson có kỳ vọng 1, vẽ theo các thế hệ từ gốc ở trên cùng. Các thế hệ được tô xen kẽ bằng hai màu, và kích thước $Z_0, \dots, Z_6$ của chúng được ghi ở bên trái. Gia đình có 24 thành viên trong 7 thế hệ, và các thành viên của thế hệ cuối không có con.
:::

Tổng số con cháu $N = Z_0 + Z_1 + Z_2 + \dots$ là số nút của cây, có thể bằng $\infty$. Hàm sinh xác suất của nó, lấy tổng trên các cây hữu hạn, là
$$ \mathbb{E}\bigl[x^N ; N < \infty\bigr] = \sum_t \Bigl( \prod_v p_{c(v)} \Bigr) x^{\lvert t \rvert} . $$
Đây là chuỗi $S$ trong chứng minh bằng cây ở @sec:lgi-plane-trees với các trọng số $\phi_k = p_k$, nên nó là nghiệm $T$ của $T = x \, \phi(T)$.

::: theorem thm:lgi-dwass (Công thức Dwass) {lean="none: needs random walks; rests on Lagrange inversion"}
Cho $\xi_1, \xi_2, \dots$ là các biến độc lập có phân phối số con, và cho $S_n = \xi_1 + \dots + \xi_n$. Nếu gia đình bắt đầu với $k \ge 1$ thành viên thì với $n \ge 1$
$$ \mathbb{P}(N = n) = \frac{k}{n} \, \mathbb{P}(S_n = n - k) . $$ {#eq:lgi-dwass}
:::

::: proof
Với $k$ thành viên đầu tiên, gia đình là $k$ cây độc lập, nên $\mathbb{P}(N = n) = [x^n] \, T^k$. Theo @thm:lgi-lagrange-powers, giá trị này là $\frac{k}{n} [w^{n-k}] \, \phi(w)^n$. Hàm sinh xác suất của một tổng các biến độc lập là tích các hàm sinh xác suất của chúng (@thm:pgf-sum-independent), nên $\phi(w)^n$ là hàm sinh xác suất của $S_n$, và hệ số của $w^{n-k}$ trong nó là $\mathbb{P}(S_n = n - k)$.
:::

Công thức có một cách đọc trực tiếp bằng bổ đề vòng. Liệt kê số con theo thứ tự trước. Danh sách này là từ Łukasiewicz của rừng, và theo @prop:lgi-lukasiewicz, có đúng $k$ trong $n$ phép quay của một từ có tổng $n - k$ là từ của rừng. Mọi phép quay có cùng xác suất, nên thừa số $k/n$ là tỉ lệ các từ là rừng.

::: example ex:lgi-borel (Phân phối Poisson)
Cho $\xi$ có phân phối Poisson với kỳ vọng $\lambda$. Khi đó $S_n$ có phân phối Poisson với kỳ vọng $n\lambda$, và với $k = 1$
$$ \mathbb{P}(N = n) = \frac{1}{n} \, e^{-n\lambda} \frac{(n\lambda)^{n-1}}{(n - 1)!} = e^{-n\lambda} \frac{(n\lambda)^{n-1}}{n!} . $$
Đây là [phân phối Borel]{.idx}. Với $\lambda = 1$, nó là $n^{n-1} e^{-n}/n!$, và $n^{n-1}$ là số cây có gốc được gán nhãn. Đây không phải là tình cờ. Theo @eq:lgi-gw-probability, một cây phẳng có $n$ nút có xác suất $e^{-n} \prod_v 1/c(v)!$. Gán cho các nút các nhãn $1, \dots, n$ theo một thứ tự ngẫu nhiên đều và bỏ qua thứ tự của các con. Khi đó mọi cây có gốc được gán nhãn trên $[n]$ có cùng xác suất.
:::

## Trường hợp tới hạn

Cho $p_1 < 1$. P1 đã chứng minh rằng khi đó gia đình tuyệt chủng với xác suất 1 nếu kỳ vọng $\mu$ nhiều nhất là 1. Trong trường hợp tới hạn $\mu = 1$, cây là hữu hạn, nhưng kích thước của nó có đuôi nặng. Với phân phối Poisson có $\lambda = 1$, công thức Stirling của Chương 11 cho
$$ \mathbb{P}(N = n) = \frac{n^{n-1} e^{-n}}{n!} \sim \frac{n^{n-1} e^{-n}}{\sqrt{2\pi n} \, (n/e)^n} = \frac{1}{\sqrt{2\pi}} \, n^{-3/2} . $$
@fig:lgi-progeny cho thấy các giá trị chính xác và dạng này. Cùng thừa số $n^{-3/2}$ xuất hiện với mọi phân phối tới hạn có phương sai hữu hạn $\sigma^2 > 0$ mà không tập trung trên một lưới $d\mathbb{Z}$ với $d > 1$. Theo một định lý giới hạn địa phương, $\mathbb{P}(S_n = n - 1)$ gần với mật độ chuẩn tại kỳ vọng của nó, $1/(\sigma \sqrt{2\pi n})$, và @eq:lgi-dwass chia nó cho $n$:
$$ \mathbb{P}(N = n) \sim \frac{1}{\sigma \sqrt{2\pi}} \, n^{-3/2} . $$ {#eq:lgi-critical}
Vì $\sum_n n \cdot n^{-3/2}$ phân kỳ, kỳ vọng $\mathbb{E}[N]$ là vô hạn, dù $N$ hữu hạn với xác suất 1. Điều này khớp với $\mathbb{E}[Z_n] = 1$ cho mỗi thế hệ của P1.

::: figure fig:lgi-progeny {fig=d2-lgi-progeny width=0.9}
Phân phối của tổng số con cháu với phân phối số con Poisson có kỳ vọng 1, các giá trị $\mathbb{P}(N = n) = n^{n-1} e^{-n}/n!$ trên thang lôgarit, với $n = 1, \dots, 10$ và với khoảng 30 giá trị $n$ lớn hơn đến 200. Đường nét đứt là $n^{-3/2}/\sqrt{2\pi}$. Các điểm tiến dần đến đường thẳng, và tỉ số là $0.92$ với $n = 1$ và trên $0.999$ với $n = 200$.
:::

## Cây ngẫu nhiên đều

Phân phối hình học $p_k = 2^{-k-1}$ có kỳ vọng 1 và phương sai 2. Theo @eq:lgi-gw-probability, một cây phẳng có $n$ nút có xác suất $\prod_v 2^{-c(v) - 1} = 2^{-(n-1) - n}$, như nhau với mọi cây trong $C_{n-1}$ cây. Vậy cây Galton-Watson với phân phối này, với điều kiện $N = n$, là một cây phẳng ngẫu nhiên đều có $n$ nút. Khi đó $\mathbb{P}(N = n) = C_{n-1} \, 2^{1 - 2n} \sim n^{-3/2}/(2\sqrt\pi)$, chính là @eq:lgi-critical với $\sigma = \sqrt2$.

Bổ đề vòng cho một cách lấy mẫu cây Galton-Watson với điều kiện $N = n$, cho mọi phân phối số con. Lấy $\xi_1, \dots, \xi_n$ độc lập có phân phối này, với điều kiện tổng bằng $n - 1$, và biến từ đó thành từ của cây trong số các phép quay của nó. Phân phối có điều kiện của từ không đổi khi quay, và mỗi lớp phép quay chứa một cây. Với phân phối hình học, từ có điều kiện là đều trong số các từ có tổng $n - 1$, và cách lấy mẫu chính là @alg:lgi-random-tree.

Phép kiểm thử của `RandomPlaneTree` so sánh số lá của $200{,}000$ cây ngẫu nhiên có tám nút với phân phối chính xác. Một cây phẳng có tám nút có bảy cạnh, nên theo @def:smb-narayana, số cây như vậy có $j$ lá là số Narayana $N(7, j)$. Các tần suất khớp với $N(7, j)/C_7$ trong phạm vi $0.005$.

::: check chk:lgi-random-trees-link
1. Với phân phối số con $p_0 = p_2 = \frac12$, tìm $\mathbb{P}(N = n)$ bằng @eq:lgi-dwass. Vì sao nó bằng 0 với $n$ chẵn?
2. Tìm $\mathbb{P}(N = 3)$ với phân phối Poisson có $\lambda = 1$, và so sánh với $n^{-3/2}/\sqrt{2\pi}$.
3. Vì sao $\mathbb{E}[N] = 1/(1 - \mu)$ khi $\mu < 1$?
:::
