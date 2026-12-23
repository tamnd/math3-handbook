---
title: Cấu trúc gán nhãn và công thức mũ
source: content/D2-combinatorics/08-labelled-structures/index.md
source_hash: "e9829435"
translator: agent
reviewed_by: ""
---

Một đồ thị trên các đỉnh 1, 2, 3, 4 là một tập các đồ thị liên thông, mỗi đồ thị trên một phần của một cách chia các nhãn. Trong 64 đồ thị trên bốn nhãn này, 38 đồ thị liên thông, và @fig:lbl-opening vẽ tất cả chúng. Số 38 không cần một danh sách. Hàm sinh mũ của mọi đồ thị dễ viết ra, và lôgarit của nó là hàm sinh mũ của các đồ thị liên thông.

::: figure fig:lbl-opening {fig=d2-lbl-opening width=1.0}
38 đồ thị liên thông trên các nhãn 1 đến 4, với đỉnh 1 ở góc trên bên trái và các nhãn theo chiều kim đồng hồ. Chúng được nhóm theo hình dạng, và mỗi hình dạng có màu riêng: 12 đường đi, 4 hình sao, 3 chu trình, 12 tam giác có đuôi, 6 chu trình có một dây cung và 1 đồ thị đầy đủ.
:::

Chương này dựng lại từ điển của Chương 7 cho các đối tượng gán nhãn. Tích của hai đối tượng gán nhãn chia các nhãn cho nhau, và phép toán của nó là tích các hàm sinh mũ mà D1 đã tìm ra. Phép dựng tập hợp trở thành hàm mũ, và phép dựng chu trình trở thành lôgarit, không cần các hiệu chỉnh nào mà Chương 7 cần cho các đối tượng lặp lại. Khi đó công thức mũ nói rằng một đối tượng gồm các phần liên thông có chuỗi $\exp C(x)$.

Với từ điển này, các hoán vị, phân hoạch tập hợp, phép đối hợp, hoán vị không điểm bất động, cây có gốc gán nhãn và ánh xạ của một tập hữu hạn đều có một chuỗi viết trên một dòng. Các số Stirling của cả hai loại đến từ một chuỗi hai biến, và công thức Dobiński cho các số Bell, mà D1 để lại làm bài tập, được suy ra. Chương kết thúc với các hoán vị luân phiên, có chuỗi là $\sec x + \tan x$, như D. André đã tìm ra năm 1879.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả một lớp gán nhãn bằng tích gán nhãn và các phép dựng dãy, tập hợp và chu trình, và viết hàm sinh mũ của nó;
- dùng công thức mũ để chuyển giữa một lớp và các đối tượng liên thông của nó, và đếm các đồ thị gán nhãn liên thông;
- đếm các hoán vị theo độ dài chu trình và các phân hoạch tập hợp theo kích thước khối, và dùng chuỗi hai biến của các số Stirling;
- chứng minh công thức Dobiński cho các số Bell;
- viết phương trình $T = x \exp T$ của các cây có gốc gán nhãn, và đếm các ánh xạ từ một tập hữu hạn vào chính nó theo các chu trình cây của chúng;
- đếm các hoán vị luân phiên bằng bảng boustrophedon, và chứng minh định lý André.

## Kiến thức cần có

Từ D1 bạn cần [[exponential-generating-function|các hàm sinh mũ]] và tích của chúng (Chương 7), [[stirling-second-kind|các số Stirling]] cả hai loại, [[bell-number|các số Bell]] và [[cycle-decomposition|phân tích chu trình]] của một hoán vị (Chương 8). Bạn cũng cần [[connected-graph|các đồ thị liên thông]] (Chương 10) và [[rooted-tree|cây có gốc]] cùng công thức Cayley (Chương 11). Từ Chương 7 bạn cần [[combinatorial-class|các lớp tổ hợp]], các phép dựng và hàm mũ và lôgarit hình thức của @lem:smb-exp-log.
