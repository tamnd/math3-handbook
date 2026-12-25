---
title: "Mã Reed-Solomon trong thực tế"
source: content/D5-coding-theory/07-reed-solomon-bch/07-rsb-practice.md
source_hash: "bcc36ee7"
translator: agent
reviewed_by: ""
---

Một vết xước không làm hỏng các chữ cái một cách ngẫu nhiên. Nó làm hỏng nhiều chữ cái kề nhau cùng lúc. Các mã của chương này xử lý được điều đó nếu ta gửi các chữ cái theo một thứ tự tốt.

## Phép xen kẽ

::: definition def:rsb-interleaved (Mã xen kẽ)
Cho $C$ là một mã $[n, k]_q$ và cho $I \ge 1$. Viết $I$ từ mã $c^{(0)}, \dots, c^{(I-1)}$ của $C$ thành các hàng của một ma trận cỡ $I \times n$, rồi đọc ma trận theo từng cột. Các từ độ dài $In$ thu được tạo thành **mã xen kẽ** của $C$ với độ sâu xen kẽ $I$.
:::

::: lean def:rsb-interleaved
:::

Vậy chữ cái thứ $j$ của từ mã thứ $i$ đi tới vị trí $jI + i$, với $0 \le i < I$ và $0 \le j < n$.

::: proposition prop:rsb-interleave (Cụm lỗi và phép xen kẽ) {lean="none: chứng minh cần ánh xạ xen kẽ trên các từ, với số chiều, khoảng cách và tác động lên các cụm lỗi vòng; chứng minh dài"}
Cho $C$ là một mã $[n, k, d]_q$ với $k \ge 1$, và cho $I \ge 1$. Mã xen kẽ với độ sâu $I$ là một mã $[In, Ik, d]_q$. Cho $1 \le b \le n$. Khi đó một cụm lỗi cyclic có độ dài nhiều nhất là $Ib$ (@def:cycc-burst) làm thay đổi nhiều nhất $b$ chữ cái trong mỗi từ mã của $I$ từ mã.
:::

::: proof
Ta chọn $I$ từ mã một cách tự do, và phép sắp xếp lại là tuyến tính và đơn ánh, nên số chiều là $Ik$. Một từ khác không có một hàng khác không, với trọng số ít nhất là $d$. Nếu một hàng có trọng số $d$ và các hàng khác bằng 0 thì trọng số là $d$.

Các chữ cái của hàng $i$ nằm ở các vị trí $p \equiv i \pmod I$. Một cụm lỗi cyclic có độ dài nhiều nhất là $Ib \le In$ nằm trong $Ib$ vị trí liên tiếp trên vòng tròn gồm $In$ vị trí. Trong số đó, mỗi lớp modulo $I$ xuất hiện đúng $b$ lần, vì $I$ chia hết $In$.
:::

Nếu một bộ giải mã cho $C$ sửa được $b$ lỗi thì $I$ bộ giải mã cùng nhau sửa được mọi cụm lỗi cyclic có độ dài nhiều nhất là $Ib$. Khoảng cách tối thiểu không thay đổi. Phép xen kẽ giúp chống lại các cụm lỗi (@fig:rsb-interleave), chứ không chống lại các lỗi ngẫu nhiên.

::: figure fig:rsb-interleave {fig=d5-rsb-interleave width=1}
Xen kẽ với độ sâu 8 cho các từ mã độ dài 15. Các chữ cái được gửi đi theo từng cột. Một cụm 8 chữ cái (tô đặc) chạm vào mỗi từ mã trong 8 từ mã đúng một lần.
:::

::: algorithm alg:rsb-interleave (Phép xen kẽ)
1. đầu vào: các từ mã $c^{(0)}, \dots, c^{(I-1)}$ độ dài $n$
2. với $j = 0, \dots, n - 1$ và $i = 0, \dots, I - 1$: $w_{jI + i} \leftarrow c^{(i)}_j$
3. trả về $w$
:::

::: lean alg:rsb-interleave
:::

## Đĩa, ô vuông in và tàu vũ trụ

Ví dụ thứ nhất là đĩa compact. Tiêu chuẩn ECMA-130 mô tả cách mã hóa của CD-ROM [@ecma130, Annex C]. Một khung 24 byte trở thành một từ mã của một mã Reed-Solomon $[28, 24]$ trên $\mathbb{F}_{256}$. Sau đó 28 byte được làm trễ $0, 4, 8, \dots, 108$ khung, nên chúng đi vào 28 khung khác nhau. Mỗi khung mới gồm 28 byte trở thành một từ mã của một mã $[32, 28]$. Cả hai mã đều là mã Reed-Solomon rút ngắn (@exr:rsb-shorten) với $d = 5$.

Các độ trễ này là một phép xen kẽ. Giả sử bộ giải mã của mã thứ hai bỏ cuộc trên 16 khung liên tiếp và đánh dấu các byte của chúng là bị xóa. Các byte của một từ thuộc mã thứ nhất cách nhau 4 khung, nên nhiều nhất 4 byte trong số đó nằm trong các khung này. Mã thứ nhất sửa được 4 lỗi xóa (@prop:chan-erasures).

Ví dụ thứ hai là một thứ được in ra. Dữ liệu của một mã QR được bảo vệ bằng các mã Reed-Solomon trên $\mathbb{F}_{256}$, với đa thức của trường là $x^8 + x^4 + x^3 + x^2 + 1$ của @ex:ffc-aes-qr. Đĩa compact dùng cùng đa thức này. Có bốn mức. Trang của nhà phát minh, DENSO WAVE, đưa ra một ví dụ: 100 chữ cái dữ liệu với 100 chữ cái kiểm tra cho phép 50 chữ cái sai [@denso2026]. Đây là quy tắc $\lfloor (n - k)/2 \rfloor$.

Ví dụ thứ ba đến từ không gian. Một tiêu chuẩn cho dữ liệu đo xa từ tàu vũ trụ dùng các mã $[255, 223]$ và $[255, 239]$ trên $\mathbb{F}_{256}$, xen kẽ với độ sâu 1, 2, 3, 4, 5 hoặc 8 [@ccsds2023]. Chúng có thể là mã ngoài của một mã nối tiếp. Mã trong ở đó là một mã chập, mã này làm việc trên một dòng bit và có bộ nhớ vài bit. Bộ giải mã của nó mắc lỗi theo cụm, và phép xen kẽ trải các lỗi đó ra trên nhiều từ mã. Tập sách này không bàn về mã chập.

## Những gì còn lại

Ta đã mã hóa được, và ta biết có thể sửa bao nhiêu lỗi. Ta chưa có một bộ giải mã nhanh. Việc tìm qua mọi $q^k$ từ mã là bất khả thi khi có $256^{223}$ từ. Thay vào đó, Chương 8 giải các phương trình tuyến tính, và Chương 13 đi xa hơn một nửa khoảng cách tối thiểu.

## Các mã dài hơn từ đường cong {#sec:rsb-link-t4 link=T4}

Độ dài của một mã Reed-Solomon nhiều nhất là $q$, vì một đường thẳng trên $\mathbb{F}_q$ chỉ có $q$ điểm. Một đường cong có thể có nhiều điểm hơn. Nếu ta lấy giá trị của các hàm trên một đường cong, ta được các mã hình học đại số. Khoảng cách của chúng đến từ một cận cho số không điểm của một hàm như vậy, như trong @thm:rsb-rs-mds. T4 đếm số điểm của các đường cong trên trường hữu hạn.

::: check chk:rsb-practice
1. Một mã độ dài 15 sửa được 3 lỗi. Mã xen kẽ với độ sâu 10 sửa được cụm lỗi có độ dài bao nhiêu, và độ dài của mã đó là bao nhiêu?
2. Trong @prop:rsb-interleave, ta được cận nào cho một cụm lỗi có độ dài $\ell$ không phải là bội của $I$?
3. Mã $[32, 28]$ của đĩa compact sửa được bao nhiêu byte sai và bao nhiêu byte bị xóa?
:::
