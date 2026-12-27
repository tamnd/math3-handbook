---
title: "Ghi chú"
source: content/N13-harmonic-analysis/05-littlewood-paley/notes.md
source_hash: "df88c14c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Rademacher đưa ra các hàm của ông trong một bài báo về các chuỗi trực giao [@rademacher1922]. Khinchin chứng minh bất đẳng thức mang tên ông vào năm 1923, khi ông nghiên cứu các chữ số nhị phân của các số [@khinchin1923]. Szarek tìm ra hằng số tốt nhất cho $p = 1$ [@szarek1976], và Haagerup tìm ra các hằng số tốt nhất cho mọi số mũ [@haagerup1981]. Chứng minh cho $p = 1$ trong lời giải của @exr:hlp-best-constant là của Latała và Oleszkiewicz [@latalaoleszkiewicz1994].

Littlewood và Paley công bố định lý về các khối nhị phân của chuỗi Fourier vào năm 1931 [@littlewoodpaley1931]. Các chứng minh xuất hiện trong hai bài báo nữa, vào năm 1937 và 1938 [@littlewoodpaley1937; @littlewoodpaley1938]. Năm 1932 Paley chứng minh định lý về các khối nhị phân cho các chuỗi theo những tích của các hàm Rademacher [@paley1932]. Marcinkiewicz và Zygmund mở rộng các cận của một toán tử tuyến tính cho các danh sách hàm [@marcinkiewiczzygmund1939]. Các chứng minh đầu tiên dùng hàm giải tích, nên chúng chỉ dùng được cho một biến. Stein đưa lý thuyết sang $\mathbb{R}^n$ vào năm 1958 [@stein1958; @stein1961]. Các cận cho danh sách các hàm cực đại là của Fefferman và Stein [@feffermanstein1971]. Rubio de Francia chứng minh vào năm 1985 rằng hàm bình phương của các khoảng rời nhau tùy ý bị chặn với $p \ge 2$ [@rubiodefrancia1985].

## Đi tiếp từ đây

Chương 6 dùng các mảnh để chứng minh rằng một hàm $m$ là một nhân tử trên $L^p$ khi nó trơn trên mỗi quãng tám, đều theo các quãng tám. Trong Chương 7 bình phương của $t \, \partial_t u$ cho một độ đo trên nửa không gian, và độ đo này mô tả các hàm có dao độ trung bình bị chặn. Trong Chương 8 tích phân diện tích mô tả không gian Hardy, là không gian thay cho $L^1$ trong @thm:hlp-g-function. Các hàm Haar (@prop:hilb-haar-complete) cũng chia một hàm theo các tỉ lệ, nhưng chúng có các bước nhảy. C6 dựng các sóng con khác có giá compact, đó là các sóng con Daubechies. N22 dùng các cận như vậy cho các phương trình thay đổi theo thời gian.

## Sách khác

Cuốn [@stein1970, Chapter IV] bắt đầu từ các hàm $g(f)$ và $Af$, còn [@duoandikoetxea2001, Chapter 8] và [@grafakos2014, Chapter 6] bắt đầu từ các mảnh.

Mathlib có biến đổi Fourier của các hàm Schwartz và định lý Plancherel [@mathlib2026], nhưng không có phân tích Littlewood-Paley.
