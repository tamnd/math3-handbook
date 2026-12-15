---
title: Hai số có hai chữ số
source: content/S4-big-numbers/05-long-multiplication/02-lmul-area.md
source_hash: "911c19be"
translator: agent
reviewed_by: ""
---

Bây giờ cả hai số đều có hai chữ số. Kim vẽ một hình chữ nhật 24 nhân 15 ô vuông trên giấy kẻ ô vuông. Hình đó có bao nhiêu ô vuông? Đáp án là $24 \times 15$, nhưng 15 không có trong các bảng nhân. Vì vậy Kim cắt hình chữ nhật thành những phần dễ đếm.

## Cắt hình chữ nhật thành bốn phần

Kim cắt cạnh 24 ô vuông thành 20 và 4, và cạnh 15 ô vuông thành 10 và 5. Bạn ấy vẽ các đường cắt dọc theo các đường kẻ ô, như trong @fig:s4-lmul-rect. Bây giờ hình chữ nhật có bốn phần, và mỗi phần đều dễ.

::: figure fig:s4-lmul-rect {fig=s4-lmul-rect width=0.85}
Một hình chữ nhật 24 nhân 15 ô vuông, được cắt sau 20 ô theo chiều ngang và sau 10 ô theo chiều dọc. Bốn phần chứa 200, 40, 100 và 20 ô vuông.
:::

- Phần lớn là 20 nhân 10. Nó có $20 \times 10 = 200$ ô vuông.
- Phần bên phải là 4 nhân 10. Nó có $4 \times 10 = 40$ ô vuông.
- Phần ở dưới là 20 nhân 5. Nó có $20 \times 5 = 100$ ô vuông.
- Phần nhỏ là 4 nhân 5. Nó có $4 \times 5 = 20$ ô vuông.

Mỗi ô vuông của hình chữ nhật nằm trong một phần, và chỉ trong một phần. Vậy $24 \times 15 = 200 + 40 + 100 + 20 = 360$.

Mỗi số trong bốn số 200, 40, 100 và 20 là một **tích riêng**: tích của một phần của số thứ nhất và một phần của số thứ hai. Tích của cả hai số là tổng các tích riêng.

Để tính $20 \times 10$, hãy dùng Chương 4: 2 chục nhân 1 chục là 2 trăm. Tương tự, $40 \times 20 = 800$, vì $4 \times 2 = 8$ và chục nhân chục cho trăm.

## Một lưới không đúng tỉ lệ

Bạn không cần vẽ từng ô vuông. Một lưới bốn phần là đủ, và các phần của nó không cần có đúng kích thước. Với $46 \times 25$, hãy tách 46 thành 40 và 6, và tách 25 thành 20 và 5. Viết mỗi tích riêng vào phần của nó, như trong @fig:s4-lmul-four-parts.

::: figure fig:s4-lmul-four-parts {fig=s4-lmul-four-parts width=0.85}
Lưới cho $46 \times 25$. Lưới này không đúng tỉ lệ. Bốn tích riêng là 800, 120, 200 và 30, và tổng của chúng là 1150.
:::

Vậy $46 \times 25 = 800 + 120 + 200 + 30 = 1150$. Đây là số viên gạch trên sàn hội trường, và đáp án của Kim là đúng.

::: proposition prop:lmul-four-parts (Bốn tích riêng)
Muốn nhân hai số có hai chữ số, hãy tách mỗi số thành các chục và các đơn vị của nó. Nhân mỗi phần của số thứ nhất với mỗi phần của số thứ hai. Như vậy được bốn tích riêng. Tích là tổng của chúng.
:::

::: proof (Vì sao lại như vậy)
Hãy nghĩ về tích như một hình chữ nhật gồm các ô vuông, như trong @fig:s4-lmul-rect. Hai đường cắt đi dọc theo các đường kẻ ô, nên chúng tạo thành bốn hình chữ nhật nhỏ hơn. Số ô vuông trong mỗi hình chữ nhật nhỏ là một tích riêng. Mỗi ô vuông của hình chữ nhật lớn nằm trong một hình chữ nhật nhỏ, và chỉ trong một hình. Vậy tổng của bốn tích riêng là số tất cả các ô vuông.
:::

::: example ex:lmul-32x13 (Các hàng ghế)
Một hội trường có 13 hàng ghế, mỗi hàng 32 ghế. Có bao nhiêu ghế? Hãy tách 32 thành 30 và 2, và tách 13 thành 10 và 3. Các tích riêng là $30 \times 10 = 300$, $2 \times 10 = 20$, $30 \times 3 = 90$ và $2 \times 3 = 6$. Vậy $32 \times 13 = 300 + 20 + 90 + 6 = 416$ ghế.
:::

::: example ex:lmul-add-rows (Cộng từng hàng một)
Bạn có thể cộng các tích riêng theo thứ tự bất kỳ. Thường thì cộng hai phần của mỗi hàng của lưới trước sẽ có ích. Trong @fig:s4-lmul-four-parts, hàng trên chứa $800 + 120 = 920$, tức là $46 \times 20$. Hàng dưới chứa $200 + 30 = 230$, tức là $46 \times 5$. Rồi $920 + 230 = 1150$. Hãy nhớ hai hàng này. Mục tiếp theo viết chúng theo cột.
:::

::: pitfall pit:lmul-two-parts (Bốn phần, không phải hai)
Lan tính $24 \times 15$ như sau. “$20 \times 10 = 200$ và $4 \times 5 = 20$, nên đáp án là 220.” Bạn ấy đã nhân chục với chục và đơn vị với đơn vị. Nhưng hãy nhìn @fig:s4-lmul-rect: bạn ấy chỉ đếm phần lớn và phần nhỏ. Hai phần còn lại, 40 và 100, bị thiếu. Có chúng, đáp án là 360.
:::

::: check chk:lmul-area
1. Vẽ một lưới cho $23 \times 16$. Viết bốn tích riêng và tìm tích.
2. Tính $35 \times 12$ bằng một lưới.
3. Lan viết $31 \times 22 = 600 + 2 = 602$. Bạn ấy đã quên những tích riêng nào? Hãy tìm đáp án đúng.
:::
