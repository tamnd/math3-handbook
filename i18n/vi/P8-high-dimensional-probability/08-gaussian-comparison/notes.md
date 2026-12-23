---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/notes.md
source_hash: "43c5c991"
translator: agent
reviewed_by: ""
---

## Lịch sử

David Slepian so sánh hai vectơ Gauss có các phương sai bằng nhau vào năm 1962, trong một bài báo về khoảng thời gian mà một nhiễu ở dưới một mức cho trước [@slepian1962]. Vladimir Sudakov dùng các khoảng cách trong $L^2$ thay cho các hiệp phương sai, và chặn dưới cận trên đúng bằng số lượng các điểm xa nhau [@sudakov1971]. Bài giảng năm 1974 của Xavier Fernique có sự so sánh các kỳ vọng mà không cần giả thiết về phương sai [@fernique1975].

Simone Chevet nghiên cứu các toán tử ngẫu nhiên giữa hai không gian Banach [@chevet1978]. Yehoram Gordon chứng minh bất đẳng thức cho giá trị nhỏ nhất của các giá trị lớn nhất vào năm 1985 và từ đó suy ra định lý Dvoretzky [@gordon1985]. Định lý về các không gian con ngẫu nhiên không cắt một tập nằm trong bài báo năm 1988 của Gordon [@gordon1988]. Đường $\sqrt u \, X + \sqrt{1-u} \; Y$ cho một chứng minh ngắn chung cho hai bất đẳng thức Slepian và Gordon, của Jean-Pierre Kahane [@kahane1986]. @lem:gcp-maurey là của Bernard Maurey, và Gilles Pisier đã ghi lại bổ đề này [@pisier1981].

## Đi tiếp từ đây

Chương 10 chặn trên các cận trên đúng bằng các số phủ ở mọi tỉ lệ, và so sánh kết quả với @thm:gcp-sudakov. Các Chương 11 và 12 dùng độ rộng cho các tín hiệu thưa và cho các ma trận ngẫu nhiên trên một tập.

## Sách khác

Chương 7 trong cuốn sách của Vershynin trình bày các chủ đề theo cùng thứ tự [@vershynin2018]. Chương 3 trong cuốn sách của Michel Ledoux và Michel Talagrand trình bày sự so sánh cho các biến Gauss trong không gian Banach [@ledouxtalagrand1991]. Chương 2 trong cuốn sách của Robert Adler và Jonathan Taylor có các bất đẳng thức so sánh cho cận trên đúng của các quá trình Gauss [@adlertaylor2007].

## Lean

Mathlib có quá trình Gauss, tên là `ProbabilityTheory.IsGaussianProcess` [@mathlib2026]. Mathlib không có bất đẳng thức so sánh nào trong chương này. Các cận cho hàm trơn thay cho giá trị lớn nhất nằm trong @exr:gcp-lean-smooth.
