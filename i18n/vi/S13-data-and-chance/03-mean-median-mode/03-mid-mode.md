---
title: Mốt, và ba số đo xu thế trung tâm
source: content/S13-data-and-chance/03-mean-median-mode/03-mid-mode.md
source_hash: "b79378b4"
translator: agent
reviewed_by: ""
---

Cửa hàng của trường bán áo phông các cỡ S, M, L và XL. Tháng trước cửa hàng bán được 12 áo cỡ S, 31 áo cỡ M, 20 áo cỡ L và 7 áo cỡ XL. Để đặt áo mới, người bán hàng muốn biết cỡ nào bán chạy nhất. Một cỡ trung bình không có nghĩa, vì các cỡ là các loại. Câu trả lời là M, cỡ có tần số lớn nhất.

## Giá trị xuất hiện nhiều nhất

::: definition def:mid-mode (Mốt và số đo xu thế trung tâm) {lean="none: the school names for a value of greatest frequency in data, and for the mean, the median and the mode as one-number summaries of where the data lie"}
**Mốt** của dữ liệu là một giá trị có tần số lớn nhất. Dữ liệu có thể có nhiều hơn một mốt, khi hai hay nhiều giá trị cùng có tần số lớn nhất. Số trung bình cộng, số trung vị và mốt, mỗi số đều được gọi là một **số đo xu thế trung tâm**: một con số cho biết điểm giữa của dữ liệu nằm ở đâu.
:::

Mốt dùng được cho dữ liệu định tính và cho dữ liệu định lượng. Số trung bình cộng và số trung vị chỉ dùng được cho dữ liệu định lượng, vì chúng cộng hoặc sắp xếp các giá trị. Với số bàn thắng ở @fig:mid-table, mốt là 1 bàn thắng, với 6 trận. Với tiền tiêu vặt ở đầu chương, mốt là 10.

::: example ex:mid-two-modes (Hai mốt)
Cỡ giày của 9 học sinh là 35, 36, 36, 37, 38, 38, 39, 40, 41. Các giá trị 36 và 38 đều có tần số 2, và không giá trị nào có tần số lớn hơn. Vậy dữ liệu có hai mốt, 36 và 38.
:::

::: example ex:mid-no-mode (Một phản ví dụ: một mốt không cho biết điều gì)
Chiều cao của 5 học sinh là 141, 147, 150, 153 và 160 cm. Mỗi giá trị có tần số 1, nên theo định nghĩa, mỗi giá trị đều là một mốt. Một mốt mà là mọi giá trị thì không nói gì về điểm giữa. Với dữ liệu có ít giá trị bằng nhau, hãy dùng số trung vị hoặc số trung bình cộng.
:::

## Dịch chuyển tất cả các giá trị

Lớp của Ben làm một bài kiểm tra, và cô giáo cộng thêm 3 điểm cho mỗi học sinh. Ba số đo xu thế trung tâm thay đổi thế nào? @fig:mid-shift cho thấy một tập dữ liệu nhỏ trước và sau: cả biểu đồ chấm dịch sang phải 3 đơn vị.

::: figure fig:mid-shift {fig=s13-mid-shift width=0.85}
Dữ liệu 2, 3, 3, 4, 6 và cùng dữ liệu đó với mỗi giá trị được cộng thêm 3. Biểu đồ chấm dịch sang phải 3 đơn vị, và số trung bình cộng cũng vậy, từ 3.6 lên 6.6.
:::

::: proposition prop:mid-shift (Cộng một số vào mỗi giá trị)
Khi cùng một số $k$ được cộng vào mỗi giá trị dữ liệu, số trung bình cộng, số trung vị và mỗi mốt đều tăng thêm $k$.
:::

::: proof
Gọi dữ liệu là $x_1, x_2, \ldots, x_n$. Tổng mới là $(x_1 + k) + (x_2 + k) + \cdots + (x_n + k) = (x_1 + x_2 + \cdots + x_n) + n \times k$. Chia cho $n$: số trung bình cộng mới bằng số trung bình cộng cũ cộng $k$. Cộng $k$ không làm thay đổi thứ tự của các giá trị, vì $x_i \leq x_j$ đúng khi và chỉ khi $x_i + k \leq x_j + k$. Vậy các giá trị ở các vị trí giữa là các giá trị cũ cộng $k$, và số trung vị cũng vậy, kể cả khi nó là số trung bình cộng của hai giá trị. Cuối cùng, giá trị $x + k$ xuất hiện trong dữ liệu mới nhiều lần bằng $x$ xuất hiện trong dữ liệu cũ. Vậy các giá trị có tần số lớn nhất cũng dịch chuyển $k$.
:::

Cùng một kiểu chứng minh cho thấy nhân mỗi giá trị với một số dương $k$ thì nhân số trung bình cộng, số trung vị và mỗi mốt với $k$. Ví dụ, các giá tính bằng đồng xu cùng tăng 10% thì được nhân với 1.1, và số trung bình cộng và số trung vị của chúng cũng vậy.

::: example ex:mid-bonus (Dùng quy tắc)
Điểm của một bài kiểm tra có số trung bình cộng là 61, số trung vị là 58 và mốt là 55. Mỗi học sinh được cộng thêm 3 điểm. Tìm các số đo xu thế trung tâm mới mà không cần dữ liệu.

Bước 1. Điểm cộng thêm cộng $k = 3$ vào mỗi giá trị.

Bước 2. Theo @prop:mid-shift, số trung bình cộng mới là $61 + 3 = 64$, số trung vị mới là $58 + 3 = 61$, và mốt mới là $55 + 3 = 58$.
:::

::: pitfall pit:mid-mode-frequency (Mốt là một giá trị, không phải một tần số)
Minh nói: “Mốt của số bàn thắng là 6.” Nhưng 6 đếm số trận có 1 bàn thắng, và nó không phải số bàn thắng. Mốt là giá trị, 1 bàn thắng. Tần số của nó, 6, cho biết mốt xuất hiện bao nhiêu lần.
:::

::: check chk:mid-mode
1. Tìm mốt của các màu đỏ, xanh dương, đỏ, xanh lá, xanh dương, đỏ, vàng.
2. Tìm các mốt của 4, 7, 7, 2, 4, 9, 1.
3. Vì sao cửa hàng trong mục này có mốt của các cỡ áo, nhưng không có số trung bình cộng?
4. Số trung bình cộng của một số nhiệt độ là 12 độ và số trung vị là 11 độ. Mỗi nhiệt độ giảm 5 độ. Tìm số trung bình cộng và số trung vị mới.
:::
