---
title: Số trung vị
source: content/S13-data-and-chance/03-mean-median-mode/02-mid-median.md
source_hash: "757a4f7f"
translator: agent
reviewed_by: ""
---

Bảy người bạn của Mai kể cho bạn ấy số phút họ đã đọc sách tối qua: 12, 15, 9, 20, 14, 11 và 18. Mai muốn có một con số cho “một thời gian thường gặp”. Bạn ấy sắp xếp các thời gian theo thứ tự, từ ngắn nhất đến dài nhất: 9, 11, 12, 14, 15, 18, 20. Thời gian ở giữa là 14 phút. Ba người bạn đọc ít hơn, và ba người đọc nhiều hơn.

## Giá trị ở giữa

::: definition def:mid-median (Số trung vị) {lean="none: the school name for the middle value of data in order, with the mean of the two middle values for an even number of values"}
Sắp xếp $n$ giá trị của dữ liệu định lượng theo thứ tự, từ nhỏ nhất đến lớn nhất. Khi $n$ lẻ, **số trung vị** là giá trị ở giữa, tức là giá trị ở vị trí $\dfrac{n + 1}{2}$. Khi $n$ chẵn, số trung vị là số trung bình cộng của hai giá trị ở giữa, ở các vị trí $\dfrac{n}{2}$ và $\dfrac{n}{2} + 1$.
:::

@fig:mid-median cho thấy cả hai trường hợp. Với 7 giá trị, vị trí ở giữa là $\dfrac{7 + 1}{2} = 4$, và số trung vị là 14. Khi người bạn thứ tám đọc 25 phút, hai vị trí ở giữa là 4 và 5, và số trung vị là $(14 + 15) \div 2 = 14.5$.

::: figure fig:mid-median {fig=s13-mid-median width=0.95}
Số trung vị của dữ liệu đã sắp xếp. (a) Với 7 giá trị, số trung vị là giá trị thứ tư, 14. (b) Với 8 giá trị, số trung vị là số trung bình cộng của giá trị thứ tư và giá trị thứ năm: 14.5.
:::

Số trung vị chia dữ liệu thành hai nửa có cùng cỡ. Đây là tính chất chính của nó.

::: proposition prop:mid-half (Số trung vị chia đôi dữ liệu)
Nhiều nhất một nửa số giá trị dữ liệu nhỏ hơn số trung vị, và nhiều nhất một nửa số giá trị dữ liệu lớn hơn số trung vị.
:::

::: proof
Sắp xếp $n$ giá trị theo thứ tự: $x_1 \leq x_2 \leq \cdots \leq x_n$. Gọi $m$ là số trung vị.

Khi $n$ lẻ, $m$ là $x_p$ với $p = \dfrac{n + 1}{2}$. Một giá trị nhỏ hơn $m$ đứng trước vị trí $p$, nên có nhiều nhất $p - 1 = \dfrac{n - 1}{2}$ giá trị như vậy. Số đó nhỏ hơn một nửa của $n$. Tương tự, một giá trị lớn hơn $m$ đứng sau vị trí $p$, và có nhiều nhất $\dfrac{n - 1}{2}$ giá trị như vậy.

Khi $n$ chẵn, gọi $p = \dfrac{n}{2}$. Khi đó $m$ là số trung bình cộng của $x_p$ và $x_{p+1}$, nên $x_p \leq m \leq x_{p+1}$. Một giá trị nhỏ hơn $m$ thì nhỏ hơn $x_{p+1}$, nên nó đứng trước vị trí $p + 1$. Có nhiều nhất $p = \dfrac{n}{2}$ giá trị như vậy. Tương tự, một giá trị lớn hơn $m$ đứng sau vị trí $p$, và có nhiều nhất $\dfrac{n}{2}$ giá trị như vậy.
:::

Vậy số trung vị là một “điểm giữa” theo nghĩa đếm: bên trái nó có nhiều giá trị bằng bên phải, hoặc gần như vậy. Số trung bình cộng là một “điểm giữa” theo nghĩa cân bằng, như ở S8.

## Số trung vị từ một bảng tần số

Trong một bảng tần số, các giá trị đã được sắp xếp theo thứ tự. Ta đếm các vị trí, không đếm các hàng.

::: example ex:mid-goals-median (Số trung vị của số bàn thắng)
Tìm số trung vị của số bàn thắng ở @fig:mid-table.

Bước 1. Có $n = 20$ trận, một số chẵn. Hai vị trí ở giữa là 10 và 11.

Bước 2. Đếm dần xuống theo bảng. Giá trị 0 chiếm các vị trí từ 1 đến 3. Giá trị 1 chiếm các vị trí từ 4 đến 9. Giá trị 2 chiếm các vị trí từ 10 đến 14.

Bước 3. Cả vị trí 10 và vị trí 11 đều là 2, nên số trung vị là $(2 + 2) \div 2 = 2$ bàn thắng.
:::

::: example ex:mid-not-median (Một phản ví dụ: điểm giữa của danh sách như khi được viết ra)
Các bạn của Mai đưa ra thời gian của mình theo thứ tự 12, 15, 9, 20, 14, 11, 18. Điểm giữa của danh sách này là số thứ tư, 20. Nhưng 20 là thời gian dài nhất, không phải một thời gian ở giữa. Số trung vị là điểm giữa của dữ liệu đã sắp xếp. Nếu không sắp xếp, “điểm giữa” phụ thuộc vào việc ai nói trước.
:::

::: pitfall pit:mid-median-rows (Hàng ở giữa của một bảng)
Ben tìm số trung vị của bảng số bàn thắng bằng cách lấy hàng ở giữa, là hàng của 2 bàn thắng. Ở đây bạn ấy gặp may. Với một bảng có các hàng 0: 10 trận, 1: 2 trận và 2: 1 trận, hàng ở giữa là 1. Nhưng số trung vị là 0, vì 10 trong 13 giá trị là 0. Hãy đếm vị trí của các giá trị, không đếm các hàng.
:::

::: check chk:mid-median
1. Tìm số trung vị của 8, 3, 6, 10, 4.
2. Tìm số trung vị của 8, 3, 6, 10, 4, 7.
3. Một bảng tần số về cỡ giày ghi: 36: 2 học sinh, 37: 5, 38: 6, 39: 4, 40: 1. Tìm số trung vị.
4. Số trung vị của các số tự nhiên có thể là một số không phải số tự nhiên không? Hãy cho một ví dụ.
:::
