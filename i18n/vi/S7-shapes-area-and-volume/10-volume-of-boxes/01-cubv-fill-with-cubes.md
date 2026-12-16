---
title: "Lấp đầy bằng các khối lập phương"
source: content/S7-shapes-area-and-volume/10-volume-of-boxes/01-cubv-fill-with-cubes.md
source_hash: "1d165f27"
translator: agent
reviewed_by: ""
---


Mọi khối hình đều chiếm chỗ trong không gian. Một viên gạch chiếm nhiều chỗ hơn một con xúc xắc, và bên trong một căn phòng có nhiều chỗ hơn bên trong một cái hộp. Trong mục này, bạn đo khoảng không gian này bằng các khối lập phương.

## Thể tích và hình lập phương đơn vị

Lượng không gian mà một khối hình chiếm là **thể tích** của nó. Để đo một diện tích, bạn đếm các ô vuông. Để đo một thể tích, bạn đếm các khối lập phương. Hãy nhìn @fig:cubv-unit-cube. Một hình vuông cạnh 1 cm là đơn vị diện tích. Một khối lập phương cạnh 1 cm là một đơn vị thể tích. Sáu mặt của nó đều là hình vuông 1 cm nhân 1 cm.

::: figure fig:cubv-unit-cube {fig=s7-cubv-unit-cube width=0.55}
(a) Một hình vuông cạnh 1 cm: diện tích của nó là 1 xăng-ti-mét vuông. (b) Một khối lập phương cạnh 1 cm: thể tích của nó là 1 xăng-ti-mét khối.
:::

Một **hình lập phương đơn vị** là một khối lập phương có các cạnh dài 1 đơn vị. Đơn vị đó có thể là 1 cm, 1 m hay một độ dài bất kỳ mà bạn chọn. Mọi hình lập phương đơn vị cùng một loại đều giống hệt nhau, nên chúng ghép khít với nhau, không để hở chỗ nào. Một hàng các khối đó thì thẳng, và một lớp các khối đó thì phẳng. Thể tích của một khối hình là số hình lập phương đơn vị lấp đầy nó.

::: example ex:cubv-opening (Hộp của Ben và hộp của Lan)
Hãy đếm các khối lập phương ở @fig:cubv-opening. Trong hộp của Ben, một lớp có 4 hàng, mỗi hàng 3 khối, tức 12 khối. Có 2 lớp, nên hộp chứa $12 + 12 = 24$ khối. Trong hộp của Lan, một lớp có $3 \times 3 = 9$ khối, và có 3 lớp: $9 + 9 + 9 = 27$ khối. Hộp của Lan chứa nhiều hơn 3 khối. Thể tích của hộp Lan lớn hơn, dù hộp của Ben dài hơn.
:::

## Những khối lập phương mà bạn không nhìn thấy

Hình vẽ một khối hình chỉ cho thấy mặt trước, mặt trên và một mặt bên. Có thể có những khối lập phương nằm phía sau hoặc phía dưới những khối khác. Hãy nhìn các khối hình ở @fig:cubv-stacks.

::: figure fig:cubv-stacks {fig=s7-cubv-stacks width=0.95}
Bốn khối hình được ghép từ các hình lập phương đơn vị. A dài 2 khối, rộng 2 khối và cao 2 khối. B là một cái cầu thang. C là một lớp 3 nhân 2 khối với một hàng 2 khối ở trên, phía bên trái. D dài 3 khối, rộng 2 khối và cao 2 khối.
:::

Ở A, bạn nhìn thấy 7 khối lập phương. Nhưng lớp dưới có 4 khối và lớp trên có 4 khối, nên A có 8 khối. Một khối nằm ở phía sau, ở lớp dưới, bên trái. Nó có một khối ở phía trước, một khối ở trên và một khối ở bên phải, nên không mặt nào của nó lộ ra. Ở B, khối nào cũng lộ ra, và có $1 + 2 + 3 = 6$ khối.

::: example ex:cubv-count-layers (Đếm theo lớp)
Hãy đếm khối hình C ở @fig:cubv-stacks theo từng lớp. Lớp dưới dài 3 khối và rộng 2 khối: $3 \times 2 = 6$ khối. Lớp trên là hàng 2 khối ở đầu bên trái, một khối ở phía trước và một khối ở phía sau. Vậy C có $6 + 2 = 8$ khối. Một khối của lớp dưới nằm dưới khối phía sau của hàng trên, nên bạn không nhìn thấy nó. Cách đếm theo lớp tìm ra nó.
:::

Khối hình D có 2 lớp, và mỗi lớp có $3 \times 2 = 6$ khối. Vậy D có 12 khối, và 2 khối trong số đó bị khuất.

::: pitfall pit:cubv-only-in-view (Chỉ đếm những khối nhìn thấy được)
Ben đếm những khối lập phương bạn ấy nhìn thấy ở khối hình D và được 10. Như thế là sai: hai khối ở phía sau của lớp dưới bị che khuất. Một khối hình ghép từ các khối lập phương không có lỗ hổng bên trong, trừ khi hình vẽ cho bạn biết như vậy. Hãy đếm theo từng lớp, hoặc theo từng hàng, và đừng đếm từ hình vẽ các mặt.
:::

## Cùng những khối lập phương ấy trong một hình mới

Hãy tháo rời các khối lập phương của một khối hình và xây một khối hình mới bằng tất cả các khối đó. Hãy nhìn @fig:cubv-same-cubes. Lan xây một hàng, một bức tường và một cái cầu thang, mỗi thứ bằng cùng 6 khối lập phương ấy.

::: figure fig:cubv-same-cubes {fig=s7-cubv-same-cubes width=0.8}
Cùng 6 khối lập phương ấy tạo thành (a) một hàng, (b) một bức tường dài 3 khối và cao 2 khối và (c) một cái cầu thang.
:::

::: proposition prop:cubv-same (Hình mới, cùng thể tích)
Khi bạn di chuyển các hình lập phương đơn vị của một khối hình để tạo thành một khối hình mới, và bạn dùng tất cả chúng, thì khối hình mới có cùng thể tích.
:::

::: proof (Vì sao lại như vậy)
Thể tích là số hình lập phương đơn vị. Di chuyển các khối lập phương không tạo ra khối mới và cũng không bỏ đi khối nào, nên số đếm vẫn như cũ.
:::

Vậy hàng, bức tường và cái cầu thang đều có thể tích 6 khối lập phương. Trông chúng khác nhau. Hàng là dài nhất, và cái cầu thang là cao nhất. Thể tích không cho bạn biết hình dạng. Nó chỉ cho bạn biết có bao nhiêu không gian.

Với nước cũng vậy. Hãy rót 1 lít nước từ một cái chai cao sang một cái bát rộng. Nước thay đổi hình dạng, nhưng vẫn là 1 lít.

::: check chk:cubv-fill
1. Có bao nhiêu hình lập phương đơn vị trong một khối hình gồm 3 lớp, mỗi lớp có 5 khối?
2. Một khối hình là một khối lập phương ghép từ các hình lập phương đơn vị, dài 3 khối, rộng 3 khối và cao 3 khối. Có bao nhiêu hình lập phương đơn vị? Bao nhiêu khối bị khuất trong một hình vẽ như @fig:cubv-stacks?
3. Kim xây một bức tường bằng 8 khối lập phương. Rồi bạn ấy xây một cái tháp dài 1 khối, rộng 1 khối và cao 8 khối. Khối hình nào có thể tích lớn hơn?
:::
