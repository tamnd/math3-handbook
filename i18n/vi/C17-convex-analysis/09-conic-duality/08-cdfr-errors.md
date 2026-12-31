---
title: "Số lớn và sai số nhỏ"
source: content/C17-convex-analysis/09-conic-duality/08-cdfr-errors.md
source_hash: "cc1ba375"
translator: agent
reviewed_by: ""
---

Với một quy hoạch tuyến tính có dữ liệu nguyên, @sec:lpcx-bits chặn số chữ số của một đỉnh bằng một đa thức theo kích thước của dữ liệu. Với các hệ nửa xác định, không có chặn như vậy, và sai số của một nghiệm xấp xỉ có thể giảm chậm hơn nhiều so với phần dư. Mục này đưa ra một ví dụ cho mỗi điều đó, và phát biểu những gì đã biết về chi phí của việc quyết định tính chấp nhận được.

::: example ex:cdfr-doubly-exponential (Nghiệm có kích thước mũ kép)
Với $n \ge 2$, xét hệ
$$ x_1 - 2 \ge 0 , \qquad \begin{bmatrix} 1 & x_k \\ x_k & x_{k+1} \end{bmatrix} \succeq 0 \quad (k = 1, \dots, n - 1) . $$
Ràng buộc $2 \times 2$ đúng khi và chỉ khi $x_{k+1} \ge x_k^2$. Bằng quy nạp, $x_k \ge 2^{2^{k-1}}$, vì $x_{k+1} \ge x_k^2 \ge \big( 2^{2^{k-1}} \big)^2 = 2^{2^k}$. Với $n = 5$, nghiệm nhỏ nhất là $(2, 4, 16, 256, 65536)$. Tất cả các ràng buộc cùng nhau tạo thành một ràng buộc nửa xác định khối chéo, với dữ liệu nguyên $0$, $1$ và $-2$, có cỡ $2n - 1$. Nhưng mọi nghiệm đều có $x_n \ge 2^{2^{n-1}}$, nên viết $x_n$ ở hệ nhị phân cần nhiều hơn $2^{n-1}$ chữ số.
:::

Tarasov và Vyalyi nhắc lại rằng một quy hoạch nửa xác định chấp nhận được có thể chỉ có các nghiệm có kích thước mũ kép, và một quy hoạch vô nghiệm có thể có khoảng cách đến tính chấp nhận được nhỏ cỡ mũ kép [@tarasovvyalyi2008, Introduction]. Vì vậy, nói chung một phương pháp chạy trong thời gian đa thức không thể viết ra một nghiệm. Điều này không loại trừ một phương pháp quyết định tính chấp nhận được trong thời gian đa thức.

Khó khăn thứ hai là sai số. Với một [[polyhedron-convex|tập đa diện]], chặn Hoffman (@thm:lpcx-hoffman) làm cho khoảng cách đến tập nghiệm nhiều nhất bằng một hằng số nhân với phần dư. Với các hệ nửa xác định, bậc kỳ dị $d$ của @def:cdfr-singularity-degree đi vào số mũ.

::: theorem thm:cdfr-sturm (Chặn sai số Sturm, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Giả sử hệ $A X = b$, $X \succeq 0$ trong $\mathbb{S}^n$ có nghiệm, gọi $\mathcal{S}$ là tập nghiệm của nó, $V = \{ X : A X = b \}$, và gọi $d$ là bậc kỳ dị của hệ. Với mỗi tập compact $U \subseteq \mathbb{S}^n$, tồn tại $\kappa > 0$ sao cho
$$ \operatorname{dist}(X, \mathcal{S}) \le \kappa \, \big( \operatorname{dist}(X, \mathbb{S}^n_+)^{2^{-d}} + \operatorname{dist}(X, V)^{2^{-d}} \big) \quad \text{với mọi } X \in U . $$
:::

Định lý này được phát biểu theo [@drusvyatskiywolkowicz2017, Theorem 4.5.1]. Hai tác giả đó trình bày nó theo [@sturm2000, Section 4]. Nó không được chứng minh ở đây. Với $d = 0$, số mũ bằng $1$, như trong chặn Hoffman. Ví dụ tiếp theo cho thấy không thể tăng số mũ $2^{-d}$ khi $d = 2$.

::: example ex:cdfr-sturm-exponent (Số mũ khi bậc kỳ dị bằng hai)
Lấy hệ của @ex:cdfr-two-steps, có bậc kỳ dị $2$ và tập nghiệm $\{ t E_{22} : t \ge 0 \}$. Với $0 < \varepsilon < 1$, đặt
$$ X_\varepsilon = \begin{bmatrix} \varepsilon & \frac12 \varepsilon^{1/2} & 0 \\ \frac12 \varepsilon^{1/2} & 1 & \frac12 \varepsilon^{1/4} \\ 0 & \frac12 \varepsilon^{1/4} & \varepsilon^{1/2} \end{bmatrix} . $$
Các định thức con chính đầu là $\varepsilon$, $\frac34 \varepsilon$ và $\det X_\varepsilon = \frac34 \varepsilon^{3/2} - \frac14 \varepsilon^{3/2} = \frac12 \varepsilon^{3/2}$, tất cả đều dương. Vậy $X_\varepsilon \succ 0$ và $\operatorname{dist}(X_\varepsilon, \mathbb{S}^3_+) = 0$. Phần dư là $A X_\varepsilon - b = (\varepsilon, \varepsilon^{1/2} - 2 \cdot \frac12 \varepsilon^{1/2}) = (\varepsilon, 0)$. Các ma trận $A_1 = E_{11}$ và $A_2 = E_{33} - E_{12} - E_{21}$ trực giao với nhau và $\lVert A_1 \rVert = 1$, nên $\operatorname{dist}(X_\varepsilon, V) = \varepsilon$. Mọi nghiệm $t E_{22}$ đều có phần tử $0$ tại $(2, 3)$ và $(3, 2)$, nên
$$ \operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge \Big( 2 \cdot \tfrac14 \varepsilon^{1/2} \Big)^{1/2} = \frac{\varepsilon^{1/4}}{\sqrt 2} . $$
Một chặn $\kappa \, \varepsilon^{q}$ với $q > \frac14$ không còn đúng khi $\varepsilon$ nhỏ. Với $\varepsilon = s^4$, $s$ hữu tỉ, ma trận là hữu tỉ, và `TestSturmExample` kiểm tra chính xác các số này.
:::

Đã biết các chặn trên cho chi phí của việc quyết định tính chấp nhận được. Với $A(x) = A_0 + x_1 A_1 + \dots + x_n A_n$, trong đó các ma trận đối xứng có cỡ $m \times m$, Porkolab và Khachiyan đã chứng minh rằng tính rỗng của $\{ x \in \mathbb{R}^n : A(x) \succeq 0 \}$ có thể được quyết định trong thời gian $O(n m^4) + m^{O(\min \{ n, m^2 \})}$ [@porkolabkhachiyan1997], như Henrion, Naldi và Safey El Din đã phát biểu [@henrionnaldisafeyeldin2016, Section 1]. Thời gian này là đa thức theo $m$ khi $n$ cố định, và tuyến tính theo $n$ khi $m$ cố định. Năm 2005, Tarasov và Vyalyi gọi độ phức tạp của bài toán quyết định tính chấp nhận được với dữ liệu hữu tỉ tổng quát là một bài toán mở chính [@tarasovvyalyi2008, Section 5]. @cor:cdfr-infeasibility-certificate không giải quyết nó: hệ quả này biến tính vô nghiệm thành tính chấp nhận được của một hệ nửa xác định khác có kích thước đa thức, và các nghiệm của hệ đó lại có thể rất lớn.

::: check chk:cdfr-errors
1. Với $n = 4$, hãy đưa ra nghiệm nhỏ nhất của hệ trong @ex:cdfr-doubly-exponential, và số chữ số nhị phân của $x_4$.
2. Với $\varepsilon = \frac{1}{16}$, hãy viết $X_\varepsilon$ và tính $\det X_\varepsilon$.
3. Với một hệ có bậc kỳ dị $1$, @thm:cdfr-sturm cho số mũ nào?
:::
