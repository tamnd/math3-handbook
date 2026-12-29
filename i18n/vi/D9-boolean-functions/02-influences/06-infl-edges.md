---
title: "Bất đẳng thức đẳng chu theo cạnh"
source: content/D9-boolean-functions/02-influences/06-infl-edges.md
source_hash: "b679244b"
translator: agent
reviewed_by: ""
---

Lấy một tập $A$ các điểm của hình lập phương, và cho $f$ bằng $-1$ trên $A$ và bằng $1$ ở ngoài $A$. Một cạnh của $Q_n$ mà $f$ có hai giá trị trên đó có một đầu trong $A$ và một đầu ở ngoài. Các cạnh này tạo thành *biên cạnh* $\partial A$. Theo @sec:infl-influence, $\mathbf{I}[f] = 2 |\partial A| / 2^n$, nên một cận dưới cho tổng độ ảnh hưởng là một cận dưới cho biên. Bất đẳng thức Poincaré cho một cận như vậy: với $\alpha = \mu(A)$, $\operatorname{Var}(f) = 4 \alpha (1 - \alpha)$, nên $\mathbf{I}[f] \ge 4 \alpha (1 - \alpha)$. Với các tập nhỏ, cận này yếu.

::: example ex:infl-three-eighths (Một tập có độ đo 3/8)
Trong $\{-1, 1\}^3$, lấy ba điểm $(1, 1, 1)$, $(-1, 1, 1)$, $(-1, -1, 1)$, tạo thành một đường đi có hai cạnh. Mỗi điểm có $3$ cạnh, nên có $9$ đầu cạnh nằm trong $A$. Hai cạnh bên trong $A$ dùng $4$ đầu trong số đó, và $|\partial A| = 9 - 4 = 5$. Vậy $\mathbf{I}[f] = \frac{2 \cdot 5}{8} = \frac{5}{4}$. Bất đẳng thức Poincaré chỉ cho $4 \cdot \frac{3}{8} \cdot \frac{5}{8} = \frac{15}{16}$. Một phép duyệt toàn bộ $56$ tập gồm ba điểm không tìm thấy biên nào nhỏ hơn $5$. Ba điểm không có cạnh nào giữa chúng có biên gồm $9$ cạnh.
:::

Ví dụ này cho thấy quy luật: một tập có nhiều cạnh bên trong thì có ít cạnh đi ra ngoài. Gọi $e(A)$ là số cạnh có cả hai đầu trong $A$. Mỗi điểm có $n$ cạnh, nên

$$ n |A| = 2 e(A) + |\partial A| . $$ {#eq:infl-degree-count}

Một hình lập phương con có nhiều cạnh bên trong. Cố định $k$ tọa độ bằng các dấu cho trước, và cho $A$ là tập gồm $2^{n-k}$ điểm có các dấu đó tại $k$ tọa độ này. Mỗi điểm của $A$ có $n - k$ điểm kề trong $A$ và $k$ điểm kề ở ngoài. Vậy $|\partial A| = k \, 2^{n-k}$ và $2 e(A) = (n - k) 2^{n-k} = |A| \log_2 |A|$.

**Bất đẳng thức đẳng chu theo cạnh của hình lập phương Boole** nói rằng không tập nào có cùng kích thước lại có nhiều cạnh bên trong hơn.

::: theorem thm:infl-edge-isoperimetry (Bất đẳng thức đẳng chu theo cạnh) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $A$ là một tập khác rỗng các điểm của $\{-1, 1\}^n$, có $a = |A|$ điểm. Khi đó

$$ 2 e(A) \le a \log_2 a , \qquad |\partial A| \ge a \, (n - \log_2 a) . $$

Dấu bằng xảy ra với mỗi hình lập phương con. Viết theo $\alpha = \mu(A) = a / 2^n$ và hàm $f$ bằng $-1$ trên $A$ và bằng $1$ ở ngoài $A$,

$$ \mathbf{I}[f] \ge 2 \alpha \log_2 \frac{1}{\alpha} . $$ {#eq:infl-isoperimetry}
:::

Kế hoạch của chứng minh, trong bốn dòng:

1. Hai cận là như nhau, theo @eq:infl-degree-count.
2. Cắt hình lập phương thành hai nửa theo tọa độ cuối, và dùng quy nạp cho mỗi nửa.
3. Mỗi cạnh giữa hai nửa nối một điểm của phần nhỏ hơn với bản sao của nó, nên số cạnh này không quá số điểm của phần nhỏ hơn.
4. Còn lại là một bất đẳng thức cho một số thực $t \in [0, 1]$, và một hàm lõm chứng minh nó.

::: proof
Theo @eq:infl-degree-count, $|\partial A| = n a - 2 e(A)$, nên cận thứ hai suy ra từ cận thứ nhất. Ngoài ra $\mathbf{I}[f] = 2 |\partial A| / 2^n \ge 2 \alpha (n - \log_2 a) = 2 \alpha \log_2 (2^n / a)$, chính là @eq:infl-isoperimetry. Ta chứng minh $2 e(A) \le a \log_2 a$ bằng quy nạp theo $n$.

Với $n = 1$, hình lập phương có hai điểm và một cạnh. Nếu $a = 1$, cả hai vế bằng $0$. Nếu $a = 2$, cả hai vế bằng $2$.

Cho $n \ge 2$. Với $b \in \{-1, 1\}$, gọi $A_b$ là tập các điểm $x' \in \{-1, 1\}^{n-1}$ với $(x', b) \in A$, và $a_b = |A_b|$. Ánh xạ $x_n \mapsto -x_n$ là một phép đối xứng của hình lập phương, nên ta có thể giả sử $a_1 \ge a_{-1}$. Khi đó $a_1 \ge 1$. Một cạnh bên trong $A$ nằm trong một trong hai nửa, hoặc nối $(x', 1)$ với $(x', -1)$, trong đó $x' \in A_1 \cap A_{-1}$. Có không quá $a_{-1}$ cạnh loại thứ ba này. Giả thiết quy nạp đúng với $A_1$, và đúng với $A_{-1}$ nếu tập này khác rỗng. Với quy ước $0 \log_2 0 = 0$,

$$ 2 e(A) \le a_1 \log_2 a_1 + a_{-1} \log_2 a_{-1} + 2 a_{-1} . $$

Ta còn phải chỉ ra rằng vế phải không vượt quá $(a_1 + a_{-1}) \log_2 (a_1 + a_{-1})$. Nếu $a_{-1} = 0$, hai vế bằng nhau. Trong trường hợp ngược lại, đặt $t = a_{-1} / a_1 \in (0, 1]$. Khi đó $a_{-1} \log_2 a_{-1} = a_1 t (\log_2 a_1 + \log_2 t)$ và $(a_1 + a_{-1}) \log_2 (a_1 + a_{-1}) = a_1 (1 + t)(\log_2 a_1 + \log_2 (1 + t))$. Các số hạng có $\log_2 a_1$ ở hai vế giống nhau. Sau khi chia cho $a_1$, ta còn phải chỉ ra $g(t) \ge 0$ với

$$ g(t) = (1 + t) \log_2 (1 + t) - t \log_2 t - 2t , \qquad 0 < t \le 1 . $$

Ta có $g(1) = 2 - 0 - 2 = 0$, và $g(t) \to 0$ khi $t \to 0$, vì $t \log_2 t \to 0$. Đặt $g(0) = 0$, khi đó $g$ liên tục trên $[0, 1]$. Với $0 < t < 1$,

$$ g''(t) = \frac{1}{\ln 2} \Big( \frac{1}{1 + t} - \frac{1}{t} \Big) < 0 . $$

Vậy $g$ lõm trên $[0, 1]$. Đồ thị của một hàm lõm nằm phía trên dây cung nối hai điểm đầu mút của nó. Giá trị ở cả hai đầu là $0$, nên $g \ge 0$ trên $[0, 1]$. Trường hợp dấu bằng với các hình lập phương con đã được tính trước định lý.
:::

Chứng minh đã dùng cấu trúc của hình lập phương ở đâu? Ở bước 3: mỗi nửa lại là một hình lập phương, và các cạnh giữa hai nửa tạo thành một cặp ghép hoàn hảo. Dấu bằng cần $\log_2 a = 2 e(A) / a$, một số hữu tỉ, nên $a$ là một lũy thừa của $2$. Với các kích thước này, @exr:infl-subcube-equality chỉ ra rằng các hình lập phương con là những tập duy nhất đạt dấu bằng.

Với $\frac{1}{2} < \alpha < 1$, hãy áp dụng định lý cho phần bù của $A$, vì phần bù có cùng biên. Vậy $\mathbf{I}[f] \ge 2 \alpha' \log_2 (1/\alpha')$ với $\alpha' = \min(\alpha, 1 - \alpha)$. Bảng dưới đây so sánh hai cận tại $\alpha = 2^{-k}$.

| $k$ | $\alpha$ | Poincaré $4 \alpha (1 - \alpha)$ | đẳng chu $2 \alpha \log_2 (1/\alpha)$ | thương |
| --- | --- | --- | --- | --- |
| $1$ | $\frac{1}{2}$ | $1$ | $1$ | $1$ |
| $2$ | $\frac{1}{4}$ | $0.75$ | $1$ | $1.33$ |
| $3$ | $\frac{1}{8}$ | $0.4375$ | $0.75$ | $1.71$ |
| $4$ | $\frac{1}{16}$ | $0.2344$ | $0.5$ | $2.13$ |
| $6$ | $\frac{1}{64}$ | $0.0615$ | $0.1875$ | $3.05$ |
| $10$ | $2^{-10}$ | $0.00390$ | $0.01953$ | $5.00$ |
| $20$ | $2^{-20}$ | $3.81 \cdot 10^{-6}$ | $3.81 \cdot 10^{-5}$ | $10.00$ |

Thương là $\frac{k}{2(1 - 2^{-k})}$, vào khoảng $\frac{1}{2} \log_2 \frac{1}{\alpha}$. Vậy với các tập nhỏ, cận đẳng chu tốt hơn, với một thừa số tăng không bị chặn. @fig:infl-isoperimetry cho thấy cả hai đường cong cùng mọi hàm Boole trên bốn bit.

::: figure fig:infl-isoperimetry {fig=d9-infl-isoperimetry width=0.9}
Tổng độ ảnh hưởng theo $\alpha = \Pr[f = -1]$ của tất cả $2^{16}$ hàm Boole trên bốn bit: có $80$ điểm khác nhau. Đường cong nét liền là $2 \alpha \log_2 (1/\alpha)$ và đường cong nét đứt là $4 \alpha (1 - \alpha)$. Các chấm lớn hơn là các hình lập phương con, tại $\alpha = \frac{1}{16}, \frac{1}{8}, \frac{1}{4}, \frac{1}{2}$, nằm trên đường cong nét liền. Không điểm nào nằm dưới một trong hai đường cong. Với $\alpha > \frac{1}{2}$, phần bù cho một cận lớn hơn, nên ở đó đường cong nét liền là yếu.
:::

::: check chk:infl-edges

1. Tìm $|\partial A|$ với một tập $A$ gồm hai điểm kề nhau trong $Q_4$, và so sánh nó với cận.
2. Vì sao cận $a(n - \log_2 a)$ không bao giờ chặt khi $a = 3$?
3. Với $\alpha = \frac{3}{4}$, cận nào trong hai cận của bảng lớn hơn?
:::
