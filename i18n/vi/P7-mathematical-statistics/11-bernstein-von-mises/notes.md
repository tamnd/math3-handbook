---
title: "Ghi chú"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/notes.md
source_hash: "a50c3052"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pierre-Simon Laplace tìm ra dạng chuẩn của phân phối hậu nghiệm năm 1774 cho dữ liệu nhị thức và tiên nghiệm đều [@laplace1774]. Sergei Bernstein đưa ra một chứng minh chặt chẽ cho dữ liệu nhị thức trong các bài giảng năm 1917, còn Richard von Mises chứng minh các định lý như vậy năm 1919 và trong cuốn sách năm 1931 của ông. Luận án năm 1953 của Lucien Le Cam có một định lý tổng quát cho dữ liệu độc lập cùng phân phối, theo biến phân toàn phần. Hans Fischer kể lại lịch sử này [@fischer2025].

Lorraine Schwartz công bố công trình của bà về các thủ tục Bayes năm 1965 [@schwartz1965]. Gideon Schwarz là một người khác.

## Đi tiếp từ đây

Chương 12 cho thấy theo nghĩa nào thì không ước lượng nào có phân phối giới hạn tốt hơn. P17 có các tiên nghiệm trên các hàm, và ở đó xác suất phủ của các tập tin cậy Bayes là một chủ đề riêng.

## Sách khác

Cuốn sách của Van der Vaart có một chương về các thủ tục Bayes [@vandervaart1998]. Robert Kass và Adrian Raftery viết một bài tổng quan về các hệ số Bayes và cách dùng chúng [@kassraftery1995].

## Lean

Mathlib có phân phối hậu nghiệm dưới dạng hạch, `ProbabilityTheory.posterior`, và phân phối chuẩn trên các không gian Euclid, `ProbabilityTheory.multivariateGaussian` [@mathlib2026]. Mathlib không có tính vững của phân phối hậu nghiệm và không có định lý của Bernstein và von Mises.
