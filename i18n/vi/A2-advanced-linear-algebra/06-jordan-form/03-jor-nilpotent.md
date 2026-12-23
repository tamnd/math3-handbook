---
title: Toán tử lũy linh
source: content/A2-advanced-linear-algebra/06-jordan-form/03-jor-nilpotent.md
source_hash: "05209850"
translator: agent
reviewed_by: ""
---

Trên mỗi không gian riêng suy rộng $G_\lambda$, toán tử $T - \lambda$ lũy linh. Vậy dạng Jordan quy về một câu hỏi: một toán tử lũy linh trông như thế nào trong một cơ sở tốt? Trong mục này $N$ là một toán tử lũy linh trên $V$, với $\dim V = n$. Các hạng của nó là $r_k = \operatorname{rank} N^k$, với $r_0 = n$.

::: definition def:jor-chain (Xích Jordan)
Cho $u \neq 0$, và gọi $k \geq 1$ là số nhỏ nhất với $N^k u = 0$. Danh sách
$$ N^{k-1} u, \; N^{k-2} u, \; \dots, \; N u, \; u $$
là **xích Jordan** của $N$ sinh bởi $u$, gọi tắt là xích của $u$. Độ dài của nó là $k$. Vectơ đầu tiên $N^{k-1} u$ là một vectơ riêng của $N$ ứng với trị riêng $0$. Một **cơ sở xích** của $V$ cho $N$ là một cơ sở là hợp của các xích rời nhau.
:::

::: lean def:jor-chain
:::

Toán tử $N$ dời mỗi vectơ của một xích sang trái một vị trí, và đưa vectơ đầu tiên về $0$. Vậy trong một cơ sở xích, ma trận của $N$ là chéo khối, với mỗi xích một khối. Khối của một xích độ dài $k$ là ma trận cỡ $k \times k$ có các số một ngay phía trên đường chéo và các số không ở mọi chỗ khác. Cột $j$ của nó là $e_{j-1}$, vì $N$ đưa vectơ thứ $j$ của xích tới vectơ thứ $(j-1)$. Đó là các ma trận của @fig:jor-opening.

::: example ex:jor-chains (Một cơ sở xích)
Lấy $N = A - 2I$ của @ex:jor-four. Vectơ $e_1$ sinh ra xích
$$ N^2 e_1 = (1, 0, 1, 2), \qquad N e_1 = (0, -1, 0, -1), \qquad e_1, $$
có độ dài $3$, vì $N^3 = 0$. Vectơ riêng $N^2 e_1$ nằm trong mặt phẳng $\ker N$, sinh bởi $(1, 0, 1, 0)$ và $e_4$. Vectơ $e_4$ cũng thuộc $\ker N$, và nó không phải là bội của $N^2 e_1$. Vậy $e_4$ sinh ra một xích độ dài $1$. Bốn vectơ này tạo thành một cơ sở xích. Với $S = [\, N^2 e_1 \mid N e_1 \mid e_1 \mid e_4 \,]$,
$$ S^{-1} N S = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}. $$
@fig:jor-chain-basis vẽ hai xích này.
:::

::: figure fig:jor-chain-basis {fig=a2-jor-chain-basis width=0.85}
Cơ sở xích của @ex:jor-chains. Mỗi mũi tên là một bước của $N = A - 2I$. Xích của $e_1$ có độ dài $3$ và xích của $e_4$ có độ dài $1$. Cả hai xích đều kết thúc trong $\ker N$, và các mũi tên cuối cùng đi tới $0$.
:::

::: lemma lem:jor-chain-independent (Một xích là độc lập) {lean="none: thư viện này chỉ chứng minh kết quả này bên trong định lý về cơ sở xích, và chưa phát biểu riêng kết quả này"}
Các vectơ của một xích độc lập tuyến tính.
:::

::: proof
Giả sử $\sum_{j=0}^{k-1} a_j N^j u = 0$, và có một $a_j \neq 0$. Gọi $i$ là chỉ số nhỏ nhất với $a_i \neq 0$. Áp dụng $N^{k-1-i}$. Mỗi số hạng với $j > i$ trở thành $a_j N^{k-1-i+j} u = 0$, vì $k - 1 - i + j \geq k$. Phần còn lại là $a_i N^{k-1} u = 0$. Nhưng $N^{k-1} u \neq 0$, nên $a_i = 0$, mâu thuẫn.
:::

Một xích không phải lúc nào cũng lấp đầy $V$, như @ex:jor-chains cho thấy. Định lý nói rằng luôn có một tập các xích lấp đầy được.

::: theorem thm:jor-nilpotent-structure (Cơ sở xích tồn tại)
Mọi toán tử lũy linh $N$ trên một không gian hữu hạn chiều $V \neq \{0\}$ đều có một cơ sở xích.
:::

::: proof
Ta quy nạp theo $n = \dim V$. Nếu $N = 0$, thì mọi cơ sở đều là cơ sở xích, với các xích độ dài $1$. Điều này bao gồm trường hợp $n = 1$. Giả sử $N \neq 0$. Một toán tử lũy linh không đơn ánh, nên $W = N(V)$ có số chiều nhỏ hơn $n$. Nó bất biến dưới $N$, và $N|_W$ lũy linh. Nếu $W = \{0\}$ thì $N = 0$, nên $W \neq \{0\}$, và theo giả thiết quy nạp $W$ có một cơ sở xích với các xích độ dài $k_1, \dots, k_s$, sinh bởi $w_1, \dots, w_s$.

Mỗi $w_i$ nằm trong $N(V)$, nên $w_i = N u_i$ với một $u_i$ nào đó. Xích của $u_i$ là xích của $w_i$ thêm $u_i$ vào cuối, và nó có độ dài $k_i + 1$. Vectơ đầu tiên của nó $N^{k_i} u_i = N^{k_i - 1} w_i$ nằm trong $\ker N$. $s$ vectơ đầu tiên này là một phần của cơ sở của $W$, nên chúng độc lập. Bổ sung chúng thành một cơ sở của $\ker N$ bằng các vectơ $z_1, \dots, z_t$, mỗi vectơ là một xích độ dài $1$.

Ta khẳng định rằng các xích dài hơn và các $z_l$ tạo thành một cơ sở của $V$. Số lượng của chúng là
$$ \sum_{i=1}^{s} (k_i + 1) + t = \dim W + (s + t) = \dim N(V) + \dim \ker N = n, $$
theo định lý hạng và số khuyết. Vậy chỉ cần chứng tỏ chúng độc lập. Giả sử
$$ \sum_{i=1}^{s} \sum_{j=0}^{k_i} a_{ij} N^j u_i + \sum_{l=1}^{t} c_l z_l = 0. $$
Áp dụng $N$. Các số hạng với $j = k_i$ và các $z_l$ đi tới $0$, và phần còn lại là $\sum_i \sum_{j < k_i} a_{ij} N^j w_i = 0$. Đây là các vectơ của cơ sở xích của $W$, nên $a_{ij} = 0$ với $j < k_i$. Phần còn lại là $\sum_i a_{i k_i} N^{k_i} u_i + \sum_l c_l z_l = 0$, một tổ hợp của một cơ sở của $\ker N$. Vậy mọi hệ số đều bằng $0$.
:::

::: lean thm:jor-nilpotent-structure
:::

Chứng minh này là một thuật toán, nhưng có một cách nhanh hơn để biết độ dài của các xích, mà không cần cơ sở nào. Hãy viết các xích thành các cột điểm, cạnh nhau, xích dài nhất trước. Đặt vectơ đầu tiên của mỗi xích, tức vectơ riêng, ở hàng trên cùng. Khi đó $N$ dời mỗi điểm lên một hàng, và đưa các điểm của hàng trên cùng về $0$.

::: definition def:jor-dot-diagram (Biểu đồ điểm) {lean="none: biểu đồ điểm là một hình vẽ độ dài các xích, và thư viện này cho các độ dài đó dưới dạng số, không dưới dạng biểu đồ"}
Giả sử $N$ có một cơ sở xích với các xích độ dài $k_1 \geq k_2 \geq \dots \geq k_s$. **Biểu đồ điểm** của cơ sở xích này có $s$ cột điểm, thẳng hàng ở phía trên, với $k_i$ điểm ở cột $i$.
:::

Các cột của biểu đồ điểm cho các độ dài $k_1 \geq \dots \geq k_s$, một [phân hoạch]{.idx} của $n$. Các hàng cho một phân hoạch thứ hai của $n$, phân hoạch liên hợp: hàng $j$ có một điểm cho mỗi xích có độ dài ít nhất $j$. Mệnh đề tiếp theo đọc các hàng từ các hạng.

::: proposition prop:jor-dot-rows (Các hàng của biểu đồ điểm) {lean="none: phát biểu dùng các hàng của biểu đồ điểm như các tập vectơ, mà thư viện này không có"}
Cho $N$ lũy linh, với các hạng $r_k = \operatorname{rank} N^k$. Trong biểu đồ điểm của mọi cơ sở xích của $N$:

1. các điểm ở các hàng $1$ đến $k$ tạo thành một cơ sở của $\ker N^k$;
2. hàng $k$ có $r_{k-1} - r_k$ điểm;
3. số xích có độ dài đúng bằng $k$ là $r_{k-1} - 2 r_k + r_{k+1}$.
:::

::: proof
Toán tử $N^k$ dời mỗi điểm lên $k$ hàng, và đưa một điểm về $0$ khi nó sẽ ra khỏi hàng trên cùng. Vậy $N^k$ đưa các điểm ở các hàng $1$ đến $k$ về $0$, và đưa các điểm còn lại tới các điểm phân biệt của biểu đồ. Ảnh của các điểm nằm dưới hàng $k$ là các vectơ cơ sở phân biệt, nên chúng độc lập, và hạng của $N^k$ là số điểm nằm dưới hàng $k$. Vậy số điểm ở các hàng $1$ đến $k$ là $n - r_k = \dim \ker N^k$, và chúng nằm trong $\ker N^k$. Điều này chứng minh phần 1. Hàng $k$ có $(n - r_k) - (n - r_{k-1}) = r_{k-1} - r_k$ điểm, đó là phần 2. Một xích có độ dài đúng bằng $k$ khi nó có một điểm ở hàng $k$ và không có điểm nào ở hàng $k + 1$, điều này cho phần 3.
:::

Vậy biểu đồ điểm không phụ thuộc vào cơ sở xích: mọi cơ sở xích của $N$ có cùng số xích với mỗi độ dài. @fig:jor-dot-diagram vẽ một toán tử lũy linh trên một không gian số chiều $7$ với các xích độ dài $4$, $2$ và $1$.

::: figure fig:jor-dot-diagram {fig=a2-jor-dot-diagram width=0.8}
Biểu đồ điểm của một $N$ lũy linh với các xích độ dài $4$, $2$ và $1$, nên $n = 7$. Các hạng là $r_0, \dots, r_4 = 7, 4, 2, 1, 0$. Hàng $k$ có $r_{k-1} - r_k$ điểm: $3, 2, 1, 1$. Các cột cho phân hoạch $4 + 2 + 1$ và các hàng cho phân hoạch liên hợp $3 + 2 + 1 + 1$.
:::

Với $N = A - 2I$ của @ex:jor-four, các hạng $4, 2, 1, 0$ cho các hàng có $2$, $1$ và $1$ điểm. Biểu đồ có một cột $3$ điểm và một cột $1$ điểm, như trong @ex:jor-chains. Độ dài của xích dài nhất là số hàng, số $k$ nhỏ nhất với $N^k = 0$. Vậy $m_N = x^{k_1}$. Số xích là độ dài của hàng trên cùng, $\dim \ker N$.

::: check chk:jor-nilpotent
Một ma trận lũy linh $N$ cỡ $6 \times 6$ có $\operatorname{rank} N = 3$, $\operatorname{rank} N^2 = 1$ và $N^3 = 0$. Hãy vẽ biểu đồ điểm của nó, và cho biết độ dài các xích của nó.
:::
