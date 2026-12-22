---
title: Bài tập
source: content/D2-combinatorics/01-involutions/exercises.md
source_hash: "ca9f38f4"
translator: agent
reviewed_by: ""
---

::: exercise exr:invol-small-signed-sums {level=1}
Tìm tổng có dấu của mỗi tập có dấu bằng cách liệt kê các phần tử của nó, và đưa ra một phép đối hợp đổi dấu giải thích kết quả.

1. Các tập con của $[4]$, với dấu $(-1)^{\lvert S \rvert}$.
2. Các hợp thành của 4, tức là các cách viết 4 thành một tổng có thứ tự của các số nguyên dương, với dấu $(-1)^{\text{số phần}}$.
3. Các hoán vị của $[3]$, với dấu $\operatorname{sgn} \sigma$.
:::

::: exercise exr:invol-toggle-five {level=1}
Chạy phép đối hợp trong chứng minh của @prop:invol-alternating-binomial với $n = 5$ và $m = 2$. Liệt kê các cặp và các điểm bất động, và kiểm tra @eq:invol-alternating-binomial.
:::

::: exercise exr:invol-catalan-three {level=1}
Viết ra năm đường Dyck có nửa độ dài 3. Với mỗi đường, vẽ cây phẳng mà nó là đường viền, cây nhị phân của ánh xạ 2 và phân hoạch không cắt nhau của ánh xạ 4 trong @thm:invol-catalan-bijections.
:::

::: exercise exr:invol-binomial-squares {level=2}
Chứng minh bằng một phép đối hợp đổi dấu rằng
$$ \sum_{k=0}^{n} (-1)^k \binom{n}{k}^2 = \begin{cases} (-1)^{n/2} \binom{n}{n/2} & \text{nếu } n \text{ chẵn,} \\ 0 & \text{nếu } n \text{ lẻ.} \end{cases} $$
Dùng các cặp $(S, T)$ gồm các tập con của $[n]$ với $\lvert S \rvert + \lvert T \rvert = n$ và dấu $(-1)^{\lvert S \rvert}$.
:::

::: exercise exr:invol-ternary-sum {level=2}
Chứng minh $\sum_{k=0}^{n} (-1)^k \binom{n}{k} 2^{n-k} = 1$ bằng một phép đối hợp trên các từ độ dài $n$ gồm các chữ cái $a$, $b$ và $c$.
:::

::: exercise exr:invol-nc-dyck {level=2}
Tìm các đường Dyck của các phân hoạch không cắt nhau $\{1, 4\}, \{2, 3\}$ và $\{1, 2, 5\}, \{3, 4\}$ qua ánh xạ 4 của @thm:invol-catalan-bijections. Tìm phân hoạch không cắt nhau có đường là $UUUDDUDDUD$. Sau đó chứng minh rằng số khối của một phân hoạch không cắt nhau bằng số đỉnh nhọn $UD$ của đường của nó.
:::

::: exercise exr:invol-narayana-count {level=2 compute=true}
[Số Narayana]{.idx} $N(n, k)$ là số đường Dyck có nửa độ dài $n$ với $k$ đỉnh nhọn. Chứng tỏ rằng $N(n, k)$ cũng đếm các phân hoạch không cắt nhau của $[n]$ có $k$ khối và các cây phẳng có $n$ cạnh và $k$ lá. Kiểm tra công thức $N(n, k) = \frac{1}{n}\binom{n}{k}\binom{n}{k-1}$ bằng tay với $n \le 4$, và bằng một chương trình với $n \le 10$.
:::

::: exercise exr:invol-fuss-catalan {level=2 compute=true}
Cho $m \ge 2$. Dùng bổ đề vòng để chứng tỏ rằng số các từ gồm $(m-1)n + 1$ bước $+1$ và $n$ bước $-(m-1)$ có mọi tổng riêng phần đều dương là
$$ \frac{1}{mn + 1} \binom{mn + 1}{n} = \frac{1}{(m-1)n + 1} \binom{mn}{n} . $$
Liệt kê các từ tốt với $m = 3$ và $n = 2$. Trường hợp $m = 2$ cho ta điều gì?
:::

::: exercise exr:invol-stirling-alternating {level=2}
Chứng minh $\sum_{k} (-1)^k k!\, S(n, k) = (-1)^n$ với $n \ge 1$, trong đó $S(n, k)$ là một số Stirling loại hai. Dùng các phân hoạch tập có thứ tự $(B_1, \dots, B_k)$ của $[n]$ với dấu $(-1)^k$, và di chuyển phần tử $n$.
:::

::: exercise exr:invol-gm-table {level=2}
Trong ví dụ của @sec:invol-garsia-milne, tính $\Phi(a)$ với cả sáu điểm bất động $a$ của $\alpha$, cùng với số vòng cho mỗi điểm. Sau đó thay $f$ bằng ánh xạ cộng 1 theo modulo 5, và giải thích bảng mới.
:::

::: exercise exr:invol-ring-weights {level=3 lean=true}
Cho $\iota$ là một phép đối hợp của một tập hữu hạn $A$, và cho $g: A \to R$ là một hàm vào một vành giao hoán với $g(\iota(a)) = -g(a)$ với mọi $a \notin \operatorname{Fix} \iota$. Chứng minh rằng $\sum_{a \in A} g(a) = \sum_{a \in \operatorname{Fix} \iota} g(a)$. Giải thích tại sao @thm:invol-signed-sum và dạng có trọng của nó là các trường hợp đặc biệt.
:::

::: lean exr:invol-ring-weights
:::

::: exercise exr:invol-tournaments-small {level=3 compute=true}
1. Liệt kê 8 giải đấu trên $[3]$ cùng với dấu, trọng số và đối tác của chúng qua phép đối hợp của @thm:invol-vandermonde-tournaments, và kiểm tra rằng các điểm bất động cho sáu số hạng của định thức.
2. Tìm mọi giải đấu trên $[4]$ có điểm số $(1, 1, 2, 2)$, và các đối tác của chúng.
:::

::: exercise exr:invol-gm-general {level=3 lean=true}
Trong @thm:invol-garsia-milne, chứng tỏ rằng cùng quá trình đó với vai trò của $A$ và $B$ đổi cho nhau, bắt đầu bằng $f^{-1}$, tính nghịch đảo của $\Phi$. Chứng tỏ rằng nếu $f$ ánh xạ $\operatorname{Fix} \alpha$ vào $\operatorname{Fix} \beta$ thì $\Phi = f$ trên $\operatorname{Fix} \alpha$.
:::

::: exercise exr:invol-rotation {level=3}
Cho $T$ là một cây phẳng có $n$ cạnh. Bỏ gốc đi, và biến mỗi đỉnh $v$ khác thành một nút của một cây nhị phân. Con trái của nút là con đầu tiên của $v$, và con phải của nó là anh em kế tiếp bên phải của $v$. Chứng minh rằng đây là một song ánh lên các cây nhị phân có $n$ nút, và nó bằng ánh xạ 1 rồi đến ánh xạ 2 của @thm:invol-catalan-bijections.
:::

::: exercise exr:invol-narayana-proof {level=4 source=stanley2015}
Chứng minh công thức của @exr:invol-narayana-count cho các số Narayana.
:::

::: exercise exr:invol-kreweras {level=4 source=kreweras1972}
Đặt các điểm $1, 1', 2, 2', \dots, n, n'$ trên một đường tròn theo thứ tự này. Với một phân hoạch không cắt nhau $\pi$ của $[n]$, gọi $K(\pi)$ là phân hoạch thô nhất của $\{1', \dots, n'\}$ sao cho các khối của $\pi$ và của $K(\pi)$ cùng nhau tạo thành một phân hoạch không cắt nhau của cả $2n$ điểm. Chứng minh rằng $K$ là một song ánh từ tập các phân hoạch không cắt nhau của $[n]$ lên chính nó, rằng $\pi$ và $K(\pi)$ có tổng cộng $n + 1$ khối, và rằng $N(n, k) = N(n, n + 1 - k)$.
:::

::: exercise exr:invol-cayley-hamilton {level=4 source=straubing1983}
Cho $p_A$ là đa thức đặc trưng của một ma trận $A$ cỡ $n \times n$. Chứng minh định lý Cayley-Hamilton bằng một phép đối hợp đổi dấu: viết mỗi phần tử của $p_A(A)$ thành một tổng có dấu của các đối tượng tổ hợp có trọng, và triệt tiêu tất cả chúng.
:::
