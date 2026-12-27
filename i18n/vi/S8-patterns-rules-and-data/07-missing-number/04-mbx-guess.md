---
title: Đoán, kiểm tra và điều chỉnh
source: content/S8-patterns-rules-and-data/07-missing-number/04-mbx-guess.md
source_hash: "8166b5cf"
translator: agent
reviewed_by: ""
---

Kim nghĩ một số. Bạn ấy nhân số đó với chính nó, rồi cộng thêm chính số đó. Bạn ấy được 90. Số của bạn ấy là số nào? Phương trình là $\square \times \square + \square = 90$. Ở đây ô trống có mặt ở ba chỗ, nên không có một bước duy nhất nào để làm ngược. Ben dùng một cách khác: đoán, kiểm tra và điều chỉnh. Bạn ấy đặt một số đoán vào ô trống và tính vế trái. Nếu kết quả quá nhỏ, bạn ấy thử một số lớn hơn. Nếu kết quả quá lớn, bạn ấy thử một số nhỏ hơn. @fig:mbx-guess cho thấy các lần đoán của bạn ấy.

::: figure fig:mbx-guess {fig=s8-mbx-guess width=1}
Đoán, kiểm tra và điều chỉnh với $\square \times \square + \square = 90$. (a) Bảng các số đoán và kết quả của chúng. (b) Bốn số đoán trên một tia số: 5, rồi 10, rồi 8, rồi 9. Mỗi lần kiểm tra cho thấy số đoán tiếp theo phải lớn hơn hay nhỏ hơn.
:::

Số đoán đầu tiên của bạn ấy là 5: $5 \times 5 + 5 = 30$, quá nhỏ. Số đoán thứ hai là 10: $10 \times 10 + 10 = 110$, quá lớn. Vậy số cần tìm nằm giữa 5 và 10. Bạn ấy thử 8: $64 + 8 = 72$, quá nhỏ. Bạn ấy thử 9: $81 + 9 = 90$. Đúng rồi, vậy số của Kim là 9.

Vì sao “quá nhỏ” lại đòi một số đoán lớn hơn? Một số lớn hơn trong ô trống làm cho mỗi phần của vế trái lớn hơn, nên kết quả tăng theo số đoán, như ở @prop:mbx-one-answer. Vậy mỗi lần kiểm tra cho bạn biết phải đi về hướng nào.

::: example ex:mbx-card (Một tấm thẻ gồm 40 ô vuông)
Một tấm thẻ có dạng hình chữ nhật. Chiều dài của nó hơn chiều rộng 3 cm, và nó được phủ kín bởi đúng 40 ô vuông cạnh 1 cm. Tấm thẻ rộng bao nhiêu? Hãy đoán chiều rộng, cộng 3 để được chiều dài, rồi nhân chúng với nhau, như trong @fig:mbx-card. Đoán 4: $4 \times 7 = 28$, quá nhỏ. Đoán 6: $6 \times 9 = 54$, quá lớn. Đoán 5: $5 \times 8 = 40$. Tấm thẻ rộng 5 cm và dài 8 cm.
:::

::: figure fig:mbx-card {fig=s8-mbx-card width=1}
Ba số đoán cho tấm thẻ. Mỗi hình chữ nhật có chiều dài hơn chiều rộng 3 cm. (a) Chiều rộng 4: 28 ô vuông. (b) Chiều rộng 6: 54 ô vuông. (c) Chiều rộng 5: 40 ô vuông, đúng rồi.
:::

::: pitfall pit:mbx-wild (Đoán không có kế hoạch)
Bạn của Ben thử 3, rồi 20, rồi 7, và không bao giờ nhìn vào các kết quả. Mỗi lần kiểm tra cho bạn biết phải đi về hướng nào. Hãy chọn số đoán tiếp theo nằm giữa số đoán quá nhỏ gần nhất và số đoán quá lớn gần nhất.
:::

::: check chk:mbx-guess
1. Tìm ô trống: $\square \times \square = 144$.
2. Dùng cách đoán, kiểm tra và điều chỉnh: $\square \times \square + \square = 56$.
3. Hai số tự nhiên liền nhau, chẳng hạn 6 và 7, có tích là 132. Đó là những số nào?
:::
