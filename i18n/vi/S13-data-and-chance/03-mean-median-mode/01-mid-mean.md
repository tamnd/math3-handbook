---
title: Số trung bình cộng từ một bảng tần số
source: content/S13-data-and-chance/03-mean-median-mode/01-mid-mean.md
source_hash: "fd1daa1e"
translator: agent
reviewed_by: ""
---

Câu lạc bộ bóng đá của Leo đã đá 20 trận trong năm nay. Bạn ấy ghi lại số bàn thắng câu lạc bộ ghi được trong mỗi trận, và lập một bảng tần số. @fig:mid-table cho thấy biểu đồ chấm và bảng. Để tìm số trung bình cộng, Leo có thể viết ra cả 20 số và cộng chúng lại. Nhưng bảng đã chứa sẵn những thông tin bạn ấy cần.

::: figure fig:mid-table {fig=s13-mid-table width=0.9}
Số bàn thắng trong 20 trận. Cột thứ ba của bảng nhân mỗi số bàn thắng với số trận có số bàn thắng đó. Các tổng là 20 trận và 36 bàn thắng.
:::

## Quy tắc cho một bảng

Nhớ lại từ S8 rằng số trung bình cộng của $n$ giá trị dữ liệu là tổng của chúng chia cho $n$. Trong một bảng tần số, các giá trị bằng nhau được đếm chung. Ba trận có 0 bàn thắng, sáu trận có 1 bàn thắng, và cứ thế.

::: proposition prop:mid-table (Số trung bình cộng từ một bảng tần số)
Một bảng tần số có các giá trị $v_1, v_2, \ldots, v_k$ với các tần số $f_1, f_2, \ldots, f_k$. Số giá trị dữ liệu là $n = f_1 + f_2 + \cdots + f_k$, và số trung bình cộng của dữ liệu là
$$\frac{v_1 \times f_1 + v_2 \times f_2 + \cdots + v_k \times f_k}{n}.$$
:::

::: proof
Mỗi giá trị dữ liệu xuất hiện trong đúng một hàng của bảng, nên số giá trị dữ liệu là tổng các tần số. Để cộng tất cả các giá trị dữ liệu, hãy gom các giá trị bằng nhau lại. Giá trị $v_1$ xuất hiện $f_1$ lần, và $f_1$ bản của $v_1$ cộng lại được $v_1 \times f_1$. Điều tương tự đúng với mỗi hàng. Vậy tổng của tất cả các giá trị dữ liệu là $v_1 \times f_1 + v_2 \times f_2 + \cdots + v_k \times f_k$. Số trung bình cộng là tổng này chia cho $n$.
:::

::: example ex:mid-goals (Số bàn thắng trung bình)
Tìm số trung bình cộng của số bàn thắng ở @fig:mid-table.

Bước 1. Nhân mỗi giá trị với tần số của nó: $0 \times 3 = 0$, $1 \times 6 = 6$, $2 \times 5 = 10$, $3 \times 4 = 12$ và $4 \times 2 = 8$.

Bước 2. Cộng các tích: $0 + 6 + 10 + 12 + 8 = 36$. Câu lạc bộ ghi được tất cả 36 bàn thắng.

Bước 3. Cộng các tần số: $3 + 6 + 5 + 4 + 2 = 20$ trận.

Bước 4. Chia: $36 \div 20 = 1.8$. Số trung bình cộng là 1.8 bàn thắng mỗi trận.
:::

Không trận nào có 1.8 bàn thắng. Số trung bình cộng không nhất thiết là một giá trị dữ liệu, và với các số đếm, nó không nhất thiết là một số tự nhiên. Nó nói rằng 36 bàn thắng trong 20 trận cũng nhiều bằng 1.8 bàn thắng trong mỗi trận.

::: example ex:mid-not-table-mean (Một phản ví dụ: số trung bình cộng của cột thứ nhất)
Sam cộng năm giá trị ở cột thứ nhất và chia cho 5: $(0 + 1 + 2 + 3 + 4) \div 5 = 2$. Đây không phải số trung bình cộng của dữ liệu. Cách này coi mỗi số bàn thắng như thể nó chỉ xảy ra trong một trận. 6 trận có 1 bàn thắng được đếm sáu lần trong dữ liệu, nhưng chỉ một lần trong tổng của Sam.
:::

## Ước lượng số trung bình cộng từ một bảng ghép nhóm

Ở Chương 2, Leo đã ghép 30 chiều cao của lớp mình thành các khoảng 5 cm. Bảng ghép nhóm không cho các chiều cao chính xác. Nhưng ta có thể ước lượng số trung bình cộng: ta lấy điểm giữa của mỗi khoảng thay cho tất cả các giá trị trong khoảng đó.

::: example ex:mid-estimate (Ước lượng chiều cao trung bình)
Các khoảng từ 135 đến dưới 175 cm có các tần số 2, 3, 7, 8, 4, 3, 2 và 1.

Bước 1. Điểm giữa của các khoảng là 137.5, 142.5, 147.5, 152.5, 157.5, 162.5, 167.5 và 172.5.

Bước 2. Nhân mỗi điểm giữa với tần số của nó rồi cộng lại: $137.5 \times 2 + 142.5 \times 3 + \cdots + 172.5 \times 1 = 4{,}580$.

Bước 3. Chia cho 30: $4{,}580 \div 30 \approx 152.7$ cm.
:::

Các chiều cao chính xác của Chương 2 cộng lại được 4,560, nên số trung bình cộng thật là $4{,}560 \div 30 = 152$ cm. Giá trị ước lượng khá gần. Nó chỉ là một giá trị ước lượng, vì trong mỗi khoảng có những chiều cao nhỏ hơn điểm giữa và có những chiều cao lớn hơn.

::: pitfall pit:mid-rows (Chia cho số hàng)
Kim cộng các tích của bảng số bàn thắng và được 36. Rồi bạn ấy chia cho 5, là số hàng, và được 7.2 bàn thắng mỗi trận. Không trận nào có nhiều hơn 4 bàn thắng, nên 7.2 không thể đúng. Hãy chia cho số giá trị dữ liệu, tức là tổng các tần số.
:::

::: check chk:mid-mean
1. Một bảng về số thú cưng của 10 học sinh ghi: 0 thú cưng: 4 học sinh, 1 thú cưng: 3, 2 thú cưng: 2, 3 thú cưng: 1. Tìm số thú cưng trung bình.
2. Vì sao số bàn thắng trung bình có thể là 1.8, dù không trận nào có 1.8 bàn thắng?
3. Số trung bình cộng của một bảng tần số luôn nằm giữa giá trị nhỏ nhất và giá trị lớn nhất. Hãy kiểm tra điều này với số bàn thắng.
4. Mười bưu kiện có khối lượng từ 0 đến dưới 2 kg (4 bưu kiện) và từ 2 đến dưới 4 kg (6 bưu kiện). Hãy ước lượng khối lượng trung bình.
:::
