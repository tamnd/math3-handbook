---
title: Bài tập
source: content/D2-combinatorics/08-labelled-structures/exercises.md
source_hash: "86f3b5a3"
translator: agent
reviewed_by: ""
---

::: exercise exr:lbl-small-egf {level=1}
1. Tìm các hàm sinh mũ của các bình cỡ ít nhất 2, và của các hoán vị vòng có độ dài chẵn.
2. Chứng minh rằng các hàm từ $[n]$ vào $[m]$ tạo thành lớp $\operatorname{SEQ}_m(\mathcal{U})$, và suy ra rằng chuỗi của chúng là $\exp(mx)$.
3. Lớp gán nhãn nào có chuỗi $x \exp x$? Đếm các đối tượng cỡ $n$ của nó.
:::

::: exercise exr:lbl-involutions-small {level=1 lean=true}
1. Liệt kê 10 phép đối hợp của $[4]$, nhóm theo số 2-chu trình của chúng.
2. Tính $t_n$ với $n \le 6$ bằng tổng trong @eq:lbl-involutions, và kiểm tra hệ thức truy hồi của @prop:lbl-involutions.
:::

::: lean exr:lbl-involutions-small
:::

::: exercise exr:lbl-connected-small {level=1 compute=true}
1. Vẽ 4 đồ thị liên thông trên $[3]$.
2. Với mỗi hình dạng trong sáu hình dạng của @fig:lbl-opening, tìm số đối xứng $s$ của nó, và kiểm tra rằng $24/s$ là số đồ thị gán nhãn của nó.
3. Chạy `ConnectedGraphs` của `examples/D2/labelled` đến $n = 12$, và tính tỉ lệ các đồ thị liên thông trong mọi đồ thị với $n = 10$ và $n = 12$.
:::

::: exercise exr:lbl-cycles-three {level=2}
Gọi $a_n$ là số hoán vị của $[n]$ mà mọi chu trình đều có độ dài nhiều nhất 3.

1. Chứng minh rằng $A' = (1 + x + x^2) A$, và suy ra $a_{n+1} = a_n + n \, a_{n-1} + n (n - 1) \, a_{n-2}$.
2. Tính $a_n$ với $n \le 7$.
3. Kiểm tra $a_5$ bằng cách đếm các hoán vị của $[5]$ có một chu trình độ dài 4 hoặc 5.
:::

::: exercise exr:lbl-blocks-two-three {level=2 compute=true}
1. Viết chuỗi của các phân hoạch của $[n]$ thành các khối cỡ 2 và 3.
2. Tính số của chúng với $n \le 9$ từ chuỗi.
3. Kiểm tra giá trị với $n = 6$ bằng cách đếm các phân hoạch của mỗi kiểu, $2 + 2 + 2$ và $3 + 3$.
:::

::: exercise exr:lbl-no-fixed-maps {level=2 lean=true}
1. Đếm trực tiếp các ánh xạ của $[n]$ không có điểm bất động.
2. Chứng minh rằng chuỗi của chúng là $\exp(-T(x))/(1 - T(x))$, bằng cách bỏ các chu trình độ dài 1 trong @thm:lbl-mappings.
3. Kiểm tra các hệ số của chuỗi này với $n \le 3$.
:::

::: lean exr:lbl-no-fixed-maps
:::

::: exercise exr:lbl-zigzag-eight {level=2 compute=true}
1. Viết bằng tay bảng boustrophedon đến hàng 8, và đọc ra $E_n$ với $n \le 9$.
2. Kiểm tra $E_8 = 1385$ bằng @eq:lbl-zigzag-recurrence.
3. Chạy `Boustrophedon` của `examples/D2/labelled` đến $n = 20$. So sánh $E_n/n!$ với $2 (2/\pi)^{n+1}$, và mô tả điều bạn thấy.
:::

::: exercise exr:lbl-fubini {level=2}
Gọi $a_n$ là số phân hoạch tập hợp có thứ tự của $[n]$, với chuỗi @eq:lbl-fubini.

1. Chứng minh rằng $a_n = \sum_{k=1}^{n} \binom{n}{k} a_{n-k}$ với $n \ge 1$, từ chuỗi và bằng cách chọn khối đầu tiên.
2. Tính $a_n$ với $n \le 6$.
3. Chứng minh rằng $a_n = \sum_k k! \, S(n, k)$.
:::

::: exercise exr:lbl-rooted-forests {level=2 lean=true}
1. Liệt kê các rừng có gốc trên $[2]$ và trên $[3]$, và kiểm tra rằng có $(n + 1)^{n-1}$ rừng như vậy.
2. Mô tả song ánh từ các rừng có gốc trên $[n]$ đến các cây có gốc trên $[n + 1]$ với gốc $n + 1$, và giải thích vì sao số cây có gốc trên $[n + 1]$ với gốc bất kỳ gấp $n + 1$ lần.
:::

::: exercise exr:lbl-even-cycles {level=2}
Gọi $b_n$ là số hoán vị của $[n]$ mà mọi chu trình đều có độ dài chẵn.

1. Chứng minh rằng chuỗi $B$ của chúng thỏa mãn $(1 - x^2) B' = x B$ và $B^2 = 1/(1 - x^2)$.
2. Suy ra $b_{2m} = \bigl( 1 \cdot 3 \cdots (2m - 1) \bigr)^2$, và $b_n = 0$ với $n$ lẻ.
3. So sánh với @eq:lbl-odd-cycles: với $n$ chẵn, số hoán vị chỉ có chu trình chẵn bằng số hoán vị chỉ có chu trình lẻ. Kiểm tra điều này với $n = 4$ bằng cách liệt kê.
:::

::: exercise exr:lbl-exp-formula-proof {level=3}
Chứng minh các phần 1 và 3 của @thm:lbl-exponential-formula mà không dùng @thm:lbl-set-cycle, theo hai bước.

1. Chứng minh @eq:lbl-exp-recurrence bằng phần chứa nhãn $n$.
2. Chứng minh rằng chuỗi $\exp C(x)$ có số hạng tự do 1 và thỏa mãn cùng hệ thức truy hồi, và suy ra $G = \exp C$.
3. Dùng hệ thức truy hồi để tính chuỗi của các đối tượng liên thông với $g_n = 1$ với mọi $n$, và gọi tên các đối tượng.
:::

::: exercise exr:lbl-dobinski-polynomial {level=3}
Đặt $B_n(u) = \sum_k S(n, k) \, u^k$, sao cho $B_n(1) = B_n$.

1. Điều chỉnh chứng minh của @thm:lbl-dobinski để chứng minh rằng $B_n(u) = e^{-u} \sum_{m \ge 0} m^n u^m/m!$ với mỗi số thực $u > 0$.
2. Kiểm tra công thức với $n = 2$, khi $B_2(u) = u + u^2$.
3. Dùng đạo hàm của $\exp(u (\exp x - 1))$ theo $x$ để chứng minh rằng $B_{n+1}(u) = u \sum_{k} \binom{n}{k} B_k(u)$.
:::

::: exercise exr:lbl-connected-mappings {level=3 compute=true}
Gọi $c_n$ là số ánh xạ liên thông của $[n]$.

1. Dùng @eq:lbl-exp-recurrence với $g_n = n^n$ để tính $c_n$ với $n \le 5$.
2. Kiểm tra bằng số rằng $c_n = \sum_{k=1}^{n} \frac{n!}{(n - k)!} \, n^{n-k-1}$ với $n \le 8$. Giải thích số hạng ứng với $k$ bằng số $k$ điểm tuần hoàn.
3. Tính tỉ lệ $c_n/n^n$ với $n = 10, 20, 40$, và so sánh với $\sqrt{\pi/(2n)}$.
:::

::: exercise exr:lbl-mean-cycles {level=3}
1. Dùng @thm:lbl-stirling-bgf và @thm:smb-mean-variance để chứng minh rằng một hoán vị của $[n]$ có trung bình $H_n = 1 + \frac12 + \dots + \frac1n$ chu trình.
2. Chứng minh theo cùng cách rằng phương sai của số chu trình là $H_n - \sum_{k=1}^{n} 1/k^2$.
3. Chứng minh bằng tính tuyến tính của kỳ vọng rằng số chu trình độ dài $k$ trung bình là $1/k$ với mỗi $k \le n$, và suy ra lại phần 1.
:::

::: exercise exr:lbl-andre {level=4 source=andre1879}
Đọc [@andre1879], nơi D. André tìm ra chuỗi của các hoán vị luân phiên.

1. Tìm phương trình cho chuỗi trong ghi chú đó, và so sánh nó với chứng minh của @thm:lbl-andre.
2. Một cây nhị phân giảm trên $[n]$ là một cây nhị phân có các nhãn giảm dọc theo mỗi đường đi từ gốc. Dùng phép tách theo nhãn lớn nhất để cho một song ánh từ các hoán vị của $[n]$ đến các cây này.
3. Cho $n$ lẻ. Chứng minh rằng các hoán vị lên-xuống của $[n]$ tương ứng với các cây trong đó mỗi đỉnh có 0 hoặc 2 con. Vẽ 8 cây như vậy trên $[5]$ có gốc với cây con trái có 3 đỉnh.
:::

::: exercise exr:lbl-riddell {level=4 source=riddell1953}
Đọc các phần của [@riddell1953] đếm các đồ thị. R. J. Riddell và G. E. Uhlenbeck cần các đồ thị liên thông cho khai triển áp suất của một chất khí.

1. Tìm hệ thức giữa chuỗi của mọi đồ thị và chuỗi của các đồ thị liên thông, và so sánh nó với @thm:lbl-connected-graphs.
2. Cho mỗi đồ thị trọng số $y^e$, trong đó $e$ là số cạnh của nó. Chứng minh rằng khi đó các đồ thị liên thông có chuỗi $\log \sum_n (1 + y)^{\binom{n}{2}} x^n/n!$.
3. Tìm các đồ thị liên thông trên $[4]$ theo số cạnh của chúng, và kiểm tra rằng các đồ thị có 3 cạnh là $4^2$ cây của công thức Cayley.
:::

::: exercise exr:lbl-gilbert {level=4 source=gilbert1956}
Đọc [@gilbert1956], nơi E. N. Gilbert đếm các đồ thị liên thông trên các đỉnh gán nhãn theo số cạnh (lines) của chúng.

1. So sánh hệ thức truy hồi của ông với @eq:lbl-exp-recurrence và với phần 2 của @exr:lbl-riddell.
2. Gilbert cũng đếm các đồ thị có khuyên (“slings”) hoặc có nhiều cạnh giữa hai đỉnh. Viết chuỗi của mọi đồ thị như vậy cho một trong các loại này, và dùng công thức mũ để đếm các đồ thị liên thông trên $[3]$.
:::

::: exercise exr:lbl-joyal {level=4 source=joyal1981}
Đọc mục đầu tiên của [@joyal1981], nơi A. Joyal định nghĩa một loài cấu trúc (species of structures).

1. Phát biểu định nghĩa, và giải thích vì sao phép gán nhãn lại của @sec:lbl-classes là sự vận chuyển cấu trúc dọc theo các song ánh.
2. Đạo hàm của một loài đặt các cấu trúc của nó trên một tập có thêm một điểm. Chứng minh rằng chuỗi của nó là đạo hàm của chuỗi.
3. Chứng minh rằng đạo hàm của các chu trình là các dãy, với chuỗi $\bigl( \log \frac{1}{1 - x} \bigr)' = \frac{1}{1 - x}$, và giải thích điều đó bằng cách cắt một chu trình tại điểm thêm vào.
:::
