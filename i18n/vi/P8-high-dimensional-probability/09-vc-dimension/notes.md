---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/09-vc-dimension/notes.md
source_hash: "7f99d0d4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Vladimir Vapnik và Alexey Chervonenkis đưa ra hàm tăng trưởng và chứng minh luật đều vào năm 1971 [@vapnikchervonenkis1971]. Chứng minh của hai ông có mẫu thứ hai và một dạng yếu hơn của @thm:vcu-sauer. Norbert Sauer tìm ra số đếm chặt cho một câu hỏi của tổ hợp [@sauer1972], và Saharon Shelah tìm ra số này cho một câu hỏi của lôgic [@shelah1972]. Bổ đề về số lượng các tập bị tách hoàn toàn nằm trong một cuốn sách của Alain Pajor [@pajor1985]. Richard Dudley đặt tên cho các lớp này và chặn các số phủ của chúng [@dudley1978], và David Haussler tìm ra cỡ chính xác [@haussler1995].

Haussler và Emo Welzl chứng minh @prop:vcu-net cho các bài toán tìm kiếm trong hình học [@hausslerwelzl1987]. Với các nửa đường thẳng, Aryeh Dvoretzky, Jack Kiefer và Jacob Wolfowitz chứng minh một cận mũ cho mọi $N$ vào năm 1956 [@dvoretzky1956], và Pascal Massart tìm ra hằng số tốt nhất vào năm 1990 [@massart1990]. Nguyên lý co nằm trong cuốn sách của Michel Ledoux và Michel Talagrand [@ledouxtalagrand1991].

## Đi tiếp từ đây

Chương 10 xây dựng các lưới ở mọi tỉ lệ cùng một lúc và bỏ được nhân tử $\log N$ trong @thm:vcu-uniform. C12 (Toán học của học máy) bắt đầu từ @prop:vcu-learning.

## Sách khác

Chương 8 trong cuốn sách của Vershynin trình bày cùng chủ đề [@vershynin2018]. Luc Devroye và Gábor Lugosi trình bày chủ đề này ngắn gọn và chính xác [@devroyelugosi2001]. Aad van der Vaart và Jon Wellner trình bày các luật giới hạn của các quá trình thực nghiệm, và các lớp có cận trên đúng không đo được [@vandervaartwellner1996].

## Lean

Với các họ hữu hạn, Mathlib có khái niệm tách hoàn toàn dưới tên `Finset.Shatters`, số chiều dưới tên `Finset.vcDim`, và cả hai phép đếm của Mục 9.4 [@mathlib2026]. Mathlib có định lý Radon, nhưng không có số chiều VC của một lớp vô hạn.
