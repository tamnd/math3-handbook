---
title: "Đối xứng và định lý Noether"
source: content/C8-classical-mechanics/05-symmetry-noether/index.md
source_hash: "985e72b5"
translator: agent
reviewed_by: ""
---

Một điểm chuyển động trong một trường lực không thay đổi khi bạn tịnh tiến cả trường dọc theo trục $z$. Khi đó $mz'$, thành phần theo $z$ của động lượng, giữ giá trị của nó trên mọi chuyển động. Nếu trường không thay đổi dưới các phép quay quanh trục $z$, thì mômen động lượng quanh trục này không đổi. @fig:symn-opening cho thấy cả hai.

::: figure fig:symn-opening {fig=c8-symn-opening width=1.0}
(a) Một trường có thế năng chỉ phụ thuộc vào $x$, được vẽ bằng các đường mức của nó. Nó không thay đổi dưới các phép tịnh tiến dọc theo $z$, và $mz'$ như nhau tại mọi điểm của chuyển động. (b) Một trường không thay đổi dưới các phép quay quanh gốc tọa độ. Ở đây mômen động lượng $M$ không đổi. Các chấm là các điểm xuất phát.
:::

Chương 1 đã chứng minh từng định luật như vậy, mỗi định luật bằng một phép tính riêng. Chương này có một định lý cho tất cả chúng. Emmy Noether công bố nó năm 1918. Nếu một nhóm một tham số các ánh xạ của không gian cấu hình giữ nguyên Lagrangian, thì một hàm nào đó trên $TQ$ không đổi dọc theo mọi chuyển động. Định lý cho một công thức của hàm đó. Với một nhóm lớn hơn, các hằng số ghép lại thành một ánh xạ, là ánh xạ động lượng.

Một hằng số của chuyển động không chỉ là một phép kiểm tra cho một tính toán. Nó bỏ đi một bậc tự do. Con lắc cầu có hai tọa độ, và sau khi ta dùng đối xứng của nó, nó là một bài toán trên một đường thẳng. Chương này cũng chỉ ra các giới hạn của phương pháp. Một số đối xứng của các phương trình cho các quy luật tỉ lệ thay cho các hằng số. Và không đối xứng nào của không gian cho vectơ Runge-Lenz.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các tọa độ cyclic của một Lagrangian, và chọn các tọa độ để một tọa độ trở thành cyclic;
- nâng một ánh xạ của $Q$ lên $TQ$, và quyết định xem nó có là một đối xứng của một hệ Lagrangian hay không;
- phát biểu và chứng minh định lý Noether, và tính tích phân của một đối xứng đã cho;
- tính ánh xạ động lượng của một tác động nhóm, và giải thích vì sao nó là mômen động lượng đối với nhóm các phép quay;
- liệt kê mười tích phân của $N$ điểm, và nói giả thiết nào cho từng tích phân;
- nhìn năng lượng như tích phân của các phép tịnh tiến thời gian;
- rút gọn một hệ theo một tọa độ cyclic bằng hàm Routh;
- tìm cách chu kỳ thay đổi theo kích thước của một quỹ đạo, và dùng định lý virial.

## Kiến thức cần có

Từ G4 bạn cần [[tangent-bundle|phân thớ tiếp xúc]] (@def:tgt-tangent-bundle), quy tắc dây chuyền (@thm:tgt-chain-rule), các dòng (@thm:vff-integral-curves), và Chương 12: [[smooth-group-action|các tác động trơn]] (@def:lgp-smooth-action), các nhóm con một tham số (@def:lgp-one-parameter-subgroup), ánh xạ mũ (@thm:lgp-exponential) và đại số của $SO(3)$ (@prop:lgp-so3-cross). Từ N4 bạn cần [[first-integral|các tích phân đầu]] (@def:exu-first-integral) và phương pháp Runge-Kutta (@alg:foe-rk4). Từ tập này bạn cần động lượng, mômen động lượng và bài toán Kepler của Chương 1, và Chương 2: các hệ Lagrangian (@def:lagm-lagrangian-system), hàm năng lượng (@def:lagm-energy-function) và các hệ quy chiếu quay (@prop:lagm-rotating-frame). Bạn có thể đọc chương này trước hoặc sau Chương 3.
