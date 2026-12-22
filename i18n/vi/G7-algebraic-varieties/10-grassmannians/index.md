---
title: "Đa tạp Grassmann"
source: content/G7-algebraic-varieties/10-grassmannians/index.md
source_hash: "049b3a0e"
translator: agent
reviewed_by: ""
---

Lấy bốn đường thẳng trong không gian, không ở vị trí đặc biệt nào. Có bao nhiêu đường thẳng cắt cả bốn đường này? Trên các số phức câu trả lời là hai (@fig:grsm-opening). Bài toán trở thành một phép tính ngắn trong một không gian khác, nơi mỗi điểm ứng với một đường thẳng.

::: figure fig:grsm-opening {fig=g7-grsm-opening width=0.72}
Bốn đường thẳng trong không gian, vẽ nét mảnh, và hai đường thẳng cắt cả bốn đường đó, vẽ nét đậm. Tám chấm là các điểm chung. Đây là các đường thẳng của @ex:grsm-golden sau một ánh xạ xạ ảnh đưa mọi điểm của hình về một chỗ hữu hạn.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một không gian con bằng các tọa độ Plücker của nó, và tìm không gian con từ các tọa độ;
- dùng các bản đồ của một đa tạp Grassmann để tìm số chiều của nó và để chứng tỏ rằng nó trơn và bất khả quy;
- quyết định bằng mặt bậc hai Klein xem hai đường thẳng có cắt nhau không, và mô tả các chùm, các đường thẳng đi qua một điểm và các đường thẳng trong một mặt phẳng;
- lập một đa tạp liên thuộc, tìm số chiều của nó, và dùng nó để chứng minh rằng mọi mặt bậc ba đều chứa một đường thẳng;
- liệt kê các ô Schubert của một đa tạp Grassmann và đếm các điểm của nó trên một trường hữu hạn;
- tìm mọi đường thẳng cắt bốn đường thẳng cho trước, và kiểm tra câu trả lời bằng phép tính Schubert.

## Kiến thức cần có

Từ cuốn sách này bạn cần năm chương đầu.

- Chương 1: tập bất khả quy, hàm chính quy trên các đa tạp afin.
- Chương 2: đa tạp xạ ảnh và Nullstellensatz xạ ảnh.
- Chương 3: cấu xạ, các tập con đóng của tích, và ảnh đóng của một đa tạp xạ ảnh.
- Chương 4: số chiều của các thớ (@thm:vdim-fibres) và phép thử cho một đa tạp bất khả quy (@thm:vdim-irreducible).
- Chương 5: điểm trơn và dạng trơn.

Từ A2 bạn cần lũy thừa ngoài $\Lambda^r V$, [[decomposable-k-vector|các vectơ khả phân]] và [[plucker-coordinates|tọa độ Plücker]] (Chương 12), và các dạng song tuyến tính (Chương 10). Từ A1 bạn cần [[echelon-form|dạng bậc thang]] của một ma trận, định thức và [[eigenvector|vectơ riêng]].
