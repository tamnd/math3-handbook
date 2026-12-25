---
title: Tốc độ tăng
source: content/D2-combinatorics/06-transfer-matrix/06-tfm-growth.md
source_hash: "17c75c95"
translator: agent
reviewed_by: ""
---

Một hàm sinh hữu tỉ cho các số đếm chính xác, nhưng thường bạn muốn biết chúng tăng nhanh đến đâu. Câu trả lời là nghiệm của mẫu số gần 0 nhất, và với một ma trận chuyển thì đó là trị riêng lớn nhất. Mục này phát biểu định lý Perron và Frobenius làm cho điều này chính xác, và tính tốc độ tăng của các số đếm trong chương này.

## Nghiệm trội

Giả sử $a_n$ có một hàm sinh hữu tỉ $P(x)/Q(x)$ với $Q(0) = 1$, và viết $Q(x) = \prod_i (1 - \lambda_i x)^{e_i}$ với các số $\lambda_i$ khác nhau. Theo phân thức đơn giản của D1 (@rem:gf-partial-fractions), $a_n$ là tổng các số hạng $p_i(n) \lambda_i^n$ với $n$ lớn, trong đó $p_i$ là một đa thức bậc nhỏ hơn $e_i$. Nếu một $\lambda_i$, chẳng hạn $\rho$, có giá trị tuyệt đối lớn hơn mọi giá trị khác và $e_i = 1$, thì số hạng của nó thắng:
$$ a_n = C \rho^n + O(r^n) \quad \text{với mỗi } r \text{ thỏa } \lvert \lambda_j \rvert < r < \rho \text{ với } j \ne i , $$ {#eq:tfm-dominant}
trong đó $C$ là một hằng số, khác 0 trừ khi $P$ có thừa số $1 - \rho x$. Với các hành trình trong một đồ thị, các $\lambda_i$ là các trị riêng của $A$, theo @prop:tfm-cramer-entries, vì $x^m p_A(1/x) = \prod (1 - \lambda x)$ lấy trên các trị riêng $\lambda$ tính cả bội. Với một ma trận có các phần tử không âm, định lý Perron và Frobenius cho biết khi nào một $\rho$ như vậy tồn tại.

::: theorem thm:tfm-growth (Perron và Frobenius) {lean="none: Perron-Frobenius is not in Mathlib, and A2 is not importable from D2"}
Cho $A$ là một ma trận vuông có các phần tử không âm, và giả sử một lũy thừa $A^N$ nào đó có mọi phần tử dương. Khi đó $A$ có một trị riêng dương $\rho$ có bội đại số 1, mọi trị riêng khác $\lambda$ có $\lvert \lambda \rvert < \rho$, và có các vectơ $\mathbf{v}$ và $\mathbf{u}$ với các phần tử dương sao cho $A \mathbf{v} = \rho \mathbf{v}$ và $\mathbf{u}^{\mathsf T} A = \rho \mathbf{u}^{\mathsf T}$. Với mọi $i$ và $j$,
$$ (A^n)_{ij} = \frac{v_i u_j}{\mathbf{u}^{\mathsf T} \mathbf{v}} \, \rho^n + O(r^n) $$
với một $r < \rho$ nào đó.
:::

Ta phát biểu định lý không chứng minh. Với một ma trận ngẫu nhiên nó là @thm:perron-positive, với $\rho = 1$ và $\mathbf{u}$ là vectơ toàn số một, và tập A2 chứng minh nó trong trường hợp tổng quát. Giả thiết nói rằng đồ thị của $A$ liên thông mạnh, mỗi trạng thái đều đến được mỗi trạng thái, và độ dài các hành trình đóng của nó không có ước chung lớn hơn 1. Khi giả thiết đúng, số hành trình độ dài $n$ giữa hai trạng thái bất kỳ tăng như $\rho^n$, và giới hạn của $(\log a_n)/n$ là $\log \rho$. Trong nghiên cứu các mã có ràng buộc, giới hạn này được gọi là [entropy]{.idx} của ràng buộc, và với lôgarit cơ số 2 nó là số bit mà mỗi chữ cái có thể mang.

## Tốc độ tăng trong chương này

Với các từ không có hai số một kề nhau, ma trận có các hàng $(1, 1)$ và $(1, 0)$, bình phương của nó dương, và $\rho$ là nghiệm của $\lambda^2 - \lambda - 1$, tức là [[golden-ratio|tỉ số vàng]] $\varphi \approx 1.618$. Vậy ràng buộc mang $\log_2 \varphi \approx 0.694$ bit mỗi chữ cái. Các từ không có ba số một kề nhau có nghiệm lớn nhất của $\lambda^3 - \lambda^2 - \lambda - 1$, khoảng 1.839, và các từ có các dãy liền lẻ lại có $\varphi$, như số đếm $2F_n$ của chúng cho thấy.

Các từ tránh một mẫu độ dài 4 có mẫu số $x^4 + (1 - 2x) c_w(x)$, và tốc độ tăng là nghịch đảo của nghiệm nhỏ nhất của nó. Các mẫu chồng lên chính nó nhiều hơn được tránh bởi nhiều từ hơn:

| mẫu $w$ | $c_w(x)$ | tốc độ tăng | thời gian chờ trung bình |
|---|---|---|---|
| 0011 | $1$ | 1.839 | 16 |
| 0110 | $1 + x^3$ | 1.867 | 18 |
| 0101 | $1 + x^2$ | 1.883 | 20 |
| 0000 | $1 + x + x^2 + x^3$ | 1.928 | 30 |

Các phép lát domino của dải $3 \times n$ cho thấy vì sao định lý cần các hành trình đóng không có ước chung. Đồ thị của @fig:tfm-domino-states liên thông mạnh, nhưng mỗi hành trình đóng có độ dài chẵn, vì mỗi bước đổi số hàng trong trạng thái từ chẵn sang lẻ hoặc ngược lại. Vậy không lũy thừa nào của ma trận là dương. Các trị riêng của nó đi theo cặp $\pm \lambda$, các số đếm $t_n$ bằng 0 với $n$ lẻ, và với $n$ chẵn chúng tăng như $(2 + \sqrt 3)^{n/2}$, khoảng $1.932^n$. @fig:tfm-growth vẽ lôgarit của ba trong các số đếm này.

::: figure fig:tfm-growth {fig=d2-tfm-growth width=0.85}
Các số $\log_2 a_n$ theo $n$ cho các từ không có hai số một kề nhau, các từ không có ba số một kề nhau, và các phép lát domino của dải $3 \times n$ tại $n$ chẵn, mỗi loại một màu. Các điểm nằm gần các đường thẳng có hệ số góc $\log_2 \rho$, khoảng 0.694, 0.879 và 0.950.
:::

Với các bảng vuông, lôgarit của @eq:tfm-kasteleyn là một tổng Riemann. Kasteleyn, cùng Temperley và Fisher, đã tìm ra rằng số phép lát của bảng $n \times n$ tăng như $e^{G n^2/\pi}$, trong đó $G = 1 - \tfrac{1}{9} + \tfrac{1}{25} - \tfrac{1}{49} + \dots \approx 0.916$ là hằng số Catalan. Vậy mỗi ô của một bảng lớn đóng góp một thừa số khoảng $e^{G/\pi} \approx 1.3385$ vào số đếm. Một ma trận chuyển độ rộng $m$ cho một tốc độ tăng theo mỗi cột, và căn bậc $m$ của nó dần tới số này khi $m$ tăng.

::: check chk:tfm-growth
1. Tìm tốc độ tăng của số từ trên 0, 1 và 2 không có hai chữ cái kề nhau nào bằng nhau.
2. Có lũy thừa nào của ma trận của các từ có dãy liền lẻ là dương không? Giải thích câu trả lời từ đồ thị của bốn trạng thái.
3. Dùng bảng để quyết định mẫu nào trong 0011 và 0101 được tránh bởi nhiều từ độ dài 20 hơn.
:::
