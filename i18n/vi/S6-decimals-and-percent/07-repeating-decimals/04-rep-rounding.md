---
title: "Làm tròn một số thập phân không kết thúc"
source: content/S6-decimals-and-percent/07-repeating-decimals/04-rep-rounding.md
source_hash: "c77bd042"
translator: agent
reviewed_by: ""
---

Kim muốn cắt 1 m ruy băng thành 3 đoạn bằng nhau. Mỗi đoạn dài $\frac{1}{3}$ m $= 0.\overline{3}$ m. Thước của bạn ấy có vạch mi-li-mét, nhưng không có vạch $0.333\ldots$ m. Bạn ấy làm thế nào?

## Làm tròn số thập phân

Khi ta đo hoặc chia đều những vật có thật, ta làm tròn số thập phân vô hạn tuần hoàn. Ở Chương 3, bạn đã học cách làm tròn. Để làm tròn đến hai chữ số sau dấu thập phân, hãy nhìn chữ số thứ ba sau dấu thập phân. Nếu nó là 5 hoặc lớn hơn, hãy làm tròn lên.

Kim làm tròn đến hai chữ số: $0.333\ldots$ m $\approx 0.33$ m, tức là 33 cm. Ba đoạn 33 cm dùng hết 99 cm, và còn thừa 1 cm ruy băng. Với một dải ruy băng, 1 cm là một lượng nhỏ, nên Kim hài lòng với 33 cm.

::: example ex:rep-round-two-thirds (Làm tròn hai phần ba)
Hãy làm tròn $\frac{2}{3} = 0.666\ldots$ đến hai chữ số sau dấu thập phân. Chữ số thứ ba là 6, là 5 hoặc lớn hơn, nên làm tròn lên: $\frac{2}{3} \approx 0.67$. Đến một chữ số, chữ số thứ hai là 6, nên $\frac{2}{3} \approx 0.7$.
:::

::: example ex:rep-share-ten (Chia đều 10 m)
Ba bạn nhỏ chia đều 10 m dây thừng. Mỗi bạn được $10 \div 3 = 3.333\ldots$ m $= 3.\overline{3}$ m. Làm tròn đến xăng-ti-mét, số này là 3.33 m. Ba đoạn 3.33 m dùng hết 9.99 m, và còn thừa 0.01 m.
:::

## Máy tính bỏ túi cho thấy gì

Máy tính bỏ túi cũng làm tròn. Màn hình của nó chỉ có chỗ cho một vài chữ số. Hãy nhìn @fig:rep-calculator.

::: figure fig:rep-calculator {fig=s6-rep-calculator width=1}
Hai màn hình máy tính bỏ túi có chỗ cho 8 chữ số. Với $1 \div 3$, màn hình hiện 0.3333333. Với $2 \div 3$, màn hình hiện 0.6666667.
:::

Với $1 \div 3$, máy tính cắt bỏ các chữ số sau chữ số 3 thứ bảy. Với $2 \div 3$, máy tính làm tròn chữ số cuối cùng lên 7. Cả hai màn hình đều không chính xác. Khi màn hình đầy chữ số, hãy nghĩ: đây có phải là một số thập phân vô hạn tuần hoàn không? Hãy dùng phép thử của chương này với phân số để chắc chắn.

::: pitfall pit:rep-round-then-multiply (Một số đã làm tròn không chính xác)
Ben làm tròn $\frac{1}{3}$ thành 0.33. Rồi bạn ấy nhân với 3 và được $0.33 \times 3 = 0.99$. Nhưng $\frac{1}{3} \times 3 = 1$. Số đã làm tròn 0.33 nhỏ hơn $\frac{1}{3}$ một chút, nên tích của nó nhỏ hơn 1 một chút. Khi tính toán, hãy giữ phân số $\frac{1}{3}$ càng lâu càng tốt, và chỉ làm tròn ở cuối.
:::

## Trò chơi: Kết thúc hay lặp lại?

Một trò chơi cho hai người chơi. Hãy làm 16 tấm thẻ. Trên mỗi tấm thẻ, viết một phân số có mẫu số từ 2 đến 50. @fig:rep-game-cards cho thấy tám tấm thẻ.

::: figure fig:rep-game-cards {fig=s6-rep-game-cards width=1}
Tám tấm thẻ phân số cho trò chơi. Số thập phân trên các tấm thẻ tô màu lặp lại. Số thập phân trên các tấm thẻ màu trắng kết thúc.
:::

1. Úp các tấm thẻ xuống thành một chồng.
2. Đến lượt mình, bạn lấy một tấm thẻ. Nói “kết thúc” hoặc “lặp lại”. Rồi nêu lí do bằng phép thử trên mẫu số. Nhớ rút gọn phân số trước.
3. Bạn cùng chơi kiểm tra bằng một phép chia theo cột hoặc bằng máy tính bỏ túi.
4. Bạn được 1 điểm khi nói đúng từ với lí do đúng. Nếu số thập phân kết thúc, bạn được thêm 1 điểm khi viết ra số thập phân đó.
5. Sau khi mỗi người chơi 8 lượt, người có nhiều điểm hơn thắng.

Để trò chơi khó hơn, người chơi nói “lặp lại” cũng phải viết số thập phân với gạch ngang trên.

::: check chk:rep-rounding
1. Hãy làm tròn $\frac{1}{6} = 0.1\overline{6}$ đến hai chữ số sau dấu thập phân.
2. Kim nói rằng $\frac{2}{3} \times 3 = 0.67 \times 3 = 2.01$. Lỗi của bạn ấy là gì? Kết quả chính xác là gì?
3. Kết thúc hay lặp lại? $\frac{7}{8}$, $\frac{4}{9}$, $\frac{9}{12}$.
:::
