---
title: "Trở lại với P, NP và tính NP-đầy đủ"
source: content/D14-computational-complexity/02-np-revisited/index.md
source_hash: "b6d7787d"
translator: agent
reviewed_by: ""
---

Có số $d$ nào với $1 < d \leq 100$ là ước của $10\,403$ không? Bạn có thể thử tất cả các số ấy. Nhưng có một chứng minh ngắn cho câu trả lời “không”: ta có $10\,403 = 101 \cdot 103$, và cả hai thừa số đều là số nguyên tố. Với một số có $600$ chữ số và một cận $d$ có $290$ chữ số, một chứng minh như vậy vẫn ngắn, mặc dù chưa ai biết một cách nhanh để tìm ra nó. Vậy câu hỏi này có chứng minh ngắn cho cả hai câu trả lời. Với tính thỏa được của các công thức, người ta chỉ biết chứng minh ngắn cho câu trả lời “có”. @fig:npcr-between cho thấy những câu hỏi như vậy nằm ở đâu.

::: figure fig:npcr-between {fig=d14-npcr-between width=0.8}
Lớp $\mathrm{NP}$, vẽ theo giả thiết $\mathrm{NP} \neq \mathrm{coNP}$. Với bài toán phân tích thừa số và bài toán đẳng cấu đồ thị, người ta không biết chúng có thuộc $\mathrm{P}$ hay có là NP-đầy đủ không. Riêng với bài toán đẳng cấu đồ thị, người ta cũng không biết chứng minh ngắn nào cho câu trả lời “không”.
:::

Chương này hỏi trong $\mathrm{NP}$ còn có thể có những gì. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì có gì nằm giữa hai phần? Các tập NP-đầy đủ có giống nhau cả không? Một tập như vậy có thể chỉ có ít từ không? Và công thức nói rằng một máy chấp nhận thì ngắn được đến đâu?

## Mục tiêu

Sau chương này bạn có thể:

- viết một lần chạy có $T$ bước thành một công thức có $O(T \log T)$ mệnh đề tuyển, với đúng một phép gán thỏa mãn cho mỗi nhánh chấp nhận;
- so sánh các tập đơn ký hiệu trong $\mathrm{NP}$ với thời gian hàm mũ;
- dựng một tập trong $\mathrm{NP}$ không thuộc $\mathrm{P}$ và cũng không NP-đầy đủ, nếu $\mathrm{P} \neq \mathrm{NP}$;
- chỉ ra rằng các tập NP-đầy đủ chèn được chỉ khác nhau ở cách đặt tên cho các từ;
- chứng minh rằng không tập thưa nào là NP-khó, nếu $\mathrm{P} \neq \mathrm{NP}$;
- mô tả một chương trình giải các công thức thỏa được nhanh gần bằng mọi chương trình khác;
- đưa ra một chứng chỉ cho một số nguyên tố, và nói vì sao một bài toán tìm kiếm luôn có nghiệm có lẽ không phải là NP-khó.

## Kiến thức cần có

Từ Chương 1 bạn cần các máy có nhiều băng (@sec:tihi-machines), các đồng hồ (@sec:tihi-clocks), phép mô phỏng với các vùng (@sec:tihi-universal) và thời gian không tất định (@sec:tihi-ntime). Từ D12 bạn cần Chương 11 và 12, và từ F1 bạn cần định lý Schröder-Bernstein (Chương 10) và số học theo môđun một số nguyên tố (Chương 9).
