---
title: "Đó là bao nhiêu phần trăm?"
source: content/S9-ratio-and-rate/06-percent/05-what-percent-is-it.md
source_hash: "9a1445c3"
translator: agent
reviewed_by: ""
---

Một đội đã chơi 24 trận và thắng 18 trận. Đội đã thắng bao nhiêu phần trăm số trận? Ở đây bạn biết phần và tổng thể, và bạn cần tìm phần trăm. Đây là dạng bài toán phần trăm thứ ba.

## Tìm phần trăm

@fig:pct-what cho thấy thanh phần trăm của 24 trận, với phần 18 được tô màu.

::: figure fig:pct-what {fig=s9-pct-what width=1}
18 là bao nhiêu phần trăm của 24? Thanh được chia thành các phần tư: mỗi phần tư là 6 trận và 25 %. Phần được tô màu, 18 trận, là 3 phần tư, nên phần trăm của nó là $3 \times 25 = 75$ %.
:::

18 trận trong 24 trận là phân số $\tfrac{18}{24} = \tfrac{3}{4}$ số trận. Dưới dạng phần trăm, $\tfrac{3}{4}$ là 75 %. Đội đã thắng 75 % số trận.

::: proposition prop:pct-what (Một đại lượng là bao nhiêu phần trăm của một đại lượng khác)
Một phần $a$ của một tổng thể $w$, với $w$ lớn hơn 0, là $\left(\tfrac{a}{w} \times 100\right)\%$ của tổng thể.
:::

::: proof
Phần là phân số $\tfrac{a}{w}$ của tổng thể. Theo @prop:pct-fraction, một phần bằng phân số $q$ của tổng thể là $(q \times 100)\,\%$ của tổng thể. Lấy $q = \tfrac{a}{w}$.
:::

Vậy để tìm phần trăm, hãy viết phân số $\tfrac{\text{phần}}{\text{tổng thể}}$ và nhân nó với 100.

::: example ex:pct-what-1 (Một khoản chi)
Mai có 250 và Mai chi 40 để mua một cuốn sách. Mai chi bao nhiêu phần trăm số tiền của mình?

$\tfrac{40}{250} \times 100 = 16$. Mai chi 16 % số tiền của mình. Bạn cũng có thể đưa tổng thể về 100: chia cả 40 và 250 cho 2.5 để được 16 và 100.
:::

::: example ex:pct-what-2 (Một phần trăm không phải là số tự nhiên)
Một người chạy hoàn thành 7 km của một cuộc đua 9 km. Cô ấy đã chạy được bao nhiêu phần trăm cuộc đua?

$\tfrac{7}{9} \times 100 = \tfrac{700}{9} = 77\tfrac{7}{9}$. Làm tròn đến một chữ số thập phân, cô ấy đã chạy được 77.8 % cuộc đua.
:::

## Đơn vị và thứ tự của các từ

Trước khi chia, hãy viết phần và tổng thể theo cùng một đơn vị, như trong @sec:order-and-units. Các từ của câu hỏi cho bạn biết tổng thể: trong câu “$A$ là bao nhiêu phần trăm của $B$?”, tổng thể là $B$ và phần là $A$.

::: example ex:pct-what-units (Hai đơn vị)
350 g là bao nhiêu phần trăm của 2 kg?

Viết 2 kg thành 2000 g. Khi đó $\tfrac{350}{2000} \times 100 = 17.5$. Vậy 350 g là 17.5 % của 2 kg.
:::

::: example ex:pct-what-more (Nhiều hơn tổng thể)
Một chiếc xe buýt chở 84 người vào một ngày khi xe có 60 chỗ ngồi. Số người là bao nhiêu phần trăm số chỗ ngồi?

Tổng thể là số chỗ ngồi, 60. $\tfrac{84}{60} \times 100 = 140$. Số người là 140 % số chỗ ngồi.
:::

::: pitfall pit:pct-wrong-order (Hãy chia cho tổng thể)
“20 là bao nhiêu phần trăm của 50?” Leo viết $\tfrac{50}{20} \times 100 = 250$ %. Điều này sai. Tổng thể là 50, số đứng sau chữ “của”, nên phân số là $\tfrac{20}{50}$, và đáp số là 40 %. Một phép kiểm tra độ lớn giúp ích: 20 nhỏ hơn 50, nên đáp số phải nhỏ hơn 100 %.
:::

## Ba bài toán, một quan hệ

Ba mục vừa qua đã giải ba bài toán với cùng ba đại lượng: phần $a$, tổng thể $w$ và phần trăm $p$. Chúng được nối với nhau bởi một quan hệ, $a = \tfrac{p}{100} \times w$. Mỗi bài toán biết hai đại lượng và hỏi đại lượng thứ ba.

| Bạn biết | Bạn cần tìm | Quy tắc | Mục |
| --- | --- | --- | --- |
| $p$ và $w$ | $a$ | $a = \tfrac{p}{100} \times w$ | @sec:percent-of-a-quantity |
| $a$ và $p$ | $w$ | $w = a \times \tfrac{100}{p}$ | @sec:whole-from-a-part |
| $a$ và $w$ | $p$ | $p = \tfrac{a}{w} \times 100$ | @sec:what-percent-is-it |

Bạn không cần học thuộc ba quy tắc. Hãy vẽ thanh phần trăm, đặt hai số bạn biết vào chỗ của chúng, và thanh sẽ cho thấy số thứ ba.

::: check chk:pct-what
1. 12 là bao nhiêu phần trăm của 80?
2. Một lớp có 32 học sinh, và 24 bạn có nuôi thú cưng. Bao nhiêu phần trăm của lớp có nuôi thú cưng?
3. 45 cm là bao nhiêu phần trăm của 1.5 m?
4. Một chiếc áo sơ mi năm ngoái có giá 40 và bây giờ có giá 46. Giá mới bằng bao nhiêu phần trăm giá cũ?
:::
