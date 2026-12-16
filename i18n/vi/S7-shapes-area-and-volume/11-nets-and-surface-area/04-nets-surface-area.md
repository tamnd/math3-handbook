---
title: "Diện tích toàn phần"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/04-nets-surface-area.md
source_hash: "3960bc55"
translator: agent
reviewed_by: ""
---


Bạn cần bao nhiêu bìa để làm một cái hộp? Cần bao nhiêu giấy để bọc một món quà? Để trả lời, hãy cộng diện tích của tất cả các mặt. Hình khai triển giúp ích, vì nó cho thấy mỗi mặt đúng một lần.

## Cộng các mặt

**Diện tích toàn phần** của một khối hình là tổng diện tích của tất cả các mặt của nó. Nó là diện tích của hình khai triển của khối hình. Ta đo nó bằng đơn vị vuông, như $\text{cm}^2$ hay $\text{m}^2$, giống như mọi diện tích khác.

::: example ex:nets-cube-squares (Một khối lập phương có cạnh 3 cm)
Hãy nhìn @fig:nets-cube-grid. Mỗi mặt của khối lập phương là một hình vuông 3 cm nhân 3 cm, nên nó có diện tích $3 \times 3 = 9\ \text{cm}^2$. Bạn thấy 9 ô vuông nhỏ trên mỗi mặt mà bạn nhìn thấy. Khối lập phương có 6 mặt, nên diện tích toàn phần của nó là $6 \times 9 = 54\ \text{cm}^2$.
:::

::: figure fig:nets-cube-grid {fig=s7-nets-cube-grid width=0.4}
Một khối lập phương có cạnh 3 cm. Mỗi mặt được chia thành 9 ô vuông 1 cm nhân 1 cm.
:::

Các bước này đúng với mọi khối lập phương. Nếu cạnh là $a$, mỗi mặt có diện tích $a \times a$. Có 6 mặt, nên diện tích toàn phần của một khối lập phương là $6 \times a \times a$.

## Diện tích toàn phần của một hình hộp

Một hình hộp có ba cặp mặt, như ở @fig:nets-pairs. Cho hình hộp dài $l$, rộng $w$ và cao $h$. Mặt trên và mặt dưới mỗi mặt là $l$ nhân $w$. Mặt trước và mặt sau mỗi mặt là $l$ nhân $h$. Mặt trái và mặt phải mỗi mặt là $w$ nhân $h$.

::: figure fig:nets-pairs {fig=s7-nets-pairs width=1}
Cùng một hình hộp, vẽ ba lần, dài $l$, rộng $w$ và cao $h$. (a) Mặt trên và mặt dưới được tô màu. (b) Mặt trước và mặt sau được tô màu. (c) Mặt trái và mặt phải được tô màu.
:::

::: proposition prop:nets-box-surface (Diện tích toàn phần của một hình hộp)
Một hình hộp dài $l$, rộng $w$ và cao $h$ có diện tích toàn phần là
$$2 \times (l \times w + l \times h + w \times h).$$
Một khối lập phương có cạnh $a$ có diện tích toàn phần là $6 \times a \times a$.
:::

::: proof (Vì sao lại như vậy)
Sáu mặt của hình hộp là hình chữ nhật, và mỗi cặp có hai mặt giống nhau. Một mặt của mỗi cặp có diện tích $l \times w$, $l \times h$ hoặc $w \times h$ (Chương 6). Tổng của ba diện tích này là một nửa diện tích toàn phần, nên ta nhân nó với 2. Với một khối lập phương, cả ba độ dài đều là $a$, và $2 \times (a \times a + a \times a + a \times a) = 6 \times a \times a$.
:::

::: example ex:nets-box-surface (Hình hộp ở @fig:nets-box-net)
Hình hộp dài 6 cm, rộng 4 cm và cao 2 cm. Mặt trên là $6 \times 4 = 24\ \text{cm}^2$, mặt trước là $6 \times 2 = 12\ \text{cm}^2$ và mặt bên là $4 \times 2 = 8\ \text{cm}^2$. Cộng lại được $24 + 12 + 8 = 44\ \text{cm}^2$. Diện tích toàn phần là $2 \times 44 = 88\ \text{cm}^2$.
:::

::: pitfall pit:nets-units (Đơn vị vuông, không phải đơn vị khối)
Kim tìm diện tích toàn phần của hình hộp và viết $88\ \text{cm}^3$. Nhưng diện tích toàn phần là một diện tích. Nó đếm các ô vuông phủ kín mặt ngoài, nên đơn vị của nó là $\text{cm}^2$. Thể tích của hình hộp đếm các khối lập phương nhỏ lấp đầy nó (Chương 10), và đơn vị của nó là $\text{cm}^3$. Với hình hộp này, thể tích là $6 \times 4 \times 2 = 48\ \text{cm}^3$, một số khác với một đơn vị khác.
:::

## Hình lăng trụ và hình chóp

Với một hình lăng trụ hay một hình chóp, hãy tìm diện tích của từng mặt từ hình khai triển rồi cộng lại. Có những mặt là hình tam giác. Một hình tam giác có diện tích bằng đáy nhân chiều cao chia cho 2 (Chương 7).

::: example ex:nets-tent (Cái lều ở @fig:nets-prism-net)
Mỗi đầu là một hình tam giác có đáy 6 cm và chiều cao 4 cm, nên diện tích của nó là $6 \times 4 \div 2 = 12\ \text{cm}^2$. Hai đầu cho $24\ \text{cm}^2$. Ba hình chữ nhật tạo thành một hình chữ nhật dài 8 cm và rộng 16 cm, tức là $8 \times 16 = 128\ \text{cm}^2$. Diện tích toàn phần là $24 + 128 = 152\ \text{cm}^2$.
:::

::: example ex:nets-pyramid (Hình chóp ở @fig:nets-pyramid-net)
Mặt dưới là một hình vuông có diện tích $6 \times 6 = 36\ \text{cm}^2$. Mỗi hình tam giác có đáy 6 cm và chiều cao 5 cm, nên diện tích của nó là $6 \times 5 \div 2 = 15\ \text{cm}^2$. Bốn hình tam giác cho $4 \times 15 = 60\ \text{cm}^2$. Diện tích toàn phần là $36 + 60 = 96\ \text{cm}^2$.
:::

::: pitfall pit:nets-which-height (Hãy dùng chiều cao của hình tam giác)
Với các mặt của một hình chóp, hãy dùng chiều cao của từng hình tam giác, đo từ trung điểm cạnh dưới của nó, đi lên theo mặt của nó tới đỉnh. Đừng dùng chiều cao của hình chóp, đo từ tâm của mặt dưới thẳng lên tới đỉnh. Hình chóp ở @fig:nets-pyramid-net chỉ cao 4 cm, nhưng mỗi hình tam giác có chiều cao 5 cm.
:::

Với một cái lon, hãy cộng hai hình tròn và cái nhãn. Một cái lon có bán kính 4 cm và chiều cao 10 cm có hai hình tròn, mỗi hình $3.14 \times 4 \times 4 = 50.24\ \text{cm}^2$ (Chương 9). Nhãn của nó là $25.12 \times 10 = 251.2\ \text{cm}^2$. Diện tích toàn phần là $50.24 + 50.24 + 251.2 = 351.68\ \text{cm}^2$.

::: check chk:nets-surface
1. Tìm diện tích toàn phần của một khối lập phương có cạnh 5 cm.
2. Tìm diện tích toàn phần của một hình hộp dài 10 cm, rộng 5 cm và cao 4 cm.
3. Một hình chóp đáy vuông có mặt dưới là hình vuông cạnh 4 cm. Mỗi hình tam giác có chiều cao 3 cm. Tìm diện tích toàn phần của nó.
4. Một khối lập phương có diện tích toàn phần $150\ \text{cm}^2$. Mỗi cạnh của nó dài bao nhiêu?
:::
