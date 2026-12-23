---
title: "Mã từ đa thức"
source: content/D5-coding-theory/07-reed-solomon-bch/01-rsb-opening.md
source_hash: "e5f3fd71"
translator: agent
reviewed_by: ""
---

Hai điểm xác định một đường thẳng, và $k$ điểm xác định một đa thức bậc nhỏ hơn $k$. Nếu ta gửi nhiều hơn $k$ điểm của đồ thị thì có độ dư, và đồ thị có thể chịu được một số lỗi.

::: example ex:rsb-f13 (Hai lỗi trên một đa thức bậc ba)
Đa thức trong @fig:rsb-opening là $f = x^3 + 3x^2 + 1$ trên $\mathbb{F}_{13}$. Các giá trị của nó tại $1, 2, \dots, 12$ là
$$ 5, \ 8, \ 3, \ 9, \ 6, \ 0, \ 10, \ 3, \ 11, \ 1, \ 5, \ 3 . $$
Bên nhận nhận được 2 thay cho 9 tại $x = 4$, và 6 thay cho 11 tại $x = 9$. Đa thức bậc ba $f$ khớp với 10 trong 12 giá trị nhận được. Một đa thức khác có bậc nhiều nhất là 3 khớp với $f$ tại nhiều nhất 3 điểm. Vậy nó khớp với nhiều nhất $3 + 2 = 5$ giá trị nhận được, và $f$ là ứng viên tốt duy nhất.
:::

## Giá trị tại các điểm được chọn

::: definition def:rsb-evaluation (Mã giá trị)
Cho $\alpha_1, \dots, \alpha_n$ là các phần tử phân biệt của $\mathbb{F}_q$, và cho $L$ là một không gian con của $\mathbb{F}_q[x]$. Khi đó **mã giá trị** của $L$ tại các điểm này là
$$ \{ (f(\alpha_1), f(\alpha_2), \dots, f(\alpha_n)) : f \in L \} \subseteq \mathbb{F}_q^n . $$
:::

::: lean def:rsb-evaluation
:::

Các điểm phân biệt, nên $n \le q$. Phần tử 0 cũng được phép làm một điểm. Ánh xạ $f \mapsto (f(\alpha_1), \dots, f(\alpha_n))$ là tuyến tính, nên một mã giá trị là một mã tuyến tính. Với không gian mọi đa thức bậc nhỏ hơn $n$, mã này là $\mathbb{F}_q^n$ nhờ phép nội suy: mỗi từ ứng với đúng một [[interpolating-polynomial|đa thức nội suy]] bậc nhỏ hơn $n$ (@prop:dual-lagrange). Vậy mọi mã tuyến tính độ dài $n \le q$ đều là một mã giá trị. Các mã tốt đến từ một cách chọn $L$ tốt.

Trong chương này, “bậc nhỏ hơn $k$” bao gồm cả đa thức 0.

::: algorithm alg:rsb-encode (Mã hóa bằng giá trị)
1. đầu vào: các điểm $\alpha_1, \dots, \alpha_n$, các hệ số nhân khác không $v_1, \dots, v_n$ và một thông điệp $m_0, \dots, m_{k-1}$
2. với $i = 1, \dots, n$:
3. đặt $y \leftarrow 0$, rồi $y \leftarrow y \alpha_i + m_j$ với $j = k - 1, \dots, 0$
4. $c_i \leftarrow v_i y$
5. trả về $c$
:::

::: lean alg:rsb-encode
:::

Các hệ số nhân xuất hiện trong Mục 7.2, còn ở đây chúng đều bằng 1. Bước 3 là quy tắc Horner. Hàm `Encode` trong `examples/D5/rs` dùng nhiều nhất $kn$ phép cộng và $(k + 1) n$ phép nhân trong $\mathbb{F}_q$.

::: check chk:rsb-opening
1. Một đa thức bậc nhiều nhất là 1 trên $\mathbb{F}_5$ có các giá trị $4, 2, 0$ tại $1, 2, 3$. Tìm giá trị của nó tại 4.
2. Trong @ex:rsb-f13, cùng lập luận đó cho phép bao nhiêu giá trị sai?
3. Mã giá trị của các đa thức hằng tại $n$ điểm là mã nào?
:::
