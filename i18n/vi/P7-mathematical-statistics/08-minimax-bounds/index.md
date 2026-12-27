---
title: "Ước lượng phi tham số và cận dưới minimax theo Le Cam, Fano và Assouad"
source: content/P7-mathematical-statistics/08-minimax-bounds/index.md
source_hash: "6fa2de31"
translator: agent
reviewed_by: ""
---

Ta có thể ước lượng cả một hàm từ $n$ quan sát tốt đến mức nào? Sai số giảm chậm hơn so với khi ước lượng một trung bình (@fig:mnlb-price). Chương này trình bày các phương pháp có sai số thuộc một cấp nhất định, và các chứng minh rằng trong trường hợp xấu nhất không phương pháp nào có cấp tốt hơn.

::: figure fig:mnlb-price {fig=p7-mnlb-price width=0.8}
Sai số theo số quan sát $n$, cả hai trên trục lôgarit. Đường cong nét liền là sai số bình phương tích phân trung bình của ước lượng hạch với độ rộng băng tốt nhất, khi mật độ thật là một mật độ chuẩn. Đường nét đứt là sai số $\frac1n$ của trung bình mẫu. Đường chấm có hệ số góc $-\frac45$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm độ chệch, phương sai và độ rộng băng tốt nhất của các ước lượng hạch và ước lượng đa thức địa phương;
- chứng minh một cận dưới cho mọi ước lượng bằng hai phân phối, bằng nhiều phân phối, hoặc bằng một hình lập phương các phân phối;
- chọn một trong ba phương pháp này;
- ước lượng một dãy kỳ vọng của các phân phối chuẩn bằng phép chiếu, quy tắc tuyến tính và ngưỡng;
- cho biết cái giá của một câu trả lời bảo vệ người đưa ra câu trả lời đó.

## Kiến thức cần có

Chương 2: @prop:dcsn-mean-minimax. Chương 4: @prop:umpt-error-sum, @eq:umpt-affinity-bounds, @prop:umpt-affinity-bounds. P1: @thm:hoeffding. P2: @def:desc-kde. P8: @thm:lsi-variational, @eq:lsi-pinsker.

Chữ $\varepsilon$ là một mức nhiễu trong các Mục 8.7 và 8.8, và là một mức riêng tư trong Mục 8.9. Chữ $K$ là một hạch hoặc một bướu. Khoảng cách biến phân toàn phần là $d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert$.

Các chương trình nằm trong `examples/P7/rates/`.
