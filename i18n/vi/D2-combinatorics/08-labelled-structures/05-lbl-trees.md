---
title: Cây gán nhãn và ánh xạ
source: content/D2-combinatorics/08-labelled-structures/05-lbl-trees.md
source_hash: "9a1d32b3"
translator: agent
reviewed_by: ""
---

Một cây có gốc là một gốc cùng với các cây treo từ nó, và các cây treo từ một đỉnh không có thứ tự. Với các cây không gán nhãn, điều này cần phép dựng đa tập và các chuỗi $H(x^k)$ (@thm:smb-rooted-trees). Với các cây gán nhãn, phép dựng tập hợp làm được việc đó, và phương trình ngắn gọn. Cũng các cây đó, nối thành các chu trình, mô tả mọi ánh xạ từ một tập hữu hạn vào chính nó.

## Cây có gốc gán nhãn

Gọi $\mathcal{T}$ là lớp các [[rooted-tree|cây có gốc]] có tập đỉnh là $[n]$ với một $n \ge 1$ nào đó. Bỏ gốc của một cây như vậy. Mỗi con của gốc trở thành gốc của một cây con, và các cây con nằm trên các tập nhãn chia $n - 1$ nhãn còn lại. Vậy một cây có gốc là gốc, một nguyên tử, cùng với một tập các cây có gốc, như trong @fig:lbl-tree-equation.

::: figure fig:lbl-tree-equation {fig=d2-lbl-tree-equation width=0.85}
Một cây có gốc trên $[9]$ với gốc 6 ở trên cùng. Ba cây con của nó, trên các tập nhãn $\{1, 4, 8\}$, $\{2, 9\}$ và $\{3, 5, 7\}$, mỗi cây một màu riêng. Cây là tích gán nhãn của gốc và tập ba cây con.
:::

::: theorem thm:lbl-tree-equation (Phương trình cây) {lean="none: needs labelled rooted trees and Lagrange inversion"}
Gọi $t_n$ là số cây có gốc trên $[n]$, và đặt $T(x) = \sum_{n \ge 1} t_n x^n/n!$. Khi đó
$$ \mathcal{T} \cong \mathcal{Z} \star \operatorname{SET}(\mathcal{T}) , \qquad T(x) = x \exp T(x) , $$ {#eq:lbl-tree-equation}
và $T(x)$ là chuỗi duy nhất có số hạng tự do 0 thỏa mãn phương trình này. Hơn nữa $t_n = n^{n-1}$.
:::

::: proof
Ánh xạ gửi một cây thành gốc của nó và tập các cây con của nó là một song ánh, vì gốc và các cây con cho lại cây. Ánh xạ ngược nối gốc với gốc của mỗi cây con. Vậy đẳng cấu đúng, và @thm:lbl-product và @thm:lbl-set-cycle cho phương trình.

Cho $S$ là một chuỗi bất kỳ với $s_0 = 0$ và $S = x \exp S$. Hệ số của $x^n$ trong $x \exp S$ là hệ số của $x^{n-1}$ trong $\exp S$, và nó chỉ phụ thuộc vào $s_1, \dots, s_{n-1}$. Vậy phương trình xác định $s_n$ từ các hệ số trước, và $S = T$ theo quy nạp theo $n$.

Với số đếm, công thức Cayley (@thm:cayley-formula) cho $n^{n-2}$ cây trên $[n]$ với $n \ge 2$. Mỗi cây có $n$ cách chọn gốc, nên $t_n = n^{n-1}$, và cả $t_1 = 1$.
:::

Phương trình xác định $T$, nên nó xác định các số $n^{n-1}$. Lặp nó cho $T = x + x^2 + \frac{3}{2} x^3 + \dots$, tức là $t_1, t_2, t_3 = 1, 2, 9$. Chương 12 đọc ra $t_n = n^{n-1}$ từ phương trình bằng phép nghịch đảo Lagrange, cho một chứng minh công thức Cayley không cần song ánh.

Một rừng có gốc trên $[n]$ là một tập các cây có gốc trên các tập nhãn chia $[n]$. Theo @thm:lbl-set-cycle, chuỗi của nó là $\exp T(x)$, và @eq:lbl-tree-equation nói rằng $\exp T(x) = T(x)/x$. Vậy số rừng có gốc trên $[n]$ bằng số cây có gốc trên $[n + 1]$ chia cho $n + 1$:
$$ \frac{(n + 1)^n}{n + 1} = (n + 1)^{n-1} . $$
Một song ánh trực tiếp thêm một đỉnh mới $n + 1$ làm gốc, nối với các gốc của rừng.

## Ánh xạ

::: definition def:lbl-mapping (Ánh xạ)
Một ánh xạ của $[n]$ là một hàm $f \colon [n] \to [n]$. **Đồ thị hàm** của nó là đồ thị có hướng trên $[n]$ với một cung từ $i$ đến $f(i)$ với mỗi $i$. Một điểm $i$ là tuần hoàn nếu $f^k(i) = i$ với một $k \ge 1$ nào đó.
:::

::: lean def:lbl-mapping
:::

Có $n^n$ ánh xạ của $[n]$, theo phép đếm các hàm của D1. @fig:lbl-mapping vẽ đồ thị hàm của một ánh xạ của $[12]$. Mỗi đỉnh có đúng một cung đi ra. Đi theo các cung từ một điểm $i$: các điểm $i, f(i), f^2(i), \dots$ nằm trong một tập hữu hạn, nên có hai điểm bằng nhau, và từ đó trở đi đường đi chạy quanh một chu trình.

::: figure fig:lbl-mapping {fig=d2-lbl-mapping width=0.9}
Đồ thị hàm của một ánh xạ của $[12]$. Nó có hai thành phần. Các điểm tuần hoàn 3, 7 và 11 tạo thành một chu trình, và điểm tuần hoàn 5 là một điểm bất động. Mỗi điểm tuần hoàn là gốc của một cây gồm các điểm đến nó đầu tiên, và mỗi cây có màu riêng. Các cung hướng về các chu trình.
:::

::: theorem thm:lbl-mappings (Ánh xạ) {lean="none: thư viện này chỉ có số các ánh xạ, chưa có phân tích và chuỗi"}
Gọi $\mathcal{M}$ là lớp các ánh xạ, với $m_n = n^n$. Khi đó $\mathcal{M} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{T}))$, và
$$ M(x) = \sum_{n \ge 0} n^n \frac{x^n}{n!} = \frac{1}{1 - T(x)} . $$ {#eq:lbl-mappings}
Các ánh xạ liên thông, có đồ thị hàm liên thông khi xem là đồ thị vô hướng, có chuỗi $\log \frac{1}{1 - T(x)}$.
:::

::: proof
Cho $f$ là một ánh xạ của $[n]$, và gọi $Z$ là tập các điểm tuần hoàn của nó. Nếu $i \in Z$ với $f^k(i) = i$, thì $f(i)$ cũng tuần hoàn, vì $f^k(f(i)) = f(i)$. Vậy $f$ gửi $Z$ vào $Z$. Nó là toàn ánh lên $Z$, vì $i = f(f^{k-1}(i))$, và một ánh xạ từ một tập hữu hạn lên chính nó là một hoán vị. Mỗi điểm $i$ đi đến $Z$, theo nhận xét trước hình. Gọi $r(i)$ là điểm tuần hoàn đầu tiên trên đường đi từ $i$.

Với $c \in Z$, các điểm $i$ có $r(i) = c$ và các cung từ $i$ đến $f(i)$ với $i \ne c$ tạo thành một cây với gốc $c$. Thật vậy, mỗi $i \ne c$ như vậy có một cung hướng về $c$, và đường đi từ $i$ kết thúc tại $c$. Vậy $f$ cho một tập các chu trình, các chu trình của $f$ trên $Z$, trong đó mỗi điểm tuần hoàn mang một cây có gốc. Ngược lại, một tập các chu trình cây như vậy cho lại $f$: gửi mỗi điểm không phải gốc đến cha của nó, và mỗi gốc đến gốc tiếp theo trên chu trình của nó. Các ánh xạ này là ngược của nhau. Vậy $\mathcal{M} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{T}))$, và chuỗi là $\exp \log \frac{1}{1 - T} = \frac{1}{1 - T}$.

Một thành phần của đồ thị hàm là một chu trình các cây. Vậy các ánh xạ liên thông tạo thành $\operatorname{CYC}(\mathcal{T})$, với chuỗi $\log \frac{1}{1 - T}$.
:::

Với $n = 3$, @eq:lbl-mappings cho $3! \, [x^3] (T + T^2 + T^3) = 6 \bigl( \frac32 + 2 + 1 \bigr) = 27 = 3^3$. Số ánh xạ liên thông của $[n]$ là $1, 3, 17, 142, 1569$ với $n \le 5$. Trong `examples/D2/labelled`, hàm `Mappings` tính $T$ bằng cách lặp $T \gets x \exp T$, rồi các hệ số của $1/(1 - T)$. Bài kiểm thử so sánh chúng với $n^n$ với $n \le 11$.

Cấu trúc của @thm:lbl-mappings là nền tảng của việc nghiên cứu các ánh xạ ngẫu nhiên, đứng sau [phương pháp rho của Pollard]{.idx} để phân tích các số nguyên ra thừa số. Một ánh xạ ngẫu nhiên của $[n]$ có trung bình khoảng $\sqrt{\pi n/2}$ điểm tuần hoàn, và Chương 11 cho các công cụ để ước lượng như vậy.

::: check chk:lbl-trees
1. Tính $t_4$ từ @eq:lbl-tree-equation bằng cách so sánh các hệ số của $x^4$, và kiểm tra nó với $4^3$.
2. Với ánh xạ $f$ của $[6]$ với $f = (2, 3, 1, 1, 4, 6)$ theo ký hiệu một dòng, tìm các điểm tuần hoàn và cây của mỗi điểm.
3. Đếm các rừng có gốc trên $[3]$ bằng cách liệt kê chúng theo số cây.
:::
