---
title: "Mã mới từ mã cũ"
source: content/D5-coding-theory/03-hamming-golay/03-hgol-modify.md
source_hash: "91f9e65b"
translator: agent
reviewed_by: ""
---

Ba phép biến đổi đơn giản làm thay đổi độ dài của một mã đi 1. Chúng dẫn từ mã Golay độ dài 24, vốn dễ nghiên cứu, tới mã hoàn hảo độ dài 23.

## Ba phép biến đổi

::: definition def:hgol-extended (Mã mở rộng)
**Mã mở rộng** của một mã tuyến tính $C \subseteq \mathbb{F}_q^n$ là mã độ dài $n + 1$
$$ \widehat{C} = \{ (c_1, \dots, c_n, c_{n+1}) : c \in C, \ c_1 + \dots + c_n + c_{n+1} = 0 \} . $$
:::

::: lean def:hgol-extended
:::

Chữ cái mới là $c_{n+1} = -(c_1 + \dots + c_n)$. Với $q = 2$, đó là bit chẵn lẻ của $c$.

::: definition def:hgol-punctured (Mã đục lỗ)
Cho $n \ge 2$ và $1 \le i \le n$. **Mã đục lỗ** của $C$ tại vị trí $i$ gồm các từ mã của $C$ sau khi xóa chữ cái ở vị trí $i$.
:::

::: lean def:hgol-punctured
:::

::: definition def:hgol-shortened (Mã rút ngắn)
Cho $n \ge 2$ và $1 \le i \le n$. **Mã rút ngắn** của $C$ tại vị trí $i$ gồm các từ mã $c \in C$ có $c_i = 0$, sau khi xóa chữ cái ở vị trí $i$.
:::

::: lean def:hgol-shortened
:::

Cả ba mã đều tuyến tính. Đục lỗ tại vị trí $n + 1$ đảo ngược phép mở rộng. @fig:hgol-modify cho thấy các phép biến đổi trên một ma trận sinh.

::: figure fig:hgol-modify {fig=d5-hgol-modify width=1}
Mã $[7, 4, 3]$ với một ma trận sinh ở dạng hệ thống, và ba phép biến đổi. Phép mở rộng thêm cột làm cho tổng mỗi hàng bằng 0. Phép đục lỗ tại vị trí 7 xóa một cột. Phép rút ngắn tại vị trí 1 xóa cột đầu tiên và hàng duy nhất có chữ số 1 ở đó. Các ô bị xóa có màu xám.
:::

::: proposition prop:hgol-modify (Tham số của các mã mới) {lean="none: phát biểu cho tham số của ba mã mới, với nhiều trường hợp cho số chiều và khoảng cách; chứng minh dài"}
Cho $C$ là một mã $[n, k, d]_q$ với $k \ge 1$, và cho $1 \le i \le n$.

1. Mã mở rộng là một mã $[n + 1, k, \widehat{d}\,]_q$ với $\widehat{d} = d$ hoặc $\widehat{d} = d + 1$.
2. Cho $d \ge 2$. Mã đục lỗ tại $i$ là một mã $[n - 1, k]_q$. Khoảng cách tối thiểu của nó là $d - 1$ nếu có một từ mã trọng số $d$ khác không tại vị trí $i$, và là $d$ nếu không có từ mã nào như vậy.
3. Cho $k \ge 2$, và giả sử có một từ mã khác không tại vị trí $i$. Mã rút ngắn tại $i$ là một mã $[n - 1, k - 1]_q$ có khoảng cách tối thiểu ít nhất là $d$.
:::

::: proof
Với phần 1, ánh xạ $c \mapsto (c, c_{n+1})$ tuyến tính và đơn ánh, nên số chiều là $k$. Chữ cái mới thêm 0 hoặc 1 vào trọng số của mỗi từ mã. Vậy $\widehat{d} \ge d$, và một từ trọng số $d$ cho $\widehat{d} \le d + 1$.

Với phần 2, phép xóa là một ánh xạ tuyến tính từ $C$ vào mã đục lỗ. Nếu $c$ được đưa về không thì $c$ bằng không bên ngoài $i$ và có trọng số không quá 1, nên $c = 0$ vì $d \ge 2$. Vậy số chiều là $k$. Mỗi trọng số giảm 1 khi $c_i \ne 0$ và không đổi khi $c_i = 0$. Vậy một từ khác không có trọng số ít nhất $d - 1$, với dấu bằng xảy ra đúng với các từ trọng số $d$ có $c_i \ne 0$. Nếu không có từ nào như vậy thì một từ trọng số $d$ không đổi trọng số, và mọi trọng số khác đều ít nhất là $(d + 1) - 1 = d$.

Với phần 3, ánh xạ $c \mapsto c_i$ là một ánh xạ tuyến tính từ $C$ lên $\mathbb{F}_q$, vì nó khác không. Vậy các từ mã có $c_i = 0$ tạo thành một không gian con $C_0$ có số chiều $k - 1 \ge 1$. Chữ cái bị xóa bằng 0, nên không trọng số nào thay đổi, và không từ khác không nào bị đưa về không. Các từ khác không của $C_0$ là các từ khác không của $C$, nên trọng số của chúng ít nhất là $d$.
:::

Các điều kiện trên là cần thiết. Nếu $C$ chứa từ $e_i$ thì phép đục lỗ tại $i$ đưa nó về không, và số chiều giảm. Nếu mọi từ mã đều bằng không tại $i$ thì phép rút ngắn tại $i$ không làm thay đổi số chiều $k$.

::: example ex:hgol-three-ways (Ba họ hàng của mã [7,4])
Mã $[7, 4, 3]$ có các trọng số $0, 3, 4, 7$ với số từ tương ứng là $1, 7, 7, 1$.

1. Mã mở rộng có các trọng số $0, 4, 8$ với số từ tương ứng là $1, 14, 1$, vì mỗi trọng số lẻ tăng thêm 1. Nó là một mã $[8, 4, 4]$.
2. Theo @fig:hgol-lines, mỗi vị trí nằm trong ba từ trọng số 3. Vậy đục lỗ tại một vị trí bất kỳ cho một mã $[6, 4, 2]$ có ba từ trọng số 2.
3. Bốn từ trọng số 3 còn lại bằng không tại vị trí đó. Vậy phép rút ngắn cho một mã $[6, 3, 3]$. Mã này có bốn từ trọng số 3 và ba từ trọng số 4.
:::

## Bit chẵn lẻ

::: proposition prop:hgol-extend-odd (Mở rộng một mã nhị phân)
Cho $C$ là một mã nhị phân $[n, k, d]$ với $k \ge 1$. Mọi trọng số của $\widehat{C}$ đều chẵn. Nếu $d$ lẻ thì $\widehat{d} = d + 1$. Nếu $d$ chẵn thì $\widehat{d} = d$.
:::

::: proof
Các chữ cái của một từ thuộc $\widehat{C}$ có tổng bằng 0 trong $\mathbb{F}_2$, nên số chữ số 1 là số chẵn. Vậy $\widehat{d}$ chẵn. Theo @prop:hgol-modify, nó bằng $d$ hoặc $d + 1$, và nó là số chẵn trong hai số đó.
:::

::: lean prop:hgol-extend-odd
:::

Một mã $[n, k, d]$ và một mã $[n + 1, k, d + 1]$ với $d$ lẻ sửa được cùng một số $(d - 1)/2$ lỗi. Mã dài hơn còn phát hiện được $(d + 1)/2$ lỗi trong mọi trường hợp. Trong mã Hamming mở rộng, một lỗi làm tính chẵn lẻ của từ thành lẻ, còn hai lỗi làm nó chẵn nhưng với hội chứng khác không. Vậy một bộ giải mã có thể sửa mọi lỗi đơn và báo mọi lỗi kép, điều mà mã hoàn hảo không làm được (@pit:hgol-two-errors).

::: example ex:hgol-memory (Một mã cho 64 bit dữ liệu)
Mã mở rộng của $\operatorname{Ham}(7, 2)$ là một mã $[128, 120, 4]$. Rút ngắn nó 56 lần. Mỗi bước giảm $n$ và $k$ đi 1, miễn là có một từ mã khác không tại vị trí được chọn. Một ma trận sinh dạng hệ thống có một vị trí như vậy ở mỗi bước. Vậy ta được một mã $[72, 64]$ với $d \ge 4$. Mã này bảo vệ một từ 64 bit bằng 8 bit kiểm tra, sửa được một lỗi và phát hiện được hai lỗi.
:::

::: pitfall pit:hgol-extend-q (Không có bit chẵn lẻ khi q > 2)
Với $q \ge 3$, tổng các chữ cái không cho biết gì về trọng số, và có thể xảy ra $\widehat{d} = d$ với $d$ lẻ. Tetracode của @ex:lcod-first có $d = 3$ và chứa từ $(1, 0, 1, 1)$. Các chữ cái của từ này có tổng bằng 0 trong $\mathbb{F}_3$, nên chữ cái mới là 0 và $\widehat{d} = 3 = d$. Một phép kiểm tra có một hệ số riêng cho mỗi vị trí có thể giúp được ở chỗ mà tổng thông thường không giúp được (@ex:hgol-ternary-extend).
:::

## Mã Hamming mở rộng là tự đối ngẫu

Các trọng số $0, 4, 8$ của mã $[8, 4, 4]$ chia hết cho 4. Theo @eq:lcod-weight-sum, $2 \operatorname{wt}(x \wedge y) = \operatorname{wt}(x) + \operatorname{wt}(y) - \operatorname{wt}(x + y)$ chia hết cho 4 với mọi từ mã $x$ và $y$. Vậy $\operatorname{wt}(x \wedge y)$ chẵn, và $x \cdot y = 0$. Mã này tự trực giao, và $k = 4 = 8/2$, nên nó tự đối ngẫu. Sai khác thứ tự các vị trí, nó là mã của @ex:lcod-extended.

Mã Golay theo đúng khuôn mẫu này. Nó là một mã tự đối ngẫu độ dài 24 có các trọng số chia hết cho 4. Nó không có từ nào trọng số 4, nên nó cho một mã hoàn hảo khi xóa đi một vị trí.

::: check chk:hgol-modify
1. Cho các tham số của mã mở rộng, mã đục lỗ và mã rút ngắn của mã lặp nhị phân độ dài 5.
2. Có một mã nhị phân $[15, 7, 5]$ (Chương 7). Mở rộng nó cho kết quả gì?
3. Cho $C$ là mã nhị phân $\{000, 001, 110, 111\}$. Đục lỗ nó tại vị trí 3 và tại vị trí 1. Bạn được những số chiều nào?
:::
