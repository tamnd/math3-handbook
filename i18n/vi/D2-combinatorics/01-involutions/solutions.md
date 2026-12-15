---
title: Lời giải
source: content/D2-combinatorics/01-involutions/solutions.md
source_hash: "89d10f7b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:invol-bijections
Một từ nhị phân độ dài $n$ chính là tập con các vị trí chứa chữ số 1, nên hàm sinh là $\sum_k \binom{n}{k} x^k = (1 + x)^n$. Xét như một song ánh, một từ là một cách chọn, tại mỗi vị trí, số hạng $1$ hay số hạng $x$ của một thừa số $1 + x$. Đường $UUDUDDUD$ có lần trở về đầu tiên sau 6 chữ, với $P_1 = UDUD$ và $P_2 = UD$. Ảnh của nó là $UUDDUDUD$, với lần trở về đầu tiên sau 4 chữ.
:::

::: answer chk:invol-signed-sets
Vế trái là $1 - 5 + 10 - 10 = -4$, và vế phải là $(-1)^3\binom{4}{3} = -4$. Các điểm bất động là bốn tập con 3 phần tử của $[4]$. Ánh xạ thứ hai là một phép đối hợp, vì bật tắt 1 hay 3 không thay đổi việc 2 có thuộc $S$ hay không, nên bước thứ hai bật tắt cùng phần tử đó. Nó thay đổi kích thước đi một, nên nó đổi dấu, và nó không có điểm bất động.
:::

::: answer chk:invol-inclusion-exclusion
Hoán vị $132$ có đúng một điểm bất động là 1, nên các cặp là $(132, \varnothing)$ và $(132, \{1\})$, và phép đối hợp đổi chỗ chúng cho nhau. Với $n = 3$ và $m = 1$, tổng là $\binom{3}{1}\binom{1}{1} - \binom{3}{2}\binom{2}{1} + \binom{3}{3}\binom{3}{1} = 3 - 6 + 3 = 0$.
:::

::: answer chk:invol-determinants
Sáu giải đấu bắc cầu là bất động, và chúng cho sáu số hạng $\operatorname{sgn} \sigma\, x_1^{\sigma(1)-1}x_2^{\sigma(2)-1}x_3^{\sigma(3)-1}$. Hai chu trình độ dài 3 có các điểm số $(1, 1, 1)$. Chu trình $1 \to 2 \to 3 \to 1$ có $e = 2$ và số hạng $x_1x_2x_3$, còn chu trình $1 \to 3 \to 2 \to 1$ có $e = 1$ và số hạng $-x_1x_2x_3$. Phép đối hợp đổi chỗ hai tên 1 và 2, và điều này biến mỗi chu trình độ dài 3 thành chu trình kia. Với các điểm số $(2, 1, 2, 1)$, cặp đầu tiên có điểm số bằng nhau là $(1, 3)$, nên $\iota$ đổi chỗ hai tên 1 và 3.
:::

::: answer chk:invol-garsia-milne
Ta có $f(\{1, 2\}) = \{3, 4\}$, là điểm bất động của $\beta$, nên $\Phi(\{1, 2\}) = \{3, 4\}$. Tiếp theo, $f(\{2, 4\}) = \{1, 4\}$, rồi $\beta$ cho $\{4\}$, $f^{-1}$ cho $\{2\}$, $\alpha$ cho $\{2, 5\}$ và $f$ cho $\{2, 4\}$, là điểm bất động của $\beta$. Vậy $\Phi(\{2, 4\}) = \{2, 4\}$. Trong chứng minh, cuộc đi chỉ vào $A$ bằng một bước $f^{-1}$, và nó tới đó tại một phần tử âm. Mọi điểm bất động của $\alpha$ đều dương, nên cuộc đi không thể dừng trong $A$.
:::

::: answer chk:invol-catalan
Đường này tách thành $UUD$, $UD$, $D$, $UD$. Vậy 1 mở một khối hai phần tử, 2 là một khối riêng, 3 gia nhập khối của 1, và 4 là một khối riêng: phân hoạch là $\{1, 3\}, \{2\}, \{4\}$. Từ $DUUDUDU$ có tổng 1, và phép quay một bước của nó là $UUDUDUD$, với các tổng riêng phần $1, 2, 1, 2, 1, 2, 1$. Bỏ chữ đầu tiên đi, ta được $UDUDUD$, đường viền của một gốc có ba con, tất cả đều là lá.
:::

## Bài tập

::: solution exr:invol-small-signed-sums
1. Tổng là $1 - 4 + 6 - 4 + 1 = 0$, và phép bật tắt 4 không có điểm bất động.
2. Có một hợp thành với một phần, ba hợp thành với hai phần, ba hợp thành với ba phần và một hợp thành với bốn phần, nên tổng là $-1 + 3 - 3 + 1 = 0$. Nếu phần đầu tiên là 1, gộp nó vào phần thứ hai. Ngược lại, tách một phần bằng 1 ra khỏi đầu của phần đầu tiên. Xét theo tập các vị trí mà các phần kết thúc, đây là phép bật tắt 1. Vậy nó là một phép đối hợp, nó thay đổi số phần đi một, và nó không có điểm bất động.
3. Ba hoán vị là chẵn và ba hoán vị là lẻ, nên tổng bằng 0. Ánh xạ $\sigma \mapsto \sigma \circ (1\ 2)$ là một phép đối hợp không có điểm bất động và đổi dấu.
:::

::: solution exr:invol-toggle-five
Tập $A$ gồm $1 + 5 + 10 = 16$ tập con của $[5]$ có nhiều nhất hai phần tử. Các cặp là $\varnothing \leftrightarrow \{5\}$ và $\{i\} \leftrightarrow \{i, 5\}$ với $i = 1, 2, 3, 4$, tất cả năm cặp. Sáu tập con 2 phần tử của $[4]$ là bất động. Tổng có dấu là $1 - 5 + 10 = 6 = (-1)^2\binom{4}{2}$.
:::

::: solution exr:invol-catalan-three
Bảng liệt kê mỗi đường cùng với cây phẳng, cây nhị phân và phân hoạch không cắt nhau của nó.

1. $UDUDUD$: một gốc có ba con là lá; cây nhị phân có các nút tạo thành một chuỗi các con phải; $\{1\}, \{2\}, \{3\}$.
2. $UDUUDD$: một gốc có một con là lá và sau đó một con có một con; một gốc có con phải có một con trái; $\{1\}, \{2, 3\}$.
3. $UUDDUD$: một gốc có con thứ nhất có một con và con thứ hai là lá; một gốc có một con trái và một con phải; $\{1, 2\}, \{3\}$.
4. $UUDUDD$: một gốc có một con, con này có hai con; một gốc có con trái có một con phải; $\{1, 3\}, \{2\}$.
5. $UUUDDD$: một đường đi có ba cạnh; một chuỗi các con trái; $\{1, 2, 3\}$.
:::

::: solution exr:invol-binomial-squares
Vì $\binom{n}{k}^2 = \binom{n}{k}\binom{n}{n-k}$, tổng là tổng có dấu của các cặp $(S, T)$ gồm các tập con của $[n]$ với $\lvert S \rvert = k$ và $\lvert T \rvert = n - k$ với một $k$ nào đó, với dấu $(-1)^{\lvert S \rvert}$. Nếu $S \neq T$, gọi $i$ là phần tử nhỏ nhất nằm trong đúng một trong hai tập $S$ và $T$, và chuyển nó sang tập kia. Tổng $\lvert S \rvert + \lvert T \rvert$ vẫn là $n$, và $\lvert S \rvert$ thay đổi đi một, nên dấu bị đảo. Sau khi chuyển, $i$ vẫn nằm trong đúng một trong hai tập, và không có gì dưới $i$ thay đổi, nên bước tiếp theo chuyển $i$ trở lại. Các điểm bất động là các cặp với $S = T$, nên $\lvert S \rvert = n/2$. Không có điểm nào như vậy khi $n$ lẻ, và có $\binom{n}{n/2}$ điểm như vậy, mỗi điểm có dấu $(-1)^{n/2}$, khi $n$ chẵn.
:::

::: solution exr:invol-ternary-sum
Gán cho một từ dấu $(-1)^{\text{số chữ } c}$. Có $\binom{n}{k}2^{n-k}$ từ có $k$ chữ $c$, nên tổng có dấu là vế trái. Nếu từ có một chữ khác $b$, đổi chữ đầu tiên như vậy từ $a$ thành $c$ hay từ $c$ thành $a$. Các chữ $b$ đứng trước nó không thay đổi, nên bước tiếp theo thay đổi cùng vị trí đó, và số chữ $c$ thay đổi đi một. Điểm bất động duy nhất là $b^n$, là phần tử dương, nên tổng bằng 1.
:::

::: solution exr:invol-nc-dyck
Với $\{1, 4\}, \{2, 3\}$ các nhóm chữ là $UUD$, $UUD$, $D$, $D$, cho ta $UUDUUDDD$. Với $\{1, 2, 5\}, \{3, 4\}$ chúng là $UUUD$, $D$, $UUD$, $D$, $D$, cho ta $UUUDDUUDDD$. Đường $UUUDDUDDUD$ tách thành $UUUD$, $D$, $UD$, $D$, $UD$, nên phân hoạch là $\{1, 2, 4\}, \{3\}, \{5\}$. Trong đường của một phân hoạch, một chữ $U$ theo sau bởi $D$ xuất hiện đúng tại chỗ $i$ mở một khối có $b \ge 1$ phần tử. Nhóm $U^bD$ kết thúc bằng một đỉnh nhọn, còn một nhóm $D$ với $b = 0$ đứng sau một chữ $D$. Vậy các đỉnh nhọn tương ứng với các khối.
:::

::: solution exr:invol-narayana-count
Theo @exr:invol-nc-dyck, ánh xạ 4 gửi các phân hoạch không cắt nhau có $k$ khối tới các đường Dyck có $k$ đỉnh nhọn. Trong đường viền của một cây phẳng, một đỉnh nhọn $UD$ là một bước xuống tới một đỉnh mà ngay sau đó là bước quay lại, và điều này xảy ra đúng khi đỉnh đó không có con. Vậy ánh xạ 1 gửi các cây có $k$ lá tới các đường có $k$ đỉnh nhọn. Tính bằng tay, các số đếm là $1$ với $n = 1$, rồi $1, 1$ với $n = 2$, $1, 3, 1$ với $n = 3$ và $1, 6, 6, 1$ với $n = 4$. Hàng cuối là cách chia @fig:invol-noncrossing theo số khối. Công thức cho cùng các số đó, chẳng hạn $\frac14\binom42\binom41 = 6$. Một chương trình liệt kê các đường Dyck và đếm các đỉnh nhọn của chúng xác nhận công thức với $n \le 10$. Hàng $n = 5$ là $1, 10, 20, 10, 1$.
:::

::: solution exr:invol-fuss-catalan
Từ có $N = mn + 1$ bước, mỗi bước nhiều nhất là 1, và tổng là $(m - 1)n + 1 - n(m - 1) = 1$. Theo bổ đề vòng, mỗi từ có đúng một phép quay tốt. Như trong chứng minh của @cor:invol-catalan-third-proof, mỗi từ tốt đến từ $N$ cặp $(w, r)$, nên có $\binom{mn+1}{n}/(mn + 1)$ từ tốt. Khi đó
$$ \frac{1}{mn + 1}\binom{mn + 1}{n} = \frac{(mn)!}{n!\,((m-1)n + 1)!} = \frac{1}{(m-1)n + 1}\binom{mn}{n} . $$
Với $m = 3$ và $n = 2$, viết $a = +1$ và $b = -2$. Trong 21 từ có 3 từ tốt: $aaaaabb$, $aaaabab$ và $aaabaab$. Với $m = 2$ các bước là $\pm 1$ và số đếm là $C_n$, như trong @cor:invol-catalan-third-proof.
:::

::: solution exr:invol-stirling-alternating
Số phân hoạch tập có thứ tự của $[n]$ thành $k$ khối là $k!\,S(n, k)$, nên tổng là tổng có dấu của mọi phân hoạch tập có thứ tự với dấu $(-1)^k$. Gọi $B_j$ là khối chứa $n$. Nếu $B_j \neq \{n\}$, tách $n$ ra thành một khối mới $\{n\}$ đặt ngay sau $B_j \setminus \{n\}$. Nếu $B_j = \{n\}$ và $j > 1$, gộp $\{n\}$ vào $B_{j-1}$. Một phép tách tạo ra một khối $\{n\}$ ở vị trí $j + 1 > 1$, và phép gộp hoàn tác nó. Một phép gộp tạo ra một khối có ít nhất hai phần tử chứa $n$, và phép tách hoàn tác nó. Cả hai bước đều thay đổi $k$ đi một. Các điểm bất động có $B_1 = \{n\}$, và bỏ $B_1$ đi ta còn một phân hoạch tập có thứ tự của $[n - 1]$ với ít hơn một khối. Vậy tổng $f(n)$ thỏa mãn $f(n) = -f(n - 1)$ với $n \ge 2$, và $f(1) = -1$. Do đó $f(n) = (-1)^n$.
:::

::: solution exr:invol-gm-table
Với $f$ cộng 2, bảng là $\Phi(\{1, 2\}) = \{3, 4\}$, $\Phi(\{1, 3\}) = \{3, 5\}$ và $\Phi(\{2, 3\}) = \{4, 5\}$ sau một vòng, và $\Phi(\{1, 4\}) = \{2, 3\}$, $\Phi(\{2, 4\}) = \{2, 4\}$ và $\Phi(\{3, 4\}) = \{2, 5\}$ sau hai vòng. Chẳng hạn, $\{1, 4\} \to \{1, 3\} \to \{3\} \to \{1\} \to \{1, 5\} \to \{2, 3\}$. Với $f$ cộng 1, một tập con 2 phần tử của $\{1, 2, 3, 4\}$ đi tới một tập con 2 phần tử của $\{2, 3, 4, 5\}$, là điểm bất động của $\beta$. Vậy mọi chuỗi dừng sau một bước và $\Phi = f$.
:::

::: hint exr:invol-ring-weights
Chia $A \setminus \operatorname{Fix} \iota$ thành các cặp $\{a, \iota(a)\}$ và cộng $g$ trên mỗi cặp. Với @thm:invol-signed-sum lấy $g(a) = \operatorname{sgn} a$ trong $\mathbb{Z}$, và với dạng có trọng lấy $g(a) = \operatorname{sgn}(a)\,x^{w(a)}$ trong vành đa thức. Trong Mathlib đây là `Finset.sum_involution`.
:::

::: hint exr:invol-tournaments-small
Với $n = 3$, hai chu trình độ dài 3 tạo thành cặp duy nhất, như trong lời giải câu tự kiểm tra của @sec:invol-determinants. Với $n = 4$, hai người chơi 1 và 2 thắng tổng cộng hai trận, và một trong số đó là trận giữa hai người. Vậy đúng một trận giữa một người chơi $a \in \{1, 2\}$ và một người chơi $b \in \{3, 4\}$ thuộc về $a$. Chứng tỏ rằng cách chọn $a$ và $b$ quyết định toàn bộ giải đấu, nên có bốn giải đấu. Phép đối hợp đổi chỗ 1 và 2, và nó ghép bốn giải đấu thành hai cặp.
:::

::: hint exr:invol-gm-general
Đồ thị trong chứng minh của @thm:invol-garsia-milne không phụ thuộc vào chiều của cuộc đi. Với phần thứ hai, hãy xem bước đầu tiên của cuộc đi.
:::

::: hint exr:invol-rotation
Gọi $T_1$ là cây con tại con đầu tiên $c$ của gốc, và gọi $T_2$ là $T$ bỏ đi $c$ và $T_1$. Đường viền của $T$ là $U P_1 D P_2$, trong đó $P_1$ là đường viền của $T_1$ và $P_2$ là đường viền của $T_2$. Nút của $c$ có bên trái là cây nhị phân của các con của $c$, và bên phải là cây nhị phân của các con sau đó của gốc. Dùng quy nạp trên $n$.
:::

::: hint exr:invol-narayana-proof
Đọc một cây phẳng có $n$ cạnh theo thứ tự trước và ghi lại các số con $d_1, \dots, d_{n+1}$. Các bước $1 - d_{n+1}, \dots, 1 - d_1$, theo thứ tự ngược lại, đều nhiều nhất là 1 và có tổng bằng 1. Chứng tỏ rằng các dãy đến từ cây phẳng chính là các dãy tốt. Một lá là một số không. Đếm các dãy gồm $n + 1$ số nguyên không âm có tổng $n$ và đúng $k$ số không, rồi áp dụng bổ đề vòng. Bạn sẽ được $\frac{1}{n+1}\binom{n+1}{k}\binom{n-1}{k-1}$, bằng với công thức.
:::

::: hint exr:invol-kreweras
Trước hết chứng tỏ rằng $K(K(\pi))$ là $\pi$ quay đi một bước quanh đường tròn, nên $K$ là một song ánh. Để đếm các khối, vẽ các khối của $\pi$ và của $K(\pi)$ thành các đa giác, và dùng quy nạp trên $n$ bằng cách bỏ đi một khối của $\pi$ gồm các điểm liên tiếp.
:::

::: hint exr:invol-cayley-hamilton
Khai triển các hệ số của đa thức đặc trưng thành các tổng có dấu trên các tập chu trình rời nhau của một đồ thị có hướng đầy đủ có khuyên, với trọng số là các phần tử của $A$. Một phần tử của $A^k$ là một tổng trên các hành trình độ dài $k$. Khi đó phần tử $(i, j)$ của $p_A(A)$ là một tổng có dấu của các cặp gồm một hành trình từ $i$ tới $j$ và một tập chu trình, với tổng cộng $n$ cạnh. Tìm đỉnh đầu tiên lặp lại trên hành trình hay gặp một chu trình, và chuyển một chu trình từ hành trình sang tập hay ngược lại.
:::
