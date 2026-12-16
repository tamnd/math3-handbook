---
title: "Sắp xếp và chọn"
source: content/D12-algorithms/02-sorting-selection/index.md
source_hash: "5b7d2b70"
translator: agent
reviewed_by: ""
---

Sắp xếp một danh sách $n$ số ngẫu nhiên bốn lần, bằng sắp xếp chèn, sắp xếp trộn, sắp xếp vun đống và sắp xếp nhanh, và đếm số phép so sánh mà mỗi phương pháp thực hiện. @fig:srt-opening cho thấy các số đếm với $n$ tới 2000. Sắp xếp chèn thực hiện khoảng $n^2/4$ phép so sánh, nên tại $n = 2000$ nó thực hiện khoảng một triệu phép so sánh. Ba phương pháp còn lại ở gần đường $n \log_2 n$, có giá trị khoảng 22000 tại $n = 2000$. Sắp xếp trộn thấp nhất trong số đó. Tại $n = 2000$, sắp xếp nhanh thực hiện nhiều hơn sắp xếp trộn khoảng 28 phần trăm phép so sánh, và sắp xếp vun đống thực hiện gần gấp đôi.

::: figure fig:srt-opening {fig=d12-srt-opening width=0.85}
Số phép so sánh trung bình của bốn phương pháp sắp xếp trên 50 danh sách ngẫu nhiên với mỗi độ dài $n$, trên các thang lôgarit. Sắp xếp chèn đi theo $n^2/4$, một đường có hệ số góc 2. Sắp xếp trộn, sắp xếp vun đống và sắp xếp nhanh đi theo các đường có hệ số góc 1 gần $n \log_2 n$, được vẽ bằng nét đứt.
:::

D1 đã chứng minh rằng sắp xếp trộn thực hiện $O(n \log n)$ phép so sánh và rằng không phương pháp nào chỉ so sánh các khóa có thể thực hiện ít hơn trong trường hợp xấu nhất. Chương này tiếp tục từ hai kết quả đó. Nó chứng minh rằng hai phương pháp nữa sắp xếp trong $O(n \log n)$ bước. Sắp xếp vun đống không cần mảng thứ hai, và sắp xếp nhanh nhanh khi lấy trung bình và trong thực tế. Nó chứng minh rằng cận dưới cũng đúng khi lấy trung bình, và nó chỉ ra cách vượt qua cận đó khi các khóa là các số nguyên nhỏ. Mục cuối chuyển từ sắp xếp sang bài toán chọn: tìm khóa nhỏ thứ $k$ trong $n$ khóa, ví dụ trung vị, mà không sắp xếp chúng. Một phần tử chốt ngẫu nhiên làm được việc đó với $O(n)$ phép so sánh theo kỳ vọng, và trung vị của các trung vị làm được với $O(n)$ phép so sánh trong trường hợp xấu nhất.

Chương dùng mỗi loại chi phí của Chương 1. Sắp xếp vun đống và trung vị của các trung vị được phân tích trong trường hợp xấu nhất. Sắp xếp chèn và các cây quyết định được phân tích theo trung bình trên các đầu vào ngẫu nhiên. Sắp xếp nhanh và quickselect được phân tích theo kỳ vọng trên các lựa chọn ngẫu nhiên của chính chúng.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một phương pháp sắp xếp có ổn định không và có chạy tại chỗ không, và đếm số nghịch thế của một dãy;
- dựng một đống nhị phân trong một mảng trong $O(n)$ bước, và sắp xếp bằng nó trong $O(n \log n)$ bước;
- phân hoạch một mảng quanh một phần tử chốt, chứng minh sắp xếp nhanh là đúng, và tính số phép so sánh kỳ vọng của nó;
- chứng minh rằng một thuật toán sắp xếp dựa trên so sánh thực hiện trung bình ít nhất $\log_2 n!$ phép so sánh, và rằng trộn hai danh sách $n$ khóa cần $2n - 1$ phép so sánh;
- sắp xếp các số nguyên trong thời gian tuyến tính bằng sắp xếp đếm và sắp xếp theo cơ số, và các số thực bằng sắp xếp theo thùng khi lấy trung bình;
- tìm cùng lúc giá trị nhỏ nhất và giá trị lớn nhất với $\lceil 3n/2 \rceil - 2$ phép so sánh, và khóa nhỏ thứ $k$ trong thời gian tuyến tính, bằng các phần tử chốt ngẫu nhiên hoặc bằng trung vị của các trung vị.

## Kiến thức cần có

Từ Chương 16 của D1, bạn cần [[running-time|thời gian chạy]], [[big-o-notation|ký hiệu O]], [[loop-invariant|bất biến vòng lặp]], sắp xếp chèn và sắp xếp trộn (@alg:insertion-sort, @alg:merge-sort), và [[decision-tree|cây quyết định]] cùng cận dưới @thm:comparison-lower-bound. Từ Chương 15 của D1, bạn cần [[indicator-variable|biến chỉ thị]] và tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite). Từ Chương 11 của D1, bạn cần [[rooted-tree|cây có gốc]]. Từ Chương 1, bạn cần máy RAM theo từ (@def:amz-word-ram), chi phí trong trường hợp xấu nhất và chi phí trung bình (@def:amz-worst-case, @def:amz-average-case), và chi phí kỳ vọng (@sec:amz-expected). Các số điều hòa $H_n = 1 + \frac12 + \dots + \frac1n$ và cận $H_n = \ln n + O(1)$ (@prop:harmonic-log) xuất hiện trong phân tích sắp xếp nhanh.
