---
title: "Ghi chú"
source: content/F5-computability/14-time/notes.md
source_hash: "c78bdcb1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hartmanis và Stearns chứng minh định lý phân cấp thời gian năm 1965 [@hartmanis1965]. Cùng năm đó Cobham đề xuất lớp thời gian đa thức [@cobham1965], và Edmonds gọi các thuật toán đa thức là tốt [@edmonds1965]. Năm 1971 Cook chứng minh rằng bài toán thỏa được là đầy đủ [@cook1971], năm 1972 Karp quy dẫn nó về nhiều bài toán tổ hợp [@karp1972], và Levin tìm ra định lý một cách độc lập [@levin1973]. Fischer và Rabin chứng minh cận của họ cho số học Presburger năm 1974 [@fischer1974], và Baker, Gill và Solovay tìm ra các lời sấm của @thm:pnp-baker-gill-solovay năm 1975 [@baker1975].

## Đi tiếp từ đây

D14 chứng minh định lý phân cấp thời gian và bàn về không gian, tính ngẫu nhiên và phân cấp đa thức, dạng bị chặn của phân cấp số học trong Chương 10.

## Sách khác

[@sipser2013, Chapters 7 and 9] chứng minh định lý Cook-Levin bằng một bảng. [@arora2009, Chapters 1 to 3] bàn về các phép mô phỏng, các phân cấp và phép tương đối hóa ở mức cao hơn. [@mathlib2026] có các máy với nhiều ngăn xếp, `Turing.FinTM2`, và thời gian đa thức, `Turing.TM2ComputableInPolyTime` (@exr:pnp-lean).
