---
title: "Sai lệch trong mẫu"
source: content/S22-statistics/01-studies-experiments/03-sty-bias.md
source_hash: "45192941"
translator: agent
reviewed_by: ""
---

Cuộc thăm dò của Literary Digest có một mẫu khổng lồ và một sai số khổng lồ. Một mẫu lớn hơn làm giảm sai số ngẫu nhiên của một thống kê, như S13 đã cho thấy và Chương 8 sẽ chứng minh. Nhưng nó không làm được gì với một sai số đến từ cách chọn mẫu hoặc từ việc ai trả lời. Một sai số như thế là một sai lệch. Trong mục này ta gọi tên ba loại sai lệch và đo chính xác một trong số đó.

## Sai lệch chọn mẫu

::: definition def:sty-selection-bias (Sai lệch chọn mẫu)
Một cuộc khảo sát có **sai lệch chọn mẫu** khi cách chọn mẫu của nó, hoặc khung chọn mẫu của nó, một cách có hệ thống bỏ sót hoặc ưu ái một phần của tổng thể.
:::

Một mẫu dễ tiếp cận thường có sai lệch chọn mẫu. Một phóng viên hỏi những người đi chợ ở một khu chợ vào buổi trưa một ngày thường sẽ bỏ sót những người đang đi làm. Một trang web mời độc giả bỏ phiếu sẽ nhận được câu trả lời của những người đọc trang đó và đủ quan tâm để bấm chuột. Một mẫu như thế tự chọn chính nó, và những người có quan điểm mạnh mẽ thường chọn trả lời nhiều hơn.

Literary Digest lập danh sách 10 triệu cái tên chủ yếu từ danh bạ điện thoại và danh sách chủ sở hữu ô tô [@lusinchi2012]. Năm 1936 nhiều cử tri nghèo không có điện thoại cũng không có ô tô. Trong một thời gian dài, khung chọn mẫu này được xem là lý do của thất bại. Các nghiên cứu sau đó tìm ra một nguyên nhân thứ hai, và một số người cho rằng đó là nguyên nhân chính [@squire1988; @lusinchi2012].

## Sai lệch do không trả lời

Trong 10 triệu người nhận được phiếu, chỉ khoảng 24% gửi lại [@lusinchi2012]. Những người trả lời một cuộc khảo sát có thể khác với những người không trả lời.

::: definition def:sty-nonresponse (Sai lệch do không trả lời)
**Tỉ lệ trả lời** của một cuộc khảo sát là tỉ lệ những người được chọn có trả lời. Một cuộc khảo sát có **sai lệch do không trả lời** khi những người trả lời khác, về vấn đề mà cuộc khảo sát hỏi, với những người được chọn nhưng không trả lời.
:::

Độ lớn của sai lệch này suy ra từ một trung bình có trọng số. Giả sử một nhóm có tỉ lệ trả lời $r$, với $0 < r < 1$. Gọi $p_R$ là tỉ lệ có một tính chất trong số những người trả lời, và $p_N$ là tỉ lệ đó trong số những người không trả lời. Gọi $p$ là tỉ lệ trong cả nhóm.

::: proposition prop:sty-nonresponse (Đẳng thức về sự không trả lời)
Với các ký hiệu trên,
$$ p = r\, p_R + (1 - r)\, p_N \quad\text{và}\quad p_R - p = (1 - r)(p_R - p_N) . $$ {#eq:sty-nonresponse}
:::

::: proof
Giả sử nhóm có $m$ người. Khi đó $rm$ người trả lời, và $p_R \cdot rm$ người trong số này có tính chất đó. Trong $(1 - r)m$ người không trả lời, $p_N (1 - r) m$ người có tính chất đó. Vậy nhóm có $r p_R m + (1 - r) p_N m$ người có tính chất đó, và chia cho $m$ ta được đẳng thức thứ nhất. Với đẳng thức thứ hai, viết $p_R = r p_R + (1 - r) p_R$ rồi trừ đi đẳng thức thứ nhất:
$$ p_R - p = (1 - r) p_R - (1 - r) p_N = (1 - r)(p_R - p_N) . $$
:::

Thống kê mà cuộc khảo sát báo cáo là $p_R$, vì nó chỉ thấy những người trả lời. Đẳng thức thứ hai nói rằng sai số của nó là tích của hai con số: tỉ lệ $1 - r$ những người không trả lời, và hiệu $p_R - p_N$ giữa hai loại người. Cỡ mẫu hoàn toàn không xuất hiện trong đó.

::: corollary cor:sty-bounds (Những gì câu trả lời cho phép)
Nếu chỉ biết $r$ và $p_R$, thì tỉ lệ $p$ trong cả nhóm có thể là bất kỳ số nào từ $r p_R$ đến $r p_R + 1 - r$.
:::

::: proof
Tỉ lệ chưa biết $p_N$ có thể là bất kỳ tỉ lệ nào từ 0 đến 1. Theo @eq:sty-nonresponse, $p = r p_R + (1 - r) p_N$ nhỏ nhất khi $p_N = 0$ và lớn nhất khi $p_N = 1$, và nó nhận mọi giá trị ở giữa.
:::

::: example ex:sty-digest (Tỉ lệ trả lời năm 1936)
Giả sử 41% những người gửi lại phiếu ủng hộ Roosevelt, và dùng tỉ lệ trả lời $r = 0.24$. Khi đó hệ quả cho phép $p$ của danh sách 10 triệu người nhận bất kỳ giá trị nào từ $0.24 \cdot 0.41 \approx 0.10$ đến $0.10 + 0.76 = 0.86$. @fig:sty-nonresponse cho thấy dải này. Nếu những người trong danh sách đã bỏ phiếu giống cả nước, với $p = 0.61$, thì theo @eq:sty-nonresponse
$$ p_N = \frac{0.61 - 0.24 \cdot 0.41}{0.76} \approx 0.67 . $$
Vậy một chênh lệch 26 điểm phần trăm giữa những người trả lời và những người không trả lời sẽ giải thích toàn bộ sai số. Điều này cho thấy những gì có thể xảy ra, không phải những gì đã xảy ra.
:::

Hiệu của hai phần trăm được đo bằng **điểm phần trăm**. Ở trên, $67\% - 41\% = 26$ điểm phần trăm. Nếu đo bằng phần trăm thay đổi, mức tăng từ 41% lên 67% là khoảng 63%. @sec:mis-percent cho thấy hai con số này bị nhầm lẫn như thế nào.

::: figure fig:sty-nonresponse {fig=s22-sty-nonresponse width=0.85}
Các giá trị có thể có của tỉ lệ $p$ trong một nhóm khi tỉ lệ trả lời là $r$ và 41% những người trả lời nói có. Tại $r = 0.24$ dải này chạy từ khoảng 0.10 đến 0.86. Nó chỉ khép lại tại $r = 1$.
:::

::: pitfall pit:sty-large-sample (Mẫu lớn hơn không chữa được sai lệch)
Một mẫu bị lệch lớn hơn chỉ làm sai số ngẫu nhiên nhỏ đi. Sai lệch vẫn còn, vì nó đến từ phương pháp. Một mẫu ngẫu nhiên đơn giản nhỏ với tỉ lệ trả lời cao tốt hơn một mẫu khổng lồ gồm những người tình nguyện. Literary Digest có 2.4 triệu câu trả lời; một cuộc thăm dò được thiết kế tốt với vài nghìn người đã có thể làm tốt hơn.
:::

## Cách diễn đạt câu hỏi

Nguồn sai lệch thứ ba là chính câu hỏi. Người ta trả lời câu hỏi mà họ nghe thấy, và những thay đổi nhỏ trong lời lẽ làm thay đổi câu trả lời. Một câu hỏi dẫn dắt gợi ý sẵn câu trả lời, chẳng hạn gọi một chỗ băng qua đường là “nguy hiểm” trước khi hỏi chỗ đó có cần đèn giao thông không. Một câu hỏi cũng có thể hỏi hai điều cùng lúc, chẳng hạn giảm thuế và trường học tốt hơn. Một số người đưa ra câu trả lời nghe có vẻ hay thay vì câu trả lời thật.

::: example ex:sty-wording (Hai cách diễn đạt)
Một hội đồng hỏi hai nửa ngẫu nhiên của mẫu hai phiên bản của cùng một câu hỏi. Số liệu là giả định. Với câu “Thị trấn có nên chi nhiều hơn cho thư viện không?”, 62% nói có. Với câu “Thị trấn có nên tăng thuế để chi nhiều hơn cho thư viện không?”, 38% nói có. Cả hai câu hỏi nói về cùng một kế hoạch, nhưng câu thứ hai nêu ra chi phí của nó. Không con số nào là ý kiến “thật” của thị trấn. Một báo cáo nên đưa ra nguyên văn câu hỏi cùng với con số.
:::

Một cuộc khảo sát tốt thử các câu hỏi trên một nhóm nhỏ trước, dùng lời lẽ trung lập, và mỗi lần chỉ hỏi một điều. Nó cũng báo cáo khung chọn mẫu, cách chọn mẫu, tỉ lệ trả lời và các câu hỏi của mình, để người đọc có thể đánh giá sai lệch.

::: check chk:sty-bias
1. Một cuộc khảo sát chọn ngẫu nhiên 2000 người và 600 người trong số đó trả lời. Trong những người trả lời, 70% ủng hộ một kế hoạch. Tỉ lệ người ủng hộ trong cả 2000 người có thể nằm giữa hai số nào?
2. Trong cùng cuộc khảo sát, giả sử 40% những người không trả lời ủng hộ kế hoạch. Tìm tỉ lệ thật $p$ và sai số $p_R - p$.
3. Một đài phát thanh mời thính giả gọi điện đến và cho biết có nên hạ giới hạn tốc độ không. Cuộc khảo sát này có thể có những loại sai lệch nào?
:::
