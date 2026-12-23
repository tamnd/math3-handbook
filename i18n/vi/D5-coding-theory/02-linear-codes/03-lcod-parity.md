---
title: "Ma trận kiểm tra chẵn lẻ"
source: content/D5-coding-theory/02-linear-codes/03-lcod-parity.md
source_hash: "1a468242"
translator: agent
reviewed_by: ""
---

Bên nhận hỏi: từ này có phải là một từ mã không? Mã Hamming của A1 trả lời bằng ba phương trình.

::: definition def:lcod-parity-check (Ma trận kiểm tra chẵn lẻ)
Một **ma trận kiểm tra chẵn lẻ** của một mã $[n, k]_q$ $C$ với $k < n$ là một ma trận $H$ cỡ $(n - k) \times n$ trên $\mathbb{F}_q$ có hạng $n - k$ và thỏa mãn
$$ C = \{ x \in \mathbb{F}_q^n : H x^{\mathsf T} = 0 \} . $$ {#eq:lcod-check}
:::

::: lean def:lcod-parity-check
:::

Mỗi hàng của $H$ là một phương trình tuyến tính, một phép kiểm tra chẵn lẻ, mà mọi từ mã thỏa mãn. Cho $H$ là một ma trận cỡ $r \times n$ có hạng $r$ trên $\mathbb{F}_q$. [[null-space|Không gian null]] của nó là một không gian con, theo chứng minh của @thm:null-space-subspace, đúng trên mọi trường. Ánh xạ $x \mapsto H x^{\mathsf T}$ có ảnh $\mathbb{F}_q^r$, nên theo @thm:rank-nullity-maps không gian null có số chiều $k = n - r$. Vậy mọi $H$ như vậy là một ma trận kiểm tra chẵn lẻ của một mã $[n, n - r]_q$. Ta còn phải chỉ ra rằng mọi mã đều có một ma trận như vậy.

## Từ ma trận sinh đến ma trận kiểm tra

::: proposition prop:lcod-parity-from-generator (Ma trận kiểm tra từ dạng hệ thống)
Cho $C$ là một mã $[n, k]_q$ với $1 \le k < n$ và ma trận sinh $G = [\, I_k \mid A \,]$. Khi đó
$$ H = [\, -A^{\mathsf T} \mid I_{n-k} \,] $$ {#eq:lcod-check-systematic}
là một ma trận kiểm tra chẵn lẻ của $C$. Mọi mã $[n, k]_q$ với $k < n$ đều có một ma trận kiểm tra chẵn lẻ.
:::

::: proof
$n - k$ cột cuối của $H$ tạo thành một ma trận đơn vị, nên $H$ có hạng $n - k$. Theo phép đếm ở trên, không gian null $N$ của nó có số chiều $k$. Tiếp theo, $H G^{\mathsf T} = -A^{\mathsf T} I_k + I_{n-k} A^{\mathsf T} = 0$, nên mỗi hàng của $G$ thuộc $N$, và $C \subseteq N$. Cả hai không gian có số chiều $k$, nên $C = N$.

Với một mã tổng quát có $k \ge 1$, hoán vị các vị trí để đạt dạng $[\, I_k \mid A \,]$ (@thm:lcod-systematic), lấy $H$ như trên, và áp dụng hoán vị ngược cho các cột của $H$. Với $k = 0$, lấy $H = I_n$.
:::

::: lean prop:lcod-parity-from-generator
:::

::: example ex:lcod-check-examples (Ba ma trận kiểm tra)
1. Trong @ex:lcod-systematic, ma trận $A$ có các hàng 101, 110, 111 và 011. Dấu trừ không có tác dụng trong $\mathbb{F}_2$, nên các cột của $H = [\, A^{\mathsf T} \mid I_3 \,]$ là bốn từ này cùng với 100, 010, 001: bảy vectơ khác không của $\mathbb{F}_2^3$, theo một thứ tự khác với @eq:hamming-matrix.
2. Mã trọng số chẵn độ dài $n$ có ma trận kiểm tra $[\, 1 \ 1 \cdots 1 \,]$ với một hàng.
3. Tetracode của @ex:lcod-first có $G = \begin{bmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 2 \end{bmatrix}$. Ở đây dấu trừ có ý nghĩa: $-1 = 2$ và $-2 = 1$ trong $\mathbb{F}_3$, nên
$$ H = \begin{bmatrix} 2 & 2 & 1 & 0 \\ 2 & 1 & 0 & 1 \end{bmatrix} . $$ {#eq:lcod-tetracode-check}
:::

Nếu $B$ là một ma trận khả nghịch cỡ $n - k$, thì $BH$ có cùng không gian null, nên nó cũng là một ma trận kiểm tra.

::: pitfall pit:lcod-sign (Dấu trừ)
Nhiều tài liệu về mã nhị phân viết $[\, A^{\mathsf T} \mid I \,]$. Điều này đúng khi $q$ là một lũy thừa của 2, vì khi đó $-1 = 1$ trong $\mathbb{F}_q$. Với $q$ lẻ, nó sai ngay khi $A \ne 0$. Với tetracode, hàng đầu tiên của dạng này là $(1, 1, 1, 0)$, và từ mã $(1, 0, 1, 1)$ cho $1 + 1 = 2 \ne 0$.
:::

## Khoảng cách tối thiểu từ các cột

Viết $h_1, \dots, h_n$ cho các cột của $H$. Khi đó
$$ H x^{\mathsf T} = x_1 h_1 + x_2 h_2 + \dots + x_n h_n , $$ {#eq:lcod-column-combination}
nên một từ mã là một quan hệ tuyến tính giữa các cột, và trọng số của nó là số cột mà quan hệ đó dùng.

::: theorem thm:lcod-columns (Khoảng cách tối thiểu và các cột phụ thuộc)
Cho $C \ne \{0\}$ là một mã tuyến tính với ma trận kiểm tra chẵn lẻ $H$. Khoảng cách tối thiểu của $C$ là số $d$ nhỏ nhất sao cho có $d$ cột nào đó của $H$ phụ thuộc tuyến tính.
:::

::: proof
Ở đây các cột ở các vị trí khác nhau được coi là khác nhau, ngay cả khi chúng bằng nhau như các vectơ. Gọi $w$ là trọng số nhỏ nhất của một từ mã khác không, bằng khoảng cách tối thiểu theo @thm:lcod-min-weight, và gọi $\delta$ là số nhỏ nhất các cột phụ thuộc.

Cho $c$ là một từ mã trọng số $w$. Theo @eq:lcod-column-combination, $\sum_{c_j \ne 0} c_j h_j = 0$, với mọi hệ số khác không. Vậy $w$ cột ở các vị trí có $c_j \ne 0$ phụ thuộc tuyến tính, và $\delta \le w$.

Ngược lại, giả sử các cột ở các vị trí của một tập $J$ với $\lvert J \rvert = \delta$ là phụ thuộc. Khi đó có các $x_j$ với $j \in J$, không đồng thời bằng không, với $\sum_{j \in J} x_j h_j = 0$. Đặt $x_j = 0$ với $j \notin J$. Từ $x$ là một từ mã khác không có trọng số không quá $\delta$, nên $w \le \delta$.
:::

::: lean thm:lcod-columns
:::

Ta có $d \ge 2$ khi và chỉ khi không cột nào của $H$ bằng không. Ta có $d \ge 3$ khi và chỉ khi, thêm vào đó, không cột nào là bội của một cột khác. Với $q = 2$, điều này nói rằng các cột khác không và khác nhau.

::: example ex:lcod-hamming-columns (Đọc lại ma trận Hamming)
Trong @eq:hamming-matrix, cột $j$ là số $j$ viết trong hệ cơ số hai. Bảy cột khác không và khác nhau, nên $d \ge 3$. Các cột 1, 2 và 3 có tổng bằng không, nên $d = 3$, và quan hệ này là từ mã $1110000$ (@fig:lcod-columns). Tương tự, ma trận có các cột là 63 vectơ khác không của $\mathbb{F}_2^6$ cho một mã $[63, 57, 3]$ có $2^{57}$ từ mã.
:::

::: figure fig:lcod-columns {fig=d5-lcod-columns width=0.85}
Các cột của ma trận kiểm tra @eq:hamming-matrix của mã Hamming. Các cột 1, 2 và 3 có tổng bằng không, và quan hệ này là từ mã $c = 1110000$.
:::

::: check chk:lcod-parity
1. Cho một ma trận kiểm tra chẵn lẻ của mã lặp độ dài 4 trên $\mathbb{F}_2$.
2. Các cột của một ma trận kiểm tra nhị phân là $100$, $010$, $001$, $110$ và $011$, đọc từ trên xuống dưới. Tìm $n$, $k$ và $d$.
3. Thay đổi nào của $H$ ứng với một hoán vị các vị trí của $C$, và thay đổi nào ứng với một cách chọn mới các phép kiểm tra chẵn lẻ?
:::
