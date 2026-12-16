---
title: Ghi chú
source: content/S20-sequences-and-series/05-geometric-sums/notes.md
source_hash: "a285bdf3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán 79 của cuộn giấy cói toán học Rhind, tổng của @sec:gsm-formula, được người chép sách Ahmose chép lại vào khoảng năm 1650 TCN [@chace1927, pp. 1 and 112]. Chace hiểu nó là 7 ngôi nhà với 7 con mèo trong mỗi nhà, mỗi con mèo ăn 7 con chuột, và cứ thế. Ông so sánh nó với bài đồng dao “As I was going to St Ives” (Khi tôi đang đi đến St Ives). Ông cũng cho biết Rodet đã tìm thấy một bài toán cùng loại, với công bội 7, trong cuốn *Liber Abaci* của Leonardo xứ Pisa [@chace1927, p. 112].

Euclid đưa ra một phương pháp tổng quát để tính tổng của một cấp số nhân trong Mệnh đề 35 của Quyển IX của bộ *Cơ sở*. Nói bằng lời, mệnh đề so sánh hai tỉ số. Hiệu của số hạng cuối và số hạng đầu so với tổng của mọi số hạng đứng trước số hạng cuối bằng hiệu của số hạng thứ hai và số hạng đầu so với số hạng đầu. Với $a_1 = a$ và công bội $r$, đây là @thm:gsm-sum. Heath gọi nó là mệnh đề “có lẽ thú vị nhất” trong các mệnh đề về số của bộ *Cơ sở*, “vì nó cho một phương pháp ... để tính tổng của một dãy số hạng bất kỳ lập thành cấp số nhân” [@heath1908, vol. 2, pp. 420 and 421]. Mệnh đề tiếp theo, IX.36, dùng tổng $1 + 2 + 4 + \dots + 2^{n-1}$ để tạo ra các số hoàn hảo, như trong @exr:gsm-perfect [@heath1908, vol. 2, p. 421].

Một niên kim cũng có thể được trả chừng nào một người còn sống. Năm 1693, Edmond Halley đã dùng các bảng số người sinh ra và số đám tang ở thành phố Breslau để ước lượng tỉ lệ tử vong ở mỗi độ tuổi. Từ đó ông tìm cách xác định giá của những niên kim như vậy [@halley1693]. Một giá như vậy cộng các giá trị hiện tại của các khoản trả trong tương lai, như trong @def:gsm-present-value, và mỗi khoản trả chỉ được tính nếu người đó vẫn còn sống.

Để có thêm bài toán, giáo trình miễn phí của OpenStax [@abramson2021, section 11.4] có tổng của cấp số nhân và niên kim với nhiều ví dụ có lời giải, còn Rusczyk và Crawford [@rusczyk2008] đưa ra các bài toán từ các kỳ thi.

## Kiến thức này dẫn tới đâu

Chương 6 viết các tổng của chương này dưới dạng ngắn gọn $\sum_{k=0}^{n-1} ar^k$, và Chương 8 chứng minh lại @thm:gsm-sum bằng quy nạp. Ở Chương 11, số số hạng tăng mãi không dừng: khi $-1 < r < 1$, tổng $a + ar + ar^2 + \dots$ tiến gần $\frac{a}{1 - r}$ bao nhiêu tùy ý. Nhờ đó, một khoản trả $P$ mỗi kỳ mãi mãi có giá trị hiện tại $\frac{P}{i}$. S21 Đếm và xác suất dùng tổng của cấp số nhân để tìm xác suất một trò chơi kết thúc ở một vòng cho trước. T1 Lý thuyết số sơ cấp quay lại với các số $2^n - 1$ và các số hoàn hảo.
