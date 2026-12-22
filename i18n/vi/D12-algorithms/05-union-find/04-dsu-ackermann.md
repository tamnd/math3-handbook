---
title: "Hàm Ackermann"
source: content/D12-algorithms/05-union-find/04-dsu-ackermann.md
source_hash: "331239ec"
translator: agent
reviewed_by: ""
---

Hàm tháp $t(j)$ đến từ việc lặp $x \mapsto 2^x$. Cận tốt hơn của @sec:dsu-alpha cần một hàm tăng nhanh hơn mọi chồng hữu hạn các lần lặp như vậy. Hàm Ackermann dựng một dãy hàm trong đó mỗi hàm lặp hàm đứng trước nó.

::: definition def:dsu-ackermann (Hàm Ackermann)
Với các số nguyên $k \geq 0$ và $j \geq 0$, **hàm Ackermann** là
$$ A_0(j) = j + 1, \qquad A_k(j) = A_{k-1}^{(j+1)}(j) \quad (k \geq 1) , $$
trong đó $f^{(i)}$ là $f$ được áp dụng $i$ lần, và $f^{(0)}$ là hàm đồng nhất.
:::

::: lean def:dsu-ackermann
:::

Vậy $A_k$ áp dụng $A_{k-1}$ vào $j$ đúng $j + 1$ lần. Mức $k$ cho biết phép lặp được lồng bao nhiêu lần. Dạng này là dạng của [@cormen2022, Section 19.4]. Các sách khác dùng các dạng khác có cùng tốc độ tăng, và @sec:dsu-lean cho thấy dạng của Mathlib.

::: proposition prop:dsu-ackermann-values (Các giá trị của hàm Ackermann)
Với mọi $k \geq 0$ và $j \geq 0$:

1. $A_k(j) > j$, và $A_k$ tăng thực sự theo $j$;
2. $A_k(j) \geq A_{k-1}(j)$ với $k \geq 1$, với dấu bằng chỉ khi $j = 0$, khi đó $A_k(0) = 1$;
3. $A_1(j) = 2j + 1$ và $A_2(j) = 2^{j+1}(j + 1) - 1$;
4. $A_3(1) = 2047$, và $A_4(1) > 2^{2048}$.
:::

::: proof
Với tính chất 1, dùng quy nạp theo $k$. $A_0$ có cả hai tính chất. Nếu $A_{k-1}$ có chúng, thì mỗi lần áp dụng $A_{k-1}$ làm một số lớn hơn, nên $A_k(j) > j$. Với $j < j'$, hàm lặp $A_{k-1}^{(j+1)}$ là tăng, nên $A_{k-1}^{(j+1)}(j) < A_{k-1}^{(j+1)}(j') \le A_{k-1}^{(j'+1)}(j')$. Bước cuối đúng vì thêm một lần áp dụng làm một số lớn hơn.

Với tính chất 2, $A_k(j) = A_{k-1}^{(j+1)}(j)$ áp dụng $A_{k-1}$ ít nhất một lần. Một lần áp dụng thêm làm số đó lớn hơn, nên $A_k(j) \ge A_{k-1}(j)$, với dấu bằng đúng khi $j + 1 = 1$. Khi đó $A_k(0) = A_{k-1}(0) = \dots = A_0(0) = 1$.

Với tính chất 3, $A_0^{(i)}(j) = j + i$, nên $A_1(j) = j + (j + 1) = 2j + 1$. Bằng quy nạp theo $i$, $A_1^{(i)}(j) = 2^i (j + 1) - 1$, vì $2(2^i(j + 1) - 1) + 1 = 2^{i+1}(j + 1) - 1$. Đặt $i = j + 1$.

Với tính chất 4, $A_3(1) = A_2(A_2(1)) = A_2(7) = 2^8 \cdot 8 - 1 = 2047$. Khi đó $A_4(1) = A_3(A_3(1)) = A_3(2047)$. Theo tính chất 2, giá trị này ít nhất bằng $A_2(2047) = 2^{2048} \cdot 2048 - 1 > 2^{2048}$.
:::

::: lean prop:dsu-ackermann-values
:::

Cận cho $A_4(1)$ là yếu. $A_3(2047)$ áp dụng $A_2$ vào 2047 đúng 2048 lần, và mỗi lần áp dụng gần như lấy 2 mũ số đó. Vậy $A_4(1)$ là một tháp gồm khoảng 2048 số hai. @fig:dsu-ackermann đo các giá trị trên thang của lôgarit lặp, thang đếm chiều cao của một tháp. Các giá trị của $A_0$, $A_1$ và $A_2$ ở gần đáy. $A_3(j)$ leo khoảng một bậc cho mỗi bậc của $j$, và $A_4(1)$ ở cao xa phía trên hình.

::: figure fig:dsu-ackermann {fig=d12-dsu-ackermann width=0.9}
Các giá trị $A_k(j)$ với $k \le 3$ và $j \le 6$, trên thang của một dạng trơn của $\log^{*}$. Dạng đó là $x - 1$ với $0 < x \le 1$ và là $1$ cộng giá trị của nó tại $\log_2 x$ với $x > 1$, nên nó bằng $j$ tại tháp $t(j)$. Mũi tên đánh dấu $A_4(1)$, gần 2052 trên thang này.
:::

## Hàm ngược

::: definition def:dsu-inverse-ackermann (Hàm Ackermann ngược)
Với một số nguyên $n \geq 1$, **hàm Ackermann ngược** là
$$ \alpha(n) = \min \{ k \geq 0 : A_k(1) \geq n \} . $$
:::

::: lean def:dsu-inverse-ackermann
:::

Các giá trị $A_k(1)$ là 2, 3, 7, 2047 với $k = 0, 1, 2, 3$, và $A_4(1)$ lớn hơn $2^{2048}$. Vậy $\alpha(n) = 0$ với $n \le 2$, $\alpha(3) = 1$, $\alpha(n) = 2$ với $4 \le n \le 7$, và $\alpha(n) = 3$ với $8 \le n \le 2047$. Hàm $\alpha$ không giảm, và nó không bị chặn: với mỗi $k$, $\alpha(A_k(1) + 1) > k$.

::: proposition prop:dsu-alpha-small (Hàm ngược là nhỏ)
$\alpha(n) \le 4$ với mọi $n \le 2^{2048}$. Nói riêng, $\alpha(n) \le 4$ với mọi $n \le 10^{616}$.
:::

::: proof
$A_4(1) > 2^{2048}$ theo @prop:dsu-ackermann-values, nên $k = 4$ nằm trong tập của @def:dsu-inverse-ackermann với mỗi $n \le 2^{2048}$. Và $10^{616} < 2^{2048}$, vì $2^{2048}$ có 617 chữ số thập phân.
:::

::: lean prop:dsu-alpha-small
:::

Một máy tính có $10^{80}$ bit không thể chứa nhiều hơn $10^{80}$ phần tử, nên trong mỗi ứng dụng thực tế $\alpha(n) \le 4$. Hàm này tăng chậm hơn $\log^{*}$. Với $n \geq 2$, $\alpha(n) \le \log^{*} n + 1$, vì $A_k(1) \geq t(k - 1)$ với $k \geq 2$ (@exr:dsu-alpha-small).

## Hàm Ackermann năm 1928

W. Ackermann định nghĩa một hàm ba đối số năm 1928 [@ackermann1928]. Đó là ví dụ đầu tiên về một hàm mà một chương trình có thể tính nhưng không đệ quy nguyên thủy. Nói đại khái, các hàm đệ quy nguyên thủy là các hàm mà các chương trình tính bằng các vòng lặp có số lượt được cố định trước khi mỗi vòng lặp bắt đầu. Mỗi hàm như vậy tăng chậm hơn hàm $n \mapsto A_k(n)$ với một $k$ cố định nào đó, nên đường chéo $n \mapsto A_n(n)$ không phải là một trong số chúng. F5 trình bày đệ quy nguyên thủy, và @sec:dsu-lean cho thấy phát biểu trong Mathlib.

::: check chk:dsu-ackermann
1. Tính $A_1(3)$, $A_2(2)$ và $A_2(3)$.
2. Tính $\alpha(5)$, $\alpha(100)$ và $\alpha(10^6)$.
3. $A_3(0)$ có lớn hơn $A_2(0)$ không?
:::
