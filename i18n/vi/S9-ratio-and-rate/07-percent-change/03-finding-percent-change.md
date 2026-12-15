---
title: "Tìm phần trăm thay đổi"
source: content/S9-ratio-and-rate/07-percent-change/03-finding-percent-change.md
source_hash: "b29c38c4"
translator: agent
reviewed_by: ""
---

Một cây hướng dương cao 40 cm vào thứ Hai. Một tuần sau nó cao 52 cm. Cây đã lớn thêm bao nhiêu phần trăm? Ở đây bạn biết giá trị cũ và giá trị mới, và bạn tìm phần trăm. @fig:pch-find cho thấy hai chiều cao.

::: figure fig:pch-find {fig=s9-pch-find width=1}
Một cây hướng dương lớn từ 40 cm lên 52 cm. Lượng thay đổi là $52 - 40 = 12$ cm. Phần trăm thay đổi so sánh lượng thay đổi, 12 cm, với chiều cao cũ, 40 cm.
:::

## Lượng thay đổi so với giá trị cũ

::: definition def:pch-change (Phần trăm thay đổi) {lean="none: the name of a number; the proposition of this section states how to find it"}
**Phần trăm thay đổi** từ một giá trị cũ đến một giá trị mới là lượng thay đổi, được viết dưới dạng phần trăm của giá trị cũ. Đó là một lần tăng khi giá trị mới lớn hơn, và một lần giảm khi giá trị mới nhỏ hơn.
:::

Lượng thay đổi là phần, và giá trị cũ là tổng thể. Vậy phần trăm thay đổi là phần trăm mà một đại lượng chiếm trong một đại lượng khác, như trong @prop:pct-what.

::: proposition prop:pch-change (Phần trăm thay đổi)
Một đại lượng thay đổi từ một giá trị cũ $x$ đến một giá trị mới $y$, và $x$ khác 0. Khi đó phần trăm thay đổi là $\tfrac{y - x}{x} \times 100$ %. Nó cũng là $\left(\tfrac{y}{x} - 1\right) \times 100$ %, với hệ số nhân $\tfrac{y}{x}$.
:::

::: proof
Lượng thay đổi $y - x$ là một phần của tổng thể $x$. Theo @prop:pct-what, nó là $\tfrac{y - x}{x} \times 100$ % của $x$. Và $\tfrac{y - x}{x} = \tfrac{y}{x} - \tfrac{x}{x} = \tfrac{y}{x} - 1$. Một kết quả âm là một lần giảm: lượng thay đổi $y - x$ âm khi $y$ nhỏ hơn $x$.
:::

Với cây hướng dương, lượng thay đổi là 12 cm, và $\tfrac{12}{40} = 0.3$. Vậy cây hướng dương đã lớn thêm 30 %. Bằng hệ số nhân: $\tfrac{52}{40} = 1.3$, và $1.3 - 1 = 0.3$, tức là 30 %.

::: example ex:pch-fall (Một giá tiền giảm xuống)
Một chiếc điện thoại năm ngoái có giá 250. Bây giờ nó có giá 200. Phần trăm thay đổi là bao nhiêu?

Lượng thay đổi là $200 - 250 = -50$. Và $\tfrac{-50}{250} = -0.2$, tức là $-20$ %. Giá tiền đã giảm 20 %. Bằng hệ số nhân: $\tfrac{200}{250} = 0.8$, và $0.8 - 1 = -0.2$.
:::

::: example ex:pch-class (Hai lớp học)
Lớp A tăng từ 20 lên 25 học sinh. Lớp B tăng từ 32 lên 38 học sinh. Lớp nào tăng theo phần trăm lớn hơn?

Lớp A: lượng thay đổi là 5, và $\tfrac{5}{20} = 0.25$, nên 25 %. Lớp B: lượng thay đổi là 6, và $\tfrac{6}{32} = 0.1875$, nên 18.75 %. Lớp B có thêm nhiều học sinh hơn, nhưng lớp A tăng theo phần trăm lớn hơn, vì sĩ số cũ của nó nhỏ hơn.
:::

Phần trăm thay đổi so sánh các sự thay đổi trong những đại lượng có độ lớn khác nhau. Thay đổi 5 học sinh là một thay đổi lớn với một lớp 20 học sinh, và là một thay đổi nhỏ với một trường 600 học sinh.

::: pitfall pit:pch-wrong-whole (Hãy chia cho giá trị cũ)
Một giá tiền đi từ 40 lên 50. Leo chia lượng thay đổi cho giá mới: $\tfrac{10}{50} = 0.2$, nên 20 %. Nhưng tổng thể của một sự thay đổi là giá trị cũ. Đáp số đúng là $\tfrac{10}{40} = 0.25$, nên 25 %. Hãy hỏi: “thay đổi từ đâu?” Giá trị đứng sau chữ “từ” là tổng thể.
:::

::: pitfall pit:pch-points (Phần trăm và điểm phần trăm)
Một ngân hàng năm ngoái trả 2 % một năm và năm nay trả 3 % một năm. Lãi suất đã tăng 1 điểm phần trăm, vì $3 - 2 = 1$. Nhưng phần trăm thay đổi của lãi suất là $\tfrac{1}{2} \times 100 = 50$ %. Một điểm phần trăm là hiệu của hai phần trăm. Một phần trăm thay đổi là một [[ratio|tỉ số]] với giá trị cũ.
:::

::: check chk:pch-change
1. Một cái cây lớn từ 25 cm lên 33 cm. Hãy tìm phần trăm thay đổi.
2. Một chiếc ô tô trước có giá 9000 và bây giờ có giá 7200. Hãy tìm phần trăm thay đổi.
3. Hãy tìm hệ số nhân và phần trăm thay đổi cho một sự thay đổi từ 80 lên 140.
:::
