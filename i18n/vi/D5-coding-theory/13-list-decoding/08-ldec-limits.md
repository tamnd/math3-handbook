---
title: "Tiến về dung lượng"
source: content/D5-coding-theory/13-list-decoding/08-ldec-limits.md
source_hash: "72aea341"
translator: agent
reviewed_by: ""
---

Theo @thm:ldec-capacity, có những mã trên bảng chữ cái lớn cho phép một tỉ lệ lỗi gần $1 - R$. Thuật toán Guruswami-Sudan đạt tới $1 - \sqrt{R}$. Tại $R = 1/4$, hai số này là $0.75$ và $0.5$. Mục này phát biểu, không chứng minh, những gì đã biết về khoảng cách giữa chúng.

## Hai họ mã tốt hơn

::: proposition prop:ldec-parvaresh-vardy (Parvaresh và Vardy, chỉ phát biểu) {lean="none: the codes of Parvaresh and Vardy are not in Mathlib; the book gives no proof"}
Với mỗi số nguyên $m \ge 1$, có những họ mã tốc độ $R$ trên các bảng chữ cái ngày càng lớn, với $0 < R < 1/m$. Chúng giải mã được theo danh sách trong thời gian đa thức với mọi tỉ lệ lỗi nhỏ hơn
$$ 1 - (mR)^{m/(m+1)} . $$ {#eq:ldec-parvaresh-vardy}
:::

Một từ mã cho tại mỗi điểm giá trị của $m$ đa thức phụ thuộc lẫn nhau. Với $m = 2$, tỉ lệ này lớn hơn $1 - \sqrt{R}$ chỉ khi $R < 1/16$. Vậy các mã này [@parvaresh2005] có ích ở tốc độ thấp.

Guruswami và Rudra thay đổi mã Reed-Solomon. Cho $\gamma$ là một phần tử nguyên thủy của $\mathbb{F}_q$, và cho $m$ là ước của $n = q - 1$. Mã *gấp* với tham số $m$ có cùng các thông điệp $f$ với $\deg f < k$. Các chữ cái của nó là các cột
$$ \bigl( f(\gamma^{jm}), f(\gamma^{jm+1}), \dots, f(\gamma^{jm+m-1}) \bigr) , \qquad 0 \le j < n/m , $$ {#eq:ldec-folded}
trong bảng chữ cái $\mathbb{F}_q^m$ (@fig:ldec-folded).

::: figure fig:ldec-folded {fig=d5-ldec-folded width=0.8}
Phép gấp với $m = 4$ và $n = 16$ trên $\mathbb{F}_{17}$. Bốn giá trị liên tiếp trở thành một chữ cái. Bốn lỗi trong một cột giờ chỉ là một chữ cái sai.
:::

Tốc độ không thay đổi. Một bộ giải mã có thể dùng việc các giá trị trong một cột có liên hệ với nhau: chúng là giá trị của $f(x), f(\gamma x), f(\gamma^2 x), \dots$ tại một điểm.

::: proposition prop:ldec-folded (Guruswami và Rudra, chỉ phát biểu) {lean="none: the theorem of Guruswami and Rudra on folded codes is not in Mathlib; the book gives no proof"}
Cho $0 < R < 1$ và $\varepsilon > 0$. Có một họ mã Reed-Solomon gấp có tốc độ ít nhất $R$, giải mã được theo danh sách với tỉ lệ lỗi $1 - R - \varepsilon$. Thời gian, kích thước danh sách và kích thước bảng chữ cái là đa thức theo độ dài.
:::

Bậc của các đa thức này tăng lên khi $\varepsilon$ nhỏ đi [@guruswamirudra2008]. Tập P19 (Lý thuyết mã hiện đại) trình bày các mã này.

## Chính các mã Reed-Solomon

Các mã Reed-Solomon có làm tốt hơn $1 - \sqrt{R}$ không? Điều đó phụ thuộc vào các điểm $\alpha_i$. Lấy cả $n = 2^h$ điểm của $\mathbb{F}_{2^h}$ và số chiều $k = n^{1 - \varepsilon}$, để tốc độ $R$ dần tới 0. Khi đó có vô hạn giá trị $n$ thỏa mãn điều sau. Với một $y$ nào đó, danh sách các từ mã trùng với $y$ tại ít nhất $n R^{1/2 + \varepsilon}$ vị trí dài hơn mọi đa thức theo $n$ [@kumarronzewi2026]. Bán kính Johnson ứng với $n R^{1/2}$ vị trí. Với các điểm ngẫu nhiên trong một trường có kích thước tuyến tính theo $n$, mã đạt tới dung lượng với xác suất cao [@alrabiah2025]. Kết quả này chặn độ dài danh sách nhưng không cho thuật toán nào. Một bản thảo năm 2026 cho một thuật toán thời gian đa thức tiến gần tới dung lượng trên các trường nguyên tố, với mọi tốc độ hằng và mọi cách chọn các điểm [@brakensiek2026].

## Những cách dùng khác của danh sách

- *Thông tin mềm.* Bên nhận thường biết mình chắc chắn đến đâu về mỗi chữ cái. Koetter và Vardy cho một vị trí nhiều điểm $(\alpha_i, \beta)$, với các bội tăng theo xác suất của $\beta$ [@koettervardy2003]. Chứng minh của @thm:ldec-multiplicity vẫn như cũ: tổng các bội trên đường cong $y = f(x)$ phải vượt quá $D$.
- *Khôi phục danh sách.* Giả sử mỗi vị trí có một danh sách ngắn các chữ cái có thể, chẳng hạn lấy từ một bộ giải mã trong (Mục 7.6). Với tổng cộng $N$ điểm $(\alpha_i, \beta)$, thay $n$ bởi $N$ khi đếm các phương trình. Khi đó @alg:ldec-gs tìm mọi $f$ đi qua $t > \sqrt{N(k - 1)}$ điểm trong số đó, nếu $r$ đủ lớn. D16 (Giả ngẫu nhiên) dùng điều này để xây dựng các bộ trích xuất.
- *Mã Hadamard.* Mã $\operatorname{RM}(1, m)$ có khoảng cách tương đối $1/2$, và $J_2(1/2) = 1/2$. Thuật toán Goldreich-Levin liệt kê mọi từ mã trong phạm vi tỉ lệ lỗi $1/2 - \varepsilon$ (Mục 9.7) [@goldreichlevin1989].

## Những gì ta chưa bàn tới

Ta đã bỏ qua phép nội suy nhanh và phép phân tích nhân tử tổng quát cho đa thức hai biến. Ta cũng bỏ qua giải mã danh sách cho các mã hình học đại số, và các cận dưới cho kích thước danh sách.

Với mã nhị phân, một câu hỏi vẫn còn mở. Theo @thm:ldec-capacity, có những mã với tốc độ gần $1 - h(\rho)$ và danh sách ngắn. Chưa biết họ mã tường minh nào có bộ giải mã danh sách hiệu quả đạt tới dung lượng này [@kumarronzewi2026].

::: check chk:ldec-limits
1. Với $R = 1/64$, so sánh các tỉ lệ lỗi của giải mã duy nhất, của thuật toán Guruswami-Sudan và của @eq:ldec-parvaresh-vardy với $m = 2$.
2. Trong @fig:ldec-folded, những chữ cái sai nào của mã gấp đến từ các lỗi tại các vị trí 0, 1, 2 và 3? Còn từ các lỗi tại 0, 4, 8 và 12 thì sao?
3. Mỗi vị trí trong 32 vị trí có hai chữ cái có thể, nên $N = 64$. Cho $k = 4$ và cho $r$ lớn. Đa thức $f$ phải đi qua bao nhiêu điểm trong 64 điểm?
:::
