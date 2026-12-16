---
title: "Hình hộp, từng lớp một"
source: content/S7-shapes-area-and-volume/10-volume-of-boxes/03-cubv-layers.md
source_hash: "b251f75b"
translator: agent
reviewed_by: ""
---


Đếm từng khối lập phương một thì chậm. Với một hình hộp, bạn có thể đếm nhanh hơn nhiều. Trong mục này, bạn tìm ra quy tắc cho thể tích của một hình hộp từ ba độ dài.

## Hình hộp chữ nhật

Một viên gạch, một hộp giày và một căn phòng có cùng một kiểu hình dạng. Một **hình hộp chữ nhật** là một khối hình có sáu mặt, và mỗi mặt là một [[rectangle|hình chữ nhật]]. Các mặt gặp nhau ở những góc vuông. Một khối lập phương là một hình hộp chữ nhật có mọi mặt đều là hình vuông. Trong cuốn sách này, ta cũng gọi một hình hộp chữ nhật là một hình hộp.

Một hình hộp chữ nhật có ba độ dài cho biết kích thước của nó: chiều dài, chiều rộng (từ trước ra sau) và chiều cao. Chiều rộng cũng được gọi là chiều sâu.

## Đếm theo lớp

Hãy nhìn @fig:cubv-layers. Một hình hộp dài 4 cm, rộng 3 cm và cao 2 cm. Hãy xếp đầy nó bằng các khối lập phương cạnh 1 cm. Lớp dưới cùng có 3 hàng, mỗi hàng 4 khối, nên nó có $4 \times 3 = 12$ khối. Số đó bằng số ô vuông 1 cm trên đáy của hình hộp, tức diện tích đáy tính bằng xăng-ti-mét vuông. Hình hộp cao 2 cm, nên nó chứa 2 lớp: $2 \times 12 = 24$ khối.

::: figure fig:cubv-layers {fig=s7-cubv-layers width=0.95}
(a) Một lớp của một hình hộp dài 4 cm và rộng 3 cm: 12 khối. (b) Lớp thứ hai đặt trên lớp thứ nhất, lớp thứ nhất màu xám: 24 khối. (c) Hình hộp dài 4 cm, rộng 3 cm và cao 2 cm.
:::

Điều này đúng với mọi hình hộp có các độ dài là số tự nhiên xăng-ti-mét. Chiều dài cho số khối trong một hàng, chiều rộng cho số hàng trong một lớp, và chiều cao cho số lớp.

::: proposition prop:cubv-box (Thể tích của một hình hộp)
Một hình hộp có chiều dài $l$, chiều rộng $w$ và chiều cao $h$, tất cả cùng một đơn vị, có thể tích
$$V = l \times w \times h.$$
Mặt đáy của hình hộp có diện tích $l \times w$, nên thể tích cũng bằng diện tích đáy nhân với chiều cao.
:::

::: proof (Vì sao lại như vậy)
Xét các độ dài là số tự nhiên xăng-ti-mét. Một hàng dọc theo chiều dài chứa $l$ khối lập phương cạnh 1 cm. Một lớp chứa $w$ hàng như vậy, nên nó chứa $l \times w$ khối. Hình hộp chứa $h$ lớp như vậy, nên nó chứa $l \times w \times h$ khối, và mỗi khối là $1\ \text{cm}^3$. Với các độ dài là số thập phân, hãy cắt các khối lập phương thành những khối nhỏ hơn, chẳng hạn các khối cạnh 1 mm, và đếm theo cùng cách đó. Quy tắc vẫn như cũ.
:::

Đơn vị của đáp số là khối của đơn vị độ dài. Độ dài tính bằng xăng-ti-mét cho xăng-ti-mét khối, và độ dài tính bằng mét cho mét khối.

::: example ex:cubv-60 (Một hình hộp 5 cm nhân 4 cm nhân 3 cm)
Hãy nhìn @fig:cubv-base-height. Đáy của hình hộp là 5 cm nhân 4 cm, nên nó có diện tích $5 \times 4 = 20\ \text{cm}^2$, và một lớp chứa 20 khối. Hình hộp cao 3 cm, nên thể tích của nó là $20 \times 3 = 60\ \text{cm}^3$. Bằng một quy tắc: $V = 5 \times 4 \times 3 = 60\ \text{cm}^3$.
:::

::: figure fig:cubv-base-height {fig=s7-cubv-base-height width=0.8}
(a) Đáy của một hình hộp, 5 cm nhân 4 cm: 20 ô vuông, nên một lớp là 20 khối. (b) Hình hộp cao 3 cm, nên nó chứa 3 lớp.
:::

Một khối lập phương có cả ba độ dài bằng nhau. Một khối lập phương cạnh $s$ có thể tích $V = s \times s \times s$. Một khối lập phương cạnh 5 cm có thể tích $5 \times 5 \times 5 = 125\ \text{cm}^3$.

Bạn có thể nhân ba độ dài theo thứ tự bất kỳ, nên hãy chọn một thứ tự dễ. Với một hình hộp 25 cm nhân 7 cm nhân 4 cm, trước hết hãy tìm $25 \times 4 = 100$, rồi $100 \times 7 = 700\ \text{cm}^3$.

Căn phòng ở @fig:cubv-room có thể tích $4 \times 3 \times 2.5 = 30\ \text{m}^3$. Đây là đáp số của phép đếm ở @sec:cubv-cubic-units, chỉ bằng một phép nhân.

::: pitfall pit:cubv-mixed-units (Các độ dài có đơn vị khác nhau)
Một hình hộp dài 2 m, rộng 50 cm và cao 30 cm. Ben viết $2 \times 50 \times 30 = 3000$. Phép tính này trộn lẫn mét và xăng-ti-mét. Trước hết hãy viết mọi độ dài theo cùng một đơn vị. Tính bằng xăng-ti-mét: $200 \times 50 \times 30 = 300\,000\ \text{cm}^3$. Tính bằng mét: $2 \times 0.5 \times 0.3 = 0.3\ \text{m}^3$. Cả hai đáp số là cùng một thể tích, vì $0.3 \times 1\,000\,000 = 300\,000$.
:::

::: pitfall pit:cubv-add (Cộng các độ dài)
Kim cộng ba độ dài của hình hộp ở @fig:cubv-base-height: $5 + 4 + 3 = 12$. Đây không phải là thể tích. Tổng các độ dài là một độ dài, còn thể tích thì đếm các khối lập phương. Hình hộp chứa 3 lớp, mỗi lớp 20 khối, tức 60 khối.
:::

## Một độ dài còn thiếu

Nếu bạn biết thể tích của một hình hộp và hai độ dài của nó, bạn có thể tìm độ dài thứ ba. Hãy nhìn @fig:cubv-missing (a). Một hình hộp dài 6 cm và rộng 5 cm, và thể tích của nó là $120\ \text{cm}^3$. Một lớp chứa $6 \times 5 = 30$ khối. Bao nhiêu lớp thì được 120 khối? $120 \div 30 = 4$. Vậy hình hộp cao 4 cm.

::: figure fig:cubv-missing {fig=s7-cubv-missing width=0.8}
(a) Một hình hộp dài 6 cm và rộng 5 cm, có thể tích 120 cm³. Chiều cao của nó là bao nhiêu? (b) Một khối lập phương có thể tích 64 cm³. Cạnh của nó dài bao nhiêu?
:::

::: proposition prop:cubv-missing (Một độ dài còn thiếu)
Nếu một hình hộp có thể tích $V$, chiều dài $l$ và chiều rộng $w$ thì chiều cao của nó là
$$h = V \div (l \times w).$$
Nói bằng lời: chiều cao bằng thể tích chia cho diện tích đáy.
:::

::: proof (Vì sao lại như vậy)
Theo @prop:cubv-box, $V = (l \times w) \times h$. Phép chia làm ngược lại phép nhân, nên $V \div (l \times w) = h$.
:::

Với một khối lập phương, bạn cần số mà khi nhân với chính nó ba lần thì được thể tích. Ở @fig:cubv-missing (b), khối lập phương có thể tích $64\ \text{cm}^3$. Hãy thử lần lượt các cạnh: $3 \times 3 \times 3 = 27$ là quá nhỏ, và $4 \times 4 \times 4 = 64$. Vậy cạnh dài 4 cm.

::: check chk:cubv-layers
1. Tìm thể tích của một hình hộp dài 8 cm, rộng 6 cm và cao 5 cm.
2. Tìm thể tích của một khối lập phương cạnh 10 cm.
3. Một hình hộp dài 1.5 m, rộng 1 m và cao 0.8 m. Tìm thể tích của nó tính bằng mét khối.
4. Một hình hộp có thể tích $96\ \text{cm}^3$. Đáy của nó là 4 cm nhân 6 cm. Nó cao bao nhiêu?
:::
