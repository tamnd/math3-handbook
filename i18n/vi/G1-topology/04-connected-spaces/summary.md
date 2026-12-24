---
title: Tóm tắt
source: content/G1-topology/04-connected-spaces/summary.md
source_hash: "59be003c"
translator: agent
reviewed_by: ""
---

- Một không gian là liên thông khi không có hai tập mở rời nhau khác rỗng nào tách nó ra (@def:tcon-connected). Một cách tương đương, các tập vừa mở vừa đóng duy nhất của nó là $\varnothing$ và chính không gian, và mỗi ánh xạ liên tục vào $\{ 0, 1 \}$ là hằng (@prop:tcon-clopen).
- Các ánh xạ liên tục đưa tập liên thông thành tập liên thông (@thm:tcon-image). Các tập liên thông có một điểm chung hoặc tạo thành một chuỗi có hợp liên thông (@thm:tcon-union), và mỗi tập nằm giữa một tập liên thông và bao đóng của nó là liên thông (@thm:tcon-closure). Thương của các không gian liên thông là liên thông.
- Mỗi tích của các không gian liên thông là liên thông trong tôpô tích (@thm:tcon-products). Không gian $\mathbb{R}^\omega$ với tôpô hộp không liên thông (@prop:tcon-box).
- Các thành phần liên thông là các tập liên thông lớn nhất (@def:tcon-component). Chúng đóng và tạo thành một phân hoạch của không gian (@prop:tcon-components-partition). Các tựa thành phần là các giao của các tập vừa mở vừa đóng (@def:tcon-quasi-component), và mỗi thành phần liên thông nằm trong một tựa thành phần, đôi khi là một tập con thực sự (@prop:tcon-quasi).
- Một không gian liên thông đường là liên thông (@def:tcon-path-connected, @thm:tcon-paths). Các thành phần liên thông đường là các lớp của quan hệ “một đường đi nối $x$ với $y$” (@def:tcon-path-component). Không gian cái lược là liên thông đường, còn không gian cái lược bị xóa là liên thông nhưng không liên thông đường (@prop:tcon-comb).
- Tính liên thông địa phương và tính liên thông đường địa phương đòi hỏi có các tập mở liên thông nhỏ quanh mỗi điểm (@def:tcon-locally-connected, @def:tcon-locally-path-connected). Trong một không gian như vậy, các thành phần liên thông của các tập mở là mở, và trong một không gian liên thông đường địa phương chúng trùng với các thành phần liên thông đường (@thm:tcon-open-path-connected).
- Các điểm cắt và các thành phần liên thông còn lại sau khi ta bỏ đi các điểm giúp phân biệt các không gian. Không có tập mở khác rỗng nào của $\mathbb{R}$ đồng phôi với một tập mở của $\mathbb{R}^n$ với $n \ge 2$ (@prop:tcon-r-r2).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(x)$ | thành phần liên thông của $x$ | @sec:tcon-components |
| $Q(x)$ | tựa thành phần của $x$ | @sec:tcon-components |
| $x \simeq y$ | một đường đi nối $x$ với $y$ | @sec:tcon-paths |
