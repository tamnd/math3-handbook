---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/08-currents/notes.md
source_hash: "a44bbb61"
translator: agent
reviewed_by: ""
---

## Lịch sử

De Rham đưa ra các dòng để có một lý thuyết chung cho các dạng và các xích. Cuốn sách năm 1955 của ông dùng các phân bố của Schwartz cho định nghĩa [@derham1955]. Cuốn sách năm 1957 của Whitney có chuẩn phẳng cho các xích đa diện [@whitney1957]. Federer và Fleming định nghĩa các dòng chuẩn tắc và các dòng nguyên vào năm 1960 và dùng chúng cho các mặt có diện tích nhỏ nhất [@federerfleming1960]. Năm 2000, Ambrosio và Kirchheim đưa ra một lý thuyết về các dòng trong các không gian metric đầy đủ, nơi không có các dạng vi phân [@ambrosiokirchheim2000a].

## Đi tiếp từ đây

Chương 9 chứng minh hai định lý làm cho các dòng nguyên trở nên hữu ích: định lý về biên và định lý compact. Cùng với @eq:curr-lsc, chúng cho ta các mặt có khối lượng nhỏ nhất với biên cho trước.

## Sách khác

[@federer1969] là tài liệu tham khảo đầy đủ. [@simon1983a] là các bài giảng có chứng minh đầy đủ, và xét các dòng có số bội nguyên. [@krantzparks2008] đi chậm qua các dòng, phép cắt lát và định lý biến dạng. [@morgan2016] giải thích các ý tưởng bằng nhiều hình vẽ.

Thư viện Mathlib [@mathlib2026] có đạo hàm ngoài `extDeriv`, được dùng trong @exr:curr-lean, nhưng không có các dòng.
