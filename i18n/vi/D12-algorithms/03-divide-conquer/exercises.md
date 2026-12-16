---
title: "Bài tập"
source: content/D12-algorithms/03-divide-conquer/exercises.md
source_hash: "7e2b8be8"
translator: agent
reviewed_by: ""
---

::: exercise exr:dac-tree-draw {level=1}
Vẽ ba mức đầu tiên của cây đệ quy của $T(n) = 3T(n/4) + n$ với $n = 4^k$, với kích thước của mỗi nút và tổng của mỗi mức. Mức nào chiếm ưu thế, và bậc của $T(n)$ là gì?
:::

::: exercise exr:dac-exponents {level=1}
Tìm số mũ $p$ của @thm:dac-akra-bazzi và bậc của $T(x)$ với mỗi hệ thức truy hồi. (Đặt $z = 2^{-p}$.)

1. $T(x) = T(x/2) + 2T(x/4) + x$.
2. $T(x) = 4T(x/2) + T(x/4) + x$.
3. $T(x) = 2T(x/2) + 8T(x/4) + x^2$.
:::

::: exercise exr:dac-karatsuba-hand {level=1}
Nhân $1234 \cdot 5678$ bằng phương pháp Karatsuba trong cơ số 10, với một lần tách thành các nửa có hai chữ số và phương pháp ở trường cho ba tích. Kiểm tra kết quả.
:::

::: exercise exr:dac-transform-4 {level=1}
Tính biến đổi của $(2, -1, 0, 1)$ với $\omega = i$, một lần theo định nghĩa và một lần qua hai nửa của @alg:dac-fft.
:::

::: exercise exr:dac-count-run {level=2}
Chạy @alg:dac-count-inversions trên $6, 3, 8, 1, 5, 2, 7, 4$. Viết số đếm của mỗi phép trộn, và kiểm tra tổng bằng cách đếm qua mọi cặp.
:::

::: exercise exr:dac-n-log-n {level=2}
Giải $T(x) = 2T(x/2) + x \ln x$ bằng @thm:dac-akra-bazzi. Sau đó tìm cùng bậc đó từ các tổng của mức của cây đệ quy với $n = 2^k$.
:::

::: exercise exr:dac-closest-line {level=2}
Các điểm $x_1, \dots, x_n$ nằm trên một đường thẳng. Chứng minh rằng một cặp gần nhất là một cặp láng giềng theo thứ tự đã sắp xếp, và do đó việc tìm nó cần $O(n \log n)$ bước. Trong @alg:dac-closest-pair với các điểm trên trục $x$, dải có thể chứa bao nhiêu điểm có $y$ nhiều nhất là $y_p + \delta$?
:::

::: exercise exr:dac-inverse-4 {level=2}
Tìm vectơ $a$ độ dài 4 có biến đổi với $\omega = i$ là $(0, 4, 0, 0)$, bằng @prop:dac-inverse-transform. Sau đó kiểm tra đáp số của bạn bằng định nghĩa.
:::

::: exercise exr:dac-product-values {level=2}
Nhân $A(x) = x^3 + 1$ và $B(x) = x^3 - 1$ qua các giá trị của chúng tại $x = 0, \pm 1, \pm 2, \pm 3$. Chứng minh rằng $x^6 - 1$ có các tích làm các giá trị của nó, và giải thích tại sao không đa thức nào khác có bậc nhiều nhất là 6 có các giá trị đó.
:::

::: exercise exr:dac-akra-power {level=3}
Cho $g(x) = x^c$ với $c \ge 0$ trong chứng minh của @thm:dac-akra-bazzi. Chứng minh rằng $E(x) = d x^c$ với $d = (1 - \sum_i a_i b_i^c)/(c - p)$ nếu $c \ne p$, và $d = \sum_i a_i b_i^p \ln(1/b_i)$ nếu $c = p$. Chứng minh rằng $d > 0$ trong mọi trường hợp, và hoàn tất phép quy nạp của chứng minh với các hằng số này.
:::

::: exercise exr:dac-seven-points {level=3}
1. Sửa dòng 8 của @alg:dac-closest-pair để nó kiểm tra bảy điểm tiếp theo $s_{i+1}, \dots, s_{i+7}$ của dải, hoặc ít hơn ở cuối. Chứng minh rằng thuật toán vẫn đúng.
2. Nhiều điểm có thể có $x = x_m$. Tại sao thuật toán tách theo vị trí $m$ theo thứ tự của $x$, mà không tách thành các điểm có $x < x_m$ và các điểm có $x \ge x_m$?
:::

::: exercise exr:dac-toom-3 {level=3}
Tách hai số có $n$ chữ số thành ba phần, là các hệ số của hai đa thức $a(t)$ và $b(t)$ bậc 2. Tính $c = ab$ từ năm tích $a(0)b(0)$, $a(1)b(1)$, $a(-1)b(-1)$, $a(2)b(2)$ và $a_2 b_2$, tích của các hệ số cao nhất. Viết năm hệ số của $c$ dưới dạng các tổ hợp của các tích này, và chứng minh rằng phương pháp cần $\Theta(n^{\log_3 5})$ bước.
:::

::: exercise exr:dac-padding {level=3}
1. Để nhân hai đa thức bậc nhỏ hơn $n$, @thm:dac-convolution thêm số không cho đủ độ dài là một lũy thừa của 2. Chứng minh rằng $N < 4n$, và rằng việc thêm số không làm chi phí tăng nhiều nhất một hệ số hằng.
2. Với $n = 3^k$, tách các hệ số theo chỉ số của chúng theo môđun 3, và chứng minh rằng phép biến đổi cần $O(n \log n)$ phép toán bằng ba lời gọi độ dài $n/3$.
3. Thêm số không vào $a$ cho đủ độ dài $N$ không cho biến đổi độ dài $n$. Nó cho những giá trị nào?
:::

::: exercise exr:dac-real-transform {level=3}
Cho $a$ là một vectơ thực và $y$ là biến đổi của nó. Chứng minh rằng $y_{n-k} = \overline{y_k}$ với $0 < k < n$. Cho $a$ và $b$ là hai vectơ thực, và gọi $Y$ là biến đổi của $c = a + ib$. Chứng minh rằng biến đổi của $a$ là $(Y_k + \overline{Y_{n-k}})/2$, và tìm biến đổi của $b$. Vậy một phép biến đổi phức cho hai phép biến đổi thực.
:::

::: exercise exr:dac-akra-sum {level=4 source=akra1998}
Akra và Bazzi phát biểu cận của họ với tích phân của @thm:dac-akra-bazzi [@akra1998]. Thư viện của Lean thay vào đó dùng tổng $\sum_{1 \le u < x} g(u)/u^{p+1}$ trên các số nguyên. Chứng minh rằng với $g$ có tăng trưởng đa thức, cả hai dạng cho cùng một bậc tăng trưởng. Sau đó giải $T(x) = T(x/2) + T(x/3) + x^2$ ở cả hai dạng.
:::

::: exercise exr:dac-gauss-split {level=4 source=heideman1984}
J. W. Cooley và J. W. Tukey [@cooley1965] tách một phép biến đổi độ dài $n = r_1 r_2$ thành các phép biến đổi độ dài $r_1$ và $r_2$. M. T. Heideman, D. H. Johnson và C. S. Burrus đã tìm thấy ý tưởng này trong một ghi chép của Gauss từ khoảng năm 1805 [@heideman1984]. Viết $j = j_1 + r_1 j_2$ và $k = k_2 + r_2 k_1$ với $0 \le j_1, k_1 < r_1$ và $0 \le j_2, k_2 < r_2$. Chứng minh rằng $y_k$ suy ra từ $r_1$ phép biến đổi độ dài $r_2$, rồi $n$ phép nhân với các lũy thừa của $\omega$, rồi $r_2$ phép biến đổi độ dài $r_1$. Đếm số phép toán với $n = 12$ khi tính các phép biến đổi nhỏ theo định nghĩa, và so sánh với $144$.
:::

::: exercise exr:dac-binary-carry {level=4 source=karatsuba1962}
Karatsuba và Ofman [@karatsuba1962] nhân các số thực sự, không phải các đa thức. Trong cơ số 2, cho $x = x_1 2^h + x_0$ và $y = y_1 2^h + y_0$ với $x_0, y_0 < 2^h$. Các tổng $x_0 + x_1$ và $y_0 + y_1$ có thể có $h + 1$ bit. Viết $x_0 + x_1 = \alpha 2^h + u$ với $\alpha \in \{0, 1\}$ và $u < 2^h$, và tương tự với $y$. Chứng minh rằng $(x_0 + x_1)(y_0 + y_1)$ cần một tích của các số $h$ bit và $O(h)$ phép toán bit nữa. Suy ra rằng hai số $n$ bit nhân với nhau trong $O(n^{\log_2 3})$ phép toán bit.
:::

::: exercise exr:dac-crossover {level=2 compute=true}
Chạy phép đo hiệu năng `BenchmarkMul` của `examples/D12/divide` cho phương pháp ở trường và cho `Karatsuba` với các kích thước $s = 1$ và $s = 32$ của @alg:dac-karatsuba, trên $n = 16, 32, \dots, 4096$ chữ số trong cơ số $10^4$. Tại $n$ nào phương pháp Karatsuba trở nên nhanh hơn phương pháp ở trường? Tại sao kích thước $s = 1$ chậm như vậy?
:::
