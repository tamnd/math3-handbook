---
title: Hàng rào và mảnh đất
source: content/S7-shapes-area-and-volume/06-area-of-rectangles/05-arect-perimeter-and-area.md
source_hash: "018bbc64"
translator: agent
reviewed_by: ""
---

Gia đình Kim có 20 m hàng rào để làm một bãi thả thỏ. Bãi phải là một hình chữ nhật có các cạnh là số mét tròn. Kim hỏi: “Hình dạng có quan trọng không? Hàng rào lúc nào cũng là 20 m mà.” Trong mục này, bạn thấy rằng độ dài đường bao quanh một hình và diện tích của nó là hai thứ khác nhau.

## Cùng hàng rào, khác diện tích

Độ dài của đường đi hết một vòng quanh một hình là [[perimeter|chu vi]] của nó. Với hình chữ nhật, đó là chiều dài cộng chiều rộng cộng chiều dài cộng chiều rộng. Một hàng rào 20 m bao quanh được một hình chữ nhật khi chiều dài và chiều rộng cộng lại bằng 10 m. @fig:arect-same-perimeter cho thấy mọi hình chữ nhật mà Kim có thể làm.

::: figure fig:arect-same-perimeter {fig=s7-arect-same-perimeter width=0.95}
Năm hình chữ nhật, mỗi hình có chu vi 20 cm. Với bãi thả thỏ của Kim, hãy đọc mỗi xăng-ti-mét là 1 m. Dưới mỗi hình chữ nhật là diện tích của nó.
:::

Hàng rào của mỗi bãi đều như nhau, nhưng diện tích đi từ $9\ \text{m}^2$ tới $25\ \text{m}^2$. Bãi dài và hẹp, 9 m nhân 1 m, chỉ có diện tích $9\ \text{m}^2$. Bãi hình vuông, 5 m nhân 5 m, có diện tích $25\ \text{m}^2$, gần gấp ba. Vậy hình dạng rất quan trọng với lũ thỏ.

::: proposition prop:arect-square-wins (Hình vuông thắng)
Trong mọi hình chữ nhật có cùng chu vi, hình vuông có diện tích lớn nhất.
:::

::: proof (Vì sao quy tắc đúng)
Hãy lấy một hình chữ nhật không phải hình vuông, như hình 7 m nhân 3 m ở @fig:arect-square-wins (a). Hình vuông có cùng chu vi có cạnh nằm chính giữa hai cạnh kia, ở đây là 5 m. Hình chữ nhật dài hơn hình vuông này 2 m và hẹp hơn 2 m. Hãy cắt dải ở đầu, 2 m nhân 3 m. Xoay nó và đặt lên trên phần còn lại, như ở (b). Bây giờ các mảnh lấp đầy hình vuông 5 nhân 5, trừ một góc 2 nhân 2. Vậy hình chữ nhật có diện tích bằng diện tích hình vuông trừ một hình vuông nhỏ: $21 = 25 - 4$. Cùng cách cắt đó dùng được với mọi hình chữ nhật không phải hình vuông, nên diện tích của nó luôn nhỏ hơn diện tích hình vuông.
:::

::: figure fig:arect-square-wins {fig=s7-arect-square-wins width=0.75}
(a) Một hình chữ nhật 7 nhân 3 với một dải 2 nhân 3 ở đầu. (b) Dải được xoay và chuyển lên trên: các mảnh lấp đầy một hình vuông 5 nhân 5 trừ một góc 2 nhân 2.
:::

## Cùng diện tích, khác hàng rào

Bây giờ hãy quay lại các hình chữ nhật có diện tích $24\ \text{cm}^2$ ở @fig:arect-area-24. Chúng đều có cùng diện tích. Chu vi của chúng là:

- 24 nhân 1: $24 + 1 + 24 + 1 = 50$ cm;
- 12 nhân 2: $12 + 2 + 12 + 2 = 28$ cm;
- 8 nhân 3: $8 + 3 + 8 + 3 = 22$ cm;
- 6 nhân 4: $6 + 4 + 6 + 4 = 20$ cm.

Dải dài và hẹp cần hàng rào dài nhất, còn hình chữ nhật gần giống hình vuông nhất cần hàng rào ngắn nhất. Vậy hai hình có cùng diện tích có thể có chu vi khác nhau, và hai hình có cùng chu vi có thể có diện tích khác nhau. Diện tích và chu vi đo những thứ khác nhau: diện tích đếm các ô vuông bên trong, còn chu vi đo đường viền.

::: pitfall pit:arect-mix (Diện tích không phải là chu vi)
Ben nói: “Hình chữ nhật của mình có chu vi lớn hơn của Lan, nên nó cũng có diện tích lớn hơn.” Điều này không phải lúc nào cũng đúng. Ở @fig:arect-game, hình chữ nhật 6 nhân 1 của Lan có chu vi lớn hơn, 14, nhưng diện tích nhỏ hơn, 6. Cũng hãy cẩn thận với đơn vị: chu vi là một độ dài, tính bằng cm hay m, còn diện tích tính bằng đơn vị vuông, như $\text{cm}^2$ hay $\text{m}^2$.
:::

::: example ex:arect-same-numbers (Cùng con số, khác thứ đo)
Hãy nhìn hình C ở @fig:arect-practice. Diện tích của nó là $24\ \text{cm}^2$ và chu vi của nó là 24 cm. Hai con số bằng nhau, nhưng chúng không phải là cùng một thứ. Hãy vẽ hình với các cạnh tính bằng mi-li-mét: diện tích trở thành $2400\ \text{mm}^2$ và chu vi thành 240 mm.
:::

## Trò chơi: Diện tích hay hàng rào?

Một trò chơi cho hai người, với hai con xúc xắc, một đồng xu, giấy kẻ ô vuông và một cây bút chì cho mỗi người. Ở mỗi lượt, mỗi người gieo hai con xúc xắc và vẽ một hình chữ nhật có các cạnh này trên giấy kẻ ô vuông. Rồi một người tung đồng xu. Mặt ngửa: người có diện tích lớn hơn thắng lượt đó. Mặt sấp: người có chu vi lớn hơn thắng. Nếu hai số bằng nhau, không ai thắng lượt đó. Hãy chơi 10 lượt. @fig:arect-game cho thấy một lượt. Nếu đồng xu ra mặt ngửa, Ben thắng với diện tích 9. Nếu ra mặt sấp, Lan thắng với hàng rào 14.

::: figure fig:arect-game {fig=s7-arect-game width=0.75}
Một lượt chơi: Lan gieo được 6 và 1, còn Ben gieo được 3 và 3.
:::

Sau vài lượt, hãy cùng trao đổi. Những lần gieo nào tốt cho diện tích? Những lần nào tốt cho hàng rào? Một hình chữ nhật có thể thắng cả hai không?

::: check chk:arect-perimeter-area
1. Tìm diện tích và chu vi của một hình chữ nhật 8 m nhân 2 m, và của một hình vuông 4 m nhân 4 m. Bạn nhận thấy điều gì?
2. Một hình chữ nhật có chu vi 16 cm và các cạnh là số xăng-ti-mét tròn. Hình nào có diện tích lớn nhất?
3. Vẽ hai hình chữ nhật có diện tích $12\ \text{cm}^2$ và chu vi khác nhau.
:::
