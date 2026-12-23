---
title: "Các dấu khử lẫn nhau"
source: content/G9-differential-topology/04-oriented-intersection/01-oint-opening.md
source_hash: "3dc97071"
translator: agent
reviewed_by: ""
---

Tính chẵn lẻ bỏ mất phần lớn thông tin của một số. Số giao điểm trong @fig:oint-opening là $2$ ở bên trái và $3$ ở bên phải, còn Chương 3 chỉ giữ lại "chẵn" và "lẻ". Qua các ví dụ nhỏ, mục này cho thấy việc thêm dấu cho ta biết thêm điều gì.

## Một đường thẳng và một đường cong

Cho một đường cong đóng $X$ trong mặt phẳng chạy qua các điểm $(x(t), y(t))$, và cho $Z$ là đường thẳng $x = 0$. Giả sử $x'(t) \neq 0$ tại mỗi giao điểm. Gán cho một giao điểm dấu $+1$ nếu $x$ tăng tại đó và dấu $-1$ nếu $x$ giảm. Giữa hai giao điểm kế tiếp nhau dọc theo $X$, hàm $x$ giữ nguyên dấu, nên hai giao điểm đó có dấu khác nhau. Đường cong khép kín, nên các dấu $+1$ và $-1$ xuất hiện với số lần bằng nhau. Với mọi đường cong đóng trong mặt phẳng, tổng là $0$.

Trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$, cho $Z$ là kinh tuyến $x = 0$. Hãy đi dọc theo một đường cong đóng và để $x$ tăng vượt quá $1$ thay vì nhảy về. Bây giờ một giao điểm có dấu $+1$ đưa $x$ vượt qua số nguyên kế tiếp, và một giao điểm có dấu $-1$ đưa $x$ trở lại. Vậy tổng các dấu là số vòng mà đường cong đi theo hướng $x$. Tổng này có thể là một số nguyên bất kỳ, và một chỗ uốn cong không làm nó thay đổi. Tính chẵn lẻ của Chương 3 chỉ là số dư của tổng này theo modulo $2$: nó không phân biệt được một đường cong đi hai vòng với một đường cong không đi vòng nào.

## Ba số nguyên cùng loại

*Một trường vectơ.* Lấy trường $v(z) = z^2$ trên mặt phẳng, trong đó các điểm và các mũi tên đều là số phức. Khi $z$ đi một vòng quanh đường tròn đơn vị, mũi tên $v(z)$ quay hai vòng. Bây giờ đổi trường thành $v(z) = z^2 - \varepsilon$ với $\varepsilon > 0$ nhỏ. Trên đường tròn đơn vị đây là một thay đổi nhỏ, và các mũi tên vẫn quay hai vòng. Không điểm duy nhất đã trở thành hai không điểm $\pm \sqrt{\varepsilon}$, và ở gần mỗi không điểm đó các mũi tên quay một vòng. Với trường $v(x, y) = (x^2 - \varepsilon, y)$, các mũi tên trên đường tròn đơn vị không quay đủ một vòng nào. Lại có hai không điểm, và số vòng quay ở đó là $+1$ và $-1$. Với $\varepsilon < 0$, trường này không có không điểm nào.

*Một ánh xạ.* Ánh xạ $z \mapsto z^2$ của đường tròn đơn vị phủ mỗi điểm hai lần, và cả hai lần đều theo chiều dương. Một ánh xạ chạy tiến, lùi rồi lại tiến thì phủ một số điểm ba lần. Nếu mỗi lần phủ theo chiều âm được tính là $-1$ thì tổng là như nhau với mọi điểm. Tổng này là bậc của ánh xạ.

*Một cặp đường cong.* Nói chung hai đường cong đóng trong không gian không gặp nhau. Nhưng một trong hai đường cong là biên của một đĩa, đĩa này có thể tự cắt, và đường cong kia đi xuyên qua đĩa. Hãy đếm có dấu các lần đi xuyên qua. Mục 4.8 chứng minh rằng tổng không phụ thuộc vào đĩa, và rằng nó là một tích phân trên hai đường cong.

Trong cả ba trường hợp, một phương trình có hữu hạn nghiệm, mỗi nghiệm có một dấu. Khi dữ kiện thay đổi, các nghiệm xuất hiện và biến mất theo từng cặp trái dấu. Vì vậy tổng giữ nguyên. Hai mục tiếp theo làm cho điều này trở nên chính xác với mọi đa tạp.

## Cái giá của các dấu

Muốn có dấu thì cần có định hướng. Trong mặt phẳng ta đã nói "từ trái sang phải", và điều này cần một hướng của $Z$ và một định hướng của mặt phẳng. Hãy di chuyển một giao điểm một vòng dọc theo lõi của một dải Möbius, khi đó trái và phải đổi chỗ cho nhau. Vậy ở đó ta chỉ có tính chẵn lẻ. Có một trường hợp trong đó một số nguyên cùng loại trở lại: tại một không điểm của một trường vectơ trên $M$, điểm và mũi tên nằm trong cùng một không gian tiếp xúc $T_pM$. Việc đổi định hướng làm thay đổi cả hai, và dấu giữ nguyên. Đó là lý do @thm:oint-poincare-hopf dưới đây đúng với mọi đa tạp đóng, dù có định hướng hay không.

::: check chk:oint-opening
1. Một đường cong đóng trong mặt phẳng bỏ đi gốc tọa độ cắt nửa dương của trục $x$ năm lần, bốn lần đi lên và một lần đi xuống. Đường cong đi vòng quanh gốc tọa độ bao nhiêu lần?
2. Tính chẵn lẻ của Chương 3 có phân biệt được các trường $z^2$ và $(x^2, y)$ ở gần $0$ không? Số vòng quay có phân biệt được chúng không?
3. Trường $z^2 - \varepsilon$ có hai không điểm với mỗi $\varepsilon \neq 0$ nhỏ, dương hay âm. Trường $(x^2 - \varepsilon, y)$ không có không điểm nào khi $\varepsilon < 0$. Tại sao điều này không mâu thuẫn với một phép đếm không thay đổi?
:::
