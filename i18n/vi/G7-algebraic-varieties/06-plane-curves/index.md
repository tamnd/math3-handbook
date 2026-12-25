---
title: "Đường cong phẳng và các điểm kỳ dị của chúng"
source: content/G7-algebraic-varieties/06-plane-curves/index.md
source_hash: "dec04719"
translator: agent
reviewed_by: ""
---


Sáu đường cong bậc $3$ và $4$ được vẽ trong @fig:pcrv-opening, mỗi đường có một điểm được đánh dấu. Tại điểm thứ nhất đường cong tự cắt nó, tại điểm thứ ba nó có một chỗ gãy, và tại điểm thứ tư hai phần của nó chạm nhau. Đường cong cuối cùng trông trơn, nhưng cả hai đạo hàm riêng của phương trình của nó đều triệt tiêu tại điểm được đánh dấu. Làm thế nào ta phân biệt được những điểm như vậy mà không cần hình vẽ, trên bất kỳ trường nào?

::: figure fig:pcrv-opening {fig=g7-pcrv-opening width=0.95}
Các điểm thực của sáu đường cong. Mỗi đường kỳ dị tại điểm được đánh dấu, là gốc tọa độ. Phương trình của chúng là $y^2 = x^3 + x^2$, $y^2 = x^3 - x^2$ và $y^2 = x^3$ ở hàng thứ nhất, và $y^2 - y^3 = x^4$, $(x^2 + y^2)^2 + 3x^2y = y^3$ và $y^3 = x^4$ ở hàng thứ hai.
:::

Công cụ thứ nhất rất đơn giản. Dời điểm về gốc tọa độ và chỉ giữ các số hạng có bậc thấp nhất. Với $y^2 = x^3 + x^2$ các số hạng này là $y^2 - x^2 = (y - x)(y + x)$. Bậc $2$ là bội của điểm, và hai nhân tử là các tiếp tuyến của nó.

Các số hạng thấp nhất không tách được đường cong thứ ba khỏi đường cong thứ tư: cả hai đều có số hạng $y^2$. Ở đó ta bổ sung thành bình phương, như với một phương trình bậc hai, nhưng với các hệ số là chuỗi lũy thừa. Nếu đặc số khác $2$ thì mọi điểm kép trông giống như gốc tọa độ trên $y^2 = x^{n + 1}$ với đúng một $n$, hoặc nó nằm trên một thành phần được đếm hai lần.

Định thức của các đạo hàm cấp hai tìm ra những điểm mà tiếp tuyến khớp quá tốt. Với một điểm như vậy ta đưa mọi đường bậc ba trơn về dạng $y^2 = x^3 + ax + b$, nếu đặc số khác $2$ và $3$. Cuối chương ta đếm các đường cong bậc $d$ có bội cho trước tại các điểm cho trước.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm bội và các tiếp tuyến của một đường cong phẳng tại một điểm, kể cả ở vô cực;
- tính cấp của một hàm tại một điểm trơn của một đường cong;
- quyết định kiểu $A_n$ của một điểm kép bằng cách bổ sung thành bình phương với các chuỗi lũy thừa;
- tìm các điểm uốn của một đường cong bằng Hesse của nó, và nói khi nào phương pháp này thất bại;
- đưa một đường bậc ba bất khả quy về dạng chuẩn và đọc ra nó trơn, có điểm nút hay có điểm lùi;
- đếm số điều kiện mà các điểm có bội đặt lên các đường cong bậc $d$.

## Kiến thức cần có

Từ cuốn sách này bạn cần không gian xạ ảnh với các phép đổi tọa độ của nó (Chương 2), vành địa phương của một điểm và các đa tạp hữu tỉ (Chương 3), số chiều (Chương 4) và các điểm trơn (Chương 5).

Từ A7 bạn cần [[adic-completion|đầy đủ hóa]] của một vành với bổ đề Hensel (Chương 8), [[discrete-valuation-ring|các vành định giá rời rạc]] (Chương 10) và [[regular-local-ring|các vành địa phương chính quy]] (Chương 11). Cho một chứng minh thứ hai bạn cần [[local-multiplicity|bội của một vành địa phương]] (Chương 9).
