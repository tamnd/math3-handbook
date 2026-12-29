---
title: "Dấu vân tay và kiểm tra đồng nhất thức đa thức"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/index.md
source_hash: "3d3ad2a7"
translator: agent
reviewed_by: ""
---

Hai tệp dài có bằng nhau không? Tích của hai ma trận có bằng một ma trận thứ ba không? Một công thức nhiều biến có cho đa thức không khi bạn khai triển nó ra không? Một đồ thị có cặp ghép hoàn hảo không? Mỗi câu hỏi có một lời giải chính xác nhưng chậm. Mỗi câu hỏi cũng có một phép kiểm tra ngẫu nhiên nhanh. Mọi phép kiểm tra trong chương này dùng cùng một ý tưởng: thay một đối tượng lớn bằng giá trị của nó tại một điểm ngẫu nhiên. Giá trị này là một dấu vân tay. Một đa thức khác không có bậc thấp có ít nghiệm, nên một điểm ngẫu nhiên cho thấy với xác suất cao rằng nó khác không. Chương này kết thúc bằng bổ đề cô lập, dùng các trọng số ngẫu nhiên để làm cho một cặp ghép hoàn hảo trở nên đặc biệt, và bằng thuật toán song song tìm cặp ghép của Mulmuley, Vazirani và Vazirani. @fig:fing-alice-bob cho thấy phép kiểm tra đầu tiên của chương.

::: figure fig:fing-alice-bob {fig=d15-fing-alice-bob width=0.85}
Alice và Bob mỗi người giữ một tệp gồm $10^6$ bit. Alice gửi hai số có nhiều nhất $41$ bit: một điểm ngẫu nhiên $r$ và giá trị $A(r) \bmod p$ của đa thức của cô. Bob so sánh giá trị này với $B(r) \bmod p$ và gửi lại một bit.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra một tích $AB = C$ của các ma trận $n \times n$ với khoảng $3n^2$ phép nhân, với xác suất sai nhiều nhất $\frac{1}{2}$, và chứng minh rằng $\frac{1}{2}$ là chính xác;
- quyết định hai xâu gồm $n$ bit có bằng nhau không bằng cách gửi khoảng $4\log_2 n$ bit, với xác suất sai dưới $\frac{1}{n}$, và chứng minh rằng mọi giao thức tất định cần $n + 1$ bit;
- kiểm tra một mạch số học có tính ra đa thức không hay không, với một số nguyên tố ngẫu nhiên và bổ đề Schwartz-Zippel, và nêu mọi số hạng của sai số;
- quyết định một đồ thị hai phía có cặp ghép hoàn hảo không bằng định thức của ma trận Edmonds của nó tại một điểm ngẫu nhiên;
- chứng minh bổ đề cô lập với cận $1 - m/N$;
- tìm một cặp ghép hoàn hảo bằng định thức và các định thức con của một ma trận nguyên, theo một cách mà một máy song song làm được nhanh.

## Kiến thức cần có

Từ D3, Chương 10, bạn cần bổ đề Schwartz-Zippel (@thm:gmx-schwartz-zippel), [[tutte-matrix|ma trận Tutte]] (@def:gmx-tutte-matrix) và định lý của nó (@thm:gmx-tutte-matrix). Từ D12, Chương 10, bạn cần [[string-fingerprint|dấu vân tay]] của Rabin và Karp (@def:str-fingerprint, @thm:str-rabin-karp). Từ A1, Chương 7, bạn cần [[determinant|định thức]] viết thành một tổng trên các hoán vị (@thm:det-formula) và khai triển của nó theo phần bù đại số (@prop:cofactor-expansion). Bạn cần các [[bipartite-graph|đồ thị hai phía]] và các [[perfect-matching|cặp ghép hoàn hảo]] từ D1, các cận của hệ số nhị thức trung tâm (@prop:central-binomial-bounds), phép phân tích ra thừa số nguyên tố (@thm:fundamental-theorem-arithmetic) và cận hợp (@thm:union-bound). Từ Chương 1, bạn cần [[monte-carlo-algorithm|thuật toán Monte Carlo]] và sai số một phía (@def:mcut-monte-carlo). Các tập D14 Độ phức tạp tính toán và T1 Lý thuyết số sơ cấp chỉ được nhắc tên bằng lời.
