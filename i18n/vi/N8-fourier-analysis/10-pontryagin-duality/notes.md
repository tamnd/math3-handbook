---
title: "Ghi chú"
source: content/N8-fourier-analysis/10-pontryagin-duality/notes.md
source_hash: "1743470a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Haar dựng độ đo bất biến trên một nhóm có cơ sở đếm được vào năm 1933 [@haar1933]. Năm sau Pontryagin chứng minh tính đối ngẫu giữa các nhóm compact và các nhóm rời rạc có cơ sở đếm được [@pontryagin1934]. Van Kampen mở rộng nó cho các nhóm abel compact địa phương [@vankampen1935]. Sách của Weil năm 1940 có độ đo Haar trên mọi nhóm compact địa phương. Sách này xây dựng biến đổi Fourier và tính đối ngẫu trên độ đo đó [@weil1940]. Định lý Bochner trên đường thẳng nằm trong sách của ông về tích phân Fourier [@bochner1932]. Gelfand và Raikov dùng các hàm xác định dương để chứng minh rằng mọi nhóm compact địa phương có đủ các biểu diễn unita bất khả quy [@gelfandraikov1943]. Với một nhóm abel đây là các đặc trưng.

## Đi tiếp từ đây

Tập N26 thay các đặc trưng bằng các biểu diễn unita khi nhóm không abel. Trong lý thuyết số công thức Poisson trên các nhóm LCA cho các phương trình hàm của các hàm zeta. Các hàm xác định dương trở lại trong xác suất với vai trò hiệp phương sai của các quá trình dừng.

## Sách khác

[@folland1999, Chapter 8] trình bày biến đổi trên $\mathbb{R}^n$ và trên hình xuyến cạnh nhau. Sách của Weil [@weil1940] có lý thuyết tổng quát.

Mathlib có nhóm `PontryaginDual G` gồm các đồng cấu liên tục vào `Circle`, với tôpô compact-mở, và ánh xạ `PontryaginDual.map` của một đồng cấu [@mathlib2026]. Phép đồng nhất hai đường tròn là `AddCircle.toCircle`, và độ đo Haar là `MeasureTheory.Measure.haar`. Trường hợp hữu hạn của @thm:pont-duality là `AddChar.doubleDualEquiv`.
