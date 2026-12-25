---
title: Bán kính hội tụ
source: content/D2-combinatorics/11-coefficient-asymptotics/02-acf-radius.md
source_hash: "1aea0d46"
translator: agent
reviewed_by: ""
---

## Tốc độ tăng và bán kính {#sec:acf-radius-link link=N1}

Mục này nối chương với các [[power-series|chuỗi lũy thừa]] của N1, và các mục sơ cấp của chương chỉ dùng các phát biểu của nó. Một chuỗi lũy thừa hình thức $A(x) = \sum a_n x^n$ của D1 không có giá trị tại một điểm. Nếu các hệ số của nó không tăng quá nhanh, chuỗi hội tụ với $z$ phức nhỏ, và $A(z)$ là một hàm. N1 đã tìm nơi nó hội tụ bằng [[radius-of-convergence|bán kính hội tụ]] và [[limit-superior|giới hạn trên]]. Theo ngôn ngữ của @def:acf-growth-rate, tốc độ tăng $K$ của $(a_n)$ là $\limsup \lvert a_n \rvert^{1/n}$, và @thm:cauchy-hadamard của N1 được phát biểu như sau.

::: theorem thm:acf-growth-radius (Tốc độ tăng và bán kính) {lean="none: thư viện này chỉ có kết quả cho dãy số thực và tốc độ tăng hữu hạn"}
Cho $(a_n)$ có tốc độ tăng mũ $K$. Khi đó chuỗi $\sum a_n z^n$ hội tụ tuyệt đối với các số phức $z$ thỏa mãn $\lvert z \rvert < 1/K$, và nó phân kỳ khi $\lvert z \rvert > 1/K$, với $1/0 = \infty$ và $1/\infty = 0$. Vậy bán kính hội tụ của nó là $R = 1/K$.
:::

::: proof
Chứng minh của @thm:cauchy-hadamard dùng được cho $z$ phức mà không cần thay đổi. Cho $\lvert z \rvert < 1/K$ và chọn $q$ với $K \lvert z \rvert < q < 1$. Khi đó $\varepsilon = q/\lvert z \rvert - K > 0$, và điều kiện 1 của @def:acf-growth-rate cho $\lvert a_n z^n \rvert \le q^n$ với $n$ lớn, nên chuỗi hội tụ tuyệt đối khi so sánh với $\sum q^n$. Cho $\lvert z \rvert > 1/K$. Khi đó điều kiện 2 cho $\lvert a_n z^n \rvert \ge 1$ với vô hạn $n$, các số hạng không dần tới 0, và chuỗi phân kỳ.
:::

Vậy tốc độ tăng và bán kính là cùng một thông tin: $K = 1/R$. Một số đếm với $R > 0$ tăng nhiều nhất theo hàm mũ, và hàm sinh của nó là một hàm trên đĩa mở $\lvert z \rvert < R$. Bên trong đĩa, các phép toán trên chuỗi hình thức của D1 trùng với các phép toán trên hàm. Tổng, tích, thương cho một chuỗi với $A(0) \ne 0$ và hợp $A(B(z))$ với $B(0) = 0$ được tính từng hệ số ở cả hai phía, và các chuỗi hội tụ tuyệt đối ở nơi cả hai nhân tử hội tụ tuyệt đối. Ví dụ, chuỗi hình thức $1/(2 - e^x)$ của Chương 8 là hàm $1/(2 - e^z)$ gần 0.

## Điểm kỳ dị gần nhất

Bán kính là khoảng cách từ 0 tới điểm kỳ dị gần nhất. Phát biểu chính xác cần các hàm giải tích của giải tích phức, mà tập N5 phát triển. Một hàm $f$ của một biến phức là giải tích trên một tập mở $U$ khi nó có đạo hàm phức tại mỗi điểm của $U$. Tổng, tích, thương với mẫu số khác không và hợp của các hàm giải tích là giải tích, và $e^z$, $\sin z$ và các đa thức cũng vậy. Ta dùng hai sự kiện từ N5 mà không chứng minh.

1. Một chuỗi lũy thừa với bán kính $R > 0$ là giải tích trên đĩa $\lvert z \rvert < R$.
2. Nếu $f$ giải tích trên một đĩa $\lvert z \rvert < \rho$, thì chuỗi Taylor của nó tại 0 hội tụ tới $f$ trên toàn bộ đĩa, nên nó có bán kính ít nhất là $\rho$.

Sự kiện thứ hai là điều bất ngờ. Chuỗi Taylor của $1/(1 + x^2)$ tại 0 có bán kính 1, mặc dù hàm trơn trên trục thực, và lý do là cặp điểm $\pm i$ nơi nó không xác định. Với các hàm thực không có quy tắc nào như vậy. Với các hàm giải tích, đĩa hội tụ lớn dần cho tới khi nó gặp một điểm nơi $f$ không thể được định nghĩa như một hàm giải tích. Vậy nếu $A(z)$ giải tích khi $\lvert z \rvert < \rho$ và không thể mở rộng thành một hàm giải tích trên bất kỳ đĩa nào lớn hơn, thì $R = \rho$, và tốc độ tăng của các hệ số là $1/\rho$. Hàm $1/(2 - e^z)$ giải tích trừ những nơi $e^z = 2$, tại các điểm $\log 2 + 2\pi i k$ của @fig:acf-opening, và điểm gần nhất là $\log 2$. Vậy các phân hoạch tập hợp có thứ tự có tốc độ tăng $1/\log 2 \approx 1.4427$ cho $a_n / n!$.

Với một chuỗi có các hệ số không âm, trục thực là đủ để định vị một điểm kỳ dị gần nhất.

::: theorem thm:acf-pringsheim (Vivanti và Pringsheim) {lean="none: not in Mathlib; needs the Taylor expansion of the sum at an inner point"}
Cho $a_n \ge 0$ với mọi $n$, và cho $\sum a_n z^n$ có bán kính $R$ với $0 < R < \infty$. Khi đó hàm $A(z)$ không thể mở rộng thành một hàm giải tích trên bất kỳ đĩa nào quanh điểm $z = R$.
:::

Ta phát biểu định lý mà không chứng minh. G. Vivanti và A. Pringsheim tìm ra nó trong những năm 1890, và [@flajolet2009, Section IV.3] có một chứng minh. Ý tưởng là $\lvert A(z) \rvert \le A(\lvert z \rvert)$ với các hệ số không âm, nên điểm thực dương là điểm tệ nhất của mỗi đường tròn. Với một số đếm, định lý nói rằng ta nhìn vào nửa trục thực dương trước: nếu $A(r)$ hữu hạn khi $0 < r < \rho$ và dần tới $\infty$ khi $r \to \rho$, thì $R = \rho$. Chuỗi Catalan $(1 - \sqrt{1 - 4z})/(2z)$ có giá trị 2 tại $r = 1/4$, là hữu hạn, nhưng căn bậc hai không thể mở rộng qua $1/4$ như một hàm giải tích, và $R = 1/4$.

Định lý không loại trừ các điểm kỳ dị khác trên đường tròn $\lvert z \rvert = R$. Chuỗi $1/(1 - z^2)$ có hai điểm như vậy, tại $1$ và $-1$, và các hệ số $1, 0, 1, 0, \dots$ của nó cho thấy hiệu ứng: các điểm kỳ dị trên đường tròn giao thoa, và các hệ số dao động. Đây là lý do các mục sau cần mặt phẳng phức ngay cả với các số đếm có hệ số dương.

::: check chk:acf-radius-link
1. Tìm bán kính của $\sum C_n z^n$ và của $\sum z^n / n!$ từ tốc độ tăng của các hệ số.
2. Hàm $1/(1 - z - z^2)$ không giải tích ở đâu? Tìm bán kính của nó và kiểm tra bằng tốc độ tăng của các số Fibonacci.
3. Tìm bán kính của chuỗi của $\exp\bigl(z/(1 - z)\bigr)$ bằng @thm:acf-pringsheim.
:::
