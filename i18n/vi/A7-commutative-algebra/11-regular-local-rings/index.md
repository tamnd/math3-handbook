---
title: "Vành địa phương chính quy"
source: content/A7-commutative-algebra/11-regular-local-rings/index.md
source_hash: "03b43389"
translator: agent
reviewed_by: ""
---

Đường cong lùi $y^2 = x^3$ có một mũi nhọn tại gốc tọa độ và không có mũi nhọn nào tại $(1, 1)$, như @fig:rlr-opening cho thấy trên $\mathbb{R}$. Trên một trường như $\mathbb{F}_5$ không có hình vẽ và không có giới hạn, nhưng phương trình vẫn là phương trình ấy. Mỗi điểm vẫn có vành địa phương của nó. Vành này phân biệt một mũi nhọn với một điểm trơn bằng cách nào?

::: figure fig:rlr-opening {fig=a7-rlr-opening width=0.5}
Các điểm thực của $y^2 = x^3$. Tại điểm trơn $(1, 1)$ đường cong có tiếp tuyến $2(y - 1) = 3(x - 1)$. Tại gốc tọa độ nó có một mũi nhọn, và không một hạng tử tuyến tính nào mô tả được nó.
:::

Câu trả lời là so sánh hai số. Số thứ nhất là chiều Krull của vành địa phương. Số thứ hai là số phần tử sinh ít nhất của iđêan tối đại, và số này có thể lớn hơn. Một vành địa phương là chính quy khi hai số ấy bằng nhau. Các vành địa phương chính quy là miền nguyên, và vành phân bậc liên kết của chúng là vành đa thức. Các ma trận đạo hàm nhận ra chúng.

## Mục tiêu

Sau chương này, bạn có thể:

- tính không gian đối tiếp xúc và chiều nhúng của một vành địa phương từ phần tuyến tính của các phương trình;
- quyết định một vành địa phương có chính quy hay không, và chứng minh rằng các địa phương hóa của $k[x_1, \dots, x_n]$ tại các iđêan tối đại là chính quy;
- chứng minh rằng một vành địa phương chính quy là một miền nguyên, và vành phân bậc liên kết của nó là một vành đa thức;
- dùng hệ tham số chính quy để chuyển sang các vành thương và sang đầy đủ hóa;
- tìm các điểm kỳ dị của một đa tạp từ hạng của ma trận Jacobi, và cho biết tiêu chuẩn này cần những phương trình nào;
- phát biểu thế nào là một vành chính quy, và những sự kiện nào về nó dựa trên định lý Serre.

## Kiến thức cần có

Từ A6 bạn cần bổ đề Nakayama cùng các tập sinh tối tiểu trên một vành địa phương (Chương 12). Từ A5 bạn cần [[formal-derivative|đạo hàm hình thức]] và [[perfect-field|trường hoàn chỉnh]] (Chương 4). Từ cuốn sách này bạn cần [[ring-localization|địa phương hóa]] (Chương 2) và định lý không điểm cùng chiều của các miền afin (Chương 6). Bạn cũng cần tính chất tránh nguyên tố và các định lý Krull về độ cao (Chương 7), và [[adic-completion|đầy đủ hóa]] của một vành địa phương (Chương 8). Chương 9 cung cấp định lý chiều, các [[system-of-parameters|hệ tham số]] và [[associated-graded-ring|vành phân bậc liên kết]]. Các [[discrete-valuation-ring|vành định giá rời rạc]] lấy từ các Mục 10.1 đến 10.3.
