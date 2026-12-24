---
title: "Siêu đồ thị"
source: content/D7-extremal-combinatorics/10-flag-algebras/08-flga-hypergraphs.md
source_hash: "646fe08f"
translator: agent
reviewed_by: ""
---

## Cùng một cỗ máy cho các bộ ba

Không có gì từ @sec:flga-flags đến @sec:flga-semidefinite phụ thuộc vào việc mỗi cạnh có hai đỉnh. Trong mục này, ta xét các *siêu đồ thị 3-đều*, tức là các siêu đồ thị mà mỗi cạnh có ba đỉnh. Một kiểu là một siêu đồ thị 3-đều trên $[k]$, một cờ là một siêu đồ thị 3-đều có $k$ đỉnh gốc được đánh số sinh ra kiểu đó, còn mật độ, tích, trung bình và chứng chỉ được định nghĩa bằng đúng những lời như trước. Mọi chứng minh vẫn giữ nguyên, vì các chứng minh đó chỉ nói về các tập đỉnh ngẫu nhiên.

Trường hợp mở quan trọng nhất là bài toán Turán trong Chương 2: tìm $\pi(K_4^{(3)})$, mật độ lớn nhất của các bộ ba sao cho không có bốn điểm nào chứa đủ cả bốn bộ ba của chúng. Theo @prop:esst-turan-construction, mật độ này ít nhất là $\frac59$, và Turán nêu giả thuyết rằng nó bằng $\frac59$ [@turan1941].

::: example ex:flga-first-bounds (Những cận đầu tiên cho tứ diện)
Cho $\mathcal{G}$ là lớp các siêu đồ thị 3-đều không chứa $K_4^{(3)}$. Khi không dùng bình phương nào, @thm:flga-certificate nói rằng $\pi(K_4^{(3)})$ không vượt quá mật độ lớn nhất của một thành viên của $\mathcal{G}$ có $m$ đỉnh. Với $m = 4$, mật độ này là $\frac34$. Với $m = 5$, mật độ này là $\frac{7}{10}$, vì có thể có không quá 7 trong 10 bộ ba (@ex:esst-decaen-small).

Bây giờ lấy một bình phương với $m = 4$. Dùng kiểu cỡ 2, và các cờ cỡ 3: cờ $e$, trong đó hai đỉnh gốc và đỉnh thứ ba tạo thành một cạnh, và cờ $\bar e$, trong đó ba đỉnh này không tạo thành một cạnh. Với $i = 0, 1, 2, 3$, có đúng một siêu đồ thị 3-đều $T_i$ trên 4 đỉnh có $i$ cạnh. Chọn hai đỉnh gốc và gọi các đỉnh còn lại là $x$ và $y$. Bộ ba gồm hai đỉnh gốc với $x$ và bộ ba gồm hai đỉnh gốc với $y$ là một cặp ngẫu nhiên trong bốn bộ ba. Do đó trong $T_i$, cả hai bộ ba là cạnh với xác suất $\binom i2 / 6$, đúng một bộ ba là cạnh với xác suất $i(4 - i)/6$, và không bộ ba nào là cạnh với xác suất $\binom{4-i}{2}/6$. Giá trị của $(e - 2\bar e)^2$ trong ba trường hợp lần lượt là $1$, $-2$ và $4$. Do đó
$$ [\![ (e - 2 \bar e)^2 ]\!] = 4\, T_0 + T_1 - \tfrac12 T_2 - \tfrac12 T_3 . $$ {#eq:flga-tetrahedron-square}
Các mật độ cạnh của $T_0, \dots, T_3$ là $0, \frac14, \frac12, \frac34$. Với một phần sáu của bình phương này, ta được các giá trị $\frac23, \frac{5}{12}, \frac{5}{12}, \frac23$. Do đó $\pi(K_4^{(3)}) \le \frac23$.
:::

Đây là cận của de Caen trong @thm:esst-decaen, bây giờ chỉ là một dòng số học. Muốn có cận tốt hơn thì phải lấy $m$ lớn hơn.

## Các cận theo năm

Bảng sau và @fig:flga-tetrahedron cho thấy các cận trên của $\pi(K_4^{(3)})$ mà chúng tôi tìm được trong tài liệu.

| Năm | Cận trên | Nguồn | Tình trạng |
|---|---|---|---|
| 1983 | $\frac23 = 0.666\dots$ | de Caen [@decaen1983] | chứng minh, @thm:esst-decaen |
| 1999 | $\frac{3 + \sqrt{17}}{12} = 0.59359\dots$ | Chung và Lu [@chunglu1999] | chứng minh |
| 2010 | $0.561666$ | Razborov [@razborov2010] | đại số cờ, tính toán bằng số |
| 2012 | $0.5615$ | Baber [@baber2012] | đại số cờ, bản thảo |
| 2026 | $0.557789$ | Jeong và các đồng tác giả [@jeong2026] | bản thảo, phiên bản thứ hai vào tháng 10 năm 2026, chưa được bình duyệt |

::: figure fig:flga-tetrahedron {fig=d7-flga-tetrahedron width=0.9}
Các cận trên cho mật độ Turán của $K_4^{(3)}$ theo năm. Đường nằm ngang là cận dưới $\frac59 = 0.555\dots$ từ cách xây dựng của Turán. Các điểm tô đặc là các chứng minh trong những bài báo đã được bình duyệt, các hình tròn rỗng là các kết quả tính bằng số hoặc các bản thảo. Thang ở bên trái bắt đầu từ 0.55.
:::

Giả thuyết vẫn còn mở. Hai bản thảo năm 2026 đưa ra những con số mới. Vào tháng 12 năm 2026, cả hai đều chưa được bình duyệt, và không có gì trong chương này phụ thuộc vào hai bản thảo đó. Một bản thảo ngày 23 tháng 9 năm 2026 của G. Jeong và các đồng tác giả, trong phiên bản thứ hai ngày 2 tháng 10, tuyên bố cận $\pi(K_4^{(3)}) < 0.557789$. Theo bản thảo, có một chứng chỉ chính xác cho bảy đỉnh, với một điều kiện bổ sung về các bậc, và một chứng minh hình thức bằng Lean 4 [@jeong2026]. Một bản thảo ngày 24 tháng 10 năm 2026 của B. Lidický và J. Volec giải các bài toán quy hoạch nửa xác định lớn hơn, và đưa ra giá trị $0.55753$ cho bài toán này từ tính toán bằng số [@lidickyvolec2026]. Chúng tôi chưa kiểm tra các chứng chỉ đó.

Một lý do khiến bài toán khó là siêu đồ thị 3-đều được phỏng đoán là tốt nhất không phải là duy nhất. Có rất nhiều cách xây dựng khác nhau với mật độ $\frac59$, và số cách đó tăng theo cấp số mũ [@keevash2011]. Một vài cách trong số đó được cho trong @exr:esst-second-construction. Theo @prop:flga-sharp, mỗi cách xây dựng như vậy cho các phương trình mà một chứng chỉ chặt buộc phải thỏa mãn. A. A. Razborov đã giải quyết một trường hợp có thêm một điều kiện. Nếu một siêu đồ thị 3-đều không chứa $K_4^{(3)}$, và ngoài ra không có bốn đỉnh nào sinh ra đúng một cạnh, thì mật độ của siêu đồ thị đó không vượt quá $\frac59 + o(1)$ [@razborov2010]. Kết quả này được phát biểu mà không chứng minh.

## Hai bài toán họ hàng

*Tứ diện bỏ đi một cạnh.* Gọi $K_4^{(3)-}$ là siêu đồ thị 3-đều có bốn đỉnh và ba cạnh. Một cách xây dựng lặp của P. Frankl và Z. Füredi cho $\pi(K_4^{(3)-}) \ge \frac27 = 0.2857\dots$ [@franklfuredi1984]. R. Baber và J. Talbot chứng minh cận trên $0.2871$ bằng đại số cờ [@babertalbot2011]. Bản thảo [@lidickyvolec2026] đưa ra $0.2865$, cũng từ tính toán bằng số. Giá trị chính xác vẫn chưa biết.

*Các chu trình chặt.* Chu trình chặt $C_\ell^{(3)}$ có các đỉnh $0, \dots, \ell - 1$ và mọi cạnh $\{i, i+1, i+2\}$ modulo $\ell$. Nếu $\ell$ chia hết cho 3, chu trình này nằm trong một siêu đồ thị 3-phần đầy đủ, 3-đều, nên mật độ Turán của nó bằng 0 (@cor:esst-partite-zero). N. Kamčev, S. Letzter và A. Pokrovskiy chứng minh rằng với mọi $\ell$ đủ lớn không chia hết cho 3, mật độ này là $2\sqrt3 - 3 = 0.464\dots$ [@kamcev2024]. Kết quả này được phát biểu mà không chứng minh. Một bản thảo ngày 3 tháng 6 năm 2025, chưa được bình duyệt, tuyên bố điều tương tự với mọi $\ell \ge 7$ không chia hết cho 3 [@bodnar2025]. Vì số này là số vô tỉ, nên nó không phải là cận $B$ của bất kỳ chứng chỉ nào có các ma trận hữu tỉ.

Cũng có nhiều kết quả chính xác. V. Falgas-Ravry và E. R. Vaughan tìm ra mật độ Turán của một số họ siêu đồ thị 3-đều bằng phương pháp nửa xác định, và ai cũng có thể dùng miễn phí chương trình Flagmatic của họ [@falgasravry2013].

::: check chk:flga-hypergraphs
1. Có bao nhiêu siêu đồ thị 3-đều có 4 đỉnh, sai khác đẳng cấu? Tại sao số này nhỏ như vậy?
2. Áp dụng @ex:flga-first-bounds với $m = 4$ và không dùng bình phương nào, ta được gì cho $\pi(K_4^{(3)-})$?
3. Hàng nào trong bảng có một chứng minh đầy đủ trên giấy trong cuốn sách này?
:::
