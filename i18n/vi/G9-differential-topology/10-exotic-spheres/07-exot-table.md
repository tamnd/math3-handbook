---
title: "Điều đã biết"
source: content/G9-differential-topology/10-exotic-spheres/07-exot-table.md
source_hash: "04bbe1e6"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả không kèm chứng minh. Cùng nhau, chúng trả lời câu hỏi một mặt cầu có bao nhiêu cấu trúc trơn, trong nhiều số chiều. Trong phần lớn các chứng minh, lý thuyết đồng luân làm phần việc chính: nhóm $\Theta_n$ được so sánh với các nhóm gồm các ánh xạ giữa các mặt cầu.

## Hữu hạn

Một đa tạp là *khả song* nếu phân thớ tiếp xúc của nó là tầm thường. Gọi $bP_{n+1} \subseteq \Theta_n$ là tập các lớp của mọi mặt cầu đồng luân là biên của một đa tạp compact khả song có số chiều $n + 1$.

::: theorem thm:exot-kervaire-milnor (Kervaire và Milnor, phát biểu không chứng minh) {lean="none: Mathlib không có quan hệ cobordism và không có các nhóm đồng luân ổn định"}
1. Nhóm $\Theta_n$ là hữu hạn với $n \geq 4$.
2. Tập $bP_{n+1}$ là một nhóm con cyclic hữu hạn của $\Theta_n$. Với $n$ chẵn, nó là $0$. Với $n + 1 = 4k + 2$, nó có một hoặc hai phần tử.
3. Cho $k \geq 2$. Khi đó $bP_{4k}$ được sinh bởi biên của đa tạp có được khi ta dán ống các phân thớ đĩa của $TS^{2k}$ theo $E_8$, và nó có cấp
$$ |bP_{4k}| = 2^{2k-2} \bigl( 2^{2k-1} - 1 \bigr) \cdot \text{tử số của } \frac{4 |B_{2k}|}{k} . $$ {#eq:exot-bp-order}
:::

Bài báo [@kervairemilnor1963] chứa các phần 1 và 2 và phần lớn của phần 3. Thừa số cuối cùng trong đó đến từ ảnh của một đồng cấu $J$ trong các nhóm đồng luân ổn định của các mặt cầu. Dạng cuối cùng trong phần 3 dùng các công trình về sau về ảnh này, và ta lấy nó từ Định lý 1.7 của Wang và Xu [@wangxu2017]. Đa tạp $W$ của @sec:exot-plumbing là khả song, nên $\Sigma_E$ sinh ra $bP_8$.

*Các số Bernoulli.* Ở đây $B_2 = \frac16$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$, $B_8 = -\frac1{30}$ và $B_{10} = \frac5{66}$. Một số sách chỉ đánh số các số khác $0$, và bỏ dấu. Khi đó $|B_{2k}|$ của ta là $B_k$ của họ.

::: example ex:exot-bp-orders (Bốn cấp đầu tiên)
Với $k = 2$, ta có $4|B_4|/2 = \frac1{15}$, và tử số là $1$. Vậy $|bP_8| = 4 \cdot 7 = 28$. Với $k = 3$, ta có $4|B_6|/3 = \frac{2}{63}$ và $|bP_{12}| = 16 \cdot 31 \cdot 2 = 992$. Với $k = 4$, ta được $4|B_8|/4 = \frac1{30}$ và $|bP_{16}| = 64 \cdot 127 = 8128$. Với $k = 5$, ta được $4|B_{10}|/5 = \frac{2}{33}$ và $|bP_{20}| = 256 \cdot 511 \cdot 2 = 261632$.
:::

Phần kia của $\Theta_n$, tức thương $\Theta_n/bP_{n+1}$, đến từ các nhóm đồng luân ổn định của các mặt cầu. Bảng sau cho thấy cả hai phần [@kervairemilnor1963; @isaksenwangxu2023]. @fig:exot-orders cho thấy tích của chúng.

| $n$ | cấp của $\Theta_n$ | cấp của $bP_{n+1}$ | cấp của thương |
| --- | --- | --- | --- |
| 5 | 1 | 1 | 1 |
| 6 | 1 | 1 | 1 |
| 7 | 28 | 28 | 1 |
| 8 | 2 | 1 | 2 |
| 9 | 8 | 2 | 4 |
| 10 | 6 | 1 | 6 |
| 11 | 992 | 992 | 1 |
| 12 | 1 | 1 | 1 |
| 13 | 3 | 1 | 3 |
| 14 | 2 | 1 | 2 |
| 15 | 16256 | 8128 | 2 |
| 16 | 2 | 1 | 2 |
| 17 | 16 | 2 | 8 |
| 18 | 16 | 1 | 16 |
| 19 | 523264 | 261632 | 2 |
| 20 | 24 | 1 | 24 |

::: figure fig:exot-orders {fig=g9-exot-orders width=1.0}
Cấp của $\Theta_n$ với $n = 5, \dots, 20$ trên một thang lôgarit. Phần đậm của mỗi cột là $bP_{n+1}$, và phần nhạt là thương. Trong các số chiều $7$ và $11$, mỗi mặt cầu đồng luân là biên của một đa tạp khả song. Trong các số chiều $15$ và $19$, đúng một nửa số mặt cầu đó là như vậy.
:::

Với $n \geq 5$, cấp của $\Theta_n$ là số mặt cầu đồng luân có định hướng, xét sai khác các vi phôi bảo toàn định hướng. Nếu ta quên định hướng thì ta đếm $\Sigma$ và $-\Sigma$ là một. Trong số chiều $7$, nhóm này là nhóm cyclic cấp $28$. Hai phần tử $0$ và $14$ là nghịch đảo của chính chúng, và $26$ phần tử còn lại tạo thành $13$ cặp. Vậy đa tạp tôpô $S^7$ có $15$ cấu trúc trơn sai khác các vi phôi, và $14$ trong số đó là các cấu trúc lạ.

## Toàn bộ số chiều 7

Số $\ell$ chỉ nhận $7$ giá trị trên $28$ lớp. Eells và Kuiper tìm được một con số tinh hơn [@eellskuiper1962]. Một đa tạp $W$ được gọi là *3-liên thông* nếu nó liên thông và $\pi_1(W)$, $\pi_2(W)$ và $\pi_3(W)$ đều là $0$. Mọi đa tạp $W_{h,j}$ và mọi đa tạp có được bằng phép dán ống trên các mặt cầu 4 chiều đều 3-liên thông.

::: theorem thm:exot-eells-kuiper (Eells và Kuiper, phát biểu không chứng minh) {lean="none: Mathlib không có lớp đặc trưng của các phân thớ vectơ"}
Cho $\Sigma$ là một mặt cầu đồng luân có định hướng có số chiều $7$. Nó là biên của một 8-đa tạp compact 3-liên thông có định hướng $W$. Số
$$ \mu(\Sigma) = \frac{p_1^2[W] - 4\sigma(W)}{2^7 \cdot 7} \in \mathbb{Q}/\mathbb{Z} $$ {#eq:exot-eells-kuiper}
không phụ thuộc vào $W$, và $28\mu(\Sigma)$ là một số nguyên modulo $28$. Ánh xạ $28\mu \colon \Theta_7 \to \mathbb{Z}/28$ là một đẳng cấu.
:::

Vậy hai mặt cầu đồng luân 7 chiều vi phôi với nhau qua một ánh xạ bảo toàn định hướng khi và chỉ khi chúng có cùng $\mu$. Với $M_{h,1-h}$, ta có $p_1^2 = 4k^2$ và $\sigma = 1$, trong đó $k = 2h - 1$. Vậy
$$ 28 \, \mu(M_{h,1-h}) = \frac{4k^2 - 4}{32} = \frac{k^2 - 1}{8} = \frac{h(h-1)}{2} \bmod 28 . $$ {#eq:exot-mu-bundle}
Với đa tạp của phép dán ống, $28\mu(\Sigma_E) = -32/32 = -1$. Vậy $\Sigma_E$ là một phần tử sinh, như phần 3 của @thm:exot-kervaire-milnor nói.

*Quan hệ với $\ell$.* Ta có $32 \cdot 28\mu = p_1^2 - 4\sigma$. Modulo $7$, đẳng thức này là $4 \cdot 28\mu \equiv p_1^2 - 4\sigma$. Nhân với $2$, ta được $28\mu \equiv 2p_1^2 - 8\sigma \equiv \ell$. Vậy $\ell$ là $28\mu$ modulo $7$.

::: example ex:exot-sixteen (Những mặt cầu nào là các phân thớ?)
Khi $h$ chạy qua mọi số nguyên, các số $h(h-1)/2$ modulo $28$ là
$$ 0, 1, 3, 6, 7, 8, 10, 13, 14, 15, 17, 20, 21, 22, 24, 27 . $$ {#eq:exot-sixteen}
Đó là $16$ giá trị. Vậy $16$ trong số $28$ lớp có định hướng là các phân thớ mặt cầu $M_{h,1-h}$: mặt cầu chuẩn tắc và $15$ trong số $27$ mặt cầu lạ. Với các định hướng ngược lại, có thêm bốn giá trị mới, đó là $4$, $11$, $18$ và $25$. Vậy khi không có định hướng, $11$ trong số $15$ cấu trúc trơn là các phân thớ như thế. Số $27 = -1$ có xuất hiện, chẳng hạn với $h = 11$, vì $55 = 2 \cdot 28 - 1$. Vậy $\Sigma_E$ là một trong các phân thớ của Milnor, đó là $M_{11,-10}$.
:::

Crowley và Escher phân loại mọi đa tạp $M_{h,j}$, kể cả các đa tạp có $h + j \neq \pm 1$ [@crowleyescher2003].

## Các phương trình

Một đa thức phức cho ta một loại công thức thứ hai. Cho $f = z_1^{a_1} + \dots + z_5^{a_5}$ với các số mũ $a_i \geq 2$. Tập $f = 0$ trong $\mathbb{C}^5$ có một điểm kỳ dị tại gốc tọa độ. *Link* của điểm này, tức là giao của tập đó với một mặt cầu quanh gốc tọa độ, là
$$ \Sigma(a_1, \dots, a_5) = \{ z \in \mathbb{C}^5 : f(z) = 0 , \ |z| = 1 \} , $$ {#eq:exot-brieskorn}
một đa tạp trơn có số chiều $7$. Brieskorn tìm ra khi nào một link như thế là một mặt cầu đồng luân, và nó nằm trong lớp nào [@brieskorn1966]. Cả 28 link $\Sigma(6r - 1, 3, 2, 2, 2)$ với $r = 1, \dots, 28$ đại diện cho tất cả $28$ phần tử của $\Theta_7$. @exr:exot-brieskorn hỏi thêm về điều này.

Vậy một mặt cầu lạ có thể là tập nghiệm của hai phương trình ngắn. Gromoll và Meyer mô tả một trong các mặt cầu này như một thương của một nhóm ma trận. Vì thế nó có một mêtric với độ cong thiết diện không âm ở mọi nơi [@gromollmeyer1974].

## Các số chiều không có mặt cầu lạ

Bảng trên có giá trị $1$ với $n = 5$, $6$ và $12$. Trong những số chiều nào, mặt cầu chỉ có một cấu trúc trơn?

::: theorem thm:exot-wang-xu (Wang và Xu, phát biểu không chứng minh) {lean="none: Mathlib không có các nhóm đồng luân ổn định của các mặt cầu"}
Các số chiều lẻ $n$ mà mỗi đa tạp đồng phôi với $S^n$ đều vi phôi với $S^n$ là đúng các số $1$, $3$, $5$ và $61$.
:::

Chứng minh có trong [@wangxu2017]. Trường hợp $61$ cần một phép tính dài về các nhóm đồng luân ổn định. Với các số chiều chẵn $n > 4$, các ví dụ đã biết là $6$, $12$ và $56$, và có giả thuyết rằng không có số nào khác [@isaksenwangxu2023].

*Câu hỏi của Kervaire.* Xét nhóm $bP_{4k+2}$ trong phần 2 của @thm:exot-kervaire-milnor. Nhóm này có đúng một phần tử khi và chỉ khi một bất biến nào đó nhận giá trị $1$ trên một đa tạp có khung pháp nào đó có số chiều $4k + 2$. Điều này xảy ra trong các số chiều $2$, $6$, $14$, $30$ và $62$. Hill, Hopkins và Ravenel chứng minh rằng ngoài các số chiều đó, nó chỉ có thể xảy ra trong nhiều nhất một số chiều nữa, là $126$ [@hillhopkinsravenel2016]. Với trường hợp cuối cùng này, Lin, Wang và Xu có một chứng minh rằng điều đó thật sự xảy ra, trong một bản thảo năm 2024 [@linwangxu2024].

*Số chiều 4.* Chưa có chứng minh nào đã qua bình duyệt quyết định được liệu có một mặt cầu lạ 4 chiều hay không (xem phần ghi chú). Các phương pháp của chương này không nói gì về câu hỏi đó. Một mặt cầu đồng luân 4 chiều thì đồng phôi với $S^4$ [@freedman1982], và nó đại diện cho $0$ trong $\Theta_4 = 0$. Bước cuối cùng để đến một vi phôi còn thiếu.

::: check chk:exot-table
1. Hãy tính $|bP_{12}|$ từ @eq:exot-bp-order.
2. Trong các mặt cầu $M_{h,1-h}$ với $1 \leq h \leq 4$, những mặt cầu nào vi phôi với $S^7$?
3. Ta có $\ell(M_{7,-6}) = 0$. Có phải $M_{7,-6}$ là một mặt cầu lạ không?
4. Hãy biểu diễn $[M_{3,-2}]$ như một bội của $[M_{2,-1}]$ trong $\Theta_7$.
:::
