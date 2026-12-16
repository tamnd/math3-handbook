---
title: "Bài toán biên và hàm Green"
source: content/N4-ordinary-differential-equations/07-boundary-value/index.md
source_hash: "459ac196"
translator: agent
reviewed_by: ""
---

Một khẩu pháo bắn từ một điểm cố định và phải trúng một mục tiêu ở một khoảng cách cho trước. Người pháo thủ biết viên đạn xuất phát từ đâu nhưng không biết góc bắn, và tìm góc bắn bằng cách thử: bắn, xem viên đạn rơi ở đâu, rồi chỉnh lại. @fig:bvp-opening làm điều tương tự cho một phương trình vi phân. Mỗi đường cong xuất phát từ cùng một điểm với một hệ số góc khác nhau, và hai trong số các hệ số góc đó trúng điểm đích. Bài toán cố định nghiệm tại hai điểm, chứ không cố định giá trị và hệ số góc của nó tại một điểm, và nó có hai nghiệm.

::: figure fig:bvp-opening {fig=n4-bvp-opening width=1.0}
Phương pháp bắn cho $y'' = \frac32 y^2$ trên $[0, 1]$ với $y(0) = 4$ và $y(1) = 1$. Mỗi đường cong xám là nghiệm của bài toán giá trị ban đầu với $y(0) = 4$ và một hệ số góc $y'(0) = m$. Các hệ số góc $m = -44$, $-40$ và $-4$ kết thúc phía trên đích, và các hệ số góc $-30$, $-20$ và $-12$ kết thúc phía dưới đích. Hệ số góc $m = -8$ cho nghiệm $4/(1 + t)^2$ (nét liền), và hệ số góc $m = -35.86$ cho một nghiệm thứ hai (nét đứt) giảm xuống $-10.69$ trước khi tăng lên tới đích.
:::

Chương này xét các phương trình cấp hai với một điều kiện tại mỗi đầu của một khoảng $[a, b]$. Những bài toán như vậy đến từ các trạng thái dừng: nhiệt độ trong một thanh, hình dạng của một sợi dây hay một dây cáp chịu tải, các mode của một sợi dây dao động. Với một bài toán giá trị ban đầu, Chương 3 cho một nghiệm trên một khoảng nhỏ, và Chương 5 cho một nghiệm trên toàn bộ khoảng với các phương trình tuyến tính. Với một bài toán có hai đầu, không phát biểu nào trong hai phát biểu đó đúng: có thể không có nghiệm, có một nghiệm hoặc nhiều nghiệm, và câu trả lời phụ thuộc vào độ dài của khoảng.

Với các phương trình tuyến tính, câu trả lời là một định lý luân phiên: bài toán có đúng một nghiệm với mọi dữ kiện khi bài toán thuần nhất chỉ có nghiệm không. Khi đó nghiệm là một tích phân của vế phải với một nhân, hàm Green, là đáp ứng của hệ với một nguồn đơn vị tại một điểm. Một nguyên lý cực đại cho dấu của nhân này và các cận cho nghiệm. Các giá trị của một tham số mà với chúng bài toán thuần nhất có nghiệm khác không là các trị riêng, và các hàm riêng $\sin n\pi t$ của chúng dẫn tới chuỗi Fourier. Với các phương trình phi tuyến, hàm Green biến bài toán thành một bài toán điểm bất động, bài toán này có một nghiệm trên các khoảng ngắn. Hai phương pháp số khép lại chương: phương pháp bắn, như trong @fig:bvp-opening, và sai phân hữu hạn, phương pháp cho một hệ tuyến tính ba đường chéo.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán biên hai điểm và các điều kiện của nó, và quyết định bằng một định thức $2 \times 2$ xem một bài toán tuyến tính có đúng một nghiệm không;
- phát biểu và chứng minh định lý luân phiên, và tìm điều kiện trên vế phải khi bài toán thuần nhất có một nghiệm khác không;
- dựng hàm Green từ hai nghiệm, chứng minh rằng nó cho nghiệm, và chỉ ra rằng nó đối xứng với một phương trình ở dạng tự liên hợp;
- chứng minh nguyên lý cực đại và dùng nó để tìm dấu của hàm Green và để so sánh các nghiệm;
- tìm các trị riêng và hàm riêng của $y'' + \lambda y = 0$ với các điều kiện Dirichlet, Neumann và tuần hoàn, và khai triển một hàm theo các hàm riêng;
- chứng minh rằng một bài toán phi tuyến $y'' = f(t, y)$ có đúng một nghiệm khi $L(b - a)^2 < 8$, và giải các bài toán biên bằng phương pháp bắn và bằng sai phân hữu hạn với một cận sai số.

## Kiến thức cần có

Từ Chương 5, bạn cần các nghiệm toàn cục của phương trình tuyến tính (@thm:lvar-global), định thức Wronski (@def:lvar-wronskian) và phép biến thiên hằng số với nhân của nó @eq:lvar-green. Từ Chương 3, bạn cần tính duy nhất của bài toán giá trị ban đầu (@thm:exu-picard-lindelof), từ Chương 4 đạo hàm của một nghiệm theo giá trị ban đầu của nó (@thm:dep-differentiable), và từ Chương 1 phương pháp Runge-Kutta (@alg:foe-rk4). Từ N3, bạn cần định lý điểm bất động Banach (@thm:cmap-banach) và các toán tử tích phân compact (@thm:asc-integral-operator). Từ A1 và A2, bạn cần trị riêng, tích trong và phép khử Gauss.
