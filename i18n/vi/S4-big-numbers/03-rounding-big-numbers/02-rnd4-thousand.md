---
title: Số tròn nghìn gần nhất
source: content/S4-big-numbers/03-rounding-big-numbers/02-rnd4-thousand.md
source_hash: "4a56c99e"
translator: agent
reviewed_by: ""
---

Tấm bảng của sân vận động ghi $24\,873$. Tờ báo viết $25\,000$. Tờ báo đã làm tròn đến số tròn nghìn gần nhất.

## Trên tia số

$24\,873$ nằm giữa hai số tròn nghìn: $24\,000$ và $25\,000$. @fig:s4-rnd4-thousand cho thấy đoạn này của tia số, với một vạch chia ở mỗi số tròn trăm.

::: figure fig:s4-rnd4-thousand {fig=s4-rnd4-thousand width=1}
Tia số từ $24\,000$ đến $25\,000$. Điểm giữa, $24\,500$, được vẽ nét đứt. $24\,873$ cách $24\,000$ là 873 và cách $25\,000$ là 127.
:::

$24\,873$ cách $24\,000$ là 873 và chỉ cách $25\,000$ là 127. Vậy $25\,000$ là số tròn nghìn gần hơn. Điểm giữa là $24\,500$, và $24\,873$ đã vượt qua nó. Vậy làm tròn đến số tròn nghìn gần nhất, $24\,873$ thành $25\,000$.

## Nhìn chữ số tiếp theo

Bạn không cần lần nào cũng vẽ tia số. Các chữ số cho bạn biết một số ở trước hay đã vượt qua điểm giữa. Để làm tròn đến số tròn nghìn gần nhất, hãy nhìn chữ số hàng trăm. Trong $24\,873$ đó là 8. Số này là $24\,000 + 873$, và 873 lớn hơn 500. Vậy số này đã vượt qua điểm giữa.

::: proposition prop:rnd4-next-digit (Nhìn chữ số tiếp theo)
Để làm tròn một số đến một hàng, hãy nhìn chữ số ở bên phải hàng đó. Nếu đó là 0, 1, 2, 3 hoặc 4, hãy làm tròn xuống: giữ nguyên chữ số ở hàng làm tròn. Nếu đó là 5, 6, 7, 8 hoặc 9, hãy làm tròn lên: cộng thêm một vào chữ số ở hàng làm tròn. Trong cả hai trường hợp, mọi chữ số ở bên phải hàng làm tròn đều trở thành 0.
:::

::: proof (Vì sao lại như vậy)
Lấy trường hợp số tròn nghìn gần nhất. Các chữ số ở bên phải hàng nghìn tạo thành phần của số vượt quá số tròn nghìn ở dưới. Trong $24\,873$ phần này là 873. Điểm giữa nằm ở chỗ vượt số tròn nghìn ở dưới 500. Nếu chữ số hàng trăm là 4 hoặc nhỏ hơn, phần này nhiều nhất là 499, nên số đó ở trước điểm giữa, và số tròn nghìn ở dưới gần hơn. Nếu chữ số hàng trăm là 5 hoặc lớn hơn, phần này là 500 hoặc nhiều hơn, nên số đó ở ngay điểm giữa hoặc đã vượt qua nó, và nó được làm tròn lên. Với mọi hàng khác, lập luận vẫn như vậy, chỉ cần thay hàng nghìn bằng hàng đó.
:::

@fig:s4-rnd4-steps cho thấy các bước với $24\,873$. *Tìm hàng*: chữ số hàng nghìn là 4. *Nhìn sang phải*: chữ số tiếp theo là 8, tức là 5 hoặc lớn hơn. *Làm tròn lên*: 4 thành 5, và các chữ số ở bên phải nó thành 0. Kết quả là $25\,000$.

::: figure fig:s4-rnd4-steps {fig=s4-rnd4-steps width=1}
Ba bước để làm tròn $24\,873$ đến số tròn nghìn gần nhất. Tìm chữ số hàng nghìn, 4. Nhìn chữ số ở bên phải nó, 8. Làm tròn lên: $25\,000$.
:::

::: example ex:rnd4-thousands (Làm tròn đến số tròn nghìn gần nhất)
Làm tròn 6499, 6500 và $38\,207$ đến số tròn nghìn gần nhất.

*Đáp án.* Trong 6499 chữ số hàng trăm là 4, nên làm tròn xuống: 6000. Trong 6500 chữ số hàng trăm là 5, nên làm tròn lên: 7000. Hai số này đứng liền nhau, nhưng 6500 là điểm giữa, và số ở giữa được làm tròn lên. Trong $38\,207$ chữ số hàng trăm là 2, nên làm tròn xuống: $38\,000$.
:::

::: pitfall pit:rnd4-keep-zeros (Giữ lại các chữ số 0)
Lan làm tròn $24\,873$ đến số tròn nghìn gần nhất và viết 25. Nhưng 25 là hai mươi lăm, không phải hai mươi lăm nghìn. Các chữ số ở bên phải hàng làm tròn trở thành 0, và chúng vẫn ở lại trong số: $25\,000$.
:::

::: check chk:rnd4-thousand
1. Làm tròn 3608, 3499 và $12\,750$ đến số tròn nghìn gần nhất.
2. Để làm tròn đến số tròn nghìn gần nhất, bạn nhìn chữ số nào?
3. Ben nói rằng làm tròn 8501 đến số tròn nghìn gần nhất thì được 8000. Bạn ấy nói đúng không?
:::
