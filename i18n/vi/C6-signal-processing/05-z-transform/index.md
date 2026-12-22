---
title: "Biến đổi z"
source: content/C6-signal-processing/05-z-transform/index.md
source_hash: "235fc6d9"
translator: agent
reviewed_by: ""
---

Bạn thu âm một giọng nói trong sân. Một bức tường dội âm thanh lại, nên micrô nghe mỗi từ hai lần: một lần từ bạn, và một phần tư giây sau từ bức tường, với độ lớn bằng $0.6$ lần. Một chương trình có xóa được tiếng vọng khỏi bản ghi không? Nó không biết giọng nói. Nó chỉ biết độ trễ và thừa số $0.6$.

::: figure fig:ztrf-echo {fig=c6-ztrf-echo width=1}
Một tiếng vọng và bộ lọc nghịch đảo của nó. (a) Một âm thanh ngắn $x$ (nét đứt) và bản ghi $y[n] = x[n] + 0.6\, x[n-40]$ (nét liền). (b) Các hệ số khác $0$ của bộ lọc nghịch đảo, $(-0.6)^k$ tại các thời điểm $40k$. (c) Các số hạng đầu của bộ lọc nghịch đảo tác dụng lên $y$. Với các hệ số tại $0$ và $40$ thì còn lại một tiếng vọng thứ hai có độ lớn $0.36$ (nét đứt). Với mọi hệ số thì âm thanh $x$ trở lại (nét liền).
:::

Được, và chương trình chỉ có một dòng. Đáp ứng tần số của Chương 1 chỉ nhìn một bộ lọc trên đường tròn đơn vị. Chương này cho biến $z$ rời khỏi đường tròn. Đáp ứng trở thành một hàm trên một phần của mặt phẳng phức, và với một bộ lọc đệ quy thì nó là thương của hai đa thức. Các không điểm và cực điểm của nó cho bạn biết bộ lọc có ổn định không, nó loại bỏ những tần số nào, nó trả lời muộn bao nhiêu, và bạn được làm tròn các hệ số của nó đến mức nào.

Các chương trình nằm trong `examples/C6/ztransform/`.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm biến đổi z của một tín hiệu và miền hội tụ của nó, rồi lấy lại tín hiệu;
- viết đáp ứng xung của một bộ lọc đệ quy thành một tổng các lũy thừa của các cực điểm;
- quyết định từ các hệ số xem một bộ lọc đệ quy có ổn định không mà không phải tính nghiệm nào;
- thiết kế một bộ lọc chặn dải hẹp, một bộ lọc toàn thông và một bộ lọc thông thấp Butterworth;
- phân tích một phổ công suất thành thừa số, và tìm bộ lọc có độ lợi cho trước và có năng lượng đến sớm nhất;
- chọn một dạng của bộ lọc đệ quy vẫn chạy đúng khi các hệ số bị làm tròn.

## Kiến thức cần có

Bạn cần tính ổn định (@thm:ltis-stability) và đáp ứng tần số (@def:ltis-frequency-response) từ Chương 1. Từ N5 ta dùng [[laurent-series|chuỗi Laurent]] trên một [[annulus|hình vành khăn]] (@thm:laur-laurent), phân thức đơn giản (@cor:laur-partial-fractions), định lý thặng dư (@thm:res-residue-theorem), định lý Rouché (@thm:argp-rouche) và các [[mobius-transformation|phép biến đổi Möbius]]. Chương 11 của C1 nghiên cứu [[linear-difference-equation|phương trình sai phân tuyến tính]] (@thm:lmm-difference-equation). Mục 5.8 dùng các [[chebyshev-polynomial|đa thức Chebyshev]] (@def:bap-chebyshev-t) và [[condition-number|số điều kiện]].
