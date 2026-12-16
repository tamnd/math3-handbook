---
title: "Bài tập"
source: content/D12-algorithms/01-ram-amortized/exercises.md
source_hash: "bb3364a3"
translator: agent
reviewed_by: ""
---

::: exercise exr:amz-count-steps {level=1}
Đếm số lần đi qua dòng trong cùng của mỗi vòng lặp như một hàm của $n \geq 1$, chính xác hoặc sai khác $\Theta$.

1. Với $i = 1, \dots, n$: với $j = 1, \dots, i$: một bước.
2. Đặt $i = n$. Chừng nào $i > 1$: đặt $i = \lfloor i/2 \rfloor$.
3. Với $i = 1, \dots, n$: đặt $j = i$, và chừng nào $j \le n$: đặt $j = j + i$.
:::

::: exercise exr:amz-find-invariant {level=1}
Cho một bất biến của mỗi vòng lặp và dùng nó để nói vòng lặp tính gì.

1. Đặt $m = a[1]$. Với $i = 2, \dots, n$: nếu $a[i] > m$, đặt $m = a[i]$.
2. Đặt $p = 1$ và $i = 0$. Chừng nào $i < n$: đặt $p = 2p$ và $i = i + 1$.
3. Đặt $q = 0$ và $r = a$, với các số nguyên $a \geq 0$ và $b \geq 1$. Chừng nào $r \geq b$: đặt $r = r - b$ và $q = q + 1$.
:::

::: exercise exr:amz-increments-by-hand {level=1}
1. Đếm số bit bị lật bởi mỗi phép trong 32 phép tăng của một bộ đếm từ 0 đến 32, và đối chiếu tổng với @thm:amz-counter.
2. Một bộ đếm bắt đầu tại $11 = 1011_2$, không phải tại 0. Đếm số lần lật của 5 phép tăng tiếp theo. So sánh tổng với $2m + \Phi(D_0) - \Phi(D_m)$, trong đó $\Phi$ là số chữ số một.
:::

::: exercise exr:amz-two-counters {level=2}
Một vòng lặp bắt đầu với $i = 0$ và $j = n$. Chừng nào $j > 0$, nó cộng 1 vào $i$ nếu $i < j$, và ngược lại nó đặt $i = 0$ và trừ 1 khỏi $j$. Chứng minh rằng $V = j(j+3)/2 - i$ là một biến thiên vòng lặp giảm đúng 1 ở mỗi lượt. Vòng lặp thực hiện bao nhiêu lượt?
:::

::: exercise exr:amz-counter-reset {level=2}
Một bộ đếm nhị phân có thao tác thứ hai, Reset, đặt mọi bit bằng 0.

1. Với một bộ đếm có một số cố định $k$ bit, cho Reset tốn $k$ bước. Hãy cho một dãy $m$ thao tác tốn khoảng $mk/2$ bước.
2. Bây giờ giữ một số $h$ sao cho mọi bit từ bit $h$ trở đi đều bằng 0, với $h = 0$ lúc bắt đầu. Reset chỉ xóa các bit $0, \dots, h - 1$ và đặt $h = 0$, với chi phí $1 + h$. Chứng minh bằng thế năng $\Phi = (\text{số chữ số một}) + h$ rằng $m$ thao tác từ 0 tốn nhiều nhất $3m$ bước.
:::

::: exercise exr:amz-growth-three-halves {level=2}
Một mảng động tăng một khối đầy có sức chứa $c \geq 1$ lên sức chứa $\lceil 3c/2 \rceil$, và một khối rỗng có sức chứa 0 lên sức chứa 1. Chứng minh bằng thế năng $\Phi = 3n - 2c$ rằng $n$ phép thêm tốn nhiều nhất $4n$ bước. Sau đó chứng minh rằng hệ số tăng $g > 1$ và thế năng $(gn - c)/(g - 1)$ cho cận $(2g - 1)/(g - 1)$ cho mỗi phép thêm.
:::

::: exercise exr:amz-multipush {level=2}
Thêm thao tác multipush($k$) vào ngăn xếp của @ex:amz-multipop. Nó đẩy vào $k$ phần tử với chi phí $k$.

1. Chứng minh rằng không hằng số nào là chi phí khấu hao của cả bốn thao tác.
2. Chứng minh rằng $m$ thao tác tốn nhiều nhất hai lần số phần tử được đẩy vào. Hãy cho các chi phí khấu hao với thế năng $\Phi$ là kích thước của ngăn xếp.
:::

::: exercise exr:amz-factorial-bounds {level=2}
Dùng @prop:amz-sum-integral với $\ln x$ để chứng minh $e (n/e)^n \le n! \le e n (n/e)^n$ với $n \geq 1$. Kiểm tra các cận với $n = 10$.
:::

::: exercise exr:amz-hiring-changes {level=2}
Trong bài toán tuyển dụng với một thứ tự ngẫu nhiên của $n$ ứng viên, công ty thay nhân viên ở mỗi lần tuyển sau lần đầu tiên.

1. Tìm số lần thay kỳ vọng.
2. Tìm xác suất có đúng một lần tuyển và xác suất có đúng $n$ lần tuyển.
3. Với $n = 3$, liệt kê sáu thứ tự cùng số lần tuyển của chúng, và kiểm tra rằng giá trị trung bình là $H_3$.
:::

::: exercise exr:amz-shrink-potential {level=3}
Bài tập này nói về thế năng của mảng có thể lớn lên và co lại.

1. Chứng minh rằng $\Phi = \max(2n - c, 0)$ không chứng minh được @prop:amz-shrinking-array: hãy tìm một thao tác có chi phí khấu hao lớn.
2. Chứng minh rằng không thể làm cận 3 nhỏ hơn: hãy tìm $n$ phép thêm tốn $3n - 3$ bước.
3. Đổi quy tắc của phép xóa: khối được giảm một nửa khi $3n < c$. Chứng minh rằng $\Phi = \max\bigl(2n - c, \; 3(c/2 - n)\bigr)$ cho mỗi thao tác một chi phí khấu hao nhiều nhất là 4.
:::

::: exercise exr:amz-decrement {level=3}
Một bộ đếm nhị phân có các thao tác tăng và giảm, và mỗi thao tác tốn bằng số bit mà nó lật. Chứng minh rằng không hằng số $C$ nào là chi phí khấu hao của cả hai thao tác: với mỗi $C$, hãy tìm một dãy $m$ thao tác từ 0 tốn hơn $Cm$ bước.
:::

::: exercise exr:amz-deque {level=3}
Một hàng đợi hai đầu (deque) giữ một dãy và cho phép đẩy vào và lấy ra ở cả hai đầu. Hãy dựng một hàng đợi hai đầu từ ba ngăn xếp: $L$ cho phần bên trái, $R$ cho phần bên phải, và một ngăn xếp thứ ba để dùng tạm. Khi một phép lấy ra thấy ngăn xếp của chính nó rỗng và ngăn xếp kia giữ $n \geq 2$ phần tử, hãy chia đôi ngăn xếp kia. Chứng minh rằng $m$ thao tác từ hàng đợi hai đầu rỗng tốn $O(m)$ lần đẩy vào và lấy ra. Dùng thế năng $\Phi = 4 \bigl| |L| - |R| \bigr|$.
:::

::: exercise exr:amz-random-search {level=3}
Một danh sách $n$ phần tử chứa $x$ ở đúng $k \geq 1$ vị trí. Một phép tìm kiếm ngẫu nhiên hóa xem các vị trí theo một thứ tự ngẫu nhiên đều và dừng ở vị trí đầu tiên chứa $x$. Chứng minh rằng số vị trí kỳ vọng mà nó xem là $(n + 1)/(k + 1)$ với mọi danh sách như vậy. So sánh điều này với trường hợp xấu nhất của tìm kiếm tuyến tính từ bên trái.
:::

::: exercise exr:amz-records-cycles {level=3}
Chứng minh rằng số kỷ lục của một hoán vị ngẫu nhiên đều của $1, \dots, n$ và số chu trình của nó có cùng luật. Gợi ý: viết mỗi chu trình với phần tử lớn nhất của nó đứng đầu, liệt kê các chu trình theo thứ tự tăng của các phần tử này, và bỏ các dấu ngoặc. Suy ra rằng một hoán vị ngẫu nhiên có trung bình $H_n$ chu trình.
:::

::: exercise exr:amz-splay-path {level=4 source=tarjan1985}
Tarjan mô tả hai cách nhìn của phân tích khấu hao: cách nhìn của chủ ngân hàng, với tín dụng lưu trong cấu trúc, và cách nhìn của nhà vật lý, với một thế năng [@tarjan1985].

1. Chứng minh rằng hai cách nhìn chứng minh được cùng các cận. Hãy biến một sơ đồ tín dụng thành một thế năng, và một thế năng thành một sơ đồ tín dụng.
2. Một cây tìm kiếm nhị phân chứa các số $1, \dots, n$. Sau mỗi phép tìm kiếm, nó đưa số tìm được lên gốc bằng các phép quay đơn. Bắt đầu với đường đi trong đó $n$ là gốc và mỗi $k \geq 2$ có con trái $k - 1$. Tìm $1, 2, \dots, n$ theo thứ tự này. Chứng minh rằng việc này tốn $(n - 1)(n + 2)/2$ phép quay, và cuối cùng cây lại là đường đi đó.
3. Suy ra rằng quy tắc này không có chi phí khấu hao $O(\log n)$ cho mỗi phép tìm kiếm. Quy tắc splay của @tarjan1985 quay theo từng cặp và có chi phí như vậy.
:::

::: exercise exr:amz-knuth-omega {level=4 source=knuth1976}
Hardy và Littlewood viết $f(n) = \Omega(g(n))$ khi $f(n) \geq C g(n)$ với một $C > 0$ nào đó và với vô hạn $n$. Knuth đề xuất thay vào đó đòi hỏi điều này với mọi $n$ đủ lớn, và đây là nghĩa của D1 [@knuth1976].

1. Cho $f(n) = n^{1 + (-1)^n}$. Chứng minh rằng $f(n) = \Omega(n)$ theo nghĩa của Hardy và Littlewood nhưng không theo nghĩa của Knuth, và $f(n)$ không là $O(n)$.
2. Chứng minh rằng với $f$ và $g$ dương, $\Omega(g(n))$ theo nghĩa Hardy và Littlewood có nghĩa là $f(n)$ không là $o(g(n))$.
3. Một thuật toán sắp xếp thực hiện $T(n)$ phép so sánh trong trường hợp xấu nhất. $T(n) = \Omega(n \log n)$ nói gì theo mỗi nghĩa? Nghĩa nào cho một cận dưới đúng với mọi kích thước đầu vào đủ lớn?
:::

::: exercise exr:amz-growth-compute {level=2 compute=true}
Viết một chương trình thêm $n = 10^6$ phần tử vào một mảng động tăng một khối đầy có sức chứa $c$ lên $\max(1, \lceil gc \rceil)$, và đếm một bước cho mỗi lần ghi và mỗi lần sao chép. Hãy cho biết chi phí trung bình của một phép thêm với $g = 1.25$, $1.5$, $2$ và $3$, và so sánh nó với cận $(2g - 1)/(g - 1)$ của @exr:amz-growth-three-halves. Với $n$ nào thì giá trị trung bình gần cận nhất?
:::
