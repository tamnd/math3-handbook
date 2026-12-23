---
title: Bài tập
source: content/D2-combinatorics/12-lagrange-inversion/exercises.md
source_hash: "7d173702"
translator: agent
reviewed_by: ""
---

::: exercise exr:lgi-motzkin-iteration {level=1}
Cho $T = x(1 + T^2)$.

1. Tìm các hệ số của $T$ đến $x^7$ bằng phép lặp @eq:lgi-iteration.
2. Tìm lại chúng bằng @eq:lgi-lagrange, và chứng tỏ rằng $[x^{2m+1}] \, T = C_m$ và $[x^{2m}] \, T = 0$.
3. $T$ đếm những cây phẳng nào?
:::

::: exercise exr:lgi-fuss-small {level=1}
1. Tính $C^{(3)}_n$ với $n \le 5$ và $C^{(4)}_n$ với $n \le 4$ theo @def:lgi-fuss-catalan.
2. Vẽ 3 cây tam phân có 2 nút trong, và 4 cây với $m = 4$ có 2 nút trong.
3. Kiểm tra rằng $C^{(2)}_n = C_n$ và $C^{(1)}_n = 1$. Trường hợp $m = 1$ đếm những cây nào?
:::

::: exercise exr:lgi-rooted-small {level=1}
1. Vẽ 9 cây có gốc được gán nhãn trên $\{1, 2, 3\}$, và kiểm tra $3^{3-1} = 9$.
2. Trong 64 cây có gốc được gán nhãn trên $[4]$, có bao nhiêu cây có gốc 1? Có bao nhiêu cây có gốc với ba con?
3. Tìm bốn hệ số đầu tiên của $T = x e^T$ bằng @eq:lgi-iteration, và so sánh với $n^{n-1}/n!$.
:::

::: exercise exr:lgi-inverses {level=1 compute=true}
Tìm bốn hệ số khác không đầu tiên của nghịch đảo hợp của mỗi chuỗi, bằng @thm:lgi-lagrange-inversion với $\phi(w) = w/F(w)$.

1. $F(w) = \sin w$.
2. $F(w) = \log(1 + w)$. Kiểm tra kết quả với $e^x - 1$.
3. $F(w) = w e^{-w^2}$.
:::

::: exercise exr:lgi-powers {level=2}
Cho $P$ là chuỗi của các cây phẳng, $P = x/(1 - P)$.

1. Tìm $[x^n] \, P^k$ bằng @eq:lgi-powers, và kiểm tra với các hệ số của $P^2$ đến $x^5$.
2. Chứng minh rằng $P - P^2 = x$, nên $P = (1 - \sqrt{1 - 4x})/2$, và tìm lại $[x^n] \, P^k$ với $k = 2$ từ $P^2 = P - x$.
3. Một đường Dyck độ dài $2n$ trở về độ cao 0 tại một số bước của nó. Ghép các đường có đúng $k$ lần trở về với các dãy gồm $k$ cây phẳng, và tìm số lượng của chúng.
:::

::: exercise exr:lgi-leaves {level=2}
1. Dùng @thm:lgi-lagrange-inversion với $\phi(w) = u + w/(1 - w)$ để đếm các cây phẳng có $n$ nút và $j$ lá, trong đó $u$ đánh dấu một lá.
2. Chứng tỏ rằng số đếm là $\frac{1}{n} \binom{n}{j} \binom{n - 2}{j - 1}$ với $n \ge 2$, và nó bằng $N(n - 1, j)$ của @def:smb-narayana.
3. Tìm cùng số đếm đó từ @eq:lgi-degrees bằng cách lấy tổng trên các dãy bậc, với $n = 5$.
:::

::: exercise exr:lgi-forests-count {level=2 compute=true}
1. Liệt kê các rừng trên $\{1, 2, 3\}$ có các gốc đúng là 1 và 2, và kiểm tra $k n^{n-k-1}$ của @thm:lgi-forests.
2. Chứng minh rằng số mọi rừng có gốc trên $[n]$ là $(n + 1)^{n-1}$, bằng cách thêm một đỉnh mới $0$ nối với mọi gốc.
3. Tìm cùng số đó từ chuỗi $e^{T(x)}$ bằng @eq:lgi-burmann.
:::

::: exercise exr:lgi-abel-small {level=2}
1. Kiểm tra @eq:lgi-abel bằng tay với $n = 1$ và $n = 2$.
2. Đặt $a = 1$ và $b = 0$ trong @eq:lgi-abel, và đọc cả hai vế như các số đếm hàm, với $n = 3$.
3. Suy ra đẳng thức Abel thứ hai $\sum_k \binom{n}{k} (k + a)^{k-1}(n - k + b)^{n-k-1} = \frac{a + b}{ab}(n + a + b)^{n-1}$ từ tích $e^{aT} e^{bT} = e^{(a+b)T}$.
:::

::: exercise exr:lgi-degree-counts {level=2}
1. Có bao nhiêu cây phẳng có 10 nút, trong đó 3 nút có hai con, 3 nút có một con và 4 lá?
2. Có bao nhiêu cây được gán nhãn trên $[8]$ có các bậc $3, 3, 2, 2, 1, 1, 1, 1$ theo thứ tự này?
3. Có bao nhiêu cây được gán nhãn trên $[n]$ là đường đi? Kiểm tra câu trả lời của bạn với @eq:lgi-labelled-degrees bằng cách lấy tổng trên các đỉnh bậc 1.
:::

::: exercise exr:lgi-schroeder {level=2 compute=true}
Xét các cây phẳng trong đó mỗi nút không có con hoặc có ít nhất hai con.

1. Chứng tỏ bằng @prop:lgi-lukasiewicz rằng số cây như vậy có $j \ge 2$ lá và $i$ nút khác là $\frac{1}{i + j} \binom{i + j}{i} \binom{j - 2}{i - 1}$.
2. Tính số cây như vậy có $j$ lá với $j \le 6$. Chúng là các số Schröder nhỏ $1, 1, 3, 11, 45, 197$.
:::

::: exercise exr:lgi-cycle-lemma-proof {level=3}
Chứng minh @thm:lgi-lagrange-powers bằng bổ đề vòng và không dùng @thm:lgi-plane-trees-degrees. Nhóm các từ $(c_1, \dots, c_n)$ với trọng số $\phi_{c_1} \cdots \phi_{c_n}$ và tổng $n - k$ thành các lớp phép quay, và đếm các từ của rừng trong mỗi lớp bằng @prop:lgi-lukasiewicz.
:::

::: exercise exr:lgi-residue-powers {level=3}
1. Chứng minh trực tiếp công thức Lagrange-Bürmann @eq:lgi-burmann bằng thặng dư hình thức, như trong chứng minh của @thm:lgi-lagrange-inversion.
2. Chứng minh dạng thứ hai @eq:lgi-burmann-second: $[x^n] \, H(T)/(1 - x\phi'(T)) = [w^n] \, H(w)\phi(w)^n$.
3. Dùng câu 2 để chứng tỏ rằng $\sum_n \binom{2n}{n} x^n = 1/\sqrt{1 - 4x}$.
:::

::: exercise exr:lgi-labelled-proof {level=3}
Chứng minh @thm:lgi-labelled-degrees bằng quy nạp theo $n$. Có một $d_i$ bằng 1, chẳng hạn $d_n = 1$. Bỏ lá $n$, lấy tổng theo đỉnh kề của nó, và dùng hệ thức truy hồi của các hệ số đa thức. So sánh chứng minh này với song ánh của Prüfer trong D1.
:::

::: exercise exr:lgi-dwass-proof {level=3}
1. Chứng minh @thm:lgi-dwass với $k = 1$ bằng bổ đề vòng, không dùng hàm sinh, bằng từ Łukasiewicz của cây phả hệ.
2. Với phân phối số con $p_0 = 1 - p$, $p_2 = p$, tìm $\mathbb{P}(N = 2m + 1)$, và chứng tỏ rằng $\mathbb{P}(N < \infty) = \min\bigl(1, (1 - p)/p\bigr)$ bằng cách lấy tổng chuỗi.
3. Với phân phối Poisson có $\lambda < 1$, chứng tỏ rằng $\mathbb{P}(N = n)$ giảm như $n^{-3/2} (\lambda e^{1 - \lambda})^n$.
:::

::: exercise exr:lgi-lagrange-paper {level=4 source=lagrange1770b}
Năm 1770, Lagrange tìm ra chuỗi của ông để giải phương trình $\alpha - x + \varphi(x) = 0$ tìm một nghiệm $x$ gần $\alpha$. Đọc phần đầu của công trình của ông. Phát biểu lại công thức của ông cho một hàm $\psi(x)$ của nghiệm theo ký hiệu của @thm:lgi-burmann, và áp dụng nó cho phương trình Kepler $u - e \sin u = M$ để tìm $u$ đến bậc $e^3$.
:::

::: exercise exr:lgi-raney {level=4 source=raney1960}
G. N. Raney chứng minh bổ đề vòng và dùng nó để chứng minh công thức của Lagrange. Đọc bài báo của ông, và giải thích các mẫu hợp hàm (functional composition patterns) của ông tương ứng thế nào với các từ Łukasiewicz của chương này. Chứng minh đẳng thức của ông cho chuỗi $B_m(x)$ với $B_m = 1 + x B_m^m$: các lũy thừa $B_m^r$ có các hệ số $\frac{r}{mn + r}\binom{mn + r}{n}$.
:::

::: exercise exr:lgi-gessel {level=4 source=gessel2016}
Bài tổng quan của I. Gessel tập hợp nhiều dạng và nhiều chứng minh của nghịch đảo Lagrange. Đọc phần về công thức nhiều biến. Dùng nó để đếm các cây phẳng có các nút màu đỏ hoặc xanh, trong đó một nút đỏ chỉ có con màu xanh và các con của một nút xanh có thể có màu bất kỳ.
:::

::: exercise exr:lgi-lambert-branches {level=4 source=corless1996}
R. M. Corless và các đồng tác giả đặt tên cho hàm W Lambert và tập hợp các ứng dụng của nó. Đọc các mục của họ về các nhánh và về chuỗi. Chứng minh rằng chuỗi của $W(x)$ tại 0 hội tụ với $\lvert x \rvert < 1/e$, và tìm chuỗi của $W$ gần điểm rẽ nhánh $x = -1/e$ theo lũy thừa của $p = \sqrt{2(ex + 1)}$ đến $p^3$.
:::

::: exercise exr:lgi-progeny {level=4 source=dwass1969}
Đọc bài báo của Dwass và bài báo năm 1949 của Otter [@otter1949]. Chứng minh @eq:lgi-critical cho một phân phối số con tới hạn có phương sai hữu hạn $\sigma^2 > 0$ mà không tập trung trên một lưới $d\mathbb{Z}$ với $d > 1$, từ định lý giới hạn địa phương. Sau đó chứng tỏ rằng một quá trình siêu tới hạn có $p_0 > 0$, với điều kiện tuyệt chủng, là một quá trình dưới tới hạn với hàm sinh xác suất của số con $\phi(qw)/q$, trong đó $q$ là xác suất tuyệt chủng.
:::
