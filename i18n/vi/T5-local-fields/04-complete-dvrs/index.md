---
title: "Vành định giá rời rạc đầy đủ"
source: content/T5-local-fields/04-complete-dvrs/index.md
source_hash: "3b1b588b"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}_5$, khi nâng $6$ lên lũy thừa bậc năm nhiều lần liên tiếp, mỗi số nhận được gần $1$ hơn số đứng trước. @fig:lcdv-opening cho thấy các số $1$, $6$, $6^5$, $6^{25}$, $6^{125}$ trong các đĩa quanh $1$ của $\mathbb{Z}_5$.

::: figure fig:lcdv-opening {fig=t5-lcdv-opening width=0.95}
Các đĩa $1 + 5^n\mathbb{Z}_5$ với $n = 0, \dots, 5$, vẽ thành các khung lồng nhau. Số $6^{5^n}$ nằm trong đĩa mức $n + 1$ và không nằm trong đĩa tiếp theo, với $n = 0, 1, 2, 3$.
:::

Phép nâng lên lũy thừa bậc $p$ tác động lên các mức giống như phép nhân với $p$. Đây chính là điều mà một lôgarit sẽ làm: nó biến nhóm các phần tử khả nghịch gần $1$ thành một nhóm cộng. Ta xây dựng lôgarit này, và nhờ nó tìm được cấu trúc của nhóm $K^\times$ cho mọi trường địa phương có đặc số $0$. Trong đặc số $p$ không có lôgarit, và nhóm này có cấu trúc khác.

Chủ đề thứ hai là việc chọn các chữ số. Các chữ số thông thường $0, 1, \dots, p - 1$ của $\mathbb{Z}_p$ không bảo toàn tổng và cũng không bảo toàn tích. Có đúng một cách chọn tốt hơn, bảo toàn tích. Nếu $K$ và trường thặng dư của nó có cùng đặc số, ta có thể chọn các chữ số bảo toàn cả hai, và khi đó $K$ là một trường các chuỗi Laurent.

## Mục tiêu

Sau chương này bạn có thể:

- nâng các phần tử sinh của một môđun modulo $\pi$ thành các phần tử sinh của môđun đó, và giải thích vì sao cần tính đầy đủ;
- tính đại diện Teichmüller của một phần tử của một trường hữu hạn, và tìm một trường các đại diện khi $K$ và $k$ có cùng đặc số;
- mô tả các nhóm $U_K^{(n)}$ và tác động của lũy thừa bậc $p$ lên chúng;
- tính lôgarit và hàm mũ $p$-adic với số chữ số đúng đã được chứng minh;
- viết $K^\times$ thành tích của các nhóm đã biết, trong cả hai loại đặc số, và đếm các lớp modulo các lũy thừa bậc $m$;
- liệt kê mọi trường địa phương.

## Kiến thức cần có

Từ Chương 1, bạn cần [[valuation-ring|vành định giá]] $\mathcal{O}_K$ và trường thặng dư $k$ của nó. Từ Chương 2, bạn cần các chuỗi (@prop:lcmp-series), khai triển theo một [[uniformizer|phần tử đơn trị hóa]] (@thm:lcmp-expansion) và các nhóm $U_K^{(n)}$ (@eq:lcmp-unit-groups). Từ Chương 3, bạn cần phương pháp Newton (@prop:lhen-newton), các căn của đơn vị có cấp nguyên tố cùng nhau với $p$ (@prop:lhen-roots-of-unity), và kết quả nói rằng các phần tử gần $1$ là lũy thừa bậc $m$ (@prop:lhen-powers). Từ A4, bạn cần cấu trúc của các môđun hữu hạn sinh trên một miền iđêan chính (@cor:snf-torsion-split).

Trong chương này, $K$ là một trường đầy đủ đối với một định giá rời rạc, trừ khi ta nói khác. Ta viết $v_K$ cho định giá chuẩn hóa, $\pi$ cho một phần tử đơn trị hóa và $k = \mathcal{O}_K/\pi\mathcal{O}_K$. Nếu $k$ có đặc số $p > 0$ thì $e_K = v_K(p)$ là *chỉ số phân nhánh tuyệt đối*. Nó là một số nguyên dương nếu $K$ có đặc số $0$, và là $\infty$ nếu $K$ có đặc số $p$. Đối với $\mathbb{Q}_p$, chỉ số này bằng $1$. Như trong Chương 2, một trường địa phương có trường thặng dư hữu hạn, và $q$ là số phần tử của trường thặng dư đó.
