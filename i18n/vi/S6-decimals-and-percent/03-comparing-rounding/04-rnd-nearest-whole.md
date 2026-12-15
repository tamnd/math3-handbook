---
title: "Làm tròn đến số tự nhiên gần nhất"
source: content/S6-decimals-and-percent/03-comparing-rounding/04-rnd-nearest-whole.md
source_hash: "56777b1f"
translator: agent
reviewed_by: ""
---

Cái cân cũ của Ben chỉ cho biết số ki-lô-gam tròn. Với quả bí ngô 2.3 kg của Lan, nó cho thấy 2 kg. Quả bí ngô nặng giữa 2 kg và 3 kg, và nó gần 2 kg hơn. Ở S2, Chương 7, bạn đã làm tròn số tự nhiên đến hàng chục gần nhất. Bây giờ ta làm tròn số thập phân đến số tự nhiên gần nhất.

## Số tự nhiên nào gần hơn?

Hãy nhìn @fig:rnd-nearest-whole. Trục số đi từ 3 đến 4 theo phần mười. Số 3.4 cách 3 là 4 phần mười và cách 4 là 6 phần mười. Nó gần 3 hơn, nên 3.4 được làm tròn thành 3. Số 3.7 cách 3 là 7 phần mười và cách 4 là 3 phần mười. Nó gần 4 hơn, nên 3.7 được làm tròn thành 4.

::: figure fig:rnd-nearest-whole {fig=s6-rnd-nearest-whole width=1}
Một trục số từ 3 đến 4 theo phần mười. Đường nét đứt đánh dấu 3.5, điểm chính giữa. Một mũi tên đi từ 3.4 lùi về 3, và một mũi tên đi từ 3.7 tới 4.
:::

Đường nét đứt đánh dấu điểm chính giữa, 3.5. Nó cách 3 là 5 phần mười và cách 4 là 5 phần mười. Hai số tự nhiên gần nó như nhau. Như ở S2, Chương 7, mọi người thống nhất một quy tắc: một số ở chính giữa được làm tròn lên. Vậy 3.5 được làm tròn thành 4.

Khi làm tròn, ta viết dấu $\approx$. Ta viết $3.4 \approx 3$, và đọc là “3.4 xấp xỉ bằng 3”, hoặc “3.4 khoảng 3”. Hai số **xấp xỉ bằng** nhau khi chúng ở gần nhau. Dấu $=$ nói rằng hai số là một. Dấu $\approx$ nói rằng chúng ở gần nhau, nhưng có thể không phải là một.

::: proposition prop:rnd-whole (Làm tròn đến số tự nhiên gần nhất)
Để làm tròn một số thập phân đến số tự nhiên gần nhất, hãy nhìn chữ số hàng phần mười của nó. Nếu chữ số hàng phần mười là 0, 1, 2, 3 hoặc 4, hãy làm tròn xuống: giữ nguyên phần nguyên. Nếu chữ số hàng phần mười là 5, 6, 7, 8 hoặc 9, hãy làm tròn lên: cộng 1 vào phần nguyên.
:::

::: proof (Vì sao lại như vậy)
Hãy lấy 3.4 và 3.48. Phần nguyên của mỗi số là 3, nên mỗi số nằm giữa 3 và 4. Chữ số hàng phần mười là 4, nên mỗi số nhỏ hơn 3.5: 3.48 là 348 phần trăm, và 3.5 là 350 phần trăm. Một số nhỏ hơn 3.5 thì gần 3 hơn gần 4. Bây giờ hãy lấy 3.7 và 3.52. Chữ số hàng phần mười là 5 trở lên, nên mỗi số bằng 3.5 hoặc lớn hơn. Một số lớn hơn 3.5 thì gần 4 hơn, và số 3.5 được làm tròn lên theo quy tắc. Vậy chỉ chữ số hàng phần mười quyết định, và các chữ số sau nó không quan trọng.
:::

::: example ex:rnd-whole-list (Làm tròn một vài số thập phân)
Hãy làm tròn đến số tự nhiên gần nhất. 6.8 có 8 phần mười, nên $6.8 \approx 7$. 12.49 có 4 phần mười, nên $12.49 \approx 12$. 0.5 có 5 phần mười, nên $0.5 \approx 1$. 9.6 có 6 phần mười, nên nó được làm tròn lên thành $9 + 1 = 10$. 4.05 có 0 phần mười, nên $4.05 \approx 4$.
:::

::: example ex:rnd-measure (Làm tròn một độ dài)
Kim đo cây bút chì của mình. Nó dài 14.7 cm. Bạn của Kim hỏi nó dài bao nhiêu. Kim nói “khoảng 15 cm”, vì 14.7 có 7 phần mười: $14.7 \approx 15$.
:::

::: pitfall pit:rnd-in-steps (Làm tròn trong một bước)
Kim làm tròn 2.47 đến số tự nhiên gần nhất. Trước hết bạn ấy làm tròn nó thành 2.5, rồi làm tròn 2.5 thành 3. Nhưng 2.47 nhỏ hơn 2.5, nên nó gần 2 hơn gần 3. Hãy nhìn chữ số hàng phần mười của chính số đó: nó là 4. Vậy $2.47 \approx 2$. Đừng làm tròn theo từng bước.
:::

::: check chk:rnd-whole
1. Hãy làm tròn đến số tự nhiên gần nhất: 5.6, 5.06, 19.5 và 0.38.
2. Những số nào có một chữ số thập phân được làm tròn thành 8?
3. Lan nói rằng $3.49 \approx 4$, vì chữ số 9 được làm tròn lên. Bạn ấy có đúng không? Hãy giải thích.
:::
