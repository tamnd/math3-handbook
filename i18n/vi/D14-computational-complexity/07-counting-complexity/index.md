---
title: "Đếm: #P, vĩnh thức và định lý Toda"
source: content/D14-computational-complexity/07-counting-complexity/index.md
source_hash: "20af43fa"
translator: agent
reviewed_by: ""
---

Ba người xin vào ba vị trí việc làm. Mỗi người làm được một số việc trong đó, và mỗi việc cần một người. Có cách nào để mọi việc đều có người làm không? Một thuật toán tìm cặp ghép trả lời câu hỏi này trong thời gian đa thức. Có bao nhiêu cách? Với ba người, ta đếm bằng tay (@fig:shrp-matchings). Với một trăm người, một thuật toán như vậy không giúp được gì, và công thức trong @sec:shrp-opening có khoảng $2^{100}$ số hạng.

::: figure fig:shrp-matchings {fig=d14-shrp-matchings width=1}
Một đồ thị hai phía với ba người và ba việc, ma trận của đồ thị, và ba cặp ghép hoàn hảo của đồ thị. Mỗi cặp ghép chọn ba phần tử $1$, mỗi hàng một phần tử và mỗi cột một phần tử.
:::

Chương này nghiên cứu câu hỏi “có bao nhiêu?” cho mọi loại chứng chỉ. Hóa ra đếm là khó ngay cả ở những bài toán mà việc tìm là dễ. Một số đếm, chỉ lấy một lần, đã chứa câu trả lời cho mọi câu hỏi của hệ phân cấp đa thức.

## Mục tiêu

Sau chương này bạn có thể:

- tính vĩnh thức và hiểu vĩnh thức là số cặp ghép hoàn hảo và là số phủ chu trình;
- chỉ ra rằng một bài toán đếm là #P-đầy đủ;
- biến một công thức thành một ma trận có vĩnh thức đếm số phép gán thỏa mãn công thức đó;
- dùng một đường thẳng ngẫu nhiên để tìm một vĩnh thức từ vĩnh thức của các ma trận ngẫu nhiên;
- thu một tập có số phần tử chưa biết về một phần tử bằng các phương trình tuyến tính ngẫu nhiên;
- chứng minh rằng chỉ một câu hỏi đặt cho một lời sấm đếm là đủ để quyết định mỗi tập của hệ phân cấp đa thức;
- tìm gần đúng một số đếm, nhờ một lời sấm trong $\mathrm{NP}$ hoặc nhờ các mẫu ngẫu nhiên.

## Kiến thức cần có

Bạn cần phép quy dẫn từ máy về công thức (@sec:npcr-short), hệ phân cấp đa thức cùng với các lời sấm của nó (@sec:phie-levels) và phép giảm sai số cho các máy có đồng xu (@sec:bppr-amplify). Từ A1 bạn cần định thức viết dưới dạng một tổng theo các hoán vị (@thm:det-formula), và từ P1 và P3 bạn cần các bất đẳng thức Markov, Chebyshev và Hoeffding.
