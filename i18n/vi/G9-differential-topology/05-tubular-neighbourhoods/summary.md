---
title: "Tóm tắt"
source: content/G9-differential-topology/05-tubular-neighbourhoods/summary.md
source_hash: "e9caa3f9"
translator: agent
reviewed_by: ""
---

- Mỗi đa tạp con $S$ của $M$, nếu là một tập con đóng, đều có một ống: phân thớ pháp vi phôi với một lân cận mở của $S$, với $S$ là lát cắt không (@thm:tubn-tubular). Với $M$ và $S$ compact, phân thớ pháp tầm thường khi và chỉ khi $S$ là nghịch ảnh của một giá trị chính quy của một ánh xạ $M \to S^k$ (@prop:tubn-framed).
- Một phép đẳng luân của một đa tạp con compact mở rộng được thành một phép đẳng luân của không gian bao quanh có giá compact (@thm:tubn-isotopy-extension). Vậy các đa tạp con compact đẳng luân với nhau có các phần bù vi phôi với nhau (@cor:tubn-complements). Với các đa tạp con không compact, và với các họ chỉ liên tục, điều này sai (@ex:tubn-long-knot, @ex:tubn-pulled-knot).
- Hai ống của một đa tạp con compact sai khác một phép đẳng luân của không gian bao quanh và một đẳng cấu của phân thớ pháp (@thm:tubn-uniqueness).
- Biên của một đa tạp có một vành cổ (@thm:tubn-collar). Các đa tạp được dán theo biên có một cấu trúc trơn duy nhất sai khác một vi phôi (@prop:tubn-gluing), và các ánh xạ dán đẳng luân với nhau cho các kết quả vi phôi với nhau (@prop:tubn-isotopic-gluing).
- Trong một đa tạp liên thông, hai đĩa đóng nhúng có cùng số chiều với đa tạp biến được thành nhau bằng một phép đẳng luân của không gian bao quanh. Trong trường hợp có định hướng, ta cần thêm điều kiện là cả hai bảo toàn hoặc cả hai đảo ngược định hướng (@thm:tubn-disc).
- Tổng liên thông của các đa tạp liên thông có định hướng, có số chiều $n \geq 2$, được xác định tốt, có tính giao hoán và tính kết hợp, với phần tử trung hòa $S^n$ (@def:tubn-connected-sum, @thm:tubn-connected-sum). Với các đa tạp đóng, đối đồng điều ở các bậc nằm giữa $0$ và $n$ là tổng trực tiếp (@prop:tubn-sum-homology).
- Có thể làm tròn các góc của một tích, và kết quả là duy nhất sai khác một vi phôi (@prop:tubn-corners).
- Một phép ngập riêng lên một đa tạp liên thông là một phân thớ trơn. Nếu có biên thì hạn chế của ánh xạ trên biên cũng phải là một phép ngập (@thm:tubn-ehresmann).
- Tầm với $\tau$ của một đa tạp con compact của $\mathbb{R}^n$ là bán kính không đổi lớn nhất của một ống tạo bởi các đĩa pháp. Nó là cận dưới đúng của các số $\varrho(x, y)$ (@thm:tubn-reach), và là số nhỏ nhất trong hai số $1/\kappa$ và $\beta/2$, với độ cong lớn nhất $\kappa$ và chỗ thắt ngắn nhất $\beta$ (@prop:tubn-bottleneck).
- Một mẫu gồm các điểm cùng với các không gian tiếp xúc cho một cận trên của tầm với (@alg:tubn-reach). Tích phân số của một trường đã được cắt cho một phép đẳng luân của không gian bao quanh bằng số (@alg:tubn-flow).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{D}_c\nu_S$ | các vectơ pháp tuyến của $S$ có độ dài không vượt quá $c$ | @sec:tubn-tubes |
| $X_1 \cup_\varphi X_2$ | đa tạp thu được khi dán hai đa tạp dọc theo một phần của biên của chúng bằng một vi phôi | @sec:tubn-gluing |
| $D(X)$ | đa tạp nhân đôi của một đa tạp $X$ có biên | @sec:tubn-gluing |
| $M \# N$ | tổng liên thông của hai đa tạp liên thông có định hướng, có cùng số chiều | @sec:tubn-discs |
| $\tau$ | tầm với của một đa tạp con của một không gian Euclid | @sec:tubn-computing |
| $\varrho(x, y)$ | bán kính của đường tròn đi qua $y$ và tiếp xúc với không gian tiếp xúc tại $x$ | @sec:tubn-computing |
