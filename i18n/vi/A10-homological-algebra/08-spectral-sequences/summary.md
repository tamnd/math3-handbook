---
title: "Tóm tắt"
source: content/A10-homological-algebra/08-spectral-sequences/summary.md
source_hash: "60293f7f"
translator: agent
reviewed_by: ""
---

- Một dãy phổ là một danh sách các trang $E_r$. Vi phân $d_r$ đi từ $(p, q)$ đến $(p + r, q - r + 1)$, và $E_{r+1}$ là đối đồng điều của $E_r$ (@def:spsq-spectral-sequence).
- Mọi trang là thương con của trang đầu tiên. Các đối chu trình $Z_r$ co lại, và các đối bờ $B_r$ lớn lên (@prop:spsq-cycles-boundaries). Ở góc phần tư thứ nhất, mỗi vị trí không đổi từ một trang nào đó trở đi (@prop:spsq-first-quadrant).
- Các dãy khớp dài của một phức có lọc lập thành một cặp khớp. Các cặp dẫn xuất của nó cho các trang (@thm:spsq-derived-couple), và có một công thức cho mỗi trang (@prop:spsq-explicit).
- Trên một trường, một phép khử với một cơ sở có thứ tự tìm ra mọi trang (@prop:spsq-adapted, @alg:spsq-pages).
- $E_2^{p,q} \Rightarrow H^{p+q}$ nói rằng trang giới hạn có các tầng của một bộ lọc hữu hạn của $H$ (@def:spsq-convergence). Các cấu xạ cạnh là $E_2^{n,0} \to H^n \to E_2^{0,n}$ (@prop:spsq-edge).
- Một cấu xạ là đẳng cấu trên một trang thì là đẳng cấu trên các giới hạn, nếu nó tương thích với các cấu xạ của các giới hạn (@thm:spsq-mapping).
- Góc thấp cho dãy khớp năm số hạng (@thm:spsq-five-term). Hai hàng cho một dãy khớp dài (@prop:spsq-two-rows), và hai cột cho các dãy khớp ngắn (@prop:spsq-two-columns).
- Trang giới hạn chỉ xác định giới hạn sai khác các mở rộng (@ex:spsq-extension). Trên một trường, hoặc với các tầng hữu hạn có cấp nguyên tố cùng nhau, giới hạn là tổng trực tiếp của các tầng (@prop:spsq-no-extension).
- Khi có tích, $d_r$ tuân theo quy tắc dấu @eq:spsq-leibniz, và một giá trị có thể xác định mọi giá trị khác (@ex:spsq-leibniz). Trang giới hạn có thể che giấu các tích (@ex:spsq-two-rings).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_r^{p,q}$ | số hạng của trang $r$ của một dãy phổ tại vị trí $(p, q)$ | @sec:spsq-pages |
| $d_r$ | vi phân của trang $r$ của một dãy phổ, có song bậc $(r, 1 - r)$ | @sec:spsq-pages |
| $Z_r^{p,q}$ | vật con của trang đầu tiên tại $(p, q)$ sống đến trang $r$ | @sec:spsq-pages |
| $B_r^{p,q}$ | vật con của trang đầu tiên tại $(p, q)$ là đối bờ trước trang $r$ | @sec:spsq-pages |
| $E_\infty^{p,q}$ | số hạng của trang giới hạn của một dãy phổ tại vị trí $(p, q)$ | @sec:spsq-pages |
| $F^pH^n$ | bước $p$ của bộ lọc giảm trên giới hạn $H^n$ của một dãy phổ | @sec:spsq-convergence |
| $E_2^{p,q} \Rightarrow H^{p+q}$ | sự hội tụ của một dãy phổ đến giới hạn của nó | @sec:spsq-convergence |
