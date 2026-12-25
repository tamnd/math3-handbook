---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/07-bijections/summary.md
source_hash: "256d2930"
translator: agent
reviewed_by: ""
---

- Một song ánh chứng minh rằng hai tập có cùng kích thước, và một ánh xạ $k$ đối 1 chứng minh $\lvert A \rvert = k \lvert B \rvert$. Các hợp thành của $n$ thành $k$ phần khớp với các tập gồm $k - 1$ khe giữa $n$ chấm (@ex:bij-compositions). Trong bài toán các ngọn đèn của IMO 2008, một ánh xạ $2^{k-n}$ đối 1 cho $N = 2^{k-n} M$ mà không cần tính $N$ hay $M$ (@prop:bij-lamps).
- Đường Dyck, cây nhị phân, cách đặt dấu ngoặc và phép tam giác phân là một đối tượng dưới bốn dạng. Tam giác nằm trên cạnh đáy của một đa giác là gốc của cây, và các đường chéo mang các tích của cách đặt dấu ngoặc.
- Các số nguyên nhiều nhất là 1 quanh một vòng tròn với tổng $k \ge 1$ có đúng $k$ điểm xuất phát tốt (@thm:bij-cycle-lemma). Vậy có $\frac{a - b}{a + b} \binom{a+b}{a}$ từ gồm $a$ chữ $+1$ và $b$ chữ $-1$ chỉ có tổng riêng dương (@prop:bij-good-words), và $C_n = \binom{2n+1}{n}/(2n + 1)$ (@ex:bij-catalan-rotation).
- Một phép đối hợp đổi dấu bên ngoài các điểm bất động của nó chỉ để lại các điểm bất động trong một tổng có dấu (@lem:bij-involution). Phép đảo một phần tử chứng minh các tổng đan dấu của hệ số nhị thức (@ex:bij-partial-alternating), và phép đảo chỉ số nhỏ nhất chứng minh nguyên lý bao hàm và loại trừ và công thức của $D_n$.
- Hai loại hoán vị không điểm bất động, theo độ dài của chu trình đi qua $n$, cho $D_n = (n - 1)(D_{n-1} + D_{n-2})$ (@prop:bij-derangement-recurrence).
- Tách các phần và gộp các phần bằng nhau theo các chữ số cơ số $k$ của số lần xuất hiện của chúng là một song ánh giữa các phân hoạch không có phần nào chia hết cho $k$ và các phân hoạch không có phần nào xuất hiện $k$ lần trở lên (@thm:bij-glaisher).
- Nước đi của Franklin giữa đáy và sườn của một biểu đồ là một phép đối hợp đổi dấu trên các phân hoạch thành các phần phân biệt. Chỉ các phân hoạch của các số ngũ giác $j (3j \mp 1)/2$ cưỡng lại nó, nên $e(n) - o(n)$ bằng $(-1)^j$ hoặc 0 (@thm:bij-pentagonal).
- Một đơn ánh chứng minh một bất đẳng thức, và một phần tử nằm ngoài tập giá trị của nó làm bất đẳng thức trở thành ngặt. Chuyển số đầu tiên đến cạnh bạn của nó chứng minh rằng phần lớn các hoán vị của IMO 1989 có tính chất P (@prop:bij-imo1989).
- Một phép dịch chia một tập thành các quỹ đạo. Khi mỗi quỹ đạo có $p$ phần tử và chứa một phần tử tốt, phép đếm là một phép chia. Điều này cho $\frac1p \bigl( \binom{2p}{p} - 2 \bigr) + 2$ tập con trong IMO 1995 (@prop:bij-imo1995).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(n)$ | số phân hoạch của $n$ thành một số chẵn các phần phân biệt | @sec:bij-partitions |
| $o(n)$ | số phân hoạch của $n$ thành một số lẻ các phần phân biệt | @sec:bij-partitions |
