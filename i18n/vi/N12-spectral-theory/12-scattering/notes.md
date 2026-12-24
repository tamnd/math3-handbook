---
title: "Ghi chú"
source: content/N12-spectral-theory/12-scattering/notes.md
source_hash: "96fc3d91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Møller đưa ra các toán tử sóng năm 1945 và viết ma trận tán xạ của Heisenberg qua chúng [@moller1945]. Jost đưa ra các nghiệm $f_\pm$ năm 1947 để giải thích những không điểm của ma trận tán xạ mà không phải là trạng thái liên kết [@jost1947]. Năm 1949, Levinson tìm ra hệ thức giữa pha tại $k = 0$ và số trạng thái liên kết cho các bài toán xuyên tâm [@levinson1949b]. Bài báo ngắn năm 1957 của Cook đưa ra phương pháp của @sec:scat-cook [@cook1957]. Cùng năm đó, Kato và Rosenblum chứng minh định lý về lớp vết [@kato1957; @rosenblum1957]. Các ước lượng của Agmon đối với giải thức ở gần trục thực dẫn tới tính đầy đủ với một lớp rộng các thế tầm ngắn [@agmon1975]. Năm 1978, Enss đưa ra một chứng minh theo dõi các bó sóng theo thời gian [@enss1978].

## Đi tiếp từ đây

C14 xây dựng các tiết diện tán xạ và các sóng riêng phần trên nền các toán tử sóng và ma trận tán xạ. Ước lượng phân tán đứng sau @thm:scat-short-range đến từ N8 Chương 12, và N13 trở lại với nó trong Chương 10 và Chương 11, bằng phương pháp pha dừng và phép hạn chế lên mặt paraboloid. Các cộng hưởng dẫn đến lý thuyết của Dyatlov và Zworski [@dyatlovzworski2019], trong đó giải thức được thác triển như một toán tử.

## Sách khác

Reed và Simon [@reedsimon1979], Chương XI, trình bày các toán tử sóng, phương pháp Cook, định lý Kato-Rosenblum và phương pháp Enss. Yafaev [@yafaev1992] trình bày đầy đủ lý thuyết trừu tượng. Teschl [@teschl2014] trình bày trường hợp một chiều trong Chương 9 và lý thuyết tán xạ trong Chương 12. Dyatlov và Zworski [@dyatlovzworski2019], Chương 2, trình bày các cộng hưởng trong một chiều, còn Hislop và Sigal [@hislopsigal1996], từ Chương 16 đến Chương 23, trình bày các cộng hưởng lượng tử bằng phép biến dạng phổ.

## Mathlib

Mathlib [@mathlib2026] có các phần tử unita của một vị nhóm sao, `unitary`, và có `field_simp`, được dùng trong @exr:scat-lean. Nó không có các toán tử sóng, không có toán tử tán xạ và không có các nghiệm Jost.
