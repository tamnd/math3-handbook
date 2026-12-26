---
title: Phạm trù monoidal từ không gian vectơ, tập hợp và hàm tử
source: content/F14-monoidal-categories/01-monoidal-categories/index.md
source_hash: "9642b97a"
translator: agent
reviewed_by: ""
---

Một tích của ba nhân tử cần có dấu ngoặc, và hai cách đặt dấu ngoặc cho hai tập khác nhau (@fig:mnct-brackets). Ta dời các dấu ngoặc bằng một song ánh rồi quên nó đi. Khi nào thì có thể yên tâm quên đi?

::: figure fig:mnct-brackets {fig=f14-mnct-brackets width=0.9}
Hai cách đặt dấu ngoặc cho một tích của ba tập, vẽ thành cây, và tác động của chúng lên một phần tử. Bên trái, $x$ và $y$ được ghép trước, còn bên phải là $y$ và $z$. Phép kết hợp $\alpha$ gửi $((x, y), z)$ tới $(x, (y, z))$.
:::

Tập sách này nghiên cứu các phạm trù trong đó có thể nhân các vật với nhau: tập hợp, không gian vectơ, biểu diễn của một nhóm, hàm tử. Tích chỉ có tính kết hợp sai khác các đẳng cấu, và các đẳng cấu này là một phần của dữ liệu. Định nghĩa trong F6 đòi hỏi chúng thỏa mãn hai đẳng thức, ngũ giác và tam giác.

Hai đẳng thức có đủ không? @sec:mnct-unit chứng minh từ hai đẳng thức này rằng $\lambda_I = \rho_I$, và @sec:mnct-scalars suy ra rằng các tự đồng cấu của $I$ giao hoán. Điều này giải thích cùng một lúc vì sao các ánh xạ tuyến tính $K \to K$ giao hoán và vì sao các tự đồng cấu tự nhiên của hàm tử đồng nhất giao hoán.

@sec:mnct-functors và @sec:mnct-equivalence so sánh các phạm trù monoidal bằng các hàm tử, các cặp liên hợp và các tương đương. @sec:mnct-cocycle lấy các không gian vectơ phân bậc theo một nhóm và nhân phép kết hợp với các vô hướng. Ngay với nhóm có hai phần tử đã xuất hiện một dấu mà không cách thay đổi tích nào bỏ đi được. Một chương trình Go `cocycle` kiểm tra ngũ giác cho các vô hướng như thế.

## Mục tiêu

Sau chương này, bạn có thể:

- viết ra phép kết hợp và các phép đơn vị trong mười một ví dụ;
- chứng minh các đẳng thức về vật đơn vị từ ngũ giác và tam giác;
- chứng minh rằng các vô hướng của một phạm trù monoidal giao hoán;
- kiểm tra rằng một hàm tử là monoidal lỏng, đối lỏng hay mạnh, và hợp thành các hàm tử như thế;
- chuyển một cấu trúc monoidal dọc theo một phép liên hợp và dọc theo một tương đương;
- dựng một phạm trù monoidal từ một 3-đối chu trình, và chứng minh rằng không thể bỏ một dấu trong phép kết hợp của nó.

## Kiến thức cần có

Bạn cần từ F6 các định nghĩa về [[monoidal-category|phạm trù monoidal]] (@def:mcc-monoidal) và về [[monoidal-functor|hàm tử monoidal]] (@def:mcc-monoidal-functor), [[natural-transformation|các phép biến đổi tự nhiên]] (@def:fnt-natural), [[adjunction|các phép liên hợp]] cùng đơn vị và đối đơn vị của chúng (@thm:adj-unit-counit) và [[equivalence-of-categories|các tương đương]] (@thm:eqv-criterion). Các ví dụ dùng [[tensor-product|tích tensor]] của các không gian vectơ (@thm:tp-universal), [[tensor-product-modules|tích tensor của các môđun]] (@thm:tnsm-universal), [[bimodule|song môđun]] (@def:lmod-bimodule) và [[group-representation|biểu diễn]] (@def:rgal-representation).
