---
title: Tính liên thông và liên thông đường
source: content/G1-topology/04-connected-spaces/index.md
source_hash: "7124bdcf"
translator: agent
reviewed_by: ""
---

Một không gian là một khối liền khi nó không là hợp của hai tập mở khác rỗng rời nhau. Một không gian là một khối liền theo nghĩa mạnh hơn khi có một đường đi liên tục nối hai điểm bất kỳ của nó. N3 đã gặp cả hai ý tưởng này cho các không gian mêtric, và đã gặp một không gian có tính chất thứ nhất nhưng không có tính chất thứ hai: đường cong sin của nhà tôpô trong @fig:tcon-opening.

::: figure fig:tcon-opening {fig=g1-tcon-opening width=0.85}
Đường cong sin của nhà tôpô: đồ thị $G$ của $\sin(1/x)$ với $0 < x \le 1$, cùng với đoạn thẳng $J$ từ $(0, -1)$ đến $(0, 1)$. Không gian này liên thông, và nó có hai thành phần liên thông đường, $G$ và $J$.
:::

Chương này đưa các ý tưởng đó sang các không gian tôpô. Các định nghĩa và nhiều chứng minh của N3 chỉ dùng tập mở, nên chúng chuyển sang mà không cần thay đổi gì. Những câu hỏi mới đến cùng những không gian mới. Một tích của vô hạn không gian liên thông là liên thông trong tôpô tích, nhưng không liên thông trong tôpô hộp. Một không gian tách thành các thành phần liên thông, và cũng tách thành các tựa thành phần, và hai cách tách này có thể khác nhau. Một không gian có thể liên thông đường mà vẫn có những điểm tại đó các lân cận nhỏ không liên thông, như trong không gian cái lược. Chương kết thúc với tính liên thông như một công cụ để chứng tỏ hai không gian không đồng phôi.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra tính liên thông của một không gian bằng các tập vừa mở vừa đóng hoặc bằng các ánh xạ vào $\{ 0, 1 \}$, và dùng ảnh, hợp và bao đóng của các tập liên thông;
- chứng minh rằng một tích của các không gian liên thông là liên thông, và tìm một phép tách của $\mathbb{R}^\omega$ trong tôpô hộp;
- tìm các thành phần liên thông, các tựa thành phần và các thành phần liên thông đường của một không gian;
- phân biệt tính liên thông địa phương với tính liên thông, với không gian cái lược làm ví dụ;
- dùng tính liên thông và các điểm cắt để chứng tỏ hai không gian không đồng phôi.

## Kiến thức cần có

Từ N3 bạn cần phép tách, tập liên thông, thành phần liên thông, đường đi và điểm cắt (@def:mcon-separation, @def:mcon-connected, @def:mcon-component, @def:mcon-path-connected, @def:mcon-cut-point), cùng các tập con liên thông của $\mathbb{R}$ (@thm:mcon-intervals) và đường cong sin của nhà tôpô (@prop:mcon-sine-curve). Từ các Chương 1 đến 3 bạn cần tập đóng, bao đóng, cơ sở, ánh xạ liên tục, phép đồng phôi, không gian con, tích và thương (@def:tsp-closed, @def:tsp-closure, @def:tsp-basis, @def:tmap-continuous, @def:tmap-homeomorphism, @def:spq-subspace, @def:spq-product, @def:spq-box, @def:spq-quotient).
