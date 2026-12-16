---
title: "Những hạt gạo trên bàn cờ"
source: content/S18-exponentials-and-logarithms/01-doubling/01-dbl-chessboard.md
source_hash: "a977b6fe"
translator: agent
reviewed_by: ""
---

Đánh số các ô của bàn cờ từ 1 đến 64. Ô 1 chứa 1 hạt, ô 2 chứa 2 hạt, và mỗi ô chứa gấp đôi số hạt của ô liền trước.

## Số hạt trên một ô

Mỗi bước từ một ô sang ô kế tiếp nhân số hạt với 2. Từ ô 1 đến ô $n$ có $n - 1$ bước, nên ô $n$ chứa
$$ 1 \cdot \underbrace{2 \cdot 2 \cdots 2}_{n - 1 \text{ thừa số}} = 2^{n-1} \text{ hạt}. $$
Ô 1 cũng khớp với quy tắc này, vì $2^0 = 1$ ([[zero-exponent]]). Ô cuối cùng chứa $2^{63}$ hạt. Các lũy thừa của 2 tăng rất nhanh, và có một sự kiện giúp ta ước lượng chúng: $2^{10} = 1024$, rất gần với $10^3$.

::: example ex:dbl-last-square
Hãy ước lượng $2^{63}$, và khối lượng gạo trên ô cuối cùng. Một hạt gạo có khối lượng khoảng 25 mg.

Ta viết $2^{63} = 2^3 \cdot \left(2^{10}\right)^6 \approx 8 \cdot \left(10^3\right)^6 = 8 \times 10^{18}$. Giá trị đúng là $2^{63} = 9\,223\,372\,036\,854\,775\,808 \approx 9.2 \times 10^{18}$. Ước lượng hơi thấp, vì $1024$ lớn hơn $1000$ một chút.

Khối lượng vào khoảng $9.2 \times 10^{18} \cdot 25 \text{ mg} = 2.3 \times 10^{20} \text{ mg}$. Một tấn là $10^9$ mg, nên đây là $2.3 \times 10^{11}$ tấn. Cả thế giới trồng được ít hơn $10^9$ tấn gạo trong một năm. Ô cuối cùng cần sản lượng của hơn 200 năm.
:::

## Số hạt trên cả bàn cờ

Các ô đầu tiên chứa $1, 2, 4, 8, 16$ hạt. Hãy cộng dồn chúng trong một bảng:

| các ô | 1 | 1 đến 2 | 1 đến 3 | 1 đến 4 | 1 đến 5 |
|---|---|---|---|---|---|
| tổng số hạt | 1 | 3 | 7 | 15 | 31 |

Mỗi tổng nhỏ hơn một lũy thừa của 2 đúng 1 đơn vị: $3 = 4 - 1$, $7 = 8 - 1$, $15 = 16 - 1$. Có vẻ như tổng trên $n$ ô đầu tiên nhỏ hơn số hạt trên ô $n + 1$ đúng 1 đơn vị. Đây là chứng minh.

::: proposition prop:dbl-sum (Tổng nhân đôi)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1. $$
:::

::: proof
Gọi tổng là $S$. Nhân nó với 2. Mỗi số hạng dịch lên một vị trí:
$$ 2S = 2 + 4 + 8 + \dots + 2^{n-1} + 2^n. $$
Hai tổng $2S$ và $S$ có chung các số hạng $2, 4, \dots, 2^{n-1}$. Khi ta trừ $S$ khỏi $2S$, các số hạng này triệt tiêu. Chỉ còn lại $2^n$ của $2S$ và $1$ của $S$:
$$ S = 2S - S = 2^n - 1. $$
:::

@fig:dbl-sum cho thấy cùng sự kiện đó bằng các dải. Nó cũng cho một cách thứ hai để phát biểu kết quả: mỗi ô chứa nhiều hơn tất cả các ô trước nó gộp lại đúng một hạt.

::: figure fig:dbl-sum {fig=s18-dbl-sum width=0.85}
Tổng nhân đôi bằng các dải. Các dải dài 1, 2, 4 và 8 lấp đầy một dải dài 16, chỉ thiếu một đơn vị. Cũng vậy, $1 + 2 + \dots + 2^{n-1}$ kém $2^n$ đúng 1.
:::

Với bàn cờ, $n = 64$, và tổng số hạt là
$$ 2^{64} - 1 = 18\,446\,744\,073\,709\,551\,615 \approx 1.8 \times 10^{19} \text{ hạt}. $$
Đó là khoảng $4.6 \times 10^{11}$ tấn gạo, sản lượng của hơn 500 năm. Nhà vua không thể trả nổi.

## Gấp giấy

Nhân đôi không chỉ là một câu chuyện. Hãy gấp đôi một tờ giấy, lặp đi lặp lại. Mỗi lần gấp nhân đôi số lớp, nên sau $n$ lần gấp chồng giấy có $2^n$ lớp (@fig:dbl-fold).

::: figure fig:dbl-fold {fig=s18-dbl-fold width=0.9}
Một tờ giấy được gấp đôi lặp đi lặp lại, nhìn từ bên cạnh. Sau 0, 1, 2, 3 và 4 lần gấp, chồng giấy có 1, 2, 4, 8 và 16 lớp. Bề rộng giảm một nửa sau mỗi lần gấp, còn bề dày tăng gấp đôi.
:::

::: example ex:dbl-paper-moon
Một tờ giấy dày 0.1 mm. Chồng giấy dày bao nhiêu sau 42 lần gấp, nếu ta gấp được nhiều lần như vậy?

Chồng giấy có $2^{42}$ lớp, và $2^{42} = 4\,398\,046\,511\,104 \approx 4.4 \times 10^{12}$. Bề dày của nó là $4.4 \times 10^{12} \cdot 0.1 \text{ mm} = 4.4 \times 10^{11} \text{ mm}$. Một kilômét là $10^6$ mm, nên chồng giấy dày khoảng $440\,000$ km. Mặt Trăng cách Trái Đất khoảng $384\,000$ km. Chồng giấy sẽ vươn quá Mặt Trăng.
:::

Trong thực tế, không ai gấp một tờ giấy được quá khoảng mười hai lần, vì chồng giấy trở nên quá dày và quá ngắn. Các con số cho thấy lý do: sau 12 lần gấp chồng giấy có 4096 lớp.

::: check chk:dbl-chessboard
1. Ô 10 của bàn cờ có bao nhiêu hạt? Các ô từ 1 đến 10 gộp lại có bao nhiêu hạt?
2. Hãy dùng tổng nhân đôi để tính $1 + 2 + 4 + \dots + 1024$.
3. Hãy ước lượng $2^{30}$ bằng $2^{10} \approx 10^3$. Giá trị đúng lớn hơn hay nhỏ hơn ước lượng?
4. Lan để dành 1 đồng xu vào ngày 1, 2 đồng xu vào ngày 2, 4 đồng xu vào ngày 3, và cứ thế. Vào ngày nào tổng số xu của bạn ấy lần đầu vượt quá 1000?
:::
