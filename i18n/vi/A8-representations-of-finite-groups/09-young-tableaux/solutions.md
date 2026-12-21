---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/09-young-tableaux/solutions.md
source_hash: "a568b4cd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ytab-opening
1. Cột thứ nhất chứa $1$ và hai số nữa, và các bảng là $12|34|5$, $12|35|4$, $13|24|5$, $13|25|4$ và $14|25|3$. Có $5$ bảng như vậy.
2. Các hàng là $\{1, 3\}$ và $\{2, 4\}$, nên $R_t = \{1, (1\ 3), (2\ 4), (1\ 3)(2\ 4)\}$. Các cột là $\{1, 2\}$ và $\{3, 4\}$, nên $C_t = \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$.
3. Phép đối xứng gửi cột $j$ của $t$ tới hàng $j$ của $t'$, với cùng các số. Vậy các hoán vị giữ nguyên mỗi cột của $t$ chính là các hoán vị giữ nguyên mỗi hàng của $t'$.
:::

::: answer chk:ytab-specht
1. Ở đây $C_t = \{1, (1\ 2)\}$, và $(1\ 2)t = 23|1$. Vậy $e_t = \{13|2\} - \{23|1\}$.
2. Nếu $\{qt\} = \{q't\}$ với $q, q' \in C_t$, thì $q^{-1}q' \in R_t \cap C_t = 1$. Vậy $e_t$ có $|C_t|$ tabloid. Các cột của $(3, 2)$ có độ dài $2, 2, 1$, cho $2! \cdot 2! = 4$. Với $(2, 2, 1)$ các độ dài là $3, 2$, cho $3! \cdot 2! = 12$.
3. Ta có $e_{12|3} = \{12|3\} - \{23|1\}$, $e_{23|1} = \{23|1\} - \{13|2\}$ và $e_{31|2} = \{13|2\} - \{12|3\}$. Tổng bằng $0$.
:::

::: answer chk:ytab-submodule
1. Ở đây $\kappa_t = 1 - (1\ 3)$, và $(1\ 3)$ giữ cố định $\{13|2\}$. Vậy $\kappa_t\{s\} = \{13|2\} - \{13|2\} = 0$. Các số $1$ và $3$ nằm trong một hàng của $s$ và trong một cột của $t$, đúng như phần 1 dự đoán.
2. Một môđun con của $M^{(2, 2)}$ đẳng cấu với $S^{(2, 1, 1)}$ cho một đồng cấu khác không $S^{(2, 1, 1)} \to M^{(2, 2)}$. Khi đó $(2, 1, 1) \trianglerighteq (2, 2)$. Nhưng các tổng riêng là $2, 3$ so với $2, 4$, nên điều này không đúng.
3. $M^{(n - 1, 1)} = \mathbb{C}^n$, và $S^{(n - 1, 1)}$ là không gian các vectơ có tổng tọa độ bằng $0$. Phần bù trực giao của nó là đường thẳng của $(1, 1, \dots, 1)$.
:::

::: answer chk:ytab-basis
1. Các số $m_{1k}$ với $k = 1, 2, 3, 4$ là $1, 1, 2, 2$ cho $\{13|24\}$, $1, 1, 1, 2$ cho $\{14|23\}$, và $0, 1, 2, 2$ cho $\{23|14\}$. Vậy $\{13|24\} \trianglerighteq \{14|23\}$. Các tabloid $\{14|23\}$ và $\{23|14\}$ không so sánh được, vì $1 > 0$ tại $k = 1$ và $1 < 2$ tại $k = 3$.
2. Cột của $21|3$ là $\{2, 3\}$, nên $e_{21|3} = \{12|3\} - \{13|2\}$. Vì $e_{12|3} = \{12|3\} - \{23|1\}$ và $e_{13|2} = \{13|2\} - \{23|1\}$, ta được $e_{21|3} = e_{12|3} - e_{13|2}$.
3. Tích là $\begin{pmatrix} 0 & 1 \\ -1 & -1 \end{pmatrix}$, ma trận của $(1\ 2)(2\ 3) = (1\ 2\ 3)$. Vết của nó là $-1$, và $\chi^{(2, 1)}$ tại một $3$-chu trình bằng $-1$.
:::

::: answer chk:ytab-rules
1. Các góc của $(3, 2)$ nằm ở các hàng $1$ và $2$. Bỏ chúng đi thì còn lại $(2, 2)$ và $(3, 1)$. Vậy thu hẹp là $\chi^{(2, 2)} + \chi^{(3, 1)}$, với các bậc $5 = 2 + 3$.
2. Hai số $1$ mở đầu hàng thứ nhất. Các cách điền là $112|23$ và $113|22$, nên $K_{(3, 2)(2, 2, 1)} = 2$.
3. $K_{\lambda(2, 2)} \ne 0$ đòi hỏi $\lambda \trianglerighteq (2, 2)$, nên $\lambda = (4), (3, 1), (2, 2)$. Các cách điền $1122$, $112|2$ và $11|22$ cho $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$.
:::

::: answer chk:ytab-hooks
1. Các độ dài móc là $4, 2$ ở hàng thứ nhất, $3, 1$ ở hàng thứ hai và $1$ ở hàng thứ ba. Vậy $f^{(2, 2, 1)} = 120/24 = 5$.
2. Ô $(1, 1)$ có độ dài móc $n$, các ô khác của hàng thứ nhất có $n - 2, n - 3, \dots, 1$, và ô $(2, 1)$ có $1$. Vậy $f^{(n - 1, 1)} = n!/(n \cdot (n - 2)!) = n - 1$.
3. Móc của $(1, 1)$ có $7$ ô, nên bước đi chuyển tới mỗi ô trong $6$ ô còn lại với xác suất $1/6$.
:::

::: answer chk:ytab-mn
1. Chỉ có một dải là hàng thứ hai, bỏ nó đi thì còn lại $(3)$, với độ cao $0$. Các ô $(1, 3)$ và $(2, 2)$ không kề nhau, và các cặp khác không để lại một biểu đồ.
2. Theo phần 1, $\chi^{(3, 2)}$ tại $(2, 2, 1)$ bằng $\chi^{(3)}$ tại $(2, 1)$, tức là bằng $1$.
3. $(2, 1, 1) = (4 - 2, 1^2)$, nên $\chi^{(2, 1, 1)}$ bằng $(-1)^2 = 1$ tại một $4$-chu trình. $(2, 2)$ không phải là một móc, nên $\chi^{(2, 2)}$ bằng $0$ tại đó.
:::

## Bài tập

::: solution exr:ytab-small-shapes
Với $(2, 2)$ các bảng là $12|34$ và $13|24$. Với $(3, 1, 1)$ cột thứ nhất là $1, a, b$ với $2 \le a < b \le 5$, và các số còn lại lấp đầy hàng thứ nhất: $123|4|5$, $124|3|5$, $125|3|4$, $134|2|5$, $135|2|4$ và $145|2|3$. Các độ dài móc là $3, 2, 2, 1$ và $5, 2, 1, 2, 1$, nên công thức cho $24/12 = 2$ và $120/20 = 6$.
:::

::: solution exr:ytab-hook-lengths
Với $(3, 3)$ các độ dài móc là $4, 3, 2$ và $3, 2, 1$, có tích $144$, nên $f^{(3, 3)} = 720/144 = 5$. Với $(4, 2, 1)$ chúng là $6, 4, 2, 1$, rồi $3, 1$, rồi $1$, có tích $144$, nên $f^{(4, 2, 1)} = 5040/144 = 35$.
:::

::: solution exr:ytab-polytabloid-21
Cột của $t = 31|2$ là $\{3, 2\}$, và $(2\ 3)t = 21|3$. Vậy $e_t = \{13|2\} - \{12|3\}$. Với $e_{12|3} = \{12|3\} - \{23|1\}$ và $e_{13|2} = \{13|2\} - \{23|1\}$, ta có $e_t = e_{13|2} - e_{12|3}$.
:::

::: solution exr:ytab-kostka-four
Ta liệt kê các phân hoạch theo thứ tự $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. Các hàng của ma trận $(K_{\lambda\mu})$, với $\lambda$ và $\mu$ đều theo thứ tự này, là $1, 1, 1, 1, 1$; rồi $0, 1, 1, 2, 3$; rồi $0, 0, 1, 1, 2$; rồi $0, 0, 0, 1, 3$; rồi $0, 0, 0, 0, 1$. Chẳng hạn, $K_{(3, 1)(1^4)} = 3$ đếm $123|4$, $124|3$ và $134|2$. Đọc theo các cột, $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$, $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$ và $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$, như trong @sec:symr-tables. Cột cuối cùng cho đặc trưng chính quy $\chi^{(4)} + 3\chi^{(3, 1)} + 2\chi^{(2, 2)} + 3\chi^{(2, 1, 1)} + \chi^{(1^4)}$.
:::

::: solution exr:ytab-lean-transpose
```lean
import Mathlib.Combinatorics.Young.YoungDiagram

example (μ ν : YoungDiagram) (h : μ.transpose = ν.transpose) : μ = ν := by
  rw [← YoungDiagram.transpose_transpose μ, h, YoungDiagram.transpose_transpose]
```
Lần viết lại thứ nhất biến mục tiêu thành `μ.transpose.transpose = ν`. Giả thiết biến nó thành `ν.transpose.transpose = ν`, và bổ đề đóng nó lại.
:::

::: solution exr:ytab-n-cycle-mn
Một dải biên cỡ $n$ của $\lambda \vdash n$ là $\lambda/\emptyset$, toàn bộ biểu đồ. Nó liên thông, nên nó là một dải biên đúng khi nó không có hình vuông $2 \times 2$ nào, tức là khi $\lambda_2 \le 1$ và $\lambda = (n - k, 1^k)$. Nó phủ $k + 1$ hàng, nên độ cao của nó là $k$. Quy tắc với $\rho = (n)$ cho $\chi^\lambda(c) = (-1)^k\chi^\emptyset = (-1)^k$ với $\lambda$ này, và tổng rỗng $0$ với các $\lambda$ khác.
:::

::: solution exr:ytab-sum-squares-lattice
Với $\lambda \vdash n + 1$, luật thuận nghịch và quy tắc rẽ nhánh cho $\langle \operatorname{Ind}\chi^\mu, \chi^\lambda \rangle = \langle \chi^\mu, \operatorname{Res}\chi^\lambda \rangle$, bằng $1$ nếu $\lambda$ phủ $\mu$ và bằng $0$ nếu không. Bậc của $\operatorname{Ind}\chi^\mu$ là $[S_{n + 1} : S_n]f^\mu = (n + 1)f^\mu$, nên $\sum_{\lambda \text{ covers } \mu} f^\lambda = (n + 1)f^\mu$. Khi đó
$$ \sum_{\lambda \vdash n + 1}(f^\lambda)^2 = \sum_\lambda f^\lambda\sum_{\lambda \text{ covers } \mu} f^\mu = \sum_{\mu \vdash n} f^\mu\sum_{\lambda \text{ covers } \mu} f^\lambda = (n + 1)\sum_\mu (f^\mu)^2 , $$
và quy nạp từ $(f^{(1)})^2 = 1$ cho $n!$.
:::

::: solution exr:ytab-standard-rep
Một bảng chuẩn có hình dạng $(n - 1, 1)$ có cột thứ nhất là $1, k$ với $2 \le k \le n$, nên $e_t = v_k - v_1 = b_k$ theo @sec:ytab-specht. Cho $c = (1\ 2\ \cdots\ n)$. Khi đó $cv_k = v_{k + 1}$ với $v_{n + 1} = v_1$. Vậy $cb_k = v_{k + 1} - v_2 = b_{k + 1} - b_2$ với $k < n$, và $cb_n = v_1 - v_2 = -b_2$. Cột của $b_k$ có $-1$ ở hàng của $b_2$ và, với $k < n$, có $1$ ở hàng của $b_{k + 1}$. Phần tử đường chéo duy nhất khác $0$ là $-1$ tại $b_2$. Vậy vết bằng $-1$, chính là $\chi^{(n - 1, 1)}(c)$ theo @prop:ytab-n-cycle với $k = 1$.
:::

::: solution exr:ytab-straighten
Cho $t = 123|54$. Hàng thứ hai của nó có một chỗ giảm ở cột $1$, nên ta lấy $A = \{5\}$ và $B = \{2, 4\}$. Hệ thức Garnir là $e_t = e_{(2\ 5)t} + e_{(4\ 5)t} = e_{153|24} + e_{123|45}$. Sắp xếp cột thứ hai, $e_{153|24} = -e_{143|25}$. Bây giờ $143|25$ có chỗ giảm $4 > 3$ ở hàng thứ nhất, tại cột $2$. Lấy $A = \{4, 5\}$ và $B = \{3\}$: $e_{143|25} = e_{134|25} + e_{145|23}$, và $e_{145|23} = -e_{135|24}$. Gộp lại,
$$ e_{123|54} = e_{123|45} - e_{134|25} + e_{135|24} . $$
:::

::: solution exr:ytab-conjugate
Lấy đối xứng một bảng chuẩn có hình dạng $\lambda$ qua đường chéo cho một cách điền $\lambda'$ mà các hàng là các cột cũ và các cột là các hàng cũ, nên nó là chuẩn. Lấy đối xứng hai lần thì được lại bảng ban đầu, nên đây là một song ánh. Về công thức, móc của $(i, j)$ trong $\lambda$ đối xứng thành móc của $(j, i)$ trong $\lambda'$, nên tích các độ dài móc bằng nhau. Theo @prop:symr-conjugate, $\chi^{\lambda'}(1) = \varepsilon(1)\chi^\lambda(1) = \chi^\lambda(1)$, đó cũng chính là sự kiện này.
:::

::: solution exr:ytab-dominance-tabloids
1. Tabloid $\{t\}$ có các hàng $\{1, 3\}$ và $\{2\}$, và $s = (2\ 3)t$ cho $\{s\}$ có các hàng $\{1, 2\}$ và $\{3\}$. Với $r = 1, 2, 3$, hàng thứ nhất chứa $m_{1r}(t) = 1, 1, 2$ và $m_{1r}(s) = 1, 2, 2$ số không vượt quá $r$. Cả hai bảng đều có $m_{2r} = r$. Vậy $m_{ir}(s) \ge m_{ir}(t)$ với mọi $i$ và $r$, với bất đẳng thức ngặt chỉ tại $i = 1$, $r = 2$. Đây là trường hợp $a = 1$, $b = 2$ và $k \le r < l$ của chứng minh, nên $\{s\} \triangleright \{t\}$.
2. Cho $t$ có các hàng $3\ 1$ và $2$. Cột thứ nhất của nó chứa $3$ ở trên $2$, nên $t$ không chuẩn. Khi đó $q = (2\ 3)$ nằm trong $C_t$, và $qt$ có các hàng $2\ 1$ và $3$. Vậy $\{t\}$ có các hàng $\{1, 3\}$ và $\{2\}$, và $\{qt\}$ có các hàng $\{1, 2\}$ và $\{3\}$. Đây là các tabloid của phần 1, nên $\{qt\} \triangleright \{t\}$. Trong chứng minh của bổ đề, việc bỏ các nghịch thế của $qt$ kết thúc tại bảng có các cột tăng dần, và bảng đó chỉ là $t$ khi $t$ chuẩn.
:::

::: solution exr:ytab-hooks-ten
Phép kiểm thử `TestHooks` trong `examples/A8/young/young_test.go` liệt kê $42$ phân hoạch của $10$ bằng `symmetric.Partitions(10)`, cộng các bình phương của `Dim`, và so sánh với $10! = 3628800$. Giá trị lớn nhất là $f^{(4, 3, 2, 1)} = 768$, và không phân hoạch nào khác của $10$ đạt giá trị này. Phép kiểm thử chỉ kiểm tra tổng các bình phương; hai giá trị lớn nhất có được bằng cách sắp xếp cùng danh sách đó. Giá trị kế tiếp là $567$, tại $(5, 3, 1, 1)$ và tại phân hoạch liên hợp của nó $(4, 2, 2, 1, 1)$.
:::

::: solution exr:ytab-submodule-field
Đặt $u = \{1|2\}$ và $w = \{2|1\}$, nên $M^{(1, 1)} = \mathbb{F}_2u \oplus \mathbb{F}_2w$, và $(1\ 2)$ hoán đổi $u$ và $w$.

1. Với $t = 1|2$, $e_t = u - w = u + w$, và $S^{(1, 1)}$ là đường thẳng của $u + w$. Khi đó $\langle u + w, u + w \rangle = 1 + 1 = 0$.
2. Một môđun con có chiều $1$ được sinh bởi một vectơ $au + bw$ được $(1\ 2)$ giữ cố định, nên $a = b$, và đường thẳng duy nhất như vậy là $S^{(1, 1)}$. Vậy không có phần bù.
3. Phần 1 dùng $S^\lambda \cap (S^\lambda)^\perp = 0$, và phần 2 dùng $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$. Cả hai đều không đúng, vì dạng này không xác định dương. Ở đây $S^{(1, 1)}$ vẫn bất khả quy, nhưng nó là môđun tầm thường, cũng như $S^{(2)}$.
:::

::: solution exr:ytab-branching-young
1. Trong một cách điền $\lambda$ với nội dung $(\mu, 1)$, phần tử lớn nhất $l + 1$ xuất hiện một lần. Nó đứng cuối hàng của nó, vì các hàng tăng không ngặt, và nó đứng cuối cột của nó, vì các cột tăng ngặt. Vậy nó nằm ở một góc, và bỏ nó đi cho một cách điền của một $\nu$ nào đó được $\lambda$ phủ, với nội dung $\mu$. Đây là một song ánh.
2. Nhóm con Young $S_{(\mu, 1)} = S_\mu \times S_1$ nằm trong $S_{n - 1}$. Theo @prop:indr-transitivity, $\operatorname{Ind}_{S_\mu \times 1}^{S_n}1 = \operatorname{Ind}_{S_{n - 1}}^{S_n}\operatorname{Ind}_{S_\mu}^{S_{n - 1}}1$.
3. Theo quy tắc Young và phần 1, $\sum_\nu K_{\nu\mu}\operatorname{Ind}\chi^\nu = \xi^{(\mu, 1)} = \sum_\nu K_{\nu\mu}\sum_{\lambda \text{ covers } \nu}\chi^\lambda$. Ma trận Kostka của $S_{n - 1}$ khả nghịch, nên $\operatorname{Ind}\chi^\nu = \sum_{\lambda \text{ covers } \nu}\chi^\lambda$. Theo luật thuận nghịch, $\langle \operatorname{Res}\chi^\lambda, \chi^\nu \rangle$ bằng $1$ nếu $\lambda$ phủ $\nu$ và bằng $0$ nếu không, chính là @thm:ytab-branching cho các đặc trưng.
:::

::: solution exr:ytab-hook-frobenius
Ở hàng $i$, các độ dài móc $h(i, c)$ giảm ngặt theo $c$, và $h(i, 1) = \lambda_i + k - i = l_i$. Các số $l_i - l_j$ với $j > i$ phân biệt và nằm trong $1, \dots, l_i$. Gộp lại có $\lambda_i + (k - i) = l_i$ số. Giả sử $h(i, c) = l_i - l_j$ với $j > i$. Khi đó $\lambda'_c - j = c - 1 - \lambda_j$. Nếu $\lambda_j \ge c$, ô $(j, c)$ nằm trong $\lambda$, nên vế trái $\ge 0$ còn vế phải $< 0$. Nếu $\lambda_j < c$, vế trái $< 0$ còn vế phải $\ge 0$. Vậy $l_i$ số này phân biệt, và chúng là $1, \dots, l_i$. Tích các độ dài móc của hàng $i$ là $l_i!/\prod_{j > i}(l_i - l_j)$, và @thm:ytab-hook-length cho công thức.
:::

::: solution exr:ytab-basis-count
1. Cho $\mu$ có $d$ cỡ phần phân biệt. Hàng cuối cùng của mỗi cỡ kết thúc bằng một ô bỏ được, nên có $d$ ô như vậy. Có thể thêm một ô vào cuối hàng đầu tiên của mỗi cỡ và bên dưới hàng cuối cùng, nên có $d + 1$ ô như vậy. Hệ số của $\mu$ trong $DU\mu$ là số ô thêm được, và trong $UD\mu$ là số ô bỏ được. Với $\kappa \ne \mu$ có cùng cỡ, hệ số trong $DU\mu$ là số các $\lambda$ phủ cả hai. Số này bằng $1$ nếu $\kappa$ và $\mu$ khác nhau một ô theo mỗi chiều, và bằng $0$ nếu không. Điều tương tự đúng với $UD\mu$, với $\mu \cap \kappa$ thay cho $\mu \cup \kappa$. Vậy $DU - UD = 1$.
2. Hệ số của $\lambda$ trong $U^n\emptyset$ đếm các đường đi từ $\emptyset$ tới $\lambda$. Theo phần 1 và quy nạp, $DU^m = U^mD + mU^{m - 1}$. Vì $D\emptyset = 0$, $D^nU^n\emptyset = nD^{n - 1}U^{n - 1}\emptyset = \dots = n!\,\emptyset$.
3. Khi các phân hoạch trực chuẩn, $D$ là toán tử liên hợp của $U$. Vậy $\sum_\lambda (f^\lambda)^2 = \langle U^n\emptyset, U^n\emptyset \rangle = \langle D^nU^n\emptyset, \emptyset \rangle = n!$. Tính độc lập cho $\dim S^\lambda \ge f^\lambda$. Theo @thm:ytab-irreducible và @cor:chor-sum-squares, $\sum_\lambda (\dim S^\lambda)^2 = n! = \sum_\lambda (f^\lambda)^2$. Vậy $\dim S^\lambda = f^\lambda$ với mỗi $\lambda$, và các polytabloid chuẩn sinh ra môđun.
:::

::: solution exr:ytab-mn-proof
Lời giải này theo [@sagan2001, Chapter 4].

1. Đi dọc mép dưới bên phải của $\lambda$ từ đáy của cột thứ nhất tới đỉnh của cột cuối cùng, với $k$ bước đơn vị đi lên và $\lambda_1$ bước đơn vị sang phải, đánh số $0, 1, 2, \dots$. Trước bước đi lên của hàng $i$ có $\lambda_i$ bước sang phải và $k - i$ bước đi lên của các hàng thấp hơn, nên nó có vị trí $l_i$. Một dải biên cỡ $r$ được cắt ra bằng cách chuyển một bước đi lên từ vị trí $l$ tới một vị trí trống $l - r$ và chuyển bước sang phải ở đó tới $l$. Các hàng của dải là các bước đi lên nằm giữa hai vị trí, cộng với bước được chuyển, nên độ cao đếm các phần tử của $L$ nằm ngặt giữa $l - r$ và $l$.
2. Theo @exr:symr-frobenius-formula, $\chi^\lambda(\rho) = \sum_w \varepsilon(w)\xi^{\lambda + \delta - w(\delta)}(\rho)$, và $\xi^\alpha(\rho)$ là hệ số của $x^\alpha$ trong $P = \prod_m p_{\rho_m}$, trong đó $p_r = x_1^r + \dots + x_k^r$. Vậy $\chi^\lambda(\rho)$ là hệ số của $x^{\lambda + \delta}$ trong $\sum_w \varepsilon(w)x^{w(\delta)}P = \det(x_i^{k - j})P = \prod_{i < j}(x_i - x_j)P$, và $\lambda + \delta = (l_1, \dots, l_k)$.
3. Viết $P = p_{\rho_1}P'$ và $F = \prod_{i < j}(x_i - x_j)P'$. Hệ số của $x^L$ trong $p_{\rho_1}F$ là tổng theo $i$ của hệ số của $x^{L - \rho_1e_i}$ trong $F$. Đa thức $F$ là phản đối xứng. Vậy hệ số này bằng $0$ nếu $l_i - \rho_1 < 0$ hoặc $l_i - \rho_1 \in L$, và nếu không thì nó bằng $(-1)^m$ nhân với hệ số tại số mũ đã sắp xếp, trong đó $m$ là số các $l_j$ bị vượt qua. Theo phần 1, số mũ đã sắp xếp thuộc về $\lambda \setminus \gamma$, và $m = \operatorname{ht}(\gamma)$. Theo phần 2 cho $n - \rho_1$, hệ số đó là $\chi^{\lambda \setminus \gamma}(\rho_2, \dots)$.
:::

::: solution exr:ytab-jucys-murphy
Lời giải này theo [@okounkovvershik1996].

1. Với $\sigma \in S_{k - 1}$, $\sigma(i\ k)\sigma^{-1} = (\sigma(i)\ k)$, nên $\sigma$ giao hoán với $X_k$. Vì $X_j \in \mathbb{C}[S_{k - 1}]$ với $j < k$, các $X_k$ giao hoán với nhau. Phép liên hợp hoán vị các chuyển vị của $S_k$, nên tổng $T_k$ của chúng nằm trong tâm.
2. Với tích trong của @sec:ytab-submodule, hệ số là $\langle \tau e_t, \{t\} \rangle = \langle e_t, \tau\{t\} \rangle$, tức là hệ số của $\tau\{t\}$ trong $e_t$. Nếu $\tau$ nằm trong $R_t$, thì $\tau\{t\} = \{t\}$, với hệ số $1$. Nếu $\tau$ nằm trong $C_t$, hệ số là $\varepsilon(\tau) = -1$. Nếu không thì $\tau = (a\ b)$ với $a$ ở ô $(i, j)$ và $b$ ở ô $(i', j')$, $i \ne i'$ và $j \ne j'$. Mỗi hàng của một tabloid $\{qt\}$ của $e_t$ chứa đúng một số từ mỗi cột của $t$ cắt hàng đó. Hàng $i$ của $\tau\{t\}$ không chứa số nào từ cột $j$, cột này cắt hàng $i$, nên hệ số bằng $0$. Vì $T_n$ giao hoán với mọi $\sigma \in S_n$, nó là một ánh xạ đan xen của môđun bất khả quy $S^\lambda$, nên nó tác động bằng một vô hướng theo bổ đề Schur (A6, @prop:ssm-schur-closed). Vô hướng này là hệ số của $\{t\}$ trong $T_ne_t$. Đó là số cặp trong một hàng trừ đi số cặp trong một cột, $\sum_i\binom{\lambda_i}{2} - \sum_j\binom{\lambda'_j}{2} = \sum_{(i, j)}(j - i)$.
3. Gọi $\lambda^{(k)}$ là hình dạng của các số $\le k$ trong $t$. Đường thẳng của $t$ nằm trong một môđun con với $S_k$ đẳng cấu với $S^{\lambda^{(k)}}$, và trong một môđun con với $S_{k - 1}$ đẳng cấu với $S^{\lambda^{(k - 1)}}$. Theo phần 2, $T_k$ và $T_{k - 1}$ tác động lên nó bằng các tổng nội dung của các hình dạng này. Vậy $X_k = T_k - T_{k - 1}$ tác động bằng nội dung của ô $\lambda^{(k)}/\lambda^{(k - 1)}$, tức là ô của $k$.
:::
