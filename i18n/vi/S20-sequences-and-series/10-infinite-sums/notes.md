---
title: Ghi chú
source: content/S20-sequences-and-series/10-infinite-sums/notes.md
source_hash: "6b9a4e33"
translator: agent
reviewed_by: ""
---

## Lịch sử

Zeno xứ Elea ra đời vào khoảng năm 490 trước Công nguyên. Sách của ông đã bị thất lạc, và các nghịch lý của ông về chuyển động đến với chúng ta chủ yếu qua Aristotle và những người viết bình luận về Aristotle. Nghịch lý Dichotomy và nghịch lý Achilles trong @sec:inf-zeno là hai trong số đó. Một câu trả lời hiện đại, trong hệ thống của Augustin-Louis Cauchy, là $\frac12 + \frac14 + \dots = 1$ theo nghĩa của @def:inf-sum, còn một chuỗi như $1 - 1 + 1 - \dots$ không có tổng. Các nhà triết học vẫn còn bàn luận xem điều này có trả lời được mọi phần trong câu hỏi của Zeno hay không [@huggett2024].

Nicole Oresme (1323 đến 1382) học ở Paris, và năm 1377 ông trở thành giám mục của Lisieux [@oconnor2003o]. Trong cuốn Các câu hỏi về Hình học của Euclid, viết vào khoảng năm 1350, ông nghiên cứu các chuỗi vô hạn. Ông đưa ra tổng của một chuỗi cấp số nhân có công bội nhỏ hơn 1 mà không chứng minh, và ông chứng minh rằng chuỗi điều hòa không có tổng. Ông bắt đầu từ một độ dài một foot, rồi cộng thêm nửa foot, rồi một phần ba foot, rồi một phần tư, và cứ thế không bao giờ kết thúc. Ông nhóm các phần như trong @thm:inf-oresme. Mỗi nhóm dài hơn nửa foot, nên toàn bộ là vô hạn [@mazet2003, pages 35 to 36 and 70 to 71].

Leonhard Euler (1707 đến 1783) viết về chuỗi điều hòa trong một bài báo viết năm 1734 và in năm 1740. Ông chứng tỏ rằng $H_n - \ln n$ ổn định gần một hằng số, ngày nay được viết là $\gamma \approx 0.5772$, và tính nó đến năm chữ số thập phân [@euler1740]. Năm 1735, ông tìm ra rằng $1 + \frac14 + \frac19 + \dots = \frac{\pi^2}{6}$. Bài toán này đã đánh bại Jacob, Johann và Daniel Bernoulli, và Leibniz, Stirling và de Moivre đã nghiên cứu nó mà không thành công [@oconnor1998e]. @fig:inf-timeline đặt ba người này trên trục thời gian.

::: figure fig:inf-timeline {fig=s20-inf-timeline width=0.9}
Một trục thời gian của những người trong chương này. Zeno xứ Elea ra đời vào khoảng năm 490 trước Công nguyên, Nicole Oresme viết cuốn Các câu hỏi về Euclid vào khoảng năm 1350, và Leonhard Euler tìm ra hằng số 0,5772 vào năm 1734 và giải bài toán Basel vào năm 1735.
:::

## Đọc thêm

Abbott bắt đầu cuốn sách về giải tích của ông bằng các câu hỏi của chương này, và ông định nghĩa tổng của một chuỗi bằng các tổng riêng của nó như ở đây [@abbott2015]. Cuốn sách kinh điển của Knopp đưa ra một lý thuyết đầy đủ về chuỗi vô hạn, với nhiều phép thử và ví dụ [@knopp1990]. Havil kể câu chuyện của chuỗi điều hòa và của hằng số $0.5772$ [@havil2003].

## Kiến thức này dẫn tới đâu

Chương 11 tìm tổng của mọi chuỗi cấp số nhân $a + ar + ar^2 + \dots$ có tổng, và dùng nó cho các số thập phân vô hạn tuần hoàn và cho các khoản thanh toán kéo dài mãi mãi. N1 Giải tích định nghĩa giới hạn của một dãy số bằng sai số cho phép của @def:inf-sum, lấy làm tiên đề tính đầy đủ của tập số thực, điều mà @thm:inf-bounded dùng, và đưa ra thêm các phép thử cho chuỗi. Nó cũng cho thấy rằng các số hạng của một số chuỗi có thể được sắp xếp theo một thứ tự mới để cho bất kỳ tổng nào, một sự kiện lạ mà @pit:inf-brackets đã gợi ý.
