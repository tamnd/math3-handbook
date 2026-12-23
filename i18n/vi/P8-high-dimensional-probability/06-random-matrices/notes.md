---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/06-random-matrices/notes.md
source_hash: "f0a46c5a"
translator: agent
reviewed_by: ""
---

## Lịch sử

D. L. Hanson và F. T. Wright chứng minh bất đẳng thức mang tên hai ông năm 1971, với các hệ số được thay bằng giá trị tuyệt đối của chúng trong chuẩn [@hansonwright1971]. Dạng có $\lVert A \rVert$ và chứng minh bằng phép tách rời dựa theo Mark Rudelson và Roman Vershynin [@rudelsonvershynin2013]. Chandler Davis và William Kahan chặn góc quay của các vectơ riêng năm 1970, cho cả một nhóm giá trị riêng [@daviskahan1970]. Mô hình với các nhóm trong một mạng có trong một bài báo của Paul Holland, Kathryn Laskey và Samuel Leinhardt [@holland1983].

János Komlós chứng minh năm 1967 rằng các ma trận ngẫu nhiên có các phần tử $0$ và $1$ hiếm khi suy biến [@komlos1967]. Alan Edelman tìm ra phân phối của giá trị kỳ dị nhỏ nhất và của số điều kiện của một ma trận Gauss năm 1988 [@edelman1988]. Hướng ngẫu nhiên trong chứng minh của @thm:rmn-smallest là một ý tưởng của Arvind Sankar, Daniel Spielman và Shang-Hua Teng [@sankar2006], những người nghiên cứu các ma trận cố định với một nhiễu Gauss nhỏ.

## Đi tiếp từ đây

Chương 7 dùng các phương sai, nên xử lý được cả những mạng có ít cạnh. Chương 8 chứng minh hằng số $1$ trong các cận Gauss, và Chương 11 ước lượng các ma trận hiệp phương sai bằng @thm:rmn-two-sided. Cuốn P9 tìm phân phối giới hạn của tất cả các giá trị kỳ dị.

## Sách khác

Các Chương 4 và 6 trong cuốn sách của Vershynin trình bày cùng các chủ đề này [@vershynin2018], còn bài tổng quan của Kenneth Davidson và Stanislaw Szarek trình bày trường hợp Gauss [@davidsonszarek2001].

## Lean

Mathlib có số phủ với các hình cầu đóng, tên là `Metric.coveringNumber`, và số xếp, tên là `Metric.packingNumber` [@mathlib2026]. Chúng tôi dự định thêm @lem:rmn-net-norm làm một liên kết mới, và @exr:rmn-lean-net có bước chính của bổ đề này.
