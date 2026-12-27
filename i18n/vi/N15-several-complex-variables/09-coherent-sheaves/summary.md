---
title: "Tóm tắt"
source: content/N15-several-complex-variables/09-coherent-sheaves/summary.md
source_hash: "f10cabb8"
translator: agent
reviewed_by: ""
---

- Một bó các môđun là mạch lạc nếu nó có hữu hạn phần tử sinh ở gần mỗi điểm và nếu các quan hệ giữa hữu hạn lát cắt cũng có tính chất này (@def:ochr-coherent). Các phần tử sinh tại một điểm cũng sinh ra bó ở gần điểm đó (@lem:ochr-near).
- Bó $\mathcal{O}$ và các lũy thừa $\mathcal{O}^p$ của nó mạch lạc (@thm:ochr-oka). Chứng minh chia cho các đa thức Weierstrass và giải một hệ tuyến tính với số biến giảm đi một.
- Nếu hai trong ba bó của một dãy khớp ngắn mạch lạc, thì bó thứ ba cũng mạch lạc (@thm:ochr-serre). Các hạt nhân, ảnh, đối hạt nhân, tổng, giao, tích tensor, $\mathcal{H}om$, linh hóa tử và $(\mathcal{F} : g)$ đều mạch lạc (@cor:ochr-calculus).
- Giá của một bó mạch lạc là một tập giải tích (@prop:ochr-support). Ở ngoài một tập giải tích không có điểm trong, bó này tự do địa phương (@prop:ochr-free).
- Bó iđêan của một tập giải tích là mạch lạc (@thm:ochr-cartan). Vậy các điểm kỳ dị tạo thành một tập giải tích có số chiều nhỏ hơn (@thm:ochr-singular).
- Một không gian phức có các mô hình địa phương với các vành $\mathcal{O}/\mathcal{I}$, và các phần tử lũy linh được cho phép (@def:ochr-space).
- Ảnh trực tiếp của các bó mạch lạc qua các ánh xạ hữu hạn là mạch lạc, và các thớ của các ảnh này là các tích lấy theo thớ của ánh xạ (@thm:ochr-finite). Số điểm của một thớ, kể cả bội, không đổi khi và chỉ khi ảnh trực tiếp của $\mathcal{O}_X$ tự do địa phương (@prop:ochr-count).
- Ở gần mỗi điểm, một bó mạch lạc có một giải thức tự do với độ dài nhiều nhất là $n$ (@thm:ochr-syzygies, @cor:ochr-resolution).
- Hai định lý được phát biểu không kèm chứng minh: @thm:ochr-grauert và @thm:ochr-cartan-serre.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{R}(s_1, \dots, s_p)$ | bó các quan hệ giữa các lát cắt $s_1, \dots, s_p$ | @sec:ochr-coherent |
| $(\mathcal{F} : g)$ | bó các lát cắt $s$ với $gs \in \mathcal{F}$ | @sec:ochr-calculus |
| $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ | bó các đồng cấu từ $\mathcal{F}$ vào $\mathcal{G}$ | @sec:ochr-calculus |
| $\operatorname{Ann}(\mathcal{F})$ | bó các hàm linh hóa $\mathcal{F}$ | @sec:ochr-calculus |
| $\mathcal{F}(x)$ | thớ $\mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$ của bó $\mathcal{F}$ tại $x$ | @sec:ochr-calculus |
| $\mathcal{I}_A$ | bó iđêan của tập giải tích $A$ | @sec:ochr-cartan |
| $V(\mathcal{I})$ | tập không điểm của bó iđêan $\mathcal{I}$ | @sec:ochr-cartan |
| $F^{\#}$ | đồng cấu $\mathcal{O}_Y \to F_\ast\mathcal{O}_X$ của một ánh xạ chỉnh hình $F$ | @sec:ochr-spaces |
| $F_\ast\mathcal{F}$ | ảnh trực tiếp của $\mathcal{F}$ qua $F$ | @sec:ochr-finite |
| $\nu(y)$ | số điểm của thớ trên $y$, kể cả bội | @sec:ochr-finite |
| $R^qF_\ast\mathcal{F}$ | bó của đối đồng điều trên các tập $F^{-1}(V)$ | @sec:ochr-grauert |
