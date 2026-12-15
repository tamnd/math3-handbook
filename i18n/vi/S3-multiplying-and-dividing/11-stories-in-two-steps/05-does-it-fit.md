---
title: Đáp số có hợp lý không?
source: content/S3-multiplying-and-dividing/11-stories-in-two-steps/05-does-it-fit.md
source_hash: "533cb6f3"
translator: agent
reviewed_by: ""
---

Ở @sec:find-the-hidden-number, mẹ của Lan đã mua 3 hộp, mỗi hộp 6 quả trứng, và dùng 7 quả, nên còn lại 11 quả trứng. 11 có đúng không? Hãy tính ngược lại từ đáp số. Làm ngược bước cuối cùng trước: mẹ đã dùng 7 quả trứng, nên hãy đặt chúng trở lại, $11 + 7 = 18$. Rồi làm ngược bước thứ nhất: 18 quả trứng trong 3 hộp thì mỗi hộp có $18 \div 3 = 6$ quả. Bạn quay về đúng 6 quả trứng của câu chuyện, như trong @fig:tws-check. Đáp số là hợp lý.

::: figure fig:tws-check {fig=s3-tws-check width=1}
Tính ngược lại để kiểm tra. Hàng trên đi xuôi: 6 quả trứng, nhân 3 được 18, bớt 7 được 11. Hàng dưới đi ngược với các phép tính ngược: 11, cộng 7 được 18, chia cho 3 được 6.
:::

::: proposition prop:tws-back (Tính ngược lại để kiểm tra)
Để kiểm tra đáp số của một câu chuyện, hãy bắt đầu từ đáp số của bạn và làm ngược lại các bước, bước cuối cùng trước tiên. Với mỗi bước, hãy dùng phép tính ngược: trừ thay cho cộng, cộng thay cho trừ, chia thay cho nhân, nhân thay cho chia. Nếu bạn quay về đúng các số của câu chuyện, đáp số là hợp lý.
:::

::: proof (Vì sao lại như vậy)
Mỗi phép tính có một phép tính ngược làm mất tác dụng của nó. Phép trừ làm ngược lại phép cộng (@prop:bar-four-facts), và phép chia làm ngược lại phép nhân (@prop:shr-tables). Bước cuối cùng là bước được làm ngược trước tiên, giống như bạn cởi giày trước khi cởi tất. Vậy các bước ngược đưa bạn từ đáp số về các số bạn đã bắt đầu.
:::

::: example ex:tws-estimate (Ước lượng để kiểm tra)
Một trường học mua 4 hộp bóng, mỗi hộp 19 quả. 15 quả bị xẹp. Trường có bao nhiêu quả bóng tốt? Bước 1: $4 \times 19 = 76$ quả bóng. Bước 2: $76 - 15 = 61$ quả bóng tốt. Ước lượng: 19 gần 20, và $4 \times 20 = 80$, và $80 - 15 = 65$. Đáp số 61 gần 65, nên nó hợp lý.
:::

::: pitfall pit:tws-cannot-be (Một đáp số không thể đúng)
Một túi có 24 cái kẹo. 4 bạn nhỏ chia đều số kẹo đó. Ben làm phép nhân: $24 \times 4 = 96$, và bạn ấy nói rằng mỗi bạn được 96 cái kẹo. Nhưng phần chia của một túi không thể lớn hơn cả túi. Hãy đọc đáp số của bạn trong câu chuyện. Nó có hợp lý không? Ở đây thì không: mỗi bạn được $24 \div 4 = 6$ cái kẹo.
:::

::: check chk:tws-check
1. Kim nói rằng 3 túi cam, mỗi túi 8 quả, bớt đi 5 quả bị hỏng, thì còn 19 quả cam tốt. Hãy tính ngược lại để kiểm tra đáp số của bạn ấy.
2. Hãy ước lượng trước, rồi tìm đáp số: một rạp chiếu phim có 6 hàng ghế, mỗi hàng 21 ghế, và có 30 ghế trống. Có bao nhiêu người ngồi trong rạp?
3. Ben nói: “4 người bạn chia đều 36 hình dán, nên mỗi người được 40 hình.” Không cần tính, hãy giải thích vì sao đáp số của bạn ấy không thể đúng.
:::
