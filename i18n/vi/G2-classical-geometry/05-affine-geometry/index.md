---
title: Hình học afin
source: content/G2-classical-geometry/05-affine-geometry/index.md
source_hash: "a333fafe"
translator: agent
reviewed_by: ""
---

Đặt một quả cân $1$ tại đỉnh $A$ của một tam giác, một quả cân $1$ tại $B$ và một quả cân $2$ tại $C$. Khối tâm của ba quả cân là điểm $X = \tfrac14 A + \tfrac14 B + \tfrac12 C$ của @fig:afg-opening. Cách mô tả $X$ này không dùng độ dài hay góc nào. Nếu bạn biến đổi tam giác bằng một phép trượt, ba quả cân vẫn mô tả ảnh của $X$.

::: figure fig:afg-opening {fig=g2-afg-opening width=0.62}
Tọa độ trọng tâm trong một tam giác $ABC$. Trên mỗi đường thẳng song song với một cạnh, một trọng số không đổi. Điểm $X$ có các trọng số $(1/4, 1/4, 1/2)$.
:::

Hình học afin bỏ khoảng cách và góc, và giữ lại các đường thẳng, các đường song song và tỉ số của các đoạn thẳng song song. Các mặt phẳng afin hữu hạn của @sec:hax-finite-models cũng là các mô hình. Công cụ là đại số tuyến tính: hiệu của hai điểm là một vectơ, và một tổng có trọng số của các điểm có nghĩa khi các trọng số có tổng bằng $1$.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm tọa độ trọng tâm, bao afin và số chiều của một phép nối;
- tìm ánh xạ afin biến một cơ sở afin thành các điểm cho trước;
- chứng minh định lý cơ bản của hình học afin trên $\mathbb{R}$;
- chứng minh các định lý Ceva và Menelaus;
- chứng minh các định lý Radon và Helly, và tính bao lồi của các điểm trong mặt phẳng.

## Kiến thức cần có

Từ A1, bạn cần không gian vectơ, ánh xạ tuyến tính, cơ sở và số chiều, và các ma trận afin của @sec:graphics (@prop:affine-matrix). Từ A3, bạn cần [[general-linear-group|nhóm tuyến tính tổng quát]] và tích nửa trực tiếp của @sec:sdp-semidirect.
