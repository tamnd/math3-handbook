---
title: Chương trình như những con số
source: content/F5-computability/06-halting-problem/01-halt-indices.md
source_hash: "d3eb22cd"
translator: agent
reviewed_by: ""
---

Chương 1 đã gán cho mọi chương trình thanh ghi một số, và cho mọi số một chương trình: $\#\mathrm{halt} = 0$, $\#\mathrm{inc}(r) = 2r + 1$, $\#\mathrm{dec}(r, k) = 2\pi(r, k) + 2$, và chương trình $I_1, \dots, I_n$ nhận số $\operatorname{code}(\# I_1, \dots, \# I_n)$ (@prop:rgm-numbering). Mục này đặt tên cho những phần của phép đánh số đó mà phần còn lại của tập sách dùng tới.

::: definition def:halt-index (Chỉ số, miền xác định)
Cho $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ tính được. Một số $e$ với $\varphi^{(k)}_e = f$ là một **chỉ số** của $f$. Miền xác định của $\varphi_e$ là
$$ W_e = \{ x \in \mathbb{N} : \varphi_e(x) \downarrow \}, $$
tập các đầu vào mà $P_e$ dừng trên đó.
:::

::: lean def:halt-index
:::

@fig:halt-numbering liệt kê hai mươi chương trình đầu tiên. Phần lớn chúng dừng ngay. $P_2$ là $\mathrm{inc}(0)$ và tính hằng số $1$, nên $W_2 = \mathbb{N}$. Xa hơn, $P_{22} = \mathrm{dec}(0, 1)$ lặp mãi trên mọi đầu vào, nên $W_{22} = \emptyset$. $P_{56} = \mathrm{dec}(1, 1)$ lặp mãi đúng khi $x = 0$, nên $W_{56} = \{ x : x \ge 1 \}$, và $P_{3566} = \mathrm{dec}(1, 0), \mathrm{dec}(0, 2)$ chỉ dừng trên $0$, nên $W_{3566} = \{ 0 \}$. Các số tăng nhanh theo độ dài của chương trình: chương trình Add của Chương 1 có bảy lệnh và một số có $99$ chữ số.

::: figure fig:halt-numbering {fig=f5-halt-numbering width=1.0}
Các chương trình $P_0, \dots, P_{19}$ theo thứ tự số của chúng, cùng với hàm một đối số mà mỗi chương trình tính. Một chương trình dừng khi nó tới $\mathrm{halt}$ hoặc tới một số thứ tự lệnh không có trong chương trình, nên $\mathrm{dec}(0, 0)$ dừng ngay với $R_0 = 0$.
:::

Hai sự kiện về phép đánh số gánh cả chương. Các ánh xạ $e \mapsto P_e$ và $P \mapsto$ số của nó được tính bằng thuật toán, đó là các hàm `ProgramOf` và `ProgramCode` của Chương 1. Và mọi hàm tính được xuất hiện vô hạn lần trong danh sách.

::: proposition prop:halt-padding (Bổ đề độn)
Có một hàm đệ quy nguyên thủy $\operatorname{pad}$ với $\varphi^{(k)}_{\operatorname{pad}(e)} = \varphi^{(k)}_e$ và $\operatorname{pad}(e) > e$ với mọi $e$ và $k$. Vậy mọi hàm tính được có vô hạn chỉ số: $e < \operatorname{pad}(e) < \operatorname{pad}(\operatorname{pad}(e)) < \cdots$.
:::

::: proof
Gọi $\operatorname{pad}(e)$ là số của $P_e$ theo sau bởi một lệnh $\mathrm{halt}$. Nếu $P_e$ có $n$ lệnh thì chương trình mới có $\mathrm{halt}$ làm lệnh thứ $n + 1$. Một lần chạy của $P_e$ dừng tại một lệnh $\mathrm{halt}$ hoặc tại một số thứ tự lệnh nằm ngoài $1, \dots, n$, và chương trình mới cũng dừng tại mỗi chỗ đó, vì lệnh thứ $n + 1$ là $\mathrm{halt}$. Vậy các lần chạy trùng nhau từng bước một.

Trên các mã, $\operatorname{pad}$ thay số $0$ trong cùng của $e = 1 + \pi(a_1, 1 + \pi(a_2, \dots 1 + \pi(a_n, 0)))$ bằng $\operatorname{code}(0) = 1$. Vì $\pi(m, n)$ tăng theo $n$, mỗi tầng lồng nhau đều tăng, và $\operatorname{pad}(e) > e$. Hàm này đệ quy nguyên thủy theo @prop:prec-coding: nó giải mã $e$, nối thêm $0$ và mã hóa lại, với các vòng lặp bị chặn bởi độ dài của $e$.
:::

::: lean prop:halt-padding
:::

Chương 1 đã yêu cầu vô hạn chỉ số trong @exr:rgm-padding; **bổ đề độn** nói thêm rằng một hàm đệ quy nguyên thủy tạo ra chúng, và hàm đó tăng. Chương 8 dùng dạng này trong định lý đệ quy.

::: check chk:halt-indices
1. Những chương trình nào của @fig:halt-numbering tính hằng số $0$, và những chương trình nào tính hằng số $1$?
2. $W_{11}$ là gì? Hãy tính $\operatorname{pad}(2)$.
3. Vì sao thêm $\mathrm{halt}$ vào đầu một chương trình không cho một phép độn?
:::
