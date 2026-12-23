---
title: "Những mã tốt có thể viết ra được"
source: content/D5-coding-theory/04-bounds/07-cbd-explicit.md
source_hash: "d3966c89"
translator: agent
reviewed_by: ""
---

Phần lớn các mã tuyến tính đều tốt, nhưng những họ mã mà ta viết ra được bằng một công thức ngắn thường không tốt. Mục này xem xét các họ đầu tiên, rồi những điều đã biết về các họ tốt hơn.

::: proposition prop:cbd-hamming-not-good (Các mã Hamming không tốt) {lean="none: rests on thm:hgol-hamming-perfect"}
Cho $q$ là một lũy thừa của số nguyên tố. Với $r \ge 2$, cho $H_r$ là một ma trận mà các cột là một vectơ khác không lấy từ mỗi đường thẳng qua 0 trong $\mathbb{F}_q^r$.

1. Các mã có ma trận kiểm tra $H_r$ là các mã Hamming $q$-phân. Chúng có $n = (q^r - 1)/(q - 1)$, $k = n - r$ và $d = 3$. Tốc độ của chúng dần tới 1 và khoảng cách tương đối dần tới 0.
2. Các mã có ma trận sinh $H_r$ có số chiều $r$ và $d = q^{r-1}$. Khoảng cách tương đối của chúng lớn hơn $\theta$ và tốc độ dần tới 0.

Không họ nào trong hai họ này tốt tiệm cận, và cũng không có họ con nào như vậy.
:::

::: proof
Có $q^r - 1$ vectơ khác không, và mỗi đường thẳng chứa $q - 1$ vectơ trong số đó, nên $n = (q^r - 1)/(q - 1)$. Các cột chứa một bội của mỗi vectơ đơn vị, nên $H_r$ có hạng $r$.

1. Hai cột nằm trên hai đường thẳng khác nhau, nên chúng độc lập. Với hai cột $u$ và $v$, một bội của $u + v$ là một cột thứ ba, và ba cột này phụ thuộc. Theo @thm:lcod-columns, $d = 3$. Vậy $\delta = 3/n \to 0$, và $R = 1 - r/n \to 1$ vì $n \ge q^{r-1}$.
2. Cho $m \in \mathbb{F}_q^r$ khác không. Từ mã $m H_r$ có chữ $m \cdot h$ tại vị trí của cột $h$ của $H_r$. Các vectơ $x$ với $m \cdot x = 0$ tạo thành một không gian con có $q^{r-1}$ phần tử. Vậy có $q^r - q^{r-1}$ vectơ với $m \cdot x \ne 0$, và chúng lấp đầy $(q^r - q^{r-1})/(q - 1) = q^{r-1}$ đường thẳng đã bỏ đi điểm 0. Vậy mọi từ mã khác không đều có trọng số $q^{r-1}$. Khi đó $\delta = q^{r-1}(q - 1)/(q^r - 1) > (q - 1)/q = \theta$, và $R = r/n \to 0$.

Trong một họ con có độ dài dần tới vô cùng, các giới hạn đó vẫn đúng. Vậy không có $\delta_0 > 0$ nào dùng được cho họ thứ nhất và không có $R_0 > 0$ nào dùng được cho họ thứ hai.
:::

Trường hợp nhị phân của họ thứ nhất là họ mã của A1, và họ thứ hai gồm các mã đơn hình của Chương 3. Lập luận cho họ thứ nhất là tổng quát. Nếu các khoảng cách tối thiểu trong một họ bị chặn thì $\delta \to 0$, và họ đó không tốt. Do đó một họ sửa được một số cố định các lỗi ở mọi độ dài không thể tốt.

## Các mã tốt tường minh

Theo @prop:cbd-random-good, ta có thể tìm kiếm các mã tốt, nhưng số mã tuyến tính tăng quá nhanh nên cách này không khả thi. Ta muốn một quy tắc cho mã độ dài $n$ trong thời gian đa thức theo $n$. Năm 1972, J. Justesen đưa ra một quy tắc như vậy. Từ các mã Reed-Solomon, ông dựng các mã nhị phân với mọi tốc độ $R$ thỏa $0 < R < 1$ mà khoảng cách tương đối luôn cách xa 0 [@justesen1972]. Mục 7.6 dựng các mã này và chứng minh rằng chúng tốt. Trong Phần IV, các mã giãn nở cho những mã tốt với một bộ giải mã chạy trong thời gian tuyến tính.

## Cận dưới có phải là sự thật?

Các cận trên và đường cong Gilbert-Varshamov để lại một khoảng trống với mọi $\delta$ thỏa $0 < \delta < 1/2$. Với các mã nhị phân, chưa biết họ nào vượt được đường cong $1 - h(\delta)$ trong giới hạn. Có một giả thuyết nổi tiếng rằng $\alpha_2(\delta) = 1 - h(\delta)$ [@jiang2004]. Ta không biết chứng minh nào và cũng không biết phản ví dụ nào.

Với các bảng chữ cái lớn hơn, câu trả lời khác. M. A. Tsfasman, S. G. Vlăduţ và T. Zink đã dựng các mã từ những đường cong đại số có nhiều điểm [@tsfasman1982]. Với $q \ge 49$ là một số chính phương, các mã này đạt tới đường thẳng
$$ R + \delta = 1 - \frac{1}{\sqrt{q} - 1} , $$ {#eq:cbd-tvz}
và với một số $\delta$, đường thẳng này nằm trên đường cong $1 - h_q(\delta)$. Với $q = 49$, điều này xảy ra khi $\delta$ nằm giữa khoảng $0.365$ và $0.625$, và tốc độ tăng thêm nhiều nhất vào khoảng $0.009$. Với $q = 256$, mức tăng lớn nhất vào khoảng $0.058$. Vậy với các $q$ này, cận tham lam không phải là sự thật. Chứng minh cần lý thuyết đường cong đại số, và tập sách này không trình bày lý thuyết đó.

## Những gì chương này chưa đề cập

Bảng các giá trị $A_2(n, d)$ có những cận trên tốt hơn các cận của ta. Các cận tốt nhất với $n$ nhỏ đến từ quy hoạch tuyến tính, mà Chương 10 chuẩn bị. Ta cũng chưa bàn về các mã cho một kênh cố định. Định lý Shannon (@thm:chan-shannon-bsc) hứa hẹn các tốc độ gần $1 - h(p)$ với lỗi ngẫu nhiên, còn một mã sửa được mọi kiểu gồm $pn$ lỗi cần $\delta > 2p$. Các cận của chương này cho thấy rằng khi $0 < p < 1/4$, một mã như vậy có tốc độ nhỏ hơn, vì đường cong Elias-Bassalygo tại $\delta = 2p$ nằm dưới $1 - h(p)$.

## Mã bằng cách xóa {#sec:cbd-link-d4 link=D4}

D4 chứng minh một cận cùng loại cho các mã nhị phân bằng phương pháp xóa (@thm:altr-codes). Nó lấy các từ ngẫu nhiên, và xóa một từ khỏi mỗi cặp quá gần nhau. Kết quả là $2^{n-1}/V_2(n, d - 1)$, bằng một nửa cận tham lam. Với các mã tuyến tính, ta không thể xóa từng từ riêng lẻ. Thay vào đó, @prop:cbd-random-linear đếm các từ khác không có trọng số nhỏ mà một mã ngẫu nhiên chứa, và một mã không chứa từ nào như vậy thì không cần sửa chữa.

::: check chk:cbd-explicit
1. Một họ mã nhị phân có $d = 101$ với mọi độ dài. Họ này có thể tốt tiệm cận không?
2. Tính vế phải của @eq:cbd-tvz với $q = 4$ và $q = 9$. Nó nói gì về các mã trên $\mathbb{F}_4$?
3. Họ tất cả các mã trọng số chẵn có tốt tiệm cận không?
:::
