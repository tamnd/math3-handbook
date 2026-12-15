---
title: Phân hoạch tập hợp, phân hoạch số nguyên và số Stirling
source: content/D1-discrete-mathematics/08-partitions-stirling/index.md
source_hash: "2d62687d"
translator: agent
reviewed_by: ""
---

Bốn người bạn, 1, 2, 3 và 4, đi ăn nhà hàng và ngồi vào các bàn. Chỉ việc ai ngồi cùng ai là quan trọng, không phải bàn nào, và mỗi bàn được dùng có ít nhất một người trong số họ. Họ có thể ngồi theo bao nhiêu cách? Cả bốn người có thể ngồi chung một bàn, hoặc họ có thể ngồi thành hai nhóm, như 13 và 24, hoặc như 1 và 234. Hình vẽ liệt kê cả 15 cách, sắp theo số nhóm: có 1, 7, 6 và 1 cách.

::: figure fig:ptn-set-partitions {fig=d1-set-partitions width=0.95}
15 phân hoạch của $\{1, 2, 3, 4\}$. Trong mỗi ô vuông, các điểm là 1 (trên bên trái), 2 (trên bên phải), 3 (dưới bên phải) và 4 (dưới bên trái). Các điểm trong cùng một khối được nối với nhau, và một khối gồm ba hoặc bốn điểm được tô bóng. Hàng $k$ chứa các phân hoạch thành $k$ khối: có 1, 7, 6 và 1 phân hoạch như vậy.
:::

Mỗi cách ngồi là một phân hoạch của tập $\{1, 2, 3, 4\}$ thành các khối, như ở F1 Chương 6. Số phân hoạch của một tập $n$ phần tử thành $k$ khối là số Stirling $S(n, k)$, mà Chương 5 đã tìm bằng nguyên lý bao hàm và loại trừ, và Chương 7 đã tìm bằng một chuỗi. Chương này đếm trực tiếp các phân hoạch đó. Một hệ thức truy hồi cho một bảng các số này chỉ bằng phép cộng, và tổng các hàng là các số Bell. Một hoán vị chia một tập thành các chu trình, và việc đếm các hoán vị theo số chu trình của chúng cho các số Stirling loại một. Sau đó chương này đếm các phân hoạch của một số nguyên theo số phần, và lật nghiêng một biểu đồ Ferrers. Mục cuối cùng điền bốn ô của mười hai cách đếm ở Chương 2 vẫn còn bỏ ngỏ.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính các số Stirling loại hai $S(n, k)$ bằng hệ thức truy hồi của chúng, và viết một lũy thừa $x^n$ thành tổng của các giai thừa giảm;
- tính các số Bell bằng tam giác Bell và bằng một hệ thức truy hồi, và chứng minh cả hai quy tắc;
- viết một hoán vị thành tích của các chu trình, chứng minh rằng dạng này là duy nhất, và đếm các hoán vị theo số chu trình của chúng bằng các số Stirling loại một;
- đếm các phân hoạch của một số nguyên thành $k$ phần bằng một hệ thức truy hồi, và dùng phân hoạch liên hợp của một phân hoạch để chứng tỏ hai số đếm bằng nhau;
- giải từng bài toán trong mười hai bài toán của mười hai cách đếm;
- tính các số Stirling và số Bell bằng số nguyên lớn trong Go.

## Kiến thức cần có

Bạn cần các [[partition|phân hoạch]] của một tập và các [[equivalence-relation|quan hệ tương đương]] của F1 Chương 6 (@def:partition, @thm:equivalence-partition), và các chứng minh bằng quy nạp. Từ Chương 2, bạn cần các [[permutation|hoán vị]] viết theo ký pháp một dòng (@def:permutation), các [[falling-factorial|giai thừa giảm]] và mười hai cách đếm (@fig:twelvefold-way). Chương 5 đã tìm một công thức cho $S(n, k)$ (@prop:ie-stirling-formula), và Chương 7 đã định nghĩa các [[integer-partition|phân hoạch số nguyên]] cùng với biểu đồ Ferrers của chúng (@def:integer-partition). Hai bài tập dùng hàm sinh mũ hoặc chuỗi của $e$ từ N1; bạn có thể bỏ qua chúng.
