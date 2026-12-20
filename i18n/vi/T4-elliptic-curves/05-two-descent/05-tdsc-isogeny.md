---
title: Phép xuống thang qua đẳng giống bậc 2
source: content/T4-elliptic-curves/05-two-descent/05-tdsc-isogeny.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Phép xuống thang 2 đầy đủ cần cả ba điểm cấp 2 đều hữu tỉ. Nhiều đường cong chỉ có một điểm như vậy, chẳng hạn $y^2 = x^3 + px$ với một số nguyên tố $p$. @sec:mord-weak xử lý những đường cong này bằng một cặp ánh xạ, và mục này biến chứng minh đó thành một phép tính. Phương pháp này là **phép xuống thang qua đẳng giống bậc 2**.

## Hai ánh xạ

Chuyển điểm hữu tỉ cấp 2 về $T = (0, 0)$, sao cho
$$ E : y^2 = x^3 + ax^2 + bx , \qquad a, b \in \mathbb{Z} , \quad b(a^2 - 4b) \neq 0 . $$
@prop:mord-two-isogeny ghép $E$ với đường cong $\bar{E} : y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$. Viết $\Gamma = E(\mathbb{Q})$ và $\bar{\Gamma} = \bar{E}(\mathbb{Q})$. @prop:mord-alpha-hom định nghĩa ánh xạ $\alpha$ từ $\Gamma$ vào các lớp bình phương. Nó gửi $O$ tới 1, $T$ tới $b$, và mọi điểm $(x, y)$ khác tới $x$, mỗi giá trị lấy modulo các bình phương. Cùng công thức đó trên $\bar{E}$ cho $\bar{\alpha}$, với $\bar{\alpha}(\bar{T}) = a^2 - 4b$.

Ba sự kiện về các ánh xạ này gánh phép tính. Cả hai đều là đồng cấu (@prop:mord-alpha-hom). Mọi giá trị của $\alpha$ là một ước không có ước chính phương $d$ của $b$, với dấu bất kỳ (@prop:mord-alpha-image). Và nếu $r$ là hạng của $E$, thì @prop:mord-index-formula cho
$$ 2^r = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{4} . $$ {#eq:tdsc-isogeny-index}
Một điểm có $\alpha = d$ và $x = dM^2/e^2$ ở dạng tối giản (@lem:mord-shape) cho một nghiệm của phương trình bậc bốn @eq:mord-quartic,
$$ N^2 = dM^4 + aM^2e^2 + \frac{b}{d}e^4 , \qquad \gcd(M, e) = 1 , \quad M \neq 0 , $$ {#eq:tdsc-quartic}
và mỗi nghiệm như vậy cho lại một điểm. Vậy một lớp $d$ khác các lớp 1 và $b$ của $O$ và $T$ nằm trong ảnh của $\alpha$ đúng khi @eq:tdsc-quartic có một nghiệm nguyên. Các lớp 1 và $b$ luôn nằm trong ảnh.

Phương trình bậc bốn đóng vai trò của phủ $C_{d_1, d_2}$, và các phép thử của @sec:tdsc-local áp dụng được cho nó mà không cần thay đổi. Việc tìm kiếm tìm ra các nghiệm, và một phép thử thực hoặc $p$-adic chứng minh rằng không có nghiệm nào. Có hai danh sách ứng viên, một cho $\alpha$ và một cho $\bar{\alpha}$, nhưng mỗi danh sách có nhiều nhất $2^{k+1}$ lớp với $k$ số nguyên tố. Một phép xuống thang 2 đầy đủ làm việc với các cặp, nên danh sách của nó xấp xỉ bình phương của số này.

## Đường cong $y^2 = x^3 + 3x$

Ở đây $a = 0$ và $b = 3$, nên các ứng viên cho $\alpha$ là $\pm 1$ và $\pm 3$. Với $d < 0$, cả hai số hạng của $dM^4 + (3/d)e^4$ đều âm, nên @eq:tdsc-quartic không có nghiệm thực. Ảnh là $\{1, 3\}$, trong đó $3 = \alpha(T)$.

Đường cong đi cặp là $\bar{E} : y^2 = x^3 - 12x$, với các ứng viên $\pm 1$, $\pm 2$, $\pm 3$ và $\pm 6$. Hai giá trị có ngay. Thứ nhất $\bar{\alpha}(\bar{T}) = -12$, tức là $-3$ modulo các bình phương. Thứ hai $(-2, 4)$ nằm trên $\bar{E}$, vì $-8 + 24 = 16$, và $\bar{\alpha}(-2, 4) = -2$. Vậy ảnh của $\bar{\alpha}$ chứa nhóm $\{1, -2, -3, 6\}$.

Lớp ghép còn lại là $\{2, -1, 3, -6\}$, và chỉ cần loại $d = 2$. Phương trình bậc bốn là $N^2 = 2M^4 - 6e^4$. Nếu 3 không chia hết $M$ thì $N^2 \equiv 2M^4 \equiv 2 \pmod 3$, và 2 không phải là bình phương modulo 3. Nếu 3 chia hết $M$ thì 3 chia hết $N$, nên 9 chia hết $6e^4$ và 3 chia hết $e$. Điều này mâu thuẫn với $\gcd(M, e) = 1$. Vậy ảnh của $\bar{\alpha}$ có 4 phần tử, và @eq:tdsc-isogeny-index cho $2^r = 2 \cdot 4/4$, nên $r = 1$. Điểm $(1, 2)$ có cấp vô hạn, vì $2(1, 2) = (1/4, -7/8)$ không nguyên và @thm:tors-nagell-lutz áp dụng được. @fig:tdsc-isogeny-maps cho thấy cả hai danh sách ứng viên.

::: figure fig:tdsc-isogeny-maps {fig=t4-tdsc-isogeny-maps width=0.95}
Phép xuống thang qua đẳng giống bậc 2 trên $E : y^2 = x^3 + 3x$ và $\bar{E} : y^2 = x^3 - 12x$. Ánh xạ $\alpha$ chạm tới các lớp 1 và 3 trong số $\pm 1$, $\pm 3$; ánh xạ $\bar{\alpha}$ chạm tới 1, $-2$, $-3$ và 6 trong số tám lớp. Các lớp còn lại thất bại ở phép thử thực hoặc phép thử tại 3, nên $2^r = 2 \cdot 4/4$.
:::

## Lại số đồng dư 6

Đường cong $E_6 : y^2 = x^3 - 36x$ có $a = 0$ và $b = -36$, nên các ứng viên cho $\alpha$ là $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. Cả tám đều được chạm tới:
$$ \alpha(T) = -36 \equiv -1 , \quad \alpha(-3, 9) = -3 , \quad \alpha(-2, 8) = -2 , \quad \alpha(12, 36) = 3 , $$
và chúng sinh ra toàn bộ nhóm. Đường cong đi cặp là $\bar{E} : y^2 = x^3 + 144x$, và $\bar{\alpha}(\bar{T}) = 144 \equiv 1$.

Các ứng viên cho $\bar{\alpha}$ là cùng tám lớp đó, và mọi lớp trừ 1 đều thất bại. Với $d < 0$, biểu thức bậc bốn $dM^4 + (144/d)e^4$ âm. Với $d = 3$, phương trình bậc bốn là $N^2 = 3M^4 + 48e^4$, nên $N = 3N'$ và $3N'^2 = M^4 + 16e^4$. Các lũy thừa bậc bốn đồng dư 0 hoặc 1 modulo 3, nên $M^4 + e^4 \equiv 0 \pmod 3$ buộc 3 chia hết cả $M$ lẫn $e$. Trường hợp $d = 6$ cũng vậy, với $N^2 = 6M^4 + 24e^4$.

Với $d = 2$, phương trình bậc bốn là $N^2 = 2M^4 + 72e^4$, và ta theo dõi các lũy thừa của 2.

- $N = 2N_1$ chẵn, nên $2N_1^2 = M^4 + 36e^4$, và $M$ chẵn.
- Với $M = 2M_1$ ta được $N_1^2 = 8M_1^4 + 18e^4$, và $e$ lẻ, vì $\gcd(M, e) = 1$.
- Khi đó $N_1$ chẵn, $N_1 = 2N_2$, và $2N_2^2 = 4M_1^4 + 9e^4$. Vế phải lẻ, mâu thuẫn.

Vậy $\bar{\alpha}$ có ảnh $\{1\}$, và $2^r = 8 \cdot 1/4 = 2$. Đây lại là $r = 1$, như trong @prop:tdsc-n6. Con đường qua đẳng giống đã thử 16 lớp, trong khi phép xuống thang đầy đủ có 64 cặp.

## Họ đường cong của Silverman và Tate

Silverman và Tate chạy phép xuống thang này trên $y^2 = x^3 + px$ với một số nguyên tố $p$ [@silvermantate2015, Chapter 3]. Cùng phép thử thực như với $b = 3$ cho $\alpha(\Gamma) = \{1, p\}$. Đường cong đi cặp là $y^2 = x^3 - 4px$, và ảnh của $\bar{\alpha}$ nằm trong tám lớp $\pm 1$, $\pm 2$, $\pm p$, $\pm 2p$. Vậy
$$ 2^r \leq \frac{2 \cdot 8}{4} = 4 , \qquad r \leq 2 . $$
Các đồng dư theo $p$ cắt giảm thêm cận này. Silverman và Tate chứng tỏ rằng hạng bằng 0 khi $p \equiv 7$ hoặc $11 \pmod{16}$, và nhiều nhất là 1 khi $p \equiv 3$, 5, 13 hoặc $15 \pmod{16}$. Các ví dụ $p = 3$ và $p = 5$ đạt cận này, với các điểm $(1, 2)$ và $(1/4, 9/8)$.

Với $p \equiv 1$ hoặc $9 \pmod{16}$, các phép thử địa phương có thể để lại cả tám lớp, và khi đó cận là 2. Với $p = 73$, cả tám lớp đều nằm trong ảnh: 1 và $-73$ đến từ $\bar{O}$ và $\bar{T}$, và việc tìm kiếm giải được các phương trình bậc bốn của sáu lớp còn lại. Vậy hạng là 2. Với $p = 17$, các phép thử tại $\infty$, 2 và 17 cũng để lại cả tám lớp. Nhưng một lần tìm kiếm với $M, e < 60$ không giải được phương trình bậc bốn nào cho sáu lớp khác 1 và $-17$. Một khoảng trống như vậy có thể đến từ một điểm nằm ngoài cận, hoặc từ một phương trình bậc bốn có điểm trên $\mathbb{R}$ và trên mọi $\mathbb{Q}_\ell$ nhưng không có điểm nào trên $\mathbb{Q}$. @sec:tdsc-selmer đặt tên cho loại thứ hai.

::: check chk:tdsc-isogeny
1. Trên $y^2 = x^3 + 5x$, hãy tính $\bar{\alpha}(\bar{T})$ trên đường cong đi cặp.
2. Những ứng viên nào cho $\alpha$ trên $y^2 = x^3 + 7x$ thất bại ở phép thử thực?
3. Nếu $\alpha$ có ảnh $\{1, b\}$ và $\bar{\alpha}$ có ảnh $\{1, a^2 - 4b\}$ với cả hai lớp đều không tầm thường, hạng là bao nhiêu?
:::
