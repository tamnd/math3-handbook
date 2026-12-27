---
title: "Định lý lồi và các đa tạp toric của Delzant"
source: content/G16-symplectic-geometry/07-convexity-toric/index.md
source_hash: "4572103c"
translator: agent
reviewed_by: ""
---

Lấy nhiều ma trận Hermite ngẫu nhiên cỡ $3 \times 3$ có các trị riêng $3$, $1$, $0$, và với mỗi ma trận, đánh dấu hai phần tử đầu của đường chéo như một điểm trong mặt phẳng. Các điểm lấp đầy một lục giác có các cạnh thẳng (@fig:delz-hexagon). Các đỉnh của nó là sáu điểm thuộc về các ma trận chéo.

::: figure fig:delz-hexagon {fig=g16-delz-hexagon width=0.7}
Các điểm $(a_{11}, a_{22})$ của $3000$ ma trận Hermite ngẫu nhiên có các trị riêng $3$, $1$, $0$. Các đỉnh của lục giác nằm ở hai phần tử đầu của sáu hoán vị của $(3, 1, 0)$.
:::

Đường chéo là một ánh xạ mômen, và lục giác là một trường hợp của một định lý tổng quát. Hai câu hỏi dẫn dắt chương này. Vì sao ảnh của một ánh xạ mômen như vậy là một đa diện lồi? Đa diện này biết gì về đa tạp?

Câu trả lời thứ nhất là định lý của Atiyah, Guillemin và Sternberg. Với một tác động của xuyến có ánh xạ mômen trên một đa tạp symplectic compact liên thông, ảnh là bao lồi của các giá trị tại các điểm bất động. Ta chứng minh nó từ một dạng chuẩn ở gần mỗi quỹ đạo và một lập luận về các đường ngắn nhất. Từ đó suy ra định lý của Schur và Horn về các đường chéo của các ma trận Hermite.

Câu trả lời thứ hai là đầy đủ nếu xuyến có số chiều bằng một nửa số chiều của đa tạp. Khi đó đa diện xác định đa tạp, dạng của nó và tác động. Delzant đã tìm ra những đa diện nào xuất hiện: tại mỗi đỉnh, các phương của các cạnh lập thành một cơ sở của dàn các điểm nguyên. Ta dựng đa tạp từ đa diện bằng phép rút gọn của Chương 6. Sau đó ta đọc thể tích của nó, đặc trưng Euler của nó và diện tích của các mặt cầu của nó từ một hình vẽ.

## Mục tiêu

Sau chương này bạn có thể:

- viết một tác động của xuyến ở gần một điểm bất động hoặc một quỹ đạo dưới dạng chuẩn, và tìm nón địa phương của ảnh;
- chứng minh rằng ảnh là lồi và các thớ là liên thông;
- tìm các đường chéo có thể có của một ma trận Hermite có các trị riêng cho trước;
- kiểm tra điều kiện về dàn của một đa giác, và dựng một đa tạp toric từ đa giác đó;
- giải thích vì sao đa diện xác định một đa tạp toric;
- đọc thể tích, các số Betti, các diện tích và các số tự giao từ một đa giác, và nổ một điểm bất động bằng cách cắt một góc.

## Kiến thức cần có

Từ cuốn sách này bạn cần các ánh xạ mômen và ảnh của chúng (@sec:momt-image), định lý Darboux đẳng biến (@cor:darb-equivariant), phép rút gọn (@thm:redu-mwm) và các phép nổ (@def:redu-blow-up). @sec:delz-reading còn dùng đối đồng điều de Rham từ G4, cùng với dãy Mayer-Vietoris, công thức Künneth và đối ngẫu Poincaré. G4 phát biểu hai kết quả cuối mà không chứng minh.

Như trước, $\omega(X_H, \cdot) = dH$, xuyến là $T^n = \mathbb{R}^n/\mathbb{Z}^n$, và dòng của $\pi\lvert z\rvert^2$ là $z \mapsto e^{-2\pi it}z$. Với các đơn vị này, một đa diện và đa tạp của nó có cùng thể tích.
