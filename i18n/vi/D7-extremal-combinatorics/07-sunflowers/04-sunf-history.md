---
title: "Cận nào, và khi nào?"
source: content/D7-extremal-combinatorics/07-sunflowers/04-sunf-history.md
source_hash: "acdb1e81"
translator: agent
reviewed_by: ""
---

## So sánh chính xác

Với $r$ cánh hoa và các tập có $w$ điểm, ta có hai cận:
$$ w! \, (r - 1)^w \quad \text{và} \quad \Big( 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) \Big)^w . $$
Ta so sánh các căn bậc $w$ của chúng
$$ a_r(w) = (r - 1) \, (w!)^{1/w} \quad \text{và} \quad b_r(w) = 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) . $$ {#eq:sunf-roots}
Căn thứ nhất tăng gần như $(r-1) \frac{w}{e}$ theo công thức Stirling. Căn thứ hai không đổi khi $w$ chạy từ $2^j$ đến $2^{j+1} - 1$, rồi nhảy thêm $32r$. Vậy cận thứ hai tốt hơn với mọi $w$ đủ lớn.

::: example ex:sunf-crossing (Từ $w$ nào trở đi)
Với $r = 3$, các giá trị, làm tròn đến hai chữ số thập phân, là:

| $w$ | 10 | 100 | 1000 | 1430 | 1431 | 2048 | 10000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $a_3(w)$ | 9.06 | 75.99 | 738.98 | 1055.49 | 1056.23 | 1510.32 | 7361.65 |
| $b_3(w)$ | 384 | 672 | 960 | 1056 | 1056 | 1152 | 1344 |

Cận mới tốt hơn lần đầu tiên tại $w = 1431$, và nó vẫn tốt hơn với mọi $w$ lớn hơn, như ta chứng minh dưới đây.

Với $r = 10$, lần đầu tiên là $w = 963$, với $a_{10}(963) = 3202.86$ và $b_{10} = 3200$. Nhưng tại $w = 1024$ vế phải nhảy lên 3520, và $a_{10}(1024) = 3404.93$ nhỏ hơn. Vậy với $w$ từ 1024 đến 1058, cận cũ lại tốt hơn. Từ $w = 1059$ trở đi, cận mới tốt hơn, với $a_{10}(1059) = 3520.86$. @fig:sunf-bounds cho thấy cả hai trường hợp.
:::

::: figure fig:sunf-bounds {fig=d7-sunf-bounds width=1}
Các căn @eq:sunf-roots sau khi lấy lôgarit cơ số 2. (a) Trường hợp $r = 3$. Đường cong là $a_3(w)$ và các bậc thang là $b_3(w)$. Chúng cắt nhau giữa $w = 1430$ và $w = 1431$. (b) Trường hợp $r = 10$, với $w$ từ 940 đến 1080. Đường cong nằm trên bậc thang từ $w = 963$ đến $w = 1023$, nằm dưới cho đến $w = 1058$, và nằm trên từ $w = 1059$ trở đi.
:::

Các vị trí trong ví dụ có được từ một chương trình so sánh chính xác hai số nguyên $w! (r-1)^w$ và $b_r(w)^w$ (@sec:sunf-computing). Chương trình kiểm tra mọi $w$ đến 4096. Với $w$ lớn hơn, ta cần một lập luận.

::: proposition prop:sunf-crossing (Cận mới vẫn tốt hơn về sau)
Với $r = 3$, cận mới nhỏ hơn cận của Erdős và Rado khi và chỉ khi $w \ge 1431$. Với $r = 10$, điều này đúng khi và chỉ khi $963 \le w \le 1023$ hoặc $w \ge 1059$.
:::

::: proof
Với $w \le 4096$, chương trình so sánh các số nguyên. Cho $w \ge 2^{12}$ và chọn $j \ge 12$ sao cho $2^j \le w < 2^{j+1}$. Từ $e^w = \sum_i \frac{w^i}{i!} > \frac{w^w}{w!}$, ta được $(w!)^{1/w} > \frac we \ge \frac{2^j}{e}$. Vậy
$$ \frac{a_r(w)}{b_r(w)} > \frac{r-1}{32 \, r \, e} \cdot \frac{2^j}{j + 1} . $$
Nếu $j$ tăng thêm 1, nhân tử $\frac{2^j}{j+1}$ được nhân với $\frac{2(j+1)}{j+2} > 1$. Vậy chỉ cần xét $j = 12$, khi đó $\frac{2^{12}}{13} > 315$. Với $r = 3$, vế phải lớn hơn $\frac{2 \cdot 315}{96 \cdot 2.72} > 2.4$. Với $r = 10$, nó lớn hơn $\frac{9 \cdot 315}{320 \cdot 2.72} > 3.2$.
:::

## Sáu mươi năm của các cận

Trước năm 2019, mọi cận đã biết có dạng $w^{(1 + o(1)) w}$ với $r$ cố định, giống như chính $w!$. Năm 2019, R. Alweiss, S. Lovett, K. Wu và J. Zhang chứng minh một cận mới với $w \ge 3$ [@alweiss2021]. Theo cận này, $(C r^3 \log w \log \log w)^w$ tập là đủ, với một hằng số $C$. Bốn tác giả này dùng bước chuyển từ một họ sang một họ liên kết trải. Các tác giả cũng chứng minh rằng một phần ngẫu nhiên chứa một thành viên của một họ trải với xác suất gần 1. Chứng minh @cor:kkc-fknp của Frankston, Kahn, Narayanan và Park phát triển từ công trình này [@frankston2021].

A. Rao đơn giản hóa lập luận bằng các ý tưởng từ lý thuyết mã và được $(C r \log(rw))^w$ [@rao2020]. T. Bell, S. Chueluecha và L. Warnke nhận thấy rằng một phần chỉ cần tốt với xác suất $\frac 12$, nếu số phần nhiều gấp đôi [@bellchueluecha2021]. Đây là mẹo dùng $2r$ phần trong chứng minh của ta. Nó cho $(C r \log w)^w$ với $w \ge 2$, và hằng số tường minh trong @thm:sunf-log-bound đến từ hằng số tường minh 16 trong D4.

::: pitfall pit:sunf-spread-limit (Các họ trải không thể bỏ được lôgarit)
Cận @eq:sunf-fknp sai nếu bỏ lôgarit, kể cả với một hằng số lớn hơn. Trong họ khối với $w$ khối, mỗi khối có $m$ điểm, tham số trải là $\frac 1m$. Một tập ngẫu nhiên có mật độ $p$ giao với cả $w$ khối với xác suất $(1 - (1-p)^m)^w$, và xác suất này nhỏ trừ khi $pm$ ít nhất vào khoảng $\log w$. Một chứng minh của giả thuyết cần một cách khác để tìm các thành viên rời nhau của một họ trải.
:::

Một bản thảo của OpenAI, đề ngày 24 tháng 11 năm 2026, tuyên bố một chứng minh của giả thuyết hoa hướng dương. Bản thảo có kèm một chứng minh hình thức bằng Lean cho phát biểu về các tập có kích thước đúng bằng $w$ [@openai2026b]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:sunf-history
1. Với $r = 3$, hãy tính $b_3(w)$ khi $w = 2047$ và khi $w = 2048$. Bản thân cận @eq:sunf-log-bound thay đổi bao nhiêu lần?
2. Vì sao $a_r(w)$ tăng theo $w$?
3. Trong một họ gồm $2^{700}$ tập, mỗi tập có 100 điểm, @thm:sunf-log-bound có cho một hoa hướng dương có ba cánh hoa không? Còn cận của Erdős và Rado thì sao?
:::
