---
title: "Các hàng của tam giác"
source: content/S21-counting-and-probability/04-pascals-triangle/01-pas-rows.md
source_hash: "f7786f7a"
translator: agent
reviewed_by: ""
---

Ta đặt các hệ số nhị thức vào một bảng. Ta đánh số các hàng từ 0, và trong mỗi hàng ta đánh số các vị trí từ 0.

::: definition def:pas-triangle (Tam giác Pascal)
**Tam giác Pascal** là bảng các hệ số nhị thức trong đó hàng $n$ chứa $n + 1$ số
$$ \binom{n}{0}, \ \binom{n}{1}, \ \binom{n}{2}, \ \dots, \ \binom{n}{n}. $$
Số ở vị trí $k$ của hàng $n$ là $\binom{n}{k}$. Ta viết mỗi hàng bên dưới hàng trước nó, với điểm giữa của mọi hàng nằm trên cùng một đường thẳng đứng.
:::

Vậy hàng 0 là $\binom{0}{0} = 1$, hàng 1 là $1, 1$, và hàng 4 là $\binom{4}{0}, \dots, \binom{4}{4} = 1, 4, 6, 4, 1$. @fig:pas-opening cho thấy các hàng 0 đến 7. Trong hình đó, ta lập các hàng bằng các tổng. @sec:pas-rule chứng minh rằng các tổng cho các hệ số nhị thức.

## Các hàng cho thấy gì

Các kết quả của Chương 3 trở thành các quy luật trong các hàng.

1. Mỗi hàng bắt đầu và kết thúc bằng 1, vì $\binom{n}{0} = \binom{n}{n} = 1$. Có một cách để không chọn gì, và một cách để chọn tất cả các đồ vật.
2. Mỗi hàng đọc từ trái sang phải và từ phải sang trái đều như nhau, vì $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry). Đường thẳng đứng qua đỉnh là một trục đối xứng của tam giác.
3. Số ở vị trí 1 của hàng $n$ là $\binom{n}{1} = n$, chính là số thứ tự của hàng.
4. Các số ở vị trí 2 là $\binom{2}{2}, \binom{3}{2}, \binom{4}{2}, \dots = 1, 3, 6, 10, 15, \dots$. Đây là các [[triangle-number|số tam giác]], vì $\binom{n}{2} = \frac{n (n - 1)}{2}$.
5. Tổng của hàng $n$ là $2^n$ (@cor:cmb-sum).

::: example ex:pas-row-sums (Tổng các hàng)
Tổng của các hàng 0 đến 6 là
$$ 1, \quad 1 + 1 = 2, \quad 1 + 2 + 1 = 4, \quad 8, \quad 16, \quad 32, \quad 1 + 6 + 15 + 20 + 15 + 6 + 1 = 64. $$
Mỗi tổng gấp đôi tổng trước nó. @sec:pas-rule giải thích điều này: mỗi số của một hàng góp vào hai số của hàng tiếp theo.
:::

::: example ex:pas-middle (Giữa một hàng)
Hàng 8 là $1, 8, 28, 56, 70, 56, 28, 8, 1$. Hàng này có 9 số, nên có một số ở giữa, $\binom{8}{4} = 70$. Hàng 7 có 8 số, và hai số bằng nhau $\binom{7}{3} = \binom{7}{4} = 35$ nằm ở giữa. Trong mỗi hàng, các số tăng dần đến giữa rồi giảm dần (@exr:pas-increase).
:::

::: pitfall pit:pas-count-from-zero (Các hàng bắt đầu từ hàng 0)
Hàng trên cùng là hàng 0, và vị trí đầu tiên của một hàng là vị trí 0. Vậy hàng thứ sáu tính từ trên xuống là hàng 5, và số thứ ba của hàng 6 là $\binom{6}{2} = 15$, không phải $\binom{6}{3} = 20$. Hàng $n$ có $n + 1$ số.
:::

::: check chk:pas-rows
1. Viết hàng 6 bằng công thức của @thm:cmb-formula.
2. Hàng nào có số thứ hai là 12? Viết ba số đầu tiên của hàng đó.
3. Tổng của hàng 9 bằng bao nhiêu?
4. Số 21 nằm ở những vị trí nào của hàng 7?
:::
