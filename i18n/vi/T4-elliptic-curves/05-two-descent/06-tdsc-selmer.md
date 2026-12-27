---
title: Nhóm Selmer và vật cản của nó
source: content/T4-elliptic-curves/05-two-descent/06-tdsc-selmer.md
source_hash: "23bd883d"
translator: agent
reviewed_by: ""
---

Phép xuống thang của @alg:tdsc-rank kết thúc với hai cận, $f \leq r \leq s$. Cận dưới đến từ các điểm tìm được, và cận trên đến từ các phủ qua được mọi phép thử địa phương. Mục này đặt tên cho tập đứng sau cận trên và cho khoảng trống giữa hai cận.

## Nhóm Selmer

Trong suốt mục này, $E$ là @eq:tdsc-full-two với các nghiệm nguyên, và $S$ là tập các số nguyên tố chia hết $(e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$, như trong @sec:tdsc-candidates.

::: definition def:tdsc-selmer (Nhóm 2-Selmer)
**Nhóm Selmer** $S^{(2)}(E/\mathbb{Q})$ là tập các cặp $(d_1, d_2)$ gồm các số nguyên không có ước chính phương mà phủ $C_{d_1, d_2}$ của chúng giải được địa phương.
:::

Ba sự kiện làm cho $S^{(2)}(E/\mathbb{Q})$ tính được. Thứ nhất, nó là một nhóm. Theo @prop:tdsc-covering-point trên $\mathbb{Q}_p$, một cặp nằm trong $S^{(2)}(E/\mathbb{Q})$ đúng khi nó nằm trong ảnh của $\delta$ trên $E(\mathbb{R})$ và trên mọi $E(\mathbb{Q}_p)$. Mỗi ảnh là một nhóm, vì chứng minh của @thm:tdsc-descent-hom đúng trên $\mathbb{R}$ và $\mathbb{Q}_p$. Thứ hai, nó hữu hạn, vì theo @thm:tdsc-image-finite trên $\mathbb{Q}_p$, các cặp của nó nằm trong số các ứng viên. Thứ ba, chỉ các số nguyên tố của $S \cup \{2\}$ cần được thử, theo các sự kiện đã trích dẫn trong @sec:tdsc-local. Vậy @alg:tdsc-grid tính đúng $S^{(2)}(E/\mathbb{Q})$.

Viết $|S^{(2)}(E/\mathbb{Q})| = 2^{s + 2}$. Số $s$ là *hạng Selmer*, cận trên của @alg:tdsc-rank. Với $E_6$, nhóm Selmer là tập tám cặp của @prop:tdsc-n6, và $s = 1$.

## Nhóm Tate-Shafarevich

Một điểm hữu tỉ trên $C_{d_1, d_2}$ là một điểm trên $\mathbb{R}$ và trên mọi $\mathbb{Q}_p$. Vậy $\delta(E(\mathbb{Q}))$ nằm trong $S^{(2)}(E/\mathbb{Q})$, và nhóm thương đo các phủ qua được mọi phép thử nhưng không có điểm hữu tỉ.

::: definition def:tdsc-sha (Phần 2 của nhóm Tate-Shafarevich)
Nhóm thương $S^{(2)}(E/\mathbb{Q})/\delta(E(\mathbb{Q}))$ được ký hiệu là Ш$[2]$. Nó là phần xoắn cấp 2 của **nhóm Tate-Shafarevich** Ш của $E$.
:::

Nhóm Ш đầy đủ được định nghĩa qua đối đồng điều Galois, cho mọi đường cong và mọi $n$, và T16 xây dựng nó. Chương này chỉ cần Ш$[2]$, và với các đường cong có dạng @eq:tdsc-full-two, định nghĩa trên trùng với định nghĩa tổng quát [@silverman2009, Chapter X].

::: theorem thm:tdsc-selmer-sequence (Dãy Selmer)
Cho $E$ là @eq:tdsc-full-two với các nghiệm nguyên và hạng $r$. Các ánh xạ $\delta$ và ánh xạ thương cho một dãy khớp

$0 \to E(\mathbb{Q})/2E(\mathbb{Q}) \to S^{(2)}(E/\mathbb{Q}) \to$ Ш$[2]$ $\to 0$,

và $|S^{(2)}(E/\mathbb{Q})|$ bằng $2^{r + 2}$ nhân với cấp của Ш$[2]$. Một cặp của $S^{(2)}(E/\mathbb{Q})$ đi tới một phần tử không tầm thường của Ш$[2]$ đúng khi phủ của nó giải được địa phương và không có điểm hữu tỉ.
:::

::: proof
Ảnh của $\delta$ nằm trong $S^{(2)}(E/\mathbb{Q})$, như đã chứng tỏ ở trên. Theo @thm:tdsc-descent-hom, hạt nhân của $\delta$ là $2E(\mathbb{Q})$, nên $\delta$ cảm sinh một đơn ánh từ $E(\mathbb{Q})/2E(\mathbb{Q})$. Ánh xạ thương lên Ш$[2]$ là toàn ánh, và hạt nhân của nó là $\delta(E(\mathbb{Q}))$ theo @def:tdsc-sha. Vậy dãy là khớp.

Phép đếm cho thấy $|S^{(2)}(E/\mathbb{Q})|$ bằng $|E(\mathbb{Q})/2E(\mathbb{Q})|$ nhân với cấp của Ш$[2]$, và $|E(\mathbb{Q})/2E(\mathbb{Q})| = 2^{r+2}$ theo @thm:tdsc-rank-formula. Một cặp của $S^{(2)}(E/\mathbb{Q})$ đi tới phần tử đơn vị của Ш$[2]$ đúng khi nó nằm trong $\delta(E(\mathbb{Q}))$. Theo @prop:tdsc-covering-point, điều này xảy ra đúng khi phủ của nó có một điểm hữu tỉ.
:::

@fig:tdsc-selmer-sequence vẽ dãy này. Một phần tử không tầm thường của Ш$[2]$ là một phủ vi phạm nguyên lý Hasse. Định lý Legendre nói rằng các conic không bao giờ như vậy, còn các đường cong giống 1 thì có thể.

::: figure fig:tdsc-selmer-sequence {fig=t4-tdsc-selmer-sequence width=0.95}
Dãy Selmer dưới dạng ba hộp. Hộp bên trái chứa $\delta(E(\mathbb{Q}))$, một bản sao của $E(\mathbb{Q})/2E(\mathbb{Q})$, gồm các cặp được chạm tới bởi các điểm hữu tỉ. Hộp ở giữa chứa nhóm Selmer, gồm các cặp qua được mọi phép thử địa phương. Hộp bên phải chứa Ш$[2]$, gồm các phủ giải được địa phương không có điểm hữu tỉ, sai khác hộp bên trái. Dưới mỗi hộp là kích thước của nó với $E_{17}$.
:::

## Các số đồng dư tới 50

Chương trình của @alg:tdsc-rank chạy trên $E_n$ với cả 31 số $n \leq 50$ không có ước chính phương. Với 11 số trong đó, $n = 1$, 2, 3, 10, 11, 19, 26, 33, 35, 42 và 43, hạng Selmer bằng 0. Vậy các đường cong này có hạng 0, và các số $n$ này không phải là số đồng dư.

Với 20 số còn lại, hạng Selmer bằng 1, trừ $n = 17$, 34 và 41, ở đó nó bằng 2. Với cận tìm kiếm $B = 100$, chương trình tìm đủ điểm cho tất cả trừ bốn số, nên $f = s$. Bốn khoảng trống là $n = 17$, 23, 37 và 47, và chúng thuộc hai loại.

- Với $n = 23$, 37 và 47, các điểm tồn tại nhưng nằm ngoài cận. Với $n = 23$, cặp $(1, 2)$ được chạm tới bởi $x = 42025/289$, với $u = 205/17$. Với $n = 37$, cặp $(-1, -1)$ được chạm tới bởi $x = -1764/21025$, và với $n = 47$, cặp $(1, 2)$ được chạm tới bởi $x = 16851025/261121$.
- Với $n = 17$, không lần tìm kiếm nào có thể thành công. Chương 11 chứng tỏ bằng định lý Tunnell rằng 17 không phải là số đồng dư, nên $E_{17}$ có hạng 0. Nhóm Selmer của nó có 16 cặp, nên Ш$[2]$ có cấp 4.

Vậy với $n = 17$, đường cong $E_{17}$ có mười hai phủ giải được địa phương mà không có điểm hữu tỉ. Năm 1940 Lind và năm 1942 Reichardt đã độc lập tìm ra một đường cong giống 1 sớm hơn có cùng sự thất bại này, phương trình bậc bốn $2w^2 = u^4 - 17v^4$.

## Đường bậc ba của Selmer

Selmer đã đưa ra một đường bậc ba phẳng có cùng sự thất bại [@selmer1951].

::: proposition prop:tdsc-selmer-cubic (Đường bậc ba của Selmer)
Đường cong $3x^3 + 4y^3 + 5z^3 = 0$ trong $\mathbb{P}^2$ có điểm trên $\mathbb{R}$ và trên $\mathbb{Q}_p$ với mọi số nguyên tố $p$, nhưng không có điểm nào trên $\mathbb{Q}$.
:::

Các điểm thực dễ thấy trong @fig:tdsc-selmer-cubic: mọi đường thẳng $x = c$ đều gặp đường cong, vì một đa thức bậc ba thực theo $y$ có một nghiệm. Với $p$ không chia hết 60, một phép đếm điểm modulo $p$ theo kiểu Chương 6 cùng với nâng nghiệm Hensel cho một điểm $p$-adic. Các kiểm tra trực tiếp xử lý 2, 3 và 5. Chứng minh rằng không có điểm hữu tỉ là một phép xuống thang trên đường bậc ba $x^3 + y^3 + 60z^3 = 0$, và nó vượt quá phạm vi chương này.

::: figure fig:tdsc-selmer-cubic {fig=t4-tdsc-selmer-cubic width=0.7}
Các điểm thực của đường bậc ba của Selmer $3x^3 + 4y^3 + 5 = 0$ trong mặt phẳng $z = 1$. Đường cong là một nhánh, tiệm cận với đường thẳng $3x^3 + 4y^3 = 0$, và nó không đi qua điểm hữu tỉ nào.
:::

## Vì sao hạng khó tính

Phép xuống thang chặn trên hạng bởi $s$, và việc tìm kiếm chặn dưới bởi $f$. Khi $f = s$, hạng được biết. Khi $f < s$, hoặc là thiếu một điểm, hoặc là Ш$[2]$ không tầm thường, và phép xuống thang không phân biệt được trường hợp nào. Các phép xuống thang tinh hơn, theo 4 hoặc 8, có thể tách Ш$[2]$ thêm, nhưng mỗi phép có thể để lại một khoảng trống mới.

Chưa có thuật toán nào được biết là tính được hạng của mọi đường cong eliptic trên $\mathbb{Q}$. Nếu Ш hữu hạn với mọi đường cong, điều vẫn là một giả thuyết, thì việc lần lượt tìm kiếm và xuống thang sâu hơn luôn kết thúc. Một bản thảo của OpenAI, đề ngày 19 tháng 12 năm 2026, tuyên bố rằng nhóm này hữu hạn với mọi đường cong eliptic trên một trường số [@openai2026dd]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Giả thuyết Birch và Swinnerton-Dyer ở Chương 12 dự đoán hạng và cấp của Ш từ hàm $L$ của $E$.

::: check chk:tdsc-selmer
1. Nếu $|S^{(2)}(E/\mathbb{Q})| = 32$ và một lần tìm kiếm tìm được một điểm $P$ với $\delta(P)$ nằm ngoài $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, những hạng nào có thể xảy ra?
2. Vì sao ảnh của $\delta$ luôn nằm trong nhóm Selmer?
3. Hãy kiểm tra rằng $3x^3 + 4y^3 + 5z^3 = 0$ có một điểm thực với $z = 1$ và $x = 0$.
:::
